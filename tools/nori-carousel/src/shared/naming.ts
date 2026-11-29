// Export naming helpers. Pure, unit-tested.

const RESERVED = /^(con|prn|aux|nul|com\d|lpt\d)$/i

/** Make a string safe as a Windows file/folder name. */
export function sanitizeFileName(name: string): string {
  let s = (name || '').replace(/[<>:"/\\|?*\u0000-\u001f]/g, '_').trim()
  s = s.replace(/[. ]+$/g, '') // Windows forbids trailing dots/spaces
  if (!s) s = 'Untitled'
  if (RESERVED.test(s)) s = '_' + s
  return s.slice(0, 120)
}

export function ymd(d: Date): string {
  const p = (n: number) => String(n).padStart(2, '0')
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`
}

/** "<project-name>_<YYYY-MM-DD>" */
export function exportFolderName(projectName: string, date: Date): string {
  return `${sanitizeFileName(projectName)}_${ymd(date)}`
}

/** 01, 02, … (pads to at least 2 digits). */
export function slideNumber(index0: number, total: number): string {
  const width = Math.max(2, String(total).length)
  return String(index0 + 1).padStart(width, '0')
}

export function slideFileName(index0: number, total: number, ext: 'jpg' | 'png' | 'mp4'): string {
  return `${slideNumber(index0, total)}.${ext}`
}

/** If a folder exists, pick "<name> (2)", "<name> (3)", … */
export function uniqueName(base: string, exists: (n: string) => boolean): string {
  if (!exists(base)) return base
  for (let i = 2; i < 1000; i++) {
    const n = `${base} (${i})`
    if (!exists(n)) return n
  }
  return `${base} (${Date.now()})`
}
