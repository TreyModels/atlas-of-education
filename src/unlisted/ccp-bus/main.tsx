// Unlisted page with its own build entry: the main site never references it. No byline, no footer.
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import '../../index.css'
import { AngkorJourney } from '../../components/AngkorJourney'
import { ccpJourney } from './journey'
import translations from './translations.json'

const dictionary = translations as Record<string, Partial<Record<string, string>>>
const language = (() => { try { return new URLSearchParams(location.search).get('lang') || localStorage.getItem('atlas-language') || 'en' } catch { return 'en' } })()
const t = (value: string) => (language === 'en' ? value : dictionary[value]?.[language] ?? value)
const navigate = (id: string) => { window.location.href = `${import.meta.env.BASE_URL}#${id}` }

createRoot(document.getElementById('root')!).render(<StrictMode>
  <div className="app project-app"><a className="skip-link" href={`${location.pathname}${location.search}#main-content`} onClick={event => { event.preventDefault(); const main = document.getElementById('main-content'); main?.setAttribute('tabindex', '-1'); main?.focus() }}>Skip to content</a><AngkorJourney t={t} navigate={navigate} journey={ccpJourney} /></div>
</StrictMode>)
