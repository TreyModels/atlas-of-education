import { StrictMode, Suspense, lazy, useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import { metaRoute, resolveRoute } from './lib/navigation'
import { metaForRoute } from './projects/registry'

// Home, shelves and project pages boot a light site without model code; model routes load the full app.
const App = lazy(() => import('./App.tsx'))
const SiteApp = lazy(() => import('./site/SiteApp.tsx'))
const ownRoute = metaRoute()
// Old links to sections of the former home page (#home/education-models) still open the full app's library.
const currentRoute = () => { const { route, section } = resolveRoute(window.location.hash, ownRoute); return route === '' && section && section !== 'main-content' ? `home/${section}` : route }
const isLight = (route: string) => route === '' || /^shelf-(findings|experimental|teaching|didnt-work)$/.test(route) || metaForRoute(route) !== undefined

function Root() {
  const [route, setRoute] = useState(currentRoute)
  useEffect(() => {
    const update = () => setRoute(currentRoute())
    window.addEventListener('hashchange', update)
    window.addEventListener('popstate', update)
    return () => { window.removeEventListener('hashchange', update); window.removeEventListener('popstate', update) }
  }, [])
  useEffect(() => { if (isLight(route)) window.scrollTo(0, 0) }, [route])
  return <Suspense fallback={<div className="app-loading" aria-busy="true" />}>{isLight(route) ? <SiteApp route={route} /> : <App />}</Suspense>
}

createRoot(document.getElementById('root')!).render(<StrictMode><Root /></StrictMode>)

if (import.meta.env.PROD && 'serviceWorker' in navigator) {
  window.addEventListener('load', () => navigator.serviceWorker.register(`${import.meta.env.BASE_URL}sw.js`).catch(() => {}))
}
