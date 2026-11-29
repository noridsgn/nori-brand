// Full-resolution Canvas 2D renderer used by export (and the stitched preview).
// Coordinates are strip pixels; a slide is rendered by translating by -slide.x so
// every slide boundary falls on an exact integer pixel → no seams.
import type { Background, Layer, Project, ShapeLayer } from '../../shared/model'
import { drawText } from './text'

export type Ctx = CanvasRenderingContext2D | OffscreenCanvasRenderingContext2D
export type Drawable = CanvasImageSource

export function paintBackground(ctx: Ctx, bg: Background, stripW: number, stripH: number) {
  if (bg.kind === 'solid') {
    ctx.fillStyle = bg.color
  } else {
    const a = (bg.angle * Math.PI) / 180
    const cx = stripW / 2
    const cy = stripH / 2
    // Gradient line length so the full rectangle is covered at any angle.
    const half = (Math.abs(stripW * Math.cos(a)) + Math.abs(stripH * Math.sin(a))) / 2
    const g = ctx.createLinearGradient(cx - Math.cos(a) * half, cy - Math.sin(a) * half, cx + Math.cos(a) * half, cy + Math.sin(a) * half)
    g.addColorStop(0, bg.from)
    g.addColorStop(1, bg.to)
    ctx.fillStyle = g
  }
  ctx.fillRect(0, 0, stripW, stripH)
}

/** Gradient endpoints in strip coords (shared with the Konva editor). */
export function gradientPoints(angleDeg: number, w: number, h: number) {
  const a = (angleDeg * Math.PI) / 180
  const half = (Math.abs(w * Math.cos(a)) + Math.abs(h * Math.sin(a))) / 2
  return {
    start: { x: w / 2 - Math.cos(a) * half, y: h / 2 - Math.sin(a) * half },
    end: { x: w / 2 + Math.cos(a) * half, y: h / 2 + Math.sin(a) * half }
  }
}

function roundRectPath(ctx: Ctx, w: number, h: number, r: number) {
  const rr = Math.max(0, Math.min(r, w / 2, h / 2))
  ctx.beginPath()
  ctx.moveTo(rr, 0)
  ctx.arcTo(w, 0, w, h, rr)
  ctx.arcTo(w, h, 0, h, rr)
  ctx.arcTo(0, h, 0, 0, rr)
  ctx.arcTo(0, 0, w, 0, rr)
  ctx.closePath()
}

function drawShape(ctx: Ctx, l: ShapeLayer) {
  if (l.type === 'rect') roundRectPath(ctx, l.width, l.height, l.cornerRadius)
  else {
    ctx.beginPath()
    ctx.ellipse(l.width / 2, l.height / 2, l.width / 2, l.height / 2, 0, 0, Math.PI * 2)
  }
  if (l.fillEnabled) {
    ctx.fillStyle = l.fill
    ctx.fill()
  }
  if (l.strokeWidth > 0) {
    // Stroke centered on the outline, matching Konva's default.
    ctx.strokeStyle = l.stroke
    ctx.lineWidth = l.strokeWidth
    ctx.stroke()
  }
}

/**
 * Draw layers into ctx. `media(layer)` returns the full-res image/video frame for media layers.
 */
export function drawLayers(ctx: Ctx, layers: Layer[], media: (l: Layer) => Drawable | null | undefined) {
  for (const l of layers) {
    if (!l.visible || l.opacity <= 0) continue
    ctx.save()
    ctx.globalAlpha = l.opacity
    ctx.translate(l.x, l.y)
    ctx.rotate((l.rotation * Math.PI) / 180)
    if (l.flipX || l.flipY) {
      ctx.translate(l.flipX ? l.width : 0, l.flipY ? l.height : 0)
      ctx.scale(l.flipX ? -1 : 1, l.flipY ? -1 : 1)
    }
    switch (l.type) {
      case 'image':
      case 'video': {
        const m = media(l)
        if (m) {
          ctx.imageSmoothingEnabled = true
          ctx.imageSmoothingQuality = 'high'
          ctx.drawImage(m, 0, 0, l.width, l.height)
        }
        break
      }
      case 'text':
        drawText(ctx, l)
        break
      case 'rect':
      case 'ellipse':
        drawShape(ctx, l)
        break
    }
    ctx.restore()
  }
}

export interface SlideRenderOpts {
  project: Project
  slideIndex: number
  slideW: number
  slideH: number
  layers: Layer[]
  withBackground: boolean
  media: (l: Layer) => Drawable | null | undefined
}

export function renderSlide(o: SlideRenderOpts): OffscreenCanvas {
  const c = new OffscreenCanvas(o.slideW, o.slideH)
  const ctx = c.getContext('2d', { colorSpace: 'srgb', alpha: true })!
  ctx.translate(-o.slideIndex * o.slideW, 0)
  if (o.withBackground) paintBackground(ctx, o.project.background, o.slideW * o.project.slideCount, o.slideH)
  drawLayers(ctx, o.layers, o.media)
  return c
}
