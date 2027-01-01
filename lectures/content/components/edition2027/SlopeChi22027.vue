<!--
  SlopeChi2 (2027) — χ² around its lowest value, for one parameter: the slope
  of the line (the constant term follows), or the mean of a flat line. One
  standard error of the parameter away from the best value, χ² has risen by 1.

    <SlopeChi2 src="p10_yearly_means" param="mean" class="fig-fill mt-sm" />
    <SlopeChi2 src="p10_yearly_means" :x0="2015" class="fig-fill mt-sm" />

  Props
    src       the data file: { years, means }; from (2015), x0 (2015)
    param     "slope" (default) or "mean"
    sigmaI    σ_i, the error bar of one year, in °C. Unset: from the data, the
              scatter about the fitted model: √(S ÷ (N − 2)) about the line,
              √(S ÷ (N − 1)) about the mean
    value     the parameter shown first (null: the best value); slope in °C per decade
    range     the parameter's range (slope: −1.5 to 3.5 °C per decade; mean: 7.2 to 8.9 °C)
    syncId    a suffix for a second copy on one slide

  Left: the ten yearly means with ± σ_i, the line of the chosen value (slope
  mode: through the mean point, so the constant term follows the slope; the
  best line dashed), right: χ² against the parameter, a parabola, with the
  levels χ²_min and χ²_min + 1 (mean mode: + 4 as well, once "±2" is pressed).
  The readout writes χ² as its lowest value plus the distance from the best in
  standard errors, squared: 8.00 + 1.32² = 9.74.
  Drag on the right plot, or the slider. Buttons, slope mode: "best",
  "−1σ_a", "+1σ_a" (exact, so χ² − χ²_min reads 1.00), "no trend". Mean mode:
  "best", "±1", "±2" (a second press goes to the other side); each fills its
  row of the table: standard errors from the best, μ on both sides, χ².

  Numbers checked (data2027/p10_yearly_means.json, 2015–2024; brief P10, 1.3)
    mean mode: best 8.033 °C, σ_i = 0.753 °C (0.75297), one standard error
      0.238 °C (0.23811); χ² = 9.00 at 8.03; 10.00 at 7.79 and 8.27; 13.00 at
      7.56 and 8.51
    slope mode: σ_i = 0.724 °C (0.72362), â = +1.05 °C per decade, b̂ = 7.56 °C,
      χ²_min = 8.00, σ_a = 0.80 (0.79668); χ² = 9.00 at +0.26 and +1.85 (+0.256,
      +1.849); no trend: χ² = 9.74 (9.7449), 1.32 standard errors from the best
    with the prop sigma-i = 0.7236 (four digits) "no trend" prints 9.75: leave
      the prop unset for the numbers above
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
import { fmt, pm } from 'slidev-addon-course/demo/fmt.js'
import { lineFit, yearsFrom } from 'slidev-addon-course/demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  from: { type: Number, default: 2015 },
  x0: { type: Number, default: 2015 },
  param: { type: String, default: 'slope' },
  sigmaI: { type: Number, default: null },
  value: { type: Number, default: null },
  range: { type: Array, default: null },
  syncId: { type: String, default: '' },
})

const isMean = computed(() => props.param === 'mean')
const data = useData(() => props.src)
const sel = computed(() => yearsFrom(data.value, props.from, props.x0))
const ready = computed(() => !!sel.value)
const fit = computed(() => (sel.value ? lineFit(sel.value.x, sel.value.y) : null))
const sigma = computed(() => props.sigmaI ?? (isMean.value ? Math.sqrt(fit.value.Sflat / (fit.value.n - 1)) : fit.value.sigmaI))
// the parameter as shown (slope: °C per decade), its best value, one standard error, χ² at the best
const best = computed(() => (isMean.value ? fit.value.ybar : 10 * fit.value.a))
const se = computed(() => (isMean.value ? sigma.value / Math.sqrt(fit.value.n) : (10 * sigma.value) / Math.sqrt(fit.value.sxx)))
const chiMin = computed(() => (isMean.value ? fit.value.Sflat : fit.value.S) / sigma.value ** 2)
const chi = (p) => chiMin.value + ((p - best.value) / se.value) ** 2
const lo = computed(() => props.range?.[0] ?? (isMean.value ? 7.2 : -1.5))
const hi = computed(() => props.range?.[1] ?? (isMean.value ? 8.9 : 3.5))
const step = computed(() => (isMean.value ? 0.005 : 0.01))

const state = useDemoSync(`SlopeChi2${props.syncId}`, { v: props.value, rows: [false, false, false], side: 1 })
const clean = (v) => Number(v.toPrecision(12))
const v = computed({
  get: () => state.v ?? best.value,
  set: (x) => { state.v = clean(Math.min(hi.value, Math.max(lo.value, x))) },
})
const z = computed(() => (v.value - best.value) / se.value)
const intercept = computed(() => (isMean.value ? v.value : fit.value.ybar - (v.value / 10) * fit.value.xbar))

// ---- left -------------------------------------------------------------------------------------
const boxL = usePlotBox()
const boxR = usePlotBox()
const axL = useAxis(() => {
  const { x, y } = sel.value
  return {
    x: { min: x[0] - 0.6, max: x[x.length - 1] + 0.6, ticks: x.filter((t) => (t + props.x0) % 2 === 0), step: 2, minor: 2, format: (t) => String(t + props.x0), label: 'year' },
    y: { min: Math.floor(Math.min(...y) - sigma.value - 0.2), max: Math.ceil(Math.max(...y) + sigma.value + 0.2), step: 1, minor: 2, label: 'yearly mean (°C)' },
  }
}, boxL)
const pts = computed(() => sel.value.x.map((x, i) => ({ x: axL.value.x(x), y: axL.value.y(sel.value.y[i]), lo: axL.value.y(sel.value.y[i] - sigma.value), hi: axL.value.y(sel.value.y[i] + sigma.value) })))
function lineOf(a, b) {
  const A = axL.value
  const x1 = sel.value.x[0] - 0.6
  const x2 = sel.value.x[sel.value.x.length - 1] + 0.6
  return { x1: A.x(x1), y1: A.y(a * x1 + b), x2: A.x(x2), y2: A.y(a * x2 + b) }
}
const lineNow = computed(() => lineOf(isMean.value ? 0 : v.value / 10, intercept.value))
const lineBest = computed(() => (isMean.value ? lineOf(0, fit.value.ybar) : lineOf(fit.value.a, fit.value.b)))
const pivot = computed(() => ({ x: axL.value.x(fit.value.xbar), y: axL.value.y(fit.value.ybar) }))

// ---- right ------------------------------------------------------------------------------------
const yTop = computed(() => {
  const top = Math.max(chi(lo.value), chi(hi.value))
  const s = niceStep(top - chiMin.value, 5)
  return Math.ceil(top / s) * s
})
const yBot = computed(() => {
  const s = niceStep(yTop.value - chiMin.value, 5)
  return Math.floor((chiMin.value - 0.5 * s) / s) * s
})
const axR = useAxis(() => ({
  x: { min: lo.value, max: hi.value, step: isMean.value ? 0.5 : 1, minor: isMean.value ? 5 : 2, digits: isMean.value ? 1 : 0, label: isMean.value ? 'the mean *μ* (°C)' : 'slope *a* (°C per decade)' },
  y: { min: yBot.value, max: yTop.value, step: niceStep(yTop.value - yBot.value, 5), minor: 2, label: '*χ*²' },
}), boxR)
const curve = computed(() => (axR.value.ready ? pathOf(axR.value, chi, lo.value, hi.value, 160) : ''))
const levels = computed(() => {
  const A = axR.value
  const out = [{ k: 0, y: A.y(chiMin.value), text: fmt(chiMin.value, { digits: 2 }) }]
  const ks = isMean.value ? [1, 2].filter((k) => state.rows[k]) : [1]
  for (const k of ks) out.push({ k, y: A.y(chiMin.value + k * k), x1: A.x(best.value - k * se.value), x2: A.x(best.value + k * se.value), text: fmt(chiMin.value + k * k, { digits: 2 }) })
  return out
})
const dot = computed(() => ({ x: axR.value.x(v.value), y: axR.value.y(chi(v.value)) }))
const zeroX = computed(() => (!isMean.value && lo.value < 0 && hi.value > 0 ? axR.value.x(0) : null))

// ---- controls ---------------------------------------------------------------------------------
const snap = (x) => lo.value + Math.round((x - lo.value) / step.value) * step.value
function drag(p) { v.value = snap(axR.value.xInv(p.x)) }
function press(id) {
  if (id === 'best') { state.v = null; state.rows[0] = true; return }
  if (id === 'zero') { v.value = 0; return }
  if (id === 'minus') { v.value = best.value - se.value; return }
  if (id === 'plus') { v.value = best.value + se.value; return }
  const k = id === 'pm1' ? 1 : 2
  const at = Math.round(z.value * 1e6) / 1e6
  state.side = Math.abs(at) === k ? -Math.sign(at) : 1
  v.value = best.value + state.side * k * se.value
  state.rows[k] = true
}
const near = (a, b) => Math.abs(a - b) < 1e-9
const active = computed(() => {
  if (near(v.value, best.value)) return 'best'
  if (isMean.value) return near(Math.abs(z.value), 1) ? 'pm1' : near(Math.abs(z.value), 2) ? 'pm2' : null
  return near(z.value, -1) ? 'minus' : near(z.value, 1) ? 'plus' : near(v.value, 0) ? 'zero' : null
})
const buttons = computed(() => (isMean.value
  ? [{ id: 'best', label: 'best' }, { id: 'pm1', label: '±1' }, { id: 'pm2', label: '±2' }]
  : [{ id: 'best', label: 'best' }, { id: 'minus', label: '−1*σ*_a' }, { id: 'plus', label: '+1*σ*_a' }, { id: 'zero', label: 'no trend' }]))

const table = computed(() => [0, 1, 2].map((k) => ({
  k,
  on: state.rows[k],
  now: near(Math.abs(z.value), k),
  mu: k === 0 ? fmt(best.value, { digits: 2 }) : `${fmt(best.value + k * se.value, { digits: 2 })} (${fmt(best.value - k * se.value, { digits: 2 })})`,
  chi: fmt(chiMin.value + k * k, { digits: 2 }),
})))
// χ² as the slide's formula writes it: the lowest value plus the distance in standard errors, squared
// (the sum is taken from the two numbers as printed, so that it adds up off the buttons too)
const chiText = computed(() => {
  const [low, away] = [chiMin.value, Math.abs(z.value)].map((n) => Math.round(n * 100) / 100)
  return `${fmt(low, { digits: 2 })} + ${fmt(away, { digits: 2 })}² = ${fmt(low + away ** 2, { digits: 2 })}`
})
const readout = computed(() => {
  if (!fit.value) return []
  const sigmaRow = { wide: `*σ*_i = ${fmt(sigma.value, { digits: 3 })} °C`, tone: 'dim' }
  if (isMean.value) return [
    { label: 'the mean *μ* (°C)', value: fmt(v.value, { digits: 2 }), tone: 'accent' },
    { label: 'standard errors from the best', value: fmt(Math.abs(z.value), { digits: 2 }) },
    { wide: `*χ*² = ${chiText.value}` },
    sigmaRow,
  ]
  return [
    { label: 'slope *a* (°C per decade)', value: fmt(v.value, { digits: 2, sign: true }), tone: 'accent' },
    { label: 'constant term *b* (°C)', value: fmt(intercept.value, { digits: 2 }) },
    { label: 'standard errors from the best', value: fmt(Math.abs(z.value), { digits: 2 }) },
    { wide: `*χ*² = ${chiText.value}` },
    { wide: `*a*~ ± *σ*_a = ${pm(best.value, se.value, { sign: true })} °C per decade`, tone: 'dim' },
    sigmaRow,
  ]
})
</script>

<template>
  <DemoFrame class="sc2" :ready="ready" cols="1fr 1.1fr" :side="isMean ? '17rem' : '19.5rem'" :instruction="isMean ? 'Press best, ±1, ±2. Drag the dot on the curve.' : 'Press best, then −1σ and +1σ. Drag the dot on the curve.'">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="boxL" :label="isMean ? `the ten yearly means and the flat line at ${fmt(v, { digits: 2 })}` : `the ten yearly means and the line of slope ${fmt(v, { digits: 2 })} per decade through the mean point`">
        <g v-if="axL.ready" :clip-path="`url(#${id})`">
          <line class="sc2-best" :x1="lineBest.x1" :y1="lineBest.y1" :x2="lineBest.x2" :y2="lineBest.y2" />
          <line class="dm-line" :x1="lineNow.x1" :y1="lineNow.y1" :x2="lineNow.x2" :y2="lineNow.y2" />
          <path v-for="(p, i) in pts" :key="'e' + i" class="dm-bar" :d="`M${p.x} ${p.lo}V${p.hi}M${p.x - 3.75} ${p.lo}h7.5M${p.x - 3.75} ${p.hi}h7.5`" />
          <circle v-for="(p, i) in pts" :key="'p' + i" class="dm-point" :cx="p.x" :cy="p.y" r="4.5" />
          <path v-if="!isMean" class="sc2-pivot" :d="`M${pivot.x - 6} ${pivot.y}h12M${pivot.x} ${pivot.y - 6}v12`" />
        </g>
        <DemoAxes :axis="axL" :clip="id" />
      </DemoPlot>
      <DemoPlot v-slot="{ id }" :box="boxR" interactive :label="`chi-square against the ${isMean ? 'mean' : 'slope'}: ${fmt(chi(v), { digits: 2 })} at ${fmt(v, { digits: 2 })}`" @press="drag" @drag="drag">
        <g v-if="axR.ready" :clip-path="`url(#${id})`">
          <line v-if="zeroX != null" class="dm-ref" :x1="zeroX" :x2="zeroX" :y1="axR.box.t" :y2="axR.box.b" />
          <template v-for="l in levels" :key="l.k">
            <line class="dm-ref" :x1="axR.box.l" :x2="axR.box.r" :y1="l.y" :y2="l.y" />
            <line v-if="l.k" class="sc2-span" :x1="l.x1" :x2="l.x2" :y1="l.y" :y2="l.y" />
          </template>
          <path class="dm-line" :d="curve" />
          <text v-for="l in levels" :key="'t' + l.k" class="dm-text-dim dm-halo" :x="axR.box.r - 8" :y="l.y - 6" text-anchor="end">{{ l.text }}</text>
          <text v-if="zeroX != null" class="dm-text-dim dm-halo" :x="zeroX - 6" :y="axR.box.t + 18" text-anchor="end">no trend</text>
          <circle class="dm-dot-fg dm-grab" :cx="dot.x" :cy="dot.y" r="6" />
        </g>
        <DemoAxes :axis="axR" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider
        v-model="v"
        :label="isMean ? 'the mean *μ*' : 'slope *a*'"
        :min="lo"
        :max="hi"
        :step="step"
        :format="{ digits: 2, sign: !isMean }"
        :unit="isMean ? '°C' : '°C per decade'"
      />
      <DemoButtons :buttons="buttons" :active="active" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout">
        <table v-if="isMean" class="demo-table">
          <thead>
            <tr><th>standard errors</th><th><DemoSym text="*μ* (°C)" /></th><th><DemoSym text="*χ*²" /></th></tr>
          </thead>
          <tbody>
            <tr v-for="r in table" :key="r.k" :class="{ on: r.on && r.now }">
              <td>{{ r.k }}</td><td>{{ r.on ? r.mu : '' }}</td><td>{{ r.on ? r.chi : '' }}</td>
            </tr>
          </tbody>
        </table>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.sc2-best { stroke: var(--demo-c2); stroke-width: 1.5; stroke-dasharray: 6 4; fill: none; }
.sc2-span { stroke: var(--demo-c2); stroke-width: 2.4; stroke-linecap: round; }
.sc2-pivot { stroke: var(--demo-c2); stroke-width: 1.6; fill: none; }
</style>
