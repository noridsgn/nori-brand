// Export: output folder, writing slide files, ffmpeg video slides (main process).
import { app, ipcMain, shell, BrowserWindow } from 'electron'
import { spawn, ChildProcess } from 'child_process'
import fs from 'fs'
import path from 'path'
import { exportFolderName, uniqueName } from '../shared/naming'
import { buildVideoSlideArgs, buildLoopClipArgs, needsLoopClip, VideoSlideJob, VideoStep } from '../shared/videoJob'
import { friendlyFsError } from './errors'

let resolvedFfmpeg: string | null = null
export function ffmpegPath(): string {
  if (resolvedFfmpeg) return resolvedFfmpeg
  // eslint-disable-next-line @typescript-eslint/no-require-imports
  const p: string = (require('ffmpeg-static') as string).replace('app.asar', 'app.asar.unpacked')
  resolvedFfmpeg = p
  // Windows can't start a program whose path is longer than ~260 chars. If the app
  // lives in a deep folder, run a copy from a short location instead.
  if (p.length > 200) {
    try {
      const dir = path.join(app.getPath('userData'), 'bin')
      const short = path.join(dir, 'ffmpeg.exe')
      const size = fs.statSync(p).size
      if (!fs.existsSync(short) || fs.statSync(short).size !== size) {
        fs.mkdirSync(dir, { recursive: true })
        fs.copyFileSync(p, short)
      }
      resolvedFfmpeg = short
    } catch {
      /* fall back to the long path */
    }
  }
  return resolvedFfmpeg
}

let current: ChildProcess | null = null
let cancelled = false

function runFfmpeg(args: string[], duration: number, onProgress?: (f: number) => void): Promise<void> {
  return new Promise((resolve, reject) => {
    if (cancelled) return reject(new Error('CANCELLED'))
    const proc = spawn(ffmpegPath(), args, { windowsHide: true })
    current = proc
    let stderr = ''
    let buf = ''
    proc.stdout.on('data', (d: Buffer) => {
      buf += d.toString()
      const lines = buf.split(/\r?\n/)
      buf = lines.pop() ?? ''
      for (const line of lines) {
        const m = /^out_time_(?:us|ms)=(\d+)/.exec(line)
        if (m && duration > 0 && onProgress) onProgress(Math.min(1, Number(m[1]) / 1e6 / duration))
      }
    })
    proc.stderr.on('data', (d: Buffer) => {
      stderr = (stderr + d.toString()).slice(-6000)
    })
    proc.on('error', (e) => reject(e))
    proc.on('close', (code) => {
      current = null
      if (cancelled) return reject(new Error('CANCELLED'))
      if (code === 0) return resolve()
      if (/No space left on device/i.test(stderr)) return reject(new Error('The disk is full. Free some space and try again.'))
      reject(new Error(`ffmpeg failed (code ${code}).\n${stderr.split('\n').slice(-12).join('\n')}`))
    })
  })
}

function probeHasAudio(file: string): Promise<boolean> {
  return new Promise((resolve) => {
    const proc = spawn(ffmpegPath(), ['-hide_banner', '-i', file], { windowsHide: true })
    let err = ''
    proc.stderr.on('data', (d) => (err += d.toString()))
    proc.on('close', () => resolve(/Stream #\d+:\d+.*: Audio:/.test(err)))
    proc.on('error', () => resolve(false))
  })
}

export function registerExportIpc(getWin: () => BrowserWindow | null) {
  ipcMain.handle('export:begin', (_e, projectName: string) => {
    cancelled = false
    const root = path.join(app.getPath('pictures'), 'NORI Carousel')
    try {
      fs.mkdirSync(root, { recursive: true })
      const name = uniqueName(exportFolderName(projectName, new Date()), (n) => fs.existsSync(path.join(root, n)))
      const folder = path.join(root, name)
      fs.mkdirSync(folder, { recursive: true })
      const tmp = fs.mkdtempSync(path.join(app.getPath('temp'), 'nori-export-'))
      return { folder, tmp }
    } catch (err) {
      throw new Error(friendlyFsError(err))
    }
  })

  ipcMain.handle('export:writeFile', async (_e, dir: string, name: string, data: ArrayBuffer) => {
    if (cancelled) throw new Error('CANCELLED')
    try {
      await fs.promises.writeFile(path.join(dir, name), Buffer.from(data))
      return path.join(dir, name)
    } catch (err) {
      throw new Error(friendlyFsError(err))
    }
  })

  ipcMain.handle('export:probeAudio', (_e, file: string) => probeHasAudio(file))

  ipcMain.handle('export:videoSlide', async (_e, job: VideoSlideJob, slideIndex: number, tmp: string) => {
    const win = getWin()
    const send = (f: number) => win?.webContents.send('export:progress', { slide: slideIndex, fraction: f })
    // Pre-render trimmed clips for looping videos (once per source+trim, cached in tmp).
    const steps = [...job.steps]
    for (let i = 0; i < steps.length; i++) {
      const s = steps[i]
      if (s.kind !== 'video' || !needsLoopClip(s, job.duration)) continue
      const key = Buffer.from(`${s.path}|${s.trimStart}|${s.trimEnd}|${s.exportAudio && s.hasAudio}`).toString('base64url').slice(-40)
      const clip = path.join(tmp, `loop_${key}.mp4`)
      if (!fs.existsSync(clip)) {
        await runFfmpeg(buildLoopClipArgs(s.path, s.trimStart, s.trimEnd, clip, s.exportAudio && s.hasAudio), 0)
      }
      steps[i] = { ...(s as VideoStep), path: clip, pretrimmed: true }
    }
    await runFfmpeg(buildVideoSlideArgs({ ...job, steps }), job.duration, send)
    send(1)
    return job.outPath
  })

  ipcMain.handle('export:cancel', () => {
    cancelled = true
    try {
      current?.kill('SIGKILL')
    } catch {
      /* ignore */
    }
  })

  ipcMain.handle('export:finish', async (_e, folder: string, tmp: string, ok: boolean, open: boolean) => {
    try {
      fs.rmSync(tmp, { recursive: true, force: true })
    } catch {
      /* ignore */
    }
    if (!ok) {
      // Cancelled or failed: don't leave a half-finished carousel behind.
      try {
        fs.rmSync(folder, { recursive: true, force: true })
      } catch {
        /* ignore */
      }
      return
    }
    if (open) await shell.openPath(folder)
  })
}
