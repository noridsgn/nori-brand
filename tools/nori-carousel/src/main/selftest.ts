// Automated export check: run with `npm run test:export`.
// The renderer exports a built-in test project through the real export pipeline,
// then this verifies exact slide sizes and that pixels continue across every seam.
import { nativeImage } from 'electron'
import fs from 'fs'
import path from 'path'
import { spawnSync } from 'child_process'
import { ffmpegPath } from './export'

interface Result {
  folder?: string
  error?: string
  expectedSlides: number
  w: number
  h: number
}

function log(...a: unknown[]) {
  process.stdout.write(a.join(' ') + '\n')
}

function decode(file: string) {
  const img = nativeImage.createFromPath(file)
  const { width, height } = img.getSize()
  return { width, height, px: img.toBitmap() } // BGRA
}

function decodeVideoFrame(file: string, t: number, w: number, h: number): Buffer {
  const r = spawnSync(ffmpegPath(), ['-v', 'error', '-ss', String(t), '-i', file, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-'], {
    maxBuffer: w * h * 4 + 1024
  })
  return r.stdout
}

/** Mean abs difference between column a of img A and column b of img B (BGR channels). */
function colDiff(A: Buffer, B: Buffer, w: number, h: number, ca: number, cb: number) {
  let sum = 0
  for (let y = 0; y < h; y++) {
    for (let c = 0; c < 3; c++) sum += Math.abs(A[(y * w + ca) * 4 + c] - B[(y * w + cb) * 4 + c])
  }
  return sum / (h * 3)
}

export async function runSelftestChecks(r: Result): Promise<number> {
  if (r.error) {
    log('SELFTEST FAIL: export error:', r.error)
    return 1
  }
  const folder = r.folder!
  let failures = 0
  const files = fs.readdirSync(folder).sort()
  log('Exported files:', files.join(', '))
  if (files.length !== r.expectedSlides) {
    log(`FAIL: expected ${r.expectedSlides} files, got ${files.length}`)
    failures++
  }
  const expectedNames = Array.from({ length: r.expectedSlides }, (_, i) => String(i + 1).padStart(2, '0'))
  expectedNames.forEach((n, i) => {
    if (!files[i]?.startsWith(n + '.')) {
      log(`FAIL: file ${i} should be named ${n}.*, got ${files[i]}`)
      failures++
    }
  })

  const frames: Buffer[] = []
  for (const f of files) {
    const full = path.join(folder, f)
    if (f.endsWith('.mp4')) {
      const probe = spawnSync(ffmpegPath(), ['-hide_banner', '-i', full], { encoding: 'utf8' })
      const m = /Video: h264.*?yuv420p.*?, (\d+)x(\d+)/.exec(probe.stderr)
      const fps = /, 30 fps/.test(probe.stderr)
      const aac = /Audio: aac/.test(probe.stderr)
      if (!m || +m[1] !== r.w || +m[2] !== r.h || !fps || !aac) {
        log(`FAIL: ${f} should be h264 yuv420p ${r.w}x${r.h} 30fps + aac`)
        log(probe.stderr.split('\n').filter((l) => /Stream/.test(l)).join('\n'))
        failures++
      } else log(`ok   ${f}: h264 yuv420p ${m[1]}x${m[2]} 30fps aac`)
      frames.push(decodeVideoFrame(full, 0.5, r.w, r.h))
    } else {
      const d = decode(full)
      if (d.width !== r.w || d.height !== r.h) {
        log(`FAIL: ${f} is ${d.width}x${d.height}, expected ${r.w}x${r.h}`)
        failures++
      } else log(`ok   ${f}: ${d.width}x${d.height}`)
      frames.push(d.px)
    }
  }

  // Seam continuity: the jump across a seam must look like a normal neighbouring-column step.
  for (let i = 0; i + 1 < frames.length; i++) {
    const A = frames[i]
    const B = frames[i + 1]
    if (A.length < r.w * r.h * 4 || B.length < r.w * r.h * 4) continue
    const seam = colDiff(A, B, r.w, r.h, r.w - 1, 0)
    const insideA = colDiff(A, A, r.w, r.h, r.w - 2, r.w - 1)
    const insideB = colDiff(B, B, r.w, r.h, 0, 1)
    const isVideo = files[i].endsWith('.mp4') || files[i + 1].endsWith('.mp4')
    const limit = Math.max(insideA, insideB) * 3 + (isVideo ? 6 : 2)
    const ok = seam <= limit
    log(`${ok ? 'ok  ' : 'FAIL'} seam ${i + 1}|${i + 2}: diff ${seam.toFixed(2)} (neighbours ${insideA.toFixed(2)} / ${insideB.toFixed(2)}, limit ${limit.toFixed(2)})`)
    if (!ok) failures++
  }

  log(failures ? `SELFTEST FAILED (${failures})` : 'SELFTEST PASSED')
  try {
    if (!process.env.NORI_KEEP) fs.rmSync(folder, { recursive: true, force: true })
    else log("kept", folder)
  } catch {
    /* ignore */
  }
  return failures ? 1 : 0
}
