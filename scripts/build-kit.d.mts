export type KitFile = { from: string; to: string }
export type KitManifest = { slug: string; version: string; sourceRepo: string; sourceCommit: string; files: KitFile[] }
export type KitResult = { zip: string; sha256File: string; bytes: number; hash: string }
export const REQUIRED_FILES: string[]
export const MAX_BYTES: number
export function validateManifest(manifest: unknown, root?: string): string[]
export function buildKit(manifestPath: string, options?: { root?: string; outDir?: string; extraTerms?: string[] }): KitResult
