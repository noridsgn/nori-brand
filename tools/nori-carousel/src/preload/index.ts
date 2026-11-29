import { contextBridge, ipcRenderer, webUtils } from 'electron'

const api = {
  newWorkDir: (): Promise<string> => ipcRenderer.invoke('project:newWorkDir'),
  pickMedia: (kinds: ('image' | 'video' | 'font')[]): Promise<string[]> => ipcRenderer.invoke('dialog:pickMedia', kinds),
  importAssets: (workDir: string, paths: string[]) => ipcRenderer.invoke('asset:import', workDir, paths),
  assetExists: (workDir: string, asset: string): Promise<boolean> => ipcRenderer.invoke('asset:exists', workDir, asset),
  relinkAsset: (workDir: string, asset: string): Promise<boolean> => ipcRenderer.invoke('asset:relink', workDir, asset),
  saveProject: (project: unknown, workDir: string, filePath: string | null, saveAs: boolean): Promise<string | null> =>
    ipcRenderer.invoke('project:save', project, workDir, filePath, saveAs),
  openProject: (filePath?: string) => ipcRenderer.invoke('project:open', filePath),
  autosave: (project: unknown, workDir: string, filePath: string | null) => ipcRenderer.invoke('project:autosave', project, workDir, filePath),
  checkRecovery: () => ipcRenderer.invoke('project:checkRecovery'),
  clearRecovery: () => ipcRenderer.invoke('project:clearRecovery'),

  exportBegin: (name: string): Promise<{ folder: string; tmp: string }> => ipcRenderer.invoke('export:begin', name),
  exportWriteFile: (dir: string, name: string, data: ArrayBuffer): Promise<string> => ipcRenderer.invoke('export:writeFile', dir, name, data),
  exportProbeAudio: (file: string): Promise<boolean> => ipcRenderer.invoke('export:probeAudio', file),
  exportVideoSlide: (job: unknown, slide: number, tmp: string): Promise<string> => ipcRenderer.invoke('export:videoSlide', job, slide, tmp),
  exportCancel: () => ipcRenderer.invoke('export:cancel'),
  exportFinish: (folder: string, tmp: string, ok: boolean, open: boolean) => ipcRenderer.invoke('export:finish', folder, tmp, ok, open),
  onExportProgress: (cb: (p: { slide: number; fraction: number }) => void) => {
    const h = (_e: unknown, p: { slide: number; fraction: number }) => cb(p)
    ipcRenderer.on('export:progress', h)
    return () => ipcRenderer.removeListener('export:progress', h)
  },

  setDirty: (v: boolean) => ipcRenderer.send('app:setDirty', v),
  closeNow: () => ipcRenderer.send('app:closeNow'),
  onRequestSaveAndClose: (cb: () => void) => {
    ipcRenderer.on('app:requestSaveAndClose', cb)
  },
  openPath: (p: string) => ipcRenderer.invoke('app:openPath', p),
  showError: (title: string, msg: string) => ipcRenderer.invoke('app:showError', title, msg),
  confirm: (msg: string, detail: string, buttons: string[]): Promise<number> => ipcRenderer.invoke('app:confirm', msg, detail, buttons),
  selftestMakeVideo: (out: string): Promise<boolean> => ipcRenderer.invoke('selftest:makeVideo', out),
  selftestDone: (r: unknown) => ipcRenderer.invoke('selftest:done', r),
  pathForFile: (f: File): string => webUtils.getPathForFile(f)
}

contextBridge.exposeInMainWorld('nori', api)
export type NoriApi = typeof api
