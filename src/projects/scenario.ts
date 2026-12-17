import type { Num, Scenarios, World } from './types'

/** The world whose result is nearest the observed value; null when there is no observed target. Ties go to the first world. */
export function closestWorld(s: Scenarios): string | null {
  if (s.mode !== 'observed-target' || s.worlds.length === 0) return null
  let best = s.worlds[0]
  for (const world of s.worlds) if (Math.abs(world.result.value - s.observed.value) < Math.abs(best.result.value - s.observed.value)) best = world
  return best.id
}

const trim = (n: number) => Number(n.toPrecision(3)).toString()
/** Plain-words gap, e.g. "0.4 above what we see". */
export function gapText(world: World, observed: Num): string {
  const gap = world.result.value - observed.value
  if (Math.abs(gap) < 1e-9) return 'matches what we see'
  const amount = trim(Math.abs(gap))
  const unit = observed.unit ? ' ' + (amount === '1' ? observed.unit.replace(/s$/, '') : observed.unit) : ''
  return `${amount}${unit} ${gap > 0 ? 'above' : 'below'} what we see`
}
