// A bar that grows on the frame's clock and settles on the exact stored value.
import { useProgress } from './usePlayback'
import type { Num } from '../../projects/types'

export function Reveal({ value, max, label, tone = 'world' }: { value: Num; max: number; label?: string; tone?: 'world' | 'observed' }) {
  const progress = useProgress()
  const k = 1 - Math.pow(1 - progress, 3)
  const width = Math.max(0, Math.min(1, value.value / (max || 1))) * k * 100
  return <div className={`reveal tone-${tone}`}>
    {label && <span className="reveal-label">{label}</span>}
    <span className="reveal-track"><span className="reveal-bar" style={{ width: `${width}%` }} /></span>
    <span className="reveal-value">{progress >= 1 ? value.display : ' '}</span>
  </div>
}
