<!--
  LogAxes — one scatter of labelled points on linear or logarithmic axes: a
  switch per axis, and the points glide to their new places in 0.4 s. On a
  logarithmic axis the major marks are the powers of ten, the minor marks 2
  to 9 of each.

    <LogAxes src="p10_planets" x="semimajor_axis_1e6km" y="sidereal_period_days" labels="names"
             x-label="distance (10⁶ km)" y-label="period (days)"
             :line="true" :fit="true" :descend="true" :eta="0.1" class="fig-fill mt-sm" />
    <LogAxes src="p02_transistors" x="year" y="transistors" labels="names" x-label="year"
             y-label="transistors per package" log-axes="y" :doubling="2" class="fig-fill mt-sm" />
    <LogAxes src="p07_log" x="middle" y="days" labels="names" x-label="daily maximum (°C)"
             y-label="days" log-axes="y" mode="line" ruler
             bins="1–2 °C,31–32 °C,34–35 °C,35–36 °C" class="fig-fill mt-sm" />

  Props
    src        the data file; x, y, labels: the names of its three arrays
    rows       when the file holds a list of records instead ({ chips: [{ name,
               year, … }] }): the name of the list; x, y, labels then name fields
    xLabel, yLabel   the axes, "quantity (unit)"
    logAxes    which axes get a linear/log switch: "x", "y" or "xy" (default)
    xLog, yLog the axes shown first (false: linear)
    mode       "points" (default): the scatter described here. "line": the
               counts of a histogram, one point a bin at its middle (below)
    bins       mode="line" only: the names of the bins whose counts the readout
               gives while no bin is pressed, in this order (a list, or one
               text with commas between the names)
    line       a line that can be dragged: on linear axes with two ends; on
               log–log axes it turns about the mean point of the logs
    fit        the button "best line" on linear axes (least squares)
    descend    the buttons "slope 1" and "descend" on log–log axes: one press
               is one step, slope ← slope − η × dS/d slope, S the sum of the
               squared misses of the logs
    eta        the step size of "descend" (0.1)
    misses     true: once the line on log–log axes has settled, a strip under the
               plot with the miss of each point from the fitted line, in %:
               100 × (y ÷ the line's value − 1); the large ones with their
               name and number
    doubling   N: the button "doubling every N <x unit>" shows a dashed
               reference line through the first point, y₁ × 2^((x − x₁) ÷ N)
    ruler      two clicked points are measured against each other: a bracket
               between their heights, and in the readout the factor, how many
               tenfold steps and how many doublings it is; a third click
               starts the next pair, and the bracket before it stays in grey;
               the brackets are left out behind the names
    syncId     a suffix for a second copy on one slide

  Click a point: its two numbers in the readout. A label that would cover
  another label is left out (on linear axes the inner planets share a corner).
  On a linear axis with marks from a million up, the marks are counted in a
  power of a thousand, named in the axis label.

  mode="line": the points are joined in the order of x by a line and drawn
  as small dots, with no names in the plot (62 names would cover the line).
  Where two neighbours are further apart in x than one and a half times the
  usual step (the median), a bin is missing there: the line is broken, not
  drawn across, on both kinds of axis. A count of 0 has no place on a
  logarithmic axis: such a point is left out there and the line broken. The
  linear y axis starts at 0. The logarithmic y axis runs from half the
  smallest count to twice the largest, so the dots of the smallest count
  stand clear of the frame, and its marks are written out (1, 10, 100, 1000).
  A press on a dot picks its bin, a press elsewhere in the plot the bin
  nearest in x: the readout gives its name and its count; with `ruler`, two
  bins and the factor between their counts. The buttons are those of the
  axes and "reset". While no bin is pressed the readout gives the counts of
  the bins named in `bins`, read from the data by name, under the line
  "<y name> in the bin"; without `bins`, one line that says what a press does.

  Numbers checked
    data2027/p10_planets.json (eight planets; brief P10, 1.3): linear best
      line 13.1 days per 10⁶ km (13.116), intercept −3202.6, Mercury at −2443
      days. Log–log, the line through the mean point of the logs: slope 1:
      S = 0.857 · 1.4: 0.034 · 1.5: 0.00001 · 1.6: 0.035 · 2: 0.864; dS/d slope
      at 1: −3.44; "descend" with η = 0.1 from 1: 1.344, 1.451, 1.484, 1.494,
      1.498, 1.499; with η = 0.15: 1.515, 1.498; settled: 1.49902 ± 0.00060;
      the misses (p10.json planets_misses_percent): Uranus +0.45%, Saturn
      −0.33%, Neptune −0.25%, the other five within 0.11%
    data2027/p02_transistors.json (nine chips): 2300 in 1971 to 208 000 000 000
      in 2024; doubling every 2 years from 1971 gives 2.18 × 10¹¹ in 2024.
      ruler: 4004 to Pentium ×1348 = 3.1 tenfold steps = 10.4 doublings;
      8086 to Pentium 4 ×1448 = 3.2 = 10.5; 4004 to B200 ×90 million = 8.0 = 26.4
    data2027/p07_log.json (mode="line"; p7.json log_*): 62 bins of 1 °C from
      −27 to 36 °C with 42 439 days in all; the bin −26 to −25 °C holds no day
      and is not in the file, so the line breaks between −26.5 and −24.5 °C;
      counts 1 (35–36 °C and −27–−26 °C) to 2016 (1–2 °C); 34–35 °C: 14,
      31–32 °C: 112. Linear axis 0 to 2500, logarithmic 0.5 to 4032.
      bins="1–2 °C,31–32 °C,34–35 °C,35–36 °C": 2016, 112, 14, 1.
      ruler: 35–36 to 34–35 °C ×14 = 1.1 tenfold steps = 3.8 doublings;
      34–35 to 31–32 °C ×8.0 = 0.9 = 3.0; 35–36 to 1–2 °C ×2016 = 3.3 = 11.0
-->
<script setup>
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, pm, pow10 } from 'slidev-addon-course/demo/fmt.js'
import { lineFit } from 'slidev-addon-course/demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  rows: { type: String, default: '' },
  x: { type: String, required: true },
  y: { type: String, required: true },
  labels: { type: String, default: '' },
  xLabel: { type: String, default: '' },
  yLabel: { type: String, default: '' },
  logAxes: { type: String, default: 'xy' },
  xLog: { type: Boolean, default: false },
  yLog: { type: Boolean, default: false },
  mode: { type: String, default: 'points' },
  bins: { type: [String, Array], default: '' },
  line: { type: Boolean, default: false },
  fit: { type: Boolean, default: false },
  descend: { type: Boolean, default: false },
  eta: { type: Number, default: 0.1 },
  doubling: { type: Number, default: null },
  ruler: { type: Boolean, default: false },
  misses: { type: Boolean, default: false },
  syncId: { type: String, default: '' },
})

const GLIDE_MS = 400
const data = useData(() => props.src)
const pts = computed(() => {
  const d = data.value
  if (!d) return []
  const col = (key) => (props.rows ? (d[props.rows] || []).map((r) => r[key]) : d[key] || [])
  const xs = col(props.x)
  const ys = col(props.y)
  const names = props.labels ? col(props.labels) : []
  return xs.map((x, i) => ({ i, x, y: ys[i], name: names[i] ?? '' })).filter((p) => Number.isFinite(p.x) && Number.isFinite(p.y))
})
const ready = computed(() => pts.value.length > 0)
const canX = computed(() => props.logAxes.includes('x'))
const canY = computed(() => props.logAxes.includes('y'))
const joined = computed(() => props.mode === 'line')      // a histogram's counts: small dots on a line

const state = useDemoSync(`LogAxes${props.syncId}`, {
  xLog: props.xLog && props.logAxes.includes('x'),
  yLog: props.yLog && props.logAxes.includes('y'),
  lin: null,            // the line on linear axes: { m, c }
  s: null,              // the slope of the line on log–log axes
  n: 0,                 // steps of "descend" taken
  dbl: false,           // the doubling line
  pick: null,           // the point whose numbers are shown
  from: null,           // ruler: the point clicked before it
  prev: null,           // ruler: the pair measured before, [from, pick], drawn in grey
})
const bothLin = computed(() => !state.xLog && !state.yLog)
const bothLog = computed(() => state.xLog && state.yLog)

// ---- the axes -----------------------------------------------------------------------------------
const unitOf = (label) => (label.match(/\(([^)]*)\)\s*$/) || [])[1] || ''
const nameOf = (label) => label.replace(/\s*\([^)]*\)\s*$/, '')
// a number with its unit; a unit that begins with a power of ten multiplies: 149.598 × 10⁶ km
const withUnit = (v, unit) => `${fmt(v, { trim: 0, digits: 3 })}${unit ? `${/^10/.test(unit) ? ' ×' : ''} ${unit}` : ''}`
function linSpec(values, label, zero = false) {
  const lo = Math.min(...values)
  const hi = Math.max(...values)
  const from0 = lo >= 0 && (zero || lo < 0.5 * hi)
  const step = niceStep(from0 ? hi : (hi - lo) * 1.1, 5)
  const min = from0 ? 0 : Math.floor((lo - 0.04 * (hi - lo)) / step) * step
  const max = Math.ceil((hi + 0.03 * (hi - min)) / step) * step
  const k = max >= 1e6 ? 3 * Math.floor(Math.log10(max) / 3 + 1e-9) : 0
  const unit = unitOf(label)
  const named = k ? `${nameOf(label)} (${pow10(k)}${unit ? ` ${unit}` : ''})` : label
  const plainYear = !k && min >= 1000 && max < 10000 && Number.isInteger(step)
  return { min, max, step, minor: 2, label: named, format: k ? (v) => fmt(v / 10 ** k, { digits: Math.max(0, k - Math.floor(Math.log10(step) + 1e-9)) }) : plainYear ? (v) => String(v) : undefined }
}
function logSpec(values, label, counts = false) {
  const lo = Math.min(...values.filter((v) => v > 0))
  const hi = Math.max(...values)
  // counts: half the smallest to twice the largest, the marks written out up to 10 000
  if (counts) return { min: lo / 2, max: hi * 2, log: true, label, format: (v) => (v >= 0.001 && v < 1e5 ? fmt(v) : pow10(Math.round(Math.log10(v)))) }
  const k0 = Math.floor(Math.log10(lo) + 1e-9)
  const k1 = Math.ceil(Math.log10(hi) - 1e-9)
  return { min: 10 ** k0, max: 10 ** k1, log: true, every: k1 - k0 > 7 ? 2 : 1, label }
}
const xs = computed(() => pts.value.map((p) => p.x))
const ys = computed(() => pts.value.map((p) => p.y))
const specs = computed(() => ({
  xLin: linSpec(xs.value, props.xLabel),
  yLin: linSpec(ys.value, props.yLabel, joined.value),
  xLog: canX.value ? logSpec(xs.value, props.xLabel) : null,
  yLog: canY.value ? logSpec(ys.value, props.yLabel, joined.value) : null,
}))
const box = usePlotBox()
const margin = { l: 62, r: 16 }
const axLin = useAxis(() => ({ x: specs.value.xLin, y: specs.value.yLin, margin }), box)
const axLog = useAxis(() => ({ x: specs.value.xLog || specs.value.xLin, y: specs.value.yLog || specs.value.yLin, margin }), box)
const ax = useAxis(() => ({
  x: state.xLog ? specs.value.xLog : specs.value.xLin,
  y: state.yLog ? specs.value.yLog : specs.value.yLin,
  margin,
}), box)

// ---- the glide ----------------------------------------------------------------------------------
const tx = ref(state.xLog ? 1 : 0)
const ty = ref(state.yLog ? 1 : 0)
let raf = 0
const still = typeof window === 'undefined' || window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
function glide() {
  if (raf) cancelAnimationFrame(raf)
  raf = 0
  const from = [tx.value, ty.value]
  const to = [state.xLog ? 1 : 0, state.yLog ? 1 : 0]
  if (still || typeof requestAnimationFrame === 'undefined') { tx.value = to[0]; ty.value = to[1]; return }
  const t0 = performance.now()
  const tick = (now) => {
    const u = Math.min(1, (now - t0) / GLIDE_MS)
    const e = u < 0.5 ? 2 * u * u : 1 - (-2 * u + 2) ** 2 / 2
    tx.value = from[0] + (to[0] - from[0]) * e
    ty.value = from[1] + (to[1] - from[1]) * e
    raf = u < 1 ? requestAnimationFrame(tick) : 0
  }
  raf = requestAnimationFrame(tick)
}
watch(() => [state.xLog, state.yLog], glide)
onBeforeUnmount(() => { if (raf) cancelAnimationFrame(raf) })
const settled = computed(() => tx.value === (state.xLog ? 1 : 0) && ty.value === (state.yLog ? 1 : 0))
const mix = (a, b, t) => (t <= 0 ? a : t >= 1 ? b : a + (b - a) * t)
const px = (x) => mix(axLin.value.x(x), axLog.value.x(Math.max(x, 1e-300)), tx.value)
const py = (y) => mix(axLin.value.y(y), axLog.value.y(Math.max(y, 1e-300)), ty.value)

const marks = computed(() => {
  if (!ax.value.ready) return []
  const b = ax.value.box
  const placed = []
  const out = pts.value.map((p) => ({ ...p, px: px(p.x), py: py(p.y), label: null }))
  // from the right: the far points keep their labels; with the strip, the largest miss comes first
  const largest = strip.value ? missPercent.value.map(Math.abs).reduce((a, m, i, all) => (m > all[a] ? i : a), 0) : -1
  for (const p of [...out].sort((a, c) => (c.i === largest) - (a.i === largest) || c.px - a.px)) {
    if (!p.name || joined.value) continue
    const w = p.name.length * 6.6 + 4
    const fits = (left) => {
      const x0 = left ? p.px - 9 - w : p.px + 9
      if (x0 < b.l + 2 || x0 + w > b.r - 2) return null
      const rect = { x0, x1: x0 + w, y0: p.py - 7, y1: p.py + 7 }
      if (strip.value && out.some((q) => q !== p && q.px > x0 - 5 && q.px < x0 + w + 5 && Math.abs(q.py - p.py) < 11)) return null   // no label on another point
      return placed.some((r) => rect.x0 < r.x1 && rect.x1 > r.x0 && rect.y0 < r.y1 && rect.y1 > r.y0) ? null : rect
    }
    const right = fits(false)
    const rect = right || fits(true)
    if (!rect && strip.value) {                                  // the shorter plot: under the point, if that is free
      const r = { x0: p.px - w / 2, x1: p.px + w / 2, y0: p.py + 7, y1: p.py + 21 }
      if (r.x1 > b.r - 2 || r.y1 > b.b - 2 || placed.some((q) => r.x0 < q.x1 && r.x1 > q.x0 && r.y0 < q.y1 && r.y1 > q.y0)) continue
      placed.push(r)
      p.label = { x: p.px, y: p.py + 14, anchor: 'middle' }
      continue
    }
    if (!rect) continue
    placed.push(rect)
    p.label = { x: right ? p.px + 9 : p.px - 9, y: Math.min(p.py, b.b - 9), anchor: right ? 'start' : 'end' }
  }
  return out
})

// ---- mode "line": the points joined in the order of x, broken where a bin is missing --------------
const joinPath = computed(() => {
  if (!joined.value || !ax.value.ready) return ''
  const inX = [...marks.value].sort((a, b) => a.x - b.x)
  const steps = inX.slice(1).map((p, i) => p.x - inX[i].x).sort((a, b) => a - b)
  const usual = steps.length ? steps[Math.floor((steps.length - 1) / 2)] : 0
  let d = ''
  let before = null
  for (const p of inX) {
    if (ty.value > 0 && p.y <= 0) { before = null; continue }           // no place on a logarithmic axis
    d += `${before && p.x - before.x <= 1.5 * usual ? 'L' : 'M'}${p.px.toFixed(1)} ${p.py.toFixed(1)}`
    before = p
  }
  return d
})
// a press on a dot (within 12 px) picks it; a press anywhere else in the plot, the bin nearest in x
function binAt(p) {
  const b = ax.value.box
  if (p.x < b.l - 8 || p.x > b.r + 8 || p.y < b.t - 8 || p.y > b.b + 8) return undefined
  const nearest = (far) => marks.value.reduce((a, q) => (!a || far(q) < far(a) ? q : a), null)
  const dot = nearest((q) => Math.hypot(q.px - p.x, q.py - p.y))
  if (dot && Math.hypot(dot.px - p.x, dot.py - p.y) <= 12) return dot
  const bin = nearest((q) => Math.abs(q.px - p.x))
  return bin && Math.abs(bin.px - p.x) <= 12 ? bin : undefined
}

// ---- the line on linear axes --------------------------------------------------------------------
const linFit = computed(() => (ready.value ? lineFit(xs.value, ys.value) : null))
const xEnds = computed(() => [Math.min(...xs.value), Math.max(...xs.value)])
const linLine = computed(() => {
  if (!props.line || !state.lin || !bothLin.value || !settled.value) return null
  const A = axLin.value
  const f = (x) => state.lin.m * x + state.lin.c
  const [x1, x2] = [specs.value.xLin.min, specs.value.xLin.max]
  return { x1: A.x(x1), y1: A.y(f(x1)), x2: A.x(x2), y2: A.y(f(x2)), ends: xEnds.value.map((x) => ({ x: A.x(x), y: A.y(f(x)) })), f }
})

// ---- the line on log–log axes: through the mean point of the logs --------------------------------
const logs = computed(() => {
  if (!ready.value || xs.value.some((v) => v <= 0) || ys.value.some((v) => v <= 0)) return null
  const lx = xs.value.map(Math.log10)
  const ly = ys.value.map(Math.log10)
  const f = lineFit(lx, ly)
  return { lx, ly, xbar: f.xbar, ybar: f.ybar, sxx: f.sxx, best: f.a, se: f.sigmaA }
})
function sOf(s) {
  const L = logs.value
  let S = 0
  for (let i = 0; i < L.lx.length; i++) S += (L.ly[i] - L.ybar - s * (L.lx[i] - L.xbar)) ** 2
  return S
}
const dS = (s) => -2 * logs.value.sxx * (logs.value.best - s)
const logLine = computed(() => {
  if (!props.line || state.s == null || !bothLog.value || !settled.value || !logs.value) return null
  const A = axLog.value
  const L = logs.value
  const f = (x) => 10 ** (L.ybar + state.s * (Math.log10(x) - L.xbar))
  const [x1, x2] = [specs.value.xLog.min, specs.value.xLog.max]
  return { x1: A.x(x1), y1: A.y(f(x1)), x2: A.x(x2), y2: A.y(f(x2)), pivot: { x: A.x(10 ** L.xbar), y: A.y(10 ** L.ybar) } }
})
const slope = computed({
  get: () => state.s ?? 1,
  set: (v) => { state.s = Number(Math.max(0, Math.min(3, v)).toFixed(3)); state.n = 0 },
})
const atBest = computed(() => logs.value && state.s != null && Math.abs(state.s - logs.value.best) < 0.0005)

// ---- under the plot: the misses from the fitted line, in % ---------------------------------------
const boxM = usePlotBox()
const strip = computed(() => props.misses && bothLog.value && settled.value && !!atBest.value)
const missPercent = computed(() => {
  const L = logs.value
  return L ? L.lx.map((lx, i) => 100 * (10 ** (L.ly[i] - L.ybar - L.best * (lx - L.xbar)) - 1)) : []
})
const missTop = computed(() => Math.max(...missPercent.value.map(Math.abs)) * 1.6 || 1)
const axM = useAxis(() => ({
  x: specs.value.xLog || specs.value.xLin,
  y: { min: -missTop.value, max: missTop.value, step: niceStep(missTop.value, 2), minor: 0, label: 'miss (%)' },
  margin,
}), boxM)
const missMarks = computed(() => placeMisses(strip.value && axM.value.ready ? pts.value.map((p, i) => {
  const m = missPercent.value[i]
  return { i, x: axM.value.x(p.x), y0: axM.value.y(0), y: axM.value.y(m), tx: axM.value.x(p.x) - 8, ty: axM.value.y(m), text: Math.abs(m) > 0.4 * Math.max(...missPercent.value.map(Math.abs)) ? `${p.name} ${fmt(m, { digits: 2, sign: true })}`.trim() : '', up: m > 0 }
}) : []))
// name and number to the left of the point; where they would cover another point or label, beyond the end of its stick
function placeMisses(list) {
  const b = axM.value.box
  const width = (m) => m.text.length * 6.6 + 4
  const near = (y, v) => Math.abs(y - v) < 12
  const done = []
  for (const m of list.filter((q) => q.text)) {
    const x0 = m.tx - width(m)
    if (list.some((q) => q !== m && q.x > x0 - 5 && q.x < m.tx + 3 && near(q.y, m.ty)) || done.some((q) => q.tx > x0 && q.tx - width(q) < m.tx && near(q.ty, m.ty))) {
      m.tx = Math.min(b.r - 5, m.x + width(m) / 2)
      m.ty = Math.max(b.t + 9, Math.min(b.b - 9, m.y + (m.up ? -15 : 15)))
    }
    done.push(m)
  }
  return list
}

// ---- the doubling line ---------------------------------------------------------------------------
const first = computed(() => pts.value.reduce((a, p) => (p.x < a.x ? p : a), pts.value[0]))
const doubleAt = (x) => first.value.y * 2 ** ((x - first.value.x) / props.doubling)
const dblPath = computed(() => {
  if (!props.doubling || !state.dbl || !ax.value.ready) return ''
  const b = ax.value.box
  const [x1, x2] = [first.value.x, specs.value.xLin.max]
  let d = ''
  for (let i = 0; i <= 120; i++) {
    const x = x1 + ((x2 - x1) * i) / 120
    const y = Math.max(b.t - 300, Math.min(b.b + 300, py(doubleAt(x))))
    d += `${i ? 'L' : 'M'}${px(x).toFixed(1)} ${y.toFixed(1)}`
  }
  return d
})

// ---- the ruler: two clicked points, the lower one first ---------------------------------------------
function bracket(i, j) {
  if (!props.ruler || i == null || j == null) return null
  const two = [i, j].map((k) => marks.value.find((q) => q.i === k))
  if (two.some((q) => !q || q.y <= 0)) return null
  const [a, b] = two[0].y <= two[1].y ? two : [two[1], two[0]]
  const f = b.y / a.y
  return { a, b, f, tens: Math.log10(f), twos: Math.log2(f) }
}
const pair = computed(() => bracket(state.from, state.pick))
const before = computed(() => (state.prev ? bracket(...state.prev) : null))
const inWords = (v, sig) => (v >= 1e9 ? `${fmt(Number((v / 1e9).toPrecision(sig)))} billion` : v >= 1e6 ? `${fmt(Number((v / 1e6).toPrecision(sig)))} million` : fmt(v, { digits: v < 10 ? 1 : 0 }))

// ---- pointer ---------------------------------------------------------------------------------------
let grab = null
function onPress(p) {
  const hit = joined.value ? binAt(p) : marks.value.find((q) => Math.hypot(q.px - p.x, q.py - p.y) < 10)
  const d = (q) => Math.hypot(q.x - p.x, q.y - p.y)
  if (linLine.value) {
    const [e0, e1] = linLine.value.ends
    if (d(e0) < 14) { grab = { end: 0, other: linLine.value.f(xEnds.value[1]) }; return }
    if (d(e1) < 14) { grab = { end: 1, other: linLine.value.f(xEnds.value[0]) }; return }
  }
  if (hit && props.ruler) {
    grab = null
    if (state.pick === hit.i) { state.pick = null; state.from = null; state.prev = null; return }
    if (state.from != null) state.prev = [state.from, state.pick]
    state.from = state.from == null ? state.pick : null
    state.pick = hit.i
    return
  }
  if (hit) { state.pick = state.pick === hit.i ? null : hit.i; grab = null; return }
  if (linLine.value) {
    const yLine = axLin.value.y(linLine.value.f(axLin.value.xInv(p.x)))
    grab = Math.abs(yLine - p.y) < 14 ? { move: axLin.value.yInv(p.y) - state.lin.c } : null
    return
  }
  if (logLine.value) { grab = { turn: true }; onDrag(p); return }
  grab = null
}
function onDrag(p) {
  if (!grab) return
  if (grab.turn) {
    const L = logs.value
    const dx = Math.log10(axLog.value.xInv(p.x)) - L.xbar
    if (Math.abs(dx) < 0.12) return
    slope.value = Math.round(((Math.log10(axLog.value.yInv(p.y)) - L.ybar) / dx) * 100) / 100
    return
  }
  const v = axLin.value.yInv(p.y)
  if (grab.move != null) { state.lin.c = v - grab.move; return }
  const [xL, xR] = xEnds.value
  const yL = grab.end === 0 ? v : grab.other
  const yR = grab.end === 1 ? v : grab.other
  const m = (yR - yL) / (xR - xL)
  state.lin = { m, c: yL - m * xL }
}

// ---- controls -------------------------------------------------------------------------------------
const xUnit = computed(() => unitOf(props.xLabel) || nameOf(props.xLabel) || 'steps')
const actions = computed(() => {
  const out = []
  if (props.line && props.fit && bothLin.value) out.push({ id: 'best', label: 'best line' })
  if (props.line && bothLog.value && logs.value) {
    out.push({ id: 'one', label: 'slope 1' })
    if (props.descend) out.push({ id: 'descend', label: 'descend' })
  }
  if (props.doubling) out.push({ id: 'doubling', label: `doubling every ${fmt(props.doubling)} ${xUnit.value}${props.doubling === 1 ? '' : 's'}` })
  return out
})
const active = computed(() => {
  const on = []
  if (state.dbl) on.push('doubling')
  if (linLine.value && linFit.value && Math.abs(state.lin.m - linFit.value.a) < 1e-9 && Math.abs(state.lin.c - linFit.value.b) < 1e-9) on.push('best')
  if (bothLog.value && state.s === 1 && state.n === 0) on.push('one')
  return on
})
function act(id) {
  if (id === 'best') state.lin = { m: linFit.value.a, c: linFit.value.b }
  else if (id === 'one') { state.s = 1; state.n = 0 }
  else if (id === 'descend') { const s = state.s ?? 1; state.s = s - props.eta * dS(s); state.n += 1 }
  else if (id === 'doubling') state.dbl = !state.dbl
}
function setAxis(which, id) { state[which] = id.endsWith('log') }
function reset() { state.$reset() }

const named = computed(() => {
  const want = Array.isArray(props.bins) ? props.bins : String(props.bins || '').split(',')
  return want.map((n) => pts.value.find((p) => p.name === String(n).trim())).filter(Boolean)
})
const readout = computed(() => {
  if (!ready.value) return []
  const out = []
  if (linLine.value) {
    const ux = unitOf(props.xLabel)
    const uy = unitOf(props.yLabel)
    out.push(
      { label: `slope${uy && ux ? ` (${uy} per ${ux})` : ''}`, value: fmt(state.lin.m, { sig: 3 }), tone: 'accent' },
      { label: `the line at ${first.value.name || fmt(first.value.x)}${uy ? ` (${uy})` : ''}`, value: fmt(linLine.value.f(first.value.x), { digits: 0 }) },
    )
  }
  if (logLine.value) {
    out.push(
      { label: 'slope of the line', value: fmt(state.s, { digits: 3 }), tone: 'accent', note: `tenfold steps of ${nameOf(props.yLabel)} per tenfold step of ${nameOf(props.xLabel)}` },
      { label: '*S* of the logs', value: fmt(sOf(state.s), { digits: sOf(state.s) < 0.001 ? 5 : 3 }) },
    )
    if (props.descend) out.push(
      { label: '*η*, steps taken', value: `${fmt(props.eta)}, ${state.n}` },
      { wide: 'slope ← slope − *η* × [*dS*|*d* slope]', tone: 'dim' },
    )
    if (atBest.value) out.push({ wide: `settled: ${pm(logs.value.best, logs.value.se)}`, tone: 'accent' })
  }
  if (state.dbl && props.doubling) {
    const last = pts.value.reduce((a, p) => (p.x > a.x ? p : a), pts.value[0])
    out.push({ label: `doubling line, ${fmt(last.x)}`, value: fmt(doubleAt(last.x), { sig: 3 }) })
  }
  const p = state.pick == null ? null : pts.value.find((q) => q.i === state.pick)
  if (pair.value) {
    const q = pair.value
    const count = (v) => (joined.value ? fmt(v, { trim: 0, digits: 3 }) : inWords(v, 3))
    out.push(
      { label: q.a.name, value: count(q.a.y) },
      { label: q.b.name, value: count(q.b.y) },
      { label: 'factor', value: `× ${inWords(q.f, 2)}`, tone: 'accent' },
      { label: 'tenfold steps', value: fmt(q.tens, { digits: 1 }) },
      { label: 'doublings', value: fmt(q.twos, { digits: 1 }) },
    )
  } else if (p && joined.value) {
    out.push(
      { wide: p.name || withUnit(p.x, unitOf(props.xLabel)), tone: 'accent' },
      { label: nameOf(props.yLabel) || 'count', value: fmt(p.y, { trim: 0, digits: 3 }), unit: unitOf(props.yLabel) },
    )
  } else if (p) {
    const ux = unitOf(props.xLabel)
    const uy = unitOf(props.yLabel)
    out.push(
      { wide: p.name || 'the point', tone: 'accent' },
      { wide: `${withUnit(p.x, ux)}; ${withUnit(p.y, uy)}` },
    )
  }
  // the line mode, nothing pressed: the counts of the bins the slide names
  if (!p && !pair.value && joined.value && named.value.length) {
    out.push({ wide: `${nameOf(props.yLabel) || 'count'} in the bin`, tone: 'dim' })
    for (const b of named.value) out.push({ label: b.name, value: fmt(b.y, { trim: 0, digits: 3 }) })
  }
  if (!p && !out.length) out.push({ wide: joined.value ? (props.ruler ? 'press two bins: the factor' : 'press a bin: its count') : props.ruler ? 'click two points: the factor' : 'click a point: its two numbers', tone: 'dim' })
  return out
})
const instruction = computed(() => (joined.value ? (props.ruler ? 'Switch the axis. Press two bins: the factor between them.' : 'Switch the axis. Press a bin: its count.') : props.ruler ? 'Switch the axis. Click two points. Press the doubling line.' : props.descend ? 'Set both axes to log, then press descend.' : props.doubling ? 'Switch the axis. Press the doubling line.' : 'Switch the axes.'))
</script>

<template>
  <DemoFrame class="lga" :ready="ready" side="18.5rem" :instruction="instruction">
    <template #plot>
      <div class="lga-stack" :class="{ 'lga-two': strip }">
        <DemoPlot v-slot="{ id }" :box="box" interactive :label="`${nameOf(yLabel)} against ${nameOf(xLabel)}: ${state.xLog ? 'logarithmic' : 'linear'} x axis, ${state.yLog ? 'logarithmic' : 'linear'} y axis`" @press="onPress" @drag="onDrag" @release="grab = null">
          <g v-if="ax.ready" :clip-path="`url(#${id})`">
            <path v-if="joinPath" class="dm-line" :d="joinPath" />
            <path v-if="dblPath" class="lga-dbl" :d="dblPath" />
            <template v-if="linLine">
              <line class="dm-line dm-grab" :x1="linLine.x1" :y1="linLine.y1" :x2="linLine.x2" :y2="linLine.y2" />
              <circle v-for="(e, i) in linLine.ends" :key="'h' + i" class="dm-dot dm-grab" :cx="e.x" :cy="e.y" r="6" />
            </template>
            <template v-if="logLine">
              <line class="dm-line dm-grab" :x1="logLine.x1" :y1="logLine.y1" :x2="logLine.x2" :y2="logLine.y2" />
              <path class="lga-pivot" :d="`M${logLine.pivot.x - 6} ${logLine.pivot.y}h12M${logLine.pivot.x} ${logLine.pivot.y - 6}v12`" />
            </template>
          </g>
          <DemoAxes :axis="ax" :clip="id" />
          <g v-if="ax.ready">
            <mask v-if="pair || before" :id="`${id}-names`" maskUnits="userSpaceOnUse" :x="0" :y="0" :width="ax.box.r + 40" :height="ax.box.b + 40">
              <rect x="0" y="0" :width="ax.box.r + 40" :height="ax.box.b + 40" fill="#fff" />
              <template v-for="p in marks" :key="'m' + p.i">
                <rect v-if="p.label" :x="p.label.x - (p.label.anchor === 'end' ? p.name.length * 5.6 + 1 : 1)" :y="p.label.y - 9" :width="p.name.length * 5.6 + 2" height="18" fill="#000" />
              </template>
            </mask>
            <g v-if="before" class="lga-before" :mask="`url(#${id}-names)`">
              <path class="lga-ruler-foot" :d="`M${before.a.px} ${before.a.py}H${before.b.px}`" />
              <path class="lga-ruler" :d="`M${before.b.px - 5} ${before.a.py}h10M${before.b.px} ${before.a.py}V${before.b.py}`" />
            </g>
            <g v-if="pair" :mask="`url(#${id}-names)`">
              <path class="lga-ruler-foot" :d="`M${pair.a.px} ${pair.a.py}H${pair.b.px}`" />
              <path class="lga-ruler" :d="`M${pair.b.px - 5} ${pair.a.py}h10M${pair.b.px} ${pair.a.py}V${pair.b.py}`" />
            </g>
            <circle v-if="pair" class="lga-ring" :cx="marks[state.from].px" :cy="marks[state.from].py" r="9" />
            <circle v-if="state.pick != null && marks[state.pick]" class="lga-ring" :cx="marks[state.pick].px" :cy="marks[state.pick].py" r="9" />
            <circle v-for="p in marks" :key="'p' + p.i" class="dm-point" :cx="p.px" :cy="p.py" :r="joined ? 2.8 : 4.5" />
            <template v-for="p in marks" :key="'l' + p.i">
              <text v-if="p.label" class="dm-text dm-halo" :x="p.label.x" :y="p.label.y" :text-anchor="p.label.anchor" dy="0.33em">{{ p.name }}</text>
            </template>
          </g>
        </DemoPlot>
        <DemoPlot v-if="strip" v-slot="{ id }" :box="boxM" label="the miss of each point from the fitted line, in percent">
          <g v-if="axM.ready" :clip-path="`url(#${id})`">
            <line class="dm-ref-solid" :x1="axM.box.l" :x2="axM.box.r" :y1="axM.y(0)" :y2="axM.y(0)" />
            <template v-for="m in missMarks" :key="m.i">
              <line class="lga-miss" :x1="m.x" :x2="m.x" :y1="m.y0" :y2="m.y" />
              <circle class="dm-point" :cx="m.x" :cy="m.y" r="4" />
              <text v-if="m.text" class="dm-text dm-halo" :x="m.tx" :y="m.ty" text-anchor="end" dy="0.33em">{{ m.text }}</text>
            </template>
          </g>
          <DemoAxes :axis="axM" :clip="id" />
        </DemoPlot>
      </div>
    </template>
    <template #controls>
      <DemoButtons v-if="canX" label="x axis" :buttons="[{ id: 'x-linear', label: 'linear' }, { id: 'x-log', label: 'log' }]" :active="state.xLog ? 'x-log' : 'x-linear'" @press="(id) => setAxis('xLog', id)" />
      <DemoButtons v-if="canY" label="y axis" :buttons="[{ id: 'y-linear', label: 'linear' }, { id: 'y-log', label: 'log' }]" :active="state.yLog ? 'y-log' : 'y-linear'" @press="(id) => setAxis('yLog', id)" />
      <DemoSlider v-if="line && bothLog && logs" v-model="slope" label="slope" :min="0.5" :max="2.5" :step="0.01" :format="{ digits: 3, trim: 2 }" />
      <DemoButtons :buttons="actions" :active="active" reset @press="act" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.lga-dbl { fill: none; stroke: var(--demo-c2); stroke-width: 1.6; stroke-dasharray: 6 4; }
.lga-stack { display: grid; grid-template: minmax(0, 1fr) / minmax(0, 1fr); gap: 0.35rem; min-width: 0; min-height: 0; }
.lga-two { grid-template-rows: minmax(0, 1.35fr) minmax(0, 1fr); }
.lga-miss { stroke: var(--demo-c2); stroke-width: 2; }
.lga-pivot { fill: none; stroke: var(--demo-c2); stroke-width: 1.6; }
.lga-ring { fill: none; stroke: var(--demo-c1); stroke-width: 1.8; }
.lga-ruler { fill: none; stroke: var(--demo-c1); stroke-width: 2.4; }
.lga-ruler-foot { fill: none; stroke: var(--demo-c1); stroke-width: 1.2; stroke-dasharray: 3 4; }
.lga-before .lga-ruler, .lga-before .lga-ruler-foot { stroke: var(--dim); }
</style>
