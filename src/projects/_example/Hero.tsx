// Fixture Hero for the animation checks. Made-up numbers.
import { AgentFlow } from '../../components/anim/AgentFlow'
import { AnimFrame } from '../../components/anim/AnimFrame'
import { Reveal } from '../../components/anim/Reveal'
import { StepDiagram } from '../../components/anim/StepDiagram'
import { SyncedWorlds } from '../../components/anim/SyncedWorlds'
import type { Project } from '../types'

const worlds = [
  { id: 'a', label: 'World A', particles: 400, gates: [{ label: 'Small class', share: 0.25, display: '25%' }, { label: 'Big class', share: 0.75, display: '75%' }] },
  { id: 'b', label: 'World B', particles: 100, gates: [{ label: 'Small class', share: 0.6, display: '60%' }, { label: 'Big class', share: 0.4, display: '40%' }] },
]

export default function Hero({ project }: { project: Project; language: string }) {
  const s = project.scenarios!
  const text = <ul>{worlds.map(world => <li key={world.id}>{world.label}: {world.gates.map(gate => `${gate.label} ${gate.display}`).join(', ')}</li>)}
    {s.worlds.map(world => <li key={world.id}>{world.assumption.en}: {world.result.display}</li>)}</ul>
  return <>
    <AnimFrame kind="stored-endpoint-reveal" aspect={2.2} durationMs={6000} caption="Where pupils end up in two made-up worlds." textEquivalent={text}>
      <SyncedWorlds worlds={worlds} render={world => <AgentFlow label={world.label} gates={world.gates} particles={world.particles} seed={7} />} />
    </AnimFrame>
    <AnimFrame kind="stored-endpoint-reveal" aspect={4} durationMs={2500} caption="Each world's result." textEquivalent={text}>
      <div style={{ display: 'grid', gap: '.75rem' }}>{s.worlds.map(world => <Reveal key={world.id} label={world.assumption.en} value={world.result} max={20} />)}</div>
    </AnimFrame>
    <AnimFrame kind="schematic" aspect={3} durationMs={3000} caption="How the made-up model runs." textEquivalent={<p>{project.howItWorks.steps.map(step => step.en).join(' ')}</p>}>
      <StepDiagram steps={project.howItWorks.steps.map(step => step.en)} />
    </AnimFrame>
  </>
}
