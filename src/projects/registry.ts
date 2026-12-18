import type { ComponentType } from 'react'
import type { Project, ProjectMeta } from './types'

// Folders starting with _ are test fixtures: only built when ATLAS_FIXTURES=1 (the browser checks).
const metaModules = import.meta.glob<{ default: ProjectMeta }>(['./*/meta.json', '!./_*/meta.json'], { eager: true })
const fixtureMetas = __ATLAS_FIXTURES__ ? import.meta.glob<{ default: ProjectMeta }>('./_*/meta.json', { eager: true }) : {}
const projectModules = __ATLAS_FIXTURES__ ? import.meta.glob<{ default: Project }>('./*/project.ts') : import.meta.glob<{ default: Project }>(['./*/project.ts', '!./_*/project.ts'])
const heroModules = __ATLAS_FIXTURES__ ? import.meta.glob<{ default: ComponentType<{ project: Project; language: string }> }>('./*/Hero.tsx') : import.meta.glob<{ default: ComponentType<{ project: Project; language: string }> }>(['./*/Hero.tsx', '!./_*/Hero.tsx'])

export const metas: ProjectMeta[] = Object.values({ ...metaModules, ...fixtureMetas }).map(module => module.default).sort((a, b) => a.slug.localeCompare(b.slug))
export const listedMetas = () => metas.filter(meta => meta.listed)
/** The project a route belongs to: its own slug or one of its legacy hash routes. */
export const metaForRoute = (route: string) => metas.find(meta => meta.slug === route || meta.legacyRoutes.includes(route))

export async function loadProject(slug: string): Promise<Project> {
  const load = projectModules[`./${slug}/project.ts`]
  if (!load) throw new Error(`No project data for "${slug}"`)
  return (await load()).default
}
export async function loadHero(slug: string) {
  const load = heroModules[`./${slug}/Hero.tsx`]
  return load ? (await load()).default : null
}
