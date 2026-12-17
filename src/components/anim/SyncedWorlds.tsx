// Several worlds on one clock, so the eye compares them at the same moment.
// Side by side from 768 px, stacked below that.
import type { ReactNode } from 'react'
import { useProgress } from './usePlayback'

export function SyncedWorlds<W extends { id: string }>({ worlds, render }: { worlds: W[]; render: (world: W, progress: number) => ReactNode }) {
  const progress = useProgress()
  return <div className="synced-worlds" style={{ ['--worlds' as string]: worlds.length }}>
    {worlds.map(world => <div className="synced-world" key={world.id} data-world={world.id}>{render(world, progress)}</div>)}
  </div>
}
