<!--
  CombineTwo — two measurements of one quantity and their combination: each
  weighted by 1 ÷ σ², the weighted mean, σ = 1 ÷ √(sum of the weights).

    <CombineTwo src="p9_higgs" instruction="Predict the combined ±; then combine and move CMS."
                class="fig-fill mt-sm" />

  Props
    src          the data file: { quantity, unit, measurements: [{ name, value, sigma }, { … }] };
                 the first measurement stays, the sliders move the second
    xMin, xMax   the axis of the quantity (123 to 128.5)
    sigmaMin, sigmaMax   the slider of the second measurement's σ (0.2 to 2.0), step 0.001;
                 its stops: the first measurement's σ, the file's, the largest
    valueMin, valueMax   the slider of the second measurement's value (124.0 to 127.5),
                 step 0.01; its stop: the file's
    instruction, syncId

  Draws one plot on the axis of the quantity. Above: a row for each
  measurement, the value as a point with a bar of ± σ, its numbers over it;
  the third row is the combination, "? ± ?" until "combine" is pressed (the
  room predicts first). Below: each measurement's Gaussian curve of area 1,
  so the narrower one is taller, with the part within ± σ filled; the
  combination's curve is the Gaussian of the weighted mean and its σ, which
  is the product of the two curves scaled to area 1. The first measurement in
  the second colour, the moved one in the first (the sliders' colour), the
  combination in the third.

  The height axis is fixed while the combination is no narrower than that of
  two measurements with the file's smaller σ (here: the second σ from 0.566
  up); for a narrower second σ it grows with the tallest curve, and its ticks
  show it. It does not change when "combine" is pressed.

  Numbers. A slider value within half a step of a σ in the file stands for
  that σ unrounded (0.640 for 0.640312, 0.566 for 0.565685), so the opening
  state and the stops give the file's numbers: 1 ÷ 0.32 = 3.125. The table
  prints σ² and the weight to three decimals; the shares are whole per cent
  and add up to 100; the combined ± is 1 ÷ √(the sum of the two printed
  weights), written out under the result. z is (first − second) ÷ √(σ₁² + σ₂²).

  Numbers checked (data2027/p9_higgs.json: ATLAS 126.0 ± 0.565685, CMS 125.3 ± 0.640312 GeV;
  p9.json higgs2012.weights, higgs2012.combined, higgs2012.z, combine.equal_sigma,
  combine.cms_sigma_2, combine.cms_sigma_02)
    opening: σ² 0.320 and 0.410, weights 3.125 and 2.439, shares 56% and 44%, z = +0.8 (0.82)
    combine: 125.69 ± 0.42 GeV, σ = 1 ÷ √(3.125 + 2.439) = 0.42
    CMS σ at the stop 0.566 (ATLAS's): 3.125 and 3.125, 50% and 50%, 125.65 ± 0.40 GeV, z = +0.9
    CMS σ = 2.0: 3.125 and 0.250, 93% and 7%, 125.95 ± 0.54 GeV
    CMS σ = 0.2: 3.125 and 25.000, 11% and 89%, 125.38 ± 0.19 GeV
    CMS mass 124.0: z = +2.3, 125.12 ± 0.42 · 127.5: z = −1.8, 126.66 ± 0.42 · 126.0: z = 0.0
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, pathOf, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, round } from 'slidev-addon-course/demo/fmt.js'
import { gaussPdf } from 'slidev-addon-course/demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  xMin: { type: Number, default: 123 },
  xMax: { type: Number, default: 128.5 },
  sigmaMin: { type: Number, default: 0.2 },
  sigmaMax: { type: Number, default: 2 },
  valueMin: { type: Number, default: 124 },
  valueMax: { type: Number, default: 127.5 },
  instruction: { type: String, default: 'Predict the combined ±; then combine and move the second.' },
  syncId: { type: String, default: '' },
})

const S_STEP = 0.001
const S_DIGITS = 3
const V_STEP = 0.01

const data = useData(() => props.src)
const ready = computed(() => (data.value?.measurements?.length ?? 0) >= 2)
const first = computed(() => data.value.measurements[0])
const second = computed(() => data.value.measurements[1])
const unit = computed(() => data.value?.unit ?? '')
const quantity = computed(() => data.value?.quantity ?? 'value')

// sigma, value: null = the file's (the opening state)
const state = useDemoSync(`CombineTwo${props.syncId}`, { sigma: null, value: null, shown: false })
const sSlider = computed({ get: () => state.sigma ?? round(second.value.sigma, S_DIGITS), set: (v) => { state.sigma = v } })
const vSlider = computed({ get: () => state.value ?? second.value.value, set: (v) => { state.value = v } })
// a slider value within half a step of a σ of the file is that σ, unrounded
const sigma2 = computed(() => {
  const v = sSlider.value
  for (const s of [second.value.sigma, first.value.sigma]) if (Math.abs(v - s) <= S_STEP / 2) return s
  return v
})

function combine(m1, s1, m2, s2) {
  const w1 = 1 / (s1 * s1)
  const w2 = 1 / (s2 * s2)
  return { w1, w2, mean: (w1 * m1 + w2 * m2) / (w1 + w2), sigma: 1 / Math.sqrt(w1 + w2) }
}
const now = computed(() => {
  const a = first.value
  const m2 = vSlider.value
  const s2 = sigma2.value
  const c = combine(a.value, a.sigma, m2, s2)
  // the ± as printed: from the sum of the two printed weights
  const sum = round(c.w1, 3) + round(c.w2, 3)
  const share1 = Math.round((100 * c.w1) / (c.w1 + c.w2))
  return {
    ...c, m1: a.value, s1: a.sigma, m2, s2, sum, share1,
    sigmaPrinted: 1 / Math.sqrt(sum),
    z: (a.value - m2) / Math.hypot(a.sigma, s2),
  }
})
const val = (v) => fmt(v, { digits: 2, trim: 1 })
const resultText = computed(() => `${fmt(now.value.mean, { digits: 2 })} ± ${fmt(now.value.sigmaPrinted, { digits: 2 })}`)

// ---- the plot: three rows over the curves, one axis
const M = { l: 58, r: 14, t: 12, b: 46 }
const ROW = 34
const ROWS = 3 * ROW + 10
const box = usePlotBox()
const peak = (s) => 1 / (s * Math.sqrt(2 * Math.PI))
// the combined curve is the tallest; the axis holds the one of two measurements with the file's smaller σ
const yTop = computed(() => 1.1 * peak(Math.min(now.value.sigma, Math.min(first.value.sigma, second.value.sigma) / Math.SQRT2)))
const ax = useAxis(() => {
  const h = Math.max(1, box.h - M.t - M.b)
  const curves = Math.max(40, h - ROWS)
  const step = niceStep(yTop.value, 4)
  const ticks = []
  for (let i = 0; i * step <= yTop.value + 1e-9; i++) ticks.push(Number((i * step).toPrecision(12)))
  return {
    x: { min: props.xMin, max: props.xMax, step: niceStep(props.xMax - props.xMin, 6), minor: 2, label: `${quantity.value} (${unit.value})` },
    y: { min: 0, max: (yTop.value * h) / curves, step, ticks, label: false },
    margin: M,
  }
}, box)

const series = computed(() => {
  const A = ax.value
  const n = now.value
  const list = [
    { id: 'first', row: 0, name: first.value.name, m: n.m1, s: n.s1, text: `${first.value.name} ${val(n.m1)} ± ${fmt(n.s1, { digits: 3 })}` },
    { id: 'second', row: 1, name: second.value.name, m: n.m2, s: n.s2, text: `${second.value.name} ${val(n.m2)} ± ${fmt(n.s2, { digits: 3 })}` },
  ]
  if (state.shown) list.push({ id: 'out', row: 2, name: 'combined', m: n.mean, s: n.sigma, text: `combined ${resultText.value}` })
  const base = A.y(0)
  return list.map((r) => {
    const top = A.box.t + 5 + r.row * ROW
    const y = top + 25
    const px = A.x(r.m)
    const xl = A.x(r.m - r.s)
    const xr = A.x(r.m + r.s)
    const f = (v) => gaussPdf(v, r.m, r.s)
    let band = `M${xl.toFixed(1)} ${base.toFixed(1)}`
    for (let i = 0; i <= 32; i++) {
      const v = r.m - r.s + (2 * r.s * i) / 32
      band += `L${A.x(v).toFixed(1)} ${A.y(f(v)).toFixed(1)}`
    }
    band += `L${xr.toFixed(1)} ${base.toFixed(1)}Z`
    // the numbers over the point, kept inside the frame
    const half = r.text.length * 3.5 + 4
    const tx = Math.min(A.box.r - half - 4, Math.max(A.box.l + half + 4, px))
    return {
      id: r.id, px, xl, xr, y, tx, ty: top + 13, text: r.text, band,
      caps: `M${xl.toFixed(1)} ${y - 5}v10M${xr.toFixed(1)} ${y - 5}v10`,
      curve: pathOf(A, f, props.xMin, props.xMax, 280),
    }
  })
})
const rule = computed(() => ax.value.box.t + ROWS)
const hidden = computed(() => ({ x: ax.value.box.l + ax.value.box.w / 2, y: ax.value.box.t + 5 + 2 * ROW + 22 }))
const label = computed(() => {
  if (!ready.value) return ''
  const n = now.value
  const two = `${first.value.name} ${val(n.m1)} plus or minus ${fmt(n.s1, { digits: 2 })} and ${second.value.name} ${val(n.m2)} plus or minus ${fmt(n.s2, { digits: 2 })} ${unit.value}`
  return state.shown ? `${two}; combined ${fmt(n.mean, { digits: 2 })} plus or minus ${fmt(n.sigmaPrinted, { digits: 2 })} ${unit.value}` : `${two}; the combination is hidden`
})

// ---- controls and readout
const sStops = computed(() => [...new Set([round(first.value.sigma, S_DIGITS), round(second.value.sigma, S_DIGITS), props.sigmaMax])].filter((v) => v >= props.sigmaMin && v <= props.sigmaMax))
// two stops too close for their numbers side by side: the second goes on a line of its own under the first
const near = computed(() => sStops.value.length > 1 && Math.abs(sStops.value[1] - sStops.value[0]) / (props.sigmaMax - props.sigmaMin) < 0.16)
const vStops = computed(() => [second.value.value])
function press(id) { if (id === 'combine') state.shown = !state.shown }

const table = computed(() => {
  const n = now.value
  return [
    { id: 'first', name: first.value.name, v: fmt(n.s1 * n.s1, { digits: 3 }), w: fmt(n.w1, { digits: 3 }), share: fmt(n.share1, { unit: '%' }) },
    { id: 'second', name: second.value.name, v: fmt(n.s2 * n.s2, { digits: 3 }), w: fmt(n.w2, { digits: 3 }), share: fmt(100 - n.share1, { unit: '%' }) },
  ]
})
const rows = computed(() => {
  const n = now.value
  return [
    { label: `*z*, ${first.value.name} − ${second.value.name}`, value: fmt(n.z, { digits: 1, sign: true }) },
    state.shown
      ? { label: 'combined', value: resultText.value, unit: unit.value, tone: 'out', note: `*σ* = 1 ÷ √(${fmt(n.w1, { digits: 3 })} + ${fmt(n.w2, { digits: 3 })}) = ${fmt(n.sigmaPrinted, { digits: 2 })}` }
      : { label: 'combined', value: '? ± ?', unit: unit.value, tone: 'dim' },
  ]
})
</script>

<template>
  <DemoFrame class="cbt" :ready="ready" side="17rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <line class="cbt-rule" :x1="ax.box.l" :x2="ax.box.r" :y1="rule" :y2="rule" />
            <g v-for="s in series" :key="s.id" :class="`cbt-${s.id}`">
              <path class="cbt-band" :d="s.band" />
              <path class="cbt-curve" :d="s.curve" />
              <line class="cbt-bar" :x1="s.xl" :x2="s.xr" :y1="s.y" :y2="s.y" />
              <path class="cbt-bar" :d="s.caps" />
              <circle class="cbt-dot" :cx="s.px" :cy="s.y" r="4.5" />
              <text class="cbt-num ixf-text dm-halo" :x="s.tx" :y="s.ty" text-anchor="middle">{{ s.text }}</text>
            </g>
            <text v-if="!state.shown" class="dm-text-dim" :x="hidden.x" :y="hidden.y" text-anchor="middle">combined ? ± ?</text>
          </g>
          <text class="ixf-label" :transform="`translate(16 ${(rule + ax.box.b) / 2}) rotate(-90)`" text-anchor="middle">probability per {{ unit }}</text>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="sSlider" :class="{ 'cbt-near': near }" :label="`${second.name} *σ*`" :min="sigmaMin" :max="sigmaMax" :step="S_STEP" :format="{ digits: S_DIGITS }" :unit="unit" :stops="sStops" :stop-format="{ digits: S_DIGITS, trim: 1 }" />
      <DemoSlider v-model="vSlider" :label="`${second.name} ${quantity}`" :min="valueMin" :max="valueMax" :step="V_STEP" :format="{ digits: 2 }" :unit="unit" :stops="vStops" :stop-format="{ digits: 2, trim: 1 }" />
      <DemoButtons :buttons="[{ id: 'combine', label: 'combine' }]" :active="state.shown ? 'combine' : null" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout>
        <table class="demo-table">
          <thead>
            <tr><th /><th><DemoSym text="*σ*²" /></th><th><DemoSym text="weight 1 ÷ *σ*²" /></th><th>share</th></tr>
          </thead>
          <tbody>
            <tr v-for="r in table" :key="r.id"><td :class="`cbt-key-${r.id}`">{{ r.name }}</td><td>{{ r.v }}</td><td>{{ r.w }}</td><td>{{ r.share }}</td></tr>
          </tbody>
        </table>
      </DemoReadout>
      <DemoReadout :rows="rows" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.cbt-first { --cbt: var(--demo-c2); }
.cbt-second { --cbt: var(--demo-c1); }
.cbt-out { --cbt: var(--demo-c3); }
.cbt-band { fill: var(--cbt); opacity: 0.24; }
.cbt-curve { fill: none; stroke: var(--cbt); stroke-width: 2.2; stroke-linejoin: round; }
.cbt-bar { fill: none; stroke: var(--cbt); stroke-width: 2; }
.cbt-dot { fill: var(--cbt); stroke: var(--bg); stroke-width: 1.5; }
.cbt-num { fill: var(--cbt); }
.cbt-rule { stroke: var(--hair-strong); stroke-width: 1; }
.cbt .demo-table td.cbt-key-first { color: var(--demo-c2); }
.cbt .demo-table td.cbt-key-second { color: var(--demo-c1); }
.cbt :deep(.demo-tone-out) { color: var(--demo-c3); }
.cbt-near :deep(.demo-stops) { height: 2.1rem; }
.cbt-near :deep(.demo-stop:nth-child(2)) { transform: translate(-50%, 1.05rem); }
</style>
