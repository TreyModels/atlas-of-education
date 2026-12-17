// Blue Lightning, the About page: the fish story from Dr. Trey Menefee's essay "My Computational Turn",
// condensed, and why he models. Every figure is read from the fish files committed under
// public/research/small-worlds/fish/ (commit 'worktree': check-numbers reads them from disk).
// The release counts are rerun from the published model.js (results-2026-12-17.json); the bundle README's
// older table (108, 6, 74) does not come out of that code, so it appears only as the struck-through old values.
import type { Num, Project, Source } from '../types'

const FISH = 'public/research/small-worlds/fish/'
const src = (file: string, locator: string): Source => ({ repo: 'atlas-of-education', commit: 'worktree', path: FISH + file, locator })
const num = (value: number, display: string, file: string, locator: string, unit?: string): Num => ({ value, display, unit, source: src(file, locator) })
const RESULTS = 'results-2026-12-17.json'

const numbers = {
  blueyLived: num(3, 'about three months', 'assumptions.md', 'First betta lived roughly three months.', 'months'),
  jarVolume: num(0.45, '0.45 liters', 'toy-models.js', 'function jar({ volume = 0.45,', 'liters'),
  gantenPh: num(5.9, '5.9', 'sources.md', 'Ganten measured at `pH 5.9–5.93`'),
  jarMedianAcid: num(99, '99 days', RESULTS, '{"ph": 5.9, "medianSurvivalDay": 99', 'days'),
  jarMedianNeutral: num(22, '22 days', RESULTS, '{"ph": 7.4, "medianSurvivalDay": 22', 'days'),
  neutralPh: num(7.4, '7.4', RESULTS, '{"ph": 7.4,'),
  trials: num(5000, '5,000', RESULTS, '"trials": 5000'),
  seed: num(6971, '6971', RESULTS, '"seed": 6971'),
  releasesDefault: num(159, '159', RESULTS, '{"id": "default", "change": "none", "algaeEaterPurchased": 562, "releases": 159', 'releases'),
  releasesResearch: num(12, '12', RESULTS, '{"id": "research-first", "change": "researchFirst: 1", "algaeEaterPurchased": 60, "releases": 12', 'releases'),
  releasesNonNative: num(116, '116', RESULTS, '{"id": "knows-non-native", "change": "nativeAssumption: 0", "algaeEaterPurchased": 562, "releases": 116', 'releases'),
} satisfies Record<string, Num>
const n = numbers

const project: Project = {
  slug: 'blue-lightning',
  shelf: 'teaching',
  order: 0,
  question: { en: 'Why would anyone build a model of a pet fish?' },
  answer: { en: 'Because code can be checked and a confident chatbot answer can’t. Dr. Trey Menefee on a betta in a jar, an algae eater dropped off a bridge, and the small models that came out of them.' },
  why: { en: 'I tipped a plastic cup over a bridge rail in Longdong, Guangzhou, and watched a pale albino algae eater hit the creek and dart out of sight. The night before, I had planned to flush him, until ChatGPT walked me through what a brutal death that would be. He had started chasing my betta, Hongbao. The shop that sold him had shut, I had no second tank, and as a foreigner in China I had nobody to call. Only after he vanished did I name him Bailei (白雷), my broken-Chinese try at “White Lightning.” Walking back to my e-bike, I thought: I wonder what is actually going to happen to him, and I bet I can model it.' },
  literature: [
    { who: 'Emerson et al.', year: '1975', claim: { en: 'Worked out how ammonia in water splits between a less toxic and a more toxic form as pH and temperature change. The jar model uses their equation.' }, href: 'https://ask.ifas.ufl.edu/publication/fa031' },
    { who: 'Jakob von Uexküll', year: '1934', claim: { en: 'Every animal lives inside its own sensory world, its Umwelt. In the creek model, Bailei senses only the patch of water right around him.' } },
    { who: 'Craig Reynolds', year: '1986', claim: { en: 'Got a convincing bird flock from three local rules, with no bird in charge and no bird seeing the whole flock. Simple rules, run together, can produce something nobody wrote down.' } },
    { who: 'Scott E. Page', year: 'Model Thinking course', claim: { en: 'Look at a social question through several models, each catching a different mechanism. I watched these lectures during my PhD and have thought this way since.' }, href: 'https://online.umich.edu/courses/model-thinking/' },
    { who: 'Gertzen et al.', year: '2008', claim: { en: 'Showed how fish released from home aquariums add to invasion pressure in city waters.' }, href: 'https://cdnsciencepub.com/doi/abs/10.1139/f08-056' },
  ],
  howItWorks: {
    anim: 'schematic',
    steps: [
      { en: `Bluey, a blue betta from a man selling fish off a bicycle, lived ${n.blueyLived.display} in a small plastic jar of bottled mineral water, then turned gray under his chin and died.` },
      { en: `I photographed the jar on a table next to a cigarette lighter. AI used the lighter for scale and put the jar at about ${n.jarVolume.display}.` },
      { en: `From a photo of the water bottle, it found a published lab test of that brand: pH about ${n.gantenPh.display}, fairly acidic.` },
      { en: `It put the Emerson ammonia equation and some guessed damage and death rates into code. At pH ${n.gantenPh.display}, almost all the ammonia stays in the less toxic form, and the modeled median survival is ${n.jarMedianAcid.display}. At pH ${n.neutralPh.display}, it is ${n.jarMedianNeutral.display}.` },
      { en: 'That is close to how long Bluey actually lived. But I had already told it when he died, so this is a retrospective explanation, not a prediction. What it gave me was a mechanism to test: the acidic water I happened to buy may have protected him.' },
    ],
  },
  scenarios: {
    mode: 'mechanism-only',
    outcome: { en: `How many simulated buyers end up dropping an algae eater into a river, out of ${n.trials.display} runs of the whole story (seed ${n.seed.display})` },
    worlds: [
      { id: 'default', assumption: { en: 'Default settings: every step, from the impulse betta to the closed shop, left to chance' }, result: n.releasesDefault, tag: 'sim' },
      { id: 'research-first', assumption: { en: 'The buyer looks up the algae eater before buying it, not after' }, result: n.releasesResearch, tag: 'sim', note: { en: 'A small count, so the noisiest of the three.' } },
      { id: 'knows-non-native', assumption: { en: 'The buyer knows the “Chinese” algae eater is not native to the creek' }, result: n.releasesNonNative, tag: 'sim' },
    ],
    caveat: { en: 'These are runs of a toy model with invented assumptions, not estimates of how often real people release fish. They show how much timing matters inside the model. The real effect would need evidence about how people respond to such advice.' },
  },
  matters: { en: 'When I tried to score species for conservation with a chatbot, I gave it the same rules for each animal and the numbers came out completely different. Another chatbot told me it had run a Monte Carlo simulation, then said it didn’t know whether it really had. A chat answer can sound like a calculation without being one. Code is different: the math works or it doesn’t, and anyone can rerun it. I want to do the same for the social world, with many models per question, the way Scott Page taught. Atlas Worlds is my try at Wikipedia crossed with GitHub: explanations that come with models people can run, dispute and improve.' },
  unsure: [
    { en: 'Almost every coefficient is a guess. I put the first toy models together in one Sunday conversation with AI.' },
    { en: 'I never measured the pH in Bluey’s jar. The gray patch could have been disease or other stress; the model includes ammonia damage without showing that ammonia killed him.' },
    { en: 'I don’t know how much cold Bailei’s species can take. If you are a fisheries biologist who has measured it, you could improve the model quickly by replacing my guess with your number.' },
    { en: 'I did no ecological survey of the creek. The US Fish and Wildlife Service rates this species’ ecological risk as uncertain, and even one fish can compete or carry disease. Other introduced fish would have been a better comparison than the Burmese python I had in mind on the bridge.' },
    { en: 'The release counts come from one seed. More runs would make them more precise, but only better assumptions would bring them closer to the real world.' },
    { en: 'You can check and change all of it. Clone the code from GitHub, change an assumption and send the change, or publish your own version. Ask ChatGPT, Claude, Kimi or DeepSeek to read the code with you and explain each assumption; the ones that can run code can rerun it.' },
  ],
  corrections: [
    { what: { en: 'Releases at default settings, from the table in the fish bundle’s README (an earlier version of the code)' }, old: num(108, '108', 'README.md', '| Default, all upstream gates sampled | 493 | 108 | 56 |'), new: n.releasesDefault, date: '2026-12-17' },
    { what: { en: 'Releases when the buyer researches first' }, old: num(6, '6', 'README.md', '| Research before purchase (`researchFirst=1`) | 52 | 6 | 1 |'), new: n.releasesResearch, date: '2026-12-17' },
    { what: { en: 'Releases when the buyer knows the fish isn’t native' }, old: num(74, '74', 'README.md', '| Knows species is non-native (`nativeAssumption=0`) | 493 | 74 | 41 |'), new: n.releasesNonNative, date: '2026-12-17' },
  ],
  explore: [
    { label: { en: 'Seven small worlds you can run in your browser: the pet buyer, the jar, the toilet, the shop, the escape and more' }, href: 'research/small-worlds/fish/labs.html' },
    { label: { en: 'The whole story as one model, with what-if presets' }, href: 'research/small-worlds/fish/index.html' },
  ],
  readMore: [
    { label: { en: 'The code on GitHub: clone it, change an assumption, send a change' }, href: 'https://github.com/TreyModels/atlas-of-education' },
    { label: { en: 'Every assumption: what was observed, what is known, what is guessed' }, href: 'research/small-worlds/fish/assumptions.md' },
    { label: { en: 'The sources behind the fish models' }, href: 'research/small-worlds/fish/sources.md' },
  ],
  changelog: [
    { date: '2026-12-17', text: { en: 'Page added, condensed from the essay “My Computational Turn.” Release counts rerun from the published fish code, which gives the same numbers as the essay.' } },
  ],
  numbers,
}

export default project
