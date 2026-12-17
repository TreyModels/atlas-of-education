import { createContext, useContext, useEffect, useRef, useState, type RefObject } from 'react'
import { useReducedMotion } from './useReducedMotion'

export type Playback = { progress: number; playing: boolean; done: boolean; play: () => void; pause: () => void; replay: () => void }

/** One clock from 0 to 1 over `durationMs`. Starts when the element is on screen, pauses when it leaves.
 *  Under reduced motion it starts at the end state and never runs requestAnimationFrame until asked to play. */
export function usePlayback(durationMs: number, target: RefObject<Element | null>): Playback {
  const reduced = useReducedMotion()
  const [progress, setProgress] = useState(reduced ? 1 : 0)
  const [wanted, setWanted] = useState(!reduced)
  const [visible, setVisible] = useState(false)
  const last = useRef<number | null>(null)

  useEffect(() => { if (reduced) { setWanted(false); setProgress(1) } }, [reduced])
  useEffect(() => {
    const node = target.current
    if (!node || typeof IntersectionObserver === 'undefined') { setVisible(true); return }
    const observer = new IntersectionObserver(entries => setVisible(entries.some(entry => entry.isIntersecting)), { threshold: 0.25 })
    observer.observe(node)
    return () => observer.disconnect()
  }, [target])

  const running = wanted && visible && progress < 1
  useEffect(() => {
    if (!running) { last.current = null; return }
    let frame = 0
    const tick = (now: number) => {
      const step = last.current === null ? 0 : now - last.current
      last.current = now
      setProgress(previous => Math.min(1, previous + step / durationMs))
      frame = requestAnimationFrame(tick)
    }
    frame = requestAnimationFrame(tick)
    return () => cancelAnimationFrame(frame)
  }, [running, durationMs])

  return {
    progress, playing: running, done: progress >= 1,
    play: () => { if (progress >= 1) setProgress(0); setWanted(true) },
    pause: () => setWanted(false),
    replay: () => { setProgress(0); setWanted(true) },
  }
}

export const PlaybackContext = createContext<number>(1)
/** Progress (0–1) of the nearest AnimFrame; 1 outside a frame. */
export const useProgress = () => useContext(PlaybackContext)
