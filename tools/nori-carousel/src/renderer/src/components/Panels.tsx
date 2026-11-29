import { useEffect, useState } from 'react'
import { useStore, updateLayers, updateLayer, commit, deleteSelected, duplicateSelected, reorderSelected, moveLayerTo, undo, redo, canUndo, canRedo, Tool } from '../store'
import type { Layer, TextLayer, ShapeLayer, VideoLayer, AspectKey, Background } from '../../../shared/model'
import { ASPECTS, MIN_SLIDES, MAX_SLIDES, clampSlides } from '../../../shared/model'
import { NumberField, ColorField, Section, Segmented } from './ui'
import { pickAndImport, saveProject, openProject, showError } from '../actions'
import { listSystemFonts, isFontAvailable, invalidateAsset } from '../media'
import { api } from '../api'
import { togglePlay } from '../playback'
import VideoTrim from './VideoTrim'
import { fitView, getViewportSize, zoomAt } from './CanvasView'

// ---------------- Top bar ----------------
export function TopBar() {
  const project = useStore((s) => s.project)!
  const dirty = useStore((s) => s.dirty)
  const zoom = useStore((s) => s.zoom)
  const playing = useStore((s) => s.playing)
  useStore((s) => s.historyTick)
  const hasVideo = project.layers.some((l) => l.type === 'video')
  return (
    <div className="topbar">
      <div className="brand">NORI</div>
      <input
        className="project-name"
        value={project.name}
        onChange={(e) => commit((p) => ({ ...p, name: e.target.value }), 'name')}
        onKeyDown={(e) => e.stopPropagation()}
        title="Project name"
      />
      {dirty && <span className="dirty-dot" title="Unsaved changes" />}
      <div className="topbar-group">
        <select value={project.aspect} onChange={(e) => commit((p) => ({ ...p, aspect: e.target.value as AspectKey }))} title="Aspect ratio">
          {Object.entries(ASPECTS).map(([k, v]) => (
            <option key={k} value={k}>
              {k} · {v.w}×{v.h}
            </option>
          ))}
        </select>
        <div className="stepper" title="Slide count">
          <button onClick={() => commit((p) => ({ ...p, slideCount: clampSlides(p.slideCount - 1) }))} disabled={project.slideCount <= MIN_SLIDES}>
            −
          </button>
          <span>{project.slideCount} slides</span>
          <button onClick={() => commit((p) => ({ ...p, slideCount: clampSlides(p.slideCount + 1) }))} disabled={project.slideCount >= MAX_SLIDES}>
            +
          </button>
        </div>
      </div>
      <div className="topbar-group">
        <button className="icon-btn" onClick={undo} disabled={!canUndo()} title="Undo (Ctrl+Z)">
          ↶
        </button>
        <button className="icon-btn" onClick={redo} disabled={!canRedo()} title="Redo (Ctrl+Shift+Z)">
          ↷
        </button>
        <button className="icon-btn" onClick={() => zoomAt(1 / 1.25)} title="Zoom out (Ctrl+-)">
          −
        </button>
        <button className="zoom-label" onClick={() => fitView(getViewportSize().w, getViewportSize().h)} title="Fit to screen (Ctrl+0)">
          {Math.round(zoom * 100)}%
        </button>
        <button className="icon-btn" onClick={() => zoomAt(1.25)} title="Zoom in (Ctrl+=)">
          +
        </button>
        {hasVideo && (
          <button className="btn" onClick={togglePlay} title="Play videos (K)">
            {playing ? '❚❚ Pause' : '▶ Play'}
          </button>
        )}
      </div>
      <div className="spacer" />
      <button className="btn ghost" onClick={() => openProject()} title="Open (Ctrl+O)">
        Open
      </button>
      <button className="btn ghost" onClick={() => saveProject()} title="Save (Ctrl+S)">
        Save
      </button>
      <button className="btn" onClick={() => useStore.setState({ preview: true })} title="Preview (P)">
        Preview
      </button>
      <button className="btn primary" onClick={() => useStore.setState({ modal: 'export' })} title="Export (Ctrl+E)">
        Export
      </button>
    </div>
  )
}

// ---------------- Left tools ----------------
const TOOLS: { id: Tool; icon: string; label: string; key: string }[] = [
  { id: 'select', icon: '➤', label: 'Move / select', key: 'V' },
  { id: 'text', icon: 'T', label: 'Text', key: 'T' },
  { id: 'rect', icon: '▭', label: 'Rectangle', key: 'R' },
  { id: 'ellipse', icon: '◯', label: 'Ellipse', key: 'E' },
  { id: 'hand', icon: '✋', label: 'Hand (hold Space)', key: 'H' }
]

export function Toolbar() {
  const tool = useStore((s) => s.tool)
  const showGuides = useStore((s) => s.showGuides)
  const showSafe = useStore((s) => s.showSafe)
  const snapping = useStore((s) => s.snapping)
  return (
    <div className="toolbar">
      {TOOLS.map((t) => (
        <button key={t.id} className={'tool' + (tool === t.id ? ' on' : '')} title={`${t.label} (${t.key})`} onClick={() => useStore.setState({ tool: t.id })}>
          {t.icon}
        </button>
      ))}
      <div className="tool-sep" />
      <button className="tool" title="Import image (Ctrl+I)" onClick={() => pickAndImport(['image'])}>
        🖼
      </button>
      <button className="tool" title="Import video" onClick={() => pickAndImport(['video'])}>
        🎞
      </button>
      <button className="tool" title="Auto-slice a wide image" onClick={() => useStore.setState({ modal: 'autoslice' })}>
        ⫼
      </button>
      <div className="tool-sep" />
      <button className={'tool small' + (showGuides ? ' on' : '')} title="Slide dividers (Ctrl+;)" onClick={() => useStore.setState({ showGuides: !showGuides })}>
        ┆
      </button>
      <button className={'tool small' + (snapping ? ' on' : '')} title="Snapping (hold Alt to bypass)" onClick={() => useStore.setState({ snapping: !snapping })}>
        🧲
      </button>
      <button className={'tool small' + (showSafe ? ' on' : '')} title="Instagram safe zone: dashed = keep text inside; shaded sides = hidden in the 3:4 profile grid" onClick={() => useStore.setState({ showSafe: !showSafe })}>
        ▣
      </button>
    </div>
  )
}

// ---------------- Layers panel ----------------
const ICON: Record<Layer['type'], string> = { image: '🖼', video: '🎞', text: 'T', rect: '▭', ellipse: '◯' }

export function LayersPanel() {
  const project = useStore((s) => s.project)!
  const selection = useStore((s) => s.selection)
  const [renaming, setRenaming] = useState<string | null>(null)
  const [dragId, setDragId] = useState<string | null>(null)
  const [dropIdx, setDropIdx] = useState<number | null>(null)
  const rows = [...project.layers].reverse() // top layer first, like Photoshop

  const onRowClick = (e: React.MouseEvent, id: string) => {
    if (e.shiftKey && selection.length) {
      const ids = rows.map((r) => r.id)
      const a = ids.indexOf(selection[selection.length - 1])
      const b = ids.indexOf(id)
      useStore.setState({ selection: ids.slice(Math.min(a, b), Math.max(a, b) + 1) })
    } else if (e.ctrlKey) {
      useStore.setState({ selection: selection.includes(id) ? selection.filter((x) => x !== id) : [...selection, id] })
    } else useStore.setState({ selection: [id] })
  }

  return (
    <Section
      title="Layers"
      right={
        <span className="section-actions">
          <button className="icon-btn" title="Duplicate (Ctrl+J)" onClick={duplicateSelected} disabled={!selection.length}>
            ⧉
          </button>
          <button className="icon-btn" title="Delete (Del)" onClick={deleteSelected} disabled={!selection.length}>
            🗑
          </button>
        </span>
      }
    >
      <div className="layers" onDragLeave={() => setDropIdx(null)}>
        {rows.length === 0 && <div className="empty">Drop images or videos onto the canvas, or use the tools on the left.</div>}
        {rows.map((l, rowIdx) => (
          <div
            key={l.id}
            className={'layer-row' + (selection.includes(l.id) ? ' sel' : '') + (dropIdx === rowIdx ? ' drop-above' : '') + (dropIdx === rowIdx + 1 && rowIdx === rows.length - 1 ? ' drop-below' : '')}
            draggable={renaming !== l.id}
            onDragStart={(e) => {
              setDragId(l.id)
              e.dataTransfer.effectAllowed = 'move'
            }}
            onDragOver={(e) => {
              if (!dragId) return
              e.preventDefault()
              const r = (e.currentTarget as HTMLElement).getBoundingClientRect()
              setDropIdx(e.clientY < r.top + r.height / 2 ? rowIdx : rowIdx + 1)
            }}
            onDrop={(e) => {
              e.preventDefault()
              if (dragId && dropIdx !== null) {
                // rows are reversed: row index r ↔ layer index (len-1-r). Insert above row dropIdx.
                const len = rows.length
                const from = project.layers.findIndex((x) => x.id === dragId)
                let to = len - dropIdx
                if (from < to) to -= 1
                moveLayerTo(dragId, to)
              }
              setDragId(null)
              setDropIdx(null)
            }}
            onDragEnd={() => {
              setDragId(null)
              setDropIdx(null)
            }}
            onClick={(e) => onRowClick(e, l.id)}
            onDoubleClick={() => setRenaming(l.id)}
          >
            <button className={'eye' + (l.visible ? '' : ' off')} title={l.visible ? 'Hide' : 'Show'} onClick={(e) => (e.stopPropagation(), updateLayer(l.id, { visible: !l.visible }))}>
              {l.visible ? '👁' : '–'}
            </button>
            <span className="layer-icon">{ICON[l.type]}</span>
            {renaming === l.id ? (
              <input
                autoFocus
                defaultValue={l.name}
                onKeyDown={(e) => {
                  e.stopPropagation()
                  if (e.key === 'Enter') (e.target as HTMLInputElement).blur()
                  if (e.key === 'Escape') setRenaming(null)
                }}
                onBlur={(e) => {
                  if (e.target.value.trim()) updateLayer(l.id, { name: e.target.value.trim() })
                  setRenaming(null)
                }}
              />
            ) : (
              <span className="layer-name" dir="auto">
                {l.type === 'text' && (l as TextLayer).text && l.name === 'Text' ? (l as TextLayer).text.slice(0, 30) : l.name}
              </span>
            )}
            <button className={'lock' + (l.locked ? ' on' : '')} title={l.locked ? 'Unlock' : 'Lock'} onClick={(e) => (e.stopPropagation(), updateLayer(l.id, { locked: !l.locked }))}>
              {l.locked ? '🔒' : '🔓'}
            </button>
          </div>
        ))}
      </div>
    </Section>
  )
}

// ---------------- Properties ----------------
export function PropertiesPanel() {
  const project = useStore((s) => s.project)!
  const selection = useStore((s) => s.selection)
  const sel = project.layers.filter((l) => selection.includes(l.id))
  if (!sel.length) return <ProjectProps />
  const l = sel[0]
  const ids = sel.map((x) => x.id)
  const multi = sel.length > 1
  const up = (patch: Partial<Layer>, key?: string) => updateLayers(ids, patch, key ? key + ids.join() : undefined)
  return (
    <div className="props">
      <Section title={multi ? `${sel.length} layers` : l.name}>
        <div className="grid2">
          <NumberField label="X" value={l.x} onChange={(v) => updateLayers(ids, (o) => ({ x: o.x + (v - l.x) }), 'x' + ids)} />
          <NumberField label="Y" value={l.y} onChange={(v) => updateLayers(ids, (o) => ({ y: o.y + (v - l.y) }), 'y' + ids)} />
          {!multi && (
            <>
              <NumberField label="W" value={l.width} min={2} onChange={(v) => up(l.type === 'text' ? { width: v } : { width: v }, 'w')} />
              <NumberField label="H" value={l.height} min={2} onChange={(v) => l.type !== 'text' && up({ height: v }, 'h')} />
            </>
          )}
          <NumberField label="∠" value={l.rotation} decimals={1} suffix="°" onChange={(v) => up({ rotation: v }, 'rot')} />
          <NumberField label="Op" value={Math.round(l.opacity * 100)} min={0} max={100} suffix="%" onChange={(v) => up({ opacity: v / 100 }, 'op')} />
        </div>
        <div className="row-btns">
          <button className={'btn small' + (l.flipX ? ' on' : '')} onClick={() => updateLayers(ids, (o) => ({ flipX: !o.flipX }))} title="Flip horizontal">
            ⇋ Flip H
          </button>
          <button className={'btn small' + (l.flipY ? ' on' : '')} onClick={() => updateLayers(ids, (o) => ({ flipY: !o.flipY }))} title="Flip vertical">
            ⇵ Flip V
          </button>
          {!multi && (l.type === 'image' || l.type === 'video') && (
            <button
              className="btn small"
              title="Reset to original aspect ratio"
              onClick={() => up({ height: (l.width * (l as any).naturalHeight) / (l as any).naturalWidth })}
            >
              Reset ratio
            </button>
          )}
        </div>
        <div className="row-btns">
          <button className="btn small" onClick={() => reorderSelected('top')} title="Bring to front (Ctrl+Shift+])">
            ⤒ Front
          </button>
          <button className="btn small" onClick={() => reorderSelected(1)} title="Bring forward (Ctrl+])">
            ↑
          </button>
          <button className="btn small" onClick={() => reorderSelected(-1)} title="Send backward (Ctrl+[)">
            ↓
          </button>
          <button className="btn small" onClick={() => reorderSelected('bottom')} title="Send to back (Ctrl+Shift+[)">
            ⤓ Back
          </button>
        </div>
        {!multi && <MissingAsset l={l} />}
      </Section>
      {!multi && l.type === 'text' && <TextProps l={l} />}
      {!multi && (l.type === 'rect' || l.type === 'ellipse') && <ShapeProps l={l} />}
      {!multi && l.type === 'video' && <VideoProps l={l} />}
      {multi && sel.every((x) => x.type === 'rect' || x.type === 'ellipse') && <ShapeProps l={l as ShapeLayer} ids={ids} />}
    </div>
  )
}

function MissingAsset({ l }: { l: Layer }) {
  const workDir = useStore((s) => s.workDir)
  const [missing, setMissing] = useState(false)
  const asset = l.type === 'image' || l.type === 'video' ? l.asset : null
  useEffect(() => {
    if (asset) api.assetExists(workDir, asset).then((e) => setMissing(!e))
  }, [asset, workDir])
  if (!asset || !missing) return null
  return (
    <div className="warn">
      File missing: {asset}
      <button
        className="btn small"
        onClick={async () => {
          try {
            if (await api.relinkAsset(workDir, asset)) {
              invalidateAsset(workDir, asset)
              setMissing(false)
            }
          } catch (e) {
            showError('Relink failed', e)
          }
        }}
      >
        Relink…
      </button>
    </div>
  )
}

function ProjectProps() {
  const project = useStore((s) => s.project)!
  const bg = project.background
  const setBg = (b: Background, key?: string) => commit((p) => ({ ...p, background: b }), key)
  return (
    <div className="props">
      <Section title="Background">
        <Segmented
          value={bg.kind}
          options={[
            { value: 'solid', label: 'Solid' },
            { value: 'gradient', label: 'Gradient' }
          ]}
          onChange={(k) => setBg(k === 'solid' ? { kind: 'solid', color: bg.kind === 'solid' ? bg.color : bg.from } : { kind: 'gradient', from: bg.kind === 'solid' ? bg.color : '#ffffff', to: '#c8a2ff', angle: 0 })}
        />
        {bg.kind === 'solid' ? (
          <ColorField label="Color" value={bg.color} onChange={(c) => setBg({ ...bg, color: c }, 'bg')} />
        ) : (
          <>
            <ColorField label="From" value={bg.from} onChange={(c) => setBg({ ...bg, from: c }, 'bgf')} />
            <ColorField label="To" value={bg.to} onChange={(c) => setBg({ ...bg, to: c }, 'bgt')} />
            <NumberField label="Angle" value={bg.angle} suffix="°" onChange={(a) => setBg({ ...bg, angle: a }, 'bga')} />
          </>
        )}
      </Section>
      <Section title="Fonts">
        <div className="hint">Installed Windows fonts are listed in the text font picker. Load extra .ttf/.otf files here — they are saved inside the project.</div>
        <button className="btn small" onClick={() => pickAndImport(['font'])}>
          Load font file…
        </button>
        {project.fonts.map((f) => (
          <div key={f.asset} className="font-row">
            {f.family}
          </div>
        ))}
      </Section>
      <Section title="Tips">
        <div className="hint">
          Drop a wide Photoshop export and use <b>Auto-slice</b> (⫼) to split it.
          <br />
          Shift-drag a handle to keep proportions. Alt while dragging disables snapping.
        </div>
      </Section>
    </div>
  )
}

function FontPicker({ value, onChange }: { value: string; onChange: (f: string) => void }) {
  const project = useStore((s) => s.project)!
  const [fonts, setFonts] = useState<string[]>([])
  const [q, setQ] = useState('')
  const [open, setOpen] = useState(false)
  useEffect(() => {
    listSystemFonts().then(setFonts)
  }, [])
  const custom = project.fonts.map((f) => f.family)
  const all = [...new Set([...custom, ...fonts])]
  const filtered = all.filter((f) => f.toLowerCase().includes(q.toLowerCase())).slice(0, 300)
  const missing = !custom.includes(value) && fonts.length > 0 && !isFontAvailable(value)
  return (
    <div className="font-picker">
      <button className={'font-current' + (missing ? ' missing' : '')} onClick={() => setOpen(!open)} style={{ fontFamily: `"${value}"` }} title={missing ? 'This font is not installed — a fallback is used' : value}>
        {value}
        {missing ? ' ⚠' : ''}
      </button>
      {open && (
        <div className="font-pop">
          <input autoFocus placeholder="Search fonts…" value={q} onChange={(e) => setQ(e.target.value)} onKeyDown={(e) => (e.stopPropagation(), e.key === 'Escape' && setOpen(false))} />
          <div className="font-list">
            {filtered.map((f) => (
              <div
                key={f}
                className={'font-item' + (f === value ? ' sel' : '')}
                style={{ fontFamily: `"${f}"` }}
                onClick={() => {
                  onChange(f)
                  setOpen(false)
                }}
              >
                {f} <span className="font-sample">· أبجد</span>
                {custom.includes(f) && <span className="badge">project</span>}
              </div>
            ))}
          </div>
          <button className="btn small" onClick={() => pickAndImport(['font'])}>
            Load .ttf / .otf…
          </button>
        </div>
      )}
    </div>
  )
}

function TextProps({ l }: { l: TextLayer }) {
  const up = (patch: Partial<TextLayer>, key?: string) => updateLayer(l.id, patch as Partial<Layer>, key ? key + l.id : undefined)
  return (
    <Section title="Text">
      <textarea className="text-input" dir="auto" value={l.text} onChange={(e) => up({ text: e.target.value }, 'text')} onKeyDown={(e) => e.stopPropagation()} rows={3} />
      <FontPicker value={l.fontFamily} onChange={(f) => up({ fontFamily: f, fontAsset: undefined })} />
      <div className="grid2">
        <NumberField label="Size" value={l.fontSize} min={1} onChange={(v) => up({ fontSize: v }, 'fs')} />
        <label className="field">
          <span className="field-label">Wt</span>
          <select value={l.fontWeight} onChange={(e) => up({ fontWeight: Number(e.target.value) })}>
            {[100, 200, 300, 400, 500, 600, 700, 800, 900].map((w) => (
              <option key={w} value={w}>
                {w}
              </option>
            ))}
          </select>
        </label>
        <NumberField label="Track" value={l.letterSpacing} decimals={1} onChange={(v) => up({ letterSpacing: v }, 'ls')} suffix="px" />
        <NumberField label="Line" value={l.lineHeight} step={0.05} decimals={2} min={0.5} max={4} onChange={(v) => up({ lineHeight: v }, 'lh')} />
      </div>
      <ColorField label="Color" value={l.color} onChange={(c) => up({ color: c }, 'col')} />
      <div className="row-btns">
        <Segmented
          value={l.align}
          options={[
            { value: 'start', label: 'Start', title: 'Start (left for English, right for Arabic)' },
            { value: 'left', label: '⇤' },
            { value: 'center', label: '≡' },
            { value: 'right', label: '⇥' },
            { value: 'end', label: 'End' }
          ]}
          onChange={(v) => up({ align: v })}
        />
      </div>
      <div className="row-btns">
        <Segmented
          value={l.direction}
          options={[
            { value: 'auto', label: 'Auto' },
            { value: 'ltr', label: 'LTR' },
            { value: 'rtl', label: 'RTL ع' }
          ]}
          onChange={(v) => up({ direction: v })}
        />
        <button className={'btn small' + (l.italic ? ' on' : '')} onClick={() => up({ italic: !l.italic })}>
          <i>I</i>
        </button>
      </div>
    </Section>
  )
}

function ShapeProps({ l, ids }: { l: ShapeLayer; ids?: string[] }) {
  const target = ids ?? [l.id]
  const up = (patch: Partial<ShapeLayer>, key?: string) => updateLayers(target, patch as Partial<Layer>, key ? key + target.join() : undefined)
  return (
    <Section title="Shape">
      <label className="check">
        <input type="checkbox" checked={l.fillEnabled} onChange={(e) => up({ fillEnabled: e.target.checked })} /> Fill
      </label>
      {l.fillEnabled && <ColorField label="Fill" value={l.fill} onChange={(c) => up({ fill: c }, 'fill')} />}
      <div className="grid2">
        <NumberField label="Stroke" value={l.strokeWidth} min={0} onChange={(v) => up({ strokeWidth: v }, 'sw')} suffix="px" />
        {l.type === 'rect' && <NumberField label="Radius" value={l.cornerRadius} min={0} onChange={(v) => up({ cornerRadius: v }, 'cr')} />}
      </div>
      {l.strokeWidth > 0 && <ColorField label="Stroke" value={l.stroke} onChange={(c) => up({ stroke: c }, 'sc')} />}
    </Section>
  )
}

function VideoProps({ l }: { l: VideoLayer }) {
  const up = (patch: Partial<VideoLayer>, key?: string) => updateLayer(l.id, patch as Partial<Layer>, key ? key + l.id : undefined)
  return (
    <Section title="Video">
      <VideoTrim l={l} onChange={(s, e) => up({ trimStart: s, trimEnd: e }, 'trim')} />
      <div className="video-flags">
        <label className="check">
          <input type="checkbox" checked={!l.muted} onChange={(e) => up({ muted: !e.target.checked })} /> Sound in editor
        </label>
        <label className="check">
          <input type="checkbox" checked={l.loop} onChange={(e) => up({ loop: e.target.checked })} /> Loop
        </label>
        <label className="check">
          <input type="checkbox" checked={l.exportAudio} onChange={(e) => up({ exportAudio: e.target.checked })} /> Audio in export
        </label>
      </div>
      <div className="hint">
        {(l.trimEnd - l.trimStart).toFixed(2)}s used of {l.duration.toFixed(2)}s. Slides touched by this video export as MP4. Max 60s.
      </div>
    </Section>
  )
}
