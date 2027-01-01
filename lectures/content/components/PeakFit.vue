<!--
  PeakFit — the 45 bins of the K⁻π⁺ mass with the model of the lecture, a
  Gaussian on a straight line, and under it the 45 pulls. The five numbers of
  the model are on sliders; χ² and the pulls follow.

    <PeakFit src="p11_peak" class="fig-fill mt-sm" />
    <PeakFit src="p11_peak" stages class="fig-fill mt-sm" />      opens on the line alone
    <PeakFit src="p11_peak" variants class="fig-fill mt-sm" />    the cross-check's five fits

  Props
    src        the data file: { bins: { lo, hi, centres, counts, width }, ref,
               best: { N_sig, mu, sigma, a, b, errors, chi2, ndf },
               gauss_only: { N, mu, sigma, errors, chi2, ndf }, reference,
               variants: [{ label, kind, bins: { lo, hi, width, centres, counts },
                            p, errors, chi2, ndf, pulls }] }
    model      "line" (a Gaussian on a line, shown first) or "gauss" (Gaussian only)
    stages     opens on the background line alone: the best fit's a and b, N_sig = 0,
               only the sliders of b and a. "add the Gaussian" goes to the best fit
               of the line with the Gaussian; from there all is as without the
               prop. "reset" returns to the line alone.
    variants   no sliders: one button per fit of `variants` (the first one is
               shown first, and is the one the others are compared with). The
               plot draws that fit's own bins, its model and its background;
               the pulls are its own. The x axis stays that of `bins` (1820 to
               1910), so a shorter range shows as shorter; the y label carries the
               bin width. The table gives N_sig and μ of the first fit and of the
               fit shown with their ±, how far the fit shown moved from the first
               one in units of the first one's ±, and the span of the fits pressed
               so far, as it is and in the same units. The column is 21rem wide
               (19rem otherwise), for the five buttons in three rows, and the
               pulls' panel takes 1 part in 2.35 of the height (1 in 2.75
               otherwise): under a two-line title and a caption it keeps the
               height it has on the other slide.
               With `variants`, `stages` and `model` are not read.
    instruction (its own line for each mode when left out), syncId

  The model, as the data script fits it (the Gaussian read at the bin's centre):
    g(s) = bin width ÷ (s √(2π)) × e^(−½ ((m − μ) ÷ s)²)
    expected(m) = N_sig × g(σ) + a (m − ref) + b
    pull_i = (n_i − expected_i) ÷ √n_i          χ² = Σ pull_i²
  and the variants' models by `kind`, with `p` in this order:
    gauss_line      [N_sig, μ, σ, a, b]             N_sig g(σ) + a (m − ref) + b
    gauss_parabola  [N_sig, μ, σ, a, b, c]          the same + c (m − ref)²
    two_gauss       [N_sig, μ, s1, s2, frac, a, b]  N_sig (frac g(s1) + (1 − frac) g(s2)) + a (m − ref) + b
  The background is the model without its Gaussians.
  Nothing is fitted in the browser: "best fit", each model's opening state and
  the five variants are the stored fits of
  figures/src/data2027/p11_11_a_signal_on_a_background.py (SciPy's curve_fit),
  with their ±; a slider moves one number away from them and the others
  stay. "Gaussian only" sets a = b = 0 and goes to that model's own best fit;
  its sliders of N_sig and σ run further (to 120 000 and 45), and the degrees
  of freedom are 45 − 3. The line alone of `stages` is not a fit (a and b are
  those of the line with the Gaussian), so it shows χ² without degrees of freedom.
  A variant's pulls and χ² are computed here from its `p`, as its curve is.

  Colours as in the week's figures: counts in the text colour, the model in
  the fourth series colour, the background (a line or a parabola) in the
  second (dashed), the bin with the largest pull in the third (the mark colour).

  Numbers checked (data2027/p11_peak.json; p11.json fit.*, gaussonly.*, var.*)
    best fit: N_sig 20 993 ± 276, μ 1864.472 ± 0.096, σ 7.645 ± 0.099, b 1414, a −1.51;
      χ² 53.4, 40 degrees of freedom; pulls within ± 1: 25, within ± 2: 42 of 45; from −1.93 to +2.91 (at 1863)
    μ = 1869.5, the rest at the best fit: χ² 2775; within ± 2: 23; pulls −17.6 to +14.3
    Gaussian only: N 97 599 ± 533, μ 1863.55 ± 0.17, σ 33.32 ± 0.26; χ² 4368 for 42;
      within ± 2: 5 of 45; pulls −12.0 to +23.0; the 45 bins hold 84 680 candidates
    stages, the line alone (b 1414, a −1.51, no Gaussian): χ² 10 453; pulls within ± 1: 11,
      within ± 2: 23 of 45; from −1.47 to +38.1, the largest in the bin at 1863 (then +36.5 at 1865,
      +35.3 at 1867); every bin from 1845 to 1885 above +2 (21 bins), from 1849 to 1881 above +5 (17)
      b = 1800: χ² 8629, pulls −11.9 to +31.7; b = 1000: χ² 21 207; a = +5: χ² 11 398; a = −5: χ² 10 687
      after "add the Gaussian": the best fit above, number for number
    variants (N_sig ± ; μ ± ; χ², degrees of freedom; bins; moved from "as fixed", the yield and
      the mass, in units of the ± of "as fixed", 276 and 0.096, as the table prints it)
      as fixed               20 993 ± 276; 1864.472 ± 0.096; 53.4, 40; 45 bins of 2; 0.0, 0.0
      range 1830–1900        20 653 ± 304; 1864.481 ± 0.099; 43.9, 30; 35 bins of 2; −1.2 (−340), +0.1 (+0.009)
      bins of 3 MeV/c²       21 017 ± 277; 1864.496 ± 0.097; 31.1, 25; 30 bins of 3; +0.1 (+24), +0.2 (+0.023)
      background a parabola  19 898 ± 418; 1864.462 ± 0.097; 43.3, 39; 45 bins of 2; −4.0 (−1094), −0.1 (−0.011)
      peak of two Gaussians  21 583 ± 358; 1864.449 ± 0.097; 37.4, 38; 45 bins of 2; +2.1 (+590), −0.2 (−0.023)
      all five pressed: the yields span 1685 (6.1 times 276), the masses 0.047 (0.5 times 0.096)
      largest pulls: +2.91 (1863), +2.80 (1863), −2.03 (1872.5), +2.62 (1863), +2.02 (1837)
      the stored pulls and χ² against those computed here from p: every pull within 0.0001
      (largest difference 0.00006, the parabola's c is stored to six decimals), χ² within 0.001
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
import { useAxis, usePlotBox, niceStep, pathOf } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, pm } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  model: { type: String, default: 'line' },
  stages: { type: Boolean, default: false },
  variants: { type: Boolean, default: false },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!(data.value?.bins && data.value?.best && data.value?.gauss_only && (!props.variants || data.value?.variants?.length)))
// a number is null until its slider is moved: the model's own best fit, exactly
// stage: 0 the line alone (only with `stages`), 1 the model on its sliders
// variant, seen: the fit shown and the fits pressed so far (only with `variants`)
const state = useDemoSync(`PeakFit${props.syncId}`, {
  model: props.model === 'gauss' ? 'gauss' : 'line', N: null, mu: null, sigma: null, a: null, b: null,
  stage: props.stages ? 0 : 1, variant: 0, seen: [0],
})

const variant = computed(() => (props.variants ? data.value.variants[state.variant] ?? data.value.variants[0] : null))
const lineAlone = computed(() => !props.variants && props.stages && state.stage === 0)
const frame = computed(() => data.value.bins)                       // the x axis of both plots
const bins = computed(() => variant.value?.bins ?? data.value.bins)
const line = computed(() => lineAlone.value || state.model === 'line')
const best = computed(() => {
  const d = data.value
  return line.value
    ? { N: d.best.N_sig, mu: d.best.mu, sigma: d.best.sigma, a: d.best.a, b: d.best.b, errors: d.best.errors, ndf: d.best.ndf }
    : { N: d.gauss_only.N, mu: d.gauss_only.mu, sigma: d.gauss_only.sigma, a: 0, b: 0, errors: d.gauss_only.errors, ndf: d.gauss_only.ndf }
})
const par = computed(() => ({
  N: lineAlone.value ? 0 : state.N ?? best.value.N,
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

// a Gaussian of N candidates, read at the bin's centre
const gauss = (m, N, mu, s, width) => ((N * width) / (s * Math.sqrt(2 * Math.PI))) * Math.exp(-0.5 * ((m - mu) / s) ** 2)
// the model by kind (the header): its peak and its background
const shape = computed(() => {
  const ref = data.value.ref
  const width = bins.value.width
  if (variant.value?.kind === 'two_gauss') {
    const [N, mu, s1, s2, frac, a, b] = variant.value.p
    return { peak: (m) => N * (frac * gauss(m, 1, mu, s1, width) + (1 - frac) * gauss(m, 1, mu, s2, width)), background: (m) => a * (m - ref) + b }
  }
  if (variant.value) {
    const [N, mu, sigma, a, b, c = 0] = variant.value.p
    return { peak: (m) => gauss(m, N, mu, sigma, width), background: (m) => a * (m - ref) + b + c * (m - ref) ** 2 }
  }
  const q = par.value
  return { peak: (m) => gauss(m, q.N, q.mu, q.sigma, width), background: (m) => q.a * (m - ref) + q.b }
})
const background = (m) => shape.value.background(m)
const expected = (m) => shape.value.peak(m) + shape.value.background(m)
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
    x: { min: frame.value.lo, max: frame.value.hi, step: 20, minor: 2, label: false },
    y: { min: 0, max: Math.ceil((top * 1.02) / step) * step, step, minor: 2, label: `candidates per ${fmt(bins.value.width)} MeV/*c*^2` },
    margin: MARGIN,
  }
}, box)
const points = computed(() => bins.value.centres.map((m, i) => {
  const c = bins.value.counts[i]
  const r = Math.sqrt(c)
  return { i, x: ax.value.x(m), y: ax.value.y(c), lo: ax.value.y(c - r), hi: ax.value.y(c + r) }
}))
const curved = computed(() => variant.value?.kind === 'gauss_parabola')
const modelPath = computed(() => pathOf(ax.value, expected, bins.value.lo, bins.value.hi, 360))
const linePath = computed(() => pathOf(ax.value, background, bins.value.lo, bins.value.hi, curved.value ? 90 : 2))
// a variant's legend: short, so that it stays clear of the peak's right side in the narrower plot
const KINDS = { gauss_line: 'line + Gaussian', gauss_parabola: 'parabola + Gaussian', two_gauss: 'line + two Gaussians' }
const legend = computed(() => {
  let out
  if (lineAlone.value) out = [{ kind: 'line', text: 'model: the line alone' }]
  else if (variant.value) out = [{ kind: 'model', text: KINDS[variant.value.kind] ?? KINDS.gauss_line }, { kind: 'line', text: 'its background' }]
  else {
    out = [{ kind: 'model', text: line.value ? 'model: line + Gaussian' : 'model: Gaussian only' }]
    if (line.value) out.push({ kind: 'line', text: 'its background line' })
  }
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
// In a panel too short for a number at every mark (under 13 px a mark), every second one is written.
const MARGIN2 = { ...MARGIN, t: 6, b: 46 }
const ax2 = useAxis(() => {
  const { top, step } = pullRange(Math.max(Math.abs(stats.value.lo), Math.abs(stats.value.hi)))
  const room = box2.h - MARGIN2.t - MARGIN2.b
  const y = { min: -top, max: top, step, minor: 2, label: 'pull' }
  if (room > 0 && (room * step) / (2 * top) < 13) y.format = (v) => (Math.round(v / step) % 2 ? '' : fmt(v))
  return {
    x: { min: frame.value.lo, max: frame.value.hi, step: 20, minor: 2, label: '*m*(K^−π^+) (MeV/*c*^2)' },
    y,
    margin: MARGIN2,
  }
}, box2)
const stems = computed(() => bins.value.centres.map((m, i) => ({ i, x: ax2.value.x(m), y: ax2.value.y(pulls.value[i]), top: i === stats.value.top })))
const guide = (v) => ax2.value.y(v)
// the largest pull's number: past the end of its stem (above a positive one, below a negative
// one), clear of the other stems and of the lines at ± 2; printed as in the readout; kept
// inside the frame at the first and the last bins, and at its top and bottom in a short panel
const pullText = (v, sign = false) => fmt(v, { digits: Math.abs(v) < 10 ? 2 : 1, sign })
const topStem = computed(() => {
  const s = stems.value[stats.value.top]
  const v = pulls.value[stats.value.top]
  const text = pullText(v, true)
  const half = text.length * 3.6 + 2
  const b = ax2.value.box
  return { x: Math.min(b.r - half, Math.max(b.l + half, s.x)), y: Math.min(b.b - 5, Math.max(b.t + 5, s.y + (v > 0 ? -11 : 11))), text }
})

// ---- controls -----------------------------------------------------------------------------------
function setModel(id) {
  state.model = id
  state.N = null; state.mu = null; state.sigma = null; state.a = null; state.b = null
}
function toBest() { state.N = null; state.mu = null; state.sigma = null; state.a = null; state.b = null }
function addGaussian() {
  setModel('line')
  state.stage = 1
}
// the unit as the axes write it
const variantButtons = computed(() => data.value.variants.map((v, i) => ({ id: i, label: String(v.label).replace(/MeV\/c²/g, 'MeV/*c*^2') })))
function pick(i) {
  state.variant = i
  if (!state.seen.includes(i)) state.seen = [...state.seen, i].sort((a, b) => a - b)
}
const hint = computed(() => {
  if (props.instruction) return props.instruction
  if (props.variants) return 'Press each fit and compare what moved with its ±.'
  if (lineAlone.value) return 'Say where the pulls will be largest, then add the Gaussian.'
  return 'Move a slider and watch the pulls.'
})

const readout = computed(() => {
  const s = stats.value
  const n = pulls.value.length
  const chi = fmt(chi2.value, { digits: chi2.value < 1000 ? 1 : 0 })
  if (variant.value) return [{ label: '*χ*^2, degrees of freedom', value: `${chi}, ${fmt(variant.value.ndf)}` }]
  const out = [
    // short labels: the label column leaves the values their width (the mass with its ± is the longest)
    lineAlone.value
      ? { label: '*χ*^2 of the line alone', value: chi, tone: 'accent' }
      : { label: '*χ*^2, degrees of freedom', value: `${chi}, ${fmt(best.value.ndf)}`, tone: 'accent' },
    { label: 'pulls within ± 1, ± 2', value: `${fmt(s.in1)}, ${fmt(s.in2)} of ${fmt(n)}` },
    { label: 'pulls from, to', value: `${pullText(s.lo)}, ${pullText(s.hi, true)}` },
  ]
  if (lineAlone.value) out.push({ label: 'largest pull at (MeV/*c*^2)', value: fmt(bins.value.centres[s.top]) })
  else if (atBest.value) {
    const e = best.value.errors
    out.push({ label: 'best fit: *N*_{sig}', value: pm(best.value.N, e[0]) })
    out.push({ label: '*μ* (MeV/*c*^2)', value: pm(best.value.mu, e[1]) })
    if (line.value) out.push({ label: 'world average', value: `${fmt(data.value.reference.mass, { digits: 2 })} ± ${fmt(data.value.reference.err, { digits: 2 })}`, tone: 'dim' })
    out.push({ label: '*σ* (MeV/*c*^2)', value: pm(best.value.sigma, e[2]) })
    if (!line.value) out.push({ label: 'candidates in the 45 bins', value: fmt(bins.value.counts.reduce((a, c) => a + c, 0)), tone: 'dim' })
  }
  return out
})
// the variants' table: the yield and the mass (the first two numbers of every kind) of the first
// fit and of the fit shown, each printed to the decimals of the first fit's ± (two significant
// digits, as pm() prints it); how far the fit shown moved, in units of that ±; the span of the fits
// pressed so far, as it is and in the same units
const cross = computed(() => {
  if (!variant.value) return null
  const all = data.value.variants
  const first = all[0]
  const here = variant.value
  const col = (j) => {
    const unit = first.errors[j]
    const d = Math.max(0, 1 - Math.floor(Math.log10(Math.abs(unit))))
    const seen = state.seen.map((i) => all[i]?.p[j]).filter(Number.isFinite)
    const span = Math.max(...seen) - Math.min(...seen)
    return [
      fmt(first.p[j], { digits: d }), fmt(unit, { digits: d }),
      fmt(here.p[j], { digits: d }), fmt(here.errors[j], { digits: d }),
      fmt((here.p[j] - first.p[j]) / unit, { digits: 1, sign: true }),
      fmt(span, { digits: d }), fmt(span / unit, { digits: 1 }),
    ]
  }
  const N = col(0)
  const mu = col(1)
  const labels = [first.label, 'its ±', 'this fit', 'its ±', `shift ÷ ± of ${first.label}`, `span, ${fmt(state.seen.length)} of ${fmt(all.length)} pressed`, `span ÷ ± of ${first.label}`]
  return labels.map((label, i) => ({ i, label, N: N[i], mu: mu[i], on: i === 4, sub: i === 1 || i === 3, rule: i === 2 || i === 4 || i === 5 }))
})
const label = computed(() => {
  if (!ready.value) return ''
  const chi = `chi-squared ${fmt(chi2.value, { digits: 1 })}`
  const n = fmt(pulls.value.length)
  if (variant.value) return `the ${n} bins of the fit "${variant.value.label}" with its model: ${chi}`
  if (lineAlone.value) return `the ${n} bins with the background line alone: ${chi}`
  return `the ${n} bins with the model at N_sig ${fmt(par.value.N, { digits: 0 })}, mu ${fmt(par.value.mu, { digits: 2 })}, sigma ${fmt(par.value.sigma, { digits: 2 })}: ${chi}`
})
</script>

<template>
  <DemoFrame class="pkf" :ready="ready" :side="variants ? '21rem' : '19rem'" :instruction="hint">
    <template #plot>
      <div class="pkf-stack" :class="{ 'pkf-stack-even': variants }">
        <DemoPlot v-slot="{ id }" :box="box" :label="label">
          <template v-if="ax.ready">
            <g :clip-path="`url(#${id})`">
              <path v-if="line || variant" class="pkf-line" :d="linePath" />
              <path v-if="!lineAlone" class="pkf-model" :d="modelPath" />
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
        <DemoPlot v-slot="{ id }" :box="box2" :label="`the ${fmt(pulls.length)} pulls`">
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
      <DemoButtons v-if="variant" :buttons="variantButtons" :active="state.variant" reset @press="pick" @reset="state.$reset()" />
      <template v-else>
        <div class="pkf-sliders">
          <DemoSlider v-if="!lineAlone" v-model="sN" label="*N*_{sig}" :min="0" :max="line ? 30000 : 120000" :step="line ? 10 : 50" :format="{ digits: 0 }" />
          <DemoSlider v-if="!lineAlone" v-model="sMu" label="*μ*" :min="1850" :max="1880" :step="0.01" :format="{ digits: 2 }" />
          <DemoSlider v-if="!lineAlone" v-model="sSigma" label="*σ*" :min="3" :max="line ? 15 : 45" :step="0.01" :format="{ digits: 2 }" />
          <DemoSlider v-if="line" v-model="sB" label="*b*" :min="1000" :max="1800" :step="1" :format="{ digits: 0 }" />
          <DemoSlider v-if="line" v-model="sA" label="*a*" :min="-5" :max="5" :step="0.01" :format="{ digits: 2 }" />
        </div>
        <DemoButtons v-if="lineAlone" :buttons="[{ id: 'add', label: 'add the Gaussian' }]" reset @press="addGaussian" @reset="state.$reset()" />
        <template v-else>
          <DemoButtons :buttons="[{ id: 'line', label: 'with background' }, { id: 'gauss', label: 'Gaussian only' }]" :active="state.model" @press="setModel" />
          <DemoButtons :buttons="[{ id: 'best', label: 'best fit' }]" :active="atBest ? 'best' : null" reset @press="toBest" @reset="state.$reset()" />
        </template>
      </template>
    </template>
    <template #readout>
      <DemoReadout :rows="readout">
        <table v-if="cross" class="demo-table pkf-table">
          <thead>
            <tr><th /><th><DemoSym text="*N*_{sig}" /></th><th><DemoSym text="*μ* (MeV/*c*^2)" /></th></tr>
          </thead>
          <tbody>
            <tr v-for="r in cross" :key="r.i" :class="{ on: r.on, 'pkf-sub': r.sub, 'pkf-rule': r.rule }"><td>{{ r.label }}</td><td>{{ r.N }}</td><td>{{ r.mu }}</td></tr>
          </tbody>
        </table>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.pkf-stack { display: grid; grid-template-rows: minmax(0, 1.75fr) minmax(0, 1fr); gap: 0.4rem; min-width: 0; min-height: 0; }
/* the variants' slide has a caption under the demo: the pulls keep the height they have without one */
.pkf-stack-even { grid-template-rows: minmax(0, 1.35fr) minmax(0, 1fr); }
.pkf-sliders { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); column-gap: 0.9rem; row-gap: 0.2rem; }
.pkf-model { fill: none; stroke: var(--demo-c4); stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
.pkf-line { fill: none; stroke: var(--demo-c2); stroke-width: 1.8; stroke-dasharray: 6 4; }
.pkf-stem line { stroke: var(--fg); stroke-width: 1.2; }
.pkf-stem circle { fill: var(--fg); stroke: var(--bg); stroke-width: 1; }
.pkf-top line { stroke: var(--demo-c3); stroke-width: 1.6; }
.pkf-top circle { fill: var(--demo-c3); stroke: var(--bg); stroke-width: 1; }
.pkf-top-text { fill: var(--demo-c3); font-size: var(--fig-tick-label); }
/* a symbol in a button's label (the c of MeV/c²) does not make its button taller than the others */
.pkf :deep(.demo-btn .dm-i) { line-height: 0; }
/* seven rows under a two-line title: the rows a little closer (the theme gives a cell 1.4) */
.pkf .pkf-table th,
.pkf .pkf-table td { line-height: 1.3; }
.pkf .pkf-table td + td { color: var(--fg); }
.pkf .pkf-table tr.pkf-sub td + td { color: var(--fg-2); }
.pkf .pkf-table tr.pkf-sub td:first-child { padding-left: 0.7rem; }
.pkf .pkf-table tr.pkf-rule td { border-top: 1px solid var(--hair); }
.pkf .pkf-table tr.on td + td { color: var(--accent); }
</style>
