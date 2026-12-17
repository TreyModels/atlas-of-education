// 100 simulated bands try to keep a recipe with 4 hidden steps for 1,000 model years (E3, failure cost f = 1).
// Left: teaching twice as good as trial and error (the measured central value). Right: three times as good.
// Dots that settle in the top row kept the recipe. "Lost it" is the exact complement of the stored count,
// so both rows match RESULTS_e3.md (0 of 100 and 96 of 100).
import { AgentFlow } from '../../components/anim/AgentFlow'
import { AnimFrame } from '../../components/anim/AnimFrame'
import { SyncedWorlds } from '../../components/anim/SyncedWorlds'
import type { Project } from '../types'

export default function Hero({ project }: { project: Project; language: string }) {
  const { cliffTeach2, cliffTeach3, worldsPerCell, modelYears } = project.numbers
  const total = worldsPerCell.value
  const lost = (kept: number) => `${total - kept} of ${total}`
  const worlds = [
    { id: 'teach-2', label: 'Teaching twice as good as trial and error', kept: cliffTeach2 },
    { id: 'teach-3', label: 'Teaching three times as good', kept: cliffTeach3 },
  ]
  return <AnimFrame kind="stored-endpoint-reveal" aspect={3.4} durationMs={7000}
    caption={`Each dot is one simulated band of foragers trying to keep a recipe with 4 hidden steps for ${modelYears.display} model years (not calibrated to real dates). A small gain in teaching flips the result from almost none to almost all: a cliff, not a slope.`}
    textEquivalent={<ul>
      {worlds.map(world => <li key={world.id}>{world.label}: {world.kept.display} bands keep the recipe; {lost(world.kept.value)} lose it.</li>)}
    </ul>}>
    <SyncedWorlds worlds={worlds} render={world => <AgentFlow label={world.label} particles={total} seed={world.id === 'teach-2' ? 7 : 19} tone={world.id === 'teach-2' ? 'muted' : 'world'}
      gates={[{ label: 'Kept the recipe', share: world.kept.value, display: world.kept.display }, { label: 'Lost it', share: total - world.kept.value, display: lost(world.kept.value) }]} />} />
  </AnimFrame>
}
