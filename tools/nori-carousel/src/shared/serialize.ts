// Project (de)serialization + validation. Pure, unit-tested.
import { ASPECTS, Layer, Project, clampSlides } from './model'

export const PROJECT_JSON = 'project.json'
export const ASSETS_DIR = 'assets'

export function serializeProject(p: Project): string {
  return JSON.stringify({ ...p, updatedAt: new Date().toISOString() }, null, 2)
}

export class ProjectFormatError extends Error {}

const num = (v: unknown, d: number) => (typeof v === 'number' && Number.isFinite(v) ? v : d)
const str = (v: unknown, d: string) => (typeof v === 'string' ? v : d)
const bool = (v: unknown, d: boolean) => (typeof v === 'boolean' ? v : d)

function fixLayer(raw: any): Layer | null {
  if (!raw || typeof raw !== 'object') return null
  const base = {
    id: str(raw.id, 'l_' + Math.random().toString(36).slice(2)),
    name: str(raw.name, 'Layer'),
    x: num(raw.x, 0),
    y: num(raw.y, 0),
    width: Math.max(1, num(raw.width, 100)),
    height: Math.max(1, num(raw.height, 100)),
    rotation: num(raw.rotation, 0),
    flipX: bool(raw.flipX, false),
    flipY: bool(raw.flipY, false),
    opacity: Math.max(0, Math.min(1, num(raw.opacity, 1))),
    visible: bool(raw.visible, true),
    locked: bool(raw.locked, false)
  }
  switch (raw.type) {
    case 'image':
      return { ...base, type: 'image', asset: str(raw.asset, ''), naturalWidth: num(raw.naturalWidth, base.width), naturalHeight: num(raw.naturalHeight, base.height) }
    case 'video': {
      const duration = Math.max(0, num(raw.duration, 0))
      const trimStart = Math.max(0, Math.min(duration, num(raw.trimStart, 0)))
      const trimEnd = Math.max(trimStart, Math.min(duration, num(raw.trimEnd, duration)))
      return {
        ...base,
        type: 'video',
        asset: str(raw.asset, ''),
        naturalWidth: num(raw.naturalWidth, base.width),
        naturalHeight: num(raw.naturalHeight, base.height),
        duration,
        trimStart,
        trimEnd,
        muted: bool(raw.muted, true),
        loop: bool(raw.loop, true),
        exportAudio: bool(raw.exportAudio, true)
      }
    }
    case 'text':
      return {
        ...base,
        type: 'text',
        text: str(raw.text, ''),
        fontFamily: str(raw.fontFamily, 'Segoe UI'),
        fontAsset: typeof raw.fontAsset === 'string' ? raw.fontAsset : undefined,
        fontSize: Math.max(1, num(raw.fontSize, 48)),
        fontWeight: num(raw.fontWeight, 400),
        italic: bool(raw.italic, false),
        color: str(raw.color, '#000000'),
        letterSpacing: num(raw.letterSpacing, 0),
        lineHeight: num(raw.lineHeight, 1.2),
        align: ['left', 'center', 'right', 'start', 'end'].includes(raw.align) ? raw.align : 'start',
        direction: ['auto', 'ltr', 'rtl'].includes(raw.direction) ? raw.direction : 'auto'
      }
    case 'rect':
    case 'ellipse':
      return {
        ...base,
        type: raw.type,
        fill: str(raw.fill, '#cccccc'),
        fillEnabled: bool(raw.fillEnabled, true),
        stroke: str(raw.stroke, '#000000'),
        strokeWidth: Math.max(0, num(raw.strokeWidth, 0)),
        cornerRadius: Math.max(0, num(raw.cornerRadius, 0))
      }
    default:
      return null
  }
}

/** Parse + validate project JSON. Unknown layer types are dropped; missing fields get defaults. */
export function parseProject(json: string): Project {
  let raw: any
  try {
    raw = JSON.parse(json)
  } catch {
    throw new ProjectFormatError('The project file is damaged (invalid JSON).')
  }
  if (!raw || typeof raw !== 'object' || !Array.isArray(raw.layers)) {
    throw new ProjectFormatError('This is not a NORI Carousel project.')
  }
  if (typeof raw.version === 'number' && raw.version > 1) {
    throw new ProjectFormatError('This project was made with a newer version of NORI Carousel.')
  }
  const aspect = raw.aspect in ASPECTS ? raw.aspect : '4:5'
  const bg = raw.background
  const background =
    bg && bg.kind === 'gradient'
      ? { kind: 'gradient' as const, from: str(bg.from, '#ffffff'), to: str(bg.to, '#000000'), angle: num(bg.angle, 0) }
      : { kind: 'solid' as const, color: str(bg?.color, '#ffffff') }
  return {
    version: 1,
    id: str(raw.id, 'p_' + Math.random().toString(36).slice(2)),
    name: str(raw.name, 'Untitled'),
    aspect,
    slideCount: clampSlides(num(raw.slideCount, 3)),
    background,
    layers: raw.layers.map(fixLayer).filter(Boolean) as Layer[],
    fonts: Array.isArray(raw.fonts)
      ? raw.fonts.filter((f: any) => f && typeof f.family === 'string' && typeof f.asset === 'string')
      : [],
    createdAt: str(raw.createdAt, new Date().toISOString()),
    updatedAt: str(raw.updatedAt, new Date().toISOString())
  }
}

/** Every asset file a project references (layers + custom fonts). */
export function referencedAssets(p: Project): string[] {
  const s = new Set<string>()
  for (const l of p.layers) {
    if ((l.type === 'image' || l.type === 'video') && l.asset) s.add(l.asset)
    if (l.type === 'text' && l.fontAsset) s.add(l.fontAsset)
  }
  for (const f of p.fonts) s.add(f.asset)
  return [...s]
}
