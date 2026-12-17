// Schematic, no data: Bailei in the creek model. The habitat map is the grid in the fish model.js
// (rock shelter, biofilm, open water, fast current, deep pool). The highlighted square is what he can
// sense (sensoryRadius = 1: the cells right around him). The path is drawn by hand to show the rule
// "move toward food and cover"; it is not a model run, so nothing here is a result.
import { AnimFrame } from '../../components/anim/AnimFrame'
import { useProgress } from '../../components/anim/usePlayback'

const GRID = [
  'SSFOOOOFSOSS',
  'SFOOCCOOFFSS',
  'FOOCCCOOOFOS',
  'OOCCCDDDOOFO',
  'FOOODDDDSOFO',
  'SFFODDDSSFFS',
  'SSSFFOOSSSFS',
]
const HABITAT: Record<string, { label: string; fill: string }> = {
  S: { label: 'Rock shelter', fill: '#8a8174' },
  F: { label: 'Biofilm to graze', fill: '#9cb97a' },
  O: { label: 'Open water', fill: '#dbe8ec' },
  C: { label: 'Fast current', fill: '#9cc0d8' },
  D: { label: 'Deep pool', fill: '#557f9c' },
}
// Hand-drawn, one cell per move: drop in over open water, graze, hide, graze again, end under rock.
const PATH: [number, number][] = [[2, 1], [1, 1], [0, 0], [1, 1], [0, 2], [1, 3], [0, 4], [1, 5], [0, 6]]
const CELL = 40
const W = GRID[0].length * CELL
const H = GRID.length * CELL

function Creek() {
  const progress = useProgress()
  const at = progress * (PATH.length - 1)
  const i = Math.min(PATH.length - 2, Math.floor(at))
  const t = Math.min(1, at - i)
  const [x0, y0] = PATH[i]
  const [x1, y1] = PATH[i + 1]
  const x = x0 + (x1 - x0) * t
  const y = y0 + (y1 - y0) * t
  const trail = PATH.slice(0, i + 1).concat([[x, y]]).map(([px, py]) => `${px * CELL + CELL / 2},${py * CELL + CELL / 2}`).join(' ')
  return <svg viewBox={`0 0 ${W} ${H}`} role="img" aria-label="A creek drawn as a grid of rock shelter, biofilm, open water, fast current and deep pool. A pale fish moves one cell at a time toward food and cover, and a square around him marks the only water he can sense." style={{ display: 'block', width: '100%', flex: '1 1 auto', minHeight: 0, overflow: 'hidden' }}>
    {GRID.map((row, gy) => [...row].map((code, gx) =>
      <rect key={`${gx}-${gy}`} x={gx * CELL} y={gy * CELL} width={CELL} height={CELL} fill={HABITAT[code].fill} stroke="#ffffff" strokeWidth={1} />))}
    <polyline points={trail} fill="none" stroke="#1b2725" strokeOpacity={0.45} strokeWidth={2} strokeDasharray="4 4" />
    <rect data-sense="true" x={(x - 1) * CELL} y={(y - 1) * CELL} width={CELL * 3} height={CELL * 3} fill="#ffffff" fillOpacity={0.18} stroke="#1b2725" strokeWidth={3} rx={4} />
    <ellipse cx={x * CELL + CELL / 2} cy={y * CELL + CELL / 2} rx={13} ry={7} fill="#f4b49c" stroke="#1b2725" strokeWidth={1.5} />
  </svg>
}

export default function Hero() {
  return <AnimFrame kind="schematic" aspect={2.3} durationMs={8000} labels={{ text: 'The diagram as text' }}
    caption="Bailei in the creek model. He senses only the water right around him (the square), and each move goes toward food and cover. The path is drawn by hand to show the rule, not taken from a model run."
    textEquivalent={<ul>
      <li>The creek is a grid of habitat cells: {Object.values(HABITAT).map(h => h.label.toLowerCase()).join(', ')}.</li>
      <li>The fish sees only the cells touching his own. He cannot see the rest of the creek.</li>
      <li>Each move picks a nearby cell, favoring food and cover and avoiding fast current and open water.</li>
      <li>The path shown is a hand-drawn example of that rule, not a result.</li>
    </ul>}>
    <div data-hero="creek" style={{ display: 'flex', flexDirection: 'column', height: '100%', gap: '.5rem' }}>
      <Creek />
      <ul aria-hidden="true" style={{ display: 'flex', flexWrap: 'wrap', gap: '.25rem 1rem', margin: 0, padding: 0, listStyle: 'none', fontSize: '.85rem' }}>
        {Object.entries(HABITAT).map(([code, h]) => <li key={code} style={{ display: 'flex', alignItems: 'center', gap: '.35rem' }}>
          <span style={{ width: '.8rem', height: '.8rem', background: h.fill, border: '1px solid #1b2725', display: 'inline-block' }} />{h.label}</li>)}
        <li style={{ display: 'flex', alignItems: 'center', gap: '.35rem' }}><span style={{ width: '.8rem', height: '.8rem', border: '2px solid #1b2725', display: 'inline-block' }} />What he can sense</li>
      </ul>
    </div>
  </AnimFrame>
}
