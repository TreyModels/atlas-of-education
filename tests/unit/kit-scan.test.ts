import { test } from 'node:test'
import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'

// Point the scanner at a temp terms file so results do not depend on the local _inputs/ file.
const dir = mkdtempSync(join(tmpdir(), 'kit-scan-test-'))
const termsFile = join(dir, 'scan-terms.txt')
writeFileSync(termsFile, '# test terms\nzorbular\n')
process.env.ATLAS_SCAN_TERMS = termsFile

const { scanText, scanFile, scanName, loadScanTerms } = await import('../../scripts/lib/scan.mjs')
const { buildKit } = await import('../../scripts/build-kit.mjs')

test.after(() => rmSync(dir, { recursive: true, force: true }))

test('flags home and root paths', () => {
  assert.equal(scanText('saved to /Users/x/data.csv').length, 1)
  assert.equal(scanText('cd /root/run').length, 1)
})
test('flags emails but not noreply addresses', () => {
  assert.equal(scanText('contact me@gmail.com').length, 1)
  assert.deepEqual(scanText('Co-Authored-By: bot <noreply@anthropic.com>'), [])
  assert.deepEqual(scanText('see icon@2x.png'), [])
})
test('flags sk- keys', () => {
  assert.equal(scanText('key = "sk-abc123def456ghi789jkl"').length, 1)
  assert.deepEqual(scanText('pip install scikit-learn'), [])
})
test('flags a term from the scan-terms file and extra terms, whole word, any case', () => {
  assert.deepEqual(loadScanTerms(), ['zorbular'])
  assert.equal(scanText('ran on Zorbular overnight').length, 1)
  assert.deepEqual(scanText('zorbulars are fine'), [])
  assert.equal(scanText('reviewed by quillmate', ['quillmate']).length, 1)
})
test('passes clean text', () => {
  assert.deepEqual(scanText('The model ran 342 settings.\nMedian gap: 25 points.'), [])
})
test('flags .DS_Store and .git/ names', () => {
  assert.ok(scanName('data/.DS_Store').length > 0)
  assert.ok(scanName('.git/config').length > 0)
  assert.deepEqual(scanName('data/results.csv'), [])
})
test('flags a .docx with tracked changes', () => {
  const work = join(dir, 'docx')
  mkdirSync(join(work, 'word'), { recursive: true })
  writeFileSync(join(work, 'word', 'document.xml'), '<w:document><w:body><w:p><w:ins w:id="1"><w:r><w:t>new</w:t></w:r></w:ins></w:p></w:body></w:document>')
  execFileSync('zip', ['-q', '-X', join(dir, 'tracked.docx'), 'word/document.xml'], { cwd: work })
  assert.ok(scanFile(join(dir, 'tracked.docx')).some((v: string) => v.includes('tracked changes')))
})

function makeKit(name: string, extra: Record<string, string> = {}) {
  const src = join(dir, name)
  mkdirSync(src, { recursive: true })
  const files: Record<string, string> = {
    'README.md': '# Test kit\n', 'AI_PROMPT.md': 'Run `python verify.py`.\n', 'EXPECTED.json': '{"gap": 25}\n',
    'verify.py': 'print("ok")\n', 'requirements.txt': 'numpy==2.1.0\n', ...extra,
  }
  for (const [to, body] of Object.entries(files)) writeFileSync(join(src, to.replace(/\//g, '_')), body)
  const manifest = { slug: 'test-kit', version: 'v1', sourceRepo: 'atlas-of-education', sourceCommit: 'abc1234',
    files: Object.keys(files).map(to => ({ from: join(src, to.replace(/\//g, '_')), to })) }
  writeFileSync(join(src, 'manifest.json'), JSON.stringify(manifest))
  return join(src, 'manifest.json')
}

test('buildKit is reproducible and refuses to overwrite', () => {
  const manifest = makeKit('kit-ok', { 'data/results.csv': 'a,b\n1,2\n' })
  const a = buildKit(manifest, { outDir: join(dir, 'out-a') })
  const b = buildKit(manifest, { outDir: join(dir, 'out-b') })
  assert.equal(a.hash, b.hash)
  assert.match(readFileSync(a.sha256File, 'utf8'), new RegExp(`^${a.hash}  test-kit-v1\\.zip\\n$`))
  assert.throws(() => buildKit(manifest, { outDir: join(dir, 'out-a') }), /refusing to overwrite/)
})
test('buildKit fails on scan violations and missing required files', () => {
  assert.throws(() => buildKit(makeKit('kit-bad', { 'notes.md': 'see /Users/x\n' }), { outDir: join(dir, 'out-c') }), /violation/)
  const manifest = makeKit('kit-missing')
  const parsed = JSON.parse(readFileSync(manifest, 'utf8'))
  parsed.files = parsed.files.filter((f: { to: string }) => f.to !== 'verify.py')
  writeFileSync(manifest, JSON.stringify(parsed))
  assert.throws(() => buildKit(manifest, { outDir: join(dir, 'out-d') }), /verify\.py/)
})
