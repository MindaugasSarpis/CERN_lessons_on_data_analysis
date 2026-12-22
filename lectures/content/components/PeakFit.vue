<!--
  PeakFit — the 45 bins of the K⁻π⁺ mass with the model of the lecture, a
  Gaussian on a straight line, and under it the 45 pulls. The five numbers of
  the model are on sliders; χ² and the pulls follow.

    <PeakFit src="p11_peak" class="fig-fill mt-sm" />

  Props
    src        the data file: { bins: { centres, counts, width }, ref,
               best: { N_sig, mu, sigma, a, b, errors, chi2, ndf },
               gauss_only: { N, mu, sigma, errors, chi2, ndf }, reference }
    model      "line" (a Gaussian on a line, shown first) or "gauss" (Gaussian only)
    instruction, syncId

  The model, as the data script fits it (the Gaussian read at the bin's centre):
    expected(m) = N_sig × bin width ÷ (σ √(2π)) × e^(−½ ((m − μ) ÷ σ)²) + a (m − ref) + b
    pull_i = (n_i − expected_i) ÷ √n_i          χ² = Σ pull_i²
  Nothing is fitted in the browser: "best fit" and each model's opening state
  are the stored fits of figures/src/data2027/p11_11_a_signal_on_a_background.py
  (SciPy's curve_fit), with their ±; a slider moves one number away from them
  and the others stay. "Gaussian only" sets a = b = 0 and goes to that
  model's own best fit; its sliders of N_sig and σ run further (to 120 000
  and 45), and the degrees of freedom are 45 − 3.

  Colours as in the week's figures: counts in the text colour, the model in
  the fourth series colour, the background line in the second (dashed), the
  bin with the largest pull in the third.

  Numbers checked (data2027/p11_peak.json; p11.json fit.*, gaussonly.*)
    best fit: N_sig 20 993 ± 276, μ 1864.472 ± 0.096, σ 7.645 ± 0.099, b 1414, a −1.51;
      χ² 53.4, 40 degrees of freedom; pulls within ± 1: 25, within ± 2: 42 of 45; from −1.93 to +2.91 (at 1863)
    μ = 1869.5, the rest at the best fit: χ² 2775; within ± 2: 23; pulls −17.6 to +14.3
    Gaussian only: N 97 599 ± 533, μ 1863.55 ± 0.17, σ 33.32 ± 0.26; χ² 4368 for 42;
      within ± 2: 5 of 45; pulls −12.0 to +23.0; the 45 bins hold 84 680 candidates
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from './demo/DemoFrame.vue'
import DemoPlot from './demo/DemoPlot.vue'
import DemoAxes from './demo/DemoAxes.vue'
import DemoSlider from './demo/DemoSlider.vue'
import DemoButtons from './demo/DemoButtons.vue'
import DemoReadout from './demo/DemoReadout.vue'
import { useData } from './demo/useData.js'
import { useDemoSync } from './demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep, pathOf } from './demo/useAxis.js'
import { fmt, pm } from './demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  model: { type: String, default: 'line' },
  instruction: { type: String, default: 'Move a slider and watch the pulls.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!(data.value?.bins && data.value?.best && data.value?.gauss_only))
// a number is null until its slider is moved: the model's own best fit, exactly
const state = useDemoSync(`PeakFit${props.syncId}`, { model: props.model === 'gauss' ? 'gauss' : 'line', N: null, mu: null, sigma: null, a: null, b: null })

const bins = computed(() => data.value.bins)
const line = computed(() => state.model === 'line')
const best = computed(() => {
  const d = data.value
  return line.value
    ? { N: d.best.N_sig, mu: d.best.mu, sigma: d.best.sigma, a: d.best.a, b: d.best.b, errors: d.best.errors, ndf: d.best.ndf }
    : { N: d.gauss_only.N, mu: d.gauss_only.mu, sigma: d.gauss_only.sigma, a: 0, b: 0, errors: d.gauss_only.errors, ndf: d.gauss_only.ndf }
})
const par = computed(() => ({
  N: state.N ?? best.value.N,
  mu: state.mu ?? best.value.mu,
  sigma: state.sigma ?? best.value.sigma,
  a: line.value ? state.a ?? best.value.a : 0,
  b: line.value ? state.b ?? best.value.b : 0,
}))
const atBest = computed(() => ['N', 'mu', 'sigma', 'a', 'b'].every((k) => state[k] == null))
const slider = (k) => computed({ get: () => par.value[k], set: (v) => { state[k] = v } })
const sN = slider('N')
const sMu = slider('mu')
const sSigma = slider('sigma')
const sA = slider('a')
const sB = slider('b')

const peak = (m) => ((par.value.N * bins.value.width) / (par.value.sigma * Math.sqrt(2 * Math.PI))) * Math.exp(-0.5 * ((m - par.value.mu) / par.value.sigma) ** 2)
const background = (m) => par.value.a * (m - data.value.ref) + par.value.b
const expected = (m) => peak(m) + background(m)
const pulls = computed(() => bins.value.centres.map((m, i) => (bins.value.counts[i] - expected(m)) / Math.sqrt(Math.max(bins.value.counts[i], 1))))
const chi2 = computed(() => pulls.value.reduce((s, v) => s + v * v, 0))
const stats = computed(() => {
  const p = pulls.value
  let top = 0
  p.forEach((v, i) => { if (Math.abs(v) > Math.abs(p[top])) top = i })
  return { in1: p.filter((v) => Math.abs(v) <= 1).length, in2: p.filter((v) => Math.abs(v) <= 2).length, lo: Math.min(...p), hi: Math.max(...p), top }
})

// ---- the histogram and the model ----------------------------------------------------------------
const MARGIN = { l: 62, r: 14 }
const box = usePlotBox()
const ax = useAxis(() => {
  const top = Math.max(...bins.value.counts.map((c) => c + Math.sqrt(c)))
  const step = niceStep(top, 4)
  return {
    x: { min: bins.value.lo, max: bins.value.hi, step: 20, minor: 2, label: false },
    y: { min: 0, max: Math.ceil((top * 1.02) / step) * step, step, minor: 2, label: `candidates per ${fmt(bins.value.width)} MeV/*c*^2` },
    margin: MARGIN,
  }
}, box)
const points = computed(() => bins.value.centres.map((m, i) => {
  const c = bins.value.counts[i]
  const r = Math.sqrt(c)
  return { i, x: ax.value.x(m), y: ax.value.y(c), lo: ax.value.y(c - r), hi: ax.value.y(c + r) }
}))
const modelPath = computed(() => pathOf(ax.value, expected, bins.value.lo, bins.value.hi, 360))
const linePath = computed(() => pathOf(ax.value, background, bins.value.lo, bins.value.hi, 2))
const legend = computed(() => {
  const out = [{ kind: 'model', text: line.value ? 'model: line + Gaussian' : 'model: Gaussian only' }]
  if (line.value) out.push({ kind: 'line', text: 'its background line' })
  return out.map((e, i) => ({ ...e, y: ax.value.box.t + 17 + 19 * i }))
})

// ---- the pulls ----------------------------------------------------------------------------------
const box2 = usePlotBox()
// The range of the pulls' axis: 1.8 times the largest pull at least, which leaves room past the
// longest stem for its number; ± 5.5 with marks every 2 while that is enough, then the smallest
// of 1.5, 2 or 2.5 steps of 1, 2 or 5 times a power of ten (at most two marks each side of 0).
function pullRange(reach) {
  const need = 1.8 * reach
  if (!(need > 5.5) || !Number.isFinite(need)) return { top: 5.5, step: 2 }
  for (let p = 1; ; p *= 10) {
    for (const m of [1, 2, 5]) {
      const step = m * p
      for (const k of [1.5, 2, 2.5]) if (k * step >= need) return { top: k * step, step }
    }
  }
}
const ax2 = useAxis(() => {
  const { top, step } = pullRange(Math.max(Math.abs(stats.value.lo), Math.abs(stats.value.hi)))
  return {
    x: { min: bins.value.lo, max: bins.value.hi, step: 20, minor: 2, label: '*m*(K^−π^+) (MeV/*c*^2)' },
    y: { min: -top, max: top, step, minor: 2, label: 'pull' },
    margin: { ...MARGIN, t: 6 },
  }
}, box2)
const stems = computed(() => bins.value.centres.map((m, i) => ({ i, x: ax2.value.x(m), y: ax2.value.y(pulls.value[i]), top: i === stats.value.top })))
const guide = (v) => ax2.value.y(v)
// the largest pull's number: past the end of its stem (above a positive one, below a negative
// one), clear of the other stems and of the lines at ± 2; printed as in the readout; kept
// inside the frame at the first and the last bins
const pullText = (v, sign = false) => fmt(v, { digits: Math.abs(v) < 10 ? 2 : 1, sign })
const topStem = computed(() => {
  const s = stems.value[stats.value.top]
  const v = pulls.value[stats.value.top]
  const text = pullText(v, true)
  const half = text.length * 3.6 + 2
  const b = ax2.value.box
  return { x: Math.min(b.r - half, Math.max(b.l + half, s.x)), y: s.y + (v > 0 ? -11 : 11), text }
})

// ---- controls -----------------------------------------------------------------------------------
function setModel(id) {
  state.model = id
  state.N = null; state.mu = null; state.sigma = null; state.a = null; state.b = null
}
function toBest() { state.N = null; state.mu = null; state.sigma = null; state.a = null; state.b = null }
const readout = computed(() => {
  const s = stats.value
  const n = pulls.value.length
  const out = [
    // short labels: the label column leaves the values their width (the mass with its ± is the longest)
    { label: '*χ*^2, degrees of freedom', value: `${fmt(chi2.value, { digits: chi2.value < 1000 ? 1 : 0 })}, ${fmt(best.value.ndf)}`, tone: 'accent' },
    { label: 'pulls within ± 1, ± 2', value: `${fmt(s.in1)}, ${fmt(s.in2)} of ${fmt(n)}` },
    { label: 'pulls from, to', value: `${pullText(s.lo)}, ${pullText(s.hi, true)}` },
  ]
  if (atBest.value) {
    const e = best.value.errors
    out.push({ label: 'best fit: *N*_{sig}', value: pm(best.value.N, e[0]) })
    out.push({ label: '*μ* (MeV/*c*^2)', value: pm(best.value.mu, e[1]) })
    if (line.value) out.push({ label: 'world average', value: `${fmt(data.value.reference.mass, { digits: 2 })} ± ${fmt(data.value.reference.err, { digits: 2 })}`, tone: 'dim' })
    out.push({ label: '*σ* (MeV/*c*^2)', value: pm(best.value.sigma, e[2]) })
    if (!line.value) out.push({ label: 'candidates in the 45 bins', value: fmt(bins.value.counts.reduce((a, c) => a + c, 0)), tone: 'dim' })
  }
  return out
})
const label = computed(() => (ready.value ? `the 45 bins with the model at N_sig ${fmt(par.value.N, { digits: 0 })}, mu ${fmt(par.value.mu, { digits: 2 })}, sigma ${fmt(par.value.sigma, { digits: 2 })}: chi-squared ${fmt(chi2.value, { digits: 1 })}` : ''))
</script>

<template>
  <DemoFrame class="pkf" :ready="ready" side="19rem" :instruction="instruction">
    <template #plot>
      <div class="pkf-stack">
        <DemoPlot v-slot="{ id }" :box="box" :label="label">
          <template v-if="ax.ready">
            <g :clip-path="`url(#${id})`">
              <path v-if="line" class="pkf-line" :d="linePath" />
              <path class="pkf-model" :d="modelPath" />
              <g v-for="p in points" :key="p.i">
                <line class="dm-bar" :x1="p.x" :x2="p.x" :y1="p.lo" :y2="p.hi" />
                <circle class="dm-point" :cx="p.x" :cy="p.y" r="2.6" />
              </g>
            </g>
            <g v-for="e in legend" :key="e.kind">
              <path :class="e.kind === 'model' ? 'pkf-model' : 'pkf-line'" :d="`M${ax.box.r - 34} ${e.y}h24`" />
              <text class="dm-text dm-halo" :x="ax.box.r - 40" :y="e.y" dy="0.33em" text-anchor="end">{{ e.text }}</text>
            </g>
          </template>
          <DemoAxes :axis="ax" :clip="id" />
        </DemoPlot>
        <DemoPlot v-slot="{ id }" :box="box2" label="the 45 pulls">
          <template v-if="ax2.ready">
            <g :clip-path="`url(#${id})`">
              <line class="dm-ref-solid" :x1="ax2.box.l" :x2="ax2.box.r" :y1="guide(0)" :y2="guide(0)" />
              <line class="dm-ref" :x1="ax2.box.l" :x2="ax2.box.r" :y1="guide(2)" :y2="guide(2)" />
              <line class="dm-ref" :x1="ax2.box.l" :x2="ax2.box.r" :y1="guide(-2)" :y2="guide(-2)" />
              <g v-for="s in stems" :key="s.i" :class="s.top ? 'pkf-top' : 'pkf-stem'">
                <line :x1="s.x" :x2="s.x" :y1="guide(0)" :y2="s.y" />
                <circle :cx="s.x" :cy="s.y" r="2.6" />
              </g>
              <text class="pkf-top-text dm-halo" :x="topStem.x" :y="topStem.y" text-anchor="middle" dy="0.33em">{{ topStem.text }}</text>
            </g>
          </template>
          <DemoAxes :axis="ax2" :clip="id" />
        </DemoPlot>
      </div>
    </template>
    <template #controls>
      <div class="pkf-sliders">
        <DemoSlider v-model="sN" label="*N*_{sig}" :min="0" :max="line ? 30000 : 120000" :step="line ? 10 : 50" :format="{ digits: 0 }" />
        <DemoSlider v-model="sMu" label="*μ*" :min="1850" :max="1880" :step="0.01" :format="{ digits: 2 }" />
        <DemoSlider v-model="sSigma" label="*σ*" :min="3" :max="line ? 15 : 45" :step="0.01" :format="{ digits: 2 }" />
        <DemoSlider v-if="line" v-model="sB" label="*b*" :min="1000" :max="1800" :step="1" :format="{ digits: 0 }" />
        <DemoSlider v-if="line" v-model="sA" label="*a*" :min="-5" :max="5" :step="0.01" :format="{ digits: 2 }" />
      </div>
      <DemoButtons :buttons="[{ id: 'line', label: 'with background' }, { id: 'gauss', label: 'Gaussian only' }]" :active="state.model" @press="setModel" />
      <DemoButtons :buttons="[{ id: 'best', label: 'best fit' }]" :active="atBest ? 'best' : null" reset @press="toBest" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.pkf-stack { display: grid; grid-template-rows: minmax(0, 1.75fr) minmax(0, 1fr); gap: 0.4rem; min-width: 0; min-height: 0; }
.pkf-sliders { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: 0.9rem; row-gap: 0.2rem; }
.pkf-model { fill: none; stroke: var(--demo-c4); stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
.pkf-line { fill: none; stroke: var(--demo-c2); stroke-width: 1.8; stroke-dasharray: 6 4; }
.pkf-stem line { stroke: var(--fg); stroke-width: 1.2; }
.pkf-stem circle { fill: var(--fg); stroke: var(--bg); stroke-width: 1; }
.pkf-top line { stroke: var(--demo-c3); stroke-width: 1.6; }
.pkf-top circle { fill: var(--demo-c3); stroke: var(--bg); stroke-width: 1; }
.pkf-top-text { fill: var(--demo-c3); font-size: var(--fig-tick-label); }
</style>
