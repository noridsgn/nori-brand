import { useCallback, useEffect, useLayoutEffect, useRef, useState } from 'react'
import { Stage, Layer as KLayer, Rect, Line, Text as KText, Transformer, Group } from 'react-konva'
import Konva from 'konva'
import { useStore, commit, addLayers, updateLayer, undo } from '../store'
import { stripSize, slideSize, defaultText, defaultShape, Layer, TextLayer } from '../../../shared/model'
import { layerAABB, Rect as R, intersects } from '../../../shared/geometry'
import { Background, LayerNode } from './SceneNodes'
import { api } from '../api'
import { importFiles } from '../actions'
import { onClock } from '../playback'

interface Guide {
  axis: 'x' | 'y'
  pos: number
}

const SNAP_PX = 8

export function fitView(vw: number, vh: number) {
  const p = useStore.getState().project
  if (!p) return
  const { w, h } = stripSize(p)
  const zoom = Math.min((vw - 120) / w, (vh - 120) / h)
  useStore.setState({ zoom, panX: (vw - w * zoom) / 2, panY: (vh - h * zoom) / 2 })
}

let viewportSize = { w: 1000, h: 800 }
export const getViewportSize = () => viewportSize

export function zoomAt(factor: number, cx = viewportSize.w / 2, cy = viewportSize.h / 2) {
  const { zoom, panX, panY } = useStore.getState()
  const nz = Math.max(0.02, Math.min(8, zoom * factor))
  const wx = (cx - panX) / zoom
  const wy = (cy - panY) / zoom
  useStore.setState({ zoom: nz, panX: cx - wx * nz, panY: cy - wy * nz })
}

export default function CanvasView() {
  const project = useStore((s) => s.project)!
  const workDir = useStore((s) => s.workDir)
  const selection = useStore((s) => s.selection)
  const tool = useStore((s) => s.tool)
  const zoom = useStore((s) => s.zoom)
  const panX = useStore((s) => s.panX)
  const panY = useStore((s) => s.panY)
  const showGuides = useStore((s) => s.showGuides)
  const showSafe = useStore((s) => s.showSafe)
  const snapping = useStore((s) => s.snapping)
  const fitRequest = useStore((s) => s.fitRequest)
  const editingTextId = useStore((s) => s.editingTextId)

  const wrapRef = useRef<HTMLDivElement>(null)
  const stageRef = useRef<Konva.Stage>(null)
  const contentRef = useRef<Konva.Layer>(null)
  const trRef = useRef<Konva.Transformer>(null)
  const [size, setSize] = useState({ w: 0, h: 0 })
  const [guides, setGuides] = useState<Guide[]>([])
  const [spaceDown, setSpaceDown] = useState(false)
  const [marquee, setMarquee] = useState<R | null>(null)
  const [draft, setDraft] = useState<R | null>(null)
  const panning = useRef<{ x: number; y: number; px: number; py: number } | null>(null)
  const dragStart = useRef<Map<string, { x: number; y: number }>>(new Map())
  const downAt = useRef<{ x: number; y: number } | null>(null)

  const { w: SW, h: SH } = slideSize(project)
  const { w: W, h: H } = stripSize(project)

  // Resize observer
  useLayoutEffect(() => {
    const el = wrapRef.current!
    const measure = () => {
      const s = { w: el.clientWidth, h: el.clientHeight }
      viewportSize = s
      setSize(s)
    }
    measure()
    const ro = new ResizeObserver(measure)
    ro.observe(el)
    return () => ro.disconnect()
  }, [])

  useEffect(() => {
    if (size.w > 10) fitView(size.w, size.h)
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [fitRequest, size.w > 10])

  // Space = temporary hand tool
  useEffect(() => {
    const down = (e: KeyboardEvent) => {
      if (e.code === 'Space' && !(e.target instanceof HTMLInputElement) && !(e.target instanceof HTMLTextAreaElement)) {
        e.preventDefault()
        setSpaceDown(true)
      }
    }
    const up = (e: KeyboardEvent) => {
      if (e.code === 'Space') setSpaceDown(false)
    }
    window.addEventListener('keydown', down)
    window.addEventListener('keyup', up)
    return () => {
      window.removeEventListener('keydown', down)
      window.removeEventListener('keyup', up)
    }
  }, [])

  // Redraw video frames while playing / seeking
  useEffect(() => onClock(() => contentRef.current?.batchDraw()), [])

  // Attach transformer to selected, unlocked, visible layers
  useEffect(() => {
    const tr = trRef.current
    const stage = stageRef.current
    if (!tr || !stage) return
    const nodes = selection
      .map((id) => project.layers.find((l) => l.id === id))
      .filter((l): l is Layer => !!l && !l.locked && l.visible && l.id !== editingTextId)
      .map((l) => stage.findOne('#' + l.id))
      .filter(Boolean) as Konva.Node[]
    tr.nodes(nodes)
    tr.getLayer()?.batchDraw()
  }, [selection, project.layers, editingTextId])

  const toWorld = useCallback(
    (sx: number, sy: number) => ({ x: (sx - panX) / zoom, y: (sy - panY) / zoom }),
    [panX, panY, zoom]
  )

  const pointerWorld = () => {
    const pos = stageRef.current!.getPointerPosition()!
    return toWorld(pos.x, pos.y)
  }

  const isPanMode = tool === 'hand' || spaceDown

  // ---------- mouse on stage ----------
  const onStageMouseDown = (e: Konva.KonvaEventObject<MouseEvent>) => {
    const pos = stageRef.current!.getPointerPosition()!
    if (isPanMode || e.evt.button === 1) {
      panning.current = { x: pos.x, y: pos.y, px: panX, py: panY }
      return
    }
    const clickedEmpty = e.target === e.target.getStage() || e.target.name() === 'bg-hit'
    const w = toWorld(pos.x, pos.y)
    if (tool === 'text') {
      e.evt.preventDefault() // keep the browser from moving focus away from the new text box
      if (!clickedEmpty && e.target.findAncestor('.layer')) {
        const id = e.target.findAncestor('.layer')!.id()
        const l = project.layers.find((x) => x.id === id)
        if (l?.type === 'text') {
          useStore.setState({ selection: [id], editingTextId: id })
          return
        }
      }
      const t = defaultText(w.x, w.y - 60, '')
      t.name = 'Text'
      addLayers([t])
      useStore.setState({ editingTextId: t.id, tool: 'select' })
      return
    }
    if (tool === 'rect' || tool === 'ellipse') {
      downAt.current = w
      setDraft({ x: w.x, y: w.y, w: 0, h: 0 })
      return
    }
    if (clickedEmpty) {
      if (!e.evt.shiftKey) useStore.setState({ selection: [] })
      downAt.current = w
      setMarquee({ x: w.x, y: w.y, w: 0, h: 0 })
    }
  }

  const onStageMouseMove = () => {
    const pos = stageRef.current!.getPointerPosition()
    if (!pos) return
    if (panning.current) {
      const p = panning.current
      useStore.setState({ panX: p.px + pos.x - p.x, panY: p.py + pos.y - p.y })
      return
    }
    if (downAt.current && (draft || marquee)) {
      const w = toWorld(pos.x, pos.y)
      const r = { x: Math.min(w.x, downAt.current.x), y: Math.min(w.y, downAt.current.y), w: Math.abs(w.x - downAt.current.x), h: Math.abs(w.y - downAt.current.y) }
      if (draft) setDraft(r)
      else setMarquee(r)
    }
  }

  const onStageMouseUp = (e: Konva.KonvaEventObject<MouseEvent>) => {
    panning.current = null
    if (draft && (tool === 'rect' || tool === 'ellipse')) {
      const s = defaultShape(tool, draft.x, draft.y)
      if (draft.w > 8 && draft.h > 8) {
        let { w, h } = draft
        if (e.evt.shiftKey) w = h = Math.max(w, h)
        s.width = w
        s.height = h
      } else {
        s.x -= s.width / 2
        s.y -= s.height / 2
      }
      addLayers([s])
      useStore.setState({ tool: 'select' })
    }
    if (marquee && marquee.w > 3 && marquee.h > 3) {
      const hits = project.layers.filter((l) => l.visible && !l.locked && intersects(layerAABB(l), marquee)).map((l) => l.id)
      useStore.setState({ selection: e.evt.shiftKey ? [...new Set([...useStore.getState().selection, ...hits])] : hits })
    }
    setDraft(null)
    setMarquee(null)
    downAt.current = null
  }

  const onWheel = (e: Konva.KonvaEventObject<WheelEvent>) => {
    e.evt.preventDefault()
    const pos = stageRef.current!.getPointerPosition()!
    if (e.evt.ctrlKey || e.evt.metaKey) {
      zoomAt(Math.exp(-e.evt.deltaY * 0.0015), pos.x, pos.y)
    } else {
      const dx = e.evt.shiftKey ? e.evt.deltaY : e.evt.deltaX
      const dy = e.evt.shiftKey ? 0 : e.evt.deltaY
      useStore.setState({ panX: panX - dx, panY: panY - dy })
    }
  }

  // ---------- layer interaction ----------
  const onLayerMouseDown = (e: Konva.KonvaEventObject<MouseEvent>, l: Layer) => {
    if (isPanMode || tool !== 'select') return
    e.cancelBubble = true
    const sel = useStore.getState().selection
    if (e.evt.shiftKey || e.evt.ctrlKey) {
      useStore.setState({ selection: sel.includes(l.id) ? sel.filter((i) => i !== l.id) : [...sel, l.id] })
    } else if (!sel.includes(l.id)) {
      useStore.setState({ selection: [l.id] })
    }
  }

  const onDragStart = (_e: Konva.KonvaEventObject<DragEvent>, l: Layer) => {
    const sel = useStore.getState().selection
    const ids = sel.includes(l.id) ? sel : [l.id]
    dragStart.current = new Map(
      ids
        .map((id) => project.layers.find((x) => x.id === id))
        .filter((x): x is Layer => !!x && !x.locked)
        .map((x) => [x.id, { x: x.x, y: x.y }])
    )
  }

  const onDragMove = (e: Konva.KonvaEventObject<DragEvent>, l: Layer) => {
    const node = e.target
    const start = dragStart.current.get(l.id)
    if (!start) return
    let nx = node.x()
    let ny = node.y()
    const newGuides: Guide[] = []
    if (snapping && !e.evt.altKey) {
      const moving = { ...l, x: nx, y: ny }
      const bb = layerAABB(moving)
      const xs: number[] = []
      const ys: number[] = [0, H / 2, H]
      for (let i = 0; i <= project.slideCount; i++) xs.push(i * SW)
      for (let i = 0; i < project.slideCount; i++) xs.push((i + 0.5) * SW)
      for (const o of project.layers) {
        if (dragStart.current.has(o.id) || !o.visible) continue
        const ob = layerAABB(o)
        xs.push(ob.x, ob.x + ob.w / 2, ob.x + ob.w)
        ys.push(ob.y, ob.y + ob.h / 2, ob.y + ob.h)
      }
      const th = SNAP_PX / zoom
      const best = (vals: number[], targets: number[]) => {
        let bd = Infinity
        let bt = 0
        let delta = 0
        for (const v of vals)
          for (const t of targets) {
            const d = Math.abs(t - v)
            if (d < bd) {
              bd = d
              bt = t
              delta = t - v
            }
          }
        return bd <= th ? { delta, t: bt } : null
      }
      const sx = best([bb.x, bb.x + bb.w / 2, bb.x + bb.w], xs)
      const sy = best([bb.y, bb.y + bb.h / 2, bb.y + bb.h], ys)
      if (sx) {
        nx += sx.delta
        newGuides.push({ axis: 'x', pos: sx.t })
      }
      if (sy) {
        ny += sy.delta
        newGuides.push({ axis: 'y', pos: sy.t })
      }
      node.position({ x: nx, y: ny })
    }
    setGuides(newGuides)
    const dx = nx - start.x
    const dy = ny - start.y
    const stage = node.getStage()!
    for (const [id, s] of dragStart.current) {
      if (id === l.id) continue
      stage.findOne('#' + id)?.position({ x: s.x + dx, y: s.y + dy })
    }
  }

  const onDragEnd = (e: Konva.KonvaEventObject<DragEvent>, l: Layer) => {
    setGuides([])
    const start = dragStart.current.get(l.id)
    if (!start) return
    const dx = e.target.x() - start.x
    const dy = e.target.y() - start.y
    const moves = new Map([...dragStart.current].map(([id, s]) => [id, { x: s.x + dx, y: s.y + dy }]))
    dragStart.current = new Map()
    if (Math.abs(dx) < 0.01 && Math.abs(dy) < 0.01) return
    commit((p) => ({ ...p, layers: p.layers.map((x) => (moves.has(x.id) ? { ...x, ...moves.get(x.id)! } : x)) }))
  }

  const onTransformerEnd = () => {
    const tr = trRef.current
    if (!tr) return
    const patches = new Map<string, Partial<Layer>>()
    for (const node of tr.nodes()) {
      const l = project.layers.find((x) => x.id === node.id())
      if (!l) continue
      const sx = node.scaleX()
      const sy = node.scaleY()
      const patch: Record<string, unknown> = {
        x: node.x(),
        y: node.y(),
        rotation: ((node.rotation() % 360) + 360) % 360,
        width: Math.max(2, l.width * Math.abs(sx)),
        height: Math.max(2, l.height * Math.abs(sy))
      }
      if (l.type === 'text') {
        const k = Math.abs(sy)
        if (Math.abs(k - 1) > 1e-3) {
          patch.fontSize = Math.max(1, (l as TextLayer).fontSize * k)
          patch.letterSpacing = (l as TextLayer).letterSpacing * k
        }
      }
      node.scale({ x: 1, y: 1 })
      patches.set(l.id, patch as Partial<Layer>)
    }
    commit((p) => ({ ...p, layers: p.layers.map((x) => (patches.has(x.id) ? ({ ...x, ...patches.get(x.id) } as Layer) : x)) }))
  }

  const onDblClick = (l: Layer) => {
    if (l.type === 'text' && !l.locked) useStore.setState({ selection: [l.id], editingTextId: l.id })
  }

  // ---------- drag & drop from Explorer ----------
  const onDrop = (e: React.DragEvent) => {
    e.preventDefault()
    const files = [...e.dataTransfer.files]
    if (!files.length) return
    const rect = wrapRef.current!.getBoundingClientRect()
    const at = toWorld(e.clientX - rect.left, e.clientY - rect.top)
    importFiles(files.map((f) => api.pathForFile(f)).filter(Boolean), at)
  }

  const textScale = [0.5, 1, 2, 3].find((s) => s >= zoom * devicePixelRatio) ?? 3
  const px = 1 / zoom // one screen pixel in world units
  const BIG = 100000
  const editing = editingTextId ? (project.layers.find((l) => l.id === editingTextId) as TextLayer | undefined) : undefined

  // Safe zone: profile grid shows a centered 3:4 crop; keep important content ~8% from edges.
  const gridCropW = Math.min(SW, (SH * 3) / 4)
  const margin = Math.round(SW * 0.08)

  return (
    <div
      ref={wrapRef}
      className="canvas-wrap"
      style={{ cursor: isPanMode ? (panning.current ? 'grabbing' : 'grab') : tool === 'select' ? 'default' : 'crosshair' }}
      onDragOver={(e) => e.preventDefault()}
      onDrop={onDrop}
    >
      <Stage
        ref={stageRef}
        width={size.w}
        height={size.h}
        scaleX={zoom}
        scaleY={zoom}
        x={panX}
        y={panY}
        onMouseDown={onStageMouseDown}
        onMouseMove={onStageMouseMove}
        onMouseUp={onStageMouseUp}
        onWheel={onWheel}
      >
        <KLayer ref={contentRef}>
          <Rect name="bg-hit" x={-BIG} y={-BIG} width={BIG * 2} height={BIG * 2} fill="#1b1b1f" />
          <Background project={project} />
          {project.layers.map((l) => (
            <LayerNode
              key={l.id}
              l={l}
              workDir={workDir}
              textScale={textScale}
              interactive={!isPanMode}
              draggable={tool === 'select'}
              hidden={l.id === editingTextId}
              onMouseDown={onLayerMouseDown}
              onDblClick={onDblClick}
              onDragStart={onDragStart}
              onDragMove={onDragMove}
              onDragEnd={onDragEnd}
            />
          ))}
          {/* Pasteboard: dim everything outside the strip */}
          <Group listening={false}>
            <Rect x={-BIG} y={-BIG} width={BIG * 2} height={BIG} fill="#141416" opacity={0.78} />
            <Rect x={-BIG} y={H} width={BIG * 2} height={BIG} fill="#141416" opacity={0.78} />
            <Rect x={-BIG} y={0} width={BIG} height={H} fill="#141416" opacity={0.78} />
            <Rect x={W} y={0} width={BIG} height={H} fill="#141416" opacity={0.78} />
          </Group>
        </KLayer>
        <KLayer>
          <Rect x={0} y={0} width={W} height={H} stroke="#3a3a40" strokeWidth={px} listening={false} />
          {showGuides &&
            Array.from({ length: project.slideCount }, (_, i) => (
              <Group key={i} listening={false}>
                {i > 0 && <Line points={[i * SW, -16 * px, i * SW, H + 16 * px]} stroke="#ff3d7f" strokeWidth={px} dash={[6 * px, 4 * px]} />}
                <KText x={i * SW} y={-26 * px} width={SW} align="center" text={String(i + 1).padStart(2, '0')} fontSize={13 * px} fill="#8b8b93" />
              </Group>
            ))}
          {showSafe &&
            Array.from({ length: project.slideCount }, (_, i) => (
              <Group key={'s' + i} listening={false}>
                {gridCropW < SW && (
                  <>
                    <Rect x={i * SW} y={0} width={(SW - gridCropW) / 2} height={SH} fill="#00b3ff" opacity={0.12} />
                    <Rect x={i * SW + SW - (SW - gridCropW) / 2} y={0} width={(SW - gridCropW) / 2} height={SH} fill="#00b3ff" opacity={0.12} />
                  </>
                )}
                <Rect x={i * SW + margin} y={margin} width={SW - margin * 2} height={SH - margin * 2} stroke="#00b3ff" strokeWidth={px} dash={[4 * px, 4 * px]} />
                {zoom > 0.25 && <KText x={i * SW + margin + 6 * px} y={margin + 6 * px} width={SW - margin * 2 - 12 * px} wrap="none" ellipsis text={gridCropW < SW ? 'safe area · shaded = hidden in profile grid' : 'safe area'} fontSize={11 * px} fill="#00b3ff" />}
              </Group>
            ))}
          {guides.map((g, i) =>
            g.axis === 'x' ? (
              <Line key={i} points={[g.pos, -BIG, g.pos, BIG]} stroke="#00e0a0" strokeWidth={px} listening={false} />
            ) : (
              <Line key={i} points={[-BIG, g.pos, BIG, g.pos]} stroke="#00e0a0" strokeWidth={px} listening={false} />
            )
          )}
          {marquee && <Rect {...{ x: marquee.x, y: marquee.y, width: marquee.w, height: marquee.h }} stroke="#4d8dff" strokeWidth={px} fill="#4d8dff22" listening={false} />}
          {draft &&
            (tool === 'ellipse' ? (
              <Rect x={draft.x} y={draft.y} width={draft.w} height={draft.h} cornerRadius={Math.min(draft.w, draft.h) / 2} stroke="#4d8dff" strokeWidth={px} listening={false} />
            ) : (
              <Rect x={draft.x} y={draft.y} width={draft.w} height={draft.h} stroke="#4d8dff" strokeWidth={px} listening={false} />
            ))}
          <Transformer
            ref={trRef}
            keepRatio={false}
            shiftBehavior="default"
            rotateEnabled
            rotationSnaps={[0, 45, 90, 135, 180, 225, 270, 315]}
            rotationSnapTolerance={4}
            anchorSize={9}
            anchorCornerRadius={2}
            borderStroke="#4d8dff"
            anchorStroke="#4d8dff"
            anchorFill="#ffffff"
            ignoreStroke
            flipEnabled={false}
            boundBoxFunc={(oldBox, newBox) => (Math.abs(newBox.width) < 4 || Math.abs(newBox.height) < 4 ? oldBox : newBox)}
            onTransformEnd={onTransformerEnd}
          />
        </KLayer>
      </Stage>
      {editing && <TextEditorOverlay l={editing} zoom={zoom} panX={panX} panY={panY} />}
    </div>
  )
}

function TextEditorOverlay({ l, zoom, panX, panY }: { l: TextLayer; zoom: number; panX: number; panY: number }) {
  const ref = useRef<HTMLTextAreaElement>(null)
  const [val, setVal] = useState(l.text)
  useEffect(() => {
    const id = requestAnimationFrame(() => {
      ref.current?.focus()
      ref.current?.select()
    })
    return () => cancelAnimationFrame(id)
  }, [])
  const finish = () => {
    useStore.setState({ editingTextId: null })
    if (!val.trim()) {
      // A brand-new empty text box: just take back the "add" step.
      if (!l.text) undo()
      else commit((p) => ({ ...p, layers: p.layers.filter((x) => x.id !== l.id) }))
      useStore.setState({ selection: [] })
    } else if (val !== l.text) updateLayer(l.id, { text: val } as Partial<Layer>)
  }
  const dir = l.direction === 'auto' ? 'auto' : l.direction
  const align = l.align === 'start' || l.align === 'end' ? l.align : l.align
  return (
    <textarea
      ref={ref}
      className="text-edit"
      dir={dir}
      value={val}
      onChange={(e) => setVal(e.target.value)}
      onBlur={finish}
      onKeyDown={(e) => {
        e.stopPropagation()
        if (e.key === 'Escape' || (e.key === 'Enter' && e.ctrlKey)) (e.target as HTMLTextAreaElement).blur()
      }}
      style={{
        left: panX + l.x * zoom,
        top: panY + l.y * zoom,
        width: l.width * zoom,
        minHeight: l.height * zoom,
        transform: `rotate(${l.rotation}deg)`,
        transformOrigin: '0 0',
        font: `${l.italic ? 'italic ' : ''}${l.fontWeight} ${l.fontSize * zoom}px "${l.fontFamily}", "Segoe UI", sans-serif`,
        lineHeight: l.lineHeight,
        letterSpacing: l.letterSpacing * zoom + 'px',
        color: l.color,
        textAlign: align as any
      }}
    />
  )
}
