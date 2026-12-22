<!--
  PaletteHeatmap (2027) — one grid of values (a row a year, a column a week)
  drawn in one of four palettes: the palette, not the data, decides where
  the eye sees an edge.

    <PaletteHeatmap palette="jet" src="p07_weekgrid" class="fig-fill mt-sm" />

  Props
    src       the data file: years [first, last], weeks (columns), cells (a
              list per year; null where there is no value), palettes (256
              colours each, as one string of hex digits), seq and div (the
              range of values the sequential palettes and the diverging one
              span)
    palette   the palette shown first: "jet", "viridis", "diverging", "greys"
    palettes  the palettes offered, in the order of their buttons
    unit      "°C"
    instruction, syncId

  The colour of a value is palette[floor((value − lo) ÷ (hi − lo) × 256)],
  clipped to the palette's ends, as Matplotlib does it; the colour bar is the
  same 256 colours. The diverging palette spans the same distance on both
  sides of zero. A cell without a value is not drawn: the background shows.
  The cells are vector (one path per colour, drawn with crisp edges).

  Controls: the four palettes; "coldest" and "warmest" pick the week with the
  lowest and the highest value; a press or a drag on the grid picks the week
  under the pointer; "reset". The readout gives the palette's range, the
  number of weeks with a value, and the picked week: the date of its first
  day and its value.

  Numbers checked (data2027/p07_weekgrid.json; p7.json weekgrid_*)
    89 years × 52 weeks = 4628 cells, 4582 with a value
    coldest: the week of 8 January 1987, −16.8 °C (then 5 February 1929, −16.4)
    warmest: the week of 30 July 1963, 32.0 °C (then 30 July 1994, 31.8)
    ranges: sequential −20 to 35 °C, diverging −35 to 35 °C
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from '../demo/DemoFrame.vue'
import DemoPlot from '../demo/DemoPlot.vue'
import DemoAxes from '../demo/DemoAxes.vue'
import DemoButtons from '../demo/DemoButtons.vue'
import DemoReadout from '../demo/DemoReadout.vue'
import { useData } from '../demo/useData.js'
import { useDemoSync } from '../demo/useDemoSync.js'
import { useAxis, usePlotBox, TICK } from '../demo/useAxis.js'
import { fmt } from '../demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  palette: { type: String, default: 'jet' },
  palettes: { type: Array, default: () => ['jet', 'viridis', 'diverging', 'greys'] },
  unit: { type: String, default: '°C' },
  instruction: { type: String, default: 'Press a palette. Tap a week to read its mean.' },
  syncId: { type: String, default: '' },
})

const NAMES = { jet: 'rainbow', viridis: 'viridis', diverging: 'diverging', greys: 'greys' }
const LONG = { jet: 'rainbow (jet)' }
const N = 256
const BAR = { gap: 14, w: 14 }

const data = useData(() => props.src)
const ready = computed(() => Array.isArray(data.value?.cells) && !!data.value.palettes)
const state = useDemoSync(`PaletteHeatmap${props.syncId}`, { pal: props.palette, sel: null })
const offered = computed(() => props.palettes.filter((k) => data.value.palettes[k]))
const pal = computed(() => (offered.value.includes(state.pal) ? state.pal : offered.value[0]))

const cells = computed(() => data.value.cells)
const ny = computed(() => cells.value.length)
const nw = computed(() => data.value.weeks ?? cells.value[0].length)
const y0 = computed(() => data.value.years[0])
const range = computed(() => (pal.value === 'diverging' ? data.value.div : data.value.seq))
const colours = computed(() => {
  const hex = data.value.palettes[pal.value]
  return Array.from({ length: N }, (_, i) => `#${hex.substr(i * 6, 6)}`)
})
function indexOf(v) {
  const [lo, hi] = range.value
  const i = Math.floor(((v - lo) / (hi - lo)) * N)
  return i < 0 ? 0 : i > N - 1 ? N - 1 : i
}
// One path per colour: each run of cells of that colour in a row is a rectangle
// one cell high, in a grid of weeks × years; the first year is the bottom row.
const paths = computed(() => {
  const out = new Map()
  for (let r = 0; r < ny.value; r++) {
    const row = cells.value[r]
    const y = ny.value - 1 - r
    let w = 0
    while (w < nw.value) {
      if (row[w] == null) { w++; continue }
      const i = indexOf(row[w])
      let end = w + 1
      while (end < nw.value && row[end] != null && indexOf(row[end]) === i) end++
      out.set(i, `${out.get(i) ?? ''}M${w} ${y}h${end - w}v1h${w - end}z`)
      w = end
    }
  }
  return [...out].map(([i, d]) => ({ i, d, fill: colours.value[i] }))
})
const filled = computed(() => cells.value.reduce((s, row) => s + row.filter((v) => v != null).length, 0))
const extremes = computed(() => {
  let lo = null
  let hi = null
  cells.value.forEach((row, r) => row.forEach((v, w) => {
    if (v == null) return
    if (!lo || v < lo.v) lo = { v, r, w }
    if (!hi || v > hi.v) hi = { v, r, w }
  }))
  return { lo, hi }
})

// ---- the axes: weeks across (named by the months), years up ----
const monthName = new Intl.DateTimeFormat('en-US', { month: 'short', timeZone: 'UTC' })
const dayName = new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' })
const monthStarts = Array.from({ length: 12 }, (_, m) => ({
  at: (Date.UTC(2001, m, 1) - Date.UTC(2001, 0, 1)) / 86400000 / 7,          // weeks from 1 January, in a year of 365 days
  text: monthName.format(new Date(Date.UTC(2001, m, 1))),
}))
const box = usePlotBox()
const ax = useAxis(() => {
  const names = new Map(monthStarts.map((m) => [m.at, m.text]))
  const first = ready.value ? y0.value : 0
  const n = ready.value ? ny.value : 1
  return {
    x: { min: 0, max: ready.value ? nw.value : 1, ticks: [...names.keys()], format: (v) => names.get(v) ?? '', label: false },
    y: { min: first - 0.5, max: first + n - 0.5, step: 20, minor: 2, format: (v) => String(v), label: 'year' },
    margin: { r: BAR.gap + BAR.w + 48, t: 22, b: 28 },
  }
}, box)
const bar = computed(() => {
  const A = ax.value
  const [lo, hi] = range.value
  const x = A.box.r + BAR.gap
  const vy = (v) => A.box.b - ((v - lo) / (hi - lo)) * A.box.h
  const ticks = []
  for (let v = Math.ceil(lo / 10) * 10; v <= hi + 1e-9; v += 10) ticks.push({ y: vy(v), text: fmt(v) })
  let marks = ''
  for (const t of ticks) if (t.y > A.box.t + 1 && t.y < A.box.b - 1) marks += `M${x + BAR.w} ${t.y.toFixed(1)}h${-TICK.major}`
  return { x, vy, ticks, marks }
})
const sel = computed(() => {
  const s = state.sel
  if (!s || s[0] < 0 || s[0] >= ny.value || s[1] < 0 || s[1] >= nw.value) return null
  const A = ax.value
  const v = cells.value[s[0]][s[1]]
  const year = y0.value + s[0]
  const x = A.x(s[1])
  const y = A.y(year + 0.5)
  return {
    v, year,
    date: dayName.format(new Date(Date.UTC(year, 0, 1 + 7 * s[1]))),
    x, y, w: A.x(s[1] + 1) - x, h: A.y(year - 0.5) - y,
    by: v == null ? null : bar.value.vy(Math.min(range.value[1], Math.max(range.value[0], v))),
  }
})

function pick(p) {
  const A = ax.value
  if (p.x < A.box.l || p.x >= A.box.r || p.y < A.box.t || p.y >= A.box.b) return
  const w = Math.min(nw.value - 1, Math.floor(A.xInv(p.x)))
  const r = Math.min(ny.value - 1, Math.max(0, Math.round(A.yInv(p.y) - y0.value)))
  if (!state.sel || state.sel[0] !== r || state.sel[1] !== w) state.sel = [r, w]
}
function press(id) {
  if (id === 'coldest') state.sel = [extremes.value.lo.r, extremes.value.lo.w]
  else if (id === 'warmest') state.sel = [extremes.value.hi.r, extremes.value.hi.w]
  else state.pal = id
}
const paletteButtons = computed(() => offered.value.map((k) => ({ id: k, label: NAMES[k] ?? k })))
const picked = computed(() => {
  const s = state.sel
  const e = extremes.value
  if (!s) return null
  if (s[0] === e.lo.r && s[1] === e.lo.w) return 'coldest'
  if (s[0] === e.hi.r && s[1] === e.hi.w) return 'warmest'
  return null
})
const readout = computed(() => {
  if (!ready.value) return []
  const rows = [
    { label: 'palette', value: LONG[pal.value] ?? NAMES[pal.value] ?? pal.value },
    { label: 'its range', value: `${fmt(range.value[0])} to ${fmt(range.value[1])}`, unit: props.unit, note: pal.value === 'diverging' ? `its middle at ${fmt((range.value[0] + range.value[1]) / 2)} ${props.unit}` : '' },
    { label: 'weeks with a value', value: `${fmt(filled.value)} of ${fmt(ny.value * nw.value)}` },
  ]
  if (sel.value) {
    rows.push({ label: 'the week of', value: sel.value.date })
    rows.push(sel.value.v == null
      ? { label: 'its mean maximum', value: 'no value', tone: 'dim' }
      : { label: 'its mean maximum', value: fmt(sel.value.v, { digits: 1 }), unit: props.unit, tone: 'accent' })
  }
  return rows
})
const label = computed(() => (ready.value ? `the mean daily maximum of each week of each year from ${y0.value} to ${data.value.years[1]}, in the palette ${NAMES[pal.value] ?? pal.value}` : ''))
</script>

<template>
  <DemoFrame class="phm7" :ready="ready" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="box" interactive :label="label" @press="pick" @drag="pick">
        <template v-if="ax.ready">
          <svg class="phm7-cells" :x="ax.box.l" :y="ax.box.t" :width="ax.box.w" :height="ax.box.h" :viewBox="`0 0 ${nw} ${ny}`" preserveAspectRatio="none">
            <path v-for="c in paths" :key="c.i" :d="c.d" :fill="c.fill" />
          </svg>
          <svg class="phm7-cells" :x="bar.x" :y="ax.box.t" :width="BAR.w" :height="ax.box.h" :viewBox="`0 0 1 ${N}`" preserveAspectRatio="none">
            <path v-for="(c, i) in colours" :key="i" :d="`M0 ${N - 1 - i}h1v1h-1z`" :fill="c" />
          </svg>
          <DemoAxes :axis="ax" />
          <rect class="ixf-frame" :x="bar.x" :y="ax.box.t" :width="BAR.w" :height="ax.box.h" />
          <path class="ixf-ticks" :d="bar.marks" />
          <text v-for="t in bar.ticks" :key="t.text" class="ixf-tl" :x="bar.x + BAR.w + 6" :y="t.y" dy="0.33em">{{ t.text }}</text>
          <text class="ixf-tl" :x="bar.x + BAR.w / 2" :y="ax.box.t - 8" text-anchor="middle">{{ unit }}</text>
          <g v-if="sel" class="phm7-sel">
            <rect class="phm7-sel-back" :x="sel.x - 2.5" :y="sel.y - 2.5" :width="sel.w + 5" :height="sel.h + 5" />
            <rect class="phm7-sel-front" :x="sel.x - 2.5" :y="sel.y - 2.5" :width="sel.w + 5" :height="sel.h + 5" />
            <path v-if="sel.by != null" class="phm7-mark" :d="`M${bar.x - 2} ${sel.by.toFixed(1)}l-7 -4.5v9z`" />
          </g>
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons label="palette" :buttons="paletteButtons" :active="pal" @press="press" />
      <DemoButtons label="week" :buttons="[{ id: 'coldest', label: 'coldest' }, { id: 'warmest', label: 'warmest' }]" :active="picked" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.phm7-cells { shape-rendering: crispEdges; overflow: hidden; }
.phm7-cells path { stroke: none; }
.phm7-sel-back { fill: none; stroke: var(--bg); stroke-width: 4; }
.phm7-sel-front { fill: none; stroke: var(--fg); stroke-width: 1.6; }
.phm7-mark { fill: var(--fg); stroke: var(--bg); stroke-width: 1; }
</style>
