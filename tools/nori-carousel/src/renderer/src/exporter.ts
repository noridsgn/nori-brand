// Export orchestration (renderer side). Static slides are rendered here at full
// resolution with the Canvas 2D renderer; video slides are composited by ffmpeg in main.
import { api, assetPath } from './api'
import { useStore } from './store'
import type { Layer, Project, VideoLayer } from '../../shared/model'
import { slideSize } from '../../shared/model'
import { slidesTouched, slideVideoDuration, layerCenter, slideRect } from '../../shared/geometry'
import { slideFileName } from '../../shared/naming'
import type { Step, VideoSlideJob } from '../../shared/videoJob'
import { renderSlide, Drawable } from './render'
import { decodeFull, loadCustomFont } from './media'
import { fontString } from './text'

export interface ExportOptions {
  imageFormat: 'jpg' | 'png'
  openFolder: boolean
}

let cancelRequested = false
export function cancelExport() {
  cancelRequested = true
  api.exportCancel()
}

class Cancelled extends Error {}
const check = () => {
  if (cancelRequested) throw new Cancelled('CANCELLED')
}

async function canvasBytes(c: OffscreenCanvas, fmt: 'jpg' | 'png'): Promise<ArrayBuffer> {
  const blob = await c.convertToBlob(fmt === 'jpg' ? { type: 'image/jpeg', quality: 0.95 } : { type: 'image/png' })
  return blob.arrayBuffer()
}

/** Group layers into [static..., video, static..., video, ...] for one slide. */
function splitSteps(layers: Layer[], videoIds: Set<string>): (Layer[] | VideoLayer)[] {
  const out: (Layer[] | VideoLayer)[] = [[]]
  for (const l of layers) {
    if (videoIds.has(l.id)) {
      out.push(l as VideoLayer)
      out.push([])
    } else (out[out.length - 1] as Layer[]).push(l)
  }
  return out
}

export async function runExport(project: Project, workDir: string, opts: ExportOptions, onProgress: (f: number, label: string) => void): Promise<string> {
  cancelRequested = false
  const { w: SW, h: SH } = slideSize(project)
  const n = project.slideCount
  const visible = project.layers.filter((l) => l.visible && l.opacity > 0)

  // Make sure every font used is ready (custom font files + installed fonts).
  for (const f of project.fonts) await loadCustomFont(workDir, f.family, f.asset)
  for (const l of visible) if (l.type === 'text') await document.fonts.load(fontString(l), l.text).catch(() => {})

  // Decode full-resolution images once.
  const full = new Map<string, ImageBitmap>()
  const images = visible.filter((l) => l.type === 'image') as Extract<Layer, { type: 'image' }>[]
  for (let i = 0; i < images.length; i++) {
    check()
    onProgress(0.02 + (0.08 * i) / Math.max(1, images.length), 'Loading images…')
    const a = images[i].asset
    if (!full.has(a)) {
      try {
        full.set(a, await decodeFull(workDir, a))
      } catch {
        throw new Error(`Missing image file "${a}". Relink it before exporting.`)
      }
    }
  }
  for (const v of visible) {
    if (v.type === 'video' && !(await api.assetExists(workDir, v.asset))) throw new Error(`Missing video file "${v.asset}". Relink it before exporting.`)
  }
  const media = (l: Layer): Drawable | null => (l.type === 'image' ? full.get(l.asset) ?? null : null)

  const { folder, tmp } = await api.exportBegin(project.name)
  let ok = false
  let slideProgress = (_s: number, _f: number) => {}
  const unsub = api.onExportProgress((p) => slideProgress(p.slide, p.fraction))
  try {
    const videos = visible.filter((l) => l.type === 'video') as VideoLayer[]
    const audioCache = new Map<string, boolean>()
    for (let i = 0; i < n; i++) {
      check()
      const base = 0.1 + (0.9 * i) / n
      const span = 0.9 / n
      slideProgress = (s, f) => {
        if (s === i) onProgress(base + span * f, `Slide ${i + 1} of ${n} (video)…`)
      }
      onProgress(base, `Slide ${i + 1} of ${n}…`)
      const onSlide = videos.filter((v) => slidesTouched(project, v).includes(i))
      if (!onSlide.length) {
        const c = renderSlide({ project, slideIndex: i, slideW: SW, slideH: SH, layers: visible, withBackground: true, media })
        await api.exportWriteFile(folder, slideFileName(i, n, opts.imageFormat), await canvasBytes(c, opts.imageFormat))
        continue
      }
      // Video slide: static groups as transparent PNGs + video overlays.
      const ids = new Set(onSlide.map((v) => v.id))
      const groups = splitSteps(visible, ids)
      const steps: Step[] = []
      let k = 0
      for (const g of groups) {
        if (Array.isArray(g)) {
          if (k > 0 && g.length === 0) continue
          const c = renderSlide({ project, slideIndex: i, slideW: SW, slideH: SH, layers: g, withBackground: k === 0, media })
          const p = await api.exportWriteFile(tmp, `s${i}_g${k++}.png`, await canvasBytes(c, 'png'))
          steps.push({ kind: 'png', path: p })
        } else {
          const v = g
          const src = assetPath(workDir, v.asset)
          if (!audioCache.has(src)) audioCache.set(src, await api.exportProbeAudio(src))
          const c = layerCenter(v)
          const sr = slideRect(project.aspect, i)
          steps.push({
            kind: 'video',
            path: src,
            trimStart: v.trimStart,
            trimEnd: v.trimEnd,
            loop: v.loop,
            hasAudio: audioCache.get(src)!,
            exportAudio: v.exportAudio,
            w: v.width,
            h: v.height,
            rotation: v.rotation,
            flipX: v.flipX,
            flipY: v.flipY,
            opacity: v.opacity,
            cx: c.x - sr.x,
            cy: c.y - sr.y
          })
        }
      }
      const job: VideoSlideJob = { width: SW, height: SH, duration: Math.max(0.1, slideVideoDuration(onSlide)), outPath: `${folder}\\${slideFileName(i, n, 'mp4')}`, steps }
      await api.exportVideoSlide(job, i, tmp)
    }
    ok = true
    onProgress(1, 'Done')
    return folder
  } finally {
    unsub()
    for (const b of full.values()) b.close()
    await api.exportFinish(folder, tmp, ok, ok && opts.openFolder)
  }
}

export async function exportCurrent(opts: ExportOptions) {
  const { project, workDir } = useStore.getState()
  if (!project) return
  useStore.setState({ exportState: { running: true, progress: 0, label: 'Preparing…' } })
  try {
    const folder = await runExport(project, workDir, opts, (f, label) => useStore.setState({ exportState: { running: true, progress: f, label } }))
    useStore.setState({ exportState: { running: false, progress: 1, label: 'Export complete', folder } })
  } catch (e) {
    const msg = String((e as Error)?.message ?? e)
    if (e instanceof Cancelled || /CANCELLED/.test(msg)) {
      useStore.setState({ exportState: null })
    } else {
      useStore.setState({ exportState: { running: false, progress: 0, label: 'Export failed', error: msg.replace(/^Error invoking remote method '[^']+': (Error: )?/, '') } })
    }
  }
}
