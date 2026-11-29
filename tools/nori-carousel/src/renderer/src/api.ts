import type { NoriApi } from '../../preload'

declare global {
  interface Window {
    nori: NoriApi
    queryLocalFonts?: () => Promise<{ family: string; fullName: string; style: string; postscriptName: string }[]>
  }
}

export const api = window.nori

export function fileUrl(absPath: string): string {
  const norm = absPath.replace(/\\/g, '/')
  return 'file:///' + norm.split('/').map(encodeURIComponent).join('/').replace(/^([A-Za-z])%3A/, '$1:')
}

export function assetPath(workDir: string, asset: string): string {
  return `${workDir}\\assets\\${asset}`
}

export function assetUrl(workDir: string, asset: string): string {
  return fileUrl(assetPath(workDir, asset))
}
