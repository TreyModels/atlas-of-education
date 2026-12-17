// Project page template check against the _example fixture. Run after `npm run build`.
import assert from 'node:assert/strict'
import { BASE, launch, open, serve } from './lib/browser.mjs'

const ORDER = ['Why is this a question?', 'What others found', 'How the model works', 'If you assume…', 'Why it matters', 'What we’re unsure about', 'Run it yourself', 'Explore', 'Read more', 'What changed']
const stop = await serve(); const browser = await launch()
try {
  const { page, failed, errors } = await open(browser, `${BASE}_example/`)
  await page.waitForSelector('.project-page h1')
  assert.deepEqual(failed, [], 'failed requests'); assert.deepEqual(errors, [], 'console errors')
  assert.equal(await page.locator('h1').innerText(), 'Do bigger classes lower test scores?')
  const headings = await page.locator('.project-page section > h2').allInnerTexts()
  assert.deepEqual(headings, ORDER, 'section order')
  const badged = await page.locator('[data-world][data-closest="true"]').getAttribute('data-world')
  assert.equal(badged, 'adjust', 'closest badge on world 2')
  assert.equal(await page.getByText('Closest to what we see').count(), 1)
  assert.ok(await page.getByText('Matching the real numbers does not prove an assumption is true; other assumptions might match too.').isVisible(), 'caveat')
  assert.ok(await page.locator('.claim-tag').count() >= 2, 'claim tags')
  assert.equal(await page.locator('.reality-line').count(), 1, 'one observed line across worlds')
  assert.equal(await page.getByText('This page is in English for now.').count(), 0, 'no fallback note in English')
  await page.close()

  // Chinese: chrome in Chinese, untranslated body in English, one fallback note.
  const zh = await open(browser, `${BASE}_example/?lang=zh-Hans`)
  await zh.page.waitForSelector('.project-page h1')
  assert.equal(await zh.page.locator('h1').innerText(), '大班会降低考试成绩吗？')
  assert.ok(await zh.page.getByText('本页暂只有英文版。').isVisible(), 'zh fallback note')
  assert.ok(await zh.page.getByText('Parents see crowded rooms').isVisible(), 'body falls back to English')
  assert.ok((await zh.page.locator('.project-header').innerText()).includes('全部项目'), 'header in Chinese')
  assert.equal(await zh.page.evaluate(() => document.documentElement.lang), 'zh-Hans')

  // Mobile: no sideways scroll.
  const mobile = await open(browser, `${BASE}_example/`, { viewport: { width: 375, height: 812 } })
  await mobile.page.waitForSelector('.project-page h1')
  assert.ok(await mobile.page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), 'no horizontal scroll at 375px')
  console.log('check-project-page: ok')
} finally { await browser.close(); stop() }
