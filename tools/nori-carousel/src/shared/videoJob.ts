// Builds ffmpeg arguments for one video slide. Pure, unit-tested.
//
// A slide is composited bottom → top from "steps":
//  - png:   a full-slide transparent PNG holding all static layers between two video layers
//           (the first png also holds the background)
//  - video: a video layer, scaled/flipped/rotated/faded and placed by its center
// Every slide's timeline starts at t=0 with the same trim, so frames line up across
// neighbouring slides and motion stays continuous when swiping.

export const FPS = 30

export interface PngStep {
  kind: 'png'
  path: string
}
export interface VideoStep {
  kind: 'video'
  path: string // source (or pre-trimmed loop clip, see `pretrimmed`)
  trimStart: number
  trimEnd: number
  loop: boolean
  pretrimmed?: boolean // path is already trimmed to [trimStart, trimEnd]
  hasAudio: boolean
  exportAudio: boolean
  w: number // scaled size in output pixels
  h: number
  rotation: number // degrees, clockwise
  flipX: boolean
  flipY: boolean
  opacity: number
  cx: number // center relative to slide top-left
  cy: number
}
export type Step = PngStep | VideoStep

export interface VideoSlideJob {
  width: number
  height: number
  duration: number
  outPath: string
  steps: Step[]
}

const f = (n: number) => (Math.round(n * 1000) / 1000).toString()
const even = (n: number) => Math.max(2, Math.round(n / 2) * 2)

/** Does this step need its trimmed segment pre-rendered so it can loop? */
export function needsLoopClip(s: VideoStep, duration: number): boolean {
  return s.loop && !s.pretrimmed && s.trimEnd - s.trimStart < duration - 1e-3
}

export function buildVideoSlideArgs(job: VideoSlideJob): string[] {
  const D = f(job.duration)
  const args: string[] = ['-hide_banner', '-y', '-nostdin', '-progress', 'pipe:1', '-nostats']
  const filters: string[] = []
  const audioLabels: string[] = []
  let idx = 0

  for (const s of job.steps) {
    if (s.kind === 'png') {
      args.push('-loop', '1', '-framerate', String(FPS), '-t', D, '-i', s.path)
    } else if (s.pretrimmed && s.loop) {
      args.push('-stream_loop', '-1', '-t', D, '-i', s.path)
    } else if (s.pretrimmed) {
      args.push('-i', s.path)
    } else {
      const len = Math.max(0.04, s.trimEnd - s.trimStart)
      args.push('-ss', f(s.trimStart), '-t', f(len), '-i', s.path)
    }
    idx++
  }

  let prev = ''
  job.steps.forEach((s, i) => {
    if (s.kind === 'png') {
      if (i === 0) {
        filters.push(`[0:v]format=rgba,setsar=1[b0]`)
        prev = 'b0'
      } else {
        filters.push(`[${i}:v]format=rgba[p${i}]`)
        filters.push(`[${prev}][p${i}]overlay=0:0:format=auto[b${i}]`)
        prev = `b${i}`
      }
      return
    }
    const chain: string[] = [`fps=${FPS}`, 'setpts=PTS-STARTPTS']
    chain.push(`scale=${even(s.w)}:${even(s.h)}:flags=lanczos`, 'format=rgba', 'setsar=1')
    if (s.flipX) chain.push('hflip')
    if (s.flipY) chain.push('vflip')
    if (s.opacity < 0.999) chain.push(`colorchannelmixer=aa=${f(Math.max(0, s.opacity))}`)
    if (Math.abs(s.rotation % 360) > 0.001) {
      const a = `${f(s.rotation)}*PI/180`
      chain.push(`rotate=${a}:ow=rotw(${a}):oh=roth(${a}):c=none`)
    }
    // Shorter than the slide and not looping: hold the last frame.
    if (!s.loop) chain.push(`tpad=stop_mode=clone:stop_duration=${D}`)
    filters.push(`[${i}:v]${chain.join(',')}[v${i}]`)
    filters.push(
      `[${prev}][v${i}]overlay=x=${f(s.cx)}-w/2:y=${f(s.cy)}-h/2:eof_action=pass:format=auto[b${i}]`
    )
    prev = `b${i}`
    if (s.exportAudio && s.hasAudio) {
      filters.push(`[${i}:a]aresample=48000,asetpts=PTS-STARTPTS,apad[a${i}]`)
      audioLabels.push(`[a${i}]`)
    }
  })

  filters.push(`[${prev}]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[vout]`)

  if (audioLabels.length === 0) {
    args.push('-f', 'lavfi', '-t', D, '-i', 'anullsrc=r=48000:cl=stereo')
    filters.push(`[${idx}:a]anull[aout]`)
  } else if (audioLabels.length === 1) {
    filters.push(`${audioLabels[0]}atrim=0:${D}[aout]`)
  } else {
    filters.push(`${audioLabels.join('')}amix=inputs=${audioLabels.length}:normalize=0:duration=longest,atrim=0:${D}[aout]`)
  }

  args.push(
    '-filter_complex', filters.join(';'),
    '-map', '[vout]', '-map', '[aout]',
    '-t', D,
    '-r', String(FPS),
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-profile:v', 'high', '-pix_fmt', 'yuv420p',
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2',
    '-movflags', '+faststart',
    job.outPath
  )
  return args
}

/** Args to pre-render the trimmed part of a video so it can be looped with -stream_loop. */
export function buildLoopClipArgs(src: string, start: number, end: number, out: string, keepAudio: boolean): string[] {
  const a = ['-hide_banner', '-y', '-nostdin', '-ss', f(start), '-t', f(Math.max(0.04, end - start)), '-i', src]
  a.push('-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10', '-pix_fmt', 'yuv444p')
  if (keepAudio) a.push('-c:a', 'aac', '-b:a', '256k')
  else a.push('-an')
  a.push(out)
  return a
}
