// Konva nodes for the scene, shared by the editor canvas and the preview.
import { memo, useEffect, useMemo, useReducer } from 'react'
import { Group, Image as KImage, Rect, Ellipse, Text as KText, Shape } from 'react-konva'
import type Konva from 'konva'
import type { Layer, Project, TextLayer } from '../../../shared/model'
import { stripSize } from '../../../shared/model'
import { getProxy, getVideo, onMediaChange } from '../media'
import { textToCanvas } from '../text'
import { gradientPoints } from '../render'

export function useMediaVersion() {
  const [v, bump] = useReducer((x: number) => x + 1, 0)
  useEffect(() => {
    const off = onMediaChange(bump)
    return () => {
      off()
    }
  }, [])
  return v
}

export function Background({ project }: { project: Project }) {
  const { w, h } = stripSize(project)
  const bg = project.background
  if (bg.kind === 'solid') return <Rect x={0} y={0} width={w} height={h} fill={bg.color} listening={false} />
  const g = gradientPoints(bg.angle, w, h)
  return (
    <Rect
      x={0}
      y={0}
      width={w}
      height={h}
      listening={false}
      fillLinearGradientStartPoint={g.start}
      fillLinearGradientEndPoint={g.end}
      fillLinearGradientColorStops={[0, bg.from, 1, bg.to]}
    />
  )
}

function Placeholder({ l, label }: { l: Layer; label: string }) {
  return (
    <>
      <Rect width={l.width} height={l.height} fill="#2a2a2e" stroke="#e5484d" strokeWidth={4} dash={[20, 12]} />
      <KText width={l.width} height={l.height} text={label} align="center" verticalAlign="middle" fill="#e5484d" fontSize={Math.max(18, Math.min(60, l.width / 12))} />
    </>
  )
}

const TextContent = memo(function TextContent({ l, scale }: { l: TextLayer; scale: number }) {
  const canvas = useMemo(() => textToCanvas(l, scale), [l, scale])
  const pad = (canvas as any)._pad as number
  // A Shape whose bounds are exactly the text box (so selection handles fit), while
  // the raster may draw slightly outside it (glyph overhang, diacritics).
  return (
    <Shape
      width={l.width}
      height={l.height}
      sceneFunc={(ctx) => {
        ctx.drawImage(canvas, -pad, -pad, canvas.width / scale, canvas.height / scale)
      }}
      hitFunc={(ctx, shape) => {
        ctx.beginPath()
        ctx.rect(0, 0, l.width, l.height)
        ctx.closePath()
        ctx.fillStrokeShape(shape)
      }}
    />
  )
})

function Content({ l, workDir, textScale }: { l: Layer; workDir: string; textScale: number }) {
  useMediaVersion()
  switch (l.type) {
    case 'image': {
      const e = getProxy(workDir, l.asset)
      if (e.error) return <Placeholder l={l} label={`Missing: ${l.asset}`} />
      if (!e.bitmap) return <Rect width={l.width} height={l.height} fill="#00000022" />
      return <KImage image={e.bitmap} width={l.width} height={l.height} />
    }
    case 'video': {
      const v = getVideo(l.id, workDir, l.asset)
      if (v.error) return <Placeholder l={l} label={`Missing: ${l.asset}`} />
      return <KImage image={v} width={l.width} height={l.height} />
    }
    case 'text':
      return (
        <>
          <Rect width={l.width} height={l.height} fill="transparent" />
          <TextContent l={l} scale={textScale} />
        </>
      )
    case 'rect':
      return (
        <Rect
          width={l.width}
          height={l.height}
          cornerRadius={Math.min(l.cornerRadius, l.width / 2, l.height / 2)}
          fill={l.fillEnabled ? l.fill : undefined}
          fillEnabled={l.fillEnabled}
          stroke={l.stroke}
          strokeWidth={l.strokeWidth}
          strokeEnabled={l.strokeWidth > 0}
        />
      )
    case 'ellipse':
      return (
        <Ellipse
          x={l.width / 2}
          y={l.height / 2}
          radiusX={l.width / 2}
          radiusY={l.height / 2}
          fill={l.fillEnabled ? l.fill : undefined}
          fillEnabled={l.fillEnabled}
          stroke={l.stroke}
          strokeWidth={l.strokeWidth}
          strokeEnabled={l.strokeWidth > 0}
        />
      )
  }
}

export interface LayerNodeProps {
  l: Layer
  workDir: string
  textScale: number
  interactive: boolean
  draggable?: boolean
  hidden?: boolean
  onMouseDown?: (e: Konva.KonvaEventObject<MouseEvent>, l: Layer) => void
  onDblClick?: (l: Layer) => void
  onDragStart?: (e: Konva.KonvaEventObject<DragEvent>, l: Layer) => void
  onDragMove?: (e: Konva.KonvaEventObject<DragEvent>, l: Layer) => void
  onDragEnd?: (e: Konva.KonvaEventObject<DragEvent>, l: Layer) => void
  onTransformEnd?: (e: Konva.KonvaEventObject<Event>, l: Layer) => void
}

export const LayerNode = memo(function LayerNode(p: LayerNodeProps) {
  const { l } = p
  if (!l.visible) return null
  return (
    <Group
      id={l.id}
      name="layer"
      x={l.x}
      y={l.y}
      rotation={l.rotation}
      opacity={p.hidden ? 0 : l.opacity}
      draggable={p.interactive && !!p.draggable && !l.locked}
      listening={p.interactive}
      onMouseDown={(e) => p.onMouseDown?.(e, l)}
      onDblClick={() => p.onDblClick?.(l)}
      onDragStart={(e) => p.onDragStart?.(e, l)}
      onDragMove={(e) => p.onDragMove?.(e, l)}
      onDragEnd={(e) => p.onDragEnd?.(e, l)}
      onTransformEnd={(e) => p.onTransformEnd?.(e, l)}
    >
      <Group scaleX={l.flipX ? -1 : 1} scaleY={l.flipY ? -1 : 1} offsetX={l.flipX ? l.width : 0} offsetY={l.flipY ? l.height : 0}>
        <Content l={l} workDir={p.workDir} textScale={p.textScale} />
      </Group>
    </Group>
  )
})
