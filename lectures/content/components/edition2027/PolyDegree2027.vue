<!--
  PolyDegree (2027) — the least-squares polynomial of a chosen degree through
  the ten yearly means, its S, its χ² and the value it gives for the next year.

    <PolyDegree src="p10_yearly_means" :degree="1" class="fig-fill mt-sm" />

  Props
    src        the data file: { years, means }; from (2015), x0 (2015)
    degree     the degree shown first, 0 to 9
    sigmaI     σ_i in °C for the error bars and χ². Unset: the scatter of the
               ten years about their straight line, √(S ÷ (N − 2))
    forecast   the year the curve is read at (2025)
    yRange     the temperature axis ([4, 12] °C)
    syncId     a suffix for a second copy on one slide

  The ten yearly means with ± σ_i; the polynomial of degree d (d + 1
  parameters) with the smallest S, drawn to the forecast year and cut at the
  plot's edges; its value there as a dot with its number or, off the plot, an
  arrow at the edge with its number; the straight line (degree 1) dashed
  behind it. The slider, the buttons or a row of the table pick the degree;
  the table shows the rows from degree 0 up to the highest degree chosen.

  The fit: x scaled to u in [−1, 1], powers 1, u, …, u^d, least squares by
  Householder QR (fits.js), stable up to degree 9.

  Numbers checked (data2027/p10_yearly_means.json, 2015–2024, σ_i = 0.72362;
  brief P10, 1.3): degree: S, χ², 2025
    0: 5.10, 9.74, 8.03 · 1: 4.19, 8.00, 8.61 · 2: 3.73, 7.13, 9.26 ·
    3: 3.50, 6.68, 10.01 · 4: 1.54, 2.94, 13.75 · 5: 1.09, 2.08, 10.31 ·
    6: 0.40, 0.76, 1.04 · 7: 0.39, 0.75, 3.30 · 8: 0.15, 0.29, 47.65 ·
    9: 0.00, 0.00, 211.11
  With the prop sigma-i = 0.7236 (four digits) degree 0 prints χ² = 9.75.
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from '../demo/DemoFrame.vue'
import DemoPlot from '../demo/DemoPlot.vue'
import DemoAxes from '../demo/DemoAxes.vue'
import DemoSlider from '../demo/DemoSlider.vue'
import DemoButtons from '../demo/DemoButtons.vue'
import DemoReadout from '../demo/DemoReadout.vue'
import DemoSym from '../demo/DemoSym.vue'
import { useData } from '../demo/useData.js'
import { useDemoSync } from '../demo/useDemoSync.js'
import { useAxis, usePlotBox } from '../demo/useAxis.js'
import { fmt } from '../demo/fmt.js'
import { lineFit, polyFit, yearsFrom } from '../demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  from: { type: Number, default: 2015 },
  x0: { type: Number, default: 2015 },
  degree: { type: Number, default: 1 },
  sigmaI: { type: Number, default: null },
  forecast: { type: Number, default: 2025 },
  yRange: { type: Array, default: () => [4, 12] },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const sel = computed(() => yearsFrom(data.value, props.from, props.x0))
const ready = computed(() => !!sel.value)
const dMax = computed(() => (sel.value ? sel.value.x.length - 1 : 9))
const sigma = computed(() => props.sigmaI ?? lineFit(sel.value.x, sel.value.y).sigmaI)
const xf = computed(() => props.forecast - props.x0)
const fits = computed(() => {
  if (!sel.value) return []
  const out = []
  for (let d = 0; d <= dMax.value; d++) {
    const f = polyFit(sel.value.x, sel.value.y, d)
    const S = Math.abs(f.S) < 1e-9 ? 0 : f.S
    out.push({ d, value: f.value, S, chi2: S / sigma.value ** 2, at: f.value(xf.value) })
  }
  return out
})

const d0 = Math.max(0, Math.min(9, Math.round(props.degree)))
const state = useDemoSync(`PolyDegree${props.syncId}`, { d: d0, top: d0 })
const d = computed({
  get: () => Math.min(state.d, dMax.value),
  set: (v) => { state.d = v; if (v > state.top) state.top = v },
})
const fit = computed(() => fits.value[d.value])

const box = usePlotBox()
const ax = useAxis(() => {
  const x = sel.value.x
  const ticks = []
  for (let t = x[0]; t <= xf.value; t++) if ((t + props.x0) % 2 === props.forecast % 2) ticks.push(t)
  return {
    x: { min: x[0] - 0.6, max: xf.value + 0.6, ticks, step: 2, minor: 2, format: (t) => String(t + props.x0), label: 'year' },
    y: { min: props.yRange[0], max: props.yRange[1], step: 1, minor: 2, label: 'yearly mean (°C)' },
  }
}, box)
const inY = (v) => v >= props.yRange[0] && v <= props.yRange[1]
function pathOfFit(f) {
  const A = ax.value
  const x1 = sel.value.x[0] - 0.5
  const x2 = xf.value + 0.3
  let out = ''
  for (let i = 0; i <= 400; i++) {
    const x = x1 + ((x2 - x1) * i) / 400
    const y = Math.max(A.box.t - 600, Math.min(A.box.b + 600, A.y(f.value(x))))
    out += `${i ? 'L' : 'M'}${A.x(x).toFixed(1)} ${y.toFixed(1)}`
  }
  return out
}
const curve = computed(() => (ax.value.ready && fit.value ? pathOfFit(fit.value) : ''))
const line = computed(() => (ax.value.ready && fits.value[1] ? pathOfFit(fits.value[1]) : ''))
const pts = computed(() => sel.value.x.map((x, i) => ({ x: ax.value.x(x), y: ax.value.y(sel.value.y[i]), lo: ax.value.y(sel.value.y[i] - sigma.value), hi: ax.value.y(sel.value.y[i] + sigma.value) })))
const future = computed(() => { const x = ax.value.x(sel.value.x[sel.value.x.length - 1] + 0.5); return { x, w: ax.value.box.r - x } })
const mark = computed(() => {
  const A = ax.value
  const v = fit.value.at
  const x = A.x(xf.value)
  const text = `${fmt(v, { digits: 2 })} °C`
  if (inY(v)) {
    const y = A.y(v)
    return { off: false, x, y, tx: x + 8, ty: y > A.box.b - 34 ? y - 14 : y + 24, text }
  }
  const up = v > props.yRange[1]
  const tip = up ? A.box.t + 6 : A.box.b - 6
  const s = up ? 1 : -1
  return {
    off: true,
    shaft: `M${x} ${tip + s * 30}V${tip + s * 8}`,
    head: `M${x} ${tip}l-5 ${s * 10}h10z`,
    tx: x - 10,
    ty: tip + s * 20 + 5,
    text,
  }
})

const rows = computed(() => fits.value.map((f) => ({
  d: f.d,
  shown: f.d <= Math.max(state.top, d.value),
  S: fmt(f.S, { digits: 2 }),
  chi2: fmt(f.chi2, { digits: 2 }),
  at: fmt(f.at, { digits: 2 }),
  far: !inY(f.at),
})))
const readout = computed(() => (fit.value ? [
  { wide: `degree ${d.value}: ${d.value + 1} parameter${d.value ? 's' : ''}` },
  { wide: `*χ*² with *σ*_i = ${fmt(sigma.value, { digits: 3 })} °C`, tone: 'dim' },
] : []))
const buttons = computed(() => [{ id: 1, label: 'degree 1' }, { id: dMax.value, label: `degree ${dMax.value}` }])
</script>

<template>
  <DemoFrame class="pdg" :ready="ready" side="17.5rem" instruction="Press degree 1, then degree 9. Read 2025 in the table.">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="fit ? `the ten yearly means and the polynomial of degree ${d}: S ${fmt(fit.S, { digits: 2 })}, chi-square ${fmt(fit.chi2, { digits: 2 })}, ${fmt(fit.at, { digits: 2 })} degrees in ${forecast}` : ''">
        <template v-if="ax.ready && fit">
          <rect class="pdg-future" :x="future.x" :y="ax.box.t" :width="future.w" :height="ax.box.h" />
          <g :clip-path="`url(#${id})`">
            <path v-if="d !== 1" class="pdg-line" :d="line" />
            <path class="dm-line" :d="curve" />
            <path v-for="(p, i) in pts" :key="'e' + i" class="dm-bar" :d="`M${p.x} ${p.lo}V${p.hi}M${p.x - 3.75} ${p.lo}h7.5M${p.x - 3.75} ${p.hi}h7.5`" />
            <circle v-for="(p, i) in pts" :key="'p' + i" class="dm-point" :cx="p.x" :cy="p.y" r="4.5" />
          </g>
          <g class="pdg-mark">
            <template v-if="mark.off">
              <path class="pdg-shaft" :d="mark.shaft" />
              <path class="pdg-head" :d="mark.head" />
            </template>
            <circle v-else :cx="mark.x" :cy="mark.y" r="6" />
            <text class="pdg-marktext dm-halo" :x="mark.tx" :y="mark.ty" text-anchor="end">{{ forecast }}: {{ mark.text }}</text>
          </g>
          <g v-if="d !== 1">
            <path class="pdg-line" :d="`M${ax.box.l + 12} ${ax.box.b - 38}h28`" />
            <text class="dm-text dm-halo" :x="ax.box.l + 48" :y="ax.box.b - 38" dy="0.33em">degree 1</text>
            <path class="dm-line" :d="`M${ax.box.l + 12} ${ax.box.b - 16}h28`" />
            <text class="dm-text dm-halo" :x="ax.box.l + 48" :y="ax.box.b - 16" dy="0.33em">degree {{ d }}</text>
          </g>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="d" label="degree" :min="0" :max="dMax" :step="1" :format="{ digits: 0 }" />
      <DemoButtons :buttons="buttons" :active="d" reset @press="(v) => (d = v)" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout">
        <table class="demo-table pdg-table">
          <thead>
            <tr><th>degree</th><th><DemoSym text="*S* (°C²)" /></th><th><DemoSym text="*χ*²" /></th><th>{{ forecast }} (°C)</th></tr>
          </thead>
          <tbody>
            <tr v-for="r in rows" :key="r.d" class="demo-tr-click" :class="{ on: r.d === d }" @mousedown.prevent @pointerdown.stop @click="d = r.d">
              <td>{{ r.d }}</td>
              <td>{{ r.shown ? r.S : '' }}</td>
              <td>{{ r.shown ? r.chi2 : '' }}</td>
              <td :class="{ 'demo-tone-warn': r.shown && r.far && r.d === d }">{{ r.shown ? r.at : '' }}</td>
            </tr>
          </tbody>
        </table>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.pdg-future { fill: var(--fg); opacity: 0.05; }
.pdg-line { fill: none; stroke: var(--demo-c2); stroke-width: 1.5; stroke-dasharray: 6 4; }
.pdg-mark circle, .pdg-head { fill: var(--demo-c2); stroke: var(--bg); stroke-width: 1.5; }
.pdg-shaft { fill: none; stroke: var(--demo-c2); stroke-width: 2; }
.pdg-marktext { fill: var(--demo-c2); font-size: var(--fig-tick-label); }
.pdg :deep(.pdg-table) { line-height: 1.22; }
</style>
