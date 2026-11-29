import { create } from 'zustand'
import { History } from '../../shared/history'
import type { Layer, Project, TextLayer } from '../../shared/model'
import { uid } from '../../shared/model'
import { measureTextHeight } from './text'

export type Tool = 'select' | 'text' | 'rect' | 'ellipse' | 'hand'

export interface ExportState {
  running: boolean
  progress: number // 0..1
  label: string
  error?: string
  folder?: string
}

interface State {
  project: Project | null
  workDir: string
  filePath: string | null
  dirty: boolean
  selection: string[]
  tool: Tool
  zoom: number
  panX: number
  panY: number
  showGuides: boolean
  showSafe: boolean
  snapping: boolean
  playing: boolean
  preview: boolean
  editingTextId: string | null
  exportState: ExportState | null
  toast: string | null
  fitRequest: number
  historyTick: number
  modal: null | 'new' | 'autoslice' | 'export'
}

const history = new History<Project>(200)
let lastMergeKey: string | null = null
let lastMergeAt = 0

export const useStore = create<State>(() => ({
  project: null,
  workDir: '',
  filePath: null,
  dirty: false,
  selection: [],
  tool: 'select',
  zoom: 0.3,
  panX: 40,
  panY: 40,
  showGuides: true,
  showSafe: false,
  snapping: true,
  playing: false,
  preview: false,
  editingTextId: null,
  exportState: null,
  toast: null,
  fitRequest: 0,
  historyTick: 0,
  modal: null
}))

const set = useStore.setState
const get = useStore.getState

/** Keep text layer height in sync with its laid-out content. */
function normalizeLayer(l: Layer): Layer {
  if (l.type === 'text') {
    const h = measureTextHeight(l)
    if (Math.abs(h - l.height) > 0.5) return { ...l, height: h }
  }
  return l
}

/**
 * Apply an edit to the project with undo support.
 * `mergeKey`: consecutive edits with the same key within 800ms become one undo step
 * (slider drags, arrow nudges, typing).
 */
export function commit(fn: (p: Project) => Project, mergeKey?: string) {
  const p = get().project
  if (!p) return
  const next = fn(p)
  if (next === p) return
  const now = performance.now()
  const merge = mergeKey && mergeKey === lastMergeKey && now - lastMergeAt < 800
  if (!merge) history.push(p)
  lastMergeKey = mergeKey ?? null
  lastMergeAt = now
  set({ project: { ...next, layers: next.layers.map((l) => (l === p.layers.find((o) => o.id === l.id) ? l : normalizeLayer(l))) }, dirty: true, historyTick: get().historyTick + 1 })
}

export function updateLayers(ids: string[], patch: Partial<Layer> | ((l: Layer) => Partial<Layer>), mergeKey?: string) {
  const idSet = new Set(ids)
  commit(
    (p) => ({
      ...p,
      layers: p.layers.map((l) => (idSet.has(l.id) ? ({ ...l, ...(typeof patch === 'function' ? patch(l) : patch) } as Layer) : l))
    }),
    mergeKey
  )
}

export function updateLayer(id: string, patch: Partial<Layer>, mergeKey?: string) {
  updateLayers([id], patch, mergeKey)
}

export function addLayers(layers: Layer[], select = true) {
  commit((p) => ({ ...p, layers: [...p.layers, ...layers.map(normalizeLayer)] }))
  if (select) set({ selection: layers.map((l) => l.id) })
}

export function deleteSelected() {
  const sel = new Set(get().selection)
  if (!sel.size) return
  commit((p) => ({ ...p, layers: p.layers.filter((l) => !sel.has(l.id) || l.locked) }))
  set({ selection: [] })
}

export function duplicateSelected() {
  const p = get().project
  if (!p) return
  const sel = new Set(get().selection)
  const copies: Layer[] = []
  const layers: Layer[] = []
  for (const l of p.layers) {
    layers.push(l)
    if (sel.has(l.id)) {
      const c = { ...l, id: uid(), name: l.name + ' copy', x: l.x + 30, y: l.y + 30, locked: false } as Layer
      layers.push(c)
      copies.push(c)
    }
  }
  if (!copies.length) return
  commit((pp) => ({ ...pp, layers }))
  set({ selection: copies.map((c) => c.id) })
}

/** Move selected layers up/down in z-order. dir: +1 forward, -1 backward, 'top', 'bottom'. */
export function reorderSelected(dir: 1 | -1 | 'top' | 'bottom') {
  const sel = new Set(get().selection)
  commit((p) => {
    let arr = [...p.layers]
    if (dir === 'top') arr = [...arr.filter((l) => !sel.has(l.id)), ...arr.filter((l) => sel.has(l.id))]
    else if (dir === 'bottom') arr = [...arr.filter((l) => sel.has(l.id)), ...arr.filter((l) => !sel.has(l.id))]
    else if (dir === 1) {
      for (let i = arr.length - 2; i >= 0; i--) if (sel.has(arr[i].id) && !sel.has(arr[i + 1].id)) [arr[i], arr[i + 1]] = [arr[i + 1], arr[i]]
    } else {
      for (let i = 1; i < arr.length; i++) if (sel.has(arr[i].id) && !sel.has(arr[i - 1].id)) [arr[i], arr[i - 1]] = [arr[i - 1], arr[i]]
    }
    return { ...p, layers: arr }
  })
}

/** Move a layer to a new index (bottom = 0). */
export function moveLayerTo(id: string, index: number) {
  commit((p) => {
    const arr = [...p.layers]
    const from = arr.findIndex((l) => l.id === id)
    if (from < 0) return p
    const [l] = arr.splice(from, 1)
    arr.splice(Math.max(0, Math.min(arr.length, index)), 0, l)
    return { ...p, layers: arr }
  })
}

export function undo() {
  const p = get().project
  if (!p) return
  const prev = history.undo(p)
  if (prev) {
    lastMergeKey = null
    set({ project: prev, dirty: true, historyTick: get().historyTick + 1, selection: get().selection.filter((id) => prev.layers.some((l) => l.id === id)) })
  }
}
export function redo() {
  const p = get().project
  if (!p) return
  const next = history.redo(p)
  if (next) {
    lastMergeKey = null
    set({ project: next, dirty: true, historyTick: get().historyTick + 1, selection: get().selection.filter((id) => next.layers.some((l) => l.id === id)) })
  }
}
export const canUndo = () => history.canUndo
export const canRedo = () => history.canRedo

export function loadProject(project: Project, workDir: string, filePath: string | null, dirty = false) {
  history.clear()
  lastMergeKey = null
  set({ project: { ...project, layers: project.layers.map(normalizeLayer) }, workDir, filePath, dirty, selection: [], playing: false, preview: false, editingTextId: null, fitRequest: get().fitRequest + 1, historyTick: 0 })
}

export function closeProject() {
  history.clear()
  set({ project: null, selection: [], filePath: null, dirty: false })
}

export function toast(msg: string) {
  set({ toast: msg })
  setTimeout(() => {
    if (get().toast === msg) set({ toast: null })
  }, 3500)
}

export function selectedLayers(): Layer[] {
  const { project, selection } = get()
  if (!project) return []
  return project.layers.filter((l) => selection.includes(l.id))
}

export function renormalizeText() {
  const p = get().project
  if (!p) return
  set({ project: { ...p, layers: p.layers.map((l) => (l.type === 'text' ? normalizeLayer({ ...(l as TextLayer) }) : l)) } })
}
