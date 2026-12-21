<!--
  DescentValley (2027) — S(a, b) = Σ (y_i − a·x_i − b)² of a straight line
  through the yearly means, as a surface over the slope a and the constant
  term b that turns in 3D, with the path of gradient descent on it recomputed
  from the step size η, the number of steps and the start.

    <DescentValley src="p10_yearly_means" :eta="0.003" :steps="0" :start="0" unit="per-year" class="fig-fill mt-sm" />

  Props
    src        the data file: { years, means }; from, x0: the first year used and
               the year where x = 0 (both default 2015)
    eta        the step size shown first (0.0005 to 0.0045 in steps of 0.0001)
    steps      the steps shown first (0 to 500)
    start      which of `starts` is shown first (0, 1, 2)
    starts     the starts, [a (per year), b] each
    aRange, bRange, sTop   the box: slope per year, constant term, the top of S
    unit       "per-year" (a in °C per year on the axis and in the readout) or "per-decade"
    syncId     a suffix for a second copy on one slide

  The slider turns --warn beyond the largest step size that settles, 2 ÷ (how
  fast the gradient changes across the valley). Steps: 0, 1, 2, 3, 10, 100,
  500, or "play" (0 to 500 in 4 s on a logarithmic clock, so the first steps
  are seen one by one). A path that leaves the box is cut at its edge and the
  readout says "flies off at step k". Views: along the valley, across it,
  from above; a drag turns it. No error bars, no logarithmic axis.

  Numbers checked (data2027/p10_yearly_means.json, 2015–2024, x = year − 2015;
  brief P10, 1.3), a in °C per year:
    starts (0, 8.0) S = 5.11 · (0.3, 7.5) S = 14.00 · on the valley floor (−0.05, 8.55) S = 7.03
    lowest point (0.105, 7.56), S = 4.19
    η = 0.003 from (0, 8): step 1 (0.0609, 8.0020) S = 4.944 · 2 (0.0171, 7.9874) ·
      3 (0.0521, 7.9854) · 10 (0.0432, 7.935) · 100 (0.0923, 7.640) S = 4.208 ·
      500 (0.1052, 7.5591) S = 4.1890; partial derivatives at the start −20.30, −0.65
    the gradient changes by 584.35 across the valley and 5.647 along it; the
      steps settle below 2 ÷ 584.35 = 0.00342
    η = 0.0035: wider each step (S passes 1000 at step 90)
    η = 0.004: leaves the box at step 6 (S − S_min passes 100 at step 10)
    from (0.3, 7.5): partial derivatives +105.70, +16.35; steps (−0.017, 7.451),
      (0.221, 7.490), (0.041, 7.463)
    from (−0.05, 8.55): +0.70, +5.85; steps (−0.052, 8.532), (−0.046, 8.517),
      (−0.046, 8.500): no zigzag
  The box: a from −0.15 to 0.40 °C per year, b from 6.3 to 8.8 °C, S up to 15:
  the three starts and their first ten steps lie inside.
-->
<script setup>
import { computed, onBeforeUnmount, ref } from 'vue'
import DemoFrame from '../demo/DemoFrame.vue'
import DemoScene3D from '../demo/DemoScene3D.vue'
import DemoSlider from '../demo/DemoSlider.vue'
import DemoButtons from '../demo/DemoButtons.vue'
import DemoReadout from '../demo/DemoReadout.vue'
import { useData } from '../demo/useData.js'
import { useDemoSync } from '../demo/useDemoSync.js'
import { fmt } from '../demo/fmt.js'
import { lineFit, lineGrad, lineS, steepness } from '../demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  from: { type: Number, default: 2015 },
  x0: { type: Number, default: 2015 },
  eta: { type: Number, default: 0.003 },
  steps: { type: Number, default: 0 },
  start: { type: Number, default: 0 },
  starts: { type: Array, default: () => [[0, 8], [0.3, 7.5], [-0.05, 8.55]] },
  aRange: { type: Array, default: () => [-0.15, 0.4] },
  bRange: { type: Array, default: () => [6.3, 8.8] },
  sTop: { type: Number, default: 15 },
  unit: { type: String, default: 'per-year' },
  syncId: { type: String, default: '' },
})

const MAX = 500
const CHOICES = [0, 1, 2, 3, 10, 100, 500]
const PLAY_MS = 4000
const GRID = 97
const data = useData(() => props.src)
const sel = computed(() => {
  const d = data.value
  if (!d) return null
  const i = d.years.indexOf(props.from)
  return { x: d.years.slice(i).map((v) => v - props.x0), y: d.means.slice(i) }
})
const ready = computed(() => !!sel.value)
const k = computed(() => (props.unit === 'per-decade' ? 10 : 1))        // the slope as shown = k · a per year
const perWord = computed(() => (props.unit === 'per-decade' ? '°C per decade' : '°C per year'))
const fit = computed(() => (sel.value ? lineFit(sel.value.x, sel.value.y) : null))
const etaMax = computed(() => (sel.value ? 2 / steepness(sel.value.x).across : 1))
const round = (v, d) => Number(v.toFixed(d))

const state = useDemoSync(`DescentValley${props.syncId}`, {
  eta: props.eta,
  n: Math.max(0, Math.min(MAX, Math.round(props.steps))),
  start: props.starts[props.start] ? props.start : 0,
  view: null,
})

// ---- the descent -----------------------------------------------------------------------------
const box = computed(() => [[props.aRange[0] * k.value, props.aRange[1] * k.value], props.bRange, [Math.floor(fit.value.S), props.sTop]])
const inBox = (p) => p.every((v, j) => Number.isFinite(v) && v >= box.value[j][0] && v <= box.value[j][1])
function exitPoint(q, p) {
  let t = 1
  for (let j = 0; j < 3; j++) {
    const d = p[j] - q[j]
    if (!Number.isFinite(p[j])) { t = 0; continue }
    if (p[j] > box.value[j][1]) t = Math.min(t, (box.value[j][1] - q[j]) / d)
    else if (p[j] < box.value[j][0]) t = Math.min(t, (box.value[j][0] - q[j]) / d)
  }
  return q.map((v, j) => v + (Number.isFinite(p[j]) ? (p[j] - v) * t : 0))
}
const rows = computed(() => {
  if (!sel.value) return []
  const { x, y } = sel.value
  let [a, b] = props.starts[state.start]
  const out = [[a, b, lineS(x, y, a, b)]]
  for (let i = 0; i < MAX; i++) {
    const [ga, gb] = lineGrad(x, y, a, b)
    a -= state.eta * ga
    b -= state.eta * gb
    out.push([a, b, lineS(x, y, a, b)])
  }
  return out
})
const offAt = computed(() => rows.value.findIndex((r) => !inBox([k.value * r[0], r[1], r[2]])))
const flown = computed(() => offAt.value >= 0 && offAt.value <= state.n)
const grows = computed(() => state.eta > etaMax.value)

// ---- the scene --------------------------------------------------------------------------------
const startLabel = (s) => `(${fmt(k.value * s[0], { digits: 2, trim: 0 })}, ${fmt(s[1], { digits: 2, trim: 1 })})`
const axes = computed(() => {
  const [A, B, Z] = box.value
  const ticksOf = (lo, hi, step) => { const out = []; for (let i = Math.ceil(lo / step - 1e-9); i * step <= hi + 1e-9; i++) out.push(round(i * step, 6)); return out }
  const aStep = 0.1 * k.value
  return [
    { label: `slope a (${perWord.value})`, lo: A[0], hi: A[1], len: 1.7, ticks: ticksOf(A[0], A[1], aStep).filter((_, i) => i % 2 === 1), decimals: k.value === 1 ? 1 : 0 },
    { label: 'constant term b (°C)', lo: B[0], hi: B[1], len: 1.25, ticks: ticksOf(B[0], B[1], 0.5), decimals: 1 },
    { label: 'S (°C²)', lo: Z[0], hi: Z[1], len: 0.9, ticks: ticksOf(Z[0], Z[1], 5), decimals: 0 },
  ]
})
const heights = computed(() => {
  if (!sel.value) return null
  const { x, y } = sel.value
  const [A, B] = box.value
  const z = []
  for (let j = 0; j < GRID; j++) {
    const b = B[0] + ((B[1] - B[0]) * j) / (GRID - 1)
    for (let i = 0; i < GRID; i++) {
      const a = (A[0] + ((A[1] - A[0]) * i) / (GRID - 1)) / k.value
      z.push(round(lineS(x, y, a, b), 4))
    }
  }
  return z
})
const spec = computed(() => {
  if (!fit.value) return null
  const f = fit.value
  const Z = box.value[2]
  return {
    explain3d: 1,
    name: 'descent-valley',
    label: 'S of a straight line as a surface over its slope and its constant term: a narrow valley',
    axes: axes.value,
    view: { azim: 150, elev: 35, dist: 5, turn: 60 },
    views: [
      { id: 'along', label: 'along the valley', azim: 147.5, elev: 10 },
      { id: 'across', label: 'across it', azim: 57.5, elev: 10 },
      { id: 'above', label: 'from above', azim: -90, elev: 90 },
    ],
    key: { label: 'S (°C²)', ticks: [Math.ceil(f.S * 10) / 10, 5, 10, Z[1]], decimals: 1 },
    layers: [
      { type: 'surface', grid: { nx: GRID, ny: GRID }, z: 'data:S', palette: 'viridis', range: [round(f.S, 2), Z[1]] },
      { type: 'marker', at: [round(k.value * f.a, 4), round(f.b, 4), round(f.S, 4)], label: `(${fmt(k.value * f.a, { digits: k.value === 1 ? 3 : 2 })}, ${fmt(f.b, { digits: 2 })})`, color: 'c2', lift: 0.1, dx: 10, dy: 14 },
    ],
  }
})
const sceneData = computed(() => ({ S: heights.value }))
const overlay = computed(() => {
  if (!rows.value.length) return null
  const pa = []
  const pb = []
  const ps = []
  let end = null
  for (let i = 0; i <= state.n; i++) {
    const r = rows.value[i]
    const p = [k.value * r[0], r[1], r[2]]
    if (inBox(p)) { pa.push(p[0]); pb.push(p[1]); ps.push(p[2]); end = p; continue }
    end = exitPoint(end, p)
    pa.push(end[0]); pb.push(end[1]); ps.push(end[2])
    break
  }
  const s = props.starts[state.start]
  const r5 = (v) => round(v, 5)
  return {
    explain3d: 1,
    name: 'descent-path',
    label: 'the path of gradient descent',
    axes: axes.value,
    layers: [
      { type: 'line', x: pa.map(r5), y: pb.map(r5), z: ps.map(r5), color: 'c1', width: 2.4, lift: 0.08 },
      { type: 'marker', at: [k.value * s[0], s[1], round(rows.value[0][2], 4)], label: `start ${startLabel(s)}`, color: 'c1', lift: 0.1, anchor: 'end', dx: -10, dy: -12 },
      { type: 'marker', at: end.map(r5), label: flown.value ? 'flies off' : '', color: flown.value ? 'warn' : 'c1', radius: 3.8, lift: 0.09, dx: 10, dy: 14 },
    ],
  }
})

// ---- controls ---------------------------------------------------------------------------------
const scene = ref(null)
const playing = ref(false)
let raf = 0
let t0 = 0
const stepAt = (u) => (u >= 1 ? MAX : Math.max(0, Math.floor((MAX + 1) ** u - 1)))
const timeOf = (n) => (Math.log(n + 1) / Math.log(MAX + 1)) * PLAY_MS
function stop() { if (raf) cancelAnimationFrame(raf); raf = 0; playing.value = false }
function frameStep(now) {
  const u = (now - t0) / PLAY_MS
  const n = stepAt(u)
  if (n !== state.n) state.n = n
  if (u >= 1) { stop(); return }
  raf = requestAnimationFrame(frameStep)
}
function setSteps(id) {
  if (id !== 'play') { stop(); state.n = id; return }
  if (playing.value) { stop(); return }
  if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { state.n = MAX; return }
  const from = state.n >= MAX ? 0 : state.n
  state.n = from
  t0 = performance.now() - timeOf(from)
  playing.value = true
  raf = requestAnimationFrame(frameStep)
}
function reset() { stop(); state.$reset() }
onBeforeUnmount(stop)

const stepButtons = computed(() => [...CHOICES.map((v) => ({ id: v, label: String(v) })), { id: 'play', label: playing.value ? 'pause' : 'play' }])
const startButtons = computed(() => props.starts.map((s, i) => ({ id: `start${i}`, label: startLabel(s) })))
const viewButtons = computed(() => {
  const ui = scene.value?.ui
  return [
    { id: 'along', label: 'along' }, { id: 'across', label: 'across' }, { id: 'above', label: 'above' },
    ...(ui?.canTurn ? [{ id: 'turn', label: ui.spinning ? 'stop' : 'turn' }] : []),
  ]
})
function setView(id) { if (id === 'turn') scene.value?.toggleSpin(); else scene.value?.toView(id) }

const readout = computed(() => {
  if (!rows.value.length) return []
  if (flown.value) return [{ wide: `flies off at step ${offAt.value}`, tone: 'warn' }]
  const [a, b, s] = rows.value[state.n]
  const [ga, gb] = lineGrad(sel.value.x, sel.value.y, a, b)
  const out = [
    { label: `slope *a* (${perWord.value})`, value: fmt(k.value * a, { digits: k.value === 1 ? 4 : 3 }), tone: 'accent' },
    { label: 'constant term *b* (°C)', value: fmt(b, { digits: 4 }), tone: 'accent' },
    { label: '*S* (°C²)', value: fmt(s, { digits: 4 }) },
    { label: '[∂*S*|∂*a*] , [∂*S*|∂*b*]', value: `${fmt(ga, { digits: 2, sign: true })} , ${fmt(gb, { digits: 2, sign: true })}` },
  ]
  if (grows.value) out.push({ wide: 'the steps grow', tone: 'warn' })
  return out
})
</script>

<template>
  <DemoFrame class="dvy" :ready="ready" side="23rem" instruction="Press 1, 2, 3, then play. Drag the surface to turn it.">
    <template #plot>
      <DemoScene3D ref="scene" v-model:view="state.view" :spec="spec" :data="sceneData" :overlay="overlay" :label="`S over the slope and the constant term, with ${state.n} steps of gradient descent`" />
    </template>
    <template #controls>
      <DemoSlider
        v-model="state.eta"
        label="step size *η*"
        :min="0.0005"
        :max="0.0045"
        :step="0.0001"
        :format="{ digits: 4, trim: 3 }"
        :warn-from="etaMax"
        :stops="[0.001, 0.002, 0.003, 0.004]"
      />
      <DemoButtons label="steps" :buttons="stepButtons" :active="playing ? 'play' : state.n" @press="setSteps" />
      <DemoButtons label="start" :buttons="startButtons" :active="`start${state.start}`" @press="(id) => { stop(); state.start = Number(id.slice(5)) }" />
      <DemoButtons label="view" :buttons="viewButtons" :active="scene?.ui.spinning ? 'turn' : scene?.ui.view" reset @press="setView" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>
