// Every animation sits in a frame that reserves its space, says what kind of picture it is,
// can be paused, and carries its numbers as text.
import { useRef, type ReactNode } from 'react'
import type { AnimKind } from '../../projects/types'
import { PlaybackContext, usePlayback } from './usePlayback'
import './anim.css'

const KIND: Record<AnimKind, string> = { 'stored-trajectory': 'Stored model run', 'stored-endpoint-reveal': 'Stored results, revealed', schematic: 'Diagram, no data' }

export function AnimFrame({ kind, aspect, caption, textEquivalent, durationMs, children, labels = {} }: {
  kind: AnimKind; aspect: number; caption: string; textEquivalent: ReactNode; durationMs: number; children: ReactNode
  labels?: Partial<Record<'play' | 'pause' | 'replay' | 'text' | AnimKind, string>>
}) {
  const ref = useRef<HTMLElement>(null)
  const playback = usePlayback(durationMs, ref)
  const label = (key: keyof typeof labels, fallback: string) => labels[key] ?? fallback
  const control = playback.playing ? 'pause' : playback.done ? 'replay' : 'play'
  return <figure className="anim-frame" ref={ref} data-kind={kind}>
    <div className="anim-stage" style={{ ['--aspect' as string]: String(aspect) }}>
      <PlaybackContext.Provider value={playback.progress}>{children}</PlaybackContext.Provider>
    </div>
    <figcaption>
      <span className="anim-caption">{caption}</span>
      <span className="anim-kind-label">{label(kind, KIND[kind])}</span>
      {(durationMs > 5000 || playback.done || !playback.playing) && <button type="button" className="anim-control" data-control={control}
        onClick={() => (control === 'pause' ? playback.pause() : control === 'replay' ? playback.replay() : playback.play())}>
        {label(control, control === 'pause' ? 'Pause' : control === 'replay' ? 'Play again' : 'Play')}</button>}
    </figcaption>
    <details className="anim-text"><summary>{label('text', 'Numbers as text')}</summary>{textEquivalent}</details>
  </figure>
}
