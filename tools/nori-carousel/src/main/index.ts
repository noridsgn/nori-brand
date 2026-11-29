import { app, BrowserWindow, dialog, ipcMain, shell, session, Menu } from 'electron'
import { join } from 'path'
import fs from 'fs'
import { registerProjectIpc, cleanupOldWorkDirs } from './project'
import { registerExportIpc } from './export'
import { runSelftestChecks } from './selftest'
import { ffmpegPath } from './export'
import { spawnSync } from 'child_process'

const isSelftest = process.argv.includes('--selftest')
let win: BrowserWindow | null = null
let dirty = false
let forceClose = false

function createWindow() {
  win = new BrowserWindow({
    width: 1600,
    height: 980,
    minWidth: 1100,
    minHeight: 700,
    backgroundColor: '#141416',
    title: 'NORI Carousel',
    show: !isSelftest,
    autoHideMenuBar: true,
    webPreferences: {
      preload: join(__dirname, '../preload/index.js'),
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: false,
      // The app is fully offline and only ever loads its own UI; this lets the
      // renderer read project assets via file:// URLs (images, video seeking, canvas export).
      webSecurity: false,
      backgroundThrottling: false
    }
  })
  Menu.setApplicationMenu(null)

  win.on('close', (e) => {
    if (forceClose || !dirty || isSelftest) return
    const r = dialog.showMessageBoxSync(win!, {
      type: 'question',
      buttons: ['Save', "Don't save", 'Cancel'],
      defaultId: 0,
      cancelId: 2,
      title: 'Unsaved changes',
      message: 'Save changes to your project before closing?'
    })
    if (r === 2) {
      e.preventDefault()
    } else if (r === 0) {
      e.preventDefault()
      win!.webContents.send('app:requestSaveAndClose')
    } else {
      clearRecoveryOnCleanExit()
    }
  })

  const query = isSelftest ? { selftest: '1' } : undefined
  if (process.env['ELECTRON_RENDERER_URL']) {
    const u = new URL(process.env['ELECTRON_RENDERER_URL'])
    if (query) u.searchParams.set('selftest', '1')
    win.loadURL(u.toString())
  } else {
    win.loadFile(join(__dirname, '../renderer/index.html'), { query })
  }
}

function clearRecoveryOnCleanExit() {
  try {
    fs.rmSync(join(app.getPath('userData'), 'recovery.json'), { force: true })
  } catch {
    /* ignore */
  }
}

app.whenReady().then(() => {
  // Allow the Local Font Access API (installed Windows fonts) — nothing else is requested.
  session.defaultSession.setPermissionRequestHandler((_wc, permission, cb) => {
    cb(permission === 'local-fonts' || (permission as string) === 'clipboard-sanitized-write')
  })
  session.defaultSession.setPermissionCheckHandler((_wc, permission) => permission === 'local-fonts')

  registerProjectIpc()
  registerExportIpc(() => win)

  ipcMain.on('app:setDirty', (_e, v: boolean) => {
    dirty = !!v
  })
  ipcMain.on('app:closeNow', () => {
    forceClose = true
    clearRecoveryOnCleanExit()
    win?.close()
  })
  ipcMain.handle('app:openPath', (_e, p: string) => shell.openPath(p))
  ipcMain.handle('app:showError', (_e, title: string, msg: string) => {
    if (win) dialog.showMessageBox(win, { type: 'error', title, message: title, detail: msg })
  })
  ipcMain.handle('app:confirm', async (_e, msg: string, detail: string, buttons: string[]) => {
    if (!win) return 0
    const r = await dialog.showMessageBox(win, { type: 'question', message: msg, detail, buttons, cancelId: buttons.length - 1 })
    return r.response
  })
  ipcMain.handle('selftest:makeVideo', (_e, out: string) => {
    // 4 s moving test pattern with a tone, used only by the export self-test.
    const r = spawnSync(ffmpegPath(), ['-y', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc2=size=1280x720:rate=30:duration=4', '-f', 'lavfi', '-i', 'sine=frequency=440:duration=4', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', out])
    if (r.status !== 0) console.log('makeVideo failed', ffmpegPath(), r.error?.message, String(r.stderr).slice(-500))
    return r.status === 0
  })
  ipcMain.handle('selftest:done', async (_e, result: { folder?: string; error?: string; expectedSlides: number; w: number; h: number }) => {
    const code = await runSelftestChecks(result)
    app.exit(code)
  })

  cleanupOldWorkDirs()
  createWindow()
})

app.on('window-all-closed', () => app.quit())
