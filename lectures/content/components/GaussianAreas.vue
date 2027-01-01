<!--
  GaussianAreas — the share of a Gaussian between −z and +z, laid over the
  histogram of a file's values.

    <GaussianAreas src="p9_michelson" mode="central" :mu="852.4" :sigma="79.0" :z="1"
                   x-label="speed − 299 000 (km/s)" histogram class="fig-fill mt-sm" />
    <GaussianAreas src="p11_tail" mode="tail" :mu="0" :sigma="9.5" :mark="16.2" class="fig-fill mt-sm" />
    <GaussianAreas src="p9_michelson" mode="height" :mu="852.4" :sigma="79.0" :mark="1070"
                   x-label="speed − 299 000 (km/s)" class="fig-fill mt-sm" />

  Props
    src, field    the data file and the key of its values ("speed"); its `bins`
                  { start, width, counts } give the histogram
    mode          "central": the area between μ − zσ and μ + zσ, described here.
                  "tail": the area from z upward, with a logarithmic height axis
                  on a button: GaussianTail.vue draws it (its header has the
                  props it reads: src, mu, sigma, mark, z, zMax) and this file
                  only hands them on
                  "height": the height of the curve one, two, three widths
                  out, against the bins' n ± √n: GaussianHeight.vue draws it
                  (its header has the props it reads: src, field, mu, sigma,
                  mark, sigmaMin, sigmaMax, xMin, xMax, yMax, xLabel, yLabel) and this
                  file only hands them on; xMin, xMax and yMax left at the
                  central mode's 400, 1300 and 42 give that mode's own axis
                  (550 to 1150, top 46)
    mu, sigma     the centre (fixed) and the width shown first
    z             the z shown first
    zMax          the slider of z runs from 0 to this (4); zStops its stops ([1, 2, 3])
    sigmaMin, sigmaMax   the slider of σ (50 to 150)
    xMin, xMax    the axis (400 to 1300); yMax the top of the count axis (42)
    xLabel        "quantity (unit)"
    yLabel        height mode only: the count axis ("runs in a bin of 50 km/s"); unset, GaussianHeight's own
    histogram     the histogram on at the start
    instruction, syncId

  Draws the histogram, the curve in values per bin (values × bin width ×
  height), the area between the two ends, the ends dashed with their numbers,
  and z on the upper edge. The share is erf(z ÷ √2) (demo/stats.js); "values
  inside" counts the file's values with |x − μ| < zσ.

  Numbers checked (data2027/p9_michelson.json; p9.json slide27.areas_1_2_3,
  area_1_96, ends_z1, slide28.inside_1_2_3_s, slide26.curve_per_bin)
    σ = 79.0: z = 1: 68.3%, 773.4 and 931.4, 67 of 100 · z = 2: 95.4%, 694.4 and 1010.4, 97
      z = 3: 99.7%, 615.4 and 1089.4, 100 · z = 1.96: 95.0%, 97 · z = 0: 0.0%, 0
      z = 4: 99.994% (three decimals from 99.9% up)
    z = 1: σ = 150: 68.3%, 97 inside · σ = 85: 68 · σ = 50: 52
    the curve's top: 25.2 values per bin at σ = 79.0, 39.9 at σ = 50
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
import { useAxis, usePlotBox, pathOf } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { gaussArea, gaussPdf } from 'slidev-addon-course/demo/stats.js'
import GaussianTail from './GaussianTail.vue'
import GaussianHeight from './GaussianHeight.vue'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, default: 'speed' },
  mode: { type: String, default: 'central' },
  mu: { type: Number, required: true },
  sigma: { type: Number, required: true },
  mark: { type: Number, default: null },        // tail mode: the value marked
  z: { type: Number, default: null },           // central mode opens at 1, tail mode at its mark
  zMax: { type: Number, default: null },        // central mode 4, tail mode 6
  zStops: { type: Array, default: () => [1, 2, 3] },
  sigmaMin: { type: Number, default: 50 },
  sigmaMax: { type: Number, default: 150 },
  xMin: { type: Number, default: 400 },
  xMax: { type: Number, default: 1300 },
  yMax: { type: Number, default: 42 },
  xLabel: { type: String, default: '' },
  yLabel: { type: String, default: '' },
  histogram: { type: Boolean, default: false },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const values = computed(() => data.value?.[props.field] ?? [])
const bins = computed(() => data.value?.bins ?? null)
const ready = computed(() => values.value.length > 0 && !!bins.value)
const unit = computed(() => /\(([^)]*)\)\s*$/.exec(props.xLabel)?.[1] ?? '')

const tail = computed(() => props.mode === 'tail')
const z0 = computed(() => props.z)           // the prop as given (z below is the state's)
const zTop = computed(() => props.zMax ?? 4)
const state = useDemoSync(`GaussianAreas${props.syncId}`, { z: props.z ?? 1, sigma: props.sigma, hist: props.histogram })
const z = computed({ get: () => state.z, set: (v) => { state.z = v } })
const sigma = computed({ get: () => state.sigma, set: (v) => { state.sigma = v } })
const lo = computed(() => props.mu - z.value * sigma.value)
const hi = computed(() => props.mu + z.value * sigma.value)
const share = computed(() => 100 * gaussArea(z.value))
const inside = computed(() => values.value.filter((v) => Math.abs(v - props.mu) < z.value * sigma.value).length)
// values per bin: how many values, times the bin's width, times the curve's height
const perBin = (x) => values.value.length * bins.value.width * gaussPdf(x, props.mu, sigma.value)

const box = usePlotBox()
const ax = useAxis(() => ({
  x: { min: props.xMin, max: props.xMax, step: 100, minor: 2, label: props.xLabel },
  y: { min: 0, max: props.yMax, step: 10, minor: 2, label: `values per ${fmt(bins.value.width)} ${unit.value}` },
  margin: { t: 38 },
}), box)
const bars = computed(() => bins.value.counts.map((c, i) => {
  const A = ax.value
  const x = A.x(bins.value.start + i * bins.value.width)
  return { i, x, w: A.x(bins.value.start + (i + 1) * bins.value.width) - x, y: A.y(c), h: A.y(0) - A.y(c) }
}))
const curve = computed(() => pathOf(ax.value, perBin, props.xMin, props.xMax, 240))
const area = computed(() => {
  const A = ax.value
  const a = Math.max(props.xMin, lo.value)
  const b = Math.min(props.xMax, hi.value)
  if (b <= a) return ''
  let d = `M${A.x(a).toFixed(1)} ${A.y(0).toFixed(1)}`
  for (let i = 0; i <= 120; i++) {
    const x = a + ((b - a) * i) / 120
    d += `L${A.x(x).toFixed(1)} ${A.y(perBin(x)).toFixed(1)}`
  }
  return `${d}L${A.x(b).toFixed(1)} ${A.y(0).toFixed(1)}Z`
})
const ends = computed(() => [
  { id: 'lo', v: lo.value, anchor: 'end', dx: -6 },
  { id: 'hi', v: hi.value, anchor: 'start', dx: 6 },
].filter((e) => e.v > props.xMin && e.v < props.xMax).map((e) => ({ ...e, x: ax.value.x(e.v), text: fmt(e.v, { digits: 1 }) })))
// z on the upper edge: a mark at every whole z inside the axis
const zTicks = computed(() => {
  const out = []
  const k0 = Math.ceil((props.xMin - props.mu) / sigma.value)
  const k1 = Math.floor((props.xMax - props.mu) / sigma.value)
  const every = k1 - k0 > 12 ? 2 : 1
  for (let k = k0; k <= k1; k++) out.push({ k, x: ax.value.x(props.mu + k * sigma.value), text: k % every === 0 ? fmt(k, { sign: true }) : '' })
  return out
})

const shareText = computed(() => fmt(share.value, { digits: share.value >= 99.9 ? 3 : 1, unit: '%' }))
const readout = computed(() => {
  const rows = [
    { label: `share between −*z* and +*z*`, value: shareText.value, tone: 'accent' },
    { label: 'from', value: fmt(lo.value, { digits: 1 }), unit: unit.value },
    { label: 'to', value: fmt(hi.value, { digits: 1 }), unit: unit.value },
  ]
  if (state.hist) rows.push({ label: `of the ${fmt(values.value.length)} values, inside`, value: fmt(inside.value) })
  return rows
})
const sStops = computed(() => [props.sigmaMin, props.sigma, props.sigmaMax])
const label = computed(() => (ready.value ? `the Gaussian with centre ${fmt(props.mu, { digits: 1 })} and width ${fmt(sigma.value, { digits: 1 })}: ${shareText.value} between ${fmt(lo.value, { digits: 1 })} and ${fmt(hi.value, { digits: 1 })}` : ''))
</script>

<template>
  <GaussianTail
    v-if="tail"
    :src="src"
    :mu="mu"
    :sigma="sigma"
    :mark="mark"
    :z="z0"
    :z-max="zMax ?? 6"
    :instruction="instruction || 'Set z and read the tail.'"
    :sync-id="syncId"
  />
  <GaussianHeight
    v-else-if="mode === 'height'"
    :src="src"
    :field="field"
    :mu="mu"
    :sigma="sigma"
    :mark="mark"
    :sigma-min="sigmaMin"
    :sigma-max="sigmaMax"
    :x-min="xMin === 400 ? undefined : xMin"
    :x-max="xMax === 1300 ? undefined : xMax"
    :y-max="yMax === 42 ? undefined : yMax"
    :x-label="xLabel"
    :y-label="yLabel || undefined"
    :instruction="instruction || undefined"
    :sync-id="syncId"
  />
  <DemoFrame v-else class="gar" :ready="ready && mode === 'central'" side="17.5rem" :instruction="instruction || 'Set z and read the shaded share.'">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <template v-if="state.hist">
              <rect v-for="b in bars" :key="b.i" class="gar-bar" :x="b.x" :y="b.y" :width="b.w" :height="b.h" />
            </template>
            <path class="gar-area" :d="area" />
            <path class="dm-line" :d="curve" />
            <g v-for="e in ends" :key="e.id">
              <line class="gar-end" :x1="e.x" :x2="e.x" :y1="ax.box.t" :y2="ax.box.b" />
              <text class="dm-text dm-halo" :x="e.x + e.dx" :y="ax.box.t + 17" :text-anchor="e.anchor">{{ e.text }}</text>
            </g>
          </g>
          <g class="gar-z">
            <path v-for="t in zTicks" :key="'zt' + t.k" class="ixf-ticks" :d="`M${t.x.toFixed(1)} ${ax.box.t}v-5`" />
            <template v-for="t in zTicks" :key="'zl' + t.k">
              <text v-if="t.text" class="ixf-tl" :x="t.x" :y="ax.box.t - 9" text-anchor="middle">{{ t.text }}</text>
            </template>
            <text class="ixf-label" :x="ax.box.l - 20" :y="ax.box.t - 9" text-anchor="end"><tspan class="ixf-it">z</tspan></text>
          </g>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="z" label="*z*" :min="0" :max="zTop" :step="0.01" :format="{ digits: 2 }" :stops="zStops" :stop-format="{}" />
      <DemoSlider v-model="sigma" label="width *σ*" :min="sigmaMin" :max="sigmaMax" :step="0.5" :format="{ digits: 1 }" :unit="unit" :stops="sStops" :stop-format="{ digits: 1, trim: 0 }" />
      <DemoButtons :buttons="[{ id: 'histogram', label: 'histogram' }]" :active="state.hist ? 'histogram' : null" reset @press="state.hist = !state.hist" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.gar-bar { fill: color-mix(in srgb, var(--fg) 30%, transparent); stroke: var(--fg); stroke-width: 1; }
.gar-area { fill: var(--demo-c1); opacity: 0.32; }
.gar-end { stroke: var(--demo-c1); stroke-width: 1.2; stroke-dasharray: 5 4; }
</style>
