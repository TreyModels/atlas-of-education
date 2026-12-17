import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { mkdirSync, readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs'
import { dirname, resolve } from 'node:path'
import { unlistedEntries, writeSlugPages, writeUnlistedPages } from './scripts/slug-pages.mjs'

const base = process.env.ATLAS_BASE ?? '/atlas-of-education/'

export default defineConfig({
  base,
  publicDir: false,
  define: { __ATLAS_FIXTURES__: JSON.stringify(process.env.ATLAS_FIXTURES === '1') },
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
        // One real page per project: own URL, title, preview card and robots rule.
        writeSlugPages(resolve(__dirname, 'dist'), resolve(__dirname, 'src/projects'), base)
        writeUnlistedPages(resolve(__dirname, 'dist'), resolve(__dirname, 'src/unlisted'), base)
      },
    },
  ],
  build: {
    outDir: 'dist', emptyOutDir: true,
    rollupOptions: { input: { main: resolve(__dirname, 'index.html'), ...unlistedEntries(resolve(__dirname, 'src/unlisted')) } },
  },
})
