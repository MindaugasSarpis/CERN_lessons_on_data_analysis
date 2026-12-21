<!--
  LineDescent (2027) — the walk of DescentValley seen on the data: the ten
  yearly means and the line a·x + b of each step of gradient descent (left),
  and S, the sum of squared misses, against the step number (right).

    <LineDescent src="p10_yearly_means" :steps="0" :bars="false" s-axis="linear" class="fig-fill mt-sm" />
    <LineDescent src="p10_yearly_means" mode="one" s-axis="log" class="fig-fill mt-sm" />

  Props
    src       the data file: { years, means }; from, x0 (both 2015)
    steps     the steps shown first (0 to 500; to 5000 with one year per step)
    bars      false: no error bars (the deck draws none before it has σ_i);
              true: ± σ_i on each point (sigmaI, or the scatter about the best line)
    sAxis     "linear": S from 4.0 to 5.2 °C² (sRange); "log": S − S_min from 10⁻⁶ to 10²
    mode      "all" (every step uses all ten years) or "one" (step k uses only
              the year from + (k − 1) mod 10: stochastic gradient descent in a
              fixed order, no random numbers)
    eta       the step size (null: 0.003 with all ten years, 0.001 with one)
    start     [a (°C per year), b]: (0, 8)
    unit      "per-year" (default) or "per-decade": how the slope is printed
    best      true: the best line drawn dashed
    syncId    a suffix for a second copy on one slide

  Left: the line of the step shown (thick), the lines of steps 0 to 9 and of
  20, 50, 100, 200, 500, 1000, 2000 before it (thin), the best line dashed;
  with one year per step the point of that year is ringed. Right: the whole
  curve of S thin, the part walked thick, a dot at the step shown, S_min
  dashed. Controls: η (the track turns --warn beyond the largest step size
  that settles, with all ten years), the steps 0, 1, 2, 3, 10, 100, 500
  (and 5000) or "play", what each step uses, reset.

  Numbers checked (data2027/p10_yearly_means.json, 2015–2024, x = year − 2015;
  brief P10, 1.3):
    all ten years, η = 0.003, from (0, 8): S = 5.1133; step 1 a = 0.0609,
      b = 8.0020, S = 4.9436; step 2 a = 0.0171; step 3 a = 0.0521; step 10
      (0.0432, 7.9350); step 100 (0.0923, 7.6399) S = 4.2079; step 500
      (0.1052, 7.5591) S = 4.1890 = S_min; a within 0.0005 of 0.1052 from step 291
    η = 0.004: the steps grow, S − S_min passes 100 at step 10
    one year per step, η = 0.001: step 500 (0.0653, 7.8881) S = 4.5433; step
      5000 (0.1152, 7.5525) S = 4.2118; S swings between 4.190 and 4.270
      within the last pass of ten years
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from '../demo/DemoFrame.vue'
import DemoPlot from '../demo/DemoPlot.vue'
import DemoAxes from '../demo/DemoAxes.vue'
import DemoSlider from '../demo/DemoSlider.vue'
import DemoButtons from '../demo/DemoButtons.vue'
import DemoReadout from '../demo/DemoReadout.vue'
import { useData } from '../demo/useData.js'
import { useDemoSync } from '../demo/useDemoSync.js'
import { usePlay } from '../demo/usePlay.js'
import { useAxis, usePlotBox } from '../demo/useAxis.js'
import { fmt } from '../demo/fmt.js'
import { descend, descendOne, lineFit, steepness, yearsFrom } from '../demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  from: { type: Number, default: 2015 },
  x0: { type: Number, default: 2015 },
  steps: { type: Number, default: 0 },
  bars: { type: Boolean, default: false },
  sAxis: { type: String, default: 'linear' },
  sRange: { type: Array, default: () => [4, 5.2] },
  mode: { type: String, default: 'all' },
  eta: { type: Number, default: null },
  start: { type: Array, default: () => [0, 8] },
  sigmaI: { type: Number, default: null },
  unit: { type: String, default: 'per-year' },
  best: { type: Boolean, default: true },
  syncId: { type: String, default: '' },
})

const MODES = {
  all: { label: 'all ten years', max: 500, eta: 0.003, steps: [0, 1, 2, 3, 10, 100, 500] },
  one: { label: 'one year', max: 5000, eta: 0.001, steps: [0, 1, 2, 3, 10, 100, 500, 5000] },
}
const TRAIL = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 20, 50, 100, 200, 500, 1000, 2000]
const data = useData(() => props.src)
const sel = computed(() => yearsFrom(data.value, props.from, props.x0))
const ready = computed(() => !!sel.value)
const fit = computed(() => (sel.value ? lineFit(sel.value.x, sel.value.y) : null))
const sigma = computed(() => props.sigmaI ?? fit.value?.sigmaI ?? 0)
const k = computed(() => (props.unit === 'per-decade' ? 10 : 1))
const perWord = computed(() => (props.unit === 'per-decade' ? '°C per decade' : '°C per year'))
const etaMax = computed(() => (sel.value ? 2 / steepness(sel.value.x).across : 1))

const mode0 = MODES[props.mode] ? props.mode : 'all'
const state = useDemoSync(`LineDescent${props.syncId}`, {
  mode: mode0,
  eta: props.eta ?? MODES[mode0].eta,
  n: Math.max(0, Math.min(MODES[mode0].max, Math.round(props.steps))),
})
const M = computed(() => MODES[state.mode])
const rows = computed(() => {
  if (!sel.value) return []
  const run = state.mode === 'one' ? descendOne : descend
  return run(sel.value.x, sel.value.y, props.start[0], props.start[1], state.eta, M.value.max)
})
const cur = computed(() => rows.value[Math.min(state.n, rows.value.length - 1)] ?? [0, 0, 0])
const offAt = computed(() => rows.value.findIndex((r) => !(r[2] - fit.value.S <= 100)))
const flown = computed(() => offAt.value >= 0 && offAt.value <= state.n)

// ---- left: the points and the lines ------------------------------------------------------------
const boxL = usePlotBox()
const boxR = usePlotBox()
const yRange = computed(() => {
  const pad = props.bars ? sigma.value : 0
  const lo = Math.min(...sel.value.y) - pad
  const hi = Math.max(...sel.value.y) + pad
  return [Math.floor(lo - 0.3), Math.ceil(hi + 0.3)]
})
const axL = useAxis(() => {
  const x = sel.value.x
  return {
    x: { min: x[0] - 0.6, max: x[x.length - 1] + 0.6, ticks: x.filter((v) => (v + props.x0) % 2 === 0), minor: 2, step: 2, format: (v) => String(v + props.x0), label: 'year' },
    y: { min: yRange.value[0], max: yRange.value[1], step: 1, minor: 2, label: 'yearly mean (°C)' },
  }
}, boxL)
function lineOf(a, b) {
  const A = axL.value
  const x1 = sel.value.x[0] - 0.6
  const x2 = sel.value.x[sel.value.x.length - 1] + 0.6
  const lim = (v) => Math.max(-1e4, Math.min(1e4, v))
  return { x1: A.x(x1), y1: lim(A.y(a * x1 + b)), x2: A.x(x2), y2: lim(A.y(a * x2 + b)) }
}
const pts = computed(() => sel.value.x.map((x, i) => ({ x: axL.value.x(x), y: axL.value.y(sel.value.y[i]), lo: axL.value.y(sel.value.y[i] - sigma.value), hi: axL.value.y(sel.value.y[i] + sigma.value) })))
const trail = computed(() => TRAIL.filter((i) => i < state.n && i < rows.value.length).map((i) => ({ i, ...lineOf(rows.value[i][0], rows.value[i][1]) })))
const lineNow = computed(() => lineOf(cur.value[0], cur.value[1]))
const lineBest = computed(() => lineOf(fit.value.a, fit.value.b))
const ringed = computed(() => (state.mode === 'one' && state.n > 0 ? pts.value[(state.n - 1) % pts.value.length] : null))

// ---- right: S against the step -------------------------------------------------------------------
const isLog = computed(() => props.sAxis === 'log')
const axR = useAxis(() => ({
  x: { min: 0, max: M.value.max, step: M.value.max / 5, minor: 2, label: 'step' },
  y: isLog.value
    ? { min: 1e-6, max: 100, log: true, every: 2, label: '*S* − *S*_{min} (°C²)' }
    : { min: props.sRange[0], max: props.sRange[1], step: 0.2, minor: 2, digits: 1, label: '*S* (°C²)' },
  margin: { r: 18 },
}), boxR)
const sValue = (r) => (isLog.value ? Math.max(r[2] - fit.value.S, 1e-9) : r[2])
function curveTo(n) {
  const A = axR.value
  if (!A.ready) return ''
  const yLo = A.box.t - 400
  const yHi = A.box.b + 400
  let d = ''
  const stride = M.value.max > 1000 && state.mode === 'all' ? 2 : 1
  for (let i = 0; i <= n && i < rows.value.length; i += i < 50 ? 1 : stride) {
    const v = sValue(rows.value[i])
    const y = Number.isFinite(v) ? Math.max(yLo, Math.min(yHi, A.y(v))) : yLo
    d += `${d ? 'L' : 'M'}${A.x(i).toFixed(1)} ${y.toFixed(1)}`
  }
  return d
}
const curveAll = computed(() => curveTo(M.value.max))
const curveNow = computed(() => curveTo(state.n))
const dot = computed(() => {
  const A = axR.value
  const v = sValue(cur.value)
  const y = A.y(v)
  return Number.isFinite(y) && y >= A.box.t - 1 && y <= A.box.b + 1 ? { x: A.x(state.n), y } : null
})
const sMinY = computed(() => (isLog.value ? null : axR.value.y(fit.value.S)))

// ---- controls ---------------------------------------------------------------------------------------
const play = usePlay({ max: () => M.value.max, get: () => state.n, set: (n) => { state.n = n } })
function setSteps(id) {
  if (id === 'play') { play.toggle(); return }
  play.stop()
  state.n = id
}
function setMode(id) {
  play.stop()
  if (id === state.mode) return
  state.mode = id
  state.eta = MODES[id].eta
  state.n = Math.min(state.n, MODES[id].max)
}
function reset() { play.stop(); state.$reset() }
const stepButtons = computed(() => [...M.value.steps.map((v) => ({ id: v, label: String(v) })), { id: 'play', label: play.on.value ? 'pause' : 'play' }])
const modeButtons = Object.entries(MODES).map(([id, m]) => ({ id, label: m.label }))

const readout = computed(() => {
  if (!rows.value.length) return []
  const [a, b, s] = cur.value
  const out = [{ label: 'step', value: fmt(state.n) }]
  if (flown.value) return [...out, { wide: `flies off at step ${offAt.value}`, tone: 'warn' }]
  out.push(
    { label: `slope *a* (${perWord.value})`, value: fmt(k.value * a, { digits: k.value === 1 ? 4 : 3 }), tone: 'accent' },
    { label: 'constant term *b* (°C)', value: fmt(b, { digits: 4 }), tone: 'accent' },
    { label: '*S* (°C²)', value: fmt(s, { digits: 4 }) },
    { label: '*S*_{min} (°C²)', value: fmt(fit.value.S, { digits: 4 }), tone: 'dim' },
  )
  if (props.bars) out.push({ label: '*σ*_i (°C)', value: fmt(sigma.value, { digits: 3 }), tone: 'dim' })
  return out
})
</script>

<template>
  <DemoFrame class="lds" :ready="ready" cols="1.15fr 1fr" side="15.5rem" instruction="Press 1, 2, 3, then play. Then try η = 0.004.">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="boxL" :label="`the ten yearly means and the line of step ${state.n} of gradient descent`">
        <g v-if="axL.ready" :clip-path="`url(#${id})`">
          <line v-for="t in trail" :key="t.i" class="dm-line-thin" :x1="t.x1" :y1="t.y1" :x2="t.x2" :y2="t.y2" />
          <line v-if="best" class="lds-best" :x1="lineBest.x1" :y1="lineBest.y1" :x2="lineBest.x2" :y2="lineBest.y2" />
          <line class="dm-line" :class="{ 'dm-warn': flown }" :x1="lineNow.x1" :y1="lineNow.y1" :x2="lineNow.x2" :y2="lineNow.y2" />
          <template v-if="bars">
            <path v-for="(p, i) in pts" :key="'e' + i" class="dm-bar" :d="`M${p.x} ${p.lo}V${p.hi}M${p.x - 3.75} ${p.lo}h7.5M${p.x - 3.75} ${p.hi}h7.5`" />
          </template>
          <circle v-if="ringed" class="lds-ring" :cx="ringed.x" :cy="ringed.y" r="9" />
          <circle v-for="(p, i) in pts" :key="'p' + i" class="dm-point" :cx="p.x" :cy="p.y" r="4.5" />
        </g>
        <DemoAxes :axis="axL" :clip="id" />
      </DemoPlot>
      <DemoPlot v-slot="{ id }" :box="boxR" :label="`S against the step number, ${state.n} steps shown`">
        <g v-if="axR.ready" :clip-path="`url(#${id})`">
          <line v-if="sMinY != null" class="lds-best" :x1="axR.box.l" :x2="axR.box.r" :y1="sMinY" :y2="sMinY" />
          <path class="dm-line-thin" :d="curveAll" />
          <path class="dm-line" :class="{ 'dm-warn': flown }" :d="curveNow" />
        </g>
        <circle v-if="axR.ready && dot" class="dm-dot" :cx="dot.x" :cy="dot.y" r="5" />
        <text v-if="axR.ready && sMinY != null" class="lds-min dm-halo" :x="axR.box.r - 8" :y="sMinY + 16" text-anchor="end"><tspan class="ixf-it">S</tspan><tspan dy="4" font-size="0.75em">min</tspan><tspan dy="-4"> = {{ fmt(fit.S, { digits: 2 }) }}</tspan></text>
        <DemoAxes :axis="axR" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider
        v-model="state.eta"
        label="step size *η*"
        :min="0.0005"
        :max="0.0045"
        :step="0.0001"
        :format="{ digits: 4, trim: 3 }"
        :warn-from="state.mode === 'all' ? etaMax : null"
        :stops="[0.001, 0.002, 0.003, 0.004]"
      />
      <DemoButtons label="steps" :buttons="stepButtons" :active="play.on.value ? 'play' : state.n" @press="setSteps" />
      <DemoButtons label="each step uses" :buttons="modeButtons" :active="state.mode" reset @press="setMode" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.lds-best { stroke: var(--demo-c2); stroke-width: 1.5; stroke-dasharray: 6 4; fill: none; }
.lds-ring { fill: none; stroke: var(--demo-c1); stroke-width: 1.8; }
.lds-min { fill: var(--demo-c2); font-size: var(--fig-tick-label); }
</style>
