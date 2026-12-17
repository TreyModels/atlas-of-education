import type { Language } from '../../types'
import { chromeText } from '../text'
import type { ClaimTag as Tag } from '../types'

const LABEL: Record<Tag, string> = { data: 'Real-world data', sim: 'Simulated', 'ruled-out': 'Ruled out', open: 'Open question', method: 'Method' }

/** Says what kind of claim a result is, so a simulated number is never read as a measured one. */
export function ClaimTag({ tag, language }: { tag: Tag; language: Language }) {
  return <span className={`claim-tag claim-${tag}`}>{chromeText(LABEL[tag], language)}</span>
}
