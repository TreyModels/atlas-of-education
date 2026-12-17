// 100 able pupils from the poorest tenth of families and 100 from the richest tenth set off together.
// Dots that settle in the top row won a top-university place (median across the 342 settings).
// "Did not" is the exact complement of the stored median, so the counts match the stored results.
import { AgentFlow } from '../../components/anim/AgentFlow'
import { AnimFrame } from '../../components/anim/AnimFrame'
import { SyncedWorlds } from '../../components/anim/SyncedWorlds'
import type { Project } from '../types'

export default function Hero({ project }: { project: Project; language: string }) {
  const { poor10Top, rich10Top, poor10Next, poor10Spread } = project.numbers
  const rest = (share: number) => `${Math.round(100 - share)}%`
  const worlds = [
    { id: 'poorest', label: 'Poorest tenth of families', top: poor10Top },
    { id: 'richest', label: 'Richest tenth of families', top: rich10Top },
  ]
  return <AnimFrame kind="stored-endpoint-reveal" aspect={3.4} durationMs={7000}
    caption={`Each dot is one able pupil: same starting ability, different family. Most of the poorest group who miss out land just one rung down (${poor10Next.display} finish in the next tenth).`}
    textEquivalent={<ul>
      <li>Poorest tenth: {poor10Top.display} win a top-university place (range across settings {poor10Spread.display}); {rest(poor10Top.value)} do not.</li>
      <li>Richest tenth: {rich10Top.display} win a place; {rest(rich10Top.value)} do not.</li>
    </ul>}>
    <SyncedWorlds worlds={worlds} render={world => <AgentFlow label={world.label} particles={100} seed={world.id === 'poorest' ? 11 : 23} tone={world.id === 'poorest' ? 'world' : 'muted'}
      gates={[{ label: 'Top-university place', share: world.top.value, display: world.top.display }, { label: 'No top place', share: 100 - world.top.value, display: rest(world.top.value) }]} />} />
  </AnimFrame>
}
