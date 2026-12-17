#!/usr/bin/env node
// Number checks. Run after `npm run build`.
// 1. Every `source: { repo, commit, path, locator }` in src/projects/*/project.ts with
//    repo === 'atlas-of-education' whose path exists in this worktree must contain the locator.
// 2. Superseded figures (denylist) must not appear in dist/assets/*.js or any dist/**/index.html.
//    Exception: a denylisted string that appears on an `old:` line of a project.ts (a corrections
//    block) is skipped in the dist scan, but it still fails if it appears on any project.ts line
//    without `old:`.
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs'
import { dirname, join, relative, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const dist = join(root, 'dist')
const denylist = ['9.1%', '61/64', '76%', '2–5×', '68.75%', '0/0/0 certified']
const failures = []

const projectsDir = join(root, 'src/projects')
const projectFiles = existsSync(projectsDir)
  ? readdirSync(projectsDir).map(name => join(projectsDir, name, 'project.ts')).filter(existsSync)
  : []

// 1. Source locators.
const sourceRe = /source\s*:\s*\{([^{}]*)\}/g
const field = (body, key) => body.match(new RegExp(`\\b${key}\\s*:\\s*(['"\`])((?:\\\\.|(?!\\1).)*)\\1`))?.[2]
let checkedSources = 0
for (const file of projectFiles) {
  const text = readFileSync(file, 'utf8')
  for (const m of text.matchAll(sourceRe)) {
    const repo = field(m[1], 'repo'), path = field(m[1], 'path'), locator = field(m[1], 'locator')
    if (repo !== 'atlas-of-education' || !path) continue
    const target = join(root, path)
    if (!existsSync(target) || !statSync(target).isFile()) continue
    checkedSources++
    if (!locator) { failures.push(`${relative(root, file)}: source ${path} has no locator`); continue }
    if (!readFileSync(target, 'utf8').includes(locator)) failures.push(`${relative(root, file)}: locator "${locator}" not found in ${path}`)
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
console.log(`check-numbers: ok (${checkedSources} sources checked, ${distFiles.length} dist files scanned)`)
