// Unlisted pages are reachable at their own URL but leave no trace on the main site:
// none of their terms in any chunk the root page can load, in the root HTML or the sitemap;
// the page itself shows no footer, name or DOI. Run after `npm run build`.
import assert from 'node:assert/strict'
import { existsSync, readFileSync } from 'node:fs'
import { join, resolve } from 'node:path'
import { readMetas } from './slug-pages.mjs'
import { BASE, launch, open, serve } from './lib/browser.mjs'

const root = resolve(import.meta.dirname, '..'); const dist = join(root, 'dist')
const metas = readMetas(join(root, 'src/unlisted'))
assert.ok(metas.length > 0, 'no unlisted pages to check')
const extra = (process.env.UNLISTED_TERMS ?? '').split('|').filter(Boolean)
const terms = [...new Set(metas.flatMap(meta => [meta.slug, meta.title, ...meta.title.split(/[:·]/).map(part => part.trim()).filter(part => part.length > 3)]).concat(['CCP'], extra))]

// Every chunk the root page can reach through static or dynamic imports.
const entry = readFileSync(join(dist, 'index.html'), 'utf8').match(/src="[^"]*assets\/([^"]+\.js)"/)[1]
const seen = new Set(); const queue = [entry]
while (queue.length) {
  const name = queue.pop(); if (seen.has(name)) continue; seen.add(name)
  const file = join(dist, 'assets', name); if (!existsSync(file)) continue
  for (const match of readFileSync(file, 'utf8').matchAll(/["'`(/]((?:[\w.-]+\/)*?([\w.-]+-[\w-]{8}\.js))["'`)]/g)) queue.push(match[2])
}
const leaks = []
for (const name of seen) { const text = readFileSync(join(dist, 'assets', name), 'utf8'); for (const term of terms) if (text.includes(term)) leaks.push(`${term} in assets/${name}`) }
for (const file of ['index.html', '404.html', 'sitemap.xml']) { const text = readFileSync(join(dist, file), 'utf8'); for (const term of terms) if (text.includes(term)) leaks.push(`${term} in ${file}`) }
assert.deepEqual(leaks, [], 'unlisted terms reachable from the main site')

const stop = await serve(); const browser = await launch()
try {
  for (const meta of metas) {
    const { page, failed, errors } = await open(browser, `${BASE}${meta.slug}/`)
    assert.deepEqual(failed, [], `${meta.slug}: failed requests`)
    assert.deepEqual(errors, [], `${meta.slug}: console errors`)
    assert.equal(await page.locator('.site-footer').count(), 0, `${meta.slug}: no site footer`)
    const text = await page.evaluate(() => document.body.innerText)
    assert.ok(text.length > 500, `${meta.slug}: page rendered`)
    for (const word of ['Menefee', 'doi.org', 'zenodo', 'Zenodo']) assert.ok(!text.includes(word), `${meta.slug}: shows "${word}"`)
    assert.ok((await page.content()).includes('noindex'), `${meta.slug}: noindex`)
  }
  const home = await open(browser, `${BASE}#catalogue`)
  const homeText = await home.page.evaluate(() => document.body.innerText)
  for (const term of terms) assert.ok(!homeText.includes(term), `catalogue shows "${term}"`)
  console.log(`check-unlisted: ok (${metas.length} page, ${seen.size} root chunks scanned)`)
} finally { await browser.close(); stop() }
