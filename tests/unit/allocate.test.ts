import { test } from 'node:test'
import assert from 'node:assert/strict'
import { allocate } from '../../src/components/anim/allocate.ts'

test('allocate gives exact counts that sum to the total', () => {
  assert.deepEqual(allocate([0.25, 0.75], 400), [100, 300])
  assert.deepEqual(allocate([0.443, 0.351, 0.206], 100), [44, 35, 21])
  const counts = allocate([1, 1, 1], 100)
  assert.equal(counts.reduce((a, b) => a + b, 0), 100)
  assert.deepEqual(counts, [34, 33, 33])
})
