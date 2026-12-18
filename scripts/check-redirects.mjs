// Old addresses keep working after the rename to atlas-worlds. Serves the built site at /atlas-worlds/ and the
// user-site redirect page (redirects/github-user-site) for everything else, as GitHub Pages will, then opens
// old links and checks where they land. Run after `npm run build`.
import assert from 'node:assert/strict'
import { createServer } from 'node:http'
import { existsSync, readFileSync, statSync } from 'node:fs'
import { extname, join, resolve } from 'node:path'
import { launch } from './lib/browser.mjs'

const root = resolve(import.meta.dirname, '..'), dist = join(root, 'dist'), user = join(root, 'redirects/github-user-site')
const types = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.png': 'image/png', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.webmanifest': 'application/manifest+json' }
const send = (response, status, file) => { response.writeHead(status, { 'content-type': types[extname(file)] ?? 'application/octet-stream' }); response.end(readFileSync(file)) }
const find = (base, path) => { const file = join(base, decodeURIComponent(path)); if (existsSync(file) && statSync(file).isFile()) return file; if (existsSync(join(file, 'index.html'))) return join(file, 'index.html'); return null }
const server = createServer((request, response) => {
  const path = new URL(request.url, 'http://x').pathname
  if (path.startsWith('/atlas-worlds/')) { const file = find(dist, path.slice('/atlas-worlds/'.length)); return file ? send(response, 200, file) : send(response, 404, join(dist, '404.html')) }
  const file = find(user, path.slice(1)); return file ? send(response, 200, file) : send(response, 404, join(user, '404.html'))
}).listen(Number(process.env.CHECK_PORT ?? 4197))
const origin = `http://localhost:${server.address().port}`
const browser = await launch()
try {
  const cases = [
    ['/atlas-of-education/', '/atlas-worlds/', '.home-intro h1'],
    ['/atlas-of-education', '/atlas-worlds/', '.home-intro h1'],
    ['/atlas-of-education/#story-angkor', '/atlas-worlds/#story-angkor', '.desktop-rail'],
    ['/atlas-of-education/#home/education-models', '/atlas-worlds/#home/education-models', '#education-models'],
    ['/atlas-of-education/guangzhou/', '/atlas-worlds/guangzhou/', '.project-page h1'],
    ['/atlas-of-education/guangzhou/?lang=zh-Hans', '/atlas-worlds/guangzhou/?lang=zh-Hans', '.project-page h1'],
    ['/atlas-of-education/guangzhou-explorer/', '/atlas-worlds/guangzhou-explorer/', 'body'],
    ['/atlas-of-education/guangzhou-explorer/paper.html', '/atlas-worlds/guangzhou-explorer/paper.html', 'h1'],
    ['/atlas-of-education/research/small-worlds/fish/labs.html', '/atlas-worlds/research/small-worlds/fish/labs.html', 'body'],
    ['/atlas-of-education/ccp-bus/', '/atlas-worlds/ccp-bus/', 'main'],
    ['/', '/atlas-worlds/', '.home-intro h1'],
  ]
  for (const [from, to, selector] of cases) {
    const page = await browser.newPage()
    await page.goto(origin + from)
    await page.waitForURL(url => url.pathname.startsWith('/atlas-worlds'), { timeout: 15000 })
    await page.waitForSelector(selector, { timeout: 20000 })
    const landed = new URL(page.url()); assert.equal(landed.pathname + landed.search + landed.hash, to, `${from} lands on ${to}`)
    await page.close()
  }
  console.log(`check-redirects: ok (${cases.length} old addresses)`)
} finally { await browser.close(); server.close() }
