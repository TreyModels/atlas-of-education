// Animation kit checks on the _example fixture Hero. Run after `npm run build`.
import assert from 'node:assert/strict'
import { BASE, launch, open, serve } from './lib/browser.mjs'

const DISPLAYS = ['25%', '75%', '60%', '40%', '10 points', '14 points']
const countRaf = () => { window.__raf = 0; const raf = window.requestAnimationFrame.bind(window); window.requestAnimationFrame = callback => { window.__raf++; return raf(callback) } }
const stop = await serve(); const browser = await launch()
try {
  // Reduced motion: end state at once, no animation frames, numbers present, a play control.
  const reduced = await open(browser, `${BASE}_example/`, { reducedMotion: 'reduce' })
  await reduced.page.waitForSelector('.agent-flow')
  await reduced.page.evaluate(countRaf)
  await reduced.page.waitForTimeout(2000)
  assert.equal(await reduced.page.evaluate(() => window.__raf), 0, 'no requestAnimationFrame under reduced motion')
  const text = await reduced.page.evaluate(() => document.querySelector('.project-hero').textContent)
  for (const display of DISPLAYS) assert.ok(text.includes(display), `shows ${display}`)
  assert.ok(await reduced.page.locator('.anim-control').count() >= 1, 'play control')
  assert.equal(await reduced.page.locator('[data-world="a"] .agent-flow').getAttribute('data-counts'), '100,300', 'exact counts at the gates')
  assert.ok(await reduced.page.locator('.step-diagram li.is-lit').count() === 3, 'all steps lit')
  await reduced.context.close()

  // Normal motion: it plays, then ends on the same exact counts.
  const moving = await open(browser, `${BASE}_example/`)
  await moving.page.waitForSelector('.agent-flow')
  await moving.page.waitForFunction(() => document.querySelector('[data-world="a"] .agent-flow')?.dataset.counts === '100,300', null, { timeout: 15000 })
  assert.deepEqual(moving.errors, [], 'console errors')
  await moving.context.close()

  // Phone: no sideways scroll, worlds stack, little layout shift.
  const phone = await open(browser, `${BASE}_example/`, { viewport: { width: 375, height: 812 } })
  await phone.page.addInitScript(() => {})
  await phone.page.waitForSelector('.agent-flow')
  assert.ok(await phone.page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), 'no horizontal scroll')
  const tops = await phone.page.locator('.synced-world').evaluateAll(nodes => nodes.map(node => node.offsetTop))
  assert.notEqual(tops[0], tops[1], 'worlds stack on a phone')
  await phone.context.close()

  const cls = await open(browser, `${BASE}_example/`, { viewport: { width: 375, height: 812 } })
  await cls.page.evaluate(() => { window.__cls = 0; new PerformanceObserver(list => { for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.__cls += entry.value }).observe({ type: 'layout-shift', buffered: true }) })
  await cls.page.mouse.wheel(0, 900); await cls.page.waitForTimeout(1500)
  const shift = await cls.page.evaluate(() => window.__cls)
  assert.ok(shift < 0.05, `layout shift ${shift.toFixed(3)} < 0.05`)
  console.log(`check-anim: ok (CLS ${shift.toFixed(3)})`)
} finally { await browser.close(); stop() }
