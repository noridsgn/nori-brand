import { useState } from 'react'
import { useStore } from '../store'
import { ASPECTS, AspectKey, Background, MIN_SLIDES, MAX_SLIDES, clampSlides } from '../../../shared/model'
import { Modal, Segmented, ColorField, NumberField } from './ui'
import { startNewProject, autoSlice, openProject, showError } from '../actions'
import { api } from '../api'
import { exportCurrent, cancelExport } from '../exporter'
import { slidesTouched } from '../../../shared/geometry'

function AspectPicker({ value, onChange }: { value: AspectKey; onChange: (a: AspectKey) => void }) {
  return (
    <div className="aspect-pick">
      {(Object.keys(ASPECTS) as AspectKey[]).map((k) => (
        <button key={k} className={k === value ? 'on' : ''} onClick={() => onChange(k)}>
          <span className="aspect-box" style={{ width: 28, height: (28 * ASPECTS[k].h) / ASPECTS[k].w }} />
          <b>{k}</b>
          <small>
            {ASPECTS[k].w}×{ASPECTS[k].h}
          </small>
        </button>
      ))}
    </div>
  )
}

export function NewProjectForm({ onDone }: { onDone?: () => void }) {
  const [name, setName] = useState('Untitled')
  const [aspect, setAspect] = useState<AspectKey>('4:5')
  const [slides, setSlides] = useState(3)
  const [bg, setBg] = useState<Background>({ kind: 'solid', color: '#ffffff' })
  return (
    <div className="form">
      <label className="field wide">
        <span className="field-label">Name</span>
        <input value={name} onChange={(e) => setName(e.target.value)} onKeyDown={(e) => e.stopPropagation()} />
      </label>
      <div className="form-label">Aspect ratio (per slide)</div>
      <AspectPicker value={aspect} onChange={setAspect} />
      <div className="form-label">Slides</div>
      <div className="slides-row">
        <input type="range" min={MIN_SLIDES} max={MAX_SLIDES} value={slides} onChange={(e) => setSlides(Number(e.target.value))} />
        <NumberField label="" value={slides} min={MIN_SLIDES} max={MAX_SLIDES} onChange={(v) => setSlides(clampSlides(v))} />
      </div>
      <div className="form-label">Background</div>
      <Segmented
        value={bg.kind}
        options={[
          { value: 'solid', label: 'Solid' },
          { value: 'gradient', label: 'Gradient' }
        ]}
        onChange={(k) => setBg(k === 'solid' ? { kind: 'solid', color: '#ffffff' } : { kind: 'gradient', from: '#f4efe6', to: '#c8a2ff', angle: 0 })}
      />
      {bg.kind === 'solid' ? (
        <ColorField label="Color" value={bg.color} onChange={(c) => setBg({ ...bg, color: c })} />
      ) : (
        <div className="grid2">
          <ColorField label="From" value={bg.from} onChange={(c) => setBg({ ...bg, from: c })} />
          <ColorField label="To" value={bg.to} onChange={(c) => setBg({ ...bg, to: c })} />
          <NumberField label="Angle" value={bg.angle} suffix="°" onChange={(a) => setBg({ ...bg, angle: a })} />
        </div>
      )}
      <div className="strip-preview" style={{ aspectRatio: `${ASPECTS[aspect].w * slides} / ${ASPECTS[aspect].h}`, background: bg.kind === 'solid' ? bg.color : `linear-gradient(${bg.angle + 90}deg, ${bg.from}, ${bg.to})` }}>
        {Array.from({ length: slides - 1 }, (_, i) => (
          <div key={i} className="strip-div" style={{ left: `${((i + 1) / slides) * 100}%` }} />
        ))}
      </div>
      <div className="modal-actions">
        {onDone && (
          <button className="btn ghost" onClick={onDone}>
            Cancel
          </button>
        )}
        <button
          className="btn primary"
          onClick={async () => {
            await startNewProject({ name, aspect, slideCount: slides, background: bg })
            onDone?.()
          }}
        >
          Create
        </button>
      </div>
    </div>
  )
}

export function StartScreen({ recovery, onRecover, onDiscard }: { recovery: any; onRecover: () => void; onDiscard: () => void }) {
  return (
    <div className="start">
      <div className="start-left">
        <div className="start-brand">
          NORI <span>Carousel</span>
        </div>
        <p className="muted">Seamless Instagram carousels — one design, many slides.</p>
        {recovery && (
          <div className="recovery">
            <b>Recover unsaved work?</b>
            <div className="muted">
              “{recovery.project.name}” was not saved when the app closed ({new Date(recovery.savedAt).toLocaleString()}).
            </div>
            <div className="row-btns">
              <button className="btn primary" onClick={onRecover}>
                Recover
              </button>
              <button className="btn ghost" onClick={onDiscard}>
                Discard
              </button>
            </div>
          </div>
        )}
        <div className="start-actions">
          <button className="btn big" onClick={() => openProject()}>
            Open project…
          </button>
          <button className="btn big" onClick={() => useStore.setState({ modal: 'autoslice' })}>
            ⫼ Auto-slice a wide image…
          </button>
        </div>
      </div>
      <div className="start-right">
        <h3>New project</h3>
        <NewProjectForm />
      </div>
    </div>
  )
}

export function AutoSliceDialog() {
  const project = useStore((s) => s.project)
  const [path, setPath] = useState('')
  const [slides, setSlides] = useState<number | 'auto'>('auto')
  const [mode, setMode] = useState<'cover' | 'fit'>('cover')
  const [aspect, setAspect] = useState<AspectKey>(project?.aspect ?? '4:5')
  const [into, setInto] = useState(!!project)
  const [busy, setBusy] = useState(false)
  const close = () => useStore.setState({ modal: null })
  return (
    <Modal title="Auto-slice a wide image" onClose={close} width={500}>
      <div className="form">
        <div
          className="drop-zone"
          onDragOver={(e) => e.preventDefault()}
          onDrop={(e) => {
            e.preventDefault()
            const f = e.dataTransfer.files[0]
            if (f) setPath(api.pathForFile(f))
          }}
          onClick={async () => {
            const p = await api.pickMedia(['image'])
            if (p[0]) setPath(p[0])
          }}
        >
          {path ? path.split(/[\\/]/).pop() : 'Drop your wide image here or click to choose (JPG, PNG, WEBP)'}
        </div>
        {!into && (
          <>
            <div className="form-label">Aspect ratio</div>
            <AspectPicker value={aspect} onChange={setAspect} />
          </>
        )}
        <div className="form-label">Slides</div>
        <div className="row-btns">
          <Segmented
            value={slides === 'auto' ? 'auto' : 'n'}
            options={[
              { value: 'auto', label: 'Auto (from image ratio)' },
              { value: 'n', label: 'Choose' }
            ]}
            onChange={(v) => setSlides(v === 'auto' ? 'auto' : project?.slideCount ?? 3)}
          />
          {slides !== 'auto' && <NumberField label="N" value={slides} min={MIN_SLIDES} max={MAX_SLIDES} onChange={(v) => setSlides(clampSlides(v))} />}
        </div>
        <div className="form-label">Fit</div>
        <Segmented
          value={mode}
          options={[
            { value: 'cover', label: 'Fill strip (crop edges)' },
            { value: 'fit', label: 'Fit whole image' }
          ]}
          onChange={setMode}
        />
        {project && (
          <label className="check">
            <input type="checkbox" checked={into} onChange={(e) => setInto(e.target.checked)} /> Add to current project (otherwise start a new one)
          </label>
        )}
        <div className="modal-actions">
          <button className="btn ghost" onClick={close}>
            Cancel
          </button>
          <button
            className="btn primary"
            disabled={!path || busy}
            onClick={async () => {
              setBusy(true)
              try {
                await autoSlice(path, { slides, mode, aspect, intoCurrent: into })
                close()
              } catch (e) {
                showError('Auto-slice failed', e)
              } finally {
                setBusy(false)
              }
            }}
          >
            {busy ? 'Slicing…' : 'Slice'}
          </button>
        </div>
      </div>
    </Modal>
  )
}

export function ExportDialog() {
  const project = useStore((s) => s.project)!
  const ex = useStore((s) => s.exportState)
  const [fmt, setFmt] = useState<'jpg' | 'png'>('jpg')
  const [open, setOpen] = useState(true)
  const close = () => useStore.setState({ modal: null, exportState: null })
  const videos = project.layers.filter((l) => l.type === 'video' && l.visible)
  const videoSlides = new Set(videos.flatMap((v) => slidesTouched(project, v)))
  return (
    <Modal title="Export carousel" onClose={ex?.running ? undefined : close} width={480}>
      {!ex && (
        <div className="form">
          <div className="export-slides">
            {Array.from({ length: project.slideCount }, (_, i) => (
              <div key={i} className={'export-slide' + (videoSlides.has(i) ? ' vid' : '')}>
                <b>{String(i + 1).padStart(2, '0')}</b>
                <small>{videoSlides.has(i) ? 'MP4' : fmt.toUpperCase()}</small>
              </div>
            ))}
          </div>
          <div className="form-label">Image slides</div>
          <Segmented
            value={fmt}
            options={[
              { value: 'jpg', label: 'JPG · quality 95 · sRGB' },
              { value: 'png', label: 'PNG' }
            ]}
            onChange={setFmt}
          />
          {videoSlides.size > 0 && <div className="hint">Slides with video export as MP4 (H.264, 30fps, AAC) at exact slide size. All videos start together so motion continues across slides.</div>}
          <label className="check">
            <input type="checkbox" checked={open} onChange={(e) => setOpen(e.target.checked)} /> Open folder when done
          </label>
          <div className="hint mono">Pictures\NORI Carousel\{project.name}_YYYY-MM-DD\</div>
          <div className="modal-actions">
            <button className="btn ghost" onClick={close}>
              Cancel
            </button>
            <button className="btn primary" onClick={() => exportCurrent({ imageFormat: fmt, openFolder: open })}>
              Export {project.slideCount} slides
            </button>
          </div>
        </div>
      )}
      {ex && (
        <div className="form">
          <div className="progress">
            <div className="progress-fill" style={{ width: `${Math.round(ex.progress * 100)}%` }} />
          </div>
          <div className="muted">
            {ex.label} {ex.running && `${Math.round(ex.progress * 100)}%`}
          </div>
          {ex.error && <pre className="error-box">{ex.error}</pre>}
          <div className="modal-actions">
            {ex.running ? (
              <button className="btn" onClick={cancelExport}>
                Cancel
              </button>
            ) : (
              <>
                {ex.folder && (
                  <button className="btn ghost" onClick={() => api.openPath(ex.folder!)}>
                    Open folder
                  </button>
                )}
                <button className="btn primary" onClick={close}>
                  Close
                </button>
              </>
            )}
          </div>
        </div>
      )}
    </Modal>
  )
}

export function NewProjectModal() {
  return (
    <Modal title="New project" onClose={() => useStore.setState({ modal: null })} width={520}>
      <NewProjectForm onDone={() => useStore.setState({ modal: null })} />
    </Modal>
  )
}
