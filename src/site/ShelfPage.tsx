import type { Language } from '../types'
import { metas } from '../projects/registry'
import { chromeText } from '../projects/text'
import { EntryList } from './EntryList'
import { entries, shelves, type ShelfId } from './entries'
import '../projects/project.css'

export function ShelfPage({ shelf, language }: { shelf: ShelfId; language: Language }) {
  const c = (value: string) => chromeText(value, language)
  const info = shelves.find(item => item.id === shelf)!
  // Featured projects (own pages) lead the findings shelf; other shelves list pages whose project sits on them in Phase 2.
  const pages = shelf === 'findings' ? metas.filter(meta => meta.listed && meta.slug !== 'blue-lightning').map(meta => ({ id: meta.slug, shelf, question: meta.title, status: meta.description, href: `${meta.slug}/`, kind: 'Page' as const })) : []
  return <div className="project-page shelf-page">
    <header className="project-intro"><h1>{c(info.label)}</h1><p className="project-answer">{info.blurb}</p></header>
    <section className="wide"><EntryList entries={[...pages, ...entries.filter(entry => entry.shelf === shelf)]} language={language} /></section>
  </div>
}
