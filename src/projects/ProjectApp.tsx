// A project page inside the full App (which supplies its own navigation and language).
import type { Language } from '../types'
import { ProjectRoute } from './ProjectRoute'

export default function ProjectApp({ slug, language }: { slug: string; language: Language }) {
  return <main id="main-content" className="project-app"><ProjectRoute slug={slug} language={language} /></main>
}
