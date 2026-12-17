// The entry chunk stays small: models, translations and heavy views load on demand.
// Baseline before code splitting (17 Dec 2026): entry chunk 6,622,732 bytes.
import assert from 'node:assert/strict'
import { readdirSync, readFileSync, statSync } from 'node:fs'
import { join, resolve } from 'node:path'

const dist = resolve(import.meta.dirname, '../dist')
const BASELINE = 6_622_732
const entryName = readFileSync(join(dist, 'index.html'), 'utf8').match(/<script type="module"[^>]*src="[^"]*assets\/([^"]+\.js)"/)[1]
const entry = join(dist, 'assets', entryName)
const size = statSync(entry).size
const text = readFileSync(entry, 'utf8')
const chunks = readdirSync(join(dist, 'assets')).filter(name => name.endsWith('.js'))
assert.ok(size < BASELINE * 0.5, `entry chunk ${size} bytes is not under half the baseline`)
assert.ok(!text.includes('AngkorInstitutionData'), 'model data is in the entry chunk')
assert.ok(!text.includes('简体中文的') && !text.includes('"zh-Hans":"'), 'translation dictionary is in the entry chunk')
assert.ok(chunks.length >= 5, `only ${chunks.length} JS chunks`)
console.log(`check-bundle: ok (entry ${(size / 1024).toFixed(0)} KB, ${chunks.length} chunks)`)
