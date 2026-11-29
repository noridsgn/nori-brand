export function friendlyFsError(err: unknown): string {
  const e = err as NodeJS.ErrnoException
  switch (e?.code) {
    case 'ENOSPC':
      return 'The disk is full. Free some space and try again.'
    case 'EACCES':
    case 'EPERM':
      return 'Windows denied access to the file or folder. Check that it is not read-only or open in another app.'
    case 'ENOENT':
      return 'A file or folder could not be found.'
    case 'EBUSY':
      return 'The file is in use by another program.'
    default:
      return e?.message || String(err)
  }
}
