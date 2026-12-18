// Unlisted pages are reachable at their own URL but leave no trace on the main site:
// none of their terms in any chunk the root page can load, in the root HTML or the sitemap;
// the page itself shows no footer, name or DOI. Run after `npm run build`.
import assert from 'node:assert/strict'
import { existsSync, readdirSync, readFileSync } from 'node:fs'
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
// Generic interface words the main site's own code uses (Models, Current…) may appear in both.
const mainSource = readdirSync(join(root, 'src'), { recursive: true }).filter(file => /\.tsx?$/.test(file) && !file.startsWith('unlisted')).map(file => readFileSync(join(root, 'src', file), 'utf8')).join('\n')
// The page's own sentences (and their translations) must not ship in any chunk the root page can load.
const sentences = metas.flatMap(meta => {
  const file = join(root, 'src/unlisted', meta.slug, 'translations.json')
  if (!existsSync(file)) return []
  const dictionary = JSON.parse(readFileSync(file, 'utf8'))
  // retired.json: texts that described this page on the old main site (labels, summaries, statuses). None may return.
  const retiredFile = join(root, 'src/unlisted', meta.slug, 'retired.json')
  const retired = existsSync(retiredFile) ? JSON.parse(readFileSync(retiredFile, 'utf8')).map(text => [text, {}]) : []
  return [...Object.entries(dictionary), ...retired].filter(([key]) => !mainSource.includes(key)).flatMap(([key, values]) => [key, ...Object.values(values)]).filter(text => typeof text === 'string' && text.length >= 24)
})
const leaks = []
for (const name of seen) { const text = readFileSync(join(dist, 'assets', name), 'utf8'); for (const sentence of sentences) if (text.includes(sentence) || text.includes(JSON.stringify(sentence).slice(1, -1))) { leaks.push(`unlisted page text in assets/${name}: ${sentence.slice(0, 40)}…`); break } }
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
    const offPage = await page.evaluate(slug => [...document.querySelectorAll('a[href]')].map(link => new URL(link.href)).filter(url => url.origin === location.origin && !url.pathname.includes(`/${slug}/`)).map(url => url.href), meta.slug)
    assert.deepEqual(offPage, [], `${meta.slug}: links back into the main site`)
    for (const word of ['Menefee', 'doi.org', 'zenodo', 'Zenodo']) assert.ok(!text.includes(word), `${meta.slug}: shows "${word}"`)
    assert.ok((await page.content()).includes('noindex'), `${meta.slug}: noindex`)
  }
  const home = await open(browser, `${BASE}#catalogue`)
  const homeText = await home.page.evaluate(() => document.body.innerText)
  for (const term of terms) assert.ok(!homeText.includes(term), `catalogue shows "${term}"`)
  console.log(`check-unlisted: ok (${sentences.length} page sentences, ${metas.length} page, ${seen.size} root chunks scanned)`)
} finally { await browser.close(); stop() }
