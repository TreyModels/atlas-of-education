// Light shell for per-project pages: no model code. Replaced by ProjectRoute + a model-free header in Tasks 7 and 12.
import { metaForRoute } from './registry'

export default function ProjectApp({ slug }: { slug: string }) {
  const meta = metaForRoute(slug)
  return <div className="app">
    <a className="skip-link" href="#main-content">Skip to content</a>
    <main id="main-content"><h1>{meta?.title ?? slug}</h1></main>
  </div>
}
