// Pinnacle Point models. Every number points at the pinnacle-point-models repo, branch exploratory, at the
// commit below (E3, E3b, E3c of 15 Dec and the 12 Dec review reruns). Model years are not calibrated to real dates.
// Superseded figures appear only on `old:` lines of the corrections block, so they are defined there, not in `numbers`.
import type { Num, Project, Source } from '../types'

const COMMIT = 'f31299b6d2e30cc1f52ef082fe33cc153c707785'
const R = 'results/'
const E3 = `${R}RESULTS_e3.md`, E3B = `${R}RESULTS_e3b.md`, E3C = `${R}RESULTS_e3c.md`, RERUN = `${R}RESULTS_review_reruns.md`
const src = (path: string, locator: string): Source => ({ repo: 'pinnacle-point-models', commit: COMMIT, path, locator })
const num = (value: number, display: string, path: string, locator: string, unit?: string): Num => ({ value, display, unit, source: src(path, locator) })
const blob = (path: string) => `https://github.com/TreyModels/pinnacle-point-models/blob/${COMMIT}/${path}`

const K4 = '| 4 | 26 | 1.61 (1.55 to 1.66) | 2.47 (2.44 to 2.50) | 5.45 (5.35 to 5.55) |'
const K5 = '| 5 | 130 | 9.0 (8.9 to 9.2) | 19 (18 to 20) | 52 (49 to 54) |'
const K6 = '| 6 | 651 | 55 (54 to 56) | 104 (84 to 124) | 173 (170 to 177) |'
const INTERP = 'Values of m above 10 are interpolated between sparse grid points (15, 30, 100, 300, 1000). Read them to a factor of'
const REUSE = '| 6 | 93 (67 to >100) | **4.0 (3.9 to 4.2)** |'
const BARS = 'I use **2.0** as the central bar and **3.3** as'
const CLIFF = 'm = 2 gives 0 of 100 persisting and m = 3 gives 96 of 100'

const numbers = {
  // Where and when (the archaeology the models start from).
  pinnacleAge: num(164000, 'about 164,000 years ago', 'README.md', 'from about 164,000 years ago', 'years'),
  // E3: the opaque recipe.
  bandSize: num(25, '25', E3C, '(25 people, five settings a step, one right, no signal on which step failed, 12 attempts a year', 'people'),
  modelYears: num(1000, '1,000', E3, 'a world persists if the recipe is held in all 1,000 years and by at least half of adults in years 501 to 1000', 'model years'),
  worldsPerCell: num(100, '100', E3, '100 worlds per cell. Break-even m is where the share of persisting worlds first reaches 0.5.', 'worlds'),
  worldsTotal: num(60900, '60,900', E3, '(60,900 worlds)', 'worlds'),
  boostK4: num(2.47, '2.5 times', E3, K4, 'times'),
  boostK4Low: num(2.44, '2.44', E3, K4, 'times'),
  boostK4High: num(2.5, '2.50', E3, K4, 'times'),
  boostK4NoCost: num(1.61, '1.61 times', E3, K4, 'times'),
  boostK4HighCost: num(5.45, '5.45 times', E3, K4, 'times'),
  boostK5: num(19, 'about 20 times', E3, K5, 'times'),
  boostK5NoCost: num(9, '9 times', E3, K5, 'times'),
  boostK5HighCost: num(52, 'about 50 times', E3, K5, 'times'),
  boostK6: num(104, 'about 100 times', E3, K6, 'times'),
  boostK6NoCost: num(55, 'about 55 times', E3, K6, 'times'),
  boostK6HighCost: num(173, 'about 170 times', E3, K6, 'times'),
  interpAbove: num(10, '10 times', E3, INTERP, 'times'),
  interpFactor: num(2, '2', E3, 'Read them to a factor of\nabout 2.'),
  measuredLow: num(2.0, '2', E3, BARS, 'times'),
  measuredHigh: num(3.3, '3.3', E3, BARS, 'times'),
  measuredCovers: num(4, '3 or 4', E3, 'So the measured teaching lift covers chains up to about 3 or 4 hidden steps.', 'hidden steps'),
  cliffTeach2: num(0, '0 of 100', E3, CLIFF, 'worlds'),
  cliffTeach3: num(96, '96 of 100', E3, CLIFF, 'worlds'),
  // E3b: reusable parts.
  reuseK6: num(4.0, '4 times', E3B, REUSE, 'times'),
  reuseK6Low: num(3.9, '3.9', E3B, REUSE, 'times'),
  reuseK6High: num(4.2, '4.2', E3B, REUSE, 'times'),
  standalonePayoff: num(0.5, 'half a day a year', E3B, 'A standalone payoff of 0.5 days a year (2.5% of a product', 'days'),
  // E3c: marks and traces.
  wrongTraces: num(68, '68 in 100', E3C, 'worlds keeping 6 or more from 1.00 to 0.68', 'worlds'),
  wrongShare: num(10, '10%', E3C, 'At m = 2, s = 0.5, a trace that names the wrong step 10% of the time', '%'),
  wrongTeach: num(2, '2', E3C, 'At m = 2, s = 0.5, a trace that names the wrong step 10% of the time', 'times'),
  wrongStrength: num(0.5, '0.5', E3C, 'At m = 2, s = 0.5, a trace that names the wrong step 10% of the time'),
  wrongStepsKept: num(6, '6', E3C, 'worlds keeping 6 or more from 1.00 to 0.68', 'steps'),
  wrongTraces3x: num(75, '75 in 100', E3C, 'Share of worlds keeping 6 or more, m = 2 / m = 3, s = 0.5: noise 0, 1.00 / 1.00; 0.1, 0.68 / 0.75;', 'worlds'),
  wrongTeach3x: num(3, '3', E3C, 'Share of worlds keeping 6 or more, m = 2 / m = 3, s = 0.5: noise 0, 1.00 / 1.00; 0.1, 0.68 / 0.75;', 'times'),
  ladderCap: num(10, '10', E3C, 'Ladder control: K_kept = 10 at s = 0 and s = 0.5.', 'steps'),
  // The coast: food.
  shellfishAverage: num(1492, '1,492 kcal an hour', 'README.md', 'measured average Cape return (1,492 kcal/h', 'kcal/h'),
  shellfishNothing: num(0, 'nothing', RERUN, '| 15 | P14: at 1.5x the shore adds nothing | -0.13 to +0.10 | same |', 'people'),
  netsSkill: num(0.7, '+0.7 skill level', `${R}RESULTS_p5.md`, '1.5x +0.7 notch, +35% people; 2x +1.3 notch, +66% people.'),
  netsPeople: num(35, '35%', `${R}RESULTS_p5.md`, '1.5x +0.7 notch, +35% people; 2x +1.3 notch, +66% people.', '%'),
  castNetMeasured: num(1, 'about the same as', 'README.md', '(modern gear, a lake) is about 1x, where nets do nothing.', 'times'),
  falseGaps: num(70, '70%', `${R}RESULTS_INDEX.md`, 'a continuous trait shows 2+ apparent gaps of 5+ kyr in 70% of records', '%'),
  digSites: num(17, '17', `${R}RESULTS_INDEX.md`, 'At mid digging effort (17 sites), a continuous trait shows 2+ apparent gaps of 5+ kyr in 70% of records', 'sites'),
  gapYears: num(5000, '5,000 years', `${R}RESULTS_p18.md`, 'of 5,000 years or more** in:', 'years'),
  // The 12 Dec reruns.
  earnedQuarter: num(0.25, 'a quarter', RERUN, 'At 3x the earned value is a quarter of the typed-in value.'),
  p7New: num(0.1, '0.1%', RERUN, 'forecast 0.1%, tenure 2.1, succession 4%', '%'),
  p8New3x: num(2.2, '2.2 times', RERUN, '3x 0.24 to 0.53 (2.2 times)', 'times'),
  p8New45x: num(1.1, '1.1 times', RERUN, '4.5x 0.23 to 0.26 (1.1 times)', 'times'),
  p9New: num(2.7, '2.7%', RERUN, '| 2.7%, 16.8 yrs, 77% wrong leader, gain 0.041', '%'),
  p9WrongNew: num(77, '77%', RERUN, '| 2.7%, 16.8 yrs, 77% wrong leader, gain 0.041', '%'),
  p14New: num(0.49, '+0.49 people', RERUN, '+0.49 [0.26, 0.71]', 'people'),
  p14NoPeek: num(0.14, '+0.14 people', RERUN, 'Calendar expectation: +0.14 [-0.02, 0.31]', 'people'),
  p16New: num(48, '48%', RERUN, 'At 3x: talk 42%, counting 48%, marks 48%, proof 50%.', '%'),
} satisfies Record<string, Num>
const n = numbers

const project: Project = {
  slug: 'pinnacle-point',
  shelf: 'featured',
  order: 2,
  question: { en: 'Why did early signs of modern behavior on South Africa’s coast keep appearing and fading?' },
  answer: { en: `Recipes with many hidden steps are hard to keep. Teaching as good as experiments measure can hold a recipe of ${n.measuredCovers.display} hidden steps. Six steps would need teaching ${n.boostK6.display} better than trial and error, unless parts have uses of their own.` },
  why: { en: `At Pinnacle Point, near Mossel Bay, people were eating shellfish ${n.pinnacleAge.display}. On this coast, signs of what archaeologists call modern behavior show up, then seem to vanish, then return. Two stories compete. One says the shore was a food windfall that paid for it. The other says the hard part was keeping know-how alive from one generation to the next. We built small simulated worlds to test both.` },
  literature: [
    { who: 'Marean', year: '2014', claim: { en: 'Shellfish timed by the tides and the moon could have fed coastal people and sheltered them in cold times. Tide-timed collecting is a prediction no one has tested yet.' } },
    { who: 'Henrich', year: '2004', claim: { en: 'Small, cut-off groups lose complex skills; larger, connected ones keep them.' } },
    { who: 'Morgan et al.', year: '2015', claim: { en: `In a stone-flaking experiment, learners taught by gesture or by talking did better than learners left to work it out: about ${n.measuredLow.display} times on most measures, up to ${n.measuredHigh.display} times on the chance that a strike works.` } },
    { who: 'Cataldo et al.', year: '2018', claim: { en: 'Gesture carried the teaching effect in stone flaking. Speech alone did no better than no instruction.' } },
    { who: 'Release and Capture (our earlier model)', year: '2026', claim: { en: 'A long, paid-for childhood plus a way to store what was learned should have deepened skills. Our pre-registered test did not find that boost, so we set the idea aside.' }, href: 'research/release-capture.html' },
  ],
  howItWorks: {
    anim: 'schematic',
    steps: [
      { en: `A band of ${n.bandSize.display} foragers lives for ${n.modelYears.display} model years. Model years are not calibrated to real dates.` },
      { en: 'A recipe, such as a glue or a heat-treated stone, has hidden steps. Each step has five settings and only one works. A failed try does not say which step went wrong.' },
      { en: 'Learners try about once a month. A teacher multiplies their progress: the teaching boost. Teaching here is free and perfect, which is generous.' },
      { en: 'The recipe survives if someone holds it every year and at least half the adults hold it in the second half of the run.' },
      { en: `Run ${n.worldsPerCell.display} worlds for each setting (${n.worldsTotal.display} in all) and raise the boost until half the worlds keep the recipe. That is the boost needed.` },
    ],
  },
  scenarios: {
    mode: 'mechanism-only',
    outcome: { en: 'How much better than trial and error teaching must be for a band to keep the recipe (times better), in the main runs where a failed try wastes its own cost again. The cost of failure moves the answer, as each note shows.' },
    worlds: [
      { id: 'steps-4', assumption: { en: 'The recipe has 4 hidden steps' }, result: n.boostK4, spread: { low: n.boostK4Low, high: n.boostK4High }, tag: 'sim',
        note: { en: `From ${n.boostK4NoCost.display} if a failure costs nothing extra to ${n.boostK4HighCost.display} if it costs a lot. In the main runs: not enough at ${n.measuredLow.display} times, enough at ${n.measuredHigh.display} times.` } },
      { id: 'steps-5', assumption: { en: 'The recipe has 5 hidden steps' }, result: n.boostK5, tag: 'sim',
        note: { en: `From ${n.boostK5NoCost.display} if a failure costs nothing extra to ${n.boostK5HighCost.display} if it costs a lot. One more step multiplies the search by five. No measured teaching comes close.` } },
      { id: 'steps-6', assumption: { en: 'The recipe has 6 hidden steps' }, result: n.boostK6, tag: 'sim',
        note: { en: `From ${n.boostK6NoCost.display} if a failure costs nothing extra to ${n.boostK6HighCost.display} if it costs a lot. No known teaching is anywhere near this good.` } },
      { id: 'steps-6-reuse', assumption: { en: 'The recipe has 6 hidden steps, but one part (cord) is already learned for a simpler tool, a net' }, result: n.reuseK6, spread: { low: n.reuseK6Low, high: n.reuseK6High }, tag: 'sim',
        note: { en: `Reused parts shrink the search. If a part pays even ${n.standalonePayoff.display} on its own, people learn it alone and no special teaching is needed.` } },
    ],
    caveat: { en: `The two benchmarks are different stone-flaking measures: taught learners made flakes about ${n.measuredLow.display} times as good, and a single strike was up to ${n.measuredHigh.display} times as likely to work. Reading either as a learning rate for a recipe with hidden steps is our assumption. Values above ${n.interpAbove.display} are good only to about a factor of ${n.interpFactor.display}. Only the first world is within reach. All of this assumes newcomers cannot learn the recipe in stages. If they can climb one step at a time, no boost is needed at all.` },
  },
  matters: { en: `These are stories that are easy to tell and hard to check. The food story survives only in a narrow form: shellfish at the average measured return (${n.shellfishAverage.display}) add ${n.shellfishNothing.display} to band size. The know-how story can produce flickering: past about four hidden steps, measured teaching cannot hold a recipe, so a small band can lose it. But the flickering itself may not be real. With ${n.digSites.display} sites dug, a skill that never disappeared still shows repeated gaps of ${n.gapYears.display} or more in ${n.falseGaps.display} of simulated records. Parts with uses of their own, which rescue a recipe in the model, are something archaeologists can look for.` },
  unsure: [
    { en: 'Model years are not calibrated. The models say what happens in what order, not when.' },
    { en: 'The teaching boost was measured on stone flaking, where learners see how each strike went. Applying it to a recipe with hidden steps is our assumption.' },
    { en: `Marks and leftover tools help a band keep more steps, but they lift a ceiling once, with little sustained growth after that. And they must be right: with teaching ${n.wrongTeach.display} times better and marks of strength ${n.wrongStrength.display}, if ${n.wrongShare.display} of marks point to the wrong step, the worlds keeping ${n.wrongStepsKept.display} steps fall from all to ${n.wrongTraces.display}. With teaching ${n.wrongTeach3x.display} times better it is ${n.wrongTraces3x.display}.` },
    { en: `Simple nets are the one coastal food that grows bands (+${n.netsPeople.display} people and ${n.netsSkill.display} when nets return 1.5 times inland food). The only measured net return is ${n.castNetMeasured.display} inland food, where nets do nothing.` },
    { en: 'The source of the average shellfish return is disputed in our own notes. We are checking it.' },
    { en: `If bands cannot peek at the coming week’s tide when choosing camp, the shore’s gain falls to ${n.p14NoPeek.display}, and the range includes zero.` },
  ],
  corrections: [
    { what: { en: 'P7: share of years with a rare “prophet” who can forecast the tides (rich shore)' }, date: '2026-12-12',
      old: num(2.8, '2.8%', RERUN, '4.5x rare: forecast 2.8% of years, tenure 11.9, student succession 30%', '%'), new: n.p7New },
    { what: { en: 'P8: how much more often a band that remembers the tide is predictable rediscovers the calendar (shore 3 times inland food)' }, date: '2026-12-12',
      old: num(4.5, '4.5 times', RERUN, '| 3x 4.5 times, 4.5x 2.6 times |', 'times'), new: n.p8New3x },
    { what: { en: 'P8: the same, on a richer shore (4.5 times inland food)' }, date: '2026-12-12',
      old: num(2.6, '2.6 times', RERUN, '| 3x 4.5 times, 4.5x 2.6 times |', 'times'), new: n.p8New45x },
    { what: { en: 'P9: years a band has a working forecaster in office, best setting' }, date: '2026-12-12',
      old: num(76, '76%', RERUN, '| 76%, 16.2 yrs, 1.5%, gain 0.087', '%'), new: n.p9New },
    { what: { en: 'P9: years when someone who cannot forecast leads instead' }, date: '2026-12-12',
      old: num(1.5, '1.5%', RERUN, '| 76%, 16.2 yrs, 1.5%, gain 0.087', '%'), new: n.p9WrongNew },
    { what: { en: 'P14: extra people per band from using the shore with a tide calendar (shore 3 times inland food)' }, date: '2026-12-12',
      old: num(0.95, '+0.95 people', RERUN, '| +0.95 people [0.70, 1.19]', 'people'), new: n.p14New },
    { what: { en: 'P16: years led by a working forecaster when the calendar is taught by counting, once counting’s built-in cut in reading error is removed (talk is about the same)' }, date: '2026-12-12',
      old: num(98, '98%', `${R}RESULTS_p16.md`, '| Counting, also used to track the moon | 98% | 100% | 100% |', '%'), new: n.p16New },
  ],
  explore: [
    { label: { en: 'Release and Capture: our earlier model, its lab and results' }, href: 'research/release-capture.html' },
  ],
  readMore: [
    { label: { en: 'E3 results: hidden steps and the teaching boost' }, href: blob(E3) },
    { label: { en: 'E3b results: reusable parts' }, href: blob(E3B) },
    { label: { en: 'E3c results: marks, traces and why there is no ratchet' }, href: blob(E3C) },
    { label: { en: 'The 12 December reruns: what reversed and why' }, href: blob(RERUN) },
    { label: { en: 'Index of every result file' }, href: blob(`${R}RESULTS_INDEX.md`) },
  ],
  changelog: [
    { date: '2026-12-17', text: { en: 'New page, built from the latest result files.' } },
    { date: '2026-12-15', text: { en: 'E3, E3b and E3c: hidden steps, reusable parts, and marks.' } },
    { date: '2026-12-12', text: { en: `We reran P7 to P16 so that a tide calendar had to earn its food on reconstructed Mossel Bay tides. A full calendar turned out to be worth ${n.earnedQuarter.display} of what we had assumed. The prophet, ritual, lore and office results reversed or shrank (above).` } },
    { date: '2026-12-07', text: { en: 'Release and Capture: the pre-registered test of a long, paid-for childhood did not find the predicted boost. We folded the question into these models.' } },
  ],
  numbers,
}
export default project
