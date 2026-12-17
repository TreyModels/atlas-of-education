// Fixture for the page checks. Numbers are made up and point at a file in this repo.
import type { Num, Project, Source } from '../types'

const src = (locator: string): Source => ({ repo: 'atlas-of-education', commit: 'fixture', path: 'src/projects/_example/project.ts', locator })
const n = (value: number, display: string, unit?: string): Num => ({ value, display, unit, source: src(display) })

const project: Project = {
  slug: '_example',
  shelf: 'teaching',
  order: 99,
  question: { en: 'Do bigger classes lower test scores?', zh: '大班会降低考试成绩吗？' },
  answer: { en: 'Only if teachers cannot adjust; with adjustment the effect nearly vanishes.' },
  why: { en: 'Parents see crowded rooms and assume the worst, but schools with big classes also differ in many other ways.' },
  literature: [
    { who: 'Example A', year: '2001', claim: { en: 'Smaller classes raised early scores in one large trial.' } },
    { who: 'Example B', year: '2015', claim: { en: 'Natural experiments found smaller effects in later grades.' } },
  ],
  howItWorks: { anim: 'schematic', steps: [{ en: 'Pupils arrive with different starting points.' }, { en: 'Teachers split time across the class.' }, { en: 'Scores at the end of the year are compared.' }] },
  scenarios: {
    mode: 'observed-target',
    outcome: { en: 'Score gap between small and big classes' },
    observed: n(13, '13 points', 'points'),
    worlds: [
      { id: 'no-adjust', assumption: { en: 'Teachers cannot adjust' }, result: n(10, '10 points', 'points'), tag: 'sim' },
      { id: 'adjust', assumption: { en: 'Teachers regroup pupils' }, result: n(14, '14 points', 'points'), tag: 'sim', note: { en: 'Closest on this one number.' } },
    ],
  },
  matters: { en: 'Class-size cuts are expensive; knowing when they work saves money for things that do.' },
  unsure: [{ en: 'The model ignores teacher experience.' }],
  kit: { href: 'kits/_example.zip', sha256: '0'.repeat(64), bytes: 1813, smoke: 'python run.py --smoke', prompt: 'Unzip this kit, run `python run.py --smoke`, then explain what changes if teachers regroup pupils.' },
  explore: [{ label: { en: 'Open the class-size lab' }, href: '#catalogue' }],
  readMore: [{ label: { en: 'Working paper (PDF)' }, href: 'research/example.pdf' }],
  changelog: [{ date: '2026-12-17', text: { en: 'First version.' } }],
  numbers: {},
}
export default project
