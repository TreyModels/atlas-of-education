// Privacy scan for files that go into public kits.
//
// Generic patterns live here. Private terms (names of servers, tools, reviewers, assistants)
// are never committed: they are read at runtime from the git-ignored file
// _inputs/scan-terms.txt (one term per line, # starts a comment). Override the path with
// ATLAS_SCAN_TERMS. When the file is absent (for example in CI), only the generic patterns run.
import { execFileSync } from 'node:child_process'
import { existsSync, readFileSync } from 'node:fs'
import { basename, dirname, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

const repoRoot = resolve(dirname(fileURLToPath(import.meta.url)), '..', '..')
export const DEFAULT_TERMS_FILE = resolve(repoRoot, '_inputs', 'scan-terms.txt')

const termCache = new Map()
/** Terms from a scan-terms file; [] when the file does not exist. */
export function loadScanTerms(file = process.env.ATLAS_SCAN_TERMS || DEFAULT_TERMS_FILE) {
  if (termCache.has(file)) return termCache.get(file)
  const terms = existsSync(file)
    ? readFileSync(file, 'utf8').split(/\r?\n/).map(line => line.replace(/#.*/, '').trim()).filter(Boolean)
    : []
  termCache.set(file, terms)
  return terms
}

const escapeRe = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
const lineOf = (text, index) => text.slice(0, index).split('\n').length
// Email-like strings whose "domain" is really a file name, e.g. icon@2x.png.
const fileLikeTld = /\.(png|jpe?g|gif|svg|webp|ico|css|js|mjs|ts|tsx|py|json|csv|md|txt|html?)$/i

const generic = [
  { label: 'home-directory path (/Users/)', re: /\/Users\//g },
  { label: 'root-directory path (/root/)', re: /\/root\//g },
  { label: 'API key (sk-...)', re: /\bsk-[A-Za-z0-9_-]{16,}/g },
  {
    label: 'email address', re: /[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}/g,
    skip: match => /noreply/i.test(match) || fileLikeTld.test(match),
  },
]

/**
 * Returns one violation string per finding ("line N: <what>"). Checks the generic patterns,
 * the private terms from the scan-terms file, and any extraTerms (whole-word, case-insensitive).
 * options.allowTerms lists terms to skip (case-insensitive); generic patterns always run.
 */
export function scanText(text, extraTerms = [], options = {}) {
  const violations = []
  for (const { label, re, skip } of generic) {
    for (const m of text.matchAll(re)) {
      if (skip?.(m[0])) continue
      violations.push(`line ${lineOf(text, m.index)}: ${label}`)
    }
  }
  const allow = new Set((options.allowTerms ?? []).map(t => t.toLowerCase()))
  const terms = [...new Set([...loadScanTerms(), ...extraTerms].filter(Boolean))].filter(t => !allow.has(t.toLowerCase()))
  for (const term of terms) {
    const re = new RegExp(`(?<![A-Za-z0-9])${escapeRe(term)}(?![A-Za-z0-9])`, 'gi')
    for (const m of text.matchAll(re)) violations.push(`line ${lineOf(text, m.index)}: private term "${term}"`)
  }
  return violations
}

/** Violations in a file or archive path name (not its contents). */
export function scanName(name, extraTerms = []) {
  const violations = []
  const parts = name.split(/[\\/]/)
  if (parts.includes('.DS_Store')) violations.push('name: .DS_Store file')
  if (parts.includes('.git') || /(^|[\\/])\.git[\\/]/.test(name)) violations.push('name: .git/ path')
  for (const v of scanText(basename(name), extraTerms)) violations.push('name: ' + v.replace(/^line \d+: /, ''))
  return violations
}

function unzipEntry(path, entry) {
  try { return execFileSync('unzip', ['-p', path, entry], { encoding: 'utf8', maxBuffer: 64 * 1024 * 1024 }) }
  catch { return null }
}
function unzipList(path) {
  try { return execFileSync('unzip', ['-Z1', path], { encoding: 'utf8' }).split('\n').filter(Boolean) }
  catch { return null }
}

/**
 * Scans one file. `options.name` is the name it will have in the kit (defaults to the path);
 * the name is checked for .DS_Store, .git/ and private terms. `options.allowTerms` skips those
 * terms in the contents of a plain-text file (used for the public AI prompt, which names harnesses). Contents are scanned as text
 * (binary files are read as latin1, so ASCII patterns still match). A .docx is unzipped: tracked
 * changes (w:ins / w:del in word/document.xml) and comments are flagged, and the document text and
 * properties are scanned. Nested archives are refused, because their contents would escape the allowlist.
 */
export function scanFile(path, extraTerms = [], options = {}) {
  const name = options.name ?? path
  const violations = scanName(name, extraTerms).map(v => `${name}: ${v}`)
  const add = list => { for (const v of list) violations.push(`${name}: ${v}`) }
  const textOptions = { allowTerms: options.allowTerms ?? [] }
  if (/\.(docx|docm|dotx)$/i.test(path)) {
    const entries = unzipList(path)
    const doc = entries && unzipEntry(path, 'word/document.xml')
    if (!entries || doc == null) return [...violations, `${name}: unreadable .docx`]
    if (/<w:(ins|del)\b/.test(doc)) violations.push(`${name}: .docx has tracked changes (w:ins/w:del)`)
    if (entries.includes('word/comments.xml')) violations.push(`${name}: .docx has comments`)
    add(scanText(doc.replace(/<[^>]+>/g, ' '), extraTerms))
    for (const meta of ['docProps/core.xml', 'docProps/app.xml']) {
      const xml = entries.includes(meta) ? unzipEntry(path, meta) : null
      if (xml) add(scanText(xml.replace(/<[^>]+>/g, ' '), extraTerms).map(v => `${meta} ${v}`))
    }
    return violations
  }
  if (/\.(zip|tar|tgz|gz|7z|rar|xlsx|pptx)$/i.test(path)) {
    return [...violations, `${name}: nested archive; list its files in the manifest instead`]
  }
  const buffer = readFileSync(path)
  const binary = buffer.subarray(0, 8000).includes(0)
  add(scanText(buffer.toString(binary ? 'latin1' : 'utf8'), extraTerms, textOptions))
  return violations
}
