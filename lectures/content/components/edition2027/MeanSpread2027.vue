<!--
  MeanSpread (2027) — how far the mean of N measurements strays: s ÷ √N,
  checked on stored draws from the file's own values; and, in a second mode,
  the ± of the mean beside its distance from a reference as N grows.

    <MeanSpread src="p9_michelson" field="speed" mode="random" :n="1" :chips="[1, 4, 16, 20, 100]"
                unit="km/s" x-label="speed − 299 000 (km/s)" :x-min="600" :x-max="1100"
                noun="measurements" class="fig-fill mt-sm" />
    <MeanSpread … mode="random" order-switch :n="20" … />
    <MeanSpread … mode="band" :n="100" :chips="[20, 100, 400, 10000]" :reference="734.5" … />

  Props
    src, field   the data file and the key of its values ("speed"); `bins`
                 { start, width, counts } give the histogram; `unit` in the
                 file ("km/s − 299 000") gives the amount the values are short of
    draws        the file of stored draws (default: src + "_draws"), block `means`:
                 for each N the 1000 sums ÷ 10 and the places of the first draw
    mode         "random" or "band"
    n, chips     the N shown first and the N buttons
    unit, xLabel, xMin, xMax, noun
    zoom         "zoom in" on at the start (random)
    orderSwitch  adds "random draws | runs in a row" (random)
    reference    the dashed line of the band mode
    instruction, syncId

  mode="random". Top: the histogram of the values with the N values of one
  draw as dots and their mean as a line. Bottom: the means (1000 stored draws
  of N values, each put back after drawing; or, in a row, every window of N
  neighbouring values) with the Gaussian of width s ÷ √N. "zoom in" shows the
  means on x̄ ± 5 s ÷ √N. Nothing is drawn at random in the browser: the draws
  are those of figures/src/data2027/p9_09_uncertainty_of_a_measurement.py
  (numpy default_rng(2027)).

  mode="band". The values as a strip of dots, the mean with the band ± s ÷ √N,
  the reference dashed, the distance between them. The mean and s stay those
  of the file for every N: only the band changes; no value is added.

  Numbers checked (data2027/p9_michelson.json, p9_michelson_draws.json; p9.json
  slide38.spread_of_1000_means, slide38.s_over_sqrtN, slide38.first_draw_n4,
  rolling.windows_scatter, open.band_pm, open.z_ref_N)
    random: N = 1: 80.6 against 79.0 · 4: 38.9 against 39.5 (first draw 890, 810, 840, 890)
      16: 19.1 against 19.8 · 20: 17.1 against 17.7 · 100: 7.90 against 7.90;
      zoom at 100: 813 to 892
    in a row: N = 20: 32.4 (81 windows) · 16: 34.5 (85) · 4: 55.7 (97)
    band: N = 100: 299 852.4 ± 7.9 km/s, 117.9 km/s from the line, z = 14.9 ·
      20: ± 18, z = 6.7 · 400: ± 4.0, z = 29.8 · 10 000: ± 0.79, z = 149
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
import { useAxis, usePlotBox, niceStep, pathOf } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, pm } from 'slidev-addon-course/demo/fmt.js'
import { mean } from 'slidev-addon-course/demo/fits.js'
import { bin, gaussPdf, sd } from 'slidev-addon-course/demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, default: 'speed' },
  draws: { type: String, default: '' },
  mode: { type: String, default: 'random' },
  n: { type: Number, default: 1 },
  chips: { type: Array, default: () => [1, 4, 16, 20, 100] },
  unit: { type: String, default: '' },
  xLabel: { type: String, default: '' },
  xMin: { type: Number, default: null },
  xMax: { type: Number, default: null },
  noun: { type: String, default: 'values' },
  zoom: { type: Boolean, default: false },
  orderSwitch: { type: Boolean, default: false },
  reference: { type: Number, default: null },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const band = computed(() => props.mode === 'band')
const data = useData(() => props.src)
const stored = useData(() => (band.value ? '' : props.draws || `${props.src}_draws`))
const values = computed(() => data.value?.[props.field] ?? [])
const bins = computed(() => data.value?.bins ?? null)
const ready = computed(() => values.value.length > 1 && (band.value || (!!bins.value && !!stored.value?.means)))
const xbar = computed(() => mean(values.value))
const s = computed(() => sd(values.value))
// "km/s − 299 000": what the file's values are short of the quantity itself
const offset = computed(() => Number((/−\s*([\d\s\u2009]+)$/.exec(data.value?.unit ?? '')?.[1] ?? '0').replace(/[\s\u2009]/g, '')) || 0)
const x0 = computed(() => props.xMin ?? bins.value?.start ?? Math.min(...values.value))
const x1 = computed(() => props.xMax ?? (bins.value ? bins.value.start + bins.value.width * bins.value.counts.length : Math.max(...values.value)))

const state = useDemoSync(`MeanSpread${props.syncId}`, { n: props.n, zoom: props.zoom, row: false })
const N = computed(() => state.n)
const row = computed(() => props.orderSwitch && state.row)
const se = computed(() => s.value / Math.sqrt(N.value))

// ---- mode "random": the means and one draw
const means = computed(() => {
  if (row.value) {
    const out = []
    let sum = 0
    values.value.forEach((v, i) => {
      sum += v
      if (i >= N.value) sum -= values.value[i - N.value]
      if (i >= N.value - 1) out.push(sum / N.value)
    })
    return out
  }
  return (stored.value.means[N.value]?.sums10 ?? []).map((v) => (v * 10) / N.value)
})
const draw = computed(() => (row.value ? values.value.slice(0, N.value) : (stored.value.means[N.value]?.first ?? []).map((i) => values.value[i])))
const spread = computed(() => sd(means.value))

const box = usePlotBox()
const split = computed(() => {
  const room = Math.max(40, box.h - 8 - 28 - 46)       // the two plotting areas together
  const top = Math.round(room * 0.4)
  return { top, lowT: 8 + top + 28 }
})
const topMax = computed(() => Math.max(...bins.value.counts) * 1.14)
const axT = useAxis(() => ({
  x: { min: x0.value, max: x1.value, step: 100, minor: 2, label: false },
  y: { min: 0, max: topMax.value, ticks: [], label: false },
  margin: { l: 14, t: 8, b: Math.max(0, box.h - 8 - split.value.top) },
}), box)
const view = computed(() => {
  if (!state.zoom) return { a: x0.value, b: x1.value }
  return { a: Math.max(x0.value, xbar.value - 5 * se.value), b: Math.min(x1.value, xbar.value + 5 * se.value) }
})
// a bin of the means: the largest of 1, 2, 5 × a power of ten under s ÷ √N ÷ 3.2; at N = 1 the file's own bins
const binW = computed(() => {
  if (N.value === 1 && bins.value) return bins.value.width
  const want = se.value / 3.2
  const p = 10 ** Math.floor(Math.log10(want))
  const m = want / p
  return (m >= 5 ? 5 : m >= 2 ? 2 : 1) * p
})
const hist = computed(() => {
  const w = binW.value
  const start = Math.floor(view.value.a / w) * w
  const count = Math.ceil((view.value.b - start) / w - 1e-9)
  return { w, start, counts: bin(means.value, start, w, count) }
})
const bell = (x) => means.value.length * hist.value.w * gaussPdf(x, xbar.value, se.value)
const lowMax = computed(() => Math.max(...hist.value.counts, bell(xbar.value)) * 1.14)
const axB = useAxis(() => ({
  x: { min: view.value.a, max: view.value.b, step: niceStep(view.value.b - view.value.a, 6), minor: 2, label: props.xLabel },
  y: { min: 0, max: lowMax.value, ticks: [], label: false },
  margin: { l: 14, t: split.value.lowT, b: 46 },
}), box)
const barsOf = (A, start, w, counts) => counts.map((c, i) => {
  const x = A.x(start + i * w)
  return { i, c, x, w: A.x(start + (i + 1) * w) - x, y: A.y(c), h: A.y(0) - A.y(c) }
}).filter((b) => b.c > 0)
const topBars = computed(() => barsOf(axT.value, bins.value.start, bins.value.width, bins.value.counts))
const lowBars = computed(() => barsOf(axB.value, hist.value.start, hist.value.w, hist.value.counts))
const curve = computed(() => pathOf(axB.value, bell, view.value.a, view.value.b, 200))
// equal values stack upwards; `step` fits the tallest stack into `tall` px
function stack(list, A, base, r, tall) {
  const seen = new Map()
  for (const v of list) seen.set(v, (seen.get(v) ?? 0) + 1)
  const most = Math.max(1, ...seen.values())
  const step = Math.min(2 * r + 0.6, (tall - r) / most)
  const at = new Map()
  return list.map((v, i) => {
    const j = at.get(v) ?? 0
    at.set(v, j + 1)
    return { i, x: A.x(v), y: base - r - 1 - j * step }
  })
}
const drawDots = computed(() => stack([...draw.value].sort((a, b) => a - b), axT.value, axT.value.box.b, 2.4, axT.value.box.h - 4))
const drawMean = computed(() => (draw.value.length ? mean(draw.value) : xbar.value))
const zoomBand = computed(() => {
  const A = axT.value
  return { x: A.x(view.value.a), w: A.x(view.value.b) - A.x(view.value.a) }
})

// ---- mode "band"
const boxS = usePlotBox()
const axS = useAxis(() => ({
  x: { min: x0.value, max: x1.value, step: 100, minor: 2, label: props.xLabel },
  y: { min: 0, max: 1, ticks: [], label: false },
  margin: { l: 14 },
}), boxS)
const strip = computed(() => stack([...values.value].sort((a, b) => a - b), axS.value, axS.value.box.b - 6, 3.1, axS.value.box.h * 0.55))
const bandMarks = computed(() => {
  const A = axS.value
  const xm = A.x(xbar.value)
  const half = Math.max(0.5, (A.x(xbar.value + se.value) - A.x(xbar.value - se.value)) / 2)
  const xr = props.reference == null ? null : A.x(props.reference)
  return { xm, half, xr, yd: A.box.t + 40 }
})
const z = computed(() => (props.reference == null ? null : (xbar.value - props.reference) / se.value))

// ---- controls and readout
const largestInRow = computed(() => Math.max(...props.chips.filter((c) => c < values.value.length)))
const chipButtons = computed(() => props.chips.map((c) => ({
  id: c,
  label: fmt(c),
  disabled: !band.value && (row.value ? c >= values.value.length : !stored.value?.means?.[c]),
})))
const orders = [{ id: 'random', label: 'random draws' }, { id: 'row', label: 'runs in a row' }]
function setOrder(id) {
  state.row = id === 'row'
  if (state.row && state.n >= values.value.length) state.n = largestInRow.value
}
const num3 = (v) => fmt(v, { sig: 3 })
const readout = computed(() => {
  if (band.value) {
    const rows = [
      { label: `*s* ÷ √*N* = ${fmt(s.value, { digits: 1 })} ÷ √${fmt(N.value)}`, value: fmt(se.value, { sig: 2 }), unit: props.unit },
      { wide: `${pm(offset.value + xbar.value, se.value)} ${props.unit}`, tone: 'mean' },
    ]
    if (props.reference != null) {
      rows.push({ label: 'mean − reference', value: fmt(xbar.value - props.reference, { digits: 1 }), unit: props.unit })
      rows.push({ label: 'in standard errors, *z*', value: fmt(z.value, { digits: Math.abs(z.value) >= 100 ? 0 : 1 }) })
    }
    return rows
  }
  return [
    { label: `spread of the ${fmt(means.value.length)} means`, value: num3(spread.value), unit: props.unit, tone: 'mean' },
    { label: `*s* ÷ √*N* = ${fmt(s.value, { digits: 1 })} ÷ √${fmt(N.value)}`, value: num3(se.value), unit: props.unit, tone: 'accent' },
    { label: row.value ? (N.value === 1 ? 'the run marked' : 'the runs marked: their mean') : 'the draw marked: its mean', value: fmt(drawMean.value, { digits: 1 }), unit: props.unit },
  ]
})
const label = computed(() => {
  if (!ready.value) return ''
  if (band.value) return `the ${values.value.length} ${props.noun} as dots; the mean ${fmt(xbar.value, { digits: 1 })} with a band of ${fmt(se.value, { sig: 2 })} for N = ${N.value}`
  return `the means of ${N.value} ${props.noun}: they spread by ${num3(spread.value)}, s over root N is ${num3(se.value)}`
})
</script>

<template>
  <DemoFrame class="msp" :ready="ready" side="17.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-if="band" v-slot="{ id }" :box="boxS" :label="label">
        <template v-if="axS.ready">
          <g :clip-path="`url(#${id})`">
            <rect class="msp-band" :x="bandMarks.xm - bandMarks.half" :y="axS.box.t" :width="2 * bandMarks.half" :height="axS.box.h" />
            <line class="msp-mean" :x1="bandMarks.xm" :x2="bandMarks.xm" :y1="axS.box.t" :y2="axS.box.b" />
            <circle v-for="d in strip" :key="d.i" class="dm-point" :cx="d.x" :cy="d.y" r="3.1" />
            <template v-if="bandMarks.xr != null">
              <line class="dm-ref" :x1="bandMarks.xr" :x2="bandMarks.xr" :y1="axS.box.t" :y2="axS.box.b" />
              <line class="msp-dist" :x1="bandMarks.xr" :x2="bandMarks.xm" :y1="bandMarks.yd" :y2="bandMarks.yd" />
              <line class="msp-dist" :x1="bandMarks.xr" :x2="bandMarks.xr" :y1="bandMarks.yd - 5" :y2="bandMarks.yd + 5" />
              <line class="msp-dist" :x1="bandMarks.xm" :x2="bandMarks.xm" :y1="bandMarks.yd - 5" :y2="bandMarks.yd + 5" />
              <text class="dm-text dm-halo" :x="(bandMarks.xr + bandMarks.xm) / 2" :y="bandMarks.yd - 10" text-anchor="middle">{{ fmt(xbar - reference, { digits: 1 }) }} {{ unit }}</text>
              <text class="dm-text-dim dm-halo" :x="bandMarks.xr - 7" :y="bandMarks.yd + 34" text-anchor="end">reference {{ fmt(reference, { digits: 1 }) }}</text>
            </template>
            <text class="msp-meantext ixf-text dm-halo" :x="bandMarks.xm + bandMarks.half + 7" :y="bandMarks.yd + 34">mean {{ pm(xbar, se) }}</text>
          </g>
        </template>
        <DemoAxes :axis="axS" :clip="id" />
      </DemoPlot>
      <DemoPlot v-else v-slot="{ id }" :box="box" :label="label">
        <template v-if="axT.ready && axB.ready">
          <rect v-if="state.zoom" class="msp-zoom" :x="zoomBand.x" :y="axT.box.t" :width="zoomBand.w" :height="axT.box.h" />
          <rect v-for="b in topBars" :key="'t' + b.i" class="msp-all" :x="b.x" :y="b.y" :width="b.w" :height="b.h" />
          <line class="msp-mean" :x1="axT.x(drawMean)" :x2="axT.x(drawMean)" :y1="axT.box.t" :y2="axT.box.b" />
          <circle v-for="d in drawDots" :key="'d' + d.i" class="dm-point" :cx="d.x" :cy="d.y" r="2.4" />
          <text class="dm-text-dim" :x="axT.box.l + 8" :y="axT.box.t + 16">the {{ fmt(values.length) }} {{ noun }}</text>
          <text class="msp-meantext ixf-text" :x="axT.box.r - 8" :y="axT.box.t + 16" text-anchor="end">{{ row ? (N === 1 ? 'run 1:' : `runs 1 to ${N}: mean`) : `one draw of ${N}: mean` }} {{ fmt(drawMean, { digits: 1 }) }}</text>
          <DemoAxes :axis="axT" />
          <g :clip-path="`url(#${id})`">
            <rect v-for="b in lowBars" :key="'m' + b.i" class="msp-means" :x="b.x" :y="b.y" :width="b.w" :height="b.h" />
            <path class="dm-line" :d="curve" />
          </g>
          <text class="dm-text" :x="axB.box.l + 8" :y="axB.box.t + 16">{{ fmt(means.length) }} means of {{ N }}{{ row ? ' in a row' : '' }}</text>
          <text class="dm-text-accent" :x="axB.box.r - 8" :y="axB.box.t + 16" text-anchor="end">Gaussian, width <tspan class="ixf-it">s</tspan> ÷ √<tspan class="ixf-it">N</tspan></text>
          <DemoAxes :axis="axB" :clip="id" />
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons label="*N*" :buttons="chipButtons" :active="N" :reset="band" @press="(c) => (state.n = c)" @reset="state.$reset()" />
      <DemoButtons v-if="!band && orderSwitch" :buttons="orders" :active="row ? 'row' : 'random'" @press="setOrder" />
      <DemoButtons v-if="!band" :buttons="[{ id: 'zoom', label: 'zoom in' }]" :active="state.zoom ? 'zoom' : null" reset @press="state.zoom = !state.zoom" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.msp-all { fill: color-mix(in srgb, var(--fg) 10%, transparent); stroke: var(--dim); stroke-width: 1; }
.msp-means { fill: color-mix(in srgb, var(--fg) 30%, transparent); stroke: var(--fg); stroke-width: 0.8; }
.msp-mean { stroke: var(--demo-c4); stroke-width: 2; }
.msp-band { fill: var(--demo-c4); opacity: 0.38; }
.msp-meantext { fill: var(--demo-c4); }
.msp-dist { stroke: var(--fg); stroke-width: 1.5; }
.msp-zoom { fill: var(--fg); opacity: 0.07; }
.msp :deep(.demo-tone-mean) { color: var(--demo-c4); }
</style>
