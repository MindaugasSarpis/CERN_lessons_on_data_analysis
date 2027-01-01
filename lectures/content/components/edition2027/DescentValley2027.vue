<!--
  DescentValley (2027) — S(a, b) = Σ (y_i − a·x_i − b)² of a straight line
  through the yearly means, as a surface over the slope a and the constant
  term b that turns in 3D, with the path of gradient descent on it recomputed
  from the step size η, the number of steps and the start.

    <DescentValley src="p10_yearly_means" :eta="0.003" :steps="0" :start="0" unit="per-year" class="fig-fill mt-sm" />
    <DescentValley src="p10_yearly_means" :eta="0.003" :steps="0" unit="per-year" arrow line :contours="[4.3, 4.6, 5.11, 6, 8, 12]" class="fig-fill mt-sm" />

  Props
    src        the data file: { years, means }; from, x0: the first year used and
               the year where x = 0 (both default 2015)
    eta        the step size shown first (0.0005 to 0.0045 in steps of 0.0001)
    steps      the steps shown first (0 to 500)
    start      which of `starts` is shown first (0, 1, 2)
    starts     the starts, [a (per year), b] each
    aRange, bRange, sTop   the box: slope per year, constant term, the top of S
    unit       "per-year" (a in °C per year on the axis and in the readout) or "per-decade"
    arrow      true: an arrow at the point shown, the way the next step goes (false)
    line       true: a second panel, the yearly means with the line a·x + b of the
               step shown, on the same controls (false)
    contours   values of S whose contours are drawn on the surface (none)
    syncId     a suffix for a second copy on one slide

  The slider turns --warn beyond the largest step size that settles, 2 ÷ (how
  fast the gradient changes across the valley). Steps: 0, 1, 2, 3, 10, 100,
  500, or "play" (0 to 500 in 4 s on a logarithmic clock, so the first steps
  are seen one by one). A path that leaves the box is cut at its edge and the
  readout says "flies off at step k". Views: along the valley, across it,
  from above; a drag turns it. No error bars, no logarithmic axis.

  arrow: the step is −η (∂S/∂a, ∂S/∂b). The arrow starts at the point shown
  and has the step's direction as the box draws it (a and b each on its own
  axis: from (0, 8) the step is +0.0609 along a and +0.0020 along b, so the
  arrow lies along a). Its length is fixed, 0.3 where the a edge is 1.7: it
  says which way, not how far, and does not change with η. It tilts down as
  the surface falls along it, its tip no lower than S gets on that straight
  way (from (0, 8): 4.755 at a = 0.0353, so 6° of tilt) and by 45° at most.
  Drawn over everything, with a head in two planes, so it reads from above
  as from the side; no arrow once both partial derivatives print as 0.00, or
  after the path has flown off. The readout says under the partial
  derivatives what the arrow is. The start's label is then the word "start"
  alone, and it moves from above its point to below it when the arrow there
  points upwards on the screen (from (0, 8); not from the other two starts).
  In the views "along" and "across" the arrow as that view shows it
  decides. In the view from above the label stays above its point unless
  the arrow there points up the picture (none of the three starts): from
  (0, 8) the arrows of steps 1 and 3 point back past the start, under the
  label. With the arrow the lowest point's label stands 10 px lower: from
  (0.3, 7.5) the arrows run just under that point.

  line: the plots become the surface (its colour key a bar under it) and,
  beside it, DescentLinePlot.vue: the line of the step shown thick, the lines
  of earlier steps thin, the best line dashed and named at the bottom right
  ("dashed: lowest S"), the step number at the top left. The S axis counts
  9, 12, 15 and the key 6, 9, 12, 15 (in the opening view a "5" on the axis
  would stand on the a axis' "0.4", and a "6" close above it). The numbers of that line (a, b, S) stand under its panel; the
  controls keep the right column, wrapped to its width, with the partial
  derivatives under them. One state drives both pictures. After the path
  has left the box the line is drawn in --warn.

  contours: each is the ellipse of the (a, b) with that S, cut at the box,
  a thin line on the surface; from above they make the contour map. A value
  not between S_min and the top of the box is left out. Seen from above the
  arrow is not square to the contour it starts on (79° to it at (0, 8)): a
  and b have different scales on their axes.

  Numbers checked (data2027/p10_yearly_means.json, 2015–2024, x = year − 2015;
  brief P10, 1.3), a in °C per year:
    starts (0, 8.0) S = 5.11 · (0.3, 7.5) S = 14.00 · on the valley floor (−0.05, 8.55) S = 7.03
    lowest point (0.105, 7.56), S = 4.19
    η = 0.003 from (0, 8): step 1 (0.0609, 8.0020) S = 4.944 · 2 (0.0171, 7.9874) ·
      3 (0.0521, 7.9854) · 10 (0.0432, 7.935) · 100 (0.0923, 7.640) S = 4.208 ·
      500 (0.1052, 7.5591) S = 4.1890; partial derivatives at the start −20.30, −0.65
    the gradient changes by 584.35 across the valley and 5.647 along it; the
      steps settle below 2 ÷ 584.35 = 0.00342
    η = 0.0035: wider each step (S passes 1000 at step 90)
    η = 0.004: leaves the box at step 6 (S − S_min passes 100 at step 10)
    from (0.3, 7.5): partial derivatives +105.70, +16.35; steps (−0.017, 7.451),
      (0.221, 7.490), (0.041, 7.463)
    from (−0.05, 8.55): +0.70, +5.85; steps (−0.052, 8.532), (−0.046, 8.517),
      (−0.046, 8.500): no zigzag
    the arrow's direction, the next step with η = 0.003: from (0, 8) +0.0609, +0.0020;
      at step 1 −0.0438, −0.0146; at step 2 +0.0350, −0.0019; at step 3 −0.0243, −0.0112;
      partial derivatives at steps 1, 2, 3: +14.59, +4.87 · −11.67, +0.64 · +8.11, +3.75;
      at step 100 −0.07, +0.46; both print as 0.00 from step 365 (no arrow from there)
    a within 0.0005 of the best slope 0.1052 from step 291
    contours 4.3, 4.6, 5.11, 6, 8, 12: 5.11 passes through the start (0, 8)
  The box: a from −0.15 to 0.40 °C per year, b from 6.3 to 8.8 °C, S up to 15:
  the three starts and their first ten steps lie inside.
-->
<script setup>
import { computed, onBeforeUnmount, ref } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoScene3D from 'slidev-addon-course/components/demo/DemoScene3D.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import DescentLinePlot from './DescentLinePlot.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { lineFit, lineGrad, lineS, steepness } from 'slidev-addon-course/demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  from: { type: Number, default: 2015 },
  x0: { type: Number, default: 2015 },
  eta: { type: Number, default: 0.003 },
  steps: { type: Number, default: 0 },
  start: { type: Number, default: 0 },
  starts: { type: Array, default: () => [[0, 8], [0.3, 7.5], [-0.05, 8.55]] },
  aRange: { type: Array, default: () => [-0.15, 0.4] },
  bRange: { type: Array, default: () => [6.3, 8.8] },
  sTop: { type: Number, default: 15 },
  unit: { type: String, default: 'per-year' },
  arrow: { type: Boolean, default: false },
  line: { type: Boolean, default: false },
  contours: { type: Array, default: () => [] },
  syncId: { type: String, default: '' },
})

const MAX = 500
const CHOICES = [0, 1, 2, 3, 10, 100, 500]
const PLAY_MS = 4000
const GRID = 97
const VIEW = { azim: 150, elev: 35 }      // the opening view
const VIEWS = [                           // the three under the "view" buttons
  { id: 'along', label: 'along the valley', azim: 147.5, elev: 10 },
  { id: 'across', label: 'across it', azim: 57.5, elev: 10 },
  { id: 'above', label: 'from above', azim: -90, elev: 90 },
]
const ARROW = 0.3                  // the arrow's length, in the units of the box (its a edge is 1.7 long)
const ARROW_OFF = 0.035            // … and how far from the point it starts
const CONTOUR_N = 240              // points on one contour
const data = useData(() => props.src)
const sel = computed(() => {
  const d = data.value
  if (!d) return null
  const i = d.years.indexOf(props.from)
  return { x: d.years.slice(i).map((v) => v - props.x0), y: d.means.slice(i) }
})
const ready = computed(() => !!sel.value)
const k = computed(() => (props.unit === 'per-decade' ? 10 : 1))        // the slope as shown = k · a per year
const perWord = computed(() => (props.unit === 'per-decade' ? '°C per decade' : '°C per year'))
const fit = computed(() => (sel.value ? lineFit(sel.value.x, sel.value.y) : null))
const etaMax = computed(() => (sel.value ? 2 / steepness(sel.value.x).across : 1))
const round = (v, d) => Number(v.toFixed(d))

const state = useDemoSync(`DescentValley${props.syncId}`, {
  eta: props.eta,
  n: Math.max(0, Math.min(MAX, Math.round(props.steps))),
  start: props.starts[props.start] ? props.start : 0,
  view: null,
})

// ---- the descent -----------------------------------------------------------------------------
const box = computed(() => [[props.aRange[0] * k.value, props.aRange[1] * k.value], props.bRange, [Math.floor(fit.value.S), props.sTop]])
const inBox = (p) => p.every((v, j) => Number.isFinite(v) && v >= box.value[j][0] && v <= box.value[j][1])
function exitPoint(q, p) {
  let t = 1
  for (let j = 0; j < 3; j++) {
    const d = p[j] - q[j]
    if (!Number.isFinite(p[j])) { t = 0; continue }
    if (p[j] > box.value[j][1]) t = Math.min(t, (box.value[j][1] - q[j]) / d)
    else if (p[j] < box.value[j][0]) t = Math.min(t, (box.value[j][0] - q[j]) / d)
  }
  return q.map((v, j) => v + (Number.isFinite(p[j]) ? (p[j] - v) * t : 0))
}
const rows = computed(() => {
  if (!sel.value) return []
  const { x, y } = sel.value
  let [a, b] = props.starts[state.start]
  const out = [[a, b, lineS(x, y, a, b)]]
  for (let i = 0; i < MAX; i++) {
    const [ga, gb] = lineGrad(x, y, a, b)
    a -= state.eta * ga
    b -= state.eta * gb
    out.push([a, b, lineS(x, y, a, b)])
  }
  return out
})
const offAt = computed(() => rows.value.findIndex((r) => !inBox([k.value * r[0], r[1], r[2]])))
const flown = computed(() => offAt.value >= 0 && offAt.value <= state.n)
const grows = computed(() => state.eta > etaMax.value)

// ---- the scene --------------------------------------------------------------------------------
const startLabel = (s) => `(${fmt(k.value * s[0], { digits: 2, trim: 0 })}, ${fmt(s[1], { digits: 2, trim: 1 })})`
const axes = computed(() => {
  const [A, B, Z] = box.value
  const ticksOf = (lo, hi, step) => { const out = []; for (let i = Math.ceil(lo / step - 1e-9); i * step <= hi + 1e-9; i++) out.push(round(i * step, 6)); return out }
  const aStep = 0.1 * k.value
  return [
    { label: `a (${perWord.value})`, lo: A[0], hi: A[1], len: 1.7, ticks: ticksOf(A[0], A[1], aStep).filter((_, i) => i % 2 === 1), decimals: k.value === 1 ? 1 : 0 },
    { label: 'b (°C)', lo: B[0], hi: B[1], len: 1.25, ticks: ticksOf(B[0], B[1], 0.5), decimals: 1 },
    { label: 'S (°C²)', lo: Z[0], hi: Z[1], len: 0.9, ticks: props.line ? sTicksLine.value.filter((v) => v - Z[0] >= 3) : ticksOf(Z[0], Z[1], 5), decimals: 0 },
  ]
})
// With `line` the picture is smaller, and in the opening view the S axis' "5" would stand on the
// a axis' "0.4" at the corner they share, and a "6" close above it: there the axis counts in threes
// from 3 above the floor (9, 12, 15). The key under the picture has the 6 as well.
const sTicksLine = computed(() => {
  const Z = box.value[2]
  const out = []
  for (let v = Math.ceil(Z[0] / 3) * 3; v <= Z[1] + 1e-9; v += 3) if (v - Z[0] >= 1.5) out.push(v)
  return out
})
const heights = computed(() => {
  if (!sel.value) return null
  const { x, y } = sel.value
  const [A, B] = box.value
  const z = []
  for (let j = 0; j < GRID; j++) {
    const b = B[0] + ((B[1] - B[0]) * j) / (GRID - 1)
    for (let i = 0; i < GRID; i++) {
      const a = (A[0] + ((A[1] - A[0]) * i) / (GRID - 1)) / k.value
      z.push(round(lineS(x, y, a, b), 4))
    }
  }
  return z
})
const spec = computed(() => {
  if (!fit.value) return null
  const f = fit.value
  const Z = box.value[2]
  return {
    explain3d: 1,
    name: 'descent-valley',
    label: 'S of a straight line as a surface over its slope and its constant term: a narrow valley',
    axes: axes.value,
    view: { ...VIEW, dist: 5, turn: 60 },
    views: VIEWS,
    // under the picture (`line`) 4.2 and 5 would stand on each other: there the key counts in threes, as the S axis does
    key: { label: 'S (°C²)', ticks: props.line ? [Math.ceil(f.S * 10) / 10, ...sTicksLine.value.filter((v) => v < Z[1]), Z[1]] : [Math.ceil(f.S * 10) / 10, 5, 10, Z[1]], decimals: 1 },
    layers: [
      { type: 'surface', grid: { nx: GRID, ny: GRID }, z: 'data:S', palette: 'viridis', range: [round(f.S, 2), Z[1]] },
      ...contourLayers.value,
      { type: 'marker', at: [round(k.value * f.a, 4), round(f.b, 4), round(f.S, 4)], label: `(${fmt(k.value * f.a, { digits: k.value === 1 ? 3 : 2 })}, ${fmt(f.b, { digits: 2 })})`, color: 'c2', lift: 0.1, dx: 10, dy: props.arrow ? 24 : 14 },   // lower with the arrow: from (0.3, 7.5) the arrows run just under the point
    ],
  }
})
const sceneData = computed(() => ({ S: heights.value }))

// ---- contours: the (a, b) of one S, an ellipse around the lowest point, cut at the box ---------
// S = S_min + δᵀ M δ with δ = (a − â, b − b̂) and M = [[Σx², Σx], [Σx, N]] = L Lᵀ: Lᵀ δ lies on a circle of radius √(S − S_min).
const contourLayers = computed(() => {
  if (!fit.value || !props.contours.length) return []
  const f = fit.value
  const { x } = sel.value
  const l11 = Math.sqrt(x.reduce((t, v) => t + v * v, 0))
  const l21 = x.reduce((t, v) => t + v, 0) / l11
  const l22 = Math.sqrt(x.length - l21 * l21)
  const [A, B, Z] = box.value
  const inside = (q) => q[0] >= A[0] && q[0] <= A[1] && q[1] >= B[0] && q[1] <= B[1]
  // the point of the box's edge between q (inside) and p (outside)
  const edge = (q, p) => {
    let t = 1
    for (const [j, R] of [[0, A], [1, B]]) {
      if (p[j] > R[1]) t = Math.min(t, (R[1] - q[j]) / (p[j] - q[j]))
      else if (p[j] < R[0]) t = Math.min(t, (R[0] - q[j]) / (p[j] - q[j]))
    }
    return [q[0] + (p[0] - q[0]) * t, q[1] + (p[1] - q[1]) * t]
  }
  const out = []
  for (const level of props.contours) {
    if (!(level > f.S && level < Z[1])) continue
    const r = Math.sqrt(level - f.S)
    const pts = []
    for (let i = 0; i < CONTOUR_N; i++) {
      const t = (2 * Math.PI * i) / CONTOUR_N
      const db = (r * Math.sin(t)) / l22
      pts.push([k.value * (f.a + (r * Math.cos(t) - l21 * db) / l11), f.b + db])
    }
    const first = pts.findIndex((q, i) => inside(q) && !inside(pts[(i + CONTOUR_N - 1) % CONTOUR_N]))
    const runs = []
    if (first < 0) { if (inside(pts[0])) runs.push({ pts, closed: true }) } else {
      let run = null
      for (let n = 0; n < CONTOUR_N; n++) {
        const i = (first + n) % CONTOUR_N
        const q = pts[i]
        if (inside(q)) {
          if (!run) { run = { pts: [edge(q, pts[(i + CONTOUR_N - 1) % CONTOUR_N])], closed: false }; runs.push(run) }
          run.pts.push(q)
          const next = pts[(i + 1) % CONTOUR_N]
          if (!inside(next)) { run.pts.push(edge(q, next)); run = null }
        }
      }
    }
    for (const run of runs) out.push({ type: 'line', x: run.pts.map((q) => round(q[0], 5)), y: run.pts.map((q) => round(q[1], 5)), z: level, color: 'fg', width: 1, opacity: 0.6, lift: 0.04, closed: run.closed })
  }
  return out
})
const overlay = computed(() => {
  if (!rows.value.length) return null
  const pa = []
  const pb = []
  const ps = []
  let end = null
  for (let i = 0; i <= state.n; i++) {
    const r = rows.value[i]
    const p = [k.value * r[0], r[1], r[2]]
    if (inBox(p)) { pa.push(p[0]); pb.push(p[1]); ps.push(p[2]); end = p; continue }
    end = exitPoint(end, p)
    pa.push(end[0]); pb.push(end[1]); ps.push(end[2])
    break
  }
  const s = props.starts[state.start]
  const r5 = (v) => round(v, 5)
  return {
    explain3d: 1,
    name: 'descent-path',
    label: 'the path of gradient descent',
    axes: axes.value,
    layers: [
      { type: 'line', x: pa.map(r5), y: pb.map(r5), z: ps.map(r5), color: 'c1', width: 2.4, lift: 0.08 },
      { type: 'marker', at: [k.value * s[0], s[1], round(rows.value[0][2], 4)], label: props.arrow ? 'start' : `start ${startLabel(s)}`, color: 'c1', lift: 0.1, anchor: 'end', dx: props.arrow ? -14 : -10, dy: startDy.value },
      { type: 'marker', at: end.map(r5), label: flown.value ? 'flies off' : '', color: flown.value ? 'warn' : 'c1', radius: 3.8, lift: 0.09, dx: 10, dy: 14 },
      ...arrowLayers.value,
    ],
  }
})

// The start's label stands left of its point and above it. With the arrow it is the word alone
// (the chosen start button and the axes give the place), and it stands below instead when the
// arrow of the start points upwards on the screen: out of the arrow's way.
//   opening view, turning or dragged: the arrow as it lies seen from above (b upwards) and in the
//     opening view, together;
//   "along", "across": the arrow in that view (from (0, 8) across the valley the label goes above,
//     clear of the lowest point's label, which stands right under it there);
//   "above": above unless the arrow points up the picture, so that the arrows of later steps,
//     which point back past the start, pass under the label.
const startDy = computed(() => {
  if (!props.arrow || !sel.value) return -12
  const { ux, uy } = wayFrom(...props.starts[state.start])
  const named = state.view && !state.view.spin ? VIEWS.find((v) => v.id === state.view.view) : null
  if (named?.id === 'above') return uy > 0.5 ? 20 : -16
  const { azim, elev } = named ?? VIEW
  const az = (azim * Math.PI) / 180
  const sx = -Math.sin(az) * ux + Math.cos(az) * uy                   // the same direction on the screen in that view:
  const sy = -Math.sin((elev * Math.PI) / 180) * (Math.cos(az) * ux + Math.sin(az) * uy)     // to the right, upwards
  return (named ? 0 : uy) + sy / (Math.hypot(sx, sy) || 1) > 0 ? 20 : -16
})

// ---- the arrow: which way the next step goes from the point shown -----------------------------
// The step is −η (∂S/∂a, ∂S/∂b). The arrow has its direction as the box draws it (a and b each in
// the units of their own axis) and a fixed length: it says which way, not how far. It tilts down
// as the surface falls along it, but its tip goes no lower than S gets on that straight way (and
// the tilt is 45° at most): in a narrow valley it lies nearly level, across to the other wall. It
// is drawn over everything, with a head in two planes (flat and upright), so it reads from above
// as from the side.
const per = computed(() => axes.value.map((ax) => ax.len / (ax.hi - ax.lo)))     // the box's units per unit of each axis
// the step's direction from (a, b) on the floor of the box (length 1), and the surface's fall along it
function wayFrom(a, b) {
  const [ga, gb] = lineGrad(sel.value.x, sel.value.y, a, b)
  const px = -ga * per.value[0] * k.value
  const py = -gb * per.value[1]
  const h = Math.hypot(px, py)
  return { ga, gb, ux: px / h, uy: py / h, slope: ((ga * ga + gb * gb) * per.value[2]) / h }
}
const downhill = computed(() => {
  if (!props.arrow || flown.value || !rows.value.length) return null
  const { x, y } = sel.value
  const [a, b, s] = rows.value[state.n]
  const { ga, gb, ux, uy, slope } = wayFrom(a, b)
  if (Math.abs(ga) < 0.005 && Math.abs(gb) < 0.005) return null       // both print as 0.00: no direction left
  // the lowest S on the straight way of the step: at t = |g|² ÷ (gᵀ H g), H the second derivatives of S
  const gHg = 2 * (x.reduce((t, v) => t + v * v, 0) * ga * ga + 2 * x.reduce((t, v) => t + v, 0) * ga * gb + x.length * gb * gb)
  const tLow = (ga * ga + gb * gb) / gHg
  const drop = Math.max(0, s - lineS(x, y, a - tLow * ga, b - tLow * gb)) * per.value[2]
  const fall = Math.min(1, slope, drop / ARROW)
  const m = Math.hypot(1, fall)
  const t = [ux / m, uy / m, -fall / m]                               // along the arrow
  const n1 = [-uy, ux, 0]                                             // across it, level
  const n2 = [t[1] * n1[2] - t[2] * n1[1], t[2] * n1[0] - t[0] * n1[2], t[0] * n1[1] - t[1] * n1[0]]     // across it, upright
  const at = (u, v = 0, n = n1) => [k.value * a + (u * t[0] + v * n[0]) / per.value[0], b + (u * t[1] + v * n[1]) / per.value[1], s + (u * t[2] + v * n[2]) / per.value[2]]
  const head = 0.3 * ARROW
  const wide = 0.42 * head
  return [
    [at(ARROW_OFF), at(ARROW)],
    [at(ARROW - head, wide), at(ARROW), at(ARROW - head, -wide)],
    [at(ARROW - head, wide, n2), at(ARROW), at(ARROW - head, -wide, n2)],
  ]
})
const arrowLayers = computed(() => {
  if (!downhill.value) return []
  const strokes = (color, width, lift) => downhill.value.map((pts) => ({ type: 'line', x: pts.map((q) => round(q[0], 5)), y: pts.map((q) => round(q[1], 5)), z: pts.map((q) => round(q[2], 5)), color, width, lift }))
  return [...strokes('bg', 5, 10), ...strokes('fg', 2.4, 20)]
})

// ---- controls ---------------------------------------------------------------------------------
const scene = ref(null)
const playing = ref(false)
let raf = 0
let t0 = 0
const stepAt = (u) => (u >= 1 ? MAX : Math.max(0, Math.floor((MAX + 1) ** u - 1)))
const timeOf = (n) => (Math.log(n + 1) / Math.log(MAX + 1)) * PLAY_MS
function stop() { if (raf) cancelAnimationFrame(raf); raf = 0; playing.value = false }
function frameStep(now) {
  const u = (now - t0) / PLAY_MS
  const n = stepAt(u)
  if (n !== state.n) state.n = n
  if (u >= 1) { stop(); return }
  raf = requestAnimationFrame(frameStep)
}
function setSteps(id) {
  if (id !== 'play') { stop(); state.n = id; return }
  if (playing.value) { stop(); return }
  if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { state.n = MAX; return }
  const from = state.n >= MAX ? 0 : state.n
  state.n = from
  t0 = performance.now() - timeOf(from)
  playing.value = true
  raf = requestAnimationFrame(frameStep)
}
function reset() { stop(); state.$reset() }
onBeforeUnmount(stop)

const stepButtons = computed(() => [...CHOICES.map((v) => ({ id: v, label: String(v) })), { id: 'play', label: playing.value ? 'pause' : 'play' }])
const startButtons = computed(() => props.starts.map((s, i) => ({ id: `start${i}`, label: startLabel(s) })))
const viewButtons = computed(() => {
  const ui = scene.value?.ui
  return [
    { id: 'along', label: 'along' }, { id: 'across', label: 'across' }, { id: 'above', label: 'above' },
    ...(ui?.canTurn ? [{ id: 'turn', label: ui.spinning ? 'stop' : 'turn' }] : []),
  ]
})
function setView(id) { if (id === 'turn') scene.value?.toggleSpin(); else scene.value?.toView(id) }

const readout = computed(() => {
  if (!rows.value.length) return []
  if (flown.value) return [{ wide: `flies off at step ${offAt.value}`, tone: 'warn' }]
  const [a, b, s] = rows.value[state.n]
  const [ga, gb] = lineGrad(sel.value.x, sel.value.y, a, b)
  const out = [
    { label: `slope *a* (${perWord.value})`, value: fmt(k.value * a, { digits: k.value === 1 ? 4 : 3 }), tone: 'accent' },
    { label: 'constant term *b* (°C)', value: fmt(b, { digits: 4 }), tone: 'accent' },
    { label: '*S* (°C²)', value: fmt(s, { digits: 4 }) },
    { label: '[∂*S*|∂*a*] , [∂*S*|∂*b*]', value: `${fmt(ga, { digits: 2, sign: true })} , ${fmt(gb, { digits: 2, sign: true })}`, ...(downhill.value ? { note: 'arrow: where the next step goes' } : {}) },
  ]
  if (grows.value) out.push({ wide: 'the steps grow', tone: 'warn' })
  return out
})
// with `line` the numbers of the line (a, b, S) stand under its panel, the rest under the controls
const ofLine = (r) => r.tone === 'accent' || r.label === '*S* (°C²)'
const readoutLine = computed(() => (flown.value ? readout.value : readout.value.filter(ofLine)))
const readoutSide = computed(() => (!props.line ? readout.value : flown.value ? [] : readout.value.filter((r) => !ofLine(r))))
</script>

<template>
  <DemoFrame class="dvy" :ready="ready" :side="line ? '14.5rem' : '23rem'" :cols="line ? '1.74fr 1fr' : ''" instruction="Press 1, 2, 3, then play. Drag the surface to turn it.">
    <template #plot>
      <DemoScene3D ref="scene" v-model:view="state.view" :spec="spec" :data="sceneData" :overlay="overlay" :key-at="line ? 'foot' : 'side'" :label="`S over the slope and the constant term, with ${state.n} steps of gradient descent`" />
      <div v-if="line" class="dvy-data">
        <DescentLinePlot
          :sel="sel"
          :x0="x0"
          :rows="rows"
          :n="state.n"
          :fit="fit"
          :warn="flown"
          :x-every="4"
          :tag="`step ${state.n}`"
          best-label="dashed: lowest *S*"
          :label="`the ten yearly means and the line of step ${state.n} of gradient descent`"
        />
        <div class="demo-readouts dvy-numbers"><DemoReadout :rows="readoutLine" /></div>
      </div>
    </template>
    <template #controls>
      <DemoSlider
        v-model="state.eta"
        label="step size *η*"
        :min="0.0005"
        :max="0.0045"
        :step="0.0001"
        :format="{ digits: 4, trim: 3 }"
        :warn-from="etaMax"
        :stops="[0.001, 0.002, 0.003, 0.004]"
      />
      <DemoButtons label="steps" :buttons="stepButtons" :active="playing ? 'play' : state.n" @press="setSteps" />
      <DemoButtons label="start" :buttons="startButtons" :active="`start${state.start}`" @press="(id) => { stop(); state.start = Number(id.slice(5)) }" />
      <DemoButtons label="view" :buttons="viewButtons" :active="scene?.ui.spinning ? 'turn' : scene?.ui.view" reset @press="setView" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout v-if="readoutSide.length" :rows="readoutSide" />
    </template>
  </DemoFrame>
</template>

<style scoped>
/* with `line`: the second column of the plots, the data over the numbers of the line drawn */
.dvy-data { display: grid; grid-template-rows: minmax(0, 1fr) auto; gap: 0.5rem; min-width: 0; min-height: 0; }
.dvy-numbers { flex: none; }
</style>
