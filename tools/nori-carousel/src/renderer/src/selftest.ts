// Builds a test project that exercises cross-slide layers (gradient, shapes, Arabic
// text, image, video) and exports it through the real pipeline. See main/selftest.ts.
import { api } from './api'
import { baseLayer, defaultShape, defaultText, newProject, Project, slideSize } from '../../shared/model'
import { runExport } from './exporter'
import { loadProject } from './store'
import { probeVideo } from './media'
import { fileUrl } from './api'

export async function runSelftest() {
  const p: Project = newProject({ name: 'nori-selftest', aspect: '4:5', slideCount: 4, background: { kind: 'gradient', from: '#ffe7c2', to: '#4b2bd6', angle: 20 } })
  const { w, h } = slideSize(p)
  try {
    const workDir = await api.newWorkDir()
    // Image asset: a smooth radial gradient generated here.
    const c = new OffscreenCanvas(1600, 900)
    const ctx = c.getContext('2d')!
    const g = ctx.createRadialGradient(800, 450, 50, 800, 450, 900)
    g.addColorStop(0, '#ff5a8a')
    g.addColorStop(1, '#1ad1c4')
    ctx.fillStyle = g
    ctx.fillRect(0, 0, 1600, 900)
    await api.exportWriteFile(workDir + '\\assets', 'grad.png', await (await c.convertToBlob({ type: 'image/png' })).arrayBuffer())
    const videoOk = await api.selftestMakeVideo(workDir + '\\assets\\test.mp4')
    if (!videoOk) throw new Error('could not create test video')
    const meta = await probeVideo(fileUrl(workDir + '\\assets\\test.mp4'))

    const shape = { ...defaultShape('ellipse', w - 300, 200), width: 600, height: 600, fill: '#ffffff', opacity: 0.6 } // crosses seam 1|2
    const rot = { ...defaultShape('rect', w * 2 - 250, 950), width: 500, height: 160, rotation: -12, cornerRadius: 40, fill: '#111111' } // crosses 2|3
    const text = { ...defaultText(w - 400, 900, 'نوري  NORI كاروسيل'), width: 900, fontSize: 110, color: '#1a1a1a' }
    const img = { ...baseLayer('img', w * 1.5, 300, 1200, 675), type: 'image' as const, asset: 'grad.png', naturalWidth: 1600, naturalHeight: 900, rotation: 8 } // crosses 2|3
    const vid = {
      ...baseLayer('vid', w * 3 - 563, 400, 1280, 720),
      type: 'video' as const,
      asset: 'test.mp4',
      naturalWidth: meta.w,
      naturalHeight: meta.h,
      duration: meta.duration,
      trimStart: 0.5,
      trimEnd: 3.5,
      muted: true,
      loop: true,
      exportAudio: true
    } // crosses 3|4 → slides 3 and 4 are MP4
    p.layers = [shape, img, rot, text, vid]
    loadProject(p, workDir, null)
    await new Promise((r) => setTimeout(r, 300))
    const folder = await runExport(p, workDir, { imageFormat: 'jpg', openFolder: false }, (f, l) => console.log(Math.round(f * 100) + '%', l))
    await api.selftestDone({ folder, expectedSlides: p.slideCount, w, h })
  } catch (e) {
    await api.selftestDone({ error: String((e as Error)?.stack ?? e), expectedSlides: p.slideCount, w, h })
  }
}
