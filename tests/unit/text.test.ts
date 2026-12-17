import { test } from 'node:test'
import assert from 'node:assert/strict'
import { chromeText, pick } from '../../src/projects/text.ts'

test('pick falls back to English when there is no translation', () => {
  assert.deepEqual(pick({ en: 'a' }, 'zh-Hans'), { value: 'a', fallback: true })
  assert.deepEqual(pick({ en: 'a', zh: '甲' }, 'zh-Hans'), { value: '甲', fallback: false })
  assert.deepEqual(pick({ en: 'a', zh: '甲' }, 'fr'), { value: 'a', fallback: true })
  assert.deepEqual(pick({ en: 'a' }, 'en'), { value: 'a', fallback: false })
})
test('chrome strings translate and unknown ones pass through', () => {
  assert.equal(chromeText('All projects', 'zh-Hans'), '全部项目')
  assert.equal(chromeText('Unknown', 'zh-Hans'), 'Unknown')
  assert.equal(chromeText('All projects', 'en'), 'All projects')
})
