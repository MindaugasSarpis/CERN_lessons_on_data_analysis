<!--
  FitLine (2027) — a straight line a·x + b through the ten yearly means, and
  its χ² recomputed as the line moves.

    <FitLine src="p10_yearly_means" slope-first :x0="2015" class="fig-fill mt-sm" />

  Props
    src        the data file: { years, means }; from (2015), x0 (2015): x = year − x0
    sigmaI     σ_i in °C. Unset: the scatter of the ten years about their line
    a, b       the line shown first: slope in °C per year (0) and constant term
               in °C (the mean of the years, to 0.01)
    year       the year whose pull is written out first (none)
    slopeFirst accepted for the 2026 decks' sake: this edition always writes
               a·x + b with a the slope
    syncId     a suffix for a second copy on one slide
    measure    "chi2" (default): χ² = Σ z_i², error bars, a click gives the pull;
               "S": S = Σ d_i², the sum of squared misses in °C² (4 decimals,
               so a nudge of a by 0.001 can be read off), no σ_i, no error bars,
               a click gives the miss d_i and its square
    bars       error bars drawn (unset: yes with "chi2", no with "S")
    presets    buttons that set the line: [{ label, a, b }], e.g.
               [{ label: 'line A', a: 0, b: 8 }, { label: 'line B', a: 0.2, b: 7.5 }]

  Drag the line (it moves up and down) or one of its two ends (the other end
  stays), or use the sliders: a in steps of 0.001 °C per year, b in steps of
  0.01 °C, so every number shown is the number used and the arithmetic can be
  redone by hand. Click a point: its pull z_i = (y_i − f(x_i)) ÷ σ_i is
  written out. "best fit" goes to the least-squares line, rounded to those steps.

  Numbers checked (data2027/p10_yearly_means.json, 2015–2024; brief P10, 1.3):
    best fit a = 0.105 °C per year, b = 7.56 °C; χ² = 8.00 with σ_i = 0.724
    (0.72362, and with the prop 0.7236); the opening flat line at b = 8.03
    (the mean 8.0326 to the slider's step): χ² = 9.75 (9.745; 9.74 at the
    exact mean); 2024 on the best line: (9.32 − 8.51) ÷ 0.724 = +1.13
  measure "S" (the same file): line A (0, 8) S = 5.1133; line B (0.2, 7.5)
    S = 6.2797, its 2021 miss 7.048 − 8.700 = −1.652, squared 2.73; b held at 8:
    a = 0.001 S = 5.0933 (change ÷ 0.001 = −20.0, the partial derivative −20.30),
    the lowest S of that cut at a = 0.036 (Σ d_i x_i ÷ Σ x_i² = 10.149 ÷ 285),
    S = 4.7519; best fit (0.105, 7.56) S = 4.1890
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
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { lineFit, mean, yearsFrom } from 'slidev-addon-course/demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  from: { type: Number, default: 2015 },
  x0: { type: Number, default: 2015 },
  sigmaI: { type: Number, default: null },
  a: { type: Number, default: 0 },
  b: { type: Number, default: null },
  year: { type: Number, default: null },
  slopeFirst: { type: Boolean, default: true },
  syncId: { type: String, default: '' },
  measure: { type: String, default: 'chi2', validator: (v) => ['chi2', 'S'].includes(v) },
  bars: { type: Boolean, default: null },
  presets: { type: Array, default: () => [] },
})
const isS = computed(() => props.measure === 'S')
const showBars = computed(() => props.bars ?? !isS.value)

const A_STEP = 0.001
const B_STEP = 0.01
const A_RANGE = [-0.5, 0.5]
const data = useData(() => props.src)
const sel = computed(() => yearsFrom(data.value, props.from, props.x0))
const ready = computed(() => !!sel.value)
const fit = computed(() => (sel.value ? lineFit(sel.value.x, sel.value.y) : null))
const sigma = computed(() => (isS.value ? 1 : props.sigmaI ?? fit.value?.sigmaI ?? 1))
const r3 = (v) => Math.round(v / A_STEP) * A_STEP
const r2 = (v) => Math.round(v / B_STEP) * B_STEP
const clean = (v) => Number(v.toPrecision(12))
const pad = computed(() => (showBars.value ? sigma.value : 0.4))
const yLo = computed(() => Math.floor(Math.min(...sel.value.y) - pad.value - 0.2))
const yHi = computed(() => Math.ceil(Math.max(...sel.value.y) + pad.value + 0.2))

const state = useDemoSync(`FitLine${props.syncId}`, { a: props.a, b: props.b, pick: props.year })
const a = computed({
  get: () => state.a,
  set: (v) => { state.a = clean(Math.min(A_RANGE[1], Math.max(A_RANGE[0], r3(v)))) },
})
const b = computed({
  get: () => state.b ?? clean(r2(mean(sel.value.y))),
  set: (v) => { state.b = clean(Math.min(yHi.value, Math.max(yLo.value, r2(v)))) },
})
const f = (x) => a.value * x + b.value
const pulls = computed(() => sel.value.x.map((x, i) => (sel.value.y[i] - f(x)) / sigma.value))
const chi2 = computed(() => pulls.value.reduce((s, z) => s + z * z, 0))
const sumS = computed(() => sel.value.x.reduce((s, x, i) => s + (sel.value.y[i] - f(x)) ** 2, 0))
const pickI = computed(() => (state.pick == null ? -1 : sel.value.years.indexOf(state.pick)))

const box = usePlotBox()
const xEnds = computed(() => [sel.value.x[0], sel.value.x[sel.value.x.length - 1]])
const ax = useAxis(() => {
  const x = sel.value.x
  return {
    x: { min: x[0] - 0.6, max: x[x.length - 1] + 0.6, ticks: x.filter((t) => (t + props.x0) % 2 === 0), step: 2, minor: 2, format: (t) => String(t + props.x0), label: 'year' },
    y: { min: yLo.value, max: yHi.value, step: 1, minor: 2, label: 'yearly mean (°C)' },
  }
}, box)
const pts = computed(() => sel.value.x.map((x, i) => ({
  i,
  x: ax.value.x(x),
  y: ax.value.y(sel.value.y[i]),
  lo: ax.value.y(sel.value.y[i] - sigma.value),
  hi: ax.value.y(sel.value.y[i] + sigma.value),
  fy: ax.value.y(f(x)),
})))
const line = computed(() => {
  const A = ax.value
  const x1 = xEnds.value[0] - 0.6
  const x2 = xEnds.value[1] + 0.6
  return { x1: A.x(x1), y1: A.y(f(x1)), x2: A.x(x2), y2: A.y(f(x2)) }
})
const ends = computed(() => xEnds.value.map((x) => ({ x: ax.value.x(x), y: ax.value.y(f(x)) })))

let grab = null
function onPress(p) {
  const d = (q) => Math.hypot(q.x - p.x, q.y - p.y)
  const e = ends.value
  if (d(e[0]) < 14) { grab = { end: 0, other: f(xEnds.value[1]) }; return }
  if (d(e[1]) < 14) { grab = { end: 1, other: f(xEnds.value[0]) }; return }
  const hit = pts.value.find((q) => d(q) < 11)
  if (hit) { const yr = sel.value.years[hit.i]; state.pick = state.pick === yr ? null : yr; grab = null; return }
  const yLine = ax.value.y(f(ax.value.xInv(p.x)))
  grab = Math.abs(yLine - p.y) < 14 ? { move: ax.value.yInv(p.y) - b.value } : null
}
function onDrag(p) {
  if (!grab) return
  const v = ax.value.yInv(p.y)
  if (grab.move != null) { b.value = v - grab.move; return }
  const [xL, xR] = xEnds.value
  const yL = grab.end === 0 ? v : grab.other
  const yR = grab.end === 1 ? v : grab.other
  const slope = (yR - yL) / (xR - xL)
  a.value = slope
  b.value = (grab.end === 0 ? yR - a.value * xR : yL - a.value * xL)
}
function bestFit() { a.value = fit.value.a; b.value = fit.value.b }
function setPreset(id) { const p = props.presets[id]; if (p) { a.value = p.a; b.value = p.b } }
const presetOn = computed(() => props.presets.findIndex((p) => Math.abs(a.value - p.a) < 1e-9 && Math.abs(b.value - p.b) < 1e-9))
const buttons = computed(() => [
  ...props.presets.map((p, i) => ({ id: i, label: p.label })),
  { id: 'best', label: 'best fit' },
])
function press(id) { if (id === 'best') bestFit(); else setPreset(id) }
const atBest = computed(() => fit.value && Math.abs(a.value - r3(fit.value.a)) < 1e-9 && Math.abs(b.value - r2(fit.value.b)) < 1e-9)

const readout = computed(() => {
  if (!fit.value) return []
  const out = [
    { wide: `*f*(*x*) = ${fmt(a.value, { digits: 3 })} · *x* + ${fmt(b.value, { digits: 2 })},  *x* = year − ${props.x0}` },
  ]
  const i = pickI.value
  if (isS.value) {
    out.push({ label: '*S* = Σ *d*_i²', value: fmt(sumS.value, { digits: 4, unit: '°C²' }), tone: 'accent' })
    if (i >= 0) {
      const y = sel.value.y[i]
      const fx = f(sel.value.x[i])
      const d = y - fx
      out.push(
        { wide: `${sel.value.years[i]}: *d* = ${fmt(y, { digits: 3 })} − ${fmt(fx, { digits: 3 })} = ${fmt(d, { digits: 3, sign: true })}` },
        { label: '*d*²', value: fmt(d * d, { digits: 2 }) },
      )
    } else out.push({ wide: 'click a point: its miss *d*_i', tone: 'dim' })
    return out
  }
  out.push({ label: '*χ*² = Σ *z*_i²', value: fmt(chi2.value, { digits: 2 }), tone: 'accent' })
  if (i >= 0) {
    const y = sel.value.y[i]
    const fx = f(sel.value.x[i])
    const z = pulls.value[i]
    out.push(
      { wide: `${sel.value.years[i]}: *z* = (${fmt(y, { digits: 2 })} − ${fmt(fx, { digits: 2 })}) ÷ ${fmt(sigma.value, { digits: 3 })} = ${fmt(z, { digits: 2, sign: true })}` },
      { label: '*z*²', value: fmt(z * z, { digits: 2 }) },
    )
  } else out.push({ wide: 'click a point: its pull *z*_i', tone: 'dim' })
  out.push({ wide: `*σ*_i = ${fmt(sigma.value, { digits: 3 })} °C`, tone: 'dim' })
  return out
})
</script>

<template>
  <DemoFrame class="ftl" :ready="ready" side="18.5rem" :instruction="isS ? 'Drag the line or one end. Click a point for its miss.' : 'Drag the line or one end. Click a point for its pull.'">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" interactive :label="`the ten yearly means and the line ${fmt(a, { digits: 3 })} x + ${fmt(b, { digits: 2 })}: ${isS ? `S ${fmt(sumS, { digits: 4 })}` : `chi-square ${fmt(chi2, { digits: 2 })}`}`" @press="onPress" @drag="onDrag" @release="grab = null">
        <g v-if="ax.ready" :clip-path="`url(#${id})`">
          <path v-for="p in pts" :key="'m' + p.i" class="ftl-miss" :d="`M${p.x} ${p.y}V${p.fy}`" />
          <line class="dm-line dm-grab" :x1="line.x1" :y1="line.y1" :x2="line.x2" :y2="line.y2" />
          <path v-for="p in (showBars ? pts : [])" :key="'e' + p.i" class="dm-bar" :d="`M${p.x} ${p.lo}V${p.hi}M${p.x - 3.75} ${p.lo}h7.5M${p.x - 3.75} ${p.hi}h7.5`" />
          <circle v-if="pickI >= 0" class="ftl-ring" :cx="pts[pickI].x" :cy="pts[pickI].y" r="9" />
          <circle v-for="p in pts" :key="'p' + p.i" class="dm-point" :cx="p.x" :cy="p.y" r="4.5" />
          <circle v-for="(e, i) in ends" :key="'h' + i" class="dm-dot dm-grab" :cx="e.x" :cy="e.y" r="6" />
        </g>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="a" label="slope *a*" :min="A_RANGE[0]" :max="A_RANGE[1]" :step="A_STEP" :format="{ digits: 3, sign: true }" unit="°C per year" />
      <DemoSlider v-model="b" label="constant term *b*" :min="yLo" :max="yHi" :step="B_STEP" :format="{ digits: 2 }" unit="°C" />
      <DemoButtons :buttons="buttons" :active="atBest ? 'best' : presetOn >= 0 ? presetOn : null" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.ftl-miss { stroke: var(--demo-c2); stroke-width: 1.6; fill: none; }
.ftl-ring { fill: none; stroke: var(--demo-c2); stroke-width: 1.8; }
</style>
