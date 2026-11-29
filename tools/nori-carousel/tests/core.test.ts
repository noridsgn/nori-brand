import { describe, it, expect } from 'vitest'
import { slideRect, allSlideRects, planAutoSlice, suggestSlideCount, layerAABB, slidesTouched, slideVideoDuration } from '../src/shared/geometry'
import { exportFolderName, slideFileName, sanitizeFileName, uniqueName, slideNumber } from '../src/shared/naming'
import { parseProject, serializeProject, referencedAssets, ProjectFormatError } from '../src/shared/serialize'
import { newProject, defaultText, defaultShape, ASPECTS, VideoLayer, baseLayer } from '../src/shared/model'
import { History } from '../src/shared/history'
import { buildVideoSlideArgs } from '../src/shared/videoJob'

describe('slicing math', () => {
  it('slides are edge to edge with exact integer pixels', () => {
    for (const aspect of ['4:5', '1:1', '3:4'] as const) {
      const rects = allSlideRects({ aspect, slideCount: 10 })
      rects.forEach((r, i) => {
        expect(r.w).toBe(ASPECTS[aspect].w)
        expect(r.h).toBe(ASPECTS[aspect].h)
        expect(Number.isInteger(r.x)).toBe(true)
        if (i > 0) expect(r.x).toBe(rects[i - 1].x + rects[i - 1].w) // no gap, no overlap
      })
    }
    expect(slideRect('4:5', 2)).toEqual({ x: 2160, y: 0, w: 1080, h: 1350 })
  })

  it('auto-slice cover fills the whole strip and centers', () => {
    const p = planAutoSlice(6000, 1500, '4:5', 5, 'cover')
    expect(p.slideCount).toBe(5)
    const W = 5400
    expect(p.layer.width).toBeGreaterThanOrEqual(W - 1e-6)
    expect(p.layer.height).toBeGreaterThanOrEqual(1350 - 1e-6)
    expect(p.layer.x + p.layer.width / 2).toBeCloseTo(W / 2)
    expect(p.layer.y + p.layer.height / 2).toBeCloseTo(675)
  })

  it('auto-slice exact-ratio image maps 1:1 onto the strip', () => {
    const p = planAutoSlice(5400, 1350, '4:5', 'auto')
    expect(p.slideCount).toBe(5)
    expect(p.layer).toEqual({ x: 0, y: 0, width: 5400, height: 1350 })
  })

  it('auto-slice fit keeps the whole image visible', () => {
    const p = planAutoSlice(4000, 2000, '1:1', 3, 'fit')
    expect(p.layer.width).toBeLessThanOrEqual(3240 + 1e-6)
    expect(p.layer.height).toBeLessThanOrEqual(1080 + 1e-6)
  })

  it('suggests slide count from aspect, clamped 2..20', () => {
    expect(suggestSlideCount(3240, 1350, '4:5')).toBe(3) // 3240/1350=2.4 / 0.8 = 3
    expect(suggestSlideCount(4400, 1350, '4:5')).toBe(4)
    expect(suggestSlideCount(1000, 1000, '1:1')).toBe(2)
    expect(suggestSlideCount(100000, 100, '1:1')).toBe(20)
  })

  it('rotated bbox and touched slides', () => {
    const l = { ...defaultShape('rect', 1000, 100), width: 200, height: 100, rotation: 90 }
    const bb = layerAABB(l)
    expect(bb.x).toBeCloseTo(900)
    expect(bb.w).toBeCloseTo(100)
    expect(slidesTouched({ aspect: '4:5', slideCount: 3 }, { ...l, rotation: 0 })).toEqual([0, 1])
  })

  it('video slide duration is the longest video, max 60s', () => {
    const v = (len: number) => ({ trimStart: 0, trimEnd: len } as VideoLayer)
    expect(slideVideoDuration([v(5), v(12)])).toBe(12)
    expect(slideVideoDuration([v(90)])).toBe(60)
  })
})

describe('export naming', () => {
  it('numbers slides 01, 02 …', () => {
    expect(slideFileName(0, 5, 'jpg')).toBe('01.jpg')
    expect(slideFileName(9, 10, 'mp4')).toBe('10.mp4')
    expect(slideNumber(4, 20)).toBe('05')
  })
  it('folder is <name>_<YYYY-MM-DD>', () => {
    expect(exportFolderName('Summer Sale', new Date(2026, 0, 7))).toBe('Summer Sale_2026-01-07')
  })
  it('sanitizes Windows-unsafe names, keeps Arabic', () => {
    expect(sanitizeFileName('a/b:c*?')).toBe('a_b_c__')
    expect(sanitizeFileName('CON')).toBe('_CON')
    expect(sanitizeFileName('حملة. ')).toBe('حملة')
    expect(sanitizeFileName('   ')).toBe('Untitled')
  })
  it('unique names', () => {
    const taken = new Set(['x', 'x (2)'])
    expect(uniqueName('x', (n) => taken.has(n))).toBe('x (3)')
    expect(uniqueName('y', (n) => taken.has(n))).toBe('y')
  })
})

describe('project save/load', () => {
  it('round-trips a project', () => {
    const p = newProject({ name: 'Test', aspect: '3:4', slideCount: 4, background: { kind: 'gradient', from: '#000', to: '#fff', angle: 30 } })
    p.layers.push(defaultText(10, 20, 'مرحبا NORI'), defaultShape('ellipse', 5, 5))
    p.layers.push({ ...baseLayer('Img', 0, 0, 100, 100), type: 'image', asset: 'a.png', naturalWidth: 100, naturalHeight: 100 })
    const back = parseProject(serializeProject(p))
    expect(back.layers).toEqual(p.layers)
    expect(back.aspect).toBe('3:4')
    expect(back.slideCount).toBe(4)
    expect(back.background).toEqual(p.background)
    expect(referencedAssets(back)).toEqual(['a.png'])
  })
  it('repairs bad fields and drops unknown layers', () => {
    const back = parseProject(JSON.stringify({ layers: [{ type: 'alien' }, { type: 'rect', opacity: 5 }], slideCount: 99, aspect: 'x' }))
    expect(back.layers).toHaveLength(1)
    expect(back.layers[0].opacity).toBe(1)
    expect(back.slideCount).toBe(20)
    expect(back.aspect).toBe('4:5')
  })
  it('rejects garbage', () => {
    expect(() => parseProject('{nope')).toThrow(ProjectFormatError)
    expect(() => parseProject('{"a":1}')).toThrow(ProjectFormatError)
    expect(() => parseProject('{"version":9,"layers":[]}')).toThrow(/newer/)
  })
})

describe('history', () => {
  it('keeps at least 100 steps and redo works', () => {
    const h = new History<number>(200)
    let cur = 0
    for (let i = 1; i <= 150; i++) {
      h.push(cur)
      cur = i
    }
    let n = 0
    let v: number | undefined
    while ((v = h.undo(cur)) !== undefined) {
      cur = v
      n++
    }
    expect(n).toBe(150)
    expect(cur).toBe(0)
    cur = h.redo(cur)!
    expect(cur).toBe(1)
  })
})

describe('ffmpeg graph', () => {
  it('builds a valid-looking command with alignment from t=0', () => {
    const args = buildVideoSlideArgs({
      width: 1080,
      height: 1350,
      duration: 4,
      outPath: 'o.mp4',
      steps: [
        { kind: 'png', path: 'base.png' },
        { kind: 'video', path: 'v.mp4', trimStart: 1, trimEnd: 3, loop: false, hasAudio: true, exportAudio: true, w: 2000, h: 1000, rotation: 10, flipX: true, flipY: false, opacity: 0.5, cx: 0, cy: 600 },
        { kind: 'png', path: 'top.png' }
      ]
    })
    const fc = args[args.indexOf('-filter_complex') + 1]
    expect(fc).toContain('hflip')
    expect(fc).toContain('rotate=10*PI/180')
    expect(fc).toContain('overlay=x=0-w/2:y=600-h/2')
    expect(fc).toContain('tpad=stop_mode=clone')
    expect(args).toContain('yuv420p')
    expect(args).toContain('aac')
    expect(args.slice(-1)[0]).toBe('o.mp4')
  })
})
