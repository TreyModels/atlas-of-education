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
  // Guangzhou: real page, exact dot counts from stored medians, old routes still work.
  const gz = await open(browser, `${BASE}guangzhou/`, { reducedMotion: 'reduce' })
  await gz.page.waitForSelector('.project-page h1')
  assert.deepEqual(gz.failed, [], 'guangzhou failed requests'); assert.deepEqual(gz.errors, [], 'guangzhou console errors')
  assert.equal(await gz.page.locator('[data-world="poorest"] .agent-flow').getAttribute('data-counts'), '44,56')
  assert.equal(await gz.page.locator('[data-world="richest"] .agent-flow').getAttribute('data-counts'), '90,10')
  assert.equal(await gz.page.locator('[data-world][data-closest="true"]').getAttribute('data-world'), 'weak-buy-less')
  assert.deepEqual(await gz.page.locator('.project-page section > h2').allInnerTexts(), ORDER.filter(h => h !== 'Run it yourself'), 'guangzhou section order')
  // Pinnacle Point: mechanism-only worlds (no closest badge), exact stored counts in the Hero,
  // the 12 Dec corrections, uncalibrated model years, and no link to the superseded Pinnacle site.
  const pp = await open(browser, `${BASE}pinnacle-point/`, { reducedMotion: 'reduce' })
  await pp.page.waitForSelector('.project-page h1')
  assert.deepEqual(pp.failed, [], 'pinnacle failed requests'); assert.deepEqual(pp.errors, [], 'pinnacle console errors')
  assert.ok((await pp.page.locator('h1').innerText()).startsWith('Why did early signs of modern behavior'), 'pinnacle h1')
  assert.deepEqual(await pp.page.locator('.project-page section > h2').allInnerTexts(), ORDER.filter(h => h !== 'Run it yourself'), 'pinnacle section order')
  assert.equal(await pp.page.locator('[data-world="teach-2"] .agent-flow').getAttribute('data-counts'), '0,100', 'teaching 2x: 0 of 100 keep')
  assert.equal(await pp.page.locator('[data-world="teach-3"] .agent-flow').getAttribute('data-counts'), '96,4', 'teaching 3x: 96 of 100 keep')
  assert.deepEqual(await pp.page.locator('.scenarios [data-world]').evaluateAll(nodes => nodes.map(node => node.getAttribute('data-world'))), ['steps-4', 'steps-5', 'steps-6', 'steps-6-reuse'], 'E3 worlds')
  assert.equal(await pp.page.locator('[data-closest="true"]').count(), 0, 'no closest badge without an observed target')
  assert.equal(await pp.page.locator('.reality-line').count(), 0, 'no observed line')
  assert.equal(await pp.page.locator('.corrections li').count(), 7, 'seven corrections')
  assert.equal(await pp.page.locator('.corrections s', { hasText: '76%' }).count(), 1, 'old P9 figure struck through')
  const ppText = await pp.page.evaluate(() => document.body.innerText)
  assert.ok(ppText.includes('not calibrated to real dates'), 'model years labeled uncalibrated')
  assert.ok(!ppText.includes('De Vynck') && !ppText.includes('Bliege Bird'), 'disputed shellfish citation hidden')
  assert.equal(await pp.page.locator('a[href*="github.io/pinnacle-point-models"]').count(), 0, 'no link to the Pinnacle site')
  const ppRead = await pp.page.locator('section', { has: pp.page.locator('h2', { hasText: 'Read more' }) }).locator('a').evaluateAll(nodes => nodes.map(node => node.getAttribute('href')))
  assert.ok(ppRead.length > 0 && ppRead.every(href => /^https:\/\/github\.com\/TreyModels\/pinnacle-point-models\/blob\/[0-9a-f]{40}\/results\/RESULTS_/.test(href)), 'read more links only to RESULTS files')
  const legacy = await open(browser, `${BASE}#story-shadow`)
  await legacy.page.waitForSelector('.project-page h1')
  assert.ok((await legacy.page.locator('h1').innerText()).startsWith('Why do able pupils'), '#story-shadow shows the new page')
  const classic = await open(browser, `${BASE}#story-shadow-classic`)
  await classic.page.waitForTimeout(1500)
  assert.equal(await classic.page.locator('.project-page').count(), 0, 'classic route shows the old view')
  assert.ok((await classic.page.evaluate(() => document.body.innerText)).includes('Guangzhou'), 'old view renders')
  console.log('check-project-page: ok')
} finally { await browser.close(); stop() }
