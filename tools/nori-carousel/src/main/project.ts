// Project files, assets, autosave and crash recovery (main process).
import { app, dialog, ipcMain, BrowserWindow } from 'electron'
import fs from 'fs'
import path from 'path'
import { ZipArchive } from 'archiver'
import extract from 'extract-zip'
import { parseProject, serializeProject, referencedAssets, PROJECT_JSON, ASSETS_DIR } from '../shared/serialize'
import type { Project } from '../shared/model'
import { friendlyFsError } from './errors'

const IMAGE_EXT = ['.jpg', '.jpeg', '.png', '.webp']
const VIDEO_EXT = ['.mp4', '.mov']
const FONT_EXT = ['.ttf', '.otf']

const workRoot = () => path.join(app.getPath('userData'), 'work')
const recoveryFile = () => path.join(app.getPath('userData'), 'recovery.json')

export function newWorkDir(): string {
  const d = path.join(workRoot(), `w_${Date.now().toString(36)}_${Math.random().toString(36).slice(2, 6)}`)
  fs.mkdirSync(path.join(d, ASSETS_DIR), { recursive: true })
  return d
}

/** Remove work dirs older than 14 days that are not the recovery target. */
export function cleanupOldWorkDirs() {
  try {
    let keep = ''
    if (fs.existsSync(recoveryFile())) keep = JSON.parse(fs.readFileSync(recoveryFile(), 'utf8')).workDir ?? ''
    if (!fs.existsSync(workRoot())) return
    for (const d of fs.readdirSync(workRoot())) {
      const full = path.join(workRoot(), d)
      if (full === keep) continue
      const age = Date.now() - fs.statSync(full).mtimeMs
      if (age > 14 * 86400e3) fs.rmSync(full, { recursive: true, force: true })
    }
  } catch {
    /* best effort */
  }
}

function kindOf(p: string): 'image' | 'video' | 'font' | null {
  const e = path.extname(p).toLowerCase()
  if (IMAGE_EXT.includes(e)) return 'image'
  if (VIDEO_EXT.includes(e)) return 'video'
  if (FONT_EXT.includes(e)) return 'font'
  return null
}

function safeAssetName(dir: string, src: string): string {
  const ext = path.extname(src).toLowerCase()
  const base = path.basename(src, path.extname(src)).replace(/[^\w؀-ۿ-]+/g, '_').slice(0, 40) || 'asset'
  let name = base + ext
  let i = 2
  while (fs.existsSync(path.join(dir, name))) name = `${base}_${i++}${ext}`
  return name
}

async function zipProject(project: Project, workDir: string, outFile: string) {
  const tmp = outFile + '.saving'
  await new Promise<void>((resolve, reject) => {
    const out = fs.createWriteStream(tmp)
    const zip = new ZipArchive({ zlib: { level: 6 } })
    out.on('close', () => resolve())
    out.on('error', reject)
    zip.on('error', reject)
    zip.on('warning', reject)
    zip.pipe(out)
    zip.append(serializeProject(project), { name: PROJECT_JSON })
    for (const a of referencedAssets(project)) {
      const src = path.join(workDir, ASSETS_DIR, a)
      if (!fs.existsSync(src)) continue
      const isMedia = kindOf(a) !== 'font'
      zip.file(src, { name: `${ASSETS_DIR}/${a}`, store: isMedia } as any) // media is already compressed
    }
    zip.finalize()
  })
  fs.renameSync(tmp, outFile) // atomic-ish replace: never leaves a half-written project
}

export function registerProjectIpc() {
  const win = () => BrowserWindow.getAllWindows()[0]

  ipcMain.handle('project:newWorkDir', () => newWorkDir())

  ipcMain.handle('dialog:pickMedia', async (_e, kinds: ('image' | 'video' | 'font')[]) => {
    const exts: string[] = []
    if (kinds.includes('image')) exts.push('jpg', 'jpeg', 'png', 'webp')
    if (kinds.includes('video')) exts.push('mp4', 'mov')
    if (kinds.includes('font')) exts.push('ttf', 'otf')
    const r = await dialog.showOpenDialog(win(), {
      properties: ['openFile', 'multiSelections'],
      filters: [{ name: 'Supported files', extensions: exts }]
    })
    return r.canceled ? [] : r.filePaths
  })

  /** Copy files into the project's assets folder. Returns one entry per input. */
  ipcMain.handle('asset:import', async (_e, workDir: string, paths: string[]) => {
    const dir = path.join(workDir, ASSETS_DIR)
    fs.mkdirSync(dir, { recursive: true })
    const results: { src: string; asset?: string; kind?: string; error?: string }[] = []
    for (const src of paths) {
      const kind = kindOf(src)
      if (!kind) {
        results.push({ src, error: `Unsupported file type "${path.extname(src) || path.basename(src)}". Use JPG, PNG, WEBP, MP4, MOV, TTF or OTF.` })
        continue
      }
      try {
        const name = safeAssetName(dir, src)
        await fs.promises.copyFile(src, path.join(dir, name))
        results.push({ src, asset: name, kind })
      } catch (err) {
        results.push({ src, error: friendlyFsError(err) })
      }
    }
    return results
  })

  /** Copy an asset from the assets dir under a new name (used when duplicating is not enough). */
  ipcMain.handle('asset:exists', (_e, workDir: string, asset: string) => fs.existsSync(path.join(workDir, ASSETS_DIR, asset)))

  /** Replace a missing asset by a user-picked file, keeping the same asset name. */
  ipcMain.handle('asset:relink', async (_e, workDir: string, asset: string) => {
    const r = await dialog.showOpenDialog(win(), { properties: ['openFile'], title: `Locate ${asset}` })
    if (r.canceled || !r.filePaths[0]) return false
    try {
      await fs.promises.copyFile(r.filePaths[0], path.join(workDir, ASSETS_DIR, asset))
      return true
    } catch (err) {
      throw new Error(friendlyFsError(err))
    }
  })

  ipcMain.handle('project:save', async (_e, project: Project, workDir: string, filePath: string | null, saveAs: boolean) => {
    let target = filePath
    if (!target || saveAs) {
      const r = await dialog.showSaveDialog(win(), {
        title: 'Save project',
        defaultPath: path.join(app.getPath('documents'), `${project.name || 'Untitled'}.nori`),
        filters: [{ name: 'NORI Carousel project', extensions: ['nori'] }]
      })
      if (r.canceled || !r.filePath) return null
      target = r.filePath
    }
    try {
      await zipProject(project, workDir, target)
      return target
    } catch (err) {
      try {
        fs.rmSync(target + '.saving', { force: true })
      } catch {
        /* ignore */
      }
      throw new Error(friendlyFsError(err))
    }
  })

  ipcMain.handle('project:open', async (_e, filePath?: string) => {
    let file = filePath
    if (!file) {
      const r = await dialog.showOpenDialog(win(), {
        properties: ['openFile'],
        filters: [{ name: 'NORI Carousel project', extensions: ['nori'] }]
      })
      if (r.canceled || !r.filePaths[0]) return null
      file = r.filePaths[0]
    }
    const workDir = newWorkDir()
    try {
      await extract(file, { dir: workDir })
    } catch {
      throw new Error('Could not read this file. It may be damaged or not a .nori project.')
    }
    const jsonPath = path.join(workDir, PROJECT_JSON)
    if (!fs.existsSync(jsonPath)) throw new Error('This file does not contain a NORI Carousel project.')
    const project = parseProject(fs.readFileSync(jsonPath, 'utf8'))
    const missing = referencedAssets(project).filter((a) => !fs.existsSync(path.join(workDir, ASSETS_DIR, a)))
    return { project, workDir, filePath: file, missing }
  })

  ipcMain.handle('project:autosave', async (_e, project: Project, workDir: string, filePath: string | null) => {
    try {
      await fs.promises.writeFile(path.join(workDir, PROJECT_JSON), serializeProject(project))
      await fs.promises.writeFile(recoveryFile(), JSON.stringify({ workDir, filePath, savedAt: new Date().toISOString(), name: project.name }))
      return true
    } catch {
      return false
    }
  })

  ipcMain.handle('project:checkRecovery', () => {
    try {
      if (!fs.existsSync(recoveryFile())) return null
      const r = JSON.parse(fs.readFileSync(recoveryFile(), 'utf8'))
      const jsonPath = path.join(r.workDir, PROJECT_JSON)
      if (!fs.existsSync(jsonPath)) return null
      const project = parseProject(fs.readFileSync(jsonPath, 'utf8'))
      return { project, workDir: r.workDir, filePath: r.filePath ?? null, savedAt: r.savedAt }
    } catch {
      return null
    }
  })

  ipcMain.handle('project:clearRecovery', () => {
    fs.rmSync(recoveryFile(), { force: true })
  })
}
