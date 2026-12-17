import { StrictMode, Suspense, lazy, useEffect, useState } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import { metaRoute, resolveRoute } from './lib/navigation'

// Per-project pages boot a light shell without the model code; everything else loads the full app.
const App = lazy(() => import('./App.tsx'))
const ProjectApp = lazy(() => import('./projects/ProjectApp.tsx'))
const ownRoute = metaRoute()
const onOwnProject = () => ownRoute !== null && resolveRoute(window.location.hash, ownRoute).route === ownRoute

function Root() {
  const [light, setLight] = useState(onOwnProject)
  useEffect(() => {
    const update = () => setLight(previous => previous && onOwnProject())
    window.addEventListener('hashchange', update)
    return () => window.removeEventListener('hashchange', update)
  }, [])
  return <Suspense fallback={<div className="app-loading" aria-busy="true" />}>{light && ownRoute ? <ProjectApp slug={ownRoute} /> : <App />}</Suspense>
}

createRoot(document.getElementById('root')!).render(<StrictMode><Root /></StrictMode>)

if (import.meta.env.PROD && 'serviceWorker' in navigator) {
  window.addEventListener('load', () => navigator.serviceWorker.register(`${import.meta.env.BASE_URL}sw.js`).catch(() => {}))
}
