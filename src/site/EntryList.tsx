import type { Language } from '../types'
import { chromeText } from '../projects/text'
import type { Entry } from './entries'

const resolve = (href: string) => (href.startsWith('#') ? `${import.meta.env.BASE_URL}${href}` : `${import.meta.env.BASE_URL}${href}`)

/** A shelf: each entry is its question, a one-line status, and what kind of thing you will find. */
export function EntryList({ entries, language }: { entries: (Entry & { lead?: boolean })[]; language: Language }) {
  const c = (value: string) => chromeText(value, language)
  return <ul className="entry-list">{entries.map(entry => <li key={entry.id} className={entry.href ? '' : 'is-pending'}>
    <p className="entry-question">{entry.href ? <a href={resolve(entry.href)}>{entry.question}</a> : entry.question}</p>
    <p className="entry-status">{entry.status}</p>
    {entry.evidence && <p className="entry-evidence"><strong>{c('Evidence')}:</strong> {entry.evidence}</p>}
    <span className="entry-kind">{c(entry.kind)}</span>
  </li>)}</ul>
}
