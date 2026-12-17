#!/usr/bin/env node
// Checks that every URL in data/url-index.json still resolves in the build.
// Run after `npm run build`.
// - page/download/data: the path must exist under dist/ (a path ending in "/" means "<path>index.html").
// - route: the part of "#route/section" before "/" must be a known route. Known routes come from
//   regex scans of the source (nothing from src is imported at runtime).
import { existsSync, readFileSync, readdirSync, statSync } from 'node:fs'
import { dirname, join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..')
const dist = join(root, 'dist')
const read = path => readFileSync(join(root, path), 'utf8')

const index = JSON.parse(read('data/url-index.json'))
const failures = []
if (!existsSync(dist)) {
  console.error('check-urls: dist/ not found; run `npm run build` first')
  process.exit(1)
}

// Known routes.
const routes = new Set(['', 'home', 'catalogue', 'about', 'how-models-work', 'workflow', 'angkor-guide'])
// World ids. worlds.js holds most; institution-worlds.js registers accounts, flight, institutions, maintenance.
for (const file of ['src/models/worlds.js', 'src/models/institution-worlds.js']) {
  if (!existsSync(join(root, file))) continue
  for (const m of read(file).matchAll(/\bid:\s*'([a-z0-9-]+)'/g)) routes.add(m[1])
}
// schoolFutures keys: top-level quoted keys inside `export const schoolFutures = { ... }`.
const sf = read('src/components/SchoolFutures.tsx').match(/export const schoolFutures\s*=\s*\{([\s\S]*?)\n\}/)
if (sf) for (const m of sf[1].matchAll(/^\s{2}'([a-z0-9-]+)'\s*:/gm)) routes.add(m[1])
else failures.push('could not find schoolFutures in src/components/SchoolFutures.tsx')
// story-<family> for every family in modelFamilies.
const fam = read('src/data/model-catalogue.ts').match(/export const modelFamilies[^=]*=\s*\[([^\]]*)\]/)
if (fam) for (const m of fam[1].matchAll(/'([a-z0-9-]+)'/g)) routes.add('story-' + m[1])
else failures.push('could not find modelFamilies in src/data/model-catalogue.ts')
// legacyRoutes from every project meta.json.
const projects = join(root, 'src/projects')
if (existsSync(projects)) for (const name of readdirSync(projects)) {
  const meta = join(projects, name, 'meta.json')
  if (!existsSync(meta)) continue
  try {
    for (const r of JSON.parse(readFileSync(meta, 'utf8')).legacyRoutes ?? []) routes.add(String(r).replace(/^#/, ''))
  } catch (e) { failures.push(`unreadable ${meta}: ${e.message}`) }
}

for (const entry of index) {
  const { path, kind } = entry
  if (kind === 'route') {
    const route = path.replace(/^#/, '').split('/')[0]
    if (!routes.has(route)) failures.push(`route ${path}: unknown route "${route}"`)
    continue
  }
  if (!['page', 'download', 'data'].includes(kind)) { failures.push(`${path}: unknown kind "${kind}"`); continue }
  const file = join(dist, path.endsWith('/') || path === '' ? path + 'index.html' : path)
  if (!existsSync(file) || !statSync(file).isFile()) failures.push(`${kind} ${path}: missing from dist/`)
}

if (failures.length) {
  for (const f of failures) console.error('check-urls: FAIL ' + f)
  console.error(`check-urls: ${failures.length} failure(s) in ${index.length} entries`)
  process.exit(1)
}
console.log(`check-urls: ok (${index.length} entries)`)
