// Loads a project's data and Hero, then renders the template.
import { useEffect, useState } from 'react'
import type { Language } from '../types'
import { ProjectPage, type HeroComponent } from './ProjectPage'
import { loadHero, loadProject } from './registry'
import type { Project } from './types'

export function ProjectRoute({ slug, language }: { slug: string; language: Language }) {
  const [state, setState] = useState<{ project: Project; Hero: HeroComponent | null } | { error: string } | null>(null)
  useEffect(() => {
    let live = true
    Promise.all([loadProject(slug), loadHero(slug)])
      .then(([project, Hero]) => { if (live) setState({ project, Hero }) })
      .catch(error => { if (live) setState({ error: String(error?.message ?? error) }) })
    return () => { live = false }
  }, [slug])
  if (!state) return <div className="app-loading" aria-busy="true" />
  if ('error' in state) return <p className="project-error">This page could not load ({state.error}). Reload, or go back to all projects.</p>
  return <ProjectPage project={state.project} Hero={state.Hero} language={language} />
}
