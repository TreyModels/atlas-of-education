// Model-free site header, shared by the home page, shelves and project pages.
import { useState } from 'react'
import type { Language } from '../types'
import { metas } from '../projects/registry'
import { chromeText } from '../projects/text'
import { shelves } from './entries'

export function SiteHeader({ language, current, setLanguage }: { language: Language; current: string; setLanguage?: (language: Language) => void }) {
  const [open, setOpen] = useState(false)
  const c = (value: string) => chromeText(value, language)
  const base = import.meta.env.BASE_URL
  const has = (slug: string) => metas.some(meta => meta.slug === slug && meta.listed)
  const items = [
    { id: '', label: 'Home', href: base },
    ...(has('guangzhou') ? [{ id: 'guangzhou', label: 'Guangzhou', href: `${base}guangzhou/` }] : []),
    ...(has('pinnacle-point') ? [{ id: 'pinnacle-point', label: 'Pinnacle Point', href: `${base}pinnacle-point/` }] : []),
    ...shelves.map(shelf => ({ id: `shelf-${shelf.id}`, label: shelf.id === 'findings' ? 'Research' : shelf.label, href: `${base}#shelf-${shelf.id}` })),
    { id: 'catalogue', label: 'Everything', href: `${base}#catalogue` },
    { id: 'about', label: 'About', href: has('blue-lightning') ? `${base}blue-lightning/` : `${base}#about` },
  ]
  const other: Language = language === 'en' ? 'zh-Hans' : 'en'
  const switchLanguage = (event: React.MouseEvent) => {
    try { localStorage.setItem('atlas-language', other) } catch { /* Storage may be blocked. */ }
    if (setLanguage) { event.preventDefault(); setLanguage(other) }
  }
  return <header className="site-header">
    <div className="site-header-bar">
      <a className="site-brand" href={base}>{c('Atlas Worlds')}</a>
      <button type="button" className="site-menu-button" aria-expanded={open} aria-controls="site-nav" onClick={() => setOpen(value => !value)}>{open ? c('Close') : c('Menu')}</button>
    </div>
    <nav id="site-nav" className={`site-nav${open ? ' is-open' : ''}`} aria-label={c('Site')}>
      <ul>{items.map(item => <li key={item.id}><a href={item.href} aria-current={item.id === current ? 'page' : undefined} onClick={() => setOpen(false)}>{c(item.label)}</a></li>)}</ul>
      <a className="site-language" href={`?lang=${other}`} lang={other} onClick={switchLanguage}>{other === 'en' ? 'English' : '中文'}</a>
    </nav>
  </header>
}
