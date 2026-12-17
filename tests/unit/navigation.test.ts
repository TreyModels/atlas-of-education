import { test } from 'node:test'
import assert from 'node:assert/strict'
import { resolveRoute } from '../../src/lib/navigation.ts'

test('slug page with no hash opens its project', () => {
  assert.deepEqual(resolveRoute('', 'guangzhou'), { route: 'guangzhou', section: '' })
})
test('a route hash wins over the slug', () => {
  assert.deepEqual(resolveRoute('#catalogue', 'guangzhou'), { route: 'catalogue', section: '' })
})
test('a section-only hash stays on the slug project', () => {
  assert.deepEqual(resolveRoute('#main-content', 'guangzhou'), { route: 'guangzhou', section: 'main-content' })
})
test('home/section on the root page', () => {
  assert.deepEqual(resolveRoute('#home/method', null), { route: '', section: 'method' })
})
test('plain route on the root page', () => {
  assert.deepEqual(resolveRoute('#china', null), { route: 'china', section: '' })
})
test('route/section on a slug page keeps both', () => {
  assert.deepEqual(resolveRoute('#guangzhou/method', 'guangzhou'), { route: 'guangzhou', section: 'method' })
})
