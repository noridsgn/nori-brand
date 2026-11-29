import { useEffect, useRef, useState } from 'react'
import type { VideoLayer } from '../../../shared/model'
import { MAX_VIDEO_SECONDS } from '../../../shared/model'
import { useStore } from '../store'
import { assetUrl } from '../api'
import { videoThumbs } from '../media'
import { onClock, refreshFrames, togglePlay, seek, clockTime } from '../playback'

const thumbCache = new Map<string, string[]>()

export default function VideoTrim({ l, onChange }: { l: VideoLayer; onChange: (start: number, end: number) => void }) {
  const workDir = useStore((s) => s.workDir)
  const playing = useStore((s) => s.playing)
  const [thumbs, setThumbs] = useState<string[]>(thumbCache.get(workDir + l.asset) ?? [])
  const [head, setHead] = useState(0)
  const barRef = useRef<HTMLDivElement>(null)
  const D = Math.max(0.01, l.duration)

  useEffect(() => {
    if (thumbCache.has(workDir + l.asset)) return setThumbs(thumbCache.get(workDir + l.asset)!)
    let alive = true
    videoThumbs(assetUrl(workDir, l.asset), D, 10)
      .then((t) => {
        thumbCache.set(workDir + l.asset, t)
        if (alive) setThumbs(t)
      })
      .catch(() => {})
    return () => {
      alive = false
    }
  }, [l.asset, workDir, D])

  useEffect(() => {
    refreshFrames()
  }, [l.trimStart, l.trimEnd])

  useEffect(
    () =>
      onClock((t) => {
        const len = Math.max(0.01, l.trimEnd - l.trimStart)
        setHead(l.trimStart + (l.loop ? t % len : Math.min(t, len)))
      }),
    [l.trimStart, l.trimEnd, l.loop]
  )

  const drag = (which: 'start' | 'end') => (e: React.MouseEvent) => {
    e.preventDefault()
    e.stopPropagation()
    const rect = barRef.current!.getBoundingClientRect()
    const move = (ev: MouseEvent) => {
      const t = Math.max(0, Math.min(D, ((ev.clientX - rect.left) / rect.width) * D))
      let s = l.trimStart
      let en = l.trimEnd
      if (which === 'start') {
        s = Math.min(t, en - 0.1)
        if (en - s > MAX_VIDEO_SECONDS) en = s + MAX_VIDEO_SECONDS
      } else {
        en = Math.max(t, s + 0.1)
        if (en - s > MAX_VIDEO_SECONDS) s = en - MAX_VIDEO_SECONDS
      }
      l = { ...l, trimStart: s, trimEnd: en }
      onChange(s, en)
    }
    const up = () => {
      window.removeEventListener('mousemove', move)
      window.removeEventListener('mouseup', up)
    }
    window.addEventListener('mousemove', move)
    window.addEventListener('mouseup', up)
  }

  const onBarClick = (e: React.MouseEvent) => {
    const rect = barRef.current!.getBoundingClientRect()
    const t = ((e.clientX - rect.left) / rect.width) * D
    if (t >= l.trimStart && t <= l.trimEnd) seek(t - l.trimStart)
  }

  const pct = (t: number) => `${(t / D) * 100}%`
  return (
    <div className="trim">
      <div className="trim-bar" ref={barRef} onMouseDown={onBarClick}>
        <div className="trim-thumbs">
          {thumbs.map((t, i) => (
            <img key={i} src={t} draggable={false} />
          ))}
        </div>
        <div className="trim-shade" style={{ left: 0, width: pct(l.trimStart) }} />
        <div className="trim-shade" style={{ left: pct(l.trimEnd), right: 0 }} />
        <div className="trim-window" style={{ left: pct(l.trimStart), width: `calc(${pct(l.trimEnd - l.trimStart)})` }} />
        <div className="trim-handle" style={{ left: pct(l.trimStart) }} onMouseDown={drag('start')} title="Trim start" />
        <div className="trim-handle end" style={{ left: pct(l.trimEnd) }} onMouseDown={drag('end')} title="Trim end" />
        <div className="trim-head" style={{ left: pct(head) }} />
      </div>
      <div className="trim-row">
        <button className="btn small" onClick={togglePlay}>
          {playing ? '❚❚' : '▶'}
        </button>
        <button className="btn small" onClick={() => seek(0)} title="Back to start">
          ⏮
        </button>
        <span className="mono">
          {l.trimStart.toFixed(2)}s → {l.trimEnd.toFixed(2)}s · {clockTime().toFixed(1)}s
        </span>
      </div>
    </div>
  )
}
