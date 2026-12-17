// Particles (pupils, households, foragers) set off together and settle into one row per outcome.
// The settled picture is a unit chart: the number of dots in row i is exactly round(share_i × particles),
// using largest remainders so the rows always add up to `particles`.
import { useEffect, useMemo, useRef } from 'react'
import { allocate } from './allocate'
import { useProgress } from './usePlayback'

export type Gate = { label: string; share: number; display: string }

function rng(seed: number) {
  let s = seed >>> 0 || 1
  return () => { s ^= s << 13; s ^= s >>> 17; s ^= s << 5; return (s >>> 0) / 4294967296 }
}
const ease = (t: number) => (t < 0 ? 0 : t > 1 ? 1 : 1 - Math.pow(1 - t, 3))
const TRAVEL = 0.55 // share of the clock each dot spends travelling

export function AgentFlow({ gates, particles, seed, label, tone = 'world' }: { gates: Gate[]; particles: number; seed: number; label?: string; tone?: 'world' | 'observed' | 'muted' }) {
  const progress = useProgress()
  const canvas = useRef<HTMLCanvasElement>(null)
  const counts = useMemo(() => allocate(gates.map(gate => gate.share), particles), [gates, particles])
  const plan = useMemo(() => {
    const random = rng(seed)
    const destinations = counts.flatMap((count, gate) => Array.from({ length: count }, (_, slot) => ({ gate, slot })))
    for (let i = destinations.length - 1; i > 0; i--) { const j = Math.floor(random() * (i + 1)); [destinations[i], destinations[j]] = [destinations[j], destinations[i]] }
    return destinations.map((destination, i) => ({ ...destination, start: (i / destinations.length) * (1 - TRAVEL), y0: random(), wobble: random() * 2 - 1 }))
  }, [counts, seed])
  const arrived = counts.map((_, gate) => plan.filter(p => p.gate === gate && p.start + TRAVEL <= progress + 1e-9).length)

  useEffect(() => {
    const node = canvas.current; if (!node) return
    const draw = () => {
      const { width, height } = node.getBoundingClientRect(); if (!width || !height) return
      const ratio = window.devicePixelRatio || 1
      if (node.width !== Math.round(width * ratio)) { node.width = Math.round(width * ratio); node.height = Math.round(height * ratio) }
      const context = node.getContext('2d'); if (!context) return
      context.setTransform(ratio, 0, 0, ratio, 0, 0); context.clearRect(0, 0, width, height)
      const style = getComputedStyle(node)
      const color = style.color, guide = style.borderTopColor
      const rowHeight = height / gates.length
      const gridLeft = width * 0.3, gridWidth = width - gridLeft
      const top = 26, usable = Math.max(8, rowHeight - top - 10)
      const most = Math.max(1, ...counts)
      // Few rows, many columns: each outcome reads as a bar whose length is its count.
      let rows = Math.max(1, Math.min(5, Math.ceil(most / 20)))
      let pitch = Math.min(16, usable / rows, gridWidth / Math.ceil(most / rows))
      while (rows * Math.floor(gridWidth / pitch) < most) { rows++; pitch = Math.min(16, usable / rows, gridWidth / Math.ceil(most / rows)) }
      const radius = Math.max(1, Math.min(5, pitch * 0.36))
      context.strokeStyle = guide; context.lineWidth = 1
      for (let g = 1; g < gates.length; g++) { context.beginPath(); context.moveTo(gridLeft - pitch, g * rowHeight); context.lineTo(width, g * rowHeight); context.stroke() }
      context.fillStyle = color
      for (const p of plan) {
        const t = (progress - p.start) / TRAVEL
        if (t < 0) continue
        const row = p.slot % rows, column = Math.floor(p.slot / rows)
        const tx = gridLeft + column * pitch + pitch / 2
        const ty = p.gate * rowHeight + top + row * pitch + pitch / 2
        const sx = radius * 2 + p.y0 * width * 0.08, sy = height * (0.15 + 0.7 * p.y0)
        const k = ease(t)
        const x = sx + (tx - sx) * k
        const y = sy + (ty - sy) * k + Math.sin(k * Math.PI) * p.wobble * rowHeight * 0.18
        context.globalAlpha = t >= 1 ? 1 : 0.55 + 0.45 * k
        context.beginPath(); context.arc(x, y, radius, 0, Math.PI * 2); context.fill()
      }
      context.globalAlpha = 1
    }
    draw()
    const observer = typeof ResizeObserver === 'undefined' ? null : new ResizeObserver(draw)
    observer?.observe(node)
    return () => observer?.disconnect()
  }, [progress, plan, counts, gates.length])

  return <div className="agent-flow" data-counts={arrived.join(',')} data-total={particles}>
    {label && <p className="agent-flow-label">{label}</p>}
    <div className="agent-flow-stage">
      <canvas ref={canvas} className={`agent-flow-canvas tone-${tone}`} aria-hidden="true" />
      <ol className="agent-flow-gates" aria-hidden="true">
        {gates.map((gate, i) => <li key={gate.label} style={{ height: `${100 / gates.length}%` }}>
          <span className="gate-label">{gate.label}</span>
          <span className="gate-value">{progress >= 1 ? gate.display : `${Math.round((arrived[i] / particles) * 100)}%`}</span>
        </li>)}
      </ol>
    </div>
  </div>
}
