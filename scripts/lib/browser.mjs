// Shared Playwright helpers for the browser checks. Serves dist/ with `vite preview`.
import { spawn } from 'node:child_process'
import { existsSync } from 'node:fs'
import { resolve } from 'node:path'

const root = resolve(import.meta.dirname, '../..')
export const BASE = process.env.ATLAS_BASE ?? '/atlas-of-education/'
export const PORT = Number(process.env.CHECK_PORT ?? 4173)
export const ORIGIN = `http://localhost:${PORT}`

export async function launch() {
  const { chromium } = await import('playwright').catch(() => { throw new Error('Browser checks need Playwright: npm install --no-save playwright && npx playwright install chromium') })
  const fallback = ['/opt/pw-browsers/chromium', '/Applications/Helium.app/Contents/MacOS/Helium'].find(path => existsSync(path))
  const executablePath = process.env.PW_EXECUTABLE ?? fallback
  return chromium.launch(executablePath ? { executablePath, headless: true } : { headless: true })
}

export async function serve() {
  const child = spawn(resolve(root, 'node_modules/.bin/vite'), ['preview', '--port', String(PORT), '--strictPort'], { cwd: root, stdio: ['ignore', 'pipe', 'pipe'] })
  await new Promise((done, fail) => {
    const timer = setTimeout(() => fail(new Error('vite preview did not start')), 20000)
    child.stdout.on('data', chunk => { if (String(chunk).includes('localhost')) { clearTimeout(timer); done() } })
    child.on('exit', code => fail(new Error(`vite preview exited ${code}`)))
  })
  return () => child.kill()
}

/** Opens a page, records failed requests and console errors. */
export async function open(browser, path, options = {}) {
  const context = await browser.newContext(options)
  const page = await context.newPage()
  const failed = []; const errors = []
  page.on('requestfailed', request => failed.push(request.url()))
  page.on('response', response => { if (response.status() >= 400) failed.push(`${response.status()} ${response.url()}`) })
  page.on('console', message => { if (message.type() === 'error') errors.push(message.text()) })
  await page.goto(ORIGIN + path, { waitUntil: 'networkidle' })
  return { page, context, failed, errors }
}
