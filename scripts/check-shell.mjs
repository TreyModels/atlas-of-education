// Site shell: the light home page and shelves load without model code, sections are in order,
// the full app still opens for model routes and old home-section links. Run after a build.
import assert from 'node:assert/strict'
import { BASE, launch, open, serve } from './lib/browser.mjs'

const stop = await serve(); const browser = await launch()
try {
  const home = await open(browser, BASE)
  await home.page.waitForSelector('.home-intro h1')
  assert.deepEqual(home.failed, [], 'home: failed requests'); assert.deepEqual(home.errors, [], 'home: console errors')
  const loaded = await home.page.evaluate(() => performance.getEntriesByType('resource').map(entry => ({ name: entry.name, size: entry.encodedBodySize || entry.transferSize || 0 })))
  const heavy = loaded.filter(entry => entry.name.endsWith('.js') && entry.size > 400_000)
  assert.deepEqual(heavy.map(entry => entry.name), [], 'home loads no large model chunk')
  const order = await home.page.locator('.home > header h1, .home > section h2').allInnerTexts()
  assert.ok(order[0].startsWith('Questions about schools'), 'mission first')
  assert.ok(order[1].startsWith('Why do able pupils'), 'Guangzhou second')
  const shelfHeads = ['Research with results', 'Experimental', 'Teaching', 'What didn’t work', 'Run any of these yourself', 'Why I model']
  const rest = order.filter(text => shelfHeads.includes(text))
  assert.deepEqual(rest, shelfHeads, 'shelves, kit and about in order')
  assert.ok(await home.page.locator('[data-world="poorest"] .agent-flow').count() === 1, 'Guangzhou hero on home')
  for (const label of ['Home', 'Guangzhou', 'Research', 'Experimental', 'Teaching', 'What didn’t work', 'Everything', 'About'])
    assert.equal(await home.page.locator('.site-nav a', { hasText: label }).count() >= 1, true, `nav has ${label}`)

  const shelf = await open(browser, `${BASE}#shelf-teaching`)
  await shelf.page.waitForSelector('.shelf-page h1')
  assert.equal(await shelf.page.locator('h1').innerText(), 'Teaching')
  assert.ok(await shelf.page.locator('.entry-list li').count() >= 3, 'teaching entries')

  const model = await open(browser, `${BASE}#story-angkor`)
  await model.page.waitForSelector('.desktop-rail', { timeout: 20000 })
  assert.deepEqual(model.errors, [], 'model route: console errors')
  const library = await open(browser, `${BASE}#home/education-models`)
  await library.page.waitForSelector('#education-models', { timeout: 20000 })

  // Hash navigation from the light site into the full app and back.
  await home.page.evaluate(() => { location.hash = 'story-angkor' })
  await home.page.waitForSelector('.desktop-rail', { timeout: 20000 })
  await home.page.evaluate(() => { location.hash = '' })
  await home.page.waitForSelector('.home-intro h1')

  // With a <base> tag, a bare "#main-content" link would jump to the home page.
  const project = await open(browser, `${BASE}guangzhou/`)
  await project.page.waitForSelector('.project-page h1')
  await project.page.keyboard.press('Tab'); await project.page.keyboard.press('Enter')
  assert.ok((await project.page.evaluate(() => location.pathname)).endsWith('/guangzhou/'), 'skip link stays on the page')
  assert.equal(await project.page.evaluate(() => document.activeElement?.id), 'main-content', 'skip link moves focus')

  const phone = await open(browser, BASE, { viewport: { width: 375, height: 812 } })
  await phone.page.waitForSelector('.home-intro h1')
  assert.ok(await phone.page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), 'no sideways scroll on a phone')
  await phone.page.locator('.site-menu-button').click()
  assert.ok(await phone.page.locator('.site-nav a', { hasText: 'Teaching' }).isVisible(), 'menu opens on a phone')
  console.log(`check-shell: ok (${loaded.filter(entry => entry.name.endsWith('.js')).length} scripts on home)`)
} finally { await browser.close(); stop() }
