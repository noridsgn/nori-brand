// Small UI primitives.
import { ReactNode, useEffect, useState } from 'react'

export function NumberField(props: {
  label: string
  value: number
  onChange: (v: number) => void
  step?: number
  min?: number
  max?: number
  suffix?: string
  decimals?: number
  mergeKey?: string
}) {
  const { label, value, onChange, step = 1, min = -1e9, max = 1e9, suffix, decimals = 0 } = props
  const fmt = (v: number) => (Number.isFinite(v) ? (Math.round(v * 10 ** decimals) / 10 ** decimals).toString() : '')
  const [text, setText] = useState(fmt(value))
  const [focus, setFocus] = useState(false)
  useEffect(() => {
    if (!focus) setText(fmt(value))
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [value, focus])
  const commit = (s: string) => {
    const v = parseFloat(s)
    if (Number.isFinite(v)) onChange(Math.max(min, Math.min(max, v)))
    else setText(fmt(value))
  }
  // Drag the label to scrub, like design tools.
  const onLabelDown = (e: React.MouseEvent) => {
    const x0 = e.clientX
    const v0 = value
    const move = (ev: MouseEvent) => onChange(Math.max(min, Math.min(max, v0 + Math.round((ev.clientX - x0) / 2) * step * (ev.shiftKey ? 10 : 1))))
    const up = () => {
      window.removeEventListener('mousemove', move)
      window.removeEventListener('mouseup', up)
    }
    window.addEventListener('mousemove', move)
    window.addEventListener('mouseup', up)
  }
  return (
    <label className="field">
      <span className="field-label scrub" onMouseDown={onLabelDown}>
        {label}
      </span>
      <input
        value={text}
        onFocus={() => setFocus(true)}
        onBlur={(e) => {
          setFocus(false)
          commit(e.target.value)
        }}
        onChange={(e) => setText(e.target.value)}
        onKeyDown={(e) => {
          e.stopPropagation()
          if (e.key === 'Enter') commit((e.target as HTMLInputElement).value)
          if (e.key === 'ArrowUp' || e.key === 'ArrowDown') {
            e.preventDefault()
            const d = (e.key === 'ArrowUp' ? 1 : -1) * step * (e.shiftKey ? 10 : 1)
            onChange(Math.max(min, Math.min(max, value + d)))
          }
        }}
      />
      {suffix && <span className="field-suffix">{suffix}</span>}
    </label>
  )
}

export function ColorField({ label, value, onChange }: { label: string; value: string; onChange: (v: string) => void }) {
  const [text, setText] = useState(value)
  useEffect(() => setText(value), [value])
  return (
    <label className="field color-field">
      <span className="field-label">{label}</span>
      <input type="color" value={/^#[0-9a-f]{6}$/i.test(value) ? value : '#000000'} onChange={(e) => onChange(e.target.value)} />
      <input
        className="hex"
        value={text}
        onChange={(e) => setText(e.target.value)}
        onKeyDown={(e) => e.stopPropagation()}
        onBlur={() => (/^#([0-9a-f]{3}|[0-9a-f]{6})$/i.test(text) ? onChange(text) : setText(value))}
      />
    </label>
  )
}

export function Section({ title, children, right }: { title: string; children: ReactNode; right?: ReactNode }) {
  return (
    <div className="section">
      <div className="section-title">
        <span>{title}</span>
        {right}
      </div>
      {children}
    </div>
  )
}

export function Modal({ title, children, onClose, width = 460 }: { title: string; children: ReactNode; onClose?: () => void; width?: number }) {
  return (
    <div className="modal-back" onMouseDown={(e) => e.target === e.currentTarget && onClose?.()}>
      <div className="modal" style={{ width }} onKeyDown={(e) => e.stopPropagation()}>
        <div className="modal-title">
          {title}
          {onClose && (
            <button className="icon-btn" onClick={onClose} title="Close">
              ✕
            </button>
          )}
        </div>
        {children}
      </div>
    </div>
  )
}

export function Segmented<T extends string>({ value, options, onChange }: { value: T; options: { value: T; label: string; title?: string }[]; onChange: (v: T) => void }) {
  return (
    <div className="segmented">
      {options.map((o) => (
        <button key={o.value} className={o.value === value ? 'on' : ''} title={o.title} onClick={() => onChange(o.value)}>
          {o.label}
        </button>
      ))}
    </div>
  )
}
