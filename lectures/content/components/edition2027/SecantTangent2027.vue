<!--
  SecantTangent (2027) — the derivative as the limit of a secant, on S(μ) of
  a few values: the line through the points at μ and μ + h turns onto the
  tangent as h shrinks.

    <SecantTangent src="p10_yearly_means" :mu="8" :h="1" class="fig-fill mt-sm" />

  Props
    src, series   the data file and the key in it that holds { years, means } ("four")
    mu            the point shown first
    h             the nudge shown first, one of `steps` (default 1, 0.1, 0.01, 0.001)
    steps         the h buttons
    muMin, muMax, muStep   the slider (as MissSquares: 7 to 9.5 in steps of 0.005)
    xMin, xMax    the μ the curve is drawn for (default: one unit beyond the slider's ends)
    unit          "°C"
    syncId        a suffix for a second copy on one slide

  Draws S(μ) = Σ (y_i − μ)², the point at μ, the point at μ + h, the secant
  through both across the plot (--demo-c2, labelled "secant"), the tangent at
  μ dashed (labelled "tangent"), and the run h with the rise it gives. The
  secant's slope is (S(μ + h) − S(μ)) ÷ h; the tangent's is −2 Σ (y_i − μ);
  they differ by N·h. Drag the point at μ along the curve, or use the slider.

  Numbers checked (data2027/p10_yearly_means.json, key "four"; brief P10, 1.3),
  at μ = 8, S = 3.059, tangent −0.76:
    h = 1      S(9) = 6.299       secant +3.24
    h = 0.1    S(8.1) = 3.023     secant −0.36
    h = 0.01   S(8.01) = 3.0518   secant −0.72
    h = 0.001  S(8.001) = 3.058244  secant −0.756      (secant − tangent = 4h)
  The curve is drawn for μ from 6 to 10.5. At 8.095 the tangent's slope is 0.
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
import { useAxis, usePlotBox, pathOf, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { mean, sum, sumSquares } from 'slidev-addon-course/demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  series: { type: String, default: 'four' },
  mu: { type: Number, default: null },
  h: { type: Number, default: 1 },
  steps: { type: Array, default: () => [1, 0.1, 0.01, 0.001] },
  muMin: { type: Number, default: null },
  muMax: { type: Number, default: null },
  muStep: { type: Number, default: 0.005 },
  xMin: { type: Number, default: null },
  xMax: { type: Number, default: null },
  unit: { type: String, default: '°C' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ys = computed(() => data.value?.[props.series]?.means ?? [])
const ready = computed(() => ys.value.length > 0)
const clean = (v) => Number(v.toPrecision(12))
const best = computed(() => (ready.value ? clean(mean(ys.value)) : 0))
const lo = computed(() => props.muMin ?? Math.floor(Math.min(...ys.value)))
const hi = computed(() => props.muMax ?? Math.ceil(Math.max(...ys.value) * 2) / 2)
const x0 = computed(() => props.xMin ?? lo.value - 1)
const x1 = computed(() => props.xMax ?? hi.value + 1)

const state = useDemoSync(`SecantTangent${props.syncId}`, { mu: props.mu, h: props.h })
const mu = computed({
  get: () => state.mu ?? Math.round(best.value * 2) / 2,
  set: (v) => { state.mu = clean(Math.min(hi.value, Math.max(lo.value, v))) },
})
const snap = (v) => lo.value + Math.round((v - lo.value) / props.muStep) * props.muStep
const h = computed(() => state.h)

const Sof = (m) => sumSquares(ys.value, m)
const S0 = computed(() => clean(Sof(mu.value)))
const S1 = computed(() => clean(Sof(mu.value + h.value)))
const secant = computed(() => clean((S1.value - S0.value) / h.value))
const tangent = computed(() => clean(-2 * (sum(ys.value) - ys.value.length * mu.value)))

const box = usePlotBox()
const yTop = computed(() => {
  const top = Math.max(Sof(x0.value), Sof(x1.value))
  const step = niceStep(top, 5)
  return Math.ceil(top / step) * step
})
const ax = useAxis(() => ({
  x: { min: x0.value, max: x1.value, step: niceStep(x1.value - x0.value, 5), minor: 5, label: `the guess *μ* (${props.unit})` },
  y: { min: 0, max: yTop.value, step: niceStep(yTop.value, 5), minor: 5, label: `*S* (${props.unit}²)` },
}), box)
const curve = computed(() => (ax.value.ready ? pathOf(ax.value, Sof, x0.value, x1.value, 160) : ''))

// A line through (m, s) with the given slope, across the plot; where its label goes.
function across(m, s, slope, at) {
  const a = ax.value
  const f = (x) => s + slope * (x - m)
  let xa = x0.value
  let xb = x1.value
  if (slope !== 0) {                             // the part of the line inside the y range
    const xLo = m + (0 - s) / slope
    const xHi = m + (yTop.value - s) / slope
    xa = Math.max(xa, Math.min(xLo, xHi))
    xb = Math.min(xb, Math.max(xLo, xHi))
  }
  const xl = xa + (xb - xa) * at
  return { x1: a.x(x0.value), y1: a.y(f(x0.value)), x2: a.x(x1.value), y2: a.y(f(x1.value)), lx: a.x(xl), ly: a.y(f(xl)) }
}
const secLine = computed(() => (ax.value.ready ? across(mu.value, S0.value, secant.value, 0.86) : null))
const tanLine = computed(() => (ax.value.ready ? across(mu.value, S0.value, tangent.value, 0.14) : null))
const p0 = computed(() => ({ x: ax.value.x(mu.value), y: ax.value.y(S0.value) }))
const p1 = computed(() => ({ x: ax.value.x(mu.value + h.value), y: ax.value.y(S1.value) }))
const runWide = computed(() => p1.value.x - p0.value.x > 26)

const readout = computed(() => [
  { label: '*S*(*μ*)', value: fmt(S0.value, { digits: 6, trim: 3 }), unit: `${props.unit}²` },
  { label: '*S*(*μ* + *h*)', value: fmt(S1.value, { digits: 6, trim: 3 }), unit: `${props.unit}²` },
  { label: 'secant: [*S*(*μ* + *h*) − *S*(*μ*)|*h*]', value: fmt(secant.value, { digits: 3, trim: 2, sign: true }), unit: props.unit, tone: 'warn' },
  { label: 'tangent: [*dS*|*dμ*]', value: fmt(tangent.value, { digits: 3, trim: 2, sign: true }), unit: props.unit },
  { label: 'secant − tangent', value: fmt(secant.value - tangent.value, { digits: 3, trim: 2 }), unit: props.unit, tone: 'dim' },
])
const hButtons = computed(() => props.steps.map((v) => ({ id: v, label: fmt(v) })))
function drag(p) { mu.value = snap(ax.value.xInv(p.x)) }
</script>

<template>
  <DemoFrame class="sct" :ready="ready" side="17.5rem" instruction="Shrink h. Drag the point along the curve.">
    <template #plot>
      <DemoPlot
        v-slot="{ id }"
        :box="box"
        interactive
        :label="`S against mu; at mu = ${fmt(mu, { digits: 3 })} the secant with h = ${fmt(h)} has slope ${fmt(secant, { digits: 3 })}, the tangent ${fmt(tangent, { digits: 3 })}`"
        @press="drag"
        @drag="drag"
      >
        <g v-if="ax.ready" :clip-path="`url(#${id})`">
          <path class="dm-line" :d="curve" />
          <line class="dm-ref" :x1="ax.x(best)" :x2="ax.x(best)" :y1="ax.box.t" :y2="ax.box.b" />
          <line class="sct-tangent" :x1="tanLine.x1" :y1="tanLine.y1" :x2="tanLine.x2" :y2="tanLine.y2" />
          <line class="sct-secant" :x1="secLine.x1" :y1="secLine.y1" :x2="secLine.x2" :y2="secLine.y2" />
          <path class="sct-run" :d="`M${p0.x} ${p0.y}H${p1.x}V${p1.y}`" />
          <text v-if="runWide" class="dm-text-dim dm-halo" :x="(p0.x + p1.x) / 2" :y="p0.y + 17" text-anchor="middle"><tspan class="ixf-it">h</tspan> = {{ fmt(h) }}</text>
          <text class="dm-text dm-halo" :x="tanLine.lx" :y="tanLine.ly + 20" text-anchor="middle">tangent</text>
          <text class="sct-seclab dm-halo ixf-text" :x="secLine.lx" :y="secLine.ly - 10" text-anchor="middle">secant</text>
          <circle class="sct-p1" :cx="p1.x" :cy="p1.y" r="5" />
          <circle class="dm-dot-fg dm-grab" :cx="p0.x" :cy="p0.y" r="6" />
        </g>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons label="nudge *h*" :buttons="hButtons" :active="h" @press="(v) => (state.h = v)" />
      <DemoSlider v-model="mu" label="the guess *μ*" :min="lo" :max="hi" :step="muStep" :format="{ digits: 3, trim: 1 }" :unit="unit" />
      <DemoButtons :buttons="[{ id: 'mean', label: 'the mean' }]" :active="Math.abs(mu - best) < 1e-9 ? 'mean' : null" reset @press="mu = best" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.sct-secant { stroke: var(--demo-c2); stroke-width: 2; stroke-linecap: round; }
.sct-tangent { stroke: var(--fg); stroke-width: 1.4; stroke-dasharray: 6 4; }
.sct-run { fill: none; stroke: var(--dim); stroke-width: 1; }
.sct-p1 { fill: var(--demo-c2); stroke: var(--bg); stroke-width: 1.5; }
.sct-seclab { fill: var(--demo-c2); }
.sct :deep(.demo-tone-warn) { color: var(--demo-c2); }
</style>
