// High-level user actions: import, auto-slice, new/open/save, recovery.
import { api, assetUrl } from './api'
import { useStore, addLayers, commit, loadProject, toast } from './store'
import { baseLayer, newProject, stripSize, slideSize, Project, ImageLayer, VideoLayer, Layer, AspectKey, Background } from '../../shared/model'
import { containSize, planAutoSlice } from '../../shared/geometry'
import { getProxy, naturalSize, probeVideo, loadCustomFont, fontFamilyFromFile, resetMedia } from './media'

const get = useStore.getState

function errMsg(e: unknown) {
  const m = String((e as Error)?.message ?? e)
  return m.replace(/^Error invoking remote method '[^']+': (Error: )?/, '')
}

export async function showError(title: string, e: unknown) {
  await api.showError(title, errMsg(e))
}

async function imageLayerFromAsset(workDir: string, asset: string, name: string): Promise<ImageLayer> {
  const entry = getProxy(workDir, asset)
  const bmp = await entry.promise
  const { w, h } = naturalSize(bmp)
  return { ...baseLayer(name, 0, 0, w, h), type: 'image', asset, naturalWidth: w, naturalHeight: h }
}

async function videoLayerFromAsset(workDir: string, asset: string, name: string): Promise<VideoLayer> {
  const meta = await probeVideo(assetUrl(workDir, asset))
  const duration = Number.isFinite(meta.duration) ? meta.duration : 0
  return {
    ...baseLayer(name, 0, 0, meta.w, meta.h),
    type: 'video',
    asset,
    naturalWidth: meta.w,
    naturalHeight: meta.h,
    duration,
    trimStart: 0,
    trimEnd: Math.min(duration, 60),
    muted: true,
    loop: true,
    exportAudio: true
  }
}

/** Import files (from dialog or drag & drop). `at` = drop point in strip coords. */
export async function importFiles(paths: string[], at?: { x: number; y: number }) {
  const { project, workDir } = get()
  if (!project || !paths.length) return
  const results = await api.importAssets(workDir, paths)
  const errors: string[] = []
  const layers: Layer[] = []
  const { w: SW, h: SH } = slideSize(project)
  for (const r of results) {
    const name = r.src.split(/[\\/]/).pop()!.replace(/\.[^.]+$/, '')
    if (r.error) {
      errors.push(`${name}: ${r.error}`)
      continue
    }
    try {
      if (r.kind === 'font') {
        const family = await fontFamilyFromFile(workDir, r.asset!)
        if (!(await loadCustomFont(workDir, family, r.asset!))) throw new Error('This font file could not be loaded.')
        commit((p) => ({ ...p, fonts: [...p.fonts.filter((f) => f.family !== family), { family, asset: r.asset! }] }))
        toast(`Font "${family}" added`)
        continue
      }
      const layer = r.kind === 'image' ? await imageLayerFromAsset(workDir, r.asset!, name) : await videoLayerFromAsset(workDir, r.asset!, name)
      // Fit inside one slide (contain), centered on the drop point or the visible slide.
      const size = containSize(layer.width, layer.height, SW, SH)
      layer.width = size.w
      layer.height = size.h
      const cx = at?.x ?? SW / 2
      const cy = at?.y ?? SH / 2
      layer.x = cx - size.w / 2 + layers.length * 30
      layer.y = cy - size.h / 2 + layers.length * 30
      layers.push(layer)
    } catch (e) {
      errors.push(`${name}: ${errMsg(e)}`)
    }
  }
  if (layers.length) addLayers(layers)
  if (errors.length) await api.showError('Some files could not be imported', errors.join('\n'))
}

export async function pickAndImport(kinds: ('image' | 'video' | 'font')[]) {
  const paths = await api.pickMedia(kinds)
  if (paths.length) await importFiles(paths)
}

export async function startNewProject(opts: { name: string; aspect: AspectKey; slideCount: number; background: Background }) {
  resetMedia()
  const workDir = await api.newWorkDir()
  loadProject(newProject(opts), workDir, null, false)
}

/**
 * Auto-slice: one wide image → fitted across N slides.
 * If `intoCurrent` the image is added to the current project (slide count updated),
 * otherwise a fresh project is created.
 */
export async function autoSlice(path: string, opts: { slides: number | 'auto'; mode: 'cover' | 'fit'; aspect: AspectKey; name?: string; intoCurrent: boolean }) {
  if (!opts.intoCurrent || !get().project) {
    await startNewProject({ name: opts.name || path.split(/[\\/]/).pop()!.replace(/\.[^.]+$/, ''), aspect: opts.aspect, slideCount: 3, background: { kind: 'solid', color: '#ffffff' } })
  }
  const { workDir } = get()
  const [r] = await api.importAssets(workDir, [path])
  if (r.error) throw new Error(r.error)
  if (r.kind !== 'image') throw new Error('Auto-slice needs an image (JPG, PNG or WEBP).')
  const layer = await imageLayerFromAsset(workDir, r.asset!, r.src.split(/[\\/]/).pop()!.replace(/\.[^.]+$/, ''))
  const aspect = opts.intoCurrent ? get().project!.aspect : opts.aspect
  const plan = planAutoSlice(layer.naturalWidth, layer.naturalHeight, aspect, opts.slides, opts.mode)
  Object.assign(layer, plan.layer)
  commit((p) => ({ ...p, aspect, slideCount: plan.slideCount, layers: [...p.layers, layer] }))
  useStore.setState({ selection: [layer.id], fitRequest: get().fitRequest + 1 })
}

export async function saveProject(saveAs = false): Promise<boolean> {
  const { project, workDir, filePath } = get()
  if (!project) return false
  try {
    const target = await api.saveProject(project, workDir, filePath, saveAs)
    if (!target) return false
    useStore.setState({ filePath: target, dirty: false })
    toast('Saved')
    return true
  } catch (e) {
    await showError('Could not save the project', e)
    return false
  }
}

async function afterLoad(project: Project, workDir: string) {
  for (const f of project.fonts) {
    const ok = await loadCustomFont(workDir, f.family, f.asset)
    if (!ok) toast(`Font "${f.family}" could not be loaded`)
  }
}

export async function openProject(filePath?: string) {
  try {
    const r = await api.openProject(filePath)
    if (!r) return
    resetMedia()
    await afterLoad(r.project, r.workDir)
    loadProject(r.project, r.workDir, r.filePath, false)
    if (r.missing.length) {
      await api.showError(
        'Some assets are missing',
        `These files were not found in the project and will show as empty placeholders:\n${r.missing.join('\n')}\n\nSelect the layer and use "Relink…" in the properties panel to locate the file.`
      )
    }
    checkMissingFonts(r.project)
  } catch (e) {
    await showError('Could not open the project', e)
  }
}

export async function recover(rec: { project: Project; workDir: string; filePath: string | null }) {
  resetMedia()
  await afterLoad(rec.project, rec.workDir)
  loadProject(rec.project, rec.workDir, rec.filePath, true)
  checkMissingFonts(rec.project)
}

async function checkMissingFonts(p: Project) {
  const { isFontAvailable, listSystemFonts } = await import('./media')
  await listSystemFonts()
  const missing = new Set<string>()
  for (const l of p.layers) if (l.type === 'text' && !isFontAvailable(l.fontFamily)) missing.add(l.fontFamily)
  if (missing.size) {
    await api.showError(
      'Missing fonts',
      `These fonts are not installed on this PC: ${[...missing].join(', ')}.\nText will use a fallback font until you install them or load the .ttf/.otf file (Fonts → Load font file).`
    )
  }
}

export function stripCenter() {
  const p = get().project!
  return { x: stripSize(p).w / 2, y: stripSize(p).h / 2 }
}
