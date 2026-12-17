// "If you assume X you get this": every world on one shared scale, with what we see in the real
// world drawn as one line across all of them. Bars grow once when the block scrolls into view.
import { useEffect, useRef, useState } from 'react'
import type { Language } from '../../types'
import { closestWorld, gapText, noneClose } from '../scenario'
import { chromeText, pick } from '../text'
import type { Scenarios } from '../types'
import { ClaimTag } from './ClaimTag'

const CAVEAT = 'Matching the real numbers does not prove an assumption is true; other assumptions might match too.'

export function ScenarioCompare({ scenarios, language }: { scenarios: Scenarios; language: Language }) {
  const c = (value: string) => chromeText(value, language)
  const p = (text: { en: string; zh?: string }) => pick(text, language).value
  const observed = scenarios.mode === 'observed-target' ? scenarios.observed : null
  const closest = closestWorld(scenarios)
  const none = noneClose(scenarios)
  const top = Math.max(...scenarios.worlds.map(world => world.spread?.high.value ?? world.result.value), observed?.value ?? 0) * 1.12 || 1
  const at = (value: number) => `${Math.max(0, Math.min(100, (value / top) * 100))}%`

  const ref = useRef<HTMLDivElement>(null)
  const [shown, setShown] = useState(false)
  useEffect(() => {
    const node = ref.current
    if (!node || typeof IntersectionObserver === 'undefined' || matchMedia('(prefers-reduced-motion: reduce)').matches) { setShown(true); return }
    const observer = new IntersectionObserver(entries => { if (entries.some(entry => entry.isIntersecting)) { setShown(true); observer.disconnect() } }, { threshold: 0.35 })
    observer.observe(node)
    return () => observer.disconnect()
  }, [])

  return <div className="scenarios">
    <p className="scenarios-outcome">{p(scenarios.outcome)}</p>
    <div className={`worlds${shown ? ' is-shown' : ''}${observed ? ' has-observed' : ''}`} ref={ref} style={observed ? { ['--observed' as string]: at(observed.value) } : undefined}>
      {observed && <div className="reality-line" aria-hidden="true"><span>{c('What we see')}: {observed.display}</span></div>}
      {scenarios.worlds.map(world => {
        const isClosest = !none && world.id === closest
        return <div className="world" key={world.id} data-world={world.id} data-closest={isClosest ? 'true' : 'false'}>
          <div className="world-label">
            <p className="world-assumption">{p(world.assumption)}</p>
            <ClaimTag tag={world.tag} language={language} />
            {isClosest && <span className="closest-badge">{c('Closest to what we see')}</span>}
          </div>
          <div className="world-track">
            {world.spread && <span className="world-spread" title={c('Range across runs')} style={{ left: at(world.spread.low.value), width: `calc(${at(world.spread.high.value)} - ${at(world.spread.low.value)})` }} />}
            <span className="world-bar" style={{ ['--to' as string]: at(world.result.value) }} />
          </div>
          <p className="world-value"><strong>{world.result.display}</strong>
            {world.spread && <span className="world-range"> ({world.spread.low.display}–{world.spread.high.display})</span>}
            {observed && <span className="world-gap">{gapText(world, observed)}</span>}
          </p>
          {world.note && <p className="world-note">{p(world.note)}</p>}
        </div>
      })}
    </div>
    {none && <p className="scenarios-none">{c('None of these worlds reproduces what we see.')}</p>}
    {scenarios.mode === 'observed-target' && <p className="scenarios-caveat">{c(CAVEAT)}</p>}
    {scenarios.caveat && <p className="scenarios-caveat">{p(scenarios.caveat)}</p>}
  </div>
}
