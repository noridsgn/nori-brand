// Snapshot undo/redo stack. Project objects are treated as immutable, so storing
// references is cheap (unchanged layers are shared between snapshots).

export class History<T> {
  private past: T[] = []
  private future: T[] = []
  constructor(public readonly limit = 200) {}

  push(prev: T) {
    this.past.push(prev)
    if (this.past.length > this.limit) this.past.shift()
    this.future = []
  }
  undo(current: T): T | undefined {
    const prev = this.past.pop()
    if (prev === undefined) return undefined
    this.future.push(current)
    return prev
  }
  redo(current: T): T | undefined {
    const next = this.future.pop()
    if (next === undefined) return undefined
    this.past.push(current)
    return next
  }
  clear() {
    this.past = []
    this.future = []
  }
  get canUndo() {
    return this.past.length > 0
  }
  get canRedo() {
    return this.future.length > 0
  }
  get size() {
    return this.past.length
  }
}
