<!--
  ClosureTest — the fit run on generated histograms whose yield is known: one
  sample with its fit at the left, the yields found so far at the right, with
  the planted yield as a line.

    <ClosureTest src="p11_closure" :planted="20000" peak="one" class="fig-fill mt-sm" />

  Props
    src        the data file: { centres, line, bin_width, ref, mu, sigma,
               planted: { "20000": { counts, as_fixed, gauss_only } },
               two_widths: { "20000": { sigmas, shares, counts, as_fixed, gauss_only } } }
               counts: 200 samples of 45 bins; as_fixed: for each sample
               [found, its ±, μ, σ, χ², a, b]; gauss_only: [found, its ±, μ, σ, χ²]
    planted    the planted yield (a key of the file: 20000)
    peak       the planted peak shown first: "one" width or "two" widths
    procedure  the fit shown first: "fixed" (a Gaussian on a line, as fixed
               for the file) or "gauss" (Gaussian only)
    instruction, syncId

  Nothing is drawn or fitted in the browser: samples and fits are those of
  figures/src/data2027/p11_11_a_signal_on_a_background.py (numpy
  default_rng(11); SciPy's curve_fit), so the slide, the seminar's
  closure.py and the demo show the same run. "another sample" shows the next
  of the 200; "200 samples" runs to the last. A change of the planted peak or
  of the procedure starts again at sample 1.

  Printed: the planted yield; this sample's found yield ± its uncertainty;
  over the samples so far their mean, their scatter (standard deviation with
  N − 1) and how many lie within one of their own ± of the planted yield.

  Colours as in the week's figures: the model in the fourth series colour,
  its background line in the second (dashed), the planted yield in the first
  (the signal), the sample shown in the third.

  Numbers checked (data2027/p11_closure.json; p11.json closure20000.*, closure2w20000.*)
    one width, as fixed: sample 1 19 809 ± 273, 2: 19 928 ± 274, 3: 20 021 ± 277;
      200: mean 20 001, scatter 259, 139 within one ±
    two widths (5.13 and 8.87 MeV/c², 24% and 76%), as fixed: sample 1 19 254 ± 272;
      200: mean 19 442, scatter 276, 31 within one ±
    one width, Gaussian only: sample 1 97 772 ± 572; 200: mean 98 125, 0 within one ±
    two widths, Gaussian only: sample 1 98 473 ± 578; 200: mean 98 835, 0 within one ±
-->
<script setup>
import { computed, onBeforeUnmount, ref } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep, pathOf } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { sd, mean } from 'slidev-addon-course/demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  planted: { type: Number, default: 20000 },
  peak: { type: String, default: 'one' },
  procedure: { type: String, default: 'fixed' },
  instruction: { type: String, default: 'Draw another sample and compare found with planted.' },
  syncId: { type: String, default: '' },
})

const RUN_MS = 2500
const data = useData(() => props.src)
const state = useDemoSync(`ClosureTest${props.syncId}`, { peak: props.peak === 'two' ? 'two' : 'one', proc: props.procedure === 'gauss' ? 'gauss' : 'fixed', k: 1 })

const key = computed(() => String(props.planted))
const set = computed(() => (state.peak === 'two' ? data.value?.two_widths : data.value?.planted)?.[key.value] ?? null)
const ready = computed(() => !!(set.value?.counts?.length && data.value?.planted?.[key.value] && data.value?.two_widths?.[key.value]))
const gaussOnly = computed(() => state.proc === 'gauss')
const fits = computed(() => (gaussOnly.value ? set.value.gauss_only : set.value.as_fixed))
const nSamples = computed(() => set.value.counts.length)
const k = computed(() => Math.min(nSamples.value, Math.max(1, state.k)))
const counts = computed(() => set.value.counts[k.value - 1])
const fit = computed(() => {
  const [found, err, mu, sigma, , a = 0, b = 0] = fits.value[k.value - 1]
  return { found, err, mu, sigma, a, b }
})
const centres = computed(() => data.value.centres)
const width = computed(() => data.value.bin_width)
const soFar = computed(() => {
  const rows = fits.value.slice(0, k.value)
  const found = rows.map((r) => r[0])
  return {
    mean: mean(found),
    scatter: sd(found),
    within: rows.filter((r) => Math.abs(r[0] - props.planted) <= r[1]).length,
  }
})

// ---- the sample and its fit ---------------------------------------------------------------------
const background = (m) => fit.value.a * (m - data.value.ref) + fit.value.b
const model = (m) => ((fit.value.found * width.value) / (fit.value.sigma * Math.sqrt(2 * Math.PI))) * Math.exp(-0.5 * ((m - fit.value.mu) / fit.value.sigma) ** 2) + background(m)
const xLo = computed(() => centres.value[0] - width.value / 2)
const xHi = computed(() => centres.value[centres.value.length - 1] + width.value / 2)
const box = usePlotBox()
const ax = useAxis(() => {
  let top = 0
  for (const row of set.value.counts) for (const c of row) top = Math.max(top, c + Math.sqrt(c))
  const step = niceStep(top, 4)
  return {
    x: { min: xLo.value, max: xHi.value, step: 30, minor: 3, label: '*m*(K^−π^+) (MeV/*c*^2)' },
    y: { min: 0, max: Math.ceil((top * 1.02) / step) * step, step, minor: 2, label: `candidates per ${fmt(width.value)} MeV/*c*^2` },
    margin: { l: 62 },
  }
}, box)
const points = computed(() => centres.value.map((m, i) => {
  const c = counts.value[i]
  const r = Math.sqrt(c)
  return { i, x: ax.value.x(m), y: ax.value.y(c), lo: ax.value.y(c - r), hi: ax.value.y(c + r) }
}))
const modelPath = computed(() => pathOf(ax.value, model, xLo.value, xHi.value, 300))
const linePath = computed(() => pathOf(ax.value, background, xLo.value, xHi.value, 2))

// ---- the yields found so far --------------------------------------------------------------------
const hist = computed(() => {
  const all = fits.value.map((r) => r[0])
  let lo = Math.min(...all)
  let hi = Math.max(...all)
  // the planted yield is on the axis where it lies near the yields found
  const near = props.planted > lo - (hi - lo) && props.planted < hi + (hi - lo)
  if (near) { lo = Math.min(lo, props.planted); hi = Math.max(hi, props.planted) }
  const w = niceStep(hi - lo, 12)
  const start = Math.floor(lo / w) * w - w
  const n = Math.ceil((hi - start) / w + 1e-9) + 1
  const bin = (v) => Math.min(n - 1, Math.max(0, Math.floor((v - start) / w + 1e-9)))
  const full = new Array(n).fill(0)
  for (const v of all) full[bin(v)] += 1
  const now = new Array(n).fill(0)
  for (const v of all.slice(0, k.value)) now[bin(v)] += 1
  return { start, w, n, end: start + n * w, top: Math.max(...full), now, near }
})
const box2 = usePlotBox()
const ax2 = useAxis(() => {
  const h = hist.value
  const step = niceStep(h.top * 1.3, 4)
  return {
    x: { min: h.start, max: h.end, step: niceStep(h.end - h.start, h.end >= 1e5 ? 2 : 3), minor: 2, label: 'found *N*_{sig}' },
    y: { min: 0, max: Math.ceil((h.top * 1.3) / step) * step, step, minor: 2, label: 'samples' },
    margin: { l: 48 },
  }
}, box2)
const rects = computed(() => {
  const A = ax2.value
  const h = hist.value
  return h.now.map((c, i) => {
    const x = A.x(h.start + i * h.w)
    return { i, x, w: A.x(h.start + (i + 1) * h.w) - x, y: A.y(c), h: A.y(0) - A.y(c) }
  }).filter((r) => r.h > 0)
})
const plantedX = computed(() => (hist.value.near ? ax2.value.x(props.planted) : null))
// this sample: its found yield with its ±, above the bars
const mark = computed(() => {
  const A = ax2.value
  const y = A.box.t + 0.13 * A.box.h
  return { x: A.x(fit.value.found), lo: A.x(fit.value.found - fit.value.err), hi: A.x(fit.value.found + fit.value.err), y }
})

// ---- controls -----------------------------------------------------------------------------------
const running = ref(false)
let raf = 0
let t0 = 0
let from = 1
function stop() { if (raf) cancelAnimationFrame(raf); raf = 0; running.value = false }
function frame(now) {
  const u = Math.min(1, (now - t0) / RUN_MS)
  const next = Math.round(from + (nSamples.value - from) * u)
  if (next !== state.k) state.k = next
  if (u >= 1) { stop(); return }
  raf = requestAnimationFrame(frame)
}
function setPeak(id) { stop(); state.peak = id; state.k = 1 }
function setProc(id) { stop(); state.proc = id; state.k = 1 }
function act(id) {
  stop()
  if (id === 'next') { state.k = k.value < nSamples.value ? k.value + 1 : 1; return }
  if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { state.k = nSamples.value; return }
  from = k.value >= nSamples.value ? 1 : k.value
  state.k = from
  t0 = performance.now()
  running.value = true
  raf = requestAnimationFrame(frame)
}
function reset() { stop(); state.$reset() }
onBeforeUnmount(stop)

const unit = 'MeV/*c*^2'
const peakText = computed(() => {
  const two = data.value.two_widths[key.value]
  return state.peak === 'two'
    ? `widths ${fmt(two.sigmas[0], { digits: 2 })} (${fmt(100 * two.shares[0], { digits: 0, unit: '%' })}) and ${fmt(two.sigmas[1], { digits: 2 })} (${fmt(100 * two.shares[1], { digits: 0, unit: '%' })})`
    : `one width, ${fmt(data.value.sigma, { digits: 2 })} ${unit}`
})
const readout = computed(() => {
  const s = soFar.value
  const out = [
    { wide: peakText.value, tone: 'dim' },
    { label: 'planted *N*_{sig}', value: fmt(props.planted) },
    { label: `found, sample ${fmt(k.value)}`, value: `${fmt(fit.value.found, { digits: 0 })} ± ${fmt(fit.value.err, { digits: 0 })}`, tone: 'accent' },
  ]
  if (k.value > 1) {
    out.push({ label: `samples 1 to ${fmt(k.value)}: mean`, value: fmt(s.mean, { digits: 0 }) })
    out.push({ label: 'scatter', value: fmt(s.scatter, { digits: 0 }) })
  }
  out.push({ label: 'within one ± of planted', value: `${fmt(s.within)} of ${fmt(k.value)}` })
  return out
})
const tag = computed(() => `simulated: sample ${k.value} of ${nSamples.value}`)
const label = computed(() => (ready.value ? `sample ${k.value}: found ${fmt(fit.value.found, { digits: 0 })} where ${fmt(props.planted)} were planted` : ''))
</script>

<template>
  <DemoFrame class="clt" :ready="ready" side="17.5rem" cols="1.3fr 1fr" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <path v-if="!gaussOnly" class="clt-line" :d="linePath" />
            <path class="clt-model" :d="modelPath" />
            <g v-for="p in points" :key="p.i">
              <line class="dm-bar" :x1="p.x" :x2="p.x" :y1="p.lo" :y2="p.hi" />
              <circle class="dm-point" :cx="p.x" :cy="p.y" r="2.4" />
            </g>
            <text class="dm-text-dim dm-halo" :x="ax.box.l + 10" :y="ax.box.t + 17">{{ tag }}</text>
          </g>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
      <DemoPlot v-slot="{ id }" :box="box2" label="the yields found so far">
        <template v-if="ax2.ready">
          <g :clip-path="`url(#${id})`">
            <rect v-for="r in rects" :key="r.i" class="clt-bar" :x="r.x" :y="r.y" :width="r.w" :height="r.h" />
            <template v-if="plantedX != null">
              <line class="clt-planted" :x1="plantedX" :x2="plantedX" :y1="ax2.box.t" :y2="ax2.box.b" />
            </template>
            <g class="clt-mark">
              <line :x1="mark.lo" :x2="mark.hi" :y1="mark.y" :y2="mark.y" />
              <line :x1="mark.lo" :x2="mark.lo" :y1="mark.y - 4" :y2="mark.y + 4" />
              <line :x1="mark.hi" :x2="mark.hi" :y1="mark.y - 4" :y2="mark.y + 4" />
              <circle :cx="mark.x" :cy="mark.y" r="3.4" />
            </g>
          </g>
          <text v-if="plantedX != null" class="clt-planted-text dm-halo" :x="plantedX + (plantedX > ax2.box.l + ax2.box.w * 0.6 ? -6 : 6)" :y="ax2.box.t + 17" :text-anchor="plantedX > ax2.box.l + ax2.box.w * 0.6 ? 'end' : 'start'">planted</text>
          <text v-else class="clt-planted-text dm-halo" :x="ax2.box.l + 8" :y="ax2.box.t + 17">← planted {{ fmt(planted) }}</text>
        </template>
        <DemoAxes :axis="ax2" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons label="planted peak" :buttons="[{ id: 'one', label: 'one width' }, { id: 'two', label: 'two widths' }]" :active="state.peak" @press="setPeak" />
      <DemoButtons label="fit" :buttons="[{ id: 'fixed', label: 'as fixed' }, { id: 'gauss', label: 'Gaussian only' }]" :active="state.proc" @press="setProc" />
      <DemoButtons :buttons="[{ id: 'next', label: 'another sample' }, { id: 'run', label: `${fmt(nSamples)} samples` }]" :active="running ? 'run' : null" reset @press="act" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.clt-model { fill: none; stroke: var(--demo-c4); stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
.clt-line { fill: none; stroke: var(--demo-c2); stroke-width: 1.8; stroke-dasharray: 6 4; }
.clt-bar { fill: color-mix(in srgb, var(--fg) 30%, transparent); stroke: var(--fg); stroke-width: 1; }
.clt-planted { stroke: var(--demo-c1); stroke-width: 2.2; }
.clt-planted-text { fill: var(--demo-c1); font-size: var(--fig-tick-label); }
.clt-mark line { stroke: var(--demo-c3); stroke-width: 1.8; }
.clt-mark circle { fill: var(--demo-c3); stroke: var(--bg); stroke-width: 1.5; }
</style>
