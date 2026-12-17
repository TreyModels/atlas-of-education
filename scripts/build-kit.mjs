#!/usr/bin/env node
// Builds a reproducible, privacy-scanned kit zip.
//
//   node scripts/build-kit.mjs kits/<slug>/manifest.json [--out-dir public/kits]
//
// Manifest: { "slug", "version", "sourceRepo", "sourceCommit", "files": [{ "from", "to" }] }
// - `from` is absolute or repo-relative; the list is an allowlist (no globbing, no directories).
// - `to` is the path inside the zip. README.md, AI_PROMPT.md, EXPECTED.json, verify.py and
//   requirements.txt (pinned with ==) are required at the zip root.
// Output: <out-dir>/<slug>-<version>.zip and .sha256. An existing output is never overwritten.
// The zip is reproducible: sorted entries, no directory entries, mode 644, every mtime
// 2026-01-01T00:00:00Z, no extra attributes (zip -X -D). A KIT_MANIFEST.json with the source repo,
// commit and per-file SHA-256 is added. Fails if any file has scan violations or the zip is > 10 MB.
// Exception: in AI_PROMPT.md, private terms that already appear in the public kits/AI_PROMPT.template.md
// (the harness names) are allowed; generic patterns still apply there.
import { execFileSync } from 'node:child_process'
import { createHash } from 'node:crypto'
import { chmodSync, copyFileSync, existsSync, mkdirSync, mkdtempSync, readFileSync, renameSync, rmSync, statSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { dirname, isAbsolute, join, posix, resolve } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { loadScanTerms, scanFile, scanText } from './lib/scan.mjs'

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), '..')
export const REQUIRED_FILES = ['README.md', 'AI_PROMPT.md', 'EXPECTED.json', 'verify.py', 'requirements.txt']
export const MAX_BYTES = 10 * 1024 * 1024
const GENERATED = 'KIT_MANIFEST.json'
const sha256 = buffer => createHash('sha256').update(buffer).digest('hex')

/** Returns a list of problems with the manifest (empty when valid). */
export function validateManifest(manifest, root = repoRoot) {
  const errors = []
  for (const key of ['slug', 'version', 'sourceRepo', 'sourceCommit']) {
    if (typeof manifest?.[key] !== 'string' || !manifest[key]) errors.push(`manifest.${key} must be a non-empty string`)
  }
  if (manifest?.slug && !/^[a-z0-9][a-z0-9-]*$/.test(manifest.slug)) errors.push('manifest.slug must match [a-z0-9-]')
  if (manifest?.version && !/^[A-Za-z0-9][A-Za-z0-9._-]*$/.test(manifest.version)) errors.push('manifest.version must match [A-Za-z0-9._-]')
  if (!Array.isArray(manifest?.files) || manifest.files.length === 0) { errors.push('manifest.files must be a non-empty array'); return errors }
  const seen = new Set()
  for (const [i, file] of manifest.files.entries()) {
    const { from, to } = file ?? {}
    if (typeof from !== 'string' || typeof to !== 'string' || !from || !to) { errors.push(`files[${i}] needs string from and to`); continue }
    const norm = posix.normalize(to)
    if (to.includes('\\') || norm !== to || to.startsWith('/') || to.startsWith('../') || to === '..' || to.endsWith('/')) errors.push(`files[${i}].to "${to}" must be a clean relative file path`)
    if (to === GENERATED) errors.push(`files[${i}].to "${to}" is reserved`)
    if (seen.has(to)) errors.push(`files[${i}].to "${to}" is listed twice`)
    seen.add(to)
    const src = isAbsolute(from) ? from : resolve(root, from)
    if (/[*?[\]]/.test(from)) errors.push(`files[${i}].from "${from}" looks like a glob; list files explicitly`)
    else if (!existsSync(src)) errors.push(`files[${i}].from "${from}" does not exist`)
    else if (!statSync(src).isFile()) errors.push(`files[${i}].from "${from}" is not a regular file`)
  }
  for (const name of REQUIRED_FILES) if (!seen.has(name)) errors.push(`missing required file at zip root: ${name}`)
  return errors
}

function contentErrors(manifest, root) {
  const errors = []
  const byTo = Object.fromEntries(manifest.files.map(f => [f.to, isAbsolute(f.from) ? f.from : resolve(root, f.from)]))
  try { JSON.parse(readFileSync(byTo['EXPECTED.json'], 'utf8')) } catch (e) { errors.push(`EXPECTED.json is not valid JSON: ${e.message}`) }
  readFileSync(byTo['requirements.txt'], 'utf8').split(/\r?\n/).forEach((line, i) => {
    const req = line.replace(/#.*/, '').trim()
    if (req && !req.startsWith('-') && !/==/.test(req)) errors.push(`requirements.txt line ${i + 1} is not pinned with ==: "${req}"`)
  })
  return errors
}

/**
 * Builds the kit. Returns { zip, sha256File, bytes, hash }. Throws an Error whose message lists
 * every problem when validation or the scan fails.
 */
export function buildKit(manifestPath, { root = repoRoot, outDir = join(root, 'public', 'kits'), extraTerms = [] } = {}) {
  const manifest = JSON.parse(readFileSync(manifestPath, 'utf8'))
  const errors = validateManifest(manifest, root)
  if (errors.length) throw new Error('manifest invalid:\n  ' + errors.join('\n  '))
  const content = contentErrors(manifest, root)
  if (content.length) throw new Error('kit contents invalid:\n  ' + content.join('\n  '))

  const base = `${manifest.slug}-${manifest.version}`
  const zipPath = join(outDir, base + '.zip')
  const shaPath = join(outDir, base + '.sha256')
  for (const p of [zipPath, shaPath]) if (existsSync(p)) throw new Error(`refusing to overwrite existing ${p}`)

  const files = manifest.files.map(f => ({ to: f.to, src: isAbsolute(f.from) ? f.from : resolve(root, f.from) }))
    .sort((a, b) => (a.to < b.to ? -1 : a.to > b.to ? 1 : 0))
  const kitManifest = JSON.stringify({
    slug: manifest.slug, version: manifest.version, sourceRepo: manifest.sourceRepo, sourceCommit: manifest.sourceCommit,
    files: files.map(f => ({ path: f.to, sha256: sha256(readFileSync(f.src)) })),
  }, null, 2) + '\n'

  // AI_PROMPT.md may name the harnesses that the committed public template already names.
  const template = join(root, 'kits', 'AI_PROMPT.template.md')
  const templateText = existsSync(template) ? readFileSync(template, 'utf8').toLowerCase() : ''
  const promptAllow = [...loadScanTerms(), ...extraTerms].filter(t => templateText.includes(t.toLowerCase()))
  const violations = files.flatMap(f => scanFile(f.src, extraTerms, { name: f.to, allowTerms: f.to === 'AI_PROMPT.md' ? promptAllow : [] }))
  for (const v of scanText(kitManifest, extraTerms)) violations.push(`${GENERATED}: ${v}`)
  if (violations.length) throw new Error(`scan found ${violations.length} violation(s):\n  ` + violations.join('\n  '))

  const stage = mkdtempSync(join(process.env.KIT_TMPDIR || tmpdir(), 'atlas-kit-'))
  try {
    const entries = [...files.map(f => f.to), GENERATED].sort()
    for (const f of files) {
      const dest = join(stage, 'kit', f.to)
      mkdirSync(dirname(dest), { recursive: true })
      copyFileSync(f.src, dest)
    }
    writeFileSync(join(stage, 'kit', GENERATED), kitManifest)
    const env = { ...process.env, TZ: 'UTC' }
    for (const e of entries) {
      chmodSync(join(stage, 'kit', e), 0o644)
      execFileSync('touch', ['-t', '202601010000', join(stage, 'kit', e)], { env })
    }
    const tmpZip = join(stage, base + '.zip')
    execFileSync('zip', ['-X', '-D', '-q', tmpZip, '-@'], { cwd: join(stage, 'kit'), env, input: entries.join('\n') + '\n' })
    const bytes = statSync(tmpZip).size
    if (bytes > MAX_BYTES) throw new Error(`zip is ${bytes} bytes, over the ${MAX_BYTES}-byte limit`)
    const hash = sha256(readFileSync(tmpZip))
    mkdirSync(outDir, { recursive: true })
    if (existsSync(zipPath) || existsSync(shaPath)) throw new Error(`refusing to overwrite existing ${zipPath}`)
    try { renameSync(tmpZip, zipPath) } catch { copyFileSync(tmpZip, zipPath) }
    writeFileSync(shaPath, `${hash}  ${base}.zip\n`)
    return { zip: zipPath, sha256File: shaPath, bytes, hash }
  } finally {
    rmSync(stage, { recursive: true, force: true })
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  const args = process.argv.slice(2)
  const outIndex = args.indexOf('--out-dir')
  const outDir = outIndex >= 0 ? resolve(args.splice(outIndex, 2)[1]) : undefined
  if (args.length !== 1) {
    console.error('usage: node scripts/build-kit.mjs kits/<slug>/manifest.json [--out-dir DIR]')
    process.exit(2)
  }
  try {
    const result = buildKit(resolve(args[0]), outDir ? { outDir } : {})
    console.log(`build-kit: wrote ${result.zip}`)
    console.log(`build-kit: ${result.bytes} bytes, sha256 ${result.hash}`)
  } catch (e) {
    console.error('build-kit: FAIL ' + e.message)
    process.exit(1)
  }
}
