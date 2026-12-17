#!/usr/bin/env node
// Number checks. Run after `npm run build`.
// 1. Every `source: { repo, commit, path, locator }` in src/projects/*/project.ts must contain the locator.
//    repo 'atlas-of-education' is read from this repo; repo 'pinnacle-point-models' from the clone at $PPM_REPO
//    (default ~/pinnacle-point-models-exploratory). A missing clone or commit is counted as skipped, not passed.
// 2. Superseded figures (denylist) must not appear in dist/assets/*.js or any dist/**/index.html.
//    Exception: a denylisted string that appears on an `old:` line of a project.ts (a corrections
//    block) is skipped in the dist scan, but it still fails if it appears on any project.ts line
//    without `old:`.
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs'
import { dirname, join, relative, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const dist = join(root, 'dist')
const denylist = ['61/64', '76%', '2–5×', '68.75%', '0/0/0 certified']
const failures = []

const projectsDir = join(root, 'src/projects')
const projectFiles = existsSync(projectsDir)
  ? readdirSync(projectsDir).map(name => join(projectsDir, name, 'project.ts')).filter(existsSync)
  : []

// 1. Source locators. Every Num in every project (found by walking the module) must have a locator that is an
//    exact substring of its source file at the stated commit (read with `git show`; .docx text is extracted).
//    Sources whose commit is not in this clone (CI checkouts are shallow) are reported as skipped, not passed.
import { execFileSync } from 'node:child_process'
import { pathToFileURL } from 'node:url'
import { mkdtempSync, rmSync, writeFileSync } from 'node:fs'
import { homedir, tmpdir } from 'node:os'
const REPOS = {
  'atlas-of-education': root,
  'pinnacle-point-models': process.env.PPM_REPO || join(homedir(), 'pinnacle-point-models-exploratory'),
}
const isNum = value => value && typeof value === 'object' && typeof value.display === 'string' && value.source && typeof value.source.locator === 'string'
const nums = (value, out = []) => { if (isNum(value)) out.push(value); else if (value && typeof value === 'object') for (const child of Object.values(value)) nums(child, out); return out }
const texts = new Map()
const docxText = buffer => {
  const dir = mkdtempSync(join(tmpdir(), 'atlas-docx-')); const file = join(dir, 'doc.docx')
  writeFileSync(file, buffer)
  const xml = execFileSync('unzip', ['-p', file, 'word/document.xml'], { maxBuffer: 64 << 20 }).toString('utf8')
  rmSync(dir, { recursive: true, force: true })
  return xml.replace(/<\/w:p>/g, '\n').replace(/<[^>]+>/g, '').replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&apos;/g, "'")
}
const sourceText = ({ repo, commit, path }) => {
  const cwd = REPOS[repo]
  const key = `${repo}:${commit}:${path}`
  if (!cwd || !existsSync(cwd)) return null
  if (!texts.has(key)) {
    let text = null
    try {
      const buffer = commit === 'fixture' || commit === 'worktree' ? readFileSync(join(root, path)) : execFileSync('git', ['show', `${commit}:${path}`], { cwd, maxBuffer: 64 << 20, stdio: ['ignore', 'pipe', 'ignore'] })
      text = path.endsWith('.docx') ? docxText(buffer) : buffer.toString('utf8')
    } catch { text = null }
    texts.set(key, text)
  }
  return texts.get(key)
}
let checkedSources = 0, skippedSources = 0
const perRepo = {}
const tally = (repo, kind) => { perRepo[repo] ??= { checked: 0, skipped: 0 }; perRepo[repo][kind]++ }
for (const file of projectFiles) {
  const project = (await import(pathToFileURL(file).href)).default
  for (const n of nums(project)) {
    const { repo, path, locator } = n.source
    const text = sourceText(n.source)
    // A file in this checkout ('worktree' or 'fixture') must exist: missing is a failure, not a skip.
    if (text === null && repo === 'atlas-of-education' && (n.source.commit === 'worktree' || n.source.commit === 'fixture')) { failures.push(`${relative(root, file)}: ${n.display} cites ${path}, which is not in this checkout`); continue }
    if (text === null) { skippedSources++; tally(repo, 'skipped'); continue }
    checkedSources++; tally(repo, 'checked')
    if (!locator) failures.push(`${relative(root, file)}: ${n.display} has no locator`)
    else if (!text.includes(locator)) failures.push(`${relative(root, file)}: "${locator.slice(0, 80)}" not found in ${path}`)
  }
}

// 2. Denylist, with the corrections-block exception.
const allowed = new Set()
for (const file of projectFiles) {
  readFileSync(file, 'utf8').split('\n').forEach((line, i) => {
    for (const s of denylist) {
      if (!line.includes(s)) continue
      if (/\bold\s*:/.test(line)) allowed.add(s)
      else failures.push(`${relative(root, file)}:${i + 1}: denylisted "${s}" outside an old: line`)
    }
  })
}

const distFiles = []
if (!existsSync(dist)) failures.push('dist/ not found; run `npm run build` first')
else {
  const assets = join(dist, 'assets')
  if (existsSync(assets)) for (const n of readdirSync(assets)) if (n.endsWith('.js')) distFiles.push(join(assets, n))
  for (const n of readdirSync(dist, { recursive: true, encoding: 'utf8' })) {
    if (n === 'index.html' || n.endsWith('/index.html')) distFiles.push(join(dist, n))
  }
}
for (const file of distFiles) {
  const text = readFileSync(file, 'utf8')
  for (const s of denylist) {
    if (allowed.has(s) || !text.includes(s)) continue
    failures.push(`${relative(root, file)}: contains denylisted "${s}"`)
  }
}

if (failures.length) {
  for (const f of failures) console.error('check-numbers: FAIL ' + f)
  process.exit(1)
}
const byRepo = Object.entries(perRepo).map(([repo, t]) => `${repo} ${t.checked} checked, ${t.skipped} skipped`).join('; ')
console.log(`check-numbers: ok (${checkedSources} sources checked, ${skippedSources} skipped, ${distFiles.length} dist files scanned; ${byRepo})`)
