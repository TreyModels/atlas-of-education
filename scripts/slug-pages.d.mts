export type ProjectMeta = { slug: string; listed: boolean; title: string; description: string; ogImage?: string; legacyRoutes: string[] }
export const RESERVED: Set<string>
export function readMetas(projectsDir: string): ProjectMeta[]
export function headFor(meta: ProjectMeta, base: string): string
export function writeSlugPages(distDir: string, projectsDir: string, base: string): string[]
export function unlistedEntries(unlistedDir: string): Record<string, string>
export function writeUnlistedPages(distDir: string, unlistedDir: string, base: string): string[]
