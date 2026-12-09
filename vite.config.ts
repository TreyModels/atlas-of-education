import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { mkdirSync, readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import { familyRoutes } from './src/lib/familyRoutes'

const SITE = 'https://treymodels.github.io/atlas-of-education/'
const esc = (v: string) => v.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;')

export default defineConfig({
  base: './',
  publicDir: false,
  plugins: [
    react(),
    {
      name: 'verify-public-assets',
      closeBundle() {
        // Direct writes are reliable on the mounted delivery filesystem; cpSync
        // can otherwise race its own unlink/copy operations during a clean build.
        const source = resolve(__dirname, 'public')
        for (const name of readdirSync(source, { recursive: true, encoding: 'utf8' })) {
          const input = resolve(source, name)
          if (!statSync(input).isFile()) continue
          const output = resolve(__dirname, 'dist', name)
          mkdirSync(dirname(output), { recursive: true })
          writeFileSync(output, readFileSync(input))
        }
        // One shareable URL per model family: dist/<slug>/index.html is the app with its base set to the site root.
        const shell = readFileSync(resolve(__dirname, 'dist', 'index.html'), 'utf8')
        for (const { slug, title, description } of familyRoutes) {
          const page = shell
            .replace('<base href="./" />', '<base href="../" />')
            .replace(/<title>[^<]*<\/title>/, `<title>${esc(title)} · Atlas Worlds</title>`)
            .replace(/(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")[^"]*/g, `$1${esc(description)}`)
            .replace(/(<meta (?:property="og:title"|name="twitter:title") content=")[^"]*/g, `$1${esc(title)} · Atlas Worlds`)
            .replace(`<meta property="og:url" content="${SITE}" />`, `<meta property="og:url" content="${SITE}${slug}/" />\n    <link rel="canonical" href="${SITE}${slug}/" />`)
          mkdirSync(resolve(__dirname, 'dist', slug), { recursive: true })
          writeFileSync(resolve(__dirname, 'dist', slug, 'index.html'), page)
        }
      },
    },
  ],
  build: { outDir: 'dist', emptyOutDir: true },
})
