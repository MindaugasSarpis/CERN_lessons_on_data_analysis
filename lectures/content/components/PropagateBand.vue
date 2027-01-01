<!--
  PropagateBand — the ± of a calculated number by a nudge: the band x ± σ of
  the input carried through a curve to the band of the output.

    <PropagateBand src="p9_rutherford" field="rate" fn="1 / x" :x-min="0.1" :x-max="1.0"
                   x-label="rate (per s)" y-label="mean interval (s)" class="fig-fill mt-sm" />

  Props
    src, field    the data file and the key in it that holds { value, sigma }
    x, sigma      override the file's value and ±
    fn            the curve, one of the names in FUNCTIONS below ("1 / x"); no text is evaluated
    xMin, xMax    the inputs the curve is drawn for
    xLo, xHi      the slider of x (0.2 to 0.9); sigmaMin, sigmaMax the slider of σ (0.001 to 0.1)
    sigmaStops    the σ printed under its slider (the file's, half the largest, the largest)
    window        the half-width of the right plot in σ (2.6)
    guess         the output's band and its two ticks stay hidden until the nudges
                  are pressed, so the room can guess the ± first (off: shown at once)
    markLabel     a short label at the point on the left plot ("1910"); it is not wrapped, so keep it to a few characters
    xLabel, yLabel   "quantity (unit)": the names and units of the readout come from them
    instruction, syncId

  Left: the whole curve with the point. Right: the same curve close to the
  point, x ± `window` σ, cut at xMin on the left (so the window never crosses
  the pole of 1 ÷ x); the band of the input in the second colour, the band of the
  output in the third, the tangent in --dim, the nudge end points hollow.
  "nudge +σ" and "nudge −σ" mark their end point and print its row; they stay
  on while the sliders move.

  The outputs are printed to four decimals and each change is the difference
  of the printed rows, so a subtraction of the table's own numbers gives the
  change it prints. The result is the output ± half the distance between the
  two nudged outputs.

  Numbers checked (data2027/p9_rutherford.json, rate 0.5162 ± 0.0051 per s;
  p9.json slide20.nudge_4digit, nudge_rounded_rows, nudge_sigma_005, nudge_rate_02, rg.interval)
    opening: 1.9372 s · +σ: 0.5213 → 1.9183 s, −0.0189 · −σ: 0.5111 → 1.9566 s, +0.0194
      result 1.937 ± 0.019 s
    σ = 0.05: 0.5662 → 1.7662 s, −0.1710 · 0.4662 → 2.1450 s, +0.2078
    rate 0.2, σ = 0.0051: 0.2051 → 4.8757 s, −0.1243 · 0.1949 → 5.1308 s, +0.1308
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
import { fmt, pm, round } from 'slidev-addon-course/demo/fmt.js'

// The curves a slide can name: the function, its slope, and how it is written with the input's name.
const FUNCTIONS = {
  '1 / x': { f: (x) => 1 / x, slope: (x) => -1 / (x * x), text: (name) => `1 ÷ ${name}` },
  'x * x': { f: (x) => x * x, slope: (x) => 2 * x, text: (name) => `${name}²` },
  'sqrt(x)': { f: (x) => Math.sqrt(x), slope: (x) => 0.5 / Math.sqrt(x), text: (name) => `√${name}` },
}

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, default: 'rate' },
  x: { type: Number, default: null },
  sigma: { type: Number, default: null },
  fn: { type: String, default: '1 / x' },
  xMin: { type: Number, default: 0.1 },
  xMax: { type: Number, default: 1 },
  xLo: { type: Number, default: 0.2 },
  xHi: { type: Number, default: 0.9 },
  sigmaMin: { type: Number, default: 0.001 },
  sigmaMax: { type: Number, default: 0.1 },
  sigmaStops: { type: Array, default: null },
  window: { type: Number, default: 2.6 },
  guess: { type: Boolean, default: false },
  markLabel: { type: String, default: '' },
  xLabel: { type: String, default: 'x' },
  yLabel: { type: String, default: 'y' },
  instruction: { type: String, default: 'Nudge the input by its ±; read the change of the output.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const given = computed(() => data.value?.[props.field] ?? null)
const ready = computed(() => !!given.value && !!FUNCTIONS[props.fn])
const curve = computed(() => FUNCTIONS[props.fn] ?? FUNCTIONS['1 / x'])
const x0 = computed(() => props.x ?? given.value?.value ?? props.xLo)
const s0 = computed(() => props.sigma ?? given.value?.sigma ?? props.sigmaMin)

const parts = (label) => {
  const m = /^(.*?)\s*\(([^)]*)\)\s*$/.exec(label)
  return m ? { name: m[1], unit: m[2] } : { name: label, unit: '' }
}
const xp = computed(() => parts(props.xLabel))
const yp = computed(() => parts(props.yLabel))

const state = useDemoSync(`PropagateBand${props.syncId}`, { x: props.x, sigma: props.sigma, plus: false, minus: false })
const STEP = 0.0001
const clean = (v) => Number(v.toPrecision(12))
const x = computed({ get: () => state.x ?? x0.value, set: (v) => { state.x = clean(v) } })
const sigma = computed({ get: () => state.sigma ?? s0.value, set: (v) => { state.sigma = clean(v) } })
const f = (v) => curve.value.f(v)

// the rows as printed: four decimals; a change is the difference of two printed rows
const D = 4
const y0 = computed(() => f(x.value))
const yPlus = computed(() => f(x.value + sigma.value))
const yMinus = computed(() => f(x.value - sigma.value))
const dPlus = computed(() => round(yPlus.value, D) - round(y0.value, D))
const dMinus = computed(() => round(yMinus.value, D) - round(y0.value, D))
const half = computed(() => Math.abs(yMinus.value - yPlus.value) / 2)
// guess: the output's band once both nudges are pressed, each tick with its own nudge
const showOut = computed(() => !props.guess || (state.plus && state.minus))
const showPlus = computed(() => !props.guess || state.plus)
const showMinus = computed(() => !props.guess || state.minus)

// ---- the whole curve
const boxA = usePlotBox()
const yAll = computed(() => {
  let lo = Infinity
  let hi = -Infinity
  for (let i = 0; i <= 60; i++) {
    const v = f(props.xMin + ((props.xMax - props.xMin) * i) / 60)
    if (Number.isFinite(v)) { lo = Math.min(lo, v); hi = Math.max(hi, v) }
  }
  return { lo: lo >= 0 ? 0 : lo * 1.05, hi: hi * 1.05 }
})
const axA = useAxis(() => ({
  x: { min: props.xMin, max: props.xMax, step: niceStep(props.xMax - props.xMin, 4), minor: 2, label: props.xLabel },
  y: { min: yAll.value.lo, max: yAll.value.hi, step: niceStep(yAll.value.hi - yAll.value.lo, 5), minor: 2, label: props.yLabel },
}), boxA)
const pathA = computed(() => pathOf(axA.value, f, props.xMin, props.xMax, 200))

// ---- close to the point: x ± window σ, cut at xMin on the left
const boxB = usePlotBox()
const win = computed(() => {
  const a = Math.max(props.xMin, x.value - props.window * sigma.value)
  const b = x.value + props.window * sigma.value
  const ya = f(a)
  const yb = f(b)
  return { a, b, lo: Math.min(ya, yb), hi: Math.max(ya, yb) }
})
const axB = useAxis(() => ({
  x: { min: win.value.a, max: win.value.b, ticks: [x.value - sigma.value, x.value, x.value + sigma.value], format: (v) => fmt(v, { digits: D }), label: props.xLabel },
  y: { min: win.value.lo, max: win.value.hi, ticks: [showPlus.value ? yPlus.value : null, y0.value, showMinus.value ? yMinus.value : null].filter((v) => v !== null), format: (v) => fmt(v, { digits: D }), label: props.yLabel },
  margin: { l: 78 },
}), boxB)
const pathB = computed(() => pathOf(axB.value, f, win.value.a, win.value.b, 160))

// the marks of one plot: bands, guides, tangent, points
function marks(A, lo, xa) {
  const px = A.x(x.value)
  const py = A.y(y0.value)
  const xl = A.x(x.value - sigma.value)
  const xr = A.x(x.value + sigma.value)
  const yl = A.y(yMinus.value)
  const yr = A.y(yPlus.value)
  const base = A.y(lo)
  const left = A.x(xa)
  // the input's band under the curve, the output's band left of it
  let input = `M${xl.toFixed(1)} ${base.toFixed(1)}`
  let output = `M${left.toFixed(1)} ${yl.toFixed(1)}`
  for (let i = 0; i <= 24; i++) {
    const v = x.value - sigma.value + (2 * sigma.value * i) / 24
    input += `L${A.x(v).toFixed(1)} ${A.y(f(v)).toFixed(1)}`
    output += `L${A.x(v).toFixed(1)} ${A.y(f(v)).toFixed(1)}`
  }
  input += `L${xr.toFixed(1)} ${base.toFixed(1)}Z`
  output += `L${left.toFixed(1)} ${yr.toFixed(1)}Z`
  const k = curve.value.slope(x.value)
  const t = (v) => A.y(y0.value + k * (v - x.value))
  return {
    px, py, xl, xr, yl, yr, base, left, input, output,
    guide: `M${px.toFixed(1)} ${base.toFixed(1)}V${py.toFixed(1)}H${left.toFixed(1)}`,
    plus: `M${xr.toFixed(1)} ${base.toFixed(1)}V${yr.toFixed(1)}H${left.toFixed(1)}`,
    minus: `M${xl.toFixed(1)} ${base.toFixed(1)}V${yl.toFixed(1)}H${left.toFixed(1)}`,
    tangent: { x1: A.x(xa), y1: t(xa), x2: A.box.r, y2: t(A.xInv(A.box.r)) },
  }
}
const mA = computed(() => marks(axA.value, yAll.value.lo, props.xMin))
const mB = computed(() => marks(axB.value, win.value.lo, win.value.a))

const stops = computed(() => [props.xLo, x0.value, props.xHi])
const sStops = computed(() => props.sigmaStops ?? [s0.value, props.sigmaMax / 2, props.sigmaMax])
const buttons = [{ id: 'plus', label: 'nudge +*σ*' }, { id: 'minus', label: 'nudge −*σ*' }]
const active = computed(() => [state.plus ? 'plus' : null, state.minus ? 'minus' : null].filter(Boolean))
function press(id) { state[id] = !state[id] }

const table = computed(() => {
  const rows = [{ id: 'x', x: fmt(x.value, { digits: D }), y: fmt(y0.value, { digits: D }), d: '' }]
  if (state.plus) rows.push({ id: 'plus', x: fmt(x.value + sigma.value, { digits: D }), y: fmt(yPlus.value, { digits: D }), d: fmt(dPlus.value, { digits: D, sign: true }) })
  if (state.minus) rows.push({ id: 'minus', x: fmt(x.value - sigma.value, { digits: D }), y: fmt(yMinus.value, { digits: D }), d: fmt(dMinus.value, { digits: D, sign: true }) })
  return rows
})
const top = computed(() => [{ label: `${xp.value.name} ± *σ*`, value: `${fmt(x.value, { digits: D })} ± ${fmt(sigma.value, { digits: D })}`, unit: xp.value.unit }])
const result = computed(() => (state.plus && state.minus ? [{ label: yp.value.name, value: pm(y0.value, half.value), unit: yp.value.unit, tone: 'out' }] : []))
const label = computed(() => (ready.value ? `${yp.value.name} against ${xp.value.name}: ${fmt(x.value, { digits: D })} plus or minus ${fmt(sigma.value, { digits: D })} gives ${fmt(y0.value, { digits: D })}` : ''))
</script>

<template>
  <DemoFrame class="ppb" :ready="ready" cols="1fr 1.25fr" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="boxA" :label="label">
        <g v-if="axA.ready" :clip-path="`url(#${id})`">
          <path class="ppb-in" :d="mA.input" />
          <path v-if="showOut" class="ppb-out" :d="mA.output" />
          <path class="dm-ref" :d="mA.guide" />
          <path class="dm-line" :d="pathA" />
          <circle class="dm-dot-fg" :cx="mA.px" :cy="mA.py" r="4.5" />
          <text v-if="markLabel" class="dm-text dm-halo" :x="mA.px + 10" :y="mA.py - 12">{{ markLabel }}</text>
          <text class="dm-text dm-halo" :x="axA.box.r - 10" :y="axA.box.t + 18" text-anchor="end">{{ yp.name }} = {{ curve.text(xp.name) }}</text>
        </g>
        <DemoAxes :axis="axA" :clip="id" />
      </DemoPlot>
      <DemoPlot v-slot="{ id }" :box="boxB" :label="`the same curve from ${fmt(win.a, { digits: D })} to ${fmt(win.b, { digits: D })}`">
        <g v-if="axB.ready" :clip-path="`url(#${id})`">
          <path class="ppb-in" :d="mB.input" />
          <path v-if="showOut" class="ppb-out" :d="mB.output" />
          <line class="ppb-tangent" :x1="mB.tangent.x1" :y1="mB.tangent.y1" :x2="mB.tangent.x2" :y2="mB.tangent.y2" />
          <path class="dm-ref" :d="mB.guide" />
          <path v-if="state.plus" class="ppb-guide" :d="mB.plus" />
          <path v-if="state.minus" class="ppb-guide" :d="mB.minus" />
          <path class="dm-line" :d="pathB" />
          <circle v-if="state.plus" class="dm-point-hollow" :cx="mB.xr" :cy="mB.yr" r="4.5" />
          <circle v-if="state.minus" class="dm-point-hollow" :cx="mB.xl" :cy="mB.yl" r="4.5" />
          <circle class="dm-dot-fg" :cx="mB.px" :cy="mB.py" r="4.5" />
          <text class="dm-text dm-halo" :x="axB.box.r - 10" :y="axB.box.t + 18" text-anchor="end">close to the {{ xp.name }}</text>
        </g>
        <DemoAxes :axis="axB" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="x" :label="xp.name" :min="xLo" :max="xHi" :step="STEP" :format="{ digits: D }" :unit="xp.unit" :stops="stops" :stop-format="{ digits: D, trim: 1 }" />
      <DemoSlider v-model="sigma" label="its ±, *σ*" :min="sigmaMin" :max="sigmaMax" :step="STEP" :format="{ digits: D }" :unit="xp.unit" :stops="sStops" :stop-format="{ digits: D, trim: 1 }" />
      <DemoButtons :buttons="buttons" :active="active" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="top">
        <table class="demo-table">
          <thead>
            <tr><th>{{ xp.name }}</th><th>{{ yp.name }} ({{ yp.unit }})</th><th>change</th></tr>
          </thead>
          <tbody>
            <tr v-for="r in table" :key="r.id"><td>{{ r.x }}</td><td>{{ r.y }}</td><td>{{ r.d }}</td></tr>
          </tbody>
        </table>
      </DemoReadout>
      <DemoReadout v-if="result.length" :rows="result" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.ppb-in { fill: var(--demo-c2); opacity: 0.38; }
.ppb-out { fill: var(--demo-c3); opacity: 0.38; }
.ppb-tangent { stroke: var(--dim); stroke-width: 1.4; }
.ppb-guide { fill: none; stroke: var(--fg-2); stroke-width: 1; }
.ppb :deep(.demo-tone-out) { color: var(--demo-c3); }
</style>
