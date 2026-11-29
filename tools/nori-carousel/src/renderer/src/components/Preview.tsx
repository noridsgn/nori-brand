// Phone-frame preview: one slide at a time, swipe/drag, arrows, dots, videos playing.
import { useEffect, useRef, useState } from 'react'
import { Stage, Layer as KLayer, Group } from 'react-konva'
import type Konva from 'konva'
import { useStore } from '../store'
import { slideSize, stripSize } from '../../../shared/model'
import { Background, LayerNode } from './SceneNodes'
import { onClock, play, pause } from '../playback'

const PHONE_W = 360

export default function Preview() {
  const project = useStore((s) => s.project)!
  const workDir = useStore((s) => s.workDir)
  const [idx, setIdx] = useState(0)
  const [drag, setDrag] = useState(0)
  const start = useRef<number | null>(null)
  const layerRef = useRef<Konva.Layer>(null)
  const { w: SW, h: SH } = slideSize(project)
  const { w: W } = stripSize(project)
  const k = PHONE_W / SW
  const viewH = SH * k
  const n = project.slideCount
  const hasVideo = project.layers.some((l) => l.type === 'video')

  useEffect(() => {
    if (hasVideo) play()
    const off = onClock(() => layerRef.current?.batchDraw())
    return () => {
      off()
      pause()
    }
  }, [hasVideo])

  useEffect(() => {
    const key = (e: KeyboardEvent) => {
      e.stopPropagation()
      if (e.key === 'ArrowRight') setIdx((i) => Math.min(n - 1, i + 1))
      if (e.key === 'ArrowLeft') setIdx((i) => Math.max(0, i - 1))
      if (e.key === 'Escape') useStore.setState({ preview: false })
    }
    window.addEventListener('keydown', key, true)
    return () => window.removeEventListener('keydown', key, true)
  }, [n])

  const idxRef = useRef(idx)
  idxRef.current = idx
  const onDown = (e: React.PointerEvent) => {
    e.preventDefault()
    start.current = e.clientX
    let last = 0
    const move = (ev: PointerEvent) => {
      if (start.current === null) return
      let d = ev.clientX - start.current
      const i = idxRef.current
      if ((i === 0 && d > 0) || (i === n - 1 && d < 0)) d *= 0.3 // rubber band at the ends
      last = d
      setDrag(d)
    }
    const up = () => {
      window.removeEventListener('pointermove', move)
      window.removeEventListener('pointerup', up)
      window.removeEventListener('pointercancel', up)
      if (last < -PHONE_W * 0.18) setIdx((i) => Math.min(n - 1, i + 1))
      else if (last > PHONE_W * 0.18) setIdx((i) => Math.max(0, i - 1))
      start.current = null
      setDrag(0)
    }
    window.addEventListener('pointermove', move)
    window.addEventListener('pointerup', up)
    window.addEventListener('pointercancel', up)
  }

  const offset = -idx * PHONE_W + drag
  return (
    <div className="preview-back" onMouseDown={(e) => e.target === e.currentTarget && useStore.setState({ preview: false })}>
      <div className="phone">
        <div className="phone-notch" />
        <div className="ig-header">
          <span className="ig-avatar" />
          <b>nori.dsgn</b>
          <span className="muted">•••</span>
        </div>
        <div className="ig-view" style={{ width: PHONE_W, height: viewH }} onPointerDown={onDown}>
          <div className="ig-strip" style={{ transform: `translateX(${offset}px)`, transition: start.current === null ? 'transform 0.28s cubic-bezier(.2,.8,.2,1)' : 'none' }}>
            <Stage width={W * k} height={viewH} listening={false}>
              <KLayer ref={layerRef}>
                <Group scaleX={k} scaleY={k} clipX={0} clipY={0} clipWidth={W} clipHeight={SH}>
                  <Background project={project} />
                  {project.layers.map((l) => (
                    <LayerNode key={l.id} l={l} workDir={workDir} textScale={1} interactive={false} />
                  ))}
                </Group>
              </KLayer>
            </Stage>
          </div>
          <div className="ig-counter">
            {idx + 1}/{n}
          </div>
        </div>
        <div className="ig-dots">
          {Array.from({ length: n }, (_, i) => (
            <span key={i} className={i === idx ? 'on' : ''} onClick={() => setIdx(i)} />
          ))}
        </div>
        <div className="ig-actions">♡ &nbsp; 💬 &nbsp; ➤</div>
      </div>
      <div className="preview-help">
        Swipe / drag · ← → arrows · Esc to close
        <button className="btn" onClick={() => useStore.setState({ preview: false })}>
          Close preview
        </button>
      </div>
      <button className="preview-nav left" disabled={idx === 0} onClick={() => setIdx(idx - 1)}>
        ‹
      </button>
      <button className="preview-nav right" disabled={idx === n - 1} onClick={() => setIdx(idx + 1)}>
        ›
      </button>
    </div>
  )
}
