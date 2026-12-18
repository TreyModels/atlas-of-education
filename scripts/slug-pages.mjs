// Writes one real index.html per project so every experiment has its own URL,
// title and link preview. Called from vite.config.ts after the public copy.
import { existsSync, mkdirSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { join, resolve } from 'node:path'

export const RESERVED = new Set(['assets', 'research', 'reference', 'guangzhou-explorer', 'kits', 'icons', 'fonts', 'engines'])
const ORIGIN = 'https://treymodels.github.io'

const esc = value => String(value).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;')

export function readMetas(projectsDir) {
  if (!existsSync(projectsDir)) return []
  return readdirSync(projectsDir, { withFileTypes: true })
    // Folders starting with _ are test fixtures, built only when ATLAS_FIXTURES=1.
    .filter(entry => entry.isDirectory() && existsSync(join(projectsDir, entry.name, 'meta.json')) && (!entry.name.startsWith('_') || process.env.ATLAS_FIXTURES === '1'))
    .map(entry => {
      const meta = JSON.parse(readFileSync(join(projectsDir, entry.name, 'meta.json'), 'utf8'))
      if (meta.slug !== entry.name) throw new Error(`meta.json slug "${meta.slug}" must match its folder "${entry.name}"`)
      return meta
    })
    .sort((a, b) => a.slug.localeCompare(b.slug))
}

export function headFor(meta, base) {
  const url = `${ORIGIN}${base}${meta.slug}/`
  return [
    `<base href="${esc(base)}">`,
    `<title>${esc(meta.title)}${meta.listed === false ? '' : ' · Atlas Worlds'}</title>`,
    `<meta name="description" content="${esc(meta.description)}">`,
    `<meta property="og:title" content="${esc(meta.title)}">`,
    `<meta property="og:description" content="${esc(meta.description)}">`,
    `<meta property="og:type" content="article">`,
    `<meta name="twitter:title" content="${esc(meta.title)}">`,
    `<meta name="twitter:description" content="${esc(meta.description)}">`,
    `<meta property="og:url" content="${esc(url)}">`,
    meta.ogImage ? `<meta property="og:image" content="${esc(ORIGIN + base + meta.ogImage)}">` : '',
    `<link rel="canonical" href="${esc(url)}">`,
    `<link rel="icon" type="image/png" href="icons/icon-192.png">`,
    `<meta name="atlas-route" content="${esc(meta.slug)}">`,
    meta.listed ? '' : `<meta name="robots" content="noindex,nofollow">`,
  ].filter(Boolean).join('\n    ')
}

/** Rewrites the root index.html into one page per project. Returns the slugs written. */
export function writeSlugPages(distDir, projectsDir, base) {
  const rootHtml = readFileSync(join(distDir, 'index.html'), 'utf8')
  const strip = (html, withImage) => html
    .replace(/<title>[\s\S]*?<\/title>\s*/i, '')
    .replace(/<meta\s+name="description"[^>]*>\s*/gi, '')
    .replace(/<meta\s+property="og:(type|title|description|url)"[^>]*>\s*/gi, '')
    .replace(/<meta\s+name="twitter:(title|description)"[^>]*>\s*/gi, '')
    .replace(withImage ? /<meta\s+(property="og:image[^"]*"|name="twitter:image")[^>]*>\s*/gi : /$^/, '')
  const metas = readMetas(projectsDir)
  const written = []
  for (const meta of metas) {
    if (!/^[a-z0-9][a-z0-9-]*$/.test(meta.slug) && !meta.slug.startsWith('_')) throw new Error(`Bad slug "${meta.slug}"`)
    if (RESERVED.has(meta.slug)) throw new Error(`Slug "${meta.slug}" is reserved`)
    const target = resolve(distDir, meta.slug)
    if (existsSync(target) && !existsSync(join(target, '.atlas-slug'))) throw new Error(`Slug "${meta.slug}" collides with an existing path in dist/`)
    mkdirSync(target, { recursive: true })
    writeFileSync(join(target, 'index.html'), strip(rootHtml, Boolean(meta.ogImage)).replace(/<head>/i, `<head>\n    ${headFor(meta, base)}`))
    writeFileSync(join(target, '.atlas-slug'), meta.slug)
    written.push(meta.slug)
  }
  writeFileSync(join(distDir, '404.html'), rootHtml.replace(/<head>/i, `<head>\n    <base href="${esc(base)}">`))
  const urls = [`${ORIGIN}${base}`, ...metas.filter(meta => meta.listed).map(meta => `${ORIGIN}${base}${meta.slug}/`)]
  writeFileSync(join(distDir, 'sitemap.xml'), `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls.map(url => `  <url><loc>${esc(url)}</loc></url>`).join('\n')}\n</urlset>\n`)
  return written
}

/** Unlisted pages are separate Vite entries (src/unlisted/<slug>/index.html) so the main bundle never references them. */
export function unlistedEntries(unlistedDir) {
  return Object.fromEntries(readMetas(unlistedDir).map(meta => [`unlisted-${meta.slug}`, join(unlistedDir, meta.slug, 'index.html')]))
}

/** Moves each built unlisted entry to dist/<slug>/index.html with noindex head tags. Returns the slugs written. */
export function writeUnlistedPages(distDir, unlistedDir, base) {
  const written = []
  for (const meta of readMetas(unlistedDir)) {
    if (meta.listed) throw new Error(`${meta.slug}: pages in src/unlisted must have listed: false`)
    if (RESERVED.has(meta.slug)) throw new Error(`Slug "${meta.slug}" is reserved`)
    const built = join(distDir, 'src/unlisted', meta.slug, 'index.html')
    const target = resolve(distDir, meta.slug)
    if (existsSync(target) && !existsSync(join(target, '.atlas-slug'))) throw new Error(`Slug "${meta.slug}" collides with an existing path in dist/`)
    mkdirSync(target, { recursive: true })
    writeFileSync(join(target, 'index.html'), readFileSync(built, 'utf8').replace(/<head>/i, `<head>\n    ${headFor(meta, base)}`))
    writeFileSync(join(target, '.atlas-slug'), meta.slug)
    written.push(meta.slug)
  }
  rmSync(join(distDir, 'src'), { recursive: true, force: true })
  return written
}
