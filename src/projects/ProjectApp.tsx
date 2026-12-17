// Light shell for per-project pages: no model code, no site dictionary. Site-wide header arrives in Task 12.
import { useEffect } from 'react'
import type { Language } from '../types'
import { ProjectRoute } from './ProjectRoute'
import { metaForRoute } from './registry'
import { chromeText } from './text'

const readLanguage = (): Language => {
  try {
    const requested = new URLSearchParams(location.search).get('lang') ?? localStorage.getItem('atlas-language')
    return requested === 'zh-Hans' ? 'zh-Hans' : 'en'
  } catch { return 'en' }
}

export default function ProjectApp({ slug, language: given }: { slug: string; language?: Language }) {
  const language = given ?? readLanguage()
  const meta = metaForRoute(slug)
  const c = (value: string) => chromeText(value, language)
  const base = import.meta.env.BASE_URL
  useEffect(() => {
    document.documentElement.lang = language
    if (meta && !given) document.title = `${meta.title} · Atlas Worlds`
  }, [language, meta, given])
  const other: Language = language === 'en' ? 'zh-Hans' : 'en'
  return <div className="project-app">
    {!given && <>
      <a className="skip-link" href="#main-content">{c('Skip to content')}</a>
      <header className="project-header">
        <a className="project-home" href={base}>{c('Atlas Worlds')}</a>
        <nav><a href={`${base}#catalogue`}>{c('All projects')}</a>
          <a href={`?lang=${other}`} lang={other} onClick={() => { try { localStorage.setItem('atlas-language', other) } catch { /* ignore */ } }}>{other === 'en' ? 'English' : '中文'}</a></nav>
      </header>
    </>}
    <main id="main-content"><ProjectRoute slug={slug} language={language} /></main>
  </div>
}
