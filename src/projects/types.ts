// Schema for project pages. Frozen at tag schema-freeze-1; only the lead changes it after that.
export type Text = { en: string; zh?: string }
export type ClaimTag = 'data' | 'sim' | 'ruled-out' | 'open' | 'method'
/** Where a number comes from. `locator` is an exact substring of the file at `path`. */
export type Source = { repo: string; commit: string; path: string; locator: string }
export type Num = { value: number; display: string; unit?: string; source: Source }
export type Shelf = 'featured' | 'findings' | 'experimental' | 'teaching' | 'didnt-work'
/** Every animation says what it shows: a stored run over time, stored end results revealed, or a schematic with no numbers. */
export type AnimKind = 'stored-trajectory' | 'stored-endpoint-reveal' | 'schematic'
export type World = { id: string; assumption: Text; result: Num; spread?: { low: Num; high: Num }; tag: ClaimTag; note?: Text }
export type Scenarios =
  | { mode: 'observed-target'; outcome: Text; observed: Num; worlds: World[]; caveat?: Text }
  | { mode: 'mechanism-only'; outcome: Text; worlds: World[]; caveat?: Text }
export type Link = { label: Text; href: string }
export type Project = {
  slug: string
  shelf: Shelf
  order: number
  question: Text
  /** One-line answer or status, shown on shelves and the home page. */
  answer: Text
  why: Text
  literature: { who: string; year: string; claim: Text; href?: string }[]
  howItWorks: { steps: Text[]; anim: AnimKind }
  scenarios?: Scenarios
  matters: Text
  unsure: Text[]
  /** Results we got wrong before and how they changed. The only place superseded figures may appear. */
  corrections?: { what: Text; old: Num; new: Num; date: string }[]
  kit?: { href: string; sha256: string; bytes: number; smoke: string; prompt: string }
  explore: Link[]
  readMore: Link[]
  changelog: { date: string; text: Text }[]
  /** Every figure the page or its Hero shows, by key. */
  numbers: Record<string, Num>
}
export type ProjectMeta = { slug: string; listed: boolean; title: string; description: string; ogImage?: string; legacyRoutes: string[] }
