#!/usr/bin/env node
// Number checks. Run after `npm run build`.
// 1. Every `source: { repo, commit, path, locator }` in src/projects/*/project.ts must contain the locator.
//    repo 'atlas-worlds' (formerly 'atlas-of-education') is read from this repo; repo 'pinnacle-point-models' from the clone at $PPM_REPO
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
  'atlas-worlds': root,
  'atlas-of-education': root, // the repository's name before December 2026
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
// The number a reader sees must be the stored value at the precision shown, and the locator must hold that value.
// A display may round (2.47 shown as 2.5), show a share as a percent (0.196 as 19.6%), or say "about"
// (then within 10%). Displays with no digits ("nothing", "about the same as") are checked by locator only.
const tokens = text => [...String(text).replace(/(\d),(\d{3})/g, '$1$2').matchAll(/(?<![\w.])[−-]?\d+(?:\.\d+)?/g)].map(m => ({ x: Number(m[0].replace('−', '-')), dec: (m[0].split('.')[1] ?? '').length }))
const near = (shown, value, loose) => [value, value * 100, value / 100].some(v => Math.abs(shown.x - v) <= (loose ? Math.max(0.1 * Math.abs(v), 0.5 * 10 ** -shown.dec) : 0.5 * 10 ** -shown.dec + 1e-9))
function consistency(n) {
  if (typeof n.value !== 'number') return null
  const shown = tokens(n.display)
  if (!shown.length) return null
  const loose = /\b(about|around|roughly|nearly|almost|over|under|more than|less than|or)\b/i.test(n.display)
  if (!shown.some(t => near(t, n.value, loose))) return 'display does not match value'
  const held = tokens(n.source.locator)
  if (held.length && !held.some(t => near(t, n.value, true) || near({ ...t, dec: Math.max(t.dec, 2) }, n.value, false))) return 'locator does not contain the value'
  return null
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
    if (text === null && REPOS[repo] === root && (n.source.commit === 'worktree' || n.source.commit === 'fixture')) { failures.push(`${relative(root, file)}: ${n.display} cites ${path}, which is not in this checkout`); continue }
    if (text === null) { skippedSources++; tally(repo, 'skipped'); continue }
    checkedSources++; tally(repo, 'checked')
    if (!locator) failures.push(`${relative(root, file)}: ${n.display} has no locator`)
    else if (!text.includes(locator)) failures.push(`${relative(root, file)}: "${locator.slice(0, 80)}" not found in ${path}`)
    const mismatch = consistency(n)
    if (mismatch) failures.push(`${relative(root, file)}: ${n.display} (value ${n.value}): ${mismatch}`)
  }
}

// 2. Denylist, with the corrections-block exception.
// A superseded figure on an old: line is allowed only in a file that also carries that project's question,
// i.e. that project's own chunk or page, not anywhere in the site.
const allowed = new Map()
for (const file of projectFiles) {
  const question = (await import(pathToFileURL(file).href)).default?.question?.en
  readFileSync(file, 'utf8').split('\n').forEach((line, i) => {
    for (const s of denylist) {
      if (!line.includes(s)) continue
      if (/\bold\s*:/.test(line)) { if (question) allowed.set(s, [...(allowed.get(s) ?? []), question]) }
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
    if (!text.includes(s) || (allowed.get(s) ?? []).some(question => text.includes(question))) continue
    failures.push(`${relative(root, file)}: contains denylisted "${s}"`)
  }
}

// Release builds must check every source: CI sets ATLAS_REQUIRE_SOURCES=1 after fetching the source repositories.
if (process.env.ATLAS_REQUIRE_SOURCES === '1' && skippedSources > 0) failures.push(`${skippedSources} sources skipped; fetch full history and set PPM_REPO`)

if (failures.length) {
  for (const f of failures) console.error('check-numbers: FAIL ' + f)
  process.exit(1)
}
const byRepo = Object.entries(perRepo).map(([repo, t]) => `${repo} ${t.checked} checked, ${t.skipped} skipped`).join('; ')
console.log(`check-numbers: ok (${checkedSources} sources checked, ${skippedSources} skipped, ${distFiles.length} dist files scanned; ${byRepo})`)
