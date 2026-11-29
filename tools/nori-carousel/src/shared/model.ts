// Core data model shared by main, renderer and tests. Pure TypeScript, no DOM.

export type AspectKey = '4:5' | '1:1' | '3:4'

export const ASPECTS: Record<AspectKey, { w: number; h: number }> = {
  '4:5': { w: 1080, h: 1350 },
  '1:1': { w: 1080, h: 1080 },
  '3:4': { w: 1080, h: 1440 }
}

export const MIN_SLIDES = 2
export const MAX_SLIDES = 20
export const MAX_VIDEO_SECONDS = 60

export type Background =
  | { kind: 'solid'; color: string }
  | { kind: 'gradient'; from: string; to: string; angle: number } // angle in degrees, 0 = left→right

interface LayerBase {
  id: string
  name: string
  x: number // top-left in strip pixels (before rotation)
  y: number
  width: number
  height: number
  rotation: number // degrees, around top-left (x, y)
  flipX: boolean
  flipY: boolean
  opacity: number // 0..1
  visible: boolean
  locked: boolean
}

export interface ImageLayer extends LayerBase {
  type: 'image'
  asset: string // file name inside project assets dir
  naturalWidth: number
  naturalHeight: number
}

export interface VideoLayer extends LayerBase {
  type: 'video'
  asset: string
  naturalWidth: number
  naturalHeight: number
  duration: number // seconds (source)
  trimStart: number
  trimEnd: number
  muted: boolean // editor/preview playback
  loop: boolean // loop when shorter than the slide duration
  exportAudio: boolean
}

export interface TextLayer extends LayerBase {
  type: 'text'
  text: string
  fontFamily: string
  fontAsset?: string // custom .ttf/.otf copied into assets
  fontSize: number
  fontWeight: number
  italic: boolean
  color: string
  letterSpacing: number // px
  lineHeight: number // multiplier
  align: 'left' | 'center' | 'right' | 'start' | 'end'
  direction: 'auto' | 'ltr' | 'rtl'
}

export interface ShapeLayer extends LayerBase {
  type: 'rect' | 'ellipse'
  fill: string
  fillEnabled: boolean
  stroke: string
  strokeWidth: number
  cornerRadius: number
}

export type Layer = ImageLayer | VideoLayer | TextLayer | ShapeLayer

export interface Project {
  version: 1
  id: string
  name: string
  aspect: AspectKey
  slideCount: number
  background: Background
  layers: Layer[] // bottom → top
  fonts: { family: string; asset: string }[]
  createdAt: string
  updatedAt: string
}

export function slideSize(p: Pick<Project, 'aspect'>) {
  return ASPECTS[p.aspect]
}

export function stripSize(p: Pick<Project, 'aspect' | 'slideCount'>) {
  const s = ASPECTS[p.aspect]
  return { w: s.w * p.slideCount, h: s.h }
}

export function uid(prefix = 'l'): string {
  return prefix + '_' + Math.random().toString(36).slice(2, 10) + Date.now().toString(36).slice(-4)
}

export function clampSlides(n: number): number {
  if (!Number.isFinite(n)) return MIN_SLIDES
  return Math.max(MIN_SLIDES, Math.min(MAX_SLIDES, Math.round(n)))
}

export function newProject(opts: {
  name?: string
  aspect?: AspectKey
  slideCount?: number
  background?: Background
}): Project {
  const now = new Date().toISOString()
  return {
    version: 1,
    id: uid('p'),
    name: opts.name?.trim() || 'Untitled',
    aspect: opts.aspect ?? '4:5',
    slideCount: clampSlides(opts.slideCount ?? 3),
    background: opts.background ?? { kind: 'solid', color: '#ffffff' },
    layers: [],
    fonts: [],
    createdAt: now,
    updatedAt: now
  }
}

export function baseLayer(name: string, x: number, y: number, w: number, h: number) {
  return {
    id: uid(),
    name,
    x,
    y,
    width: w,
    height: h,
    rotation: 0,
    flipX: false,
    flipY: false,
    opacity: 1,
    visible: true,
    locked: false
  }
}

export function defaultText(x: number, y: number, text = 'Text'): TextLayer {
  return {
    ...baseLayer('Text', x, y, 600, 140),
    type: 'text',
    text,
    fontFamily: 'Segoe UI',
    fontSize: 96,
    fontWeight: 700,
    italic: false,
    color: '#111111',
    letterSpacing: 0,
    lineHeight: 1.2,
    align: 'start',
    direction: 'auto'
  }
}

export function defaultShape(type: 'rect' | 'ellipse', x: number, y: number): ShapeLayer {
  return {
    ...baseLayer(type === 'rect' ? 'Rectangle' : 'Ellipse', x, y, 400, 400),
    type,
    fill: '#c8a2ff',
    fillEnabled: true,
    stroke: '#111111',
    strokeWidth: 0,
    cornerRadius: 0
  }
}
