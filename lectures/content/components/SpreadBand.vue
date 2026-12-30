<!--
  SpreadBand — one column of values as a pile of points on an axis, one point
  per value, and the band from mean − k s to mean + k s over it: the room
  guesses the share of the values inside the band, then the count is shown,
  then k is moved and the count follows.

    <SpreadBand src="p8_penguins" field="bill_length_mm" hist="bill_hist" unit="mm"
                x-label="bill length (mm)"
                instruction="Guess the share inside, then count; move k."
                class="fig-fill mt-sm" />

  Props
    src, field   the data file and the key of its list of values
    hist         the key of the column's histogram { start, width, counts }:
                 drawn as an outline behind the points, and the axis takes
                 its range (left out: no outline, the range of the values)
    unit, xLabel the unit of the values; the axis' words
    k            the opening k (1)
    kMin, kMax, kStep   the slider (0.25 to 3 in steps of 0.25)
    presets      the buttons that set k ([1, 2]: "1 s", "2 s")
    instruction  the line at the foot
    syncId       a suffix for a second copy on one slide

  Draws. Each value is a point standing on a beam, its centre at the value's
  place on the axis; a point that would touch another goes one row up, so the
  pile has the column's shape and every value is one mark. Behind the pile
  the histogram's outline in --dim, on a scale of its own (no count axis: the
  count is of points, not of bars). A triangle under the beam and a thin line
  at the mean (--c4, the mean's colour in the week's figures), the band from
  mean − k s to mean + k s shaded in --c4 as MeanMedianDrag shades it, its
  two edges drawn and labelled with their values. An edge beyond the axis is
  named at the frame with an arrow.

  Controls. Opening: k = 1, the band drawn, all points --fg, the count and the
  share read "?". "count" shows them, colours the points inside the band --c4
  and those outside --dim, and writes the three counts (below, inside, above)
  over the plot; pressed again it hides them (for a second guess at another
  k). The slider and the buttons "1 s", "2 s" move the band, counted or not.
  "reset" gives the opening state back.

  A value is inside when mean − k s ≤ x ≤ mean + k s (both edges included, as
  figures/src/data2027/p8_08_describing_data_and_probability.py counts); s is
  the standard deviation with N − 1.

  Numbers checked (data2027/p8_penguins.json, key bill_length_mm; p8.json
  bills_mean, bills_sd, bill_band_one_s, bills_within_one_s, bills_within_two_s)
    the column     N 342, mean 43.92 mm, s 5.46 mm
    opening        k 1.00, band 38.46–49.38 mm, inside "? of 342", share "?"
    k 0.25         band 42.56–45.29 mm   (counted: 147 below, 39 inside, 156 above, 0.11)
    k 1.75         band 34.37–53.48 mm   (counted: 5, 329, 8, 0.96)
    k 3.00         band 27.54–60.30 mm, both edges beyond the axis (counted: 0, 342, 0, 1.00)
    "count", "1 s" 69 below, 204 inside, 69 above; 204 of 342, share 0.60
    "2 s"          band 33.00–54.84 mm; 1 below, 336 inside, 5 above; 336 of 342, share 0.98
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from './demo/DemoFrame.vue'
import DemoPlot from './demo/DemoPlot.vue'
import DemoAxes from './demo/DemoAxes.vue'
import DemoButtons from './demo/DemoButtons.vue'
import DemoSlider from './demo/DemoSlider.vue'
import DemoReadout from './demo/DemoReadout.vue'
import { useData } from './demo/useData.js'
import { useDemoSync } from './demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep } from './demo/useAxis.js'
import { fmt } from './demo/fmt.js'
import { mean, sd } from './demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, required: true },
  hist: { type: String, default: '' },
  unit: { type: String, default: '' },
  xLabel: { type: String, default: '' },
  k: { type: Number, default: 1 },
  kMin: { type: Number, default: 0.25 },
  kMax: { type: Number, default: 3 },
  kStep: { type: Number, default: 0.25 },
  presets: { type: Array, default: () => [1, 2] },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const xs = computed(() => data.value?.[props.field] ?? [])
const bins = computed(() => (props.hist ? data.value?.[props.hist] ?? null : null))
const ready = computed(() => xs.value.length > 1)

// k: the band's half-width in units of s · counted: the count, the share and the colours are shown
const state = useDemoSync(`SpreadBand${props.syncId}`, { k: props.k, counted: false })

// ---- the numbers ----------------------------------------------------------------------------------
const decimalsOf = (v) => (String(Number(v.toPrecision(12))).split('.')[1] ?? '').length
const dec = computed(() => Math.max(0, ...xs.value.slice(0, 50).map(decimalsOf)))      // the data's decimals
const column = computed(() => (ready.value ? { n: xs.value.length, mean: mean(xs.value), s: sd(xs.value) } : null))
const band = computed(() => {
  const c = column.value
  if (!c) return null
  const lo = c.mean - state.k * c.s
  const hi = c.mean + state.k * c.s
  let below = 0
  let inside = 0
  for (const v of xs.value) {
    if (v < lo) below += 1
    else if (v <= hi) inside += 1
  }
  return { lo, hi, below, inside, above: c.n - below - inside, share: inside / c.n }
})
const two = (v) => fmt(v, { digits: dec.value + 1 })
const withUnit = (v) => fmt(v, { digits: dec.value + 1, unit: props.unit })
const span = (a, b) => (a < 0 ? `${two(a)} to ${two(b)}` : `${two(a)}–${two(b)}`)
const readout = computed(() => {
  const c = column.value
  const b = band.value
  if (!c || !b) return []
  return [
    { label: 'mean', value: two(c.mean), unit: props.unit },
    { label: '*s*', value: two(c.s), unit: props.unit },
    { label: `mean ± ${fmt(state.k)} *s*`, value: span(b.lo, b.hi), unit: props.unit },
    { label: 'inside', value: `${state.counted ? fmt(b.inside) : '?'} of ${fmt(c.n)}` },
    { label: 'share', value: state.counted ? fmt(b.share, { digits: 2 }) : '?', tone: state.counted ? 'accent' : null },
  ]
})

// ---- the axis ---------------------------------------------------------------------------------------
const range = computed(() => {
  const b = bins.value
  if (b) return [b.start, b.start + b.width * b.counts.length]
  if (!ready.value) return [0, 1]
  const lo = Math.min(...xs.value)
  const hi = Math.max(...xs.value)
  const st = niceStep(hi - lo, 7)
  return [Math.floor(lo / st) * st, Math.ceil(hi / st) * st]
})
const plot = usePlotBox()
const ax = useAxis(() => {
  const [lo, hi] = range.value
  const step = niceStep(hi - lo, 7)
  const lead = Math.round(step / 10 ** Math.floor(Math.log10(step) + 1e-9))
  return {
    x: { min: lo, max: hi, step, minor: lead === 5 ? 5 : 2, label: props.xLabel || (props.unit ? `(${props.unit})` : false) },
    y: { min: 0, max: 1, ticks: [], label: false },
    margin: { l: 20, r: 26, t: 12, b: 46 },
  }
}, plot)
const beam = computed(() => ax.value.box.b - 44)
const ROWS = { edge: 17, count: 37, clear: 52 }         // the two lines of text over the picture, and where the marks start

// ---- the pile: one point per value, its centre at the value -------------------------------------------
const sorted = computed(() => xs.value.slice().sort((a, b) => a - b))
const pile = computed(() => {
  const a = ax.value
  if (!a.ready || !ready.value) return null
  const room = beam.value - (a.box.t + ROWS.clear) - 6
  // the largest point whose pile fits under the text: a point takes the lowest row in which it touches none
  for (let i = 18; i >= 6; i--) {
    const r = i / 5
    const pitch = 2 * r + 0.7
    const last = []
    const pts = []
    for (const v of sorted.value) {
      const x = a.x(v)
      let j = last.findIndex((p) => x - p >= pitch - 1e-6)
      if (j < 0) j = last.length
      last[j] = x
      pts.push({ v, x, j })
    }
    if (last.length * pitch <= room || i === 6) {
      return { r, pts: pts.map((p, n) => ({ key: n, v: p.v, x: p.x, y: beam.value - 1 - r - p.j * pitch })) }
    }
  }
  return null
})
const tone = (v) => {
  if (!state.counted || !band.value) return null
  return v >= band.value.lo && v <= band.value.hi ? 'spb-in' : 'spb-out'
}
const outline = computed(() => {
  const a = ax.value
  const b = bins.value
  if (!a.ready || !b) return ''
  const most = Math.max(...b.counts, 1)
  const top = a.box.t + ROWS.clear
  const y = (c) => beam.value - ((beam.value - top) * c) / most
  let d = `M${a.x(b.start).toFixed(1)} ${beam.value}`
  b.counts.forEach((c, i) => { d += `V${y(c).toFixed(1)}H${a.x(b.start + b.width * (i + 1)).toFixed(1)}` })
  return `${d}V${beam.value}`
})

// ---- mean, band, the texts ------------------------------------------------------------------------------
const EDGE_TEXT = 66                                     // px a label "38.46 mm" takes
const marks = computed(() => {
  const a = ax.value
  const c = column.value
  const b = band.value
  if (!a.ready || !c || !b) return null
  const xm = a.x(c.mean)
  const x1 = a.x(b.lo)
  const x2 = a.x(b.hi)
  const l = Math.max(a.box.l, x1)
  const r = Math.min(a.box.r, x2)
  const yEdge = a.box.t + ROWS.edge
  const wide = r - l > 2 * EDGE_TEXT + 24
  // an edge's label: beside the band while it is narrow, inside it once it is wide, at the frame with an arrow beyond the axis
  const edge = (x, left) => {
    const out = left ? x < a.box.l : x > a.box.r
    if (out) {
      const p = left ? a.box.l + 5 : a.box.r - 5
      return { out, line: null, x: left ? p + 13 : p - 13, anchor: left ? 'start' : 'end', arrow: left ? `M${p} ${yEdge - 5}l9 -5v10z` : `M${p} ${yEdge - 5}l-9 -5v10z` }
    }
    const inside = wide ? 1 : -1
    return { out, line: x, x: x + (left ? 6 : -6) * inside, anchor: (left ? inside > 0 : inside < 0) ? 'start' : 'end', arrow: '' }
  }
  const mid = (p, q, w) => Math.min(a.box.r - w / 2 - 4, Math.max(a.box.l + w / 2 + 4, (p + q) / 2))
  const side = xm > a.box.r - 130 ? { x: xm - 13, anchor: 'end' } : { x: xm + 13, anchor: 'start' }
  return {
    mean: { x: xm, tri: `M${xm} ${beam.value + 3}l8 13h-16z`, y1: a.box.t + ROWS.clear - 6, label: { ...side, y: beam.value + 30 } },
    band: { x: l, w: Math.max(0, r - l), y: a.box.t, h: beam.value - a.box.t },
    lo: { ...edge(x1, true), text: withUnit(b.lo) },
    hi: { ...edge(x2, false), text: withUnit(b.hi) },
    counts: {
      y: a.box.t + ROWS.count,
      inside: { x: mid(xm, xm, 76), text: `${fmt(b.inside)} inside` },           // over the mean: it holds still as k moves
      below: l - a.box.l > 84 ? { x: (a.box.l + l) / 2, text: `${fmt(b.below)} below` } : null,
      above: a.box.r - r > 84 ? { x: (a.box.r + r) / 2, text: `${fmt(b.above)} above` } : null,
    },
  }
})

// ---- controls ---------------------------------------------------------------------------------------
const buttons = computed(() => [
  { id: 'count', label: 'count' },
  ...props.presets.map((p) => ({ id: `k${p}`, label: `${fmt(p)} *s*` })),
])
const active = computed(() => [
  ...(state.counted ? ['count'] : []),
  ...props.presets.filter((p) => Math.abs(p - state.k) < props.kStep / 2).map((p) => `k${p}`),
])
function press(id) {
  if (id === 'count') state.counted = !state.counted
  else state.k = Number(String(id).slice(1))
}
const plotLabel = computed(() => {
  const c = column.value
  const b = band.value
  if (!c || !b) return ''
  const said = state.counted ? `${b.inside} of ${c.n} values inside, a share of ${fmt(b.share, { digits: 2 })}` : 'the count not shown yet'
  return `${c.n} values as points on an axis; mean ${withUnit(c.mean)}; the band of ${fmt(state.k)} s on each side, ${span(b.lo, b.hi)} ${props.unit}; ${said}`
})
</script>

<template>
  <DemoFrame class="spb" :ready="ready" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="plot" :label="plotLabel">
        <template v-if="ax.ready && marks && pile">
          <g :clip-path="`url(#${id})`">
            <rect class="spb-band" :x="marks.band.x" :y="marks.band.y" :width="marks.band.w" :height="marks.band.h" />
            <path v-if="outline" class="spb-outline" :d="outline" />
            <line v-if="marks.lo.line != null" class="spb-edge" :x1="marks.lo.line" :x2="marks.lo.line" :y1="marks.band.y" :y2="beam" />
            <line v-if="marks.hi.line != null" class="spb-edge" :x1="marks.hi.line" :x2="marks.hi.line" :y1="marks.band.y" :y2="beam" />
            <line class="spb-mean-line" :x1="marks.mean.x" :x2="marks.mean.x" :y1="marks.mean.y1" :y2="beam" />
          </g>
          <circle v-for="p in pile.pts" :key="p.key" class="spb-point" :class="tone(p.v)" :cx="p.x" :cy="p.y" :r="pile.r" />
          <line class="spb-beam" :x1="ax.box.l" :x2="ax.box.r" :y1="beam" :y2="beam" />
          <path class="spb-mean" :d="marks.mean.tri" />
          <text class="spb-mean-text dm-halo" :x="marks.mean.label.x" :y="marks.mean.label.y" :text-anchor="marks.mean.label.anchor">mean {{ withUnit(column.mean) }}</text>
          <template v-for="(e, n) in [marks.lo, marks.hi]" :key="'e' + n">
            <path v-if="e.out" class="spb-mean" :d="e.arrow" />
            <text class="spb-mean-text dm-halo" :x="e.x" :y="ax.box.t + ROWS.edge" :text-anchor="e.anchor">{{ e.text }}</text>
          </template>
          <template v-if="state.counted">
            <text class="spb-mean-text dm-halo" :x="marks.counts.inside.x" :y="marks.counts.y" text-anchor="middle">{{ marks.counts.inside.text }}</text>
            <text v-if="marks.counts.below" class="dm-text-dim dm-halo" :x="marks.counts.below.x" :y="marks.counts.y" text-anchor="middle">{{ marks.counts.below.text }}</text>
            <text v-if="marks.counts.above" class="dm-text-dim dm-halo" :x="marks.counts.above.x" :y="marks.counts.y" text-anchor="middle">{{ marks.counts.above.text }}</text>
          </template>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>

    <template #controls>
      <DemoSlider v-model="state.k" label="*k*" :min="kMin" :max="kMax" :step="kStep" :format="{ digits: 2 }" />
      <DemoButtons :buttons="buttons" :active="active" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.spb-point { fill: var(--fg); opacity: 0.85; stroke: none; }
.spb-point.spb-in { fill: var(--demo-c4); opacity: 1; }
.spb-point.spb-out { fill: var(--dim); opacity: 0.6; }
.spb-outline { fill: color-mix(in srgb, var(--dim) 8%, transparent); stroke: var(--dim); stroke-width: 1; stroke-linejoin: miter; opacity: 0.7; }
.spb-beam { stroke: var(--fg-2); stroke-width: 1.2; }
.spb-band { fill: color-mix(in srgb, var(--demo-c4) 15%, transparent); stroke: none; }
.spb-edge { stroke: var(--demo-c4); stroke-width: 1.2; }
.spb-mean-line { stroke: var(--demo-c4); stroke-width: 1.2; opacity: 0.6; }
.spb-mean { fill: var(--demo-c4); stroke: var(--bg); stroke-width: 1; }
.spb-mean-text { fill: var(--demo-c4); font-size: var(--fig-tick-label); }
</style>
