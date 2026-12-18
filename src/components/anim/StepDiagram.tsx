// Steps light up one at a time on the frame's clock; all are lit when the clock ends or under reduced motion.
import { useProgress } from './usePlayback'

export function StepDiagram({ steps }: { steps: string[] }) {
  const progress = useProgress()
  const lit = progress >= 1 ? steps.length : Math.floor(progress * steps.length) + 1
  return <ol className="step-diagram">
    {steps.map((step, i) => <li key={i} className={i < lit ? 'is-lit' : ''} aria-current={i === lit - 1 && progress < 1 ? 'step' : undefined}>{step}</li>)}
  </ol>
}
