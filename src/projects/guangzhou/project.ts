// Guangzhou sorting model. Every number points at the circulation papers (audit-corrected, 14 Dec 2026)
// or their stored results, on branch claude/guangzhou-v2 at the commit below. Decomposition follows the
// papers' Table F1 (mean Shapley shares at the frozen settings); the F14 zero-effect run is a sensitivity.
import type { Num, Project, Source } from '../types'

const COMMIT = '7e37e2ba0fc2de817c2493dd2300515eab3133ef'
const GF = 'research/guangzhou-final/'
const PAPER = { a: `${GF}f15_papers/corrected_2026-12-14/Clean/2026a_clean.docx`, b: `${GF}f15_papers/corrected_2026-12-14/Clean/2026b_clean.docx`, c: `${GF}f15_papers/corrected_2026-12-14/Clean/2026c_clean.docx` }
const BASELINE = `${GF}f15_papers/evidence/yang/PAPER_BASELINE_NUMBERS.md`
const src = (path: string, locator: string): Source => ({ repo: 'atlas-of-education', commit: COMMIT, path, locator })
const num = (value: number, display: string, path: string, locator: string, unit?: string): Num => ({ value, display, unit, source: src(path, locator) })
const blob = (path: string) => `https://github.com/TreyModels/atlas-of-education/blob/${COMMIT}/${path}`

const numbers = {
  nPupils: num(40000, '40,000', PAPER.a, 'I follow 40,000 pupils through two examinations under each of 20,480 sets of assumptions'),
  nDraws: num(20480, '20,480', PAPER.a, 'I follow 40,000 pupils through two examinations under each of 20,480 sets of assumptions'),
  nSettings: num(342, '342', `${GF}final_numbers.json`, '"n_settings": 342'),
  poor10Top: num(44.35, '44%', `${GF}decile_destinations/README.md`, 'poorest tenth 44.35% top tenth'),
  rich10Top: num(89.67, '90%', `${GF}decile_destinations/README.md`, 'richest tenth 89.67%'),
  poor10Spread: num(44.3, '27.8%–62.7%', PAPER.a, 'is 44.3% for those from the poorest tenth of local families (5th to 95th percentile range: 27.8%–62.7%)'),
  poor10Next: num(35.08, '35%', `${GF}decile_destinations/README.md`, '35.08% next tenth (t10_20_poor10)'),
  gap40: num(25.72, '25.7 points', `${GF}final_numbers.json`, '"median": 25.720190934530656', 'points'),
  gap40Low: num(12.54, '12.5', `${GF}final_numbers.json`, '"p05": 12.53691885222633', 'points'),
  gap40High: num(38.19, '38.2', `${GF}final_numbers.json`, '"p95": 38.18743961352657', 'points'),
  shareHome: num(60.5, '60.5%', PAPER.a, '60.5% of the 23.71-point gap explained by the six mechanisms', '%'),
  shareTeachers: num(20.3, '20.3%', BASELINE, '"neighbourhood junior-school teachers for 20.3%"', '%'),
  shareTutoring: num(9.1, 'about a tenth', PAPER.c, 'Commercial tutoring explains about a tenth of the placement gap attributed to six mechanisms', '%'),
  shareTutoringExact: num(9.1, '9.1%', BASELINE, '"all private tutoring combined for 9.1%"', '%'),
  shareTutoringRange: num(5, '5–12%', PAPER.b, 'tutoring’s median share is 5–12%', '%'),
  shareTutoring03: num(17, '17%', PAPER.c, 'rises from 5% with no effect to 17% at 0.3 SD and 36% at 1.5 SD', '%'),
  noHomeNarrow: num(13.64, '13.6 points', `${GF}final_numbers.json`, '"median": 13.636364559294972', 'points'),
  noTutorNarrow: num(1.59, '1.6 points', `${GF}final_numbers.json`, '"median": 1.5889254504930346', 'points'),
  teachersFirst: num(36.6, '36.6% against 32.8%', PAPER.a, 'neighbourhood junior-school teachers overtake the home, accounting for 36.6% of the explained gap against 32.8% for the home', '%'),
  ableDefRange: num(25.3, '25 to 58 points', PAPER.a, 'the median gap between the extreme wealth tenths ranges from 25.3 to 57.6 percentage points', 'points'),
  gzCandidates: num(149479, '149,479', PAPER.a, 'Guangzhou\'s 2026 zhongkao cohort comprised 149,479 candidates'),
  quotaShare: num(50, 'at least half', PAPER.a, 'Guangzhou allocates at least half of demonstration-school seats through junior-school quotas (zhibiao)', '%'),
  litSES: num(0.243, 'r = 0.24', PAPER.a, 'Liu, Peng and Luo (2020) report a mean SES-achievement correlation of r = 0.243'),
  trackGapRatio: num(3.5, 'about 3.5 times', PAPER.b, 'That is about 3.5 times the 2022 figure in the median setting and 2.8 to 4.1 times across the middle 90% of settings.'),
  q4q1Model: num(3.92, '3.9', `${GF}f14/RESULTS_F14.md`, '| Q4/Q1 take-up ratio, with ban | 3.92 [2.69, 5.82] | 2.16 (SE 0.51) | 24% |'),
  q4q1CFPS: num(2.16, '2.2', `${GF}f14/RESULTS_F14.md`, '| Q4/Q1 take-up ratio, with ban | 3.92 [2.69, 5.82] | 2.16 (SE 0.51) | 24% |'),
  banSign: num(0, 'undetermined', PAPER.c, 'net equity sign remains undetermined'),
  // Scenario card: tutoring take-up among the weakest pupils in each class.
  observedBottom: num(12.2, '12.2%', `${GF}f14/RESULTS_F14.md`, '0.225 / 0.226 / 0.122', 'points'),
  wTutorDrives: num(7.3, '7.3%', `${GF}f14/f14_summary.json`, '"median": 0.0728', 'points'),
  wTutorDrivesLow: num(2.7, '2.7%', `${GF}f14/f14_summary.json`, '"p05": 0.0269', 'points'),
  wTutorDrivesHigh: num(15.0, '15.0%', `${GF}f14/f14_summary.json`, '"p95": 0.1499', 'points'),
  wHome: num(19.6, '19.6%', `${GF}f14/f14_summary.json`, '"median": 0.1962', 'points'),
  wHomeLow: num(13.9, '13.9%', `${GF}f14/f14_summary.json`, '"p05": 0.1387', 'points'),
  wHomeHigh: num(25.2, '25.2%', `${GF}f14/f14_summary.json`, '"p95": 0.2518', 'points'),
  wWeakBuyLess: num(14.9, '14.9%', `${GF}f14r/f14r_summary.json`, '"median": 0.1493', 'points'),
  wWeakBuyLessLow: num(7.2, '7.2%', `${GF}f14r/f14r_summary.json`, '"p05": 0.0722', 'points'),
  wWeakBuyLessHigh: num(19.5, '19.5%', `${GF}f14r/f14r_summary.json`, '"p95": 0.195', 'points'),
  lossTutorDrives: num(38.9, '38.9', `${GF}f14/RESULTS_F14.md`, '| 1.00 | 32.4 | +5.5 | 0.333 / 0.073 | 38.9 | 6.3% |'),
  lossHome: num(2.5, '2.5', `${GF}f14/RESULTS_F14.md`, '| 0 | 25.1 | −0.6 | 0.245 / 0.196 | 2.5 | 0.6% |'),
  lossWeakBuyLess: num(0.68, '0.68', `${GF}f14r/f14r_summary.json`, '"median": 0.6794'),
} satisfies Record<string, Num>
const n = numbers

const project: Project = {
  slug: 'guangzhou',
  shelf: 'featured',
  order: 1,
  question: { en: 'Why do able pupils from poor families in Guangzhou miss out on top universities?' },
  answer: { en: `Mostly because of home, long before the exams. In the model, able pupils from the poorest tenth of families win a top-university place ${n.poor10Top.display} of the time, against ${n.rich10Top.display} for the richest tenth. Paid tutoring explains ${n.shareTutoring.display} of the gap the model can trace.` },
  why: { en: `Guangzhou sorts pupils with two big exams: the zhongkao at about 15, which decides senior high school, and the gaokao at 18, which decides university. In 2026, ${n.gzCandidates.display} pupils sat the zhongkao. Scripts are anonymous and centrally marked, so the exams look fair. But money can shape a child long before exam day, and in 2021 China banned for-profit tutoring, partly blaming it for inequality. If the exams are fair, where does the rich–poor gap come from?` },
  literature: [
    { who: 'Cunha & Heckman', year: '2007', claim: { en: 'Skills build on earlier skills, so early family advantages can compound over time.' } },
    { who: 'Liu, Peng & Luo', year: '2020', claim: { en: `Across 78 Chinese samples, family status and school achievement correlate at about ${n.litSES.display}.` } },
    { who: 'Bray', year: '2014', claim: { en: 'Studies of whether private tutoring raises achievement are inconclusive, partly because the families who buy it differ.' } },
    { who: 'Zhang & Xie', year: '2016', claim: { en: 'In Chinese survey data, tutoring shows small or mixed links with pupils’ results.' } },
    { who: 'Nickow, Oreopoulos & Quan', year: '2024', claim: { en: 'In randomized experiments, structured tutoring raises scores by about 0.29 standard deviations.' } },
  ],
  howItWorks: {
    anim: 'schematic',
    steps: [
      { en: `Build a city of ${n.nPupils.display} simulated pupils in 300 neighborhoods, with family incomes matched to Guangzhou statistics.` },
      { en: 'Before 15, home life, neighborhood junior-school teachers, kindergarten and tutoring each add to what a pupil brings.' },
      { en: `The zhongkao ranks pupils into elite senior highs (${n.quotaShare.display} of seats shared out among junior schools), other academic senior highs or vocational school.` },
      { en: 'From 15 to 18, boarding, fading gains, more tutoring and exam-day luck. The top 10% on the gaokao win a top-university place.' },
      { en: `Repeat under ${n.nDraws.display} different sets of assumptions, keep the ${n.nSettings.display} that match four real-world benchmarks, and report the whole spread.` },
    ],
  },
  scenarios: {
    mode: 'observed-target',
    outcome: { en: 'How many of the weakest pupils in each class buy tutoring (ages 12–15, under the ban). The national survey (CFPS 2022) gives the real figure.' },
    observed: n.observedBottom,
    worlds: [
      { id: 'tutoring-drives', assumption: { en: 'Tutoring is the main driver: a lesson adds a full standard deviation, and families buy by wealth' }, result: n.wTutorDrives, spread: { low: n.wTutorDrivesLow, high: n.wTutorDrivesHigh }, tag: 'sim',
        note: { en: `Tutored pupils climb out of the bottom of the class, so too few are left there. Across the whole class-rank pattern this world fits worst (misfit ${n.lossTutorDrives.display}, against ${n.lossHome.display} with no tutoring effect).` } },
      { id: 'home-dominates', assumption: { en: 'Tutoring adds nothing before the zhongkao, and families buy by wealth' }, result: n.wHome, spread: { low: n.wHomeLow, high: n.wHomeHigh }, tag: 'sim',
        note: { en: 'Too many weak pupils buy tutoring, but the rest of the class-rank pattern fits well.' } },
      { id: 'weak-buy-less', assumption: { en: 'Tutoring adds nothing, and the weakest pupils buy less' }, result: n.wWeakBuyLess, spread: { low: n.wWeakBuyLessLow, high: n.wWeakBuyLessHigh }, tag: 'sim',
        note: { en: `The best fit to the whole national class-rank pattern of any rule tested (misfit ${n.lossWeakBuyLess.display}).` } },
    ],
    caveat: { en: `One number cannot settle this: the first world looks closer than the second here, but fits the full pattern far worse. And the model misses one national pattern clearly: its gap in academic-track entry between richer and poorer families is ${n.trackGapRatio.display} the national survey figure, and no setting comes within two standard errors. The survey is national; this model is Guangzhou.` },
  },
  matters: { en: `If most of the gap forms at home before 15, a tutoring ban cannot close much of it. In the model, removing all tutoring narrows the able-pupil gap by ${n.noTutorNarrow.display}; removing home advantage narrows it by ${n.noHomeNarrow.display}. Help that reaches earlier, at home and in junior schools, has more room to matter.` },
  unsure: [
    { en: 'This is a simulated city built from published rules and studies, not records of real Guangzhou pupils.' },
    { en: `Tutoring’s share depends on how much a lesson really helps: ${n.shareTutoringRange.display} across the effects the model allows, and ${n.shareTutoring03.display} if a lesson adds 0.3 standard deviations, about the experimental average.` },
    { en: `Under the ban, the model has the richest quarter of families buying tutoring ${n.q4q1Model.display} times as often as the poorest; national data say ${n.q4q1CFPS.display}.` },
    { en: `Who counts as “able” changes the answer: across seven definitions, the rich–poor gap at the extremes runs from ${n.ableDefRange.display}.` },
    { en: `Home ahead of teachers depends on assumptions the data cannot pin down. In 91 settings with weak home effects, teachers come first (${n.teachersFirst.display}).` },
    { en: `Whether the 2021 ban narrowed or widened the gap depends on which families complied. Without that evidence, its direction is ${n.banSign.display}.` },
  ],
  explore: [
    { label: { en: 'The earlier interactive model (3 December version)' }, href: '#story-shadow-classic' },
    { label: { en: 'Guangzhou Explorer: dials, methods and the math' }, href: 'guangzhou-explorer/' },
  ],
  readMore: [
    { label: { en: 'Does the Sorting Machine Find Talent? (main paper, Word)' }, href: blob(PAPER.a) },
    { label: { en: 'Technical companion (Word)' }, href: blob(PAPER.b) },
    { label: { en: 'Shadow Education Inside the Sorting Machine (Word)' }, href: blob(PAPER.c) },
  ],
  changelog: [
    { date: '2026-12-17', text: { en: 'New page built from the audit-corrected circulation papers.' } },
    { date: '2026-12-14', text: { en: 'Papers corrected after a full audit of every number.' } },
    { date: '2026-12-08', text: { en: `Final run: ${n.nSettings.display} settings kept from ${n.nDraws.display}.` } },
    { date: '2026-11-27', text: { en: 'First working paper and replication files.' } },
  ],
  numbers,
}
export default project
