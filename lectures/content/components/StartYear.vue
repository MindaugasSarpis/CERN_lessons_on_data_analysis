<!--
  StartYear — the slope of the yearly means and its ± for every start year:
  the same record gives a different trend, with a different uncertainty,
  for each choice of the first year.

    <StartYear src="p10_yearly_means" class="fig-fill mt-sm" />
    <StartYear src="p10_yearly_means" series="all_counted" :first="1881" :presets="[1881, 1961, 1991, 2015]" pulls class="fig-fill mt-sm" />

  Props
    src       the data file: { years, means } (1961–2024, three decimals)
    series    the key in it that holds { years, means } ("": the file itself).
              A year that is not in the series cannot be a start year: the
              slider goes on to the next one that is
    pulls     true: under the record the pulls of the years used, d_i ÷ σ_i,
              with the band of ± 1; the longest run of misses on one side in
              the accent colour; both counted in the readout
    start     the first year shown first (2015)
    first, last   the range of the start year (1961 to 2015)
    presets   the buttons ([1961, 1991, 2015])
    minYears  the fewest years a fit keeps (5)
    syncId    a suffix for a second copy on one slide

  Left: the yearly means with ± σ_i; the years before the start faint; a year
  left out hollow; the fitted line over the years used; a handle on the year
  axis at the start year. Right: â ± σ_a for every start year as a point with
  a bar, the chosen one in the accent colour, a dashed line at zero.
  Drag in the left plot (or the slider) to move the start year; click a point
  to leave that year out, again to return it. At least `minYears` years stay
  in: a click that would leave fewer does nothing, and a start year that
  would leave fewer returns the years left out last.

  σ_i is the scatter of the years used about their line, √(S ÷ (N − 2));
  σ_a = σ_i ÷ √Σ(x_i − x̄)²; z = â ÷ σ_a. The slope in °C per decade; the ±
  with two significant digits.

  Numbers checked (data2027/p10_yearly_means.json; brief P10, 1.3;
  p10.json start_year_table, all_years_fit, line_checks)
    from 1881: +0.054 ± 0.020, σ_i = 0.97 °C, z = 2.6 (134 years)
    pulls inside ± 1, longest run on one side: 1881: 94 of 134, 12 years
      (2013–2024) · 1961: 45 of 64, 7 (1976–1982) · 1991: 23 of 34, 5
      (2009–2013) · 2015: 7 of 10, 3 (2018–2020)
    from 1961: +0.393 ± 0.057, σ_i = 0.85 °C, z = 6.9 (64 years)
    from 1991: +0.55 ± 0.11 (34 years) · from 2010: +1.30 ± 0.37
    from 2015: +1.05 ± 0.80, σ_i = 0.72 °C, z = 1.3 (10 years)
    from 2015 without 2024: +0.37 ± 0.87 · without 2015: +1.60 ± 0.92 ·
      without 2021: +1.29 ± 0.69
    every start year 1961–2015 gives a positive slope; the largest from 2010
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, pm } from 'slidev-addon-course/demo/fmt.js'
import { lineFit } from 'slidev-addon-course/demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  start: { type: Number, default: 2015 },
  first: { type: Number, default: 1961 },
  last: { type: Number, default: 2015 },
  presets: { type: Array, default: () => [1961, 1991, 2015] },
  minYears: { type: Number, default: 5 },
  series: { type: String, default: '' },
  pulls: { type: Boolean, default: false },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const all = computed(() => {
  const d = props.series ? data.value?.[props.series] : data.value
  if (!d?.years) return []
  return d.years.map((year, i) => ({ year, y: d.means[i] })).filter((p) => p.year >= props.first && Number.isFinite(p.y))
})
const ready = computed(() => all.value.length > 0)
const state = useDemoSync(`StartYear${props.syncId}`, { start: props.start, out: [] })

function fitFrom(start, out) {
  const used = all.value.filter((p) => p.year >= start && !out.includes(p.year))
  if (used.length < 3) return null
  const f = lineFit(used.map((p) => p.year - start), used.map((p) => p.y))
  return { used, start, n: f.n, a: 10 * f.a, se: 10 * f.sigmaA, sigmaI: f.sigmaI, at: (year) => f.a * (year - start) + f.b, firstUsed: used[0].year, lastUsed: used[used.length - 1].year }
}
const usedCount = (start, out) => all.value.filter((p) => p.year >= start && !out.includes(p.year)).length
const fit = computed(() => (ready.value ? fitFrom(state.start, state.out) : null))
const every = computed(() => {
  const out = []
  for (const { year: s } of all.value) {
    if (s > props.last) break
    const f = fitFrom(s, state.out); if (f && f.n >= props.minYears) out.push(f)
  }
  return out
})
const start = computed({
  get: () => state.start,
  set: (v) => {
    const near = Math.max(props.first, Math.min(props.last, Math.round(v)))
    const s = all.value.find((p) => p.year >= near)?.year ?? near
    while (state.out.length && usedCount(s, state.out) < props.minYears) state.out.pop()
    state.start = s
  },
})
function toggle(year) {
  const i = state.out.indexOf(year)
  if (i >= 0) { state.out.splice(i, 1); return }
  if (year < state.start || usedCount(state.start, [...state.out, year]) < props.minYears) return
  state.out.push(year)
}

// ---- left: the record ----------------------------------------------------------------------------
const boxL = usePlotBox()
const boxR = usePlotBox()
const boxP = usePlotBox()
const long = computed(() => props.last - props.first > 80)
const yearTicks = (hi) => (long.value ? [1900, 1940, 1980, 2020] : [1970, 1990, 2010]).filter((t) => t > props.first - 3 && t < hi)
const yearStep = computed(() => (long.value ? 40 : 20))
const lastYear = computed(() => all.value[all.value.length - 1].year)
const axL = useAxis(() => {
  const ys = all.value.map((p) => p.y)
  return {
    x: { min: props.first - 3, max: lastYear.value + 3, step: yearStep.value, minor: 4, ticks: yearTicks(lastYear.value + 3), format: (v) => (props.pulls ? '' : String(v)), label: props.pulls ? '' : 'year' },
    y: { min: Math.floor(Math.min(...ys) - 1.1), max: Math.ceil(Math.max(...ys) + 1.1), step: 1, minor: 2, label: 'yearly mean (°C)' },
    margin: props.pulls ? { b: 8 } : {},
  }
}, boxL)
const pts = computed(() => {
  const A = axL.value
  const s = fit.value?.sigmaI ?? 0
  return all.value.map((p) => ({
    year: p.year,
    x: A.x(p.year),
    y: A.y(p.y),
    lo: A.y(p.y - s),
    hi: A.y(p.y + s),
    kind: p.year < state.start ? 'before' : state.out.includes(p.year) ? 'out' : 'used',
  }))
})
const line = computed(() => {
  const A = axL.value
  const f = fit.value
  return { x1: A.x(f.firstUsed), y1: A.y(f.at(f.firstUsed)), x2: A.x(f.lastUsed), y2: A.y(f.at(f.lastUsed)) }
})
const handle = computed(() => { const A = axL.value; const x = A.x(state.start); return { x, d: `M${x} ${A.box.b - 2}l-7 -12h14z` } })
let dragging = false
function onPress(p) {
  const hit = pts.value.find((q) => Math.hypot(q.x - p.x, q.y - p.y) < 7)
  if (hit && hit.kind !== 'before') { dragging = false; toggle(hit.year); return }
  dragging = true
  start.value = axL.value.xInv(p.x)
}
function onDrag(p) { if (dragging) start.value = axL.value.xInv(p.x) }

// ---- under the record: the pulls of the years used ------------------------------------------------
const PULL_TOP = 3
const axP = useAxis(() => ({
  x: { min: props.first - 3, max: lastYear.value + 3, step: yearStep.value, minor: 4, ticks: yearTicks(lastYear.value + 3), format: (v) => String(v), label: 'year' },
  y: { min: -PULL_TOP, max: PULL_TOP, step: 1, ticks: [-2, 0, 2], minor: 0, label: 'pull' },
}), boxP)
const residuals = computed(() => {
  const f = fit.value
  if (!f || !props.pulls) return { list: [], inside: 0, run: 0, from: null, to: null }
  const list = f.used.map((p) => ({ year: p.year, z: (p.y - f.at(p.year)) / f.sigmaI }))
  let best = [0, 0, 0]
  for (let i = 0, start = 0; i < list.length; i++) {
    if (i && (list[i].z > 0) !== (list[i - 1].z > 0)) start = i
    if (i - start + 1 > best[0]) best = [i - start + 1, start, i]
  }
  list.forEach((p, i) => { p.run = i >= best[1] && i <= best[2] })
  return { list, inside: list.filter((p) => Math.abs(p.z) <= 1).length, run: best[0], from: list[best[1]].year, to: list[best[2]].year }
})
const pullMarks = computed(() => residuals.value.list.map((p) => ({ ...p, x: axP.value.x(p.year), y: axP.value.y(Math.max(-PULL_TOP, Math.min(PULL_TOP, p.z))) })))

// ---- right: the slope for every start year -------------------------------------------------------
const axR = useAxis(() => ({
  x: { min: props.first - 3, max: props.last + 3, step: yearStep.value, minor: 4, ticks: yearTicks(props.last + 3), format: (v) => String(v), label: 'first year' },
  y: { min: -1, max: 3, step: 1, minor: 2, label: 'slope *a*~ ± *σ*_a (°C per decade)' },
  margin: { l: 50 },
}), boxR)
const slopes = computed(() => {
  const A = axR.value
  return every.value.map((f) => ({ start: f.start, x: A.x(f.start), y: A.y(f.a), lo: A.y(f.a - f.se), hi: A.y(f.a + f.se), on: f.start === state.start }))
})
function onPressR(p) { start.value = axR.value.xInv(p.x) }

const span = computed(() => {
  const f = fit.value
  const total = usedCount(state.start, [])
  return f.n === total ? `${f.firstUsed}–${f.lastUsed} (${f.n} years)` : `${state.start}–${lastYear.value}, ${f.n} of ${total} years`
})
const readout = computed(() => {
  const f = fit.value
  if (!f) return []
  return [
    { wide: `years used: ${span.value}` },
    { label: `*a*~ ± *σ*_a${props.pulls ? ' (°C per decade)' : ''}`, value: pm(f.a, f.se, { sign: true }), unit: props.pulls ? '' : '°C per decade', tone: 'accent' },
    { label: '*z* = *a*~ ÷ *σ*_a', value: fmt(f.a / f.se, { digits: 1 }) },
    { label: '*σ*_i (°C)', value: fmt(f.sigmaI, { digits: 2 }), note: props.pulls ? '' : '*σ*_i, the scatter of one year about the line' },
    ...(props.pulls ? [
      { label: 'pulls inside ± 1', value: `${residuals.value.inside} of ${f.n}` },
      { label: 'longest run on one side', value: `${residuals.value.run} years`, tone: 'accent' },
      { wide: `${residuals.value.from}–${residuals.value.to}`, tone: 'dim' },
    ] : []),
  ]
})
const buttons = computed(() => props.presets.map((y) => ({ id: y, label: String(y) })))
</script>

<template>
  <DemoFrame class="sty" :class="{ 'sty-long': long }" :ready="ready" :cols="pulls ? '1.35fr 1fr' : '1.45fr 1fr'" :side="pulls ? '18.5rem' : '16.5rem'" instruction="Drag the first year. Click a point to leave it out.">
    <template #plot>
      <div class="sty-left" :class="{ 'sty-two': pulls }">
        <DemoPlot v-slot="{ id }" :box="boxL" interactive :label="fit ? `the yearly means and the line fitted from ${state.start}: ${pm(fit.a, fit.se, { sign: true })} degrees per decade` : ''" @press="onPress" @drag="onDrag" @release="dragging = false">
          <g v-if="axL.ready && fit" :clip-path="`url(#${id})`">
            <line class="sty-start" :x1="handle.x" :x2="handle.x" :y1="axL.box.t" :y2="axL.box.b" />
            <template v-for="p in pts" :key="'e' + p.year">
              <path :class="p.kind === 'used' ? 'dm-bar' : 'dm-bar-faint'" :d="long ? `M${p.x} ${p.lo}V${p.hi}` : `M${p.x} ${p.lo}V${p.hi}M${p.x - 2} ${p.lo}h4M${p.x - 2} ${p.hi}h4`" />
            </template>
            <line class="dm-line" :x1="line.x1" :y1="line.y1" :x2="line.x2" :y2="line.y2" />
            <circle v-for="p in pts" :key="'p' + p.year" :class="p.kind === 'used' ? 'dm-point' : p.kind === 'out' ? 'dm-point-hollow' : 'dm-point-faint'" :cx="p.x" :cy="p.y" :r="long ? 2.2 : 3.2" />
            <path class="sty-handle dm-grab" :d="handle.d" />
          </g>
          <DemoAxes :axis="axL" :clip="id" />
        </DemoPlot>
        <DemoPlot v-if="pulls" v-slot="{ id }" :box="boxP" :label="`the pulls of the years used; ${residuals.inside} of ${residuals.list.length} inside plus or minus 1; the longest run on one side ${residuals.run} years`">
          <g v-if="axP.ready && fit" :clip-path="`url(#${id})`">
            <rect class="sty-band" :x="axP.box.l" :width="axP.box.w" :y="axP.y(1)" :height="axP.y(-1) - axP.y(1)" />
            <line class="dm-ref-solid" :x1="axP.box.l" :x2="axP.box.r" :y1="axP.y(0)" :y2="axP.y(0)" />
            <line v-for="p in pullMarks" :key="'z' + p.year" class="sty-pull" :class="{ 'sty-run': p.run }" :x1="p.x" :x2="p.x" :y1="axP.y(0)" :y2="p.y" />
          </g>
          <DemoAxes :axis="axP" :clip="id" />
        </DemoPlot>
      </div>
      <DemoPlot v-slot="{ id }" :box="boxR" interactive label="the slope and its standard error for every first year" @press="onPressR" @drag="onPressR">
        <g v-if="axR.ready" :clip-path="`url(#${id})`">
          <line class="dm-ref" :x1="axR.box.l" :x2="axR.box.r" :y1="axR.y(0)" :y2="axR.y(0)" />
          <path v-for="s in slopes" :key="'e' + s.start" :class="s.on ? 'sty-bar-on' : 'dm-bar-faint'" :d="`M${s.x} ${s.lo}V${s.hi}`" />
          <circle v-for="s in slopes" :key="'p' + s.start" :class="s.on ? 'dm-dot' : 'dm-point-faint'" :cx="s.x" :cy="s.y" :r="s.on ? 5 : 2.4" />
        </g>
        <DemoAxes :axis="axR" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="start" label="first year" :min="first" :max="last" :step="1" :text="String(state.start)" />
      <DemoButtons :buttons="buttons" :active="state.start" reset @press="(y) => (start = y)" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.sty-start { stroke: var(--demo-c1); stroke-width: 1; stroke-dasharray: 3 4; opacity: 0.7; }
.sty-handle { fill: var(--demo-c1); stroke: var(--bg); stroke-width: 1.5; }
.sty-left { display: grid; grid-template: minmax(0, 1fr) / minmax(0, 1fr); gap: 0.35rem; min-width: 0; min-height: 0; }
.sty-two { grid-template-rows: minmax(0, 1.55fr) minmax(0, 1fr); }
.sty-long .dm-bar, .sty-long .dm-bar-faint { stroke-width: 0.8; opacity: 0.45; }
.sty-long .dm-bar-faint { opacity: 0.25; }
.sty-band { fill: var(--fg); opacity: 0.08; }
.sty-pull { stroke: var(--demo-c2); stroke-width: 1.6; }
.sty-pull.sty-run { stroke: var(--demo-c1); stroke-width: 2.2; }
.sty-bar-on { stroke: var(--demo-c1); stroke-width: 2; fill: none; }
</style>
