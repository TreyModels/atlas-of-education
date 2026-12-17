// The kit: one download, one command to check it runs, one prompt to paste into any AI harness.
import { useState } from 'react'
import type { Language } from '../../types'
import { chromeText } from '../text'
import type { Project } from '../types'

const size = (bytes: number) => bytes < 1024 * 1024 ? `${Math.max(1, Math.round(bytes / 1024))} KB` : `${(bytes / 1024 / 1024).toFixed(1)} MB`

export function RunItYourself({ kit, language }: { kit: NonNullable<Project['kit']>; language: Language }) {
  const c = (value: string) => chromeText(value, language)
  const [copied, setCopied] = useState(false)
  const copy = async () => {
    try { await navigator.clipboard.writeText(kit.prompt); setCopied(true); setTimeout(() => setCopied(false), 2000) } catch { /* Clipboard may be blocked; the prompt stays selectable. */ }
  }
  return <div className="kit">
    <p>Every number on this page comes from code you can run. Download the kit, upload it to ChatGPT, Claude, Kimi or DeepSeek (or run it on your own computer), and paste the prompt. If the model is wrong, you will see it.</p>
    <div className="kit-actions">
      <a className="kit-download" href={kit.href} download>{c('Download the kit')} <span>zip, {size(kit.bytes)}</span></a>
    </div>
    <ol className="kit-steps">
      <li>Check it runs: <code>{kit.smoke}</code></li>
      <li>Paste this prompt with the zip attached:
        <div className="kit-prompt"><p>{kit.prompt}</p><button type="button" onClick={copy}>{copied ? c('Copied') : c('Copy prompt')}</button></div>
      </li>
    </ol>
    <details className="kit-hash"><summary>{c('Check the download')}</summary>
      <p>SHA-256 of the zip: <code>{kit.sha256}</code>. The kit’s <code>verify.py</code> prints PASS when your results match ours.</p>
    </details>
  </div>
}
