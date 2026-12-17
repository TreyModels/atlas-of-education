// The light site: home, shelves and project pages, with no model code. Model routes load the full App instead.
import { useEffect, useState } from 'react'
import type { Language } from '../types'
import { ProjectRoute } from '../projects/ProjectRoute'
import { metaForRoute } from '../projects/registry'
import { chromeText } from '../projects/text'
import { Home } from './Home'
import { ShelfPage } from './ShelfPage'
import { SiteHeader } from './SiteHeader'
import { shelves, type ShelfId } from './entries'
import './site.css'

const readLanguage = (): Language => {
  try {
    const requested = new URLSearchParams(location.search).get('lang') ?? localStorage.getItem('atlas-language')
    return requested === 'zh-Hans' ? 'zh-Hans' : 'en'
  } catch { return 'en' }
}
export const shelfOf = (route: string): ShelfId | null => {
  const id = route.startsWith('shelf-') ? route.slice(6) : ''
  return shelves.some(shelf => shelf.id === id) ? id as ShelfId : null
}

export default function SiteApp({ route }: { route: string }) {
  const [language, setLanguage] = useState<Language>(readLanguage)
  const meta = route ? metaForRoute(route) : undefined
  const shelf = shelfOf(route)
  useEffect(() => {
    document.documentElement.lang = language
    try { localStorage.setItem('atlas-language', language) } catch { /* Storage may be blocked. */ }
  }, [language])
  useEffect(() => {
    const title = meta ? meta.title : shelf ? chromeText(shelves.find(item => item.id === shelf)!.label, language) : null
    document.title = title ? `${title} · Atlas Worlds` : 'Atlas Worlds'
  }, [meta, shelf, language])
  const current = meta ? (meta.listed ? meta.slug : '') : shelf ? `shelf-${shelf}` : ''
  return <div className="project-app site-app">
    <a className="skip-link" href={`${location.pathname}${location.search}#main-content`} onClick={event => { event.preventDefault(); const main = document.getElementById('main-content'); main?.setAttribute('tabindex', '-1'); main?.focus() }}>{chromeText('Skip to content', language)}</a>
    <SiteHeader language={language} current={current} setLanguage={setLanguage} />
    <main id="main-content">
      {meta ? <ProjectRoute slug={meta.slug} language={language} /> : shelf ? <ShelfPage shelf={shelf} language={language} /> : <Home language={language} />}
    </main>
  </div>
}
