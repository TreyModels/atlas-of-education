// What sits on each shelf. Model-free on purpose: the home page and shelves must load without any model code.
// Projects with their own page (src/projects/*) are listed from their meta; everything else is listed here.
// One-line statuses carry no numbers: a number only appears on a page whose numbers are checked against sources.
import type { Shelf } from '../projects/types'

export type ShelfId = Exclude<Shelf, 'featured'>
export const shelves: { id: ShelfId; label: string; blurb: string }[] = [
  { id: 'findings', label: 'Research with results', blurb: 'Models that have been run, checked and written up. Each says what it found and how sure we are.' },
  { id: 'experimental', label: 'Experimental', blurb: 'Work in progress. The models run, but the questions are still open.' },
  { id: 'teaching', label: 'Teaching', blurb: 'Tools for learning how education systems and models work. Use them in a class or on your own.' },
  { id: 'didnt-work', label: 'What didn’t work', blurb: 'Models that failed a test. Each entry says what kind of test it was. A model that can fail is the point.' },
]

export type Entry = {
  id: string
  shelf: ShelfId
  question: string
  status: string
  /** A hash route ("#story-fertility") or a site path ("research/fertility.html"). Absent: no page yet. */
  href?: string
  kind: 'Page' | 'Workbench' | 'Write-up' | 'Lab' | 'Write-up coming'
  /** What kind of test the claim rests on, stated only as far as the record shows (used on What didn't work). */
  evidence?: string
}

export const entries: Entry[] = [
  // Research with results
  { id: 'fertility', shelf: 'findings', question: 'Does more schooling cause birth rates to fall?', status: 'Schooling and fertility move together as countries develop, but schooling alone did not predict new countries.', href: 'research/fertility.html', kind: 'Lab' },
  { id: 'out-of-africa', shelf: 'findings', question: 'Did early humans leave Africa along the coast or by following herds?', status: 'The coast is usually faster in the model, but today’s dated sites cannot decide between the routes.', href: 'research/out-of-africa.html', kind: 'Page' },
  // Experimental
  { id: 'angkor', shelf: 'experimental', question: 'Why did Angkor, the great Khmer city, decline?', status: 'Climate, distance and trust tested as rival explanations. No single cause carries the story.', href: '#angkor-guide', kind: 'Page' },
  { id: 'credentials', shelf: 'experimental', question: 'Who is left out of school when a diploma becomes the minimum for a job?', status: 'Survey data from the Philippines and Cambodia set against two theories.', href: '#credentials', kind: 'Workbench' },
  { id: 'massification', shelf: 'experimental', question: 'What happens to families and schools when almost everyone goes to university?', status: 'A toy model of exam gates, tutoring races and unequal access.', href: 'research/massification/index.html#parents', kind: 'Lab' },
  { id: 'field-schools', shelf: 'experimental', question: 'When do farmer field schools spread good farming practice?', status: 'Two developing models of learning, prices and advice markets.', href: '#story-extension', kind: 'Page' },
  { id: 'release-capture', shelf: 'experimental', question: 'Where did the spark of modern human culture come from?', status: 'An agent-based model of release and capture. Its pre-registered test found no boost to deep skills; see What didn’t work.', href: 'research/release-capture.html', kind: 'Page' },
  { id: 'cambodia', shelf: 'experimental', question: 'Why do children in Cambodia work instead of going to school?', status: 'A workbench of costs, school quality and enforcement.', href: '#cambodia', kind: 'Workbench' },
  // Teaching
  { id: 'school-futures', shelf: 'teaching', question: 'How would different school systems handle the same cohort of children?', status: 'Side-by-side futures for real and invented systems.', href: '#school-futures', kind: 'Workbench' },
  { id: 'planning', shelf: 'teaching', question: 'How many teachers and classrooms will a country need?', status: 'The standard education-planning toolkit, made interactive.', href: '#story-planning', kind: 'Workbench' },
  { id: 'how-models-work', shelf: 'teaching', question: 'What is a model, and how can it be wrong?', status: 'A short guide to the ideas behind every page here.', href: '#how-models-work', kind: 'Page' },
  // What didn't work
  { id: 'china-youth', shelf: 'didnt-work', question: 'Can a model of firms explain China’s youth unemployment?', status: 'It fit the past only with an unexplained jump, and lost to a naive guess on new data.', href: '#china', kind: 'Workbench', evidence: 'Out-of-sample test. There is no record that the test was set in advance.' },
  // Text fragment: jumps straight to the note on the pre-registered Domus experiment (revision 16).
  { id: 'release-capture-null', shelf: 'didnt-work', question: 'Did a long, supported childhood help early humans keep new inventions?', status: 'No effect on the predicted boost to deep skills. Paid storage did raise the share of practices that survived their inventor’s death.', href: 'research/release-capture.html#:~:text=the%20Domus%20ABM', kind: 'Page', evidence: 'Pre-registered experiment (the Domus model).' },
]

/** Write-ups with results but no page yet: listed compactly on the home page, not on a shelf. */
export const coming: { id: string; question: string; status: string }[] = [
  { id: 'fee-abolition', question: 'When countries abolished primary school fees, did enrollment jump?', status: 'Yes, sharply, in the few countries with verified dates.' },
  { id: 'sampling', question: 'Are the famous gaps in early human behavior real, or just places nobody dug?', status: 'Most gaps over time could be digging luck; some gaps between sites are real.' },
  { id: 'sequencing', question: 'Did schooling expand before farm labor was released, or after?', status: 'Schooling usually came first, though many countries cannot be ordered.' },
]

/** Shelf for every catalogue entry (the "Everything" list). Featured projects sit on the findings shelf there. */
export function shelfForCatalogue(id: string, family: string): ShelfId {
  const byId: Record<string, ShelfId> = {
    china: 'didnt-work', 'ivf-policy': 'didnt-work', 'shock-suite': 'didnt-work',
    'fertility-collapse': 'findings', 'development-survival': 'findings', 'fertility-bundle': 'findings',
    'out-of-africa': 'findings', 'out-of-africa-bundle': 'findings', 'shadow-education': 'findings',
  }
  if (byId[id]) return byId[id]
  if (family === 'systems' || family === 'planning') return 'teaching'
  if (family === 'shadow') return 'findings'
  if (id.startsWith('school-') || id === 'city-networks') return 'teaching'
  return 'experimental'
}
