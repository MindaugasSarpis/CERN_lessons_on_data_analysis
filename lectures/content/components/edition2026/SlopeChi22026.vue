<!--
  SlopeChi2 — χ² around its minimum: move the slope, the intercept follows,
  and χ² rises as a parabola; where it has risen by 1 lies one σ of the slope.

    <SlopeChi2 />                          starts at the best slope, −0.56 °C per decade
    <SlopeChi2 :slope="0" />               starts at the slope shown first (°C per decade)
    <SlopeChi2 class="fig-fill mt-sm" />   on a `class: fill` slide: takes the rest of it
    <SlopeChi2 sync-id="b" />              two on one slide need different ids

  Props: slope (°C per decade, −2.5 to 1.5; null = the best slope), src,
  sigma, x0, syncId.

  Left: the ten yearly means with ± σ error bars, the line y = a·x + b for the
  chosen slope a with its own best intercept b (the line through the mean
  point, b = ȳ − a·x̄), and the best line faint. Right: χ² of that line against
  the slope in °C per decade, the parabola
      χ²(a) = χ²min + (a − â)² · Σ(xᵢ − x̄)² / σ²,
  the dot at the chosen slope, the lines χ²min and χ²min + 1, the interval
  â ± σa where they meet, and the line of no trend (a = 0) dashed. Drag on the
  right plot or the slider (steps of 0.01 °C per decade); the buttons glide
  to the best slope, to â − σa and â + σa (exact, so χ² − χ²min reads 1.00),
  and to no trend. The readout: a, its b, χ², χ² − χ²min = n², n σ.

  Numbers (x = year − 2016, σ = 0.70 for each year, Σ(xᵢ − x̄)² = 82.5):
  best a = −0.0555 °C a year = −0.555 °C per decade, b = 7.41 °C, χ²min =
  8.565 (8.56 on the slides); σa = 0.70 / √82.5 = 0.0771 °C a year = 0.771
  °C per decade, so χ² = 9.56 at −1.326 and +0.215; a = 0: b = 7.16 (the
  mean), χ² = 9.08, χ² − χ²min = 0.52 = 0.72², 0.72 σ. These are the numbers
  of the slides "χ² Around Its Minimum" and "Ten Years Cannot Show This Trend"
  (figures/src: viz_fitting_chi2_slope.svg, viz_fitting_band.svg).

  Data: public/data/yearly_means.json (figures/src/interactive_data.py), as
  FitLine.vue loads it. In presenter mode the audience window follows the
  presenter's slope (BroadcastChannel, same browser), as FitLine.vue does.
  The plots have the look of the static figures (./figure-look/figure-look.css:
  STIX type, a closed frame, ticks pointing in on all four sides); the
  controls keep the slides' type.
-->
<script>
// Module scope (runs once per page): one fetch of a file for every component.
const files = new Map()
function fetchJSON(url) {
  if (!files.has(url)) {
    files.set(url, fetch(url).then((r) => {
      if (!r.ok) throw new Error(`${url}: HTTP ${r.status}`)
      return r.json()
    }))
  }
  return files.get(url)
}
// toFixed with a real minus sign and never "−0.00".
function fmt(v, d) {
  const s = Number(v).toFixed(d)
  return (/^-0\.?0*$/.test(s) ? s.slice(1) : s).replace('-', '−')
}
</script>

<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import '../figure-look/figure-look.css'

const props = defineProps({
  // The slope shown first, °C per decade (null = the best slope).
  slope: { type: Number, default: null },
  src: { type: String, default: 'data/yearly_means.json' },
  // σ of every yearly mean, °C.
  sigma: { type: Number, default: 0.7 },
  // x = year − x0, so b is the line in the year x0.
  x0: { type: Number, default: 2016 },
  // Two SlopeChi2 on one slide need different ids (presenter ↔ audience sync).
  syncId: { type: String, default: '' },
})

const A_MIN = -2.5                      // °C per decade
const A_MAX = 1.5
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v))
const q2 = (v) => Math.round(v * 100) / 100
const reduceMotion = typeof window !== 'undefined'
  && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches

// ---- data and the fit ---------------------------------------------------------------
const years = ref([])
const ys = ref([])
const loadError = ref('')
const ready = computed(() => ys.value.length > 1 && years.value.length === ys.value.length)
const X = computed(() => years.value.map((y) => y - props.x0))

const fit = computed(() => {
  const x = X.value
  const y = ys.value
  const n = y.length
  if (n < 2) return null
  const xb = x.reduce((s, v) => s + v, 0) / n
  const yb = y.reduce((s, v) => s + v, 0) / n
  let Sxx = 0, Sxy = 0
  for (let i = 0; i < n; i++) { Sxx += (x[i] - xb) ** 2; Sxy += (x[i] - xb) * (y[i] - yb) }
  const aYear = Sxy / Sxx
  const s2 = props.sigma * props.sigma
  let c = 0
  for (let i = 0; i < n; i++) c += (y[i] - (yb - aYear * xb) - aYear * x[i]) ** 2
  return {
    xb, yb, Sxx, s2,
    a: aYear * 10,                                  // °C per decade
    chi2: c / s2,
    sa: (props.sigma / Math.sqrt(Sxx)) * 10,        // σ of the slope, °C per decade
  }
})
// The intercept that goes with a slope (°C per decade): the line through the mean point.
const bOf = (aDec) => fit.value.yb - (aDec / 10) * fit.value.xb
// χ² of that line, written as the parabola (the same number as the sum of the ten terms).
const chi2Of = (aDec) => fit.value.chi2 + ((aDec - fit.value.a) / 10) ** 2 * fit.value.Sxx / fit.value.s2

// ---- the chosen slope ---------------------------------------------------------------
const a = ref(0)                         // °C per decade
let touched = false
function startSlope() {
  a.value = props.slope == null ? fit.value.a : q2(clamp(props.slope, A_MIN, A_MAX))
}
function useData(yrs, means) {
  ys.value = means.map(Number)
  years.value = yrs ? yrs.map(Number) : means.map((_, i) => props.x0 + i)
  if (!touched) startSlope()
}
fetchJSON(import.meta.env.BASE_URL + props.src)
  .then((d) => useData(d.years, d.means))
  .catch((e) => { loadError.value = String(e.message || e) })

const read = computed(() => {
  if (!ready.value) return null
  const c = chi2Of(a.value)
  const d = c - fit.value.chi2
  const n = Math.abs(a.value - fit.value.a) / fit.value.sa
  return {
    a: fmt(a.value, 2),
    b: fmt(bOf(a.value), 2),
    chi2: fmt(c, 2),
    d: fmt(d, 2),
    n: fmt(n, 2),
    min: fmt(fit.value.chi2, 2),
  }
})

// ---- plot geometry (two plots, one height) --------------------------------------------
const dataBox = ref(null)
const chiBox = ref(null)
const chiSvg = ref(null)
const DW = ref(0)
const CW = ref(0)
const H = ref(0)
const M = { l: 44, r: 14, t: 26, b: 44 }
let ro = null
onMounted(() => {
  ro = new ResizeObserver((entries) => {
    for (const e of entries) {
      const w = Math.round(e.contentRect.width)
      if (e.target === dataBox.value) DW.value = w
      else CW.value = w
      H.value = Math.round(e.contentRect.height)
    }
  })
  if (dataBox.value) ro.observe(dataBox.value)
  if (chiBox.value) ro.observe(chiBox.value)
})
const TL = 6.25
const TM = 3.125
const bottom = computed(() => H.value - M.b)

// Left: the yearly means.
const DXD = computed(() => [X.value[0] - 0.6, X.value[X.value.length - 1] + 0.6])
const DYD = [5, 9.5]
const dx = (x) => M.l + ((x - DXD.value[0]) / (DXD.value[1] - DXD.value[0])) * (DW.value - M.l - M.r)
const dy = (v) => bottom.value - ((v - DYD[0]) / (DYD[1] - DYD[0])) * (H.value - M.t - M.b)
const dyTicks = [5, 6, 7, 8, 9]
const yearEvery = computed(() => {
  const step = (DW.value - M.l - M.r) / (DXD.value[1] - DXD.value[0])
  return step >= 40 ? 1 : step >= 22 ? 3 : 4
})
const dTicks = computed(() => {
  if (!ready.value || !DW.value) return { major: '', minor: '' }
  const l = M.l, r = DW.value - M.r, t = M.t, b = bottom.value
  let major = ''
  let minor = ''
  for (const v of dyTicks) major += `M${l} ${dy(v)}h${TL}M${r} ${dy(v)}h${-TL}`
  for (const x of X.value) major += `M${dx(x)} ${b}v${-TL}M${dx(x)} ${t}v${TL}`
  for (let k = DYD[0] * 5 + 1; k < DYD[1] * 5; k++) {
    if (k % 5 === 0) continue
    minor += `M${l} ${dy(k / 5)}h${TM}M${r} ${dy(k / 5)}h${-TM}`
  }
  return { major, minor }
})
const lineD = (aDec) => {
  const x1 = DXD.value[0] + 0.2
  const x2 = DXD.value[1] - 0.2
  const b = bOf(aDec)
  return `M${dx(x1)} ${dy(b + (aDec / 10) * x1)}L${dx(x2)} ${dy(b + (aDec / 10) * x2)}`
}

// Right: χ² against the slope.
const CXD = [A_MIN, A_MAX]
const CYD = [7, 16]
const cx = (v) => M.l + ((v - CXD[0]) / (CXD[1] - CXD[0])) * (CW.value - M.l - M.r)
const cy = (v) => bottom.value - ((v - CYD[0]) / (CYD[1] - CYD[0])) * (H.value - M.t - M.b)
const cxInv = (px) => CXD[0] + ((px - M.l) / (CW.value - M.l - M.r)) * (CXD[1] - CXD[0])
const cxStep = computed(() => ((CW.value - M.l - M.r) / 8 >= 40 ? 0.5 : 1))
const cxTicks = computed(() => {
  const out = []
  for (let k = Math.round(CXD[0] / cxStep.value); k * cxStep.value <= CXD[1] + 1e-9; k++) out.push(k * cxStep.value)
  return out
})
const cyTicks = [8, 10, 12, 14]
const cTicks = computed(() => {
  if (!CW.value) return { major: '', minor: '' }
  const l = M.l, r = CW.value - M.r, t = M.t, b = bottom.value
  let major = ''
  let minor = ''
  for (const v of cyTicks) major += `M${l} ${cy(v)}h${TL}M${r} ${cy(v)}h${-TL}`
  for (let v = CYD[0] + 1; v < CYD[1]; v++) {
    if (cyTicks.includes(v)) continue
    minor += `M${l} ${cy(v)}h${TM}M${r} ${cy(v)}h${-TM}`
  }
  for (let k = -25; k <= 15; k++) {
    const v = k / 10
    const onMajor = Math.abs(v / cxStep.value - Math.round(v / cxStep.value)) < 1e-9
    if (v <= CXD[0] + 1e-9 || v >= CXD[1] - 1e-9) continue
    if (onMajor) major += `M${cx(v)} ${b}v${-TL}M${cx(v)} ${t}v${TL}`
    else if (k % 5 !== 0 || cxStep.value === 1) minor += `M${cx(v)} ${b}v${-TM}M${cx(v)} ${t}v${TM}`
  }
  return { major, minor }
})
const parabola = computed(() => {
  if (!ready.value || !CW.value) return ''
  let d = ''
  const steps = 160
  for (let i = 0; i <= steps; i++) {
    const v = CXD[0] + ((CXD[1] - CXD[0]) * i) / steps
    d += `${i ? 'L' : 'M'}${cx(v).toFixed(1)} ${cy(chi2Of(v)).toFixed(1)}`
  }
  return d
})
const lo = computed(() => fit.value.a - fit.value.sa)
const hi = computed(() => fit.value.a + fit.value.sa)
// The interval's arrow: halfway between the bottom of the plot and χ²min.
const arrowY = computed(() => (CYD[0] + fit.value.chi2) / 2)
const HEAD = 7
const intervalD = computed(() => {
  const y = cy(arrowY.value)
  const x1 = cx(lo.value), x2 = cx(hi.value)
  return {
    shaft: `M${x1 + 2} ${y}H${x2 - 2}`,
    heads: `M${x1} ${y}l${HEAD} ${-HEAD * 0.45}v${HEAD * 0.9}ZM${x2} ${y}l${-HEAD} ${-HEAD * 0.45}v${HEAD * 0.9}Z`,
    drops: `M${x1} ${cy(fit.value.chi2 + 1)}V${bottom.value}M${x2} ${cy(fit.value.chi2 + 1)}V${bottom.value}`,
  }
})
const intervalText = computed(() => `${fmt(fit.value.a, 2)} ± ${fmt(fit.value.sa, 2)}`)

// ---- pointer: drag along the χ² plot sets the slope --------------------------------------
const cursor = ref('ew-resize')
let drag = null
function toSvg(e) {
  const m = chiSvg.value?.getScreenCTM()
  if (!m) return null
  return new DOMPoint(e.clientX, e.clientY).matrixTransform(m.inverse())
}
function setFromPointer(e) {
  const p = toSvg(e)
  if (p) a.value = q2(clamp(cxInv(p.x), A_MIN, A_MAX))
  touched = true
}
function onDown(e) {
  if (!ready.value || (e.pointerType === 'mouse' && e.button !== 0)) return
  e.stopPropagation()                       // no Slidev swipe while dragging
  stopTween()
  drag = { id: e.pointerId }
  e.currentTarget.setPointerCapture(e.pointerId)
  cursor.value = 'grabbing'
  setFromPointer(e)
  e.preventDefault()
}
function onMove(e) {
  if (!drag || e.pointerId !== drag.id) return
  setFromPointer(e)
}
function onUp(e) {
  if (drag && e.pointerId === drag.id) {
    drag = null
    cursor.value = 'ew-resize'
  }
}

// ---- slider and buttons ------------------------------------------------------------------
const sliderValue = computed(() => Math.round(a.value * 100))
function onInput(e) {
  stopTween()
  a.value = clamp(Math.round(Number(e.target.value)), A_MIN * 100, A_MAX * 100) / 100
  touched = true
}
// After a drag of the slider, arrows go back to the deck.
function releaseOnPointerUp(e) {
  const el = e.currentTarget
  const done = () => {
    window.removeEventListener('pointerup', done)
    window.removeEventListener('pointercancel', done)
    requestAnimationFrame(() => el.blur())
  }
  window.addEventListener('pointerup', done)
  window.addEventListener('pointercancel', done)
}

let tween = 0
function stopTween() { if (tween) cancelAnimationFrame(tween); tween = 0 }
function glideTo(target) {
  stopTween()
  touched = true
  if (reduceMotion) { a.value = target; return }
  const a0 = a.value, t0 = performance.now(), T = 650
  const step = (now) => {
    const u = Math.min(1, (now - t0) / T)
    const k = 1 - (1 - u) ** 4
    a.value = u < 1 ? a0 + (target - a0) * k : target
    tween = u < 1 ? requestAnimationFrame(step) : 0
  }
  tween = requestAnimationFrame(step)
}
const buttons = computed(() => {
  if (!ready.value) return []
  return [
    { key: 'best', text: 'best', to: fit.value.a, main: true },
    { key: 'lo', text: '−1σ', to: lo.value },
    { key: 'hi', text: '+1σ', to: hi.value },
    { key: 'zero', text: 'no trend', to: 0 },
  ]
})
const near = (v) => Math.abs(a.value - v) < 1e-9
function press(btn, e) {
  glideTo(btn.to)
  if (e?.detail) e.currentTarget.blur()
}

// ---- presenter ↔ audience: the same slide in another window follows ------------------------
const { $page, $renderContext } = useSlideContext()
const instance = Math.random().toString(36).slice(2)
const syncKey = () => `SlopeChi2:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
let pending = 0
const stateJSON = () => JSON.stringify({ a: a.value })
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch(a, () => {
  if (!chan || pending) return
  pending = requestAnimationFrame(() => {
    pending = 0
    const s = stateJSON()
    if (s === shared) return
    shared = s
    post({ type: 'state', state: s })
  })
})
function openSync() {
  const ctx = $renderContext?.value
  if (chan || typeof BroadcastChannel === 'undefined' || (ctx !== 'slide' && ctx !== 'presenter')) return
  shared = stateJSON()
  chan = new BroadcastChannel('course-interactive-figures')
  chan.onmessage = ({ data: m }) => {
    if (!m || m.key !== syncKey() || m.from === instance) return
    if (m.type === 'state') {
      stopTween()
      shared = m.state
      touched = true
      a.value = JSON.parse(m.state).a
    } else if (m.type === 'hello' && touched) {
      post({ type: 'state', state: stateJSON() })
    }
  }
  post({ type: 'hello' })
}
watch(ready, (r) => { if (r) nextTick(openSync) }, { immediate: true })

onBeforeUnmount(() => {
  ro?.disconnect()
  stopTween()
  if (pending) cancelAnimationFrame(pending)
  chan?.close()
  chan = null
})
</script>

<template>
  <section class="sc2" :class="{ 'sc2-wait': !ready }">
    <!-- left: the ten yearly means and the line of the chosen slope -->
    <figure ref="dataBox" class="sc2-plot">
      <svg
        v-if="DW > 0 && H > 0"
        class="sc2-svg ixf"
        :width="DW"
        :height="H"
        role="img"
        :aria-label="read ? `The ten yearly means and the line with slope ${read.a} degrees per decade, intercept ${read.b}` : 'Loading'"
      >
        <template v-if="ready">
          <g class="sc2-err">
            <path
              v-for="(y, i) in ys"
              :key="'e' + i"
              :d="`M${dx(X[i])} ${dy(y - sigma)}V${dy(y + sigma)}M${dx(X[i]) - 3.75} ${dy(y - sigma)}h7.5M${dx(X[i]) - 3.75} ${dy(y + sigma)}h7.5`"
            />
          </g>
          <path class="sc2-bestline" :d="lineD(fit.a)" />
          <path class="sc2-line" :d="lineD(a)" />
          <g class="sc2-pts">
            <circle v-for="(y, i) in ys" :key="'p' + i" :cx="dx(X[i])" :cy="dy(y)" r="4.5" />
          </g>
          <rect class="ixf-frame" :x="M.l" :y="M.t" :width="DW - M.l - M.r" :height="H - M.t - M.b" />
          <path class="ixf-minor" :d="dTicks.minor" />
          <path class="ixf-ticks" :d="dTicks.major" />
          <text v-for="t in dyTicks" :key="'y' + t" class="ixf-tl" :x="M.l - 6.25" :y="dy(t)" text-anchor="end" dy="0.33em">{{ t }}</text>
          <text class="ixf-tl" :x="M.l - 6.25" :y="M.t - 12" text-anchor="end" dy="0.33em">°C</text>
          <template v-for="(yr, i) in years" :key="'x' + yr">
            <text v-if="i % yearEvery === 0" class="ixf-tl" :x="dx(X[i])" :y="bottom + 16" text-anchor="middle">{{ yr }}</text>
          </template>
          <text class="ixf-label" :x="(M.l + DW - M.r) / 2" :y="H - 6" text-anchor="middle">year</text>
          <!-- key, above the frame on the right -->
          <path class="sc2-bestline" :d="`M${DW - M.r - 196} ${M.t - 12}h20`" />
          <text class="sc2-key ixf-text" :x="DW - M.r - 170" :y="M.t - 12" dy="0.33em">best</text>
          <path class="sc2-line" :d="`M${DW - M.r - 118} ${M.t - 12}h20`" />
          <text class="sc2-key ixf-text" :x="DW - M.r - 92" :y="M.t - 12" dy="0.33em">chosen <tspan class="ixf-it">a</tspan></text>
        </template>
        <text v-else-if="loadError" class="sc2-msg ixf-text" :x="DW / 2" :y="H / 2" text-anchor="middle">{{ loadError }}</text>
      </svg>
    </figure>

    <!-- right: χ² against the slope -->
    <figure ref="chiBox" class="sc2-plot">
      <svg
        v-if="CW > 0 && H > 0"
        ref="chiSvg"
        class="sc2-svg ixf"
        :width="CW"
        :height="H"
        :style="{ cursor }"
        role="img"
        :aria-label="read ? `chi-square against the slope: a parabola with its bottom ${read.min} at ${fmt(fit.a, 2)}; at slope ${read.a} it is ${read.chi2}` : 'Loading'"
        @pointerdown="onDown"
        @pointermove="onMove"
        @pointerup="onUp"
        @pointercancel="onUp"
      >
        <template v-if="ready">
          <!-- no trend: slope 0 -->
          <line class="sc2-zero" :x1="cx(0)" :x2="cx(0)" :y1="M.t" :y2="bottom" />
          <text class="sc2-zero-lab sc2-halo ixf-text" :x="cx(0) + 6" :y="M.t + 17">no trend</text>
          <!-- χ²min and χ²min + 1 -->
          <line class="sc2-min" :x1="M.l" :x2="CW - M.r" :y1="cy(fit.chi2)" :y2="cy(fit.chi2)" />
          <line class="sc2-one" :x1="M.l" :x2="CW - M.r" :y1="cy(fit.chi2 + 1)" :y2="cy(fit.chi2 + 1)" />
          <path class="sc2-drop" :d="intervalD.drops" />
          <path class="sc2-shaft" :d="intervalD.shaft" />
          <path class="sc2-head" :d="intervalD.heads" />
          <line class="sc2-cursor" :x1="cx(a)" :x2="cx(a)" :y1="cy(chi2Of(a))" :y2="bottom" />
          <text class="sc2-one-lab sc2-halo ixf-text" :x="cx(lo) - 8" :y="cy(arrowY)" text-anchor="end" dy="0.33em">{{ intervalText }}</text>
          <text class="sc2-min-lab sc2-halo ixf-text" :x="CW - M.r - 6" :y="cy(fit.chi2) + 16" text-anchor="end"><tspan class="ixf-it">χ</tspan><tspan dy="-0.4em" font-size="0.7em">2</tspan><tspan dy="0.55em" font-size="0.7em">min</tspan><tspan dy="-0.15em"> = {{ read.min }}</tspan></text>
          <text class="sc2-one-lab sc2-halo ixf-text" :x="M.l + 6" :y="cy(fit.chi2 + 1) - 7"><tspan class="ixf-it">χ</tspan><tspan dy="-0.4em" font-size="0.7em">2</tspan><tspan dy="0.55em" font-size="0.7em">min</tspan><tspan dy="-0.15em"> + 1</tspan></text>
          <path class="sc2-curve" :d="parabola" />
          <!-- the chosen slope -->
          <circle class="sc2-dot" :cx="cx(a)" :cy="cy(chi2Of(a))" r="6.5" />
          <rect class="ixf-frame" :x="M.l" :y="M.t" :width="CW - M.l - M.r" :height="H - M.t - M.b" />
          <path class="ixf-minor" :d="cTicks.minor" />
          <path class="ixf-ticks" :d="cTicks.major" />
          <text v-for="t in cyTicks" :key="'y' + t" class="ixf-tl" :x="M.l - 6.25" :y="cy(t)" text-anchor="end" dy="0.33em">{{ t }}</text>
          <text class="ixf-tl" :x="M.l - 6.25" :y="M.t - 12" text-anchor="end" dy="0.33em"><tspan class="ixf-it">χ</tspan><tspan dy="-0.4em" font-size="0.7em">2</tspan></text>
          <text v-for="t in cxTicks" :key="'x' + t" class="ixf-tl" :x="cx(t)" :y="bottom + 16" text-anchor="middle">{{ fmt(t, 1) }}</text>
          <text class="ixf-label" :x="(M.l + CW - M.r) / 2" :y="H - 6" text-anchor="middle">slope <tspan class="ixf-it">a</tspan> (°C per decade)</text>
        </template>
      </svg>
    </figure>

    <!-- bottom left: the readout -->
    <div class="sc2-read" aria-live="polite">
      <template v-if="read">
        <div class="sc2-row">
          <span><i>a</i> = <b class="sc2-k">{{ read.a }}</b> <span class="sc2-unit">°C per decade</span></span>
          <span><i>b</i> = <b>{{ read.b }}</b> <span class="sc2-unit">°C</span></span>
        </div>
        <div class="sc2-row">
          <span><i>χ</i><sup>2</sup> = <b>{{ read.chi2 }}</b></span>
          <span><i>χ</i><sup>2</sup> − <i>χ</i><sup>2</sup><sub>min</sub> = <b>{{ read.d }}</b> = {{ read.n }}<sup>2</sup></span>
          <span class="sc2-sig"><b>{{ read.n }} σ</b> <span class="sc2-unit">from the best</span></span>
        </div>
      </template>
    </div>

    <!-- bottom right: the controls -->
    <div class="sc2-controls">
      <div class="sc2-slider">
        <span class="sc2-sname">a</span>
        <input
          class="sc2-range"
          type="range"
          :min="A_MIN * 100"
          :max="A_MAX * 100"
          step="1"
          :value="sliderValue"
          :disabled="!ready"
          aria-label="Slope a, degrees per decade"
          :aria-valuetext="read ? `${read.a} degrees per decade` : ''"
          @input="onInput"
          @pointerdown.stop="releaseOnPointerUp"
          @keydown.esc="$event.target.blur()"
        >
      </div>
      <div class="sc2-buttons">
        <button
          v-for="btn in buttons"
          :key="btn.key"
          type="button"
          class="sc2-btn"
          :class="{ 'sc2-btn-main': btn.main, on: near(btn.to) }"
          @mousedown.prevent
          @pointerdown.stop
          @click="press(btn, $event)"
        >{{ btn.text }}</button>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* The course look (theme/styles/tokens.css). The plots' type, frame and
   ticks: ./figure-look/figure-look.css. */
.sc2 {
  display: grid;
  grid-template-columns: minmax(0, 0.92fr) minmax(0, 1.08fr);
  grid-template-rows: minmax(0, 1fr) auto;
  column-gap: 1.3rem;
  row-gap: 0.55rem;
  height: 21rem;               /* off a `class: fill` slide */
  min-height: 0;
  user-select: none;
  -webkit-user-select: none;
  color: var(--fg);
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
}
.sc2-plot {
  margin: 0;
  min-width: 0;
  min-height: 0;
  position: relative;
  border: 1px solid var(--hair);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.015);
  overflow: hidden;
}
.sc2-svg {
  position: absolute;
  inset: 0;
  display: block;
  touch-action: none;
  -webkit-tap-highlight-color: transparent;
}

/* ---- left plot ---- */
.sc2-err path { fill: none; stroke: var(--dim); stroke-width: 1.2; opacity: 0.6; }
.sc2-pts circle { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.sc2-line { fill: none; stroke: var(--accent); stroke-width: 2.6; stroke-linecap: round; }
.sc2-bestline { fill: none; stroke: var(--fg-2); stroke-width: 1.4; stroke-dasharray: 5 4; opacity: 0.6; }
.sc2-key { fill: var(--fg-2); }
.sc2-msg { fill: var(--warn); }

/* ---- right plot ---- */
.sc2-curve { fill: none; stroke: var(--accent); stroke-width: 2.2; stroke-linejoin: round; }
.sc2-zero { stroke: var(--dim); stroke-width: 1; stroke-dasharray: 4 4; }
.sc2-zero-lab { fill: var(--dim); }
.sc2-min { stroke: var(--dim); stroke-width: 1; }
.sc2-min-lab { fill: var(--dim); }
.sc2-one { stroke: var(--warn); stroke-width: 1.2; }
.sc2-one-lab { fill: var(--warn); }
.sc2-drop { fill: none; stroke: var(--warn); stroke-width: 1; stroke-dasharray: 2 3; }
.sc2-shaft { fill: none; stroke: var(--warn); stroke-width: 1.4; }
.sc2-head { fill: var(--warn); }
.sc2-cursor { stroke: var(--accent); stroke-width: 1; opacity: 0.55; }
.sc2-dot { fill: var(--accent); stroke: var(--fg); stroke-width: 1.5; }
/* Text in the plot keeps a thin edge of the background where it crosses a line. */
.sc2-halo { paint-order: stroke; stroke: var(--bg); stroke-width: 4px; stroke-linejoin: round; }

/* ---- readout ---- */
.sc2-read {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 0.2rem;
  min-width: 0;
  font-size: 1rem;
  line-height: 1.35;
  white-space: nowrap;
}
.sc2-row { display: flex; gap: 1.1rem; align-items: baseline; }
.sc2-read i {
  font-family: KaTeX_Math, 'Times New Roman', serif;
  font-style: italic;
  font-size: 1.12em;
}
.sc2-read sup,
.sc2-read sub { font-size: 0.7em; line-height: 0; }
.sc2-read b { font-weight: 600; }
.sc2-k { color: var(--accent); }
.sc2-unit { color: var(--dim); font-size: 0.9rem; }
.sc2-sig b { color: var(--accent); }

/* ---- controls (right-aligned: Slidev's navigation sits, unseen until
   hovered, over the bottom-left of the slide and would take a click there) ---- */
.sc2-controls { display: flex; flex-direction: column; gap: 0.15rem; min-width: 0; }
/* The thumb's centre runs exactly under the χ² plot's axis, −2.5 to 1.5:
   the plot's margins (1 px border + M.l = 44, M.r = 14) less half the
   22 px thumb. */
.sc2-slider {
  display: grid;
  grid-template-columns: 34px minmax(0, 1fr);
  align-items: center;
  padding-right: 4px;
}
.sc2-sname {
  font-family: KaTeX_Math, 'Times New Roman', serif;
  font-style: italic;
  font-size: 1.3em;
  text-align: left;
  padding-left: 4px;
}
.sc2-range {
  -webkit-appearance: none;
  appearance: none;
  display: block;
  width: 100%;
  height: 28px;
  margin: 0;
  background: transparent;
  cursor: pointer;
  touch-action: none;
}
.sc2-range:focus { outline: none; }
.sc2-range::-webkit-slider-runnable-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.sc2-range::-moz-range-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.sc2-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 22px;
  height: 22px;
  margin-top: -10px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.sc2-range::-moz-range-thumb {
  width: 22px;
  height: 22px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.sc2-range:focus-visible::-webkit-slider-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.sc2-range:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }

.sc2-buttons { display: flex; justify-content: flex-end; gap: 0.5rem; }
.sc2-btn {
  font-family: var(--font-sans);
  font-size: 1rem;
  font-weight: 500;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.15rem 0.7rem;
  cursor: pointer;
  font-variant-numeric: tabular-nums;
  transition: color 0.3s var(--ease), border-color 0.3s var(--ease);
}
.sc2-btn:hover,
.sc2-btn:focus-visible { color: var(--accent); border-color: var(--accent); outline: none; }
.sc2-btn-main { color: var(--accent); border-color: color-mix(in srgb, var(--accent) 55%, transparent); }
.sc2-btn.on { color: var(--bg); background: var(--accent); border-color: var(--accent); }
.sc2-btn.on:hover { color: var(--bg); }

.sc2-wait .sc2-read,
.sc2-wait .sc2-controls { opacity: 0.35; }

@media (prefers-reduced-motion: reduce) {
  .sc2-btn { transition: none; }
}
</style>
