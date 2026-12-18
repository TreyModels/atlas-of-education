// Per-project pages boot correctly under <base>: assets load, relative links resolve
// against the site root, in-page section links keep the project path, and a route
// hash wins over the page's own project. Run after `npm run build`.
import assert from 'node:assert/strict'
import { BASE, launch, open, serve } from './lib/browser.mjs'

const stop = await serve(); const browser = await launch()
try {
  const slug = `${BASE}_example/`
  const { page, failed, errors } = await open(browser, slug)
  assert.deepEqual(failed.filter(url => url.includes('/assets/')), [], 'assets load on a project page')
  assert.deepEqual(errors, [], 'no console errors')
  const href = await page.evaluate(() => { const a = document.createElement('a'); a.href = 'research/index.html'; return new URL(a.href).pathname })
  assert.equal(href, `${BASE}research/index.html`, 'relative links resolve against the site root')
  await page.locator('a.skip-link').focus(); await page.keyboard.press('Enter')
  assert.equal(new URL(page.url()).pathname, slug, 'skip link stays on the project page')
  const catalogue = await open(browser, `${slug}#catalogue`)
  assert.equal(await catalogue.page.evaluate(() => document.title.startsWith('Atlas of Models') || document.title.includes('Atlas of Models')), true, 'route hash wins over the project')
  const root = await open(browser, BASE)
  assert.deepEqual(root.failed, [], 'root page has no failed requests')
  const zh = await open(browser, `${BASE}?lang=zh-Hans`)
  await zh.page.waitForFunction(() => /[\u4e00-\u9fff]{4,}/.test(document.querySelector('nav')?.textContent ?? ''), null, { timeout: 10000 })
  assert.ok(await root.page.locator('nav').count() > 0, 'root page renders navigation')
  console.log('check-slug-boot: ok')
} finally { await browser.close(); stop() }
