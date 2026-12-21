/*
 * useAxis.js — the scales and the frame of a demo's plot, in the look of the
 * static figures (../figure-look/figure-look.css): a closed frame, ticks
 * pointing in on all four sides (major 6.25 px, minor 3.125 px), tick labels
 * 13.75 px and axis labels 15.625 px in Figure Serif, "quantity (unit)".
 *
 *   const box = usePlotBox()                      // filled by <DemoPlot :box="box">
 *   const ax = useAxis(() => ({
 *     x: { min: 6, max: 10.5, step: 1, minor: 4, label: '*μ* (°C)' },
 *     y: { min: 1e-6, max: 100, log: true, label: '*S* − *S*_{min} (°C²)' },
 *   }), box)
 *   ax.value.x(8)        px of a value        ax.value.xInv(px)   and back
 *   ax.value.box         { l, t, r, b, w, h } the plotting area in px
 *   <DemoAxes :axis="ax" />                       draws frame, ticks and labels
 *
 * An axis: min, max; log (a logarithmic axis: major marks at the powers of
 * ten, minor marks at 2 to 9 of each); step (between major marks; chosen
 * when left out), minor (parts a major step is cut into), ticks (the major
 * marks, listed), digits (decimals of the tick labels), format (v → text),
 * label (the kit's symbol markup, fmt.js), every (label every n-th major
 * mark on a log axis). A margin: { l, r, t, b } in px.
 */
import { computed, reactive, toValue } from 'vue'
import { fmt, pow10 } from './fmt.js'

export const TICK = { major: 6.25, minor: 3.125, pad: 6.25, label: 13.75, name: 15.625 }

export function usePlotBox() {
  return reactive({ w: 0, h: 0 })
}

export function linear(d0, d1, r0, r1) {
  const k = (r1 - r0) / (d1 - d0)
  const f = (v) => r0 + (v - d0) * k
  f.inv = (p) => d0 + (p - r0) / k
  return f
}
export function log10scale(d0, d1, r0, r1) {
  const l0 = Math.log10(d0)
  const k = (r1 - r0) / (Math.log10(d1) - l0)
  const f = (v) => r0 + (Math.log10(v) - l0) * k
  f.inv = (p) => 10 ** (l0 + (p - r0) / k)
  return f
}

// A step of 1, 2 or 5 times a power of ten that gives about `target` major marks.
export function niceStep(span, target = 5) {
  const raw = span / target
  const p = 10 ** Math.floor(Math.log10(raw))
  const m = raw / p
  return (m < 1.5 ? 1 : m < 3.5 ? 2 : m < 7.5 ? 5 : 10) * p
}
const decimalsOf = (step) => Math.max(0, -Math.floor(Math.log10(step) + 1e-9))
const near = (a, b, span) => Math.abs(a - b) < span * 1e-9

function axisTicks(a) {
  const span = a.max - a.min
  if (a.log) {
    const major = []
    const minor = []
    const k0 = Math.ceil(Math.log10(a.min) - 1e-9)
    const k1 = Math.floor(Math.log10(a.max) + 1e-9)
    const every = a.every || 1
    for (let k = k0; k <= k1; k++) major.push({ v: 10 ** k, text: (k - k0) % every === 0 ? (a.format ? a.format(10 ** k) : pow10(k)) : '' })
    for (let k = k0 - 1; k <= k1; k++) {
      for (let m = 2; m <= 9; m++) {
        const v = m * 10 ** k
        if (v > a.min * (1 + 1e-9) && v < a.max * (1 - 1e-9)) minor.push(v)
      }
    }
    return { major, minor }
  }
  const step = a.step || niceStep(span)
  const digits = a.digits ?? decimalsOf(step)
  const text = (v) => (a.format ? a.format(v) : fmt(v, { digits }))
  let values = a.ticks
  if (!values) {
    values = []
    for (let i = Math.ceil(a.min / step - 1e-9); i * step <= a.max + span * 1e-9; i++) values.push(Number((i * step).toPrecision(12)))
  }
  const major = values.map((v) => ({ v, text: text(v) }))
  const minor = []
  const parts = a.minor ?? 0
  if (parts > 1) {
    const ms = step / parts
    for (let i = Math.ceil(a.min / ms - 1e-9); i * ms <= a.max + span * 1e-9; i++) {
      const v = i * ms
      if (!values.some((t) => near(t, v, span))) minor.push(v)
    }
  }
  return { major, minor }
}

export function makeAxis(spec, size) {
  const w = size.w || 0
  const h = size.h || 0
  const xs = spec.x
  const ys = spec.y
  const m = { l: ys.label === false ? 44 : 56, r: 14, t: 12, b: xs.label === false ? 26 : 46, ...(spec.margin || {}) }
  const box = { l: m.l, t: m.t, r: Math.max(m.l + 1, w - m.r), b: Math.max(m.t + 1, h - m.b) }
  box.w = box.r - box.l
  box.h = box.b - box.t
  const x = xs.log ? log10scale(xs.min, xs.max, box.l, box.r) : linear(xs.min, xs.max, box.l, box.r)
  const y = ys.log ? log10scale(ys.min, ys.max, box.b, box.t) : linear(ys.min, ys.max, box.b, box.t)
  const xt = axisTicks(xs)
  const yt = axisTicks(ys)
  const inX = (v) => v >= Math.min(xs.min, xs.max) && v <= Math.max(xs.min, xs.max)
  const inY = (v) => v >= Math.min(ys.min, ys.max) && v <= Math.max(ys.min, ys.max)
  let major = ''
  let minor = ''
  const edgeX = (v) => near(v, xs.min, xs.max - xs.min) || near(v, xs.max, xs.max - xs.min)
  const edgeY = (v) => near(v, ys.min, ys.max - ys.min) || near(v, ys.max, ys.max - ys.min)
  const r2 = (v) => Math.round(v * 100) / 100
  for (const t of xt.major) if (inX(t.v) && !edgeX(t.v)) major += `M${r2(x(t.v))} ${box.b}v${-TICK.major}M${r2(x(t.v))} ${box.t}v${TICK.major}`
  for (const t of yt.major) if (inY(t.v) && !edgeY(t.v)) major += `M${box.l} ${r2(y(t.v))}h${TICK.major}M${box.r} ${r2(y(t.v))}h${-TICK.major}`
  for (const v of xt.minor) if (inX(v) && !edgeX(v)) minor += `M${r2(x(v))} ${box.b}v${-TICK.minor}M${r2(x(v))} ${box.t}v${TICK.minor}`
  for (const v of yt.minor) if (inY(v) && !edgeY(v)) minor += `M${box.l} ${r2(y(v))}h${TICK.minor}M${box.r} ${r2(y(v))}h${-TICK.minor}`
  return {
    w, h, box, x, y,
    xInv: x.inv, yInv: y.inv,
    ready: w > 0 && h > 0,
    major, minor,
    xLabels: xt.major.filter((t) => inX(t.v) && t.text !== '').map((t) => ({ p: x(t.v), text: t.text })),
    yLabels: yt.major.filter((t) => inY(t.v) && t.text !== '').map((t) => ({ p: y(t.v), text: t.text })),
    xName: xs.label || '',
    yName: ys.label || '',
    clamp: (px, py) => [Math.min(box.r, Math.max(box.l, px)), Math.min(box.b, Math.max(box.t, py))],
  }
}

export function useAxis(spec, size) {
  return computed(() => makeAxis(toValue(spec), size))
}

// A polyline through f over [x0, x1], n pieces, in the axis' px.
export function pathOf(ax, f, x0, x1, n = 120) {
  let d = ''
  let pen = false
  for (let i = 0; i <= n; i++) {
    const xv = x0 + ((x1 - x0) * i) / n
    const yv = f(xv)
    if (!Number.isFinite(yv)) { pen = false; continue }
    d += `${pen ? 'L' : 'M'}${ax.x(xv).toFixed(1)} ${ax.y(yv).toFixed(1)}`
    pen = true
  }
  return d
}
