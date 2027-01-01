<!--
  PeakValley (2027) — χ²(μ, σ) of the D⁰ peak, a Gaussian on a straight line
  fitted to the 45 bins, as a surface over the peak's centre μ and width σ
  in 3D, with the path of gradient descent on it recomputed from the step
  size η, the number of steps and the start; beside it the 45 bins with the
  curve of the (μ, σ) the walk stands at. It opens standing still, seen from
  the front right (azimuth −68°, 52° above); a drag turns it, "turn" lets it
  turn by itself, "reset" and a double-click bring the opening view back.

    <PeakValley src="p11_peak" class="fig-fill mt-sm" />

  Props
    src        the data file: { bins: { centres, counts, width }, ref,
               best: { N_sig, mu, sigma, a, b } }
    eta        the step size shown first (0.0005 to 0.0065 in steps of 0.0001)
    steps      the steps shown first (0 to 500)
    start      which of `starts` is shown first (0, 1, 2)
    starts     the starts, [μ, σ] each
    muRange, sigmaRange, logRange   the box: μ and σ in MeV/c², log₁₀ χ²
    syncId     a suffix for a second copy on one slide

  The model: top × e^(−(m − μ)² ÷ (2σ²)) + b + a (m − ref), with the top, a
  and b held at the best fit (top = N_sig × bin width ÷ (σ √(2π)) = 2190.9
  candidates per bin, b = 1414.1, a = −1.508); only μ and σ move.
  χ² = Σ ((n − model) ÷ √n)², its slopes in μ and in σ worked out from the
  model. σ enters as σ² only, so a step past σ = 0 is drawn as |σ|.

  The height is log₁₀ χ²: χ² runs from 53.36 at the bottom to 48 000 in a far
  corner. A Gaussian left of 1815 or right of 1915 misses every bin: a flat
  plateau at 10 453, the χ² of the line alone. A walk that leaves the box
  (σ below 2) is cut at its edge and the readout says so. The slider turns
  --warn beyond 2 ÷ (the larger curvature at the bottom), where the steps
  stop shrinking.

  Numbers checked (data2027/p11_peak.json; p11.json valley.*)
    the bottom (1864.47, 7.65): χ² = 53.36; curvatures 224.7 and 375.5, so η settles below 0.00532
    η = 0.001 from (1855, 12): χ² 11 589; slopes −1591 and +996; step 1 (1856.59, 11.00) 8219;
      2: 5502; 3: 3498; 10: (1863.58, 7.70) 144; 100: (1864.47, 7.65) 53.36
    from (1830, 12): σ below 2 at step 6; step 500 (1828.24, 0.13), χ² 10 453: a needle between the bins
    from (1805, 5): slopes 0.65 and 2.11; step 500 (1804.85, 4.48), χ² 10 453.57
-->
<script setup>
import { computed, onBeforeUnmount, ref } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoScene3D from 'slidev-addon-course/components/demo/DemoScene3D.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  eta: { type: Number, default: 0.001 },
  steps: { type: Number, default: 0 },
  start: { type: Number, default: 0 },
  starts: { type: Array, default: () => [[1855, 12], [1830, 12], [1805, 5]] },
  muRange: { type: Array, default: () => [1800, 1930] },
  sigmaRange: { type: Array, default: () => [2, 20] },
  logRange: { type: Array, default: () => [1.6, 4.75] },
  syncId: { type: String, default: '' },
})

const MAX = 500
const CHOICES = [0, 1, 2, 3, 10, 100, 500]
const PLAY_MS = 4000
const GRID = 97
const data = useData(() => props.src)
const ready = computed(() => !!(data.value?.bins?.counts && data.value?.best))
const round = (v, d) => Number(v.toFixed(d))
const L10 = (v) => Math.log10(v)
// a slope at the bottom is 1e-9: zero at the decimals shown
const tidy = (v) => (Math.abs(v) < 1e-6 ? 0 : v)

// the opening view: from the front right and above, where the three axes, the starts and the walk
// into the pit are drawn clear of one another; it stands still until "turn" is pressed
const VIEW = { azim: -68, elev: 52 }
const state = useDemoSync(`PeakValley${props.syncId}`, {
  eta: props.eta,
  n: Math.max(0, Math.min(MAX, Math.round(props.steps))),
  start: props.starts[props.start] ? props.start : 0,
  view: { az: VIEW.azim, el: VIEW.elev, spin: false, view: null, state: null },
})

// ---- the model and χ² ---------------------------------------------------------------------------
const mass = computed(() => data.value.bins.centres)
const counts = computed(() => data.value.bins.counts)
const fit = computed(() => {
  const b = data.value.best
  return { top: (b.N_sig * data.value.bins.width) / (b.sigma * Math.sqrt(2 * Math.PI)), mu: b.mu, sigma: b.sigma, a: b.a, b: b.b }
})
const bkg = (m) => fit.value.b + fit.value.a * (m - data.value.ref)
const model = (m, mu, s) => fit.value.top * Math.exp(-((m - mu) ** 2) / (2 * s * s)) + bkg(m)
function chi2(mu, s) {
  s = Math.max(Math.abs(s), 1e-6)
  let c = 0
  for (let i = 0; i < counts.value.length; i++) c += (counts.value[i] - model(mass.value[i], mu, s)) ** 2 / counts.value[i]
  return c
}
// the slopes of χ² in μ and in σ: −2 Σ (n − model) ÷ n × the model's own slope
function grad(mu, s) {
  s = Math.max(Math.abs(s), 1e-6)
  let gm = 0
  let gs = 0
  for (let i = 0; i < counts.value.length; i++) {
    const d = mass.value[i] - mu
    const g = fit.value.top * Math.exp(-(d * d) / (2 * s * s))
    const w = (-2 * (counts.value[i] - g - bkg(mass.value[i]))) / counts.value[i]
    gm += (w * g * d) / (s * s)
    gs += (w * g * d * d) / (s * s * s)
  }
  return [gm, gs]
}
const lineOnly = computed(() => counts.value.reduce((c, k, i) => c + (k - bkg(mass.value[i])) ** 2 / k, 0))
// the bottom and its curvatures: 2 ÷ the larger one is the largest η whose steps shrink there
const bottom = computed(() => {
  const e = 1e-4
  const H = [[0, 0], [0, 0]]
  for (let a = 0; a < 2; a++) {
    const p = [fit.value.mu, fit.value.sigma]
    p[a] += e
    const g1 = grad(...p)
    p[a] -= 2 * e
    const g2 = grad(...p)
    H[a][0] = (g1[0] - g2[0]) / (2 * e)
    H[a][1] = (g1[1] - g2[1]) / (2 * e)
  }
  const tr = H[0][0] + H[1][1]
  const det = H[0][0] * H[1][1] - H[0][1] * H[1][0]
  return { chi2: chi2(fit.value.mu, fit.value.sigma), etaMax: 2 / ((tr + Math.sqrt(tr * tr - 4 * det)) / 2) }
})

// ---- the descent --------------------------------------------------------------------------------
const box = computed(() => [props.muRange, props.sigmaRange, props.logRange])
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
  if (!ready.value) return []
  let [mu, s] = props.starts[state.start]
  const out = [[mu, s, chi2(mu, s)]]
  for (let i = 0; i < MAX; i++) {
    const [gm, gs] = grad(mu, s)
    mu -= state.eta * gm
    s = Math.abs(s - state.eta * gs)
    out.push([mu, s, chi2(mu, s)])
  }
  return out
})
const pt = (r) => [r[0], r[1], L10(r[2])]
const outNow = computed(() => !inBox(pt(rows.value[state.n])))
const outAt = computed(() => {
  for (let i = 0; i <= state.n; i++) if (!inBox(pt(rows.value[i]))) return i
  return -1
})
const grows = computed(() => state.eta > bottom.value.etaMax)

// ---- the scene ----------------------------------------------------------------------------------
const startLabel = (s) => `(${fmt(s[0])}, ${fmt(s[1])})`
const axes = computed(() => {
  const [M, S, Z] = box.value
  const ticksOf = (lo, hi, step, from) => { const out = []; for (let v = from; v <= hi + 1e-9; v += step) if (v >= lo) out.push(round(v, 6)); return out }
  return [
    { label: 'μ (MeV/c²)', lo: M[0], hi: M[1], len: 1.7, ticks: ticksOf(M[0], M[1], 30, M[0] + 20), decimals: 0 },
    { label: 'σ (MeV/c²)', lo: S[0], hi: S[1], len: 1.25, ticks: ticksOf(S[0], S[1], 5, 5), decimals: 0 },
    { label: 'log₁₀ χ²', lo: Z[0], hi: Z[1], len: 0.95, ticks: ticksOf(Z[0], Z[1], 1, Math.ceil(Z[0])), decimals: 0 },
  ]
})
const heights = computed(() => {
  if (!ready.value) return null
  const [M, S] = box.value
  const z = []
  for (let j = 0; j < GRID; j++) {
    const s = S[0] + ((S[1] - S[0]) * j) / (GRID - 1)
    for (let i = 0; i < GRID; i++) z.push(round(L10(chi2(M[0] + ((M[1] - M[0]) * i) / (GRID - 1), s)), 4))
  }
  return z
})
const spec = computed(() => {
  if (!ready.value) return null
  const f = fit.value
  return {
    explain3d: 1,
    name: 'peak-valley',
    label: 'chi-squared of the peak as a surface over its centre and its width, on a logarithmic scale: a narrow pit at the best fit, a flat plateau where the Gaussian misses the histogram',
    axes: axes.value,
    view: { ...VIEW, dist: 5, turn: 60 },
    views: [
      { id: 'front', label: 'front', azim: -90, elev: 6 },
      { id: 'side', label: 'side', azim: 0, elev: 6 },
      { id: 'above', label: 'above', azim: -90, elev: 90 },
    ],
    layers: [
      { type: 'surface', grid: { nx: GRID, ny: GRID }, z: 'data:Z', palette: 'viridis', range: [2.5, 4.7] },
      { type: 'marker', at: [round(f.mu, 3), round(f.sigma, 3), round(L10(bottom.value.chi2), 4)], label: `(${fmt(f.mu, { digits: 2 })}, ${fmt(f.sigma, { digits: 2 })})`, color: 'c2', lift: 0.1, dx: 10, dy: 6 },
    ],
  }
})
const sceneData = computed(() => ({ Z: heights.value }))
const overlay = computed(() => {
  if (!rows.value.length) return null
  const pieces = []
  let cur = null
  let prev = null
  let end = null
  for (let i = 0; i <= state.n; i++) {
    const p = pt(rows.value[i])
    if (inBox(p)) {
      if (!cur) { cur = []; pieces.push(cur); if (prev) cur.push(exitPoint(p, prev)) }
      cur.push(p)
      end = p
    } else if (cur) {
      end = exitPoint(cur[cur.length - 1], p)
      cur.push(end)
      cur = null
    }
    prev = p
  }
  const r4 = (v) => round(v, 4)
  const s0 = props.starts[state.start]
  const layers = pieces.filter((q) => q.length > 1).map((q) => ({
    type: 'line', x: q.map((p) => r4(p[0])), y: q.map((p) => r4(p[1])), z: q.map((p) => r4(p[2])), color: 'c1', width: 2.4, lift: 0.08,
  }))
  layers.push({ type: 'marker', at: [s0[0], s0[1], r4(L10(rows.value[0][2]))], label: `start ${startLabel(s0)}`, color: 'c1', lift: 0.1 })
  if (end) layers.push({ type: 'marker', at: end.map(r4), label: outNow.value ? 'leaves the box' : '', color: outNow.value ? 'warn' : 'c1', radius: 3.8, lift: 0.09, dx: 10, dy: -12 })
  return { explain3d: 1, name: 'peak-path', label: 'the path of gradient descent', axes: axes.value, layers }
})

// ---- the 45 bins and the curve of the step shown --------------------------------------------------
const hbox = usePlotBox()
const hax = useAxis(() => {
  const b = data.value.bins
  const top = Math.max(...b.counts.map((c) => c + Math.sqrt(c)))
  const step = niceStep(top, 3)
  return {
    x: { min: b.lo, max: b.hi, step: 30, minor: 3, label: '*m*(K^−π^+) (MeV/*c*^2)' },
    y: { min: 0, max: Math.ceil((top * 1.05) / step) * step, step, minor: 2, label: false },
    // the plot is narrow: what the vertical axis counts is written above the frame
    margin: { l: 46, r: 10, t: 28 },
  }
}, hbox)
const hpoints = computed(() => mass.value.map((m, i) => {
  const c = counts.value[i]
  const r = Math.sqrt(c)
  return { i, x: hax.value.x(m), y: hax.value.y(c), lo: hax.value.y(c - r), hi: hax.value.y(c + r) }
}))
const curve = computed(() => {
  const A = hax.value
  const b = data.value.bins
  const [mu, s] = rows.value[state.n]
  const ss = Math.max(s, 1e-6)
  // every 0.25 MeV/c², and finer across the Gaussian itself, so a narrow one is drawn at its true height
  const ms = []
  for (let m = b.lo; m <= b.hi + 1e-9; m += 0.25) ms.push(m)
  for (let j = -24; j <= 24; j++) { const m = mu + (j / 6) * ss; if (m > b.lo && m < b.hi) ms.push(m) }
  ms.sort((p, q) => p - q)
  let d = ''
  for (const m of ms) d += `${d ? 'L' : 'M'}${A.x(m).toFixed(1)} ${A.y(model(m, mu, ss)).toFixed(1)}`
  return d
})

// ---- controls -----------------------------------------------------------------------------------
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
    { id: 'front', label: 'front' }, { id: 'side', label: 'side' }, { id: 'above', label: 'above' },
    ...(ui?.canTurn ? [{ id: 'turn', label: ui.spinning ? 'stop' : 'turn' }] : []),
  ]
})
function setView(id) { if (id === 'turn') scene.value?.toggleSpin(); else scene.value?.toView(id) }

const readout = computed(() => {
  if (!rows.value.length) return []
  const [mu, s, c] = rows.value[state.n]
  const [gm, gs] = grad(mu, s)
  const out = [
    { label: 'centre *μ* (MeV/*c*^2)', value: fmt(mu, { digits: 2 }), tone: 'accent' },
    { label: 'width *σ* (MeV/*c*^2)', value: fmt(s, { digits: 2 }), tone: 'accent' },
    { label: '*χ*^2', value: fmt(c, { digits: 2 }) },
    { label: 'slope in *μ*, in *σ*', value: `${fmt(tidy(gm), { digits: 1, sign: true })}, ${fmt(tidy(gs), { digits: 1, sign: true })}` },
  ]
  if (outNow.value && s < props.sigmaRange[0]) {
    out.push({ wide: s < 1 && Math.abs(c - lineOnly.value) < 0.5 ? '*σ* → 0: a needle between the bins' : `*σ* below ${fmt(props.sigmaRange[0])} since step ${outAt.value}`, tone: 'warn' })
  } else if (outNow.value) out.push({ wide: `out of the box since step ${outAt.value}`, tone: 'warn' })
  else if (grows.value) out.push({ wide: 'the steps in *σ* do not shrink', tone: 'warn' })
  return out
})
</script>

<template>
  <DemoFrame class="pvy" :ready="ready" side="20.5rem" cols="1.7fr 1fr" instruction="Press 1, 2, 3, then play. Drag the surface to turn it.">
    <template #plot>
      <DemoScene3D ref="scene" v-model:view="state.view" :spec="spec" :data="sceneData" :overlay="overlay" :label="`chi-squared over the centre and the width of the peak, with ${state.n} steps of gradient descent`" />
      <div class="pvy-side">
        <DemoPlot v-slot="{ id }" :box="hbox" label="the 45 bins with the curve of the step shown">
          <template v-if="hax.ready && rows.length">
            <g :clip-path="`url(#${id})`">
              <g v-for="p in hpoints" :key="p.i">
                <line class="dm-bar" :x1="p.x" :x2="p.x" :y1="p.lo" :y2="p.hi" />
                <circle class="dm-point" :cx="p.x" :cy="p.y" r="2" />
              </g>
              <path class="dm-line" :d="curve" />
            </g>
          </template>
          <DemoAxes :axis="hax" :clip="id" />
          <text v-if="hax.ready" class="dm-text-dim" :x="hax.box.l + hax.box.w" :y="hax.box.t - 9" text-anchor="end">candidates per {{ fmt(data.bins.width) }} MeV/<tspan font-style="italic">c</tspan>²</text>
        </DemoPlot>
      </div>
    </template>
    <template #controls>
      <DemoSlider
        v-model="state.eta"
        label="step size *η*"
        :min="0.0005"
        :max="0.0065"
        :step="0.0001"
        :format="{ digits: 4, trim: 3 }"
        :warn-from="bottom.etaMax"
        :stops="[0.001, 0.003, 0.005]"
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

<style scoped>
/* the histogram: beside the surface, not as tall */
.pvy-side { display: grid; grid-template-rows: minmax(0, 1fr); align-self: center; height: 62%; min-width: 0; min-height: 0; }
</style>
