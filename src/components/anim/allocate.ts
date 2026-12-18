/** Whole-dot counts for each share, summing to `total` (largest-remainder rounding). */
export function allocate(shares: number[], total: number): number[] {
  const sum = shares.reduce((a, b) => a + b, 0) || 1
  const raw = shares.map(share => (share / sum) * total)
  const counts = raw.map(Math.floor)
  let left = total - counts.reduce((a, b) => a + b, 0)
  const order = raw.map((value, i) => ({ i, rest: value - Math.floor(value) })).sort((a, b) => b.rest - a.rest || a.i - b.i)
  for (let k = 0; left > 0; k = (k + 1) % order.length, left--) counts[order[k].i]++
  return counts
}
