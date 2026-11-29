// Master clock for video playback in the editor and preview. All videos follow one
// timeline starting at t=0 (same as export), so motion is continuous across slides.
import { useStore } from './store'
import { getVideo } from './media'
import type { VideoLayer } from '../../shared/model'
import { MAX_VIDEO_SECONDS } from '../../shared/model'

let t = 0
let last = 0
let raf = 0
const listeners = new Set<(t: number) => void>()

export const onClock = (fn: (t: number) => void) => {
  listeners.add(fn)
  return () => {
    listeners.delete(fn)
  }
}
export const clockTime = () => t

function videoLayers(): VideoLayer[] {
  return (useStore.getState().project?.layers.filter((l) => l.type === 'video') ?? []) as VideoLayer[]
}

export function timelineLength(): number {
  const v = videoLayers()
  return Math.min(MAX_VIDEO_SECONDS, Math.max(0, ...v.map((x) => x.trimEnd - x.trimStart)))
}

function targetTime(v: VideoLayer, time: number) {
  const len = Math.max(0.01, v.trimEnd - v.trimStart)
  return v.trimStart + (v.loop ? time % len : Math.min(time, len - 0.001))
}

function sync(playing: boolean) {
  const { workDir } = useStore.getState()
  for (const l of videoLayers()) {
    const el = getVideo(l.id, workDir, l.asset)
    el.muted = l.muted || !playing
    const target = targetTime(l, t)
    const ended = !l.loop && t >= l.trimEnd - l.trimStart
    if (playing && !ended) {
      if (Math.abs(el.currentTime - target) > 0.25) el.currentTime = target
      if (el.paused) el.play().catch(() => {})
    } else {
      if (!el.paused) el.pause()
      if (Math.abs(el.currentTime - target) > 0.02) el.currentTime = target
    }
  }
  listeners.forEach((f) => f(t))
}

function tick(now: number) {
  const dt = (now - last) / 1000
  last = now
  const len = timelineLength()
  t += dt
  if (len > 0 && t >= len) t = 0
  sync(true)
  raf = requestAnimationFrame(tick)
}

export function play() {
  if (raf) return
  last = performance.now()
  useStore.setState({ playing: true })
  raf = requestAnimationFrame(tick)
}

export function pause() {
  cancelAnimationFrame(raf)
  raf = 0
  useStore.setState({ playing: false })
  sync(false)
}

export function togglePlay() {
  if (raf) pause()
  else play()
}

export function seek(time: number) {
  t = Math.max(0, time)
  sync(!!raf)
}

/** Re-sync paused frames after trims change. */
export function refreshFrames() {
  if (!raf) sync(false)
}
