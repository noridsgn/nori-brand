// Slicing math, bounding boxes and fit helpers. Pure functions, unit-tested.
import { ASPECTS, AspectKey, Layer, Project, clampSlides, MAX_VIDEO_SECONDS, VideoLayer } from './model'

export interface Rect {
  x: number
  y: number
  w: number
  h: number
}

/** Pixel rect of slide i (0-based) inside the strip. Integers, no gaps, no overlap. */
export function slideRect(aspect: AspectKey, i: number): Rect {
  const s = ASPECTS[aspect]
  return { x: i * s.w, y: 0, w: s.w, h: s.h }
}

export function allSlideRects(p: Pick<Project, 'aspect' | 'slideCount'>): Rect[] {
  return Array.from({ length: p.slideCount }, (_, i) => slideRect(p.aspect, i))
}

/** Corner points of a layer after rotation around its top-left. */
export function layerCorners(l: Pick<Layer, 'x' | 'y' | 'width' | 'height' | 'rotation'>) {
  const r = (l.rotation * Math.PI) / 180
  const c = Math.cos(r)
  const s = Math.sin(r)
  const pts: [number, number][] = [
    [0, 0],
    [l.width, 0],
    [l.width, l.height],
    [0, l.height]
  ]
  return pts.map(([px, py]) => ({ x: l.x + px * c - py * s, y: l.y + px * s + py * c }))
}

/** Axis-aligned bounding box of a (possibly rotated) layer. */
export function layerAABB(l: Pick<Layer, 'x' | 'y' | 'width' | 'height' | 'rotation'>): Rect {
  const pts = layerCorners(l)
  const xs = pts.map((p) => p.x)
  const ys = pts.map((p) => p.y)
  const x = Math.min(...xs)
  const y = Math.min(...ys)
  return { x, y, w: Math.max(...xs) - x, h: Math.max(...ys) - y }
}

/** Center of a layer in strip coordinates (accounts for rotation). */
export function layerCenter(l: Pick<Layer, 'x' | 'y' | 'width' | 'height' | 'rotation'>) {
  const r = (l.rotation * Math.PI) / 180
  const hx = l.width / 2
  const hy = l.height / 2
  return { x: l.x + hx * Math.cos(r) - hy * Math.sin(r), y: l.y + hx * Math.sin(r) + hy * Math.cos(r) }
}

export function intersects(a: Rect, b: Rect): boolean {
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y
}

/** Indices of slides a layer touches (visible part only). */
export function slidesTouched(p: Pick<Project, 'aspect' | 'slideCount'>, l: Layer): number[] {
  const bb = layerAABB(l)
  return allSlideRects(p)
    .map((r, i) => (intersects(bb, r) ? i : -1))
    .filter((i) => i >= 0)
}

export function videoLength(v: VideoLayer): number {
  return Math.max(0, v.trimEnd - v.trimStart)
}

/** Duration of an exported video slide: longest video on it, capped at 60 s. */
export function slideVideoDuration(videos: VideoLayer[]): number {
  const d = Math.max(0, ...videos.map(videoLength))
  return Math.min(MAX_VIDEO_SECONDS, d)
}

export interface SlicePlan {
  slideCount: number
  layer: { x: number; y: number; width: number; height: number }
}

/**
 * Auto-slice: place an image of (iw × ih) across the strip.
 * mode 'cover' fills the whole strip (crops overflow, centered);
 * mode 'fit' fits inside (letterbox). If slideCount is 'auto' it is derived from
 * the image aspect ratio (rounded, clamped 2–20).
 */
export function planAutoSlice(
  iw: number,
  ih: number,
  aspect: AspectKey,
  slideCount: number | 'auto',
  mode: 'cover' | 'fit' = 'cover'
): SlicePlan {
  const s = ASPECTS[aspect]
  const n = slideCount === 'auto' ? suggestSlideCount(iw, ih, aspect) : clampSlides(slideCount)
  const W = s.w * n
  const H = s.h
  const scale = mode === 'cover' ? Math.max(W / iw, H / ih) : Math.min(W / iw, H / ih)
  const width = iw * scale
  const height = ih * scale
  return { slideCount: n, layer: { x: (W - width) / 2, y: (H - height) / 2, width, height } }
}

export function suggestSlideCount(iw: number, ih: number, aspect: AspectKey): number {
  const s = ASPECTS[aspect]
  return clampSlides(Math.round(iw / ih / (s.w / s.h)))
}

/** Fit a media item of natural size into a box, preserving aspect (contain). */
export function containSize(nw: number, nh: number, maxW: number, maxH: number) {
  const k = Math.min(maxW / nw, maxH / nh, 1e9)
  return { w: nw * k, h: nh * k }
}
