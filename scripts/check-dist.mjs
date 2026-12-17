// Checks the per-project pages written by scripts/slug-pages.mjs. Run after `npm run build`.
import assert from 'node:assert/strict'
import { existsSync, mkdirSync, mkdtempSync, readFileSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join, resolve } from 'node:path'
import { readMetas, writeSlugPages } from './slug-pages.mjs'

const root = resolve(import.meta.dirname, '..')
const dist = join(root, 'dist')
const base = process.env.ATLAS_BASE ?? '/atlas-of-education/'
const metas = [...readMetas(join(root, 'src/projects')), ...readMetas(join(root, 'src/unlisted'))]
assert.ok(metas.length > 0, 'no projects found')
const sitemap = readFileSync(join(dist, 'sitemap.xml'), 'utf8')
for (const meta of metas) {
  const file = join(dist, meta.slug, 'index.html')
  assert.ok(existsSync(file), `missing ${meta.slug}/index.html`)
  const html = readFileSync(file, 'utf8')
  assert.ok(html.includes(`<base href="${base}">`), `${meta.slug}: base tag`)
  assert.ok(html.includes(`<meta name="atlas-route" content="${meta.slug}">`), `${meta.slug}: atlas-route`)
  assert.ok(html.includes(`<link rel="canonical" href="https://treymodels.github.io${base}${meta.slug}/">`), `${meta.slug}: canonical`)
  assert.equal((html.match(/<title>/g) ?? []).length, 1, `${meta.slug}: exactly one title`)
  for (const tag of ['og:title', 'og:description', 'og:url', 'og:type', 'twitter:title', 'name="description"']) assert.equal(html.split(tag).length - 1, 1, `${meta.slug}: exactly one ${tag}`)
  assert.equal(html.includes('noindex'), !meta.listed, `${meta.slug}: noindex only when unlisted`)
  assert.equal(sitemap.includes(`/${meta.slug}/`), meta.listed, `${meta.slug}: sitemap only when listed`)
}
assert.ok(existsSync(join(dist, '404.html')), '404.html')
assert.ok(readFileSync(join(dist, '404.html'), 'utf8').includes(`<base href="${base}">`), '404 base tag')

// A slug that collides with a reserved or existing path must fail the build.
const scratch = mkdtempSync(join(tmpdir(), 'slugcheck-'))
const fakeProjects = join(scratch, 'projects'); const fakeDist = join(scratch, 'dist')
mkdirSync(join(fakeProjects, 'research'), { recursive: true }); mkdirSync(fakeDist)
writeFileSync(join(fakeDist, 'index.html'), '<html><head><title>x</title></head><body></body></html>')
writeFileSync(join(fakeProjects, 'research', 'meta.json'), JSON.stringify({ slug: 'research', listed: true, title: 't', description: 'd', legacyRoutes: [] }))
assert.throws(() => writeSlugPages(fakeDist, fakeProjects, base), /reserved/)
console.log(`check-dist: ok (${metas.length} project pages)`)
