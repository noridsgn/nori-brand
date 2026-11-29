import { useEffect, useState } from 'react'
import { useStore, undo, redo, deleteSelected, duplicateSelected, reorderSelected, updateLayers, selectedLayers, closeProject } from './store'
import CanvasView, { fitView, getViewportSize, zoomAt } from './components/CanvasView'
import { TopBar, Toolbar, LayersPanel, PropertiesPanel } from './components/Panels'
import { StartScreen, AutoSliceDialog, ExportDialog, NewProjectModal } from './components/Dialogs'
import Preview from './components/Preview'
import { api } from './api'
import { openProject, saveProject, recover, pickAndImport } from './actions'
import { togglePlay } from './playback'
import { runSelftest } from './selftest'

const isSelftest = new URLSearchParams(location.search).has('selftest')

function useShortcuts() {
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const s = useStore.getState()
      const t = e.target as HTMLElement
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return
      const ctrl = e.ctrlKey || e.metaKey
      const k = e.key.toLowerCase()
      if (ctrl && k === 'o') return e.preventDefault(), void openProject()
      if (ctrl && k === 'n') return e.preventDefault(), useStore.setState({ modal: 'new' })
      if (!s.project || s.modal || s.preview) return
      if (ctrl && k === 's') return e.preventDefault(), void saveProject(e.shiftKey)
      if (ctrl && k === 'z' && !e.shiftKey) return e.preventDefault(), undo()
      if ((ctrl && k === 'z' && e.shiftKey) || (ctrl && k === 'y')) return e.preventDefault(), redo()
      if (ctrl && k === 'j') return e.preventDefault(), duplicateSelected()
      if (ctrl && k === 'a') return e.preventDefault(), useStore.setState({ selection: s.project.layers.filter((l) => l.visible && !l.locked).map((l) => l.id) })
      if (ctrl && k === 'd') return e.preventDefault(), useStore.setState({ selection: [] })
      if (ctrl && k === 'e') return e.preventDefault(), useStore.setState({ modal: 'export' })
      if (ctrl && k === 'i') return e.preventDefault(), void pickAndImport(['image', 'video'])
      if (ctrl && k === 't') return e.preventDefault(), useStore.setState({ tool: 'select' }) // free transform: handles are always on the selection
      if (ctrl && (k === '=' || k === '+')) return e.preventDefault(), zoomAt(1.25)
      if (ctrl && k === '-') return e.preventDefault(), zoomAt(1 / 1.25)
      if (ctrl && k === '0') return e.preventDefault(), fitView(getViewportSize().w, getViewportSize().h)
      if (ctrl && k === ';') return e.preventDefault(), useStore.setState({ showGuides: !s.showGuides })
      if (ctrl && e.key === ']') return e.preventDefault(), reorderSelected(e.shiftKey ? 'top' : 1)
      if (ctrl && e.key === '[') return e.preventDefault(), reorderSelected(e.shiftKey ? 'bottom' : -1)
      if (ctrl && k === 'l') return e.preventDefault(), updateLayers(s.selection, (l) => ({ locked: !l.locked }))
      if (ctrl && k === ',') return e.preventDefault(), updateLayers(s.selection, (l) => ({ visible: !l.visible }))
      if (ctrl) return
      if (k === 'delete' || k === 'backspace') return e.preventDefault(), deleteSelected()
      if (k === 'escape') return useStore.setState({ selection: [], tool: 'select' })
      if (k.startsWith('arrow')) {
        const sel = selectedLayers().filter((l) => !l.locked)
        if (!sel.length) return
        e.preventDefault()
        const d = e.shiftKey ? 10 : 1
        const dx = k === 'arrowleft' ? -d : k === 'arrowright' ? d : 0
        const dy = k === 'arrowup' ? -d : k === 'arrowdown' ? d : 0
        updateLayers(
          sel.map((l) => l.id),
          (l) => ({ x: l.x + dx, y: l.y + dy }),
          'nudge'
        )
        return
      }
      const tools: Record<string, typeof s.tool> = { v: 'select', t: 'text', r: 'rect', e: 'ellipse', u: 'rect', h: 'hand' }
      if (tools[k]) return useStore.setState({ tool: tools[k] })
      if (k === 'p') return useStore.setState({ preview: true })
      if (k === 'k') return togglePlay()
      if (k === 'f') return fitView(getViewportSize().w, getViewportSize().h)
    }
    window.addEventListener('keydown', onKey)
    return () => window.removeEventListener('keydown', onKey)
  }, [])
}

function useAutosave() {
  useEffect(() => {
    const id = setInterval(() => {
      const { project, workDir, filePath, dirty } = useStore.getState()
      if (project && dirty) api.autosave(project, workDir, filePath)
    }, 60_000)
    return () => clearInterval(id)
  }, [])
  // Tell main about unsaved changes (close prompt).
  useEffect(() => useStore.subscribe((s, prev) => s.dirty !== prev.dirty && api.setDirty(s.dirty)), [])
  useEffect(() => {
    api.onRequestSaveAndClose(async () => {
      if (await saveProject()) api.closeNow()
    })
  }, [])
}

export default function App() {
  const project = useStore((s) => s.project)
  const modal = useStore((s) => s.modal)
  const preview = useStore((s) => s.preview)
  const toastMsg = useStore((s) => s.toast)
  const [recovery, setRecovery] = useState<any>(null)
  useShortcuts()
  useAutosave()

  useEffect(() => {
    if (isSelftest) {
      runSelftest()
      return
    }
    api.checkRecovery().then(setRecovery)
  }, [])

  // Prevent the window from navigating when files are dropped outside the canvas.
  useEffect(() => {
    const stop = (e: DragEvent) => e.preventDefault()
    window.addEventListener('dragover', stop)
    window.addEventListener('drop', stop)
    return () => {
      window.removeEventListener('dragover', stop)
      window.removeEventListener('drop', stop)
    }
  }, [])

  return (
    <div className="app">
      {!project ? (
        <StartScreen
          recovery={recovery}
          onRecover={() => {
            recover(recovery)
            setRecovery(null)
          }}
          onDiscard={() => {
            api.clearRecovery()
            setRecovery(null)
          }}
        />
      ) : (
        <>
          <TopBar />
          <div className="main">
            <Toolbar />
            <CanvasView />
            <div className="side">
              <PropertiesPanel />
              <LayersPanel />
              <div className="side-foot">
                <button className="btn ghost small" onClick={() => useStore.setState({ modal: 'new' })}>
                  New…
                </button>
                <button
                  className="btn ghost small"
                  onClick={async () => {
                    if (useStore.getState().dirty) {
                      const r = await api.confirm('Close this project?', 'Unsaved changes will be lost.', ['Save', "Don't save", 'Cancel'])
                      if (r === 2) return
                      if (r === 0 && !(await saveProject())) return
                    }
                    api.clearRecovery()
                    closeProject()
                  }}
                >
                  Close project
                </button>
              </div>
            </div>
          </div>
        </>
      )}
      {modal === 'autoslice' && <AutoSliceDialog />}
      {modal === 'export' && project && <ExportDialog />}
      {modal === 'new' && <NewProjectModal />}
      {preview && project && <Preview />}
      {toastMsg && <div className="toast">{toastMsg}</div>}
    </div>
  )
}

// Debug/test hook (used by the automated UI walkthrough; harmless in production).
import * as store from './store'
import * as actions from './actions'
import * as playback from './playback'
;(window as any).__nori = { store, actions, playback }
