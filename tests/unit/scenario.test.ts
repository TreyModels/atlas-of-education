import { test } from 'node:test'
import assert from 'node:assert/strict'
import { closestWorld, gapText, noneClose } from '../../src/projects/scenario.ts'
import type { Num, Scenarios } from '../../src/projects/types.ts'

const src = { repo: 'r', commit: 'c', path: 'p', locator: 'l' }
const num = (value: number, unit?: string): Num => ({ value, display: String(value), unit, source: src })
const world = (id: string, value: number) => ({ id, assumption: { en: id }, result: num(value), tag: 'sim' as const })
const target = (worlds: ReturnType<typeof world>[], observed = 13): Scenarios => ({ mode: 'observed-target', outcome: { en: 'o' }, observed: num(observed), worlds })

test('closest world is the nearest to observed', () => assert.equal(closestWorld(target([world('a', 10), world('b', 14)])), 'b'))
test('ties go to the first world', () => assert.equal(closestWorld(target([world('a', 12), world('b', 14)])), 'a'))
test('mechanism-only has no closest world', () => assert.equal(closestWorld({ mode: 'mechanism-only', outcome: { en: 'o' }, worlds: [world('a', 1)] }), null))
test('none close when every gap exceeds half the observed value', () => {
  assert.equal(noneClose(target([world('a', 1), world('b', 30)])), true)
  assert.equal(noneClose(target([world('a', 10)])), false)
})
test('gap text in plain words', () => {
  assert.equal(gapText(world('a', 13.4), num(13, 'points')), '0.4 points above what we see')
  assert.equal(gapText(world('a', 10), num(13)), '3 below what we see')
})
