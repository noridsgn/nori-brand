// Media cache: downscaled proxies for editing, full-res decode for export,
// one <video> element per video layer, custom font loading.
import { assetUrl } from './api'

export const PROXY_MAX = 2048

type Listener = () => void
const listeners = new Set<Listener>()
export function onMediaChange(fn: Listener) {
  listeners.add(fn)
  return () => {
    listeners.delete(fn)
  }
}
const emit = () => listeners.forEach((f) => f())

interface ProxyEntry {
  bitmap?: ImageBitmap
  promise: Promise<ImageBitmap>
  error?: string
}
const proxies = new Map<string, ProxyEntry>()

async function fetchBlob(url: string): Promise<Blob> {
  const r = await fetch(url)
  if (!r.ok) throw new Error('File not found')
  return r.blob()
}

/** Decode an image at full resolution (EXIF orientation applied). */
export async function decodeFull(workDir: string, asset: string): Promise<ImageBitmap> {
  const blob = await fetchBlob(assetUrl(workDir, asset))
  return createImageBitmap(blob, { imageOrientation: 'from-image', colorSpaceConversion: 'default', premultiplyAlpha: 'default' })
}

/** Natural size + proxy. The proxy (≤2048px) keeps the canvas smooth with many 4K images. */
export function getProxy(workDir: string, asset: string): ProxyEntry {
  const key = workDir + '|' + asset
  let e = proxies.get(key)
  if (e) return e
  const entry: ProxyEntry = {
    promise: (async () => {
      const full = await decodeFull(workDir, asset)
      const k = Math.min(1, PROXY_MAX / Math.max(full.width, full.height))
      if (k >= 1) return full
      const proxy = await createImageBitmap(full, {
        resizeWidth: Math.round(full.width * k),
        resizeHeight: Math.round(full.height * k),
        resizeQuality: 'high'
      })
      ;(proxy as any)._natural = { w: full.width, h: full.height }
      full.close()
      return proxy
    })()
  }
  entry.promise
    .then((b) => {
      entry.bitmap = b
      emit()
    })
    .catch((err) => {
      entry.error = String(err?.message ?? err)
      emit()
    })
  proxies.set(key, entry)
  return entry
}

export function naturalSize(b: ImageBitmap): { w: number; h: number } {
  return (b as any)._natural ?? { w: b.width, h: b.height }
}

export function invalidateAsset(workDir: string, asset: string) {
  proxies.delete(workDir + '|' + asset)
  for (const [k, v] of videos) {
    if (v.dataset.asset === asset) {
      v.src = assetUrl(workDir, asset) + '?r=' + Date.now()
      videos.delete(k)
    }
  }
  emit()
}

// ---------- video ----------
const videos = new Map<string, HTMLVideoElement>()

export function getVideo(layerId: string, workDir: string, asset: string): HTMLVideoElement {
  const key = layerId
  let v = videos.get(key)
  if (v && v.dataset.asset === asset) return v
  v = document.createElement('video')
  v.dataset.asset = asset
  v.preload = 'auto'
  v.playsInline = true
  v.muted = true
  v.src = assetUrl(workDir, asset)
  v.addEventListener('loadeddata', emit)
  v.addEventListener('seeked', emit)
  v.addEventListener('error', emit)
  videos.set(key, v)
  return v
}

export function allVideos() {
  return videos
}

export function dropVideo(layerId: string) {
  const v = videos.get(layerId)
  if (v) {
    v.pause()
    v.removeAttribute('src')
    v.load()
    videos.delete(layerId)
  }
}

export function resetMedia() {
  for (const id of [...videos.keys()]) dropVideo(id)
  for (const p of proxies.values()) p.bitmap?.close()
  proxies.clear()
}

/** Read metadata of a video file (size + duration). */
export function probeVideo(url: string): Promise<{ w: number; h: number; duration: number }> {
  return new Promise((resolve, reject) => {
    const v = document.createElement('video')
    v.preload = 'metadata'
    v.muted = true
    v.onloadedmetadata = () => resolve({ w: v.videoWidth, h: v.videoHeight, duration: v.duration })
    v.onerror = () => reject(new Error('This video could not be read. Use H.264/H.265 MP4 or MOV.'))
    v.src = url
  })
}

export function seekVideo(v: HTMLVideoElement, t: number): Promise<void> {
  return new Promise((resolve) => {
    if (Math.abs(v.currentTime - t) < 0.001 && v.readyState >= 2) return resolve()
    const done = () => {
      v.removeEventListener('seeked', done)
      resolve()
    }
    v.addEventListener('seeked', done)
    v.currentTime = t
    setTimeout(done, 3000)
  })
}

/** N thumbnails across [0, duration] for the trim strip. */
export async function videoThumbs(url: string, duration: number, n: number, h = 48): Promise<string[]> {
  const v = document.createElement('video')
  v.muted = true
  v.preload = 'auto'
  v.src = url
  await new Promise<void>((res, rej) => {
    v.onloadeddata = () => res()
    v.onerror = () => rej(new Error('video error'))
  })
  const w = Math.round((v.videoWidth / v.videoHeight) * h)
  const c = document.createElement('canvas')
  c.width = w
  c.height = h
  const ctx = c.getContext('2d')!
  const out: string[] = []
  for (let i = 0; i < n; i++) {
    await seekVideo(v, Math.min(duration - 0.05, (duration * (i + 0.5)) / n))
    ctx.drawImage(v, 0, 0, w, h)
    out.push(c.toDataURL('image/jpeg', 0.7))
  }
  v.removeAttribute('src')
  v.load()
  return out
}

// ---------- fonts ----------
const loadedFonts = new Set<string>()

export async function loadCustomFont(workDir: string, family: string, asset: string): Promise<boolean> {
  const key = family + '|' + asset
  if (loadedFonts.has(key)) return true
  try {
    const buf = await (await fetchBlob(assetUrl(workDir, asset))).arrayBuffer()
    const ff = new FontFace(family, buf)
    await ff.load()
    document.fonts.add(ff)
    loadedFonts.add(key)
    emit()
    return true
  } catch {
    return false
  }
}

/** Family name stored inside a font file (name table id 1/16), falling back to the file name. */
export async function fontFamilyFromFile(workDir: string, asset: string): Promise<string> {
  try {
    const buf = new DataView(await (await fetchBlob(assetUrl(workDir, asset))).arrayBuffer())
    const numTables = buf.getUint16(4)
    for (let i = 0; i < numTables; i++) {
      const o = 12 + i * 16
      const tag = String.fromCharCode(buf.getUint8(o), buf.getUint8(o + 1), buf.getUint8(o + 2), buf.getUint8(o + 3))
      if (tag !== 'name') continue
      const tOff = buf.getUint32(o + 8)
      const count = buf.getUint16(tOff + 2)
      const strOff = tOff + buf.getUint16(tOff + 4)
      let best = ''
      for (let j = 0; j < count; j++) {
        const r = tOff + 6 + j * 12
        const platform = buf.getUint16(r)
        const nameId = buf.getUint16(r + 6)
        const len = buf.getUint16(r + 8)
        const off = buf.getUint16(r + 10)
        if (nameId !== 1 && nameId !== 16) continue
        let s = ''
        if (platform === 3 || platform === 0) {
          for (let k = 0; k < len; k += 2) s += String.fromCharCode(buf.getUint16(strOff + off + k))
        } else {
          for (let k = 0; k < len; k++) s += String.fromCharCode(buf.getUint8(strOff + off + k))
        }
        if (s && (nameId === 16 || !best)) best = s
      }
      if (best) return best
    }
  } catch {
    /* fall through */
  }
  return asset.replace(/\.(ttf|otf)$/i, '')
}

let systemFonts: string[] | null = null
const FALLBACK_FONTS = ['Segoe UI', 'Arial', 'Tahoma', 'Times New Roman', 'Calibri', 'Cambria', 'Georgia', 'Verdana', 'Trebuchet MS', 'Courier New', 'Sakkal Majalla', 'Traditional Arabic', 'Simplified Arabic', 'Arabic Typesetting', 'Segoe UI Black', 'Impact']

export async function listSystemFonts(): Promise<string[]> {
  if (systemFonts) return systemFonts
  try {
    if (window.queryLocalFonts) {
      const fonts = await window.queryLocalFonts()
      const fams = [...new Set(fonts.map((f) => f.family))].sort((a, b) => a.localeCompare(b))
      if (fams.length) return (systemFonts = fams)
    }
  } catch {
    /* permission or API missing */
  }
  return (systemFonts = FALLBACK_FONTS.filter((f) => document.fonts.check(`16px "${f}"`)).sort())
}

export function isFontAvailable(family: string): boolean {
  try {
    if (systemFonts?.includes(family)) return true
    for (const f of document.fonts) if (f.family.replace(/"/g, '') === family && f.status === 'loaded') return true
    // Heuristic: compare widths against two generic fallbacks.
    const c = new OffscreenCanvas(10, 10).getContext('2d')!
    const sample = 'abcdefghijklmnopqrstuvwxyz0123456789 مرحبا'
    let differs = false
    for (const generic of ['monospace', 'serif']) {
      c.font = `40px ${generic}`
      const a = c.measureText(sample).width
      c.font = `40px "${family}", ${generic}`
      const b = c.measureText(sample).width
      if (Math.abs(a - b) > 0.5) differs = true
    }
    return differs
  } catch {
    return true
  }
}
