<!--
  DragOneR — Anscombe's four tables on one pair of axes, with the two means
  drawn and r recomputed as a point is dragged: four tables that share the
  means and r, and one point that is enough to move r.

    <DragOneR src="p07_anscombe" class="fig-fill mt-sm" />

  Props
    src          the data file: tables, a list of { x: [...], y: [...] }
    table        the table shown at the start, 1 to 4 (default 1)
    instruction  the line at the foot
    syncId       a suffix for a second copy on one slide

  Draws. The points of the chosen table; a dashed line at the mean of x and
  one at the mean of y. The two lines cut the plot into four quarters: a
  point above both means or below both ("same side") is --c1 and its two
  quarters carry a tint of --c1; a point above one mean and below the other
  ("opposite sides") is --c2, as are its quarters; a point whose x or y
  equals the mean ("on a mean line") is --fg. The colours are those of the
  static figures of the week (viz_p07_r_sides, viz_p07_anscombe). The axes are
  the same for the four tables: the range of all their values, widened to
  even numbers with at least one unit to spare (x 2 to 20, y 2 to 14).

  Controls. "table I", "II", "III", "IV": the table, with its points at
  their places. "reset": the opening table. Press on a point and drag it: it
  follows in steps of 0.1 and stays half a unit inside the frame (x 2.5 to
  19.5, y 2.5 to 13.5); within 0.35 of the x it was taken at it keeps that x,
  so a point can be moved straight up or down. A moved point shows its
  coordinates, with an open circle at the place it came from. The presenter's
  drag is shown in the audience window (useDemoSync).

  r = Σ(x − x̄)(y − ȳ) ÷ √(Σ(x − x̄)² Σ(y − ȳ)²). The sides are counted on whole
  hundredths (x × 100 × N against the sum), so a value equal to its mean is
  seen as such. When every x (or every y) is the same, the readout says
  "not defined".

  Numbers checked (data2027/p07_anscombe.json; p7.json anscombe,
  anscombe_same_opposite, anscombe_moved_i, _iii, _iv, anscombe_iii_line_at_13;
  figures/src/data2027/p7_07_data_visualisation.py)
    every table        11 points, mean of x 9.00, mean of y 7.50, r 0.82
                       (0.8164, 0.8162, 0.8163, 0.8165)
    same · opposite · on a mean line
                       I 10 · 0 · 1, II 9 · 1 · 1, III 9 · 1 · 1, IV 7 · 4 · 0
    III, (13, 12.74) dragged down to (13, 8.5), the line of the other ten
                       r 1.00 (0.99997), mean of y 7.11, 10 · 0 · 1
    IV, (19, 12.5) dragged down to (19, 7.0)
                       r 0.00 (−0.0003), mean of y 7.00, 5 · 6 · 0
    IV, (19, 12.5) dragged left to (8, 12.5): every x is 8
                       r not defined
    I, (14, 9.96) dragged down as far as it goes, (14, 2.5)
                       r 0.23 (0.2273), mean of y 6.82, 7 · 3 · 1
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  table: { type: Number, default: 1 },
  instruction: { type: String, default: 'Press a table. Drag a point and watch r.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const tables = computed(() => data.value?.tables ?? [])
const ready = computed(() => tables.value.length > 0)

// table: which of the tables, from 0 · moved: { index of a point: [x, y] }, the points dragged off their places
const state = useDemoSync(`DragOneR${props.syncId}`, { table: Math.max(0, props.table - 1), moved: {} })

const ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI']
const buttons = computed(() => tables.value.map((_, k) => ({ id: ROMAN[k], label: k === 0 ? `table ${ROMAN[k]}` : ROMAN[k] })))
function show(id) {
  state.moved = {}
  state.table = ROMAN.indexOf(id)
}

// ---- the points and their numbers ------------------------------------------------------------------
const home = computed(() => tables.value[state.table] ?? { x: [], y: [] })
const pts = computed(() => home.value.x.map((x, i) => {
  const m = state.moved[i]
  return m ? { i, x: m[0], y: m[1], moved: true, x0: x, y0: home.value.y[i] } : { i, x, y: home.value.y[i], moved: false }
}))
const stats = computed(() => {
  const P = pts.value
  const n = P.length
  const X = P.map((p) => Math.round(p.x * 100))
  const Y = P.map((p) => Math.round(p.y * 100))
  const SX = X.reduce((s, v) => s + v, 0)
  const SY = Y.reduce((s, v) => s + v, 0)
  let sxy = 0
  let sxx = 0
  let syy = 0
  const count = { same: 0, opposite: 0, on: 0 }
  const side = P.map((_, i) => {
    const dx = X[i] * n - SX                       // whole numbers: 100 N (x − mean of x)
    const dy = Y[i] * n - SY
    sxy += dx * dy
    sxx += dx * dx
    syy += dy * dy
    const s = dx * dy > 0 ? 'same' : dx * dy < 0 ? 'opposite' : 'on'
    count[s] += 1
    return s
  })
  return { n, mx: n ? SX / (100 * n) : 0, my: n ? SY / (100 * n) : 0, r: sxx > 0 && syy > 0 ? sxy / Math.sqrt(sxx * syy) : null, count, side }
})
const two = (v) => fmt(v, { digits: 2 })
const rText = computed(() => (stats.value.r == null ? 'not defined' : two(stats.value.r)))
const readout = computed(() => [
  { label: 'mean of *x*', value: two(stats.value.mx) },
  { label: 'mean of *y*', value: two(stats.value.my) },
  { label: '*r*', value: rText.value, tone: 'accent' },
])
const sides = computed(() => [
  { id: 'same', label: 'same side', n: stats.value.count.same },
  { id: 'opposite', label: 'opposite sides', n: stats.value.count.opposite },
  { id: 'on', label: 'on a mean line', n: stats.value.count.on },
])

// ---- the axes: one range for all the tables --------------------------------------------------------
const range = computed(() => {
  const even = (list) => [2 * Math.floor((Math.min(...list) - 1) / 2), 2 * Math.ceil((Math.max(...list) + 1) / 2)]
  if (!ready.value) return { x: [0, 1], y: [0, 1] }
  return { x: even(tables.value.flatMap((t) => t.x)), y: even(tables.value.flatMap((t) => t.y)) }
})
const plot = usePlotBox()
const ax = useAxis(() => ({
  x: { min: range.value.x[0], max: range.value.x[1], step: 2, minor: 2, label: '*x*' },
  y: { min: range.value.y[0], max: range.value.y[1], step: 2, minor: 2, label: '*y*' },
  margin: { l: 50, r: 16, t: 14 },
}), plot)

const marks = computed(() => {
  const a = ax.value
  if (!a.ready) return null
  const b = a.box
  const mx = a.x(stats.value.mx)
  const my = a.y(stats.value.my)
  return {
    mx, my,
    quarters: [
      { key: 'ul', side: 'opposite', x: b.l, y: b.t, w: mx - b.l, h: my - b.t },
      { key: 'ur', side: 'same', x: mx, y: b.t, w: b.r - mx, h: my - b.t },
      { key: 'll', side: 'same', x: b.l, y: my, w: mx - b.l, h: b.b - my },
      { key: 'lr', side: 'opposite', x: mx, y: my, w: b.r - mx, h: b.b - my },
    ],
    corners: [
      { key: 'ul', side: 'opposite', text: 'opposite sides', x: b.l + 9, y: b.t + 19, anchor: 'start' },
      { key: 'ur', side: 'same', text: 'same side', x: b.r - 9, y: b.t + 19, anchor: 'end' },
      { key: 'll', side: 'same', text: 'same side', x: b.l + 9, y: b.b - 10, anchor: 'start' },
      { key: 'lr', side: 'opposite', text: 'opposite sides', x: b.r - 9, y: b.b - 10, anchor: 'end' },
    ],
    points: pts.value.map((p) => {
      const x = a.x(p.x)
      const y = a.y(p.y)
      const out = { ...p, px: x, py: y, side: stats.value.side[p.i], gx: 0, gy: 0, text: '', tx: x, ty: y, anchor: 'start' }
      if (!p.moved) return out
      out.gx = a.x(p.x0)
      out.gy = a.y(p.y0)
      out.text = `(${fmt(p.x, { digits: 1 })}, ${fmt(p.y, { digits: 1 })})`
      // the coordinates beside the point: the first of eight places (right, left, below, above, then the
      // four corners) that stays in the frame and covers no other point; to the right when none does
      const w = out.text.length * 5.6
      const at = (tx, ty, anchor) => {
        const l = anchor === 'start' ? tx : anchor === 'end' ? tx - w : tx - w / 2
        return { tx, ty, anchor, l, r: l + w, t: ty - 11, b: ty + 4 }
      }
      const places = [
        at(x + 10, y + 5, 'start'), at(x - 10, y + 5, 'end'), at(x, y + 21, 'middle'), at(x, y - 10, 'middle'),
        at(x - 6, y - 9, 'end'), at(x + 6, y + 19, 'start'), at(x + 6, y - 9, 'start'), at(x - 6, y + 19, 'end'),
      ]
      const inFrame = (q) => q.l > b.l + 3 && q.r < b.r - 3 && q.t > b.t + 3 && q.b < b.b - 3
      const free = (q) => pts.value.every((o) => o.i === p.i || a.x(o.x) < q.l - 7 || a.x(o.x) > q.r + 7 || a.y(o.y) < q.t - 7 || a.y(o.y) > q.b + 7)
      const place = places.find((q) => inFrame(q) && free(q)) ?? places.find(inFrame) ?? places[0]
      return { ...out, tx: place.tx, ty: place.ty, anchor: place.anchor }
    }),
  }
})

// ---- dragging ------------------------------------------------------------------------------------------
const STEP = 0.1          // a dragged point moves in steps of this
const EDGE = 0.5          // and stays this far inside the frame
const STICK = 0.35        // within this of the x it was taken at, it keeps that x
const REACH = 20          // px: a press this near a point takes it
let grab = null
const snap = (v) => Number((Math.round(v / STEP) * STEP).toFixed(4))
const within = (v, [lo, hi]) => Math.min(hi - EDGE, Math.max(lo + EDGE, v))
function press(p) {
  const a = ax.value
  grab = null
  if (!a.ready) return
  let best = REACH
  for (const q of pts.value) {
    const d = Math.hypot(a.x(q.x) - p.x, a.y(q.y) - p.y)
    if (d < best) { best = d; grab = { i: q.i, x0: q.x, ox: a.x(q.x) - p.x, oy: a.y(q.y) - p.y } }
  }
}
function drag(p) {
  if (!grab) return
  const a = ax.value
  let x = within(snap(a.xInv(p.x + grab.ox)), range.value.x)
  const y = within(snap(a.yInv(p.y + grab.oy)), range.value.y)
  if (Math.abs(x - grab.x0) < STICK) x = grab.x0
  const now = pts.value[grab.i]
  if (!now || (now.x === x && now.y === y)) return
  const moved = { ...state.moved }
  if (x === home.value.x[grab.i] && y === home.value.y[grab.i]) delete moved[grab.i]
  else moved[grab.i] = [x, y]
  state.moved = moved
}
function release() { grab = null }

const plotLabel = computed(() => {
  const s = stats.value
  return `Table ${ROMAN[state.table]}: ${s.n} points, mean of x ${two(s.mx)}, mean of y ${two(s.my)}, r ${rText.value}; `
    + `${s.count.same} on the same side of both means, ${s.count.opposite} on opposite sides, ${s.count.on} on a mean line`
})
</script>

<template>
  <DemoFrame class="dor" :ready="ready" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="plot" interactive :label="plotLabel" @press="press" @drag="drag" @release="release">
        <template v-if="ax.ready && marks">
          <g :clip-path="`url(#${id})`">
            <rect v-for="q in marks.quarters" :key="q.key" class="dor-quarter" :class="`dor-${q.side}`" :x="q.x" :y="q.y" :width="Math.max(0, q.w)" :height="Math.max(0, q.h)" />
          </g>
          <text v-for="c in marks.corners" :key="c.key" class="dor-corner" :class="`dor-${c.side}`" :x="c.x" :y="c.y" :text-anchor="c.anchor">{{ c.text }}</text>
          <line class="dor-mean" :x1="marks.mx" :x2="marks.mx" :y1="ax.box.t" :y2="ax.box.b" />
          <line class="dor-mean" :x1="ax.box.l" :x2="ax.box.r" :y1="marks.my" :y2="marks.my" />
          <text class="dor-mean-text" :x="marks.mx + 7" :y="ax.box.t + 19">mean of <tspan class="ixf-it">x</tspan></text>
          <text class="dor-mean-text" :x="ax.box.r - 9" :y="marks.my - 7" text-anchor="end">mean of <tspan class="ixf-it">y</tspan></text>
          <template v-for="p in marks.points" :key="'g' + p.i">
            <g v-if="p.moved">
              <line class="dor-trail" :x1="p.gx" :y1="p.gy" :x2="p.px" :y2="p.py" />
              <circle class="dm-dot-open" :cx="p.gx" :cy="p.gy" r="4.5" />
            </g>
          </template>
          <circle v-for="p in marks.points" :key="'p' + p.i" class="dor-point dm-grab" :class="`dor-${p.side}`" :cx="p.px" :cy="p.py" r="5" />
          <template v-for="p in marks.points" :key="'t' + p.i">
            <text v-if="p.moved" class="dm-text dm-halo" :x="p.tx" :y="p.ty" :text-anchor="p.anchor">{{ p.text }}</text>
          </template>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="buttons" :active="ROMAN[state.table]" reset @press="show" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout">
        <template v-for="s in sides" :key="s.id">
          <span class="demo-row-label dor-key"><svg class="dor-swatch" viewBox="0 0 12 12" aria-hidden="true"><circle class="dor-point" :class="`dor-${s.id}`" cx="6" cy="6" r="4.6" /></svg>{{ s.label }}</span>
          <span class="demo-row-value">{{ s.n }}</span>
        </template>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.dor-quarter { stroke: none; }
.dor-quarter.dor-same { fill: color-mix(in srgb, var(--demo-c1) 9%, transparent); }
.dor-quarter.dor-opposite { fill: color-mix(in srgb, var(--demo-c2) 9%, transparent); }
.dor-corner { font-size: var(--fig-tick-label); }
.dor-corner.dor-same { fill: var(--demo-c1); }
.dor-corner.dor-opposite { fill: var(--demo-c2); }
.dor-mean { fill: none; stroke: var(--fg-2); stroke-width: 1.2; stroke-dasharray: 5 4; }
.dor-mean-text { fill: var(--fg-2); font-size: var(--fig-tick-label); }
.dor-trail { fill: none; stroke: var(--dim); stroke-width: 1; }
.dor-point { stroke: var(--bg); stroke-width: 1.5; }
.dor-point.dor-same { fill: var(--demo-c1); }
.dor-point.dor-opposite { fill: var(--demo-c2); }
.dor-point.dor-on { fill: var(--fg); }
.dor-key { display: inline-flex; align-items: center; gap: 0.4rem; }
.dor-swatch { width: 0.75rem; height: 0.75rem; flex: none; }
</style>
