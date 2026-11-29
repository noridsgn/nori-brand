// One text renderer for editor AND export, so Arabic looks identical in both.
// Uses Chromium's canvas text stack (HarfBuzz shaping, bidi). Letter spacing uses
// ctx.letterSpacing so glyphs are still shaped as whole runs (Arabic joining kept).
import type { TextLayer } from '../../shared/model'

const ARABIC = /[֐-ࣿיִ-﷿ﹰ-﻿]/
const STRONG_LTR = /[A-Za-zÀ-ɏͰ-ϿЀ-ӿ]/

export function detectDirection(text: string): 'ltr' | 'rtl' {
  for (const ch of text) {
    if (ARABIC.test(ch)) return 'rtl'
    if (STRONG_LTR.test(ch)) return 'ltr'
  }
  return 'ltr'
}

export function fontString(l: Pick<TextLayer, 'italic' | 'fontWeight' | 'fontSize' | 'fontFamily'>): string {
  return `${l.italic ? 'italic ' : ''}${l.fontWeight} ${l.fontSize}px "${l.fontFamily}", "Segoe UI", "Arial", sans-serif`
}

type Ctx = CanvasRenderingContext2D | OffscreenCanvasRenderingContext2D

let measureCtx: Ctx | null = null
function mctx(): Ctx {
  if (!measureCtx) measureCtx = new OffscreenCanvas(8, 8).getContext('2d')!
  return measureCtx
}

function applyFont(ctx: Ctx, l: TextLayer, dir: 'ltr' | 'rtl') {
  ctx.font = fontString(l)
  ;(ctx as any).letterSpacing = `${l.letterSpacing}px`
  ctx.direction = dir
  ctx.fontKerning = 'normal'
}

export interface TextLayout {
  lines: string[]
  dir: 'ltr' | 'rtl'
  lineHeightPx: number
  ascent: number
  descent: number
  height: number
}

/** Word-wrap to layer.width. Explicit newlines are kept. */
export function layoutText(l: TextLayer): TextLayout {
  const dir = l.direction === 'auto' ? detectDirection(l.text) : l.direction
  const ctx = mctx()
  applyFont(ctx, l, dir)
  const maxW = Math.max(1, l.width)
  const lines: string[] = []
  for (const para of l.text.split('\n')) {
    const words = para.split(/(\s+)/)
    let line = ''
    for (const w of words) {
      const test = line + w
      if (line && ctx.measureText(test.trimEnd()).width > maxW) {
        lines.push(line.trimEnd())
        line = w.trimStart()
        // Very long single word: hard-break by characters.
        while (line && ctx.measureText(line).width > maxW && line.length > 1) {
          let i = line.length - 1
          while (i > 1 && ctx.measureText(line.slice(0, i)).width > maxW) i--
          lines.push(line.slice(0, i))
          line = line.slice(i)
        }
      } else line = test
    }
    lines.push(line.trimEnd())
  }
  const m = ctx.measureText('Hgجـ')
  const ascent = m.fontBoundingBoxAscent ?? l.fontSize * 0.9
  const descent = m.fontBoundingBoxDescent ?? l.fontSize * 0.25
  const lineHeightPx = l.fontSize * l.lineHeight
  return { lines, dir, lineHeightPx, ascent, descent, height: Math.max(lineHeightPx, lines.length * lineHeightPx) }
}

export function measureTextHeight(l: TextLayer): number {
  return Math.ceil(layoutText(l).height)
}

/** Draw a text layer into ctx at its local origin (0,0) .. (width,height). */
export function drawText(ctx: Ctx, l: TextLayer) {
  const lay = layoutText(l)
  ctx.save()
  applyFont(ctx, l, lay.dir)
  ctx.fillStyle = l.color
  ctx.textBaseline = 'alphabetic'
  let align = l.align
  if (align === 'start') align = lay.dir === 'rtl' ? 'right' : 'left'
  if (align === 'end') align = lay.dir === 'rtl' ? 'left' : 'right'
  ctx.textAlign = align as CanvasTextAlign
  const x = align === 'left' ? 0 : align === 'right' ? l.width : l.width / 2
  // letterSpacing adds trailing space after the last glyph; compensate so alignment is visual.
  const ls = l.letterSpacing
  const xAdj = align === 'right' ? (lay.dir === 'ltr' ? ls : 0) : align === 'center' ? (lay.dir === 'ltr' ? ls / 2 : -ls / 2) : lay.dir === 'rtl' ? -ls : 0
  const pad = (lay.lineHeightPx - (lay.ascent + lay.descent)) / 2
  lay.lines.forEach((line, i) => {
    ctx.fillText(line, x + xAdj, i * lay.lineHeightPx + pad + lay.ascent)
  })
  ctx.restore()
}

/** Render a text layer to its own canvas at a given pixel scale (for the editor). */
export function textToCanvas(l: TextLayer, scale: number): HTMLCanvasElement {
  const c = document.createElement('canvas')
  const h = Math.max(1, l.height)
  const padX = Math.ceil(l.fontSize) // room for italic overhang / glyphs slightly outside the box
  c.width = Math.max(1, Math.ceil((l.width + padX * 2) * scale))
  c.height = Math.max(1, Math.ceil((h + padX * 2) * scale))
  const ctx = c.getContext('2d')!
  ctx.scale(scale, scale)
  ctx.translate(padX, padX)
  drawText(ctx, l)
  ;(c as any)._pad = padX
  return c
}
