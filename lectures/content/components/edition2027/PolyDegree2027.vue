<!--
  PolyDegree (2027) — the least-squares polynomial of a chosen degree through
  the ten yearly means, its S, its χ² and the value it gives for the next year.

    <PolyDegree src="p10_yearly_means" :degree="1" class="fig-fill mt-sm" />
    <PolyDegree src="p10_yearly_means" :degree="1" :check="2014" leave-out class="fig-fill mt-sm" />

  Props
    src        the data file: { years, means }; from (2015), x0 (2015)
    degree     the degree shown first, 0 to 9
    sigmaI     σ_i in °C for the error bars and χ². Unset: the scatter of the
               ten years about their straight line, √(S ÷ (N − 2))
    forecast   the year the curve is read at (2025)
    check      a year of the file outside the fit (2014), in place of `forecast`:
               its measured value as an open dot, the curve's value there and
               the miss, data minus curve; the table then gives the fall of χ²
               with each added degree
    leaveOut   true: the button "one left out". The curve is fitted to nine of
               the ten years; the tenth, an open dot, is compared with it. A
               click on a point leaves that year out (2024 first). The table:
               its miss at each degree, and the typical miss, √(mean of the
               ten squared misses, each year left out once)
    yRange     the temperature axis ([4, 12] °C)
    syncId     a suffix for a second copy on one slide

  The ten yearly means with ± σ_i; the polynomial of degree d (d + 1
  parameters) with the smallest S, drawn to the forecast year and cut at the
  plot's edges; its value there as a dot with its number or, off the plot, an
  arrow at the edge with its number (with `check` the number stands at the
  top of the plot, clear of the points); the straight line (degree 1) dashed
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
  With check and leaveOut (p10.json polynomials), degree: fall of χ², 2014,
  its miss (measured 7.702) | 2024 left out: its miss, typical miss of the ten
    0: –, 8.03, −0.33 | +1.43, 0.79 · 1: 1.74, 7.45, +0.25 | +1.25, 0.82 ·
    2: 0.87, 8.10, −0.40 | +1.22, 0.87 · 3: 0.45, 7.35, +0.35 | +1.39, 1.30 ·
    4: 3.74, 11.09, −3.39 | −3.60, 1.32 · 5: 0.86, 14.53, −6.83 | −4.89, 2.46 ·
    6: 1.32, 5.27, +2.44 | +4.79, 1.64 · 7: 0.01, 3.01, +4.69 | +29.42, 11.35 ·
    8: 0.45, 47.37, −39.66 | +86.03, 38.73 · 9: 0.29, −116.09, +123.79
  With the prop sigma-i = 0.7236 (four digits) degree 0 prints χ² = 9.75.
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
import { useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { lineFit, mean, polyFit, yearsFrom } from 'slidev-addon-course/demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  from: { type: Number, default: 2015 },
  x0: { type: Number, default: 2015 },
  degree: { type: Number, default: 1 },
  sigmaI: { type: Number, default: null },
  forecast: { type: Number, default: 2025 },
  check: { type: Number, default: null },
  leaveOut: { type: Boolean, default: false },
  yRange: { type: Array, default: () => [4, 12] },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const sel = computed(() => yearsFrom(data.value, props.from, props.x0))
const ready = computed(() => !!sel.value)
const dMax = computed(() => (sel.value ? sel.value.x.length - 1 : 9))
const sigma = computed(() => props.sigmaI ?? lineFit(sel.value.x, sel.value.y).sigmaI)
const atYear = computed(() => props.check ?? props.forecast)
const xf = computed(() => atYear.value - props.x0)
const measured = computed(() => { const i = props.check == null ? -1 : data.value.years.indexOf(props.check); return i < 0 ? null : data.value.means[i] })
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
const state = useDemoSync(`PolyDegree${props.syncId}`, { d: d0, top: d0, mode: 'all', out: null })
const oneOut = computed(() => props.leaveOut && state.mode === 'one')
const dTop = computed(() => (oneOut.value ? dMax.value - 1 : dMax.value))       // nine points: degree 8 passes through each
const outIndex = computed(() => { const i = sel.value.years.indexOf(state.out); return i < 0 ? sel.value.years.length - 1 : i })
// each year left out in turn: [degree][year] → the curve through the others, its value there, the miss
const outFits = computed(() => {
  if (!sel.value || !props.leaveOut) return []
  const { x, y } = sel.value
  const out = []
  for (let k = 0; k < dMax.value; k++) {
    const each = x.map((v, i) => {
      const f = polyFit(x.filter((_, j) => j !== i), y.filter((_, j) => j !== i), k)
      const at = f.value(v)
      return { value: f.value, at, miss: y[i] - at }
    })
    out.push({ d: k, each, typical: Math.sqrt(mean(each.map((e) => e.miss ** 2))) })
  }
  return out
})
const d = computed({
  get: () => Math.min(state.d, dTop.value),
  set: (v) => { state.d = v; if (v > state.top) state.top = v },
})
const fit = computed(() => {
  const f = fits.value[d.value]
  if (!f || !oneOut.value) return f
  const e = outFits.value[d.value].each[outIndex.value]
  return { ...f, value: e.value, at: e.at }
})
// where the curve is compared: the year outside the fit
const xc = computed(() => (oneOut.value ? sel.value.x[outIndex.value] : xf.value))

const box = usePlotBox()
const ax = useAxis(() => {
  const x = sel.value.x
  const ticks = []
  const [first, last] = [Math.min(x[0], xf.value), Math.max(x[x.length - 1], xf.value)]
  for (let t = first; t <= last; t++) if ((t + props.x0) % 2 === atYear.value % 2) ticks.push(t)
  return {
    x: { min: first - 0.6, max: last + 0.6, ticks, step: 2, minor: 2, format: (t) => String(t + props.x0), label: 'year' },
    y: { min: props.yRange[0], max: props.yRange[1], step: 1, minor: 2, label: 'yearly mean (°C)' },
  }
}, box)
const inY = (v) => v >= props.yRange[0] && v <= props.yRange[1]
function pathOfFit(f) {
  const A = ax.value
  const x = sel.value.x
  const x1 = Math.min(x[0] - 0.5, xf.value - 0.3)
  const x2 = Math.max(x[x.length - 1] + 0.3, xf.value + 0.3)
  let out = ''
  for (let i = 0; i <= 400; i++) {
    const x = x1 + ((x2 - x1) * i) / 400
    const y = Math.max(A.box.t - 600, Math.min(A.box.b + 600, A.y(f.value(x))))
    out += `${i ? 'L' : 'M'}${A.x(x).toFixed(1)} ${y.toFixed(1)}`
  }
  return out
}
const legendX = computed(() => ax.value.box.l + (props.check == null ? 12 : 0.42 * ax.value.box.w))   // clear of the arrow at the left
const curve = computed(() => (ax.value.ready && fit.value ? pathOfFit(fit.value) : ''))
const line = computed(() => (ax.value.ready && fits.value[1] ? pathOfFit(oneOut.value ? outFits.value[1].each[outIndex.value] : fits.value[1]) : ''))
const pts = computed(() => sel.value.x.map((x, i) => ({ out: oneOut.value && i === outIndex.value, x: ax.value.x(x), y: ax.value.y(sel.value.y[i]), lo: ax.value.y(sel.value.y[i] - sigma.value), hi: ax.value.y(sel.value.y[i] + sigma.value) })))
const future = computed(() => {
  if (xf.value < sel.value.x[0]) return { x: ax.value.box.l, w: ax.value.x(sel.value.x[0] - 0.5) - ax.value.box.l }
  const x = ax.value.x(sel.value.x[sel.value.x.length - 1] + 0.5); return { x, w: ax.value.box.r - x }
})
const open = computed(() => (measured.value == null || oneOut.value ? null : { x: ax.value.x(xf.value), y: ax.value.y(measured.value) }))
const mark = computed(() => {
  const A = ax.value
  const v = fit.value.at
  const x = A.x(xc.value)
  const text = `${fmt(v, { digits: 2 })} °C`
  // compared with a measured year: the number stands at the top of the plot, over the
  // middle years, where neither the points nor the curves come; beside an arrow that is there
  const mid = A.box.l + A.box.w / 2
  const top = { mid: true, tx: v > props.yRange[1] && Math.abs(x - mid) < 110 ? mid + (x > mid ? -115 : 115) : mid, ty: A.box.t + 20 }
  if (inY(v)) {
    const y = A.y(v)
    if (props.check != null) return { off: false, x, y, ...top, text }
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
    ...(props.check != null ? top : {}),
  }
})

const rows = computed(() => fits.value.map((f) => ({
  d: f.d,
  shown: f.d <= Math.max(state.top, d.value),
  S: fmt(f.S, { digits: 2 }),
  chi2: fmt(f.chi2, { digits: 2 }),
  fall: f.d ? fmt(fits.value[f.d - 1].chi2 - f.chi2, { digits: 2 }) : '–',
  miss: measured.value == null ? '' : fmt(measured.value - f.at, { digits: 2, sign: true }),
  at: fmt(f.at, { digits: 2 }),
  far: !inY(f.at),
})))
const outRows = computed(() => outFits.value.map((f) => ({
  d: f.d,
  shown: f.d <= Math.max(state.top, d.value),
  miss: fmt(f.each[outIndex.value].miss, { digits: 2, sign: true }),
  typical: fmt(f.typical, { digits: 2 }),
})))
function pickYear(p) {
  if (!oneOut.value) return
  let i = 0
  pts.value.forEach((q, k) => { if (Math.abs(q.x - p.x) < Math.abs(pts.value[i].x - p.x)) i = k })
  state.out = sel.value.years[i]
}
const readout = computed(() => (fit.value && props.check == null && !oneOut.value ? [
  { wide: `*χ*² with *σ*_i = ${fmt(sigma.value, { digits: 3 })} °C`, tone: 'dim' },
] : []))
const buttons = computed(() => [{ id: 1, label: 'degree 1' }, { id: dTop.value, label: `degree ${dTop.value}` }])
const modes = [{ id: 'all', label: 'all ten years' }, { id: 'one', label: 'one left out' }]
const instruction = computed(() => (!props.leaveOut ? `Press degree 1, then degree ${dMax.value}. Read ${atYear.value} in the table.` : oneOut.value ? 'Change the degree. Click a point: that year is left out.' : `Open dot: ${atYear.value}, measured. Press degree ${dMax.value}, then one left out.`))
const label = computed(() => {
  if (!fit.value) return ''
  if (oneOut.value) return `nine yearly means and the polynomial of degree ${d.value} fitted to them; ${sel.value.years[outIndex.value]}, left out: ${fmt(fit.value.at, { digits: 2 })} degrees on the curve`
  return `the ten yearly means and the polynomial of degree ${d.value}: S ${fmt(fit.value.S, { digits: 2 })}, chi-square ${fmt(fit.value.chi2, { digits: 2 })}, ${fmt(fit.value.at, { digits: 2 })} degrees in ${atYear.value}`
})
</script>

<template>
  <DemoFrame class="pdg" :ready="ready" :side="check == null ? '17.5rem' : '18.5rem'" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :interactive="oneOut" :label="label" @press="pickYear">
        <template v-if="ax.ready && fit">
          <rect v-if="!oneOut" class="pdg-future" :x="future.x" :y="ax.box.t" :width="future.w" :height="ax.box.h" />
          <g :clip-path="`url(#${id})`">
            <path v-if="d !== 1" class="pdg-line" :d="line" />
            <path class="dm-line" :d="curve" />
            <path v-for="(p, i) in pts" :key="'e' + i" class="dm-bar" :d="`M${p.x} ${p.lo}V${p.hi}M${p.x - 3.75} ${p.lo}h7.5M${p.x - 3.75} ${p.hi}h7.5`" />
            <circle v-for="(p, i) in pts" :key="'p' + i" :class="p.out ? 'dm-point-hollow' : 'dm-point'" :cx="p.x" :cy="p.y" r="4.5" />
            <circle v-if="open" class="dm-point-hollow" :cx="open.x" :cy="open.y" r="4.5" />
          </g>
          <g class="pdg-mark">
            <template v-if="mark.off">
              <path class="pdg-shaft" :d="mark.shaft" />
              <path class="pdg-head" :d="mark.head" />
            </template>
            <circle v-else :cx="mark.x" :cy="mark.y" r="6" />
            <text class="pdg-marktext dm-halo" :x="mark.tx" :y="mark.ty" :text-anchor="mark.mid ? 'middle' : 'end'">{{ oneOut ? sel.years[outIndex] : atYear }}{{ mark.mid ? ' on the curve' : '' }}: {{ mark.text }}</text>
          </g>
          <g v-if="d !== 1">
            <path class="pdg-line" :d="`M${legendX} ${ax.box.b - 38}h28`" />
            <text class="dm-text dm-halo" :x="legendX + 36" :y="ax.box.b - 38" dy="0.33em">degree 1</text>
            <path class="dm-line" :d="`M${legendX} ${ax.box.b - 16}h28`" />
            <text class="dm-text dm-halo" :x="legendX + 36" :y="ax.box.b - 16" dy="0.33em">degree {{ d }}</text>
          </g>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons v-if="leaveOut" :buttons="modes" :active="state.mode" @press="(m) => (state.mode = m)" />
      <DemoSlider v-model="d" label="degree" :min="0" :max="dTop" :step="1" :text="`${d}: ${d + 1} parameter${d ? 's' : ''}`" />
      <DemoButtons :buttons="buttons" :active="d" reset @press="(v) => (d = v)" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout">
        <table v-if="oneOut" class="demo-table pdg-table">
          <thead>
            <tr><th>degree</th><th>miss of {{ sel.years[outIndex] }} (°C)</th><th>typical (°C)</th></tr>
          </thead>
          <tbody>
            <tr v-for="r in outRows" :key="r.d" class="demo-tr-click" :class="{ on: r.d === d }" @mousedown.prevent @pointerdown.stop @click="d = r.d">
              <td>{{ r.d }}</td><td>{{ r.shown ? r.miss : '' }}</td><td>{{ r.shown ? r.typical : '' }}</td>
            </tr>
          </tbody>
        </table>
        <table v-else-if="check != null" class="demo-table pdg-table">
          <thead>
            <tr><th>degree</th><th><DemoSym text="*χ*²" /></th><th>fall</th><th>{{ check }} (°C)</th><th>miss</th></tr>
          </thead>
          <tbody>
            <tr v-for="r in rows" :key="r.d" class="demo-tr-click" :class="{ on: r.d === d }" @mousedown.prevent @pointerdown.stop @click="d = r.d">
              <td>{{ r.d }}</td><td>{{ r.shown ? r.chi2 : '' }}</td><td>{{ r.shown ? r.fall : '' }}</td><td>{{ r.shown ? r.at : '' }}</td><td>{{ r.shown ? r.miss : '' }}</td>
            </tr>
          </tbody>
        </table>
        <table v-else class="demo-table pdg-table">
          <thead>
            <tr><th>degree</th><th><DemoSym text="*S* (°C²)" /></th><th><DemoSym text="*χ*²" /></th><th>{{ atYear }} (°C)</th></tr>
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
