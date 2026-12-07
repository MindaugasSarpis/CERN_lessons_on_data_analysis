<!--
  MoreYears — how the ± of a fitted slope falls with the number of years, for
  the trend of the weather log in Lecture 9 ("The Trend of the Ten Years").

    <MoreYears />                           N = 10 years first: the measured ten
    <MoreYears :n="20" />                   another N shown first (5 to 50)
    <MoreYears axes="linear" />             the right plot on linear axes (default log–log)
    <MoreYears class="fig-fill mt-sm" />    on a `class: fill` slide: takes the rest of it
    <MoreYears sync-id="b" />               two on one slide need different ids

  Props: n (5 to 50), axes ('log' or 'linear'), syncId.

  Left: the yearly means against the year, from 2016 to 2016 + N − 1, with the
  fan of lines whose slope lies within ± 1σ of the measured slope (as
  figures/src/fitting.py draws viz_fitting_band.svg for the ten years): nine
  lines from a − σₐ to a + σₐ through the mean point of the N years, the ± 1σ
  lines dashed and labelled in °C per decade, the measured line solid. Only the ten measured years (2016–2025) are points;
  for N > 10 the years after 2025 are shaded and the plot says "no data, the
  same σ = 0.70 °C assumed": the line of the ten years carried on, with the same
  scatter per year. For N < 10 the years left out are open circles.
  Right: σₐ in °C per decade against N, σₐ = σ / √(Σ (x − x̄)²) =
  σ / √(N (N² − 1) / 12) for N years one year apart, σ = 0.70 °C; the slope
  itself, 0.56 per decade, and half of it, 0.28, as horizontal lines: a slope
  of 0.56 stands 2σ from zero once σₐ ≤ 0.28, at N = 19.6, so from 20 years.
  The readout: σₐ per decade, and how many σ a slope of 0.56 lies from zero.

  Numbers (σ = 0.70 °C): N = 10: ± 0.771 per decade, 0.73 σ (the slide's
  "0.7 σ"); 20: ± 0.271, 2.06 σ; 40: ± 0.096, 5.84 σ; 5: ± 2.21; 50: ± 0.069.
  σₐ = 0.56 at N = 12.4, 0.28 at N = 19.6. The ten yearly means:
  public/data/yearly_means.json (figures/src/interactive_data.py), here as
  constants; their line: 7.4099 − 0.05553 (year − 2016), −0.56 per decade,
  through the mean point (2020.5, 7.16).

  In presenter mode the audience window follows the presenter's N
  (BroadcastChannel, same browser), as FitLine.vue does. The plots have the
  look of the static figures (./figure-look/figure-look.css); the controls
  are those of DescentSteps.vue.
-->
<script>
// A real minus sign, never "−0".
function minus(s) {
  return (s === '-0' || s === '-0.0' || s === '-0.00' ? s.slice(1) : s).replace('-', '−')
}
</script>

<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import './figure-look/figure-look.css'

const props = defineProps({
  // The number of years shown first: 5 to 50.
  n: { type: Number, default: 10 },
  // The right plot: 'log' (log–log, N^−1.5 a straight line) or 'linear'.
  axes: { type: String, default: 'log' },
  // Two MoreYears on one slide need different ids (presenter ↔ audience sync).
  syncId: { type: String, default: '' },
})

// ---- the ten years and the formula -----------------------------------------------------
const YEAR0 = 2016
const MEANS = [7.604542, 6.50782, 7.974509, 7.269653, 6.831409,
  7.247797, 6.599669, 8.310183, 7.272871, 5.982078]   // 2016 to 2025, °C
const SIGMA = 0.70                                      // °C, the scatter of one yearly mean
const B0 = 7.4099                                       // the line of the ten: °C in 2016
const A = -0.05553                                      // °C a year (−0.56 per decade)
const SLOPE = 0.56                                      // °C per decade, as the slides say it
const N_MIN = 5
const N_MAX = 50
const PRESETS = [10, 20, 40]
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v))
// σ of the slope, °C per decade, for N years one year apart.
const sigA = (N) => 10 * SIGMA / Math.sqrt(N * (N * N - 1) / 12)
const lineAt = (year) => B0 + A * (year - YEAR0)
const N_2SIGMA = 19.59                                  // sigA = 0.28 (solved in the check)

const N = ref(clamp(Math.round(props.n), N_MIN, N_MAX))
const sa = computed(() => sigA(N.value))
const saText = computed(() => sa.value.toFixed(2))
const zText = computed(() => (SLOPE / sa.value).toFixed(1))
const sure = computed(() => SLOPE / sa.value >= 2)
const lastYear = computed(() => YEAR0 + N.value - 1)

// ---- plot sizes --------------------------------------------------------------------------
const leftBox = ref(null)
const rightBox = ref(null)
const LW = ref(0), LH = ref(0), RW = ref(0), RH = ref(0)
const ML = { l: 44, r: 12, t: 10, b: 40 }
const MR = { l: 50, r: 12, t: 10, b: 40 }
let ro = null

const TL = 6.25
const TM = 3.125
const fmt = (v) => minus(String(v))

// ---- left: the years and the fan ------------------------------------------------------------
const XL = computed(() => [YEAR0 - 0.5, YEAR0 + N.value - 0.5])
const YL = [3.8, 9.0]                                   // room for the note above the points
const lx = (yr) => ML.l + ((yr - XL.value[0]) / (XL.value[1] - XL.value[0])) * (LW.value - ML.l - ML.r)
const ly = (t) => LH.value - ML.b - ((t - YL[0]) / (YL[1] - YL[0])) * (LH.value - ML.t - ML.b)

const pivot = computed(() => {
  const x = YEAR0 + (N.value - 1) / 2
  return { x, y: lineAt(x) }
})
// a line of slope s (°C a year) through the mean point of the N years, across the plot
function fanPath(s) {
  const [x0, x1] = XL.value
  const p = pivot.value
  return `M${lx(x0).toFixed(1)} ${ly(p.y + s * (x0 - p.x)).toFixed(1)}L${lx(x1).toFixed(1)} ${ly(p.y + s * (x1 - p.x)).toFixed(1)}`
}
const fan = computed(() => {
  if (!LW.value) return { thin: [], up: '', down: '', best: '' }
  const s = sa.value / 10
  const thin = []
  for (let i = 1; i < 8; i++) thin.push(fanPath(A + (-1 + i / 4) * s))
  return { thin, up: fanPath(A + s), down: fanPath(A - s), best: fanPath(A) }
})
// "+0.22 °C per decade" above the upper line's right end, "−1.33 …" below the
// lower one, clear of its line over the whole width of the label.
const CHW = 6.8                                         // width of a label character, px
const fanLabels = computed(() => {
  if (!LW.value) return []
  const x1 = XL.value[1]
  const p = pivot.value
  const right = LW.value - ML.r - 6
  const top = ML.t + 16
  const bottom = LH.value - ML.b - 6
  const out = []
  for (const sign of [1, -1]) {
    const s = A + sign * sa.value / 10
    const v = (10 * s).toFixed(2)
    const text = `${s >= 0 ? '+' : ''}${minus(v)} °C per decade`
    const x0 = right - text.length * CHW
    const yr = ly(p.y + s * (x1 - p.x))
    const yl = ly(p.y + s * (XL.value[0] + ((x0 - ML.l) / (LW.value - ML.l - ML.r)) * (x1 - XL.value[0]) - p.x))
    let y = sign > 0 ? Math.min(yr, yl) - 10 : Math.max(yr, yl) + 18
    y = clamp(y, top, bottom)
    out.push({ key: sign, x: right, y, text })
  }
  return out
})
const points = computed(() => {
  if (!LW.value) return []
  return MEANS.map((t, i) => ({ i, x: lx(YEAR0 + i), y: ly(t), used: i < N.value }))
})
const shade = computed(() => {
  if (!LW.value || N.value <= 10) return null
  const x = lx(YEAR0 + 9.5)
  return { x, w: LW.value - ML.r - x }
})
const note = computed(() => {
  if (N.value < 10) return `the first ${N.value} of the ten measured years`
  if (N.value === 10) return 'the ten measured years'
  const span = N.value === 11 ? '2026' : `2026–${lastYear.value}`
  return `${span}: no data, the same σ = 0.70 °C assumed`
})
const xTicksL = computed(() => {
  const step = N.value <= 12 ? 2 : N.value <= 30 ? 5 : 10
  const out = []
  for (let v = Math.ceil(XL.value[0] / step) * step; v <= XL.value[1]; v += step) out.push(v)
  return out
})
const yTicksL = [4, 5, 6, 7, 8]
const ticksL = computed(() => {
  if (!LW.value) return { major: '', minor: '' }
  const l = ML.l, r = LW.value - ML.r, t = ML.t, b = LH.value - ML.b
  let major = ''
  let minor = ''
  for (const v of yTicksL) {
    if (v <= YL[0] || v >= YL[1]) continue
    major += `M${l} ${ly(v)}h${TL}M${r} ${ly(v)}h${-TL}`
  }
  for (let v = 4.25; v < YL[1]; v += 0.25) {
    if (Math.abs(v - Math.round(v)) < 1e-9) continue
    minor += `M${l} ${ly(v)}h${TM}M${r} ${ly(v)}h${-TM}`
  }
  const majors = new Set(xTicksL.value)
  for (const v of xTicksL.value) major += `M${lx(v)} ${b}v${-TL}M${lx(v)} ${t}v${TL}`
  const mstep = N.value <= 30 ? 1 : 5
  for (let v = Math.ceil(XL.value[0] / mstep) * mstep; v < XL.value[1]; v += mstep) {
    if (majors.has(v)) continue
    minor += `M${lx(v)} ${b}v${-TM}M${lx(v)} ${t}v${TM}`
  }
  return { major, minor }
})

// ---- right: σₐ against N ---------------------------------------------------------------------
const isLog = computed(() => props.axes !== 'linear')
const XR = computed(() => (isLog.value ? [4, 60] : [0, 52]))
const YR = computed(() => (isLog.value ? [0.03, 3] : [0, 2.4]))
const tr = (v) => (isLog.value ? Math.log10(v) : v)
const rx = (n) => {
  const [a, b] = XR.value
  return MR.l + ((tr(n) - tr(a)) / (tr(b) - tr(a))) * (RW.value - MR.l - MR.r)
}
const ry = (s) => {
  const [a, b] = YR.value
  return RH.value - MR.b - ((tr(s) - tr(a)) / (tr(b) - tr(a))) * (RH.value - MR.t - MR.b)
}
const curveR = computed(() => {
  if (!RW.value) return ''
  const [a, b] = XR.value
  let d = ''
  const steps = 200
  let first = true
  for (let i = 0; i <= steps; i++) {
    const n = isLog.value ? a * (b / a) ** (i / steps) : Math.max(2.6, a + ((b - a) * i) / steps)
    const s = sigA(n)
    if (s > YR.value[1] * 1.6) continue
    d += `${first ? 'M' : 'L'}${rx(n).toFixed(1)} ${ry(Math.min(s, YR.value[1] * 1.6)).toFixed(1)}`
    first = false
  }
  return d
})
const xTicksR = computed(() => (isLog.value ? [5, 10, 20, 50] : [0, 10, 20, 30, 40, 50]))
const yTicksR = computed(() => (isLog.value ? [0.05, 0.1, 0.2, 0.5, 1, 2] : [0, 0.5, 1, 1.5, 2]))
const ticksR = computed(() => {
  if (!RW.value) return { major: '', minor: '' }
  const l = MR.l, r = RW.value - MR.r, t = MR.t, b = RH.value - MR.b
  const [xa, xb] = XR.value
  const [ya, yb] = YR.value
  let major = ''
  let minor = ''
  for (const v of yTicksR.value) {
    if (v <= ya || v >= yb) continue
    major += `M${l} ${ry(v)}h${TL}M${r} ${ry(v)}h${-TL}`
  }
  for (const v of xTicksR.value) {
    if (v <= xa || v >= xb) continue
    major += `M${rx(v)} ${b}v${-TL}M${rx(v)} ${t}v${TL}`
  }
  const xm = isLog.value ? [4, 6, 7, 8, 9, 30, 40, 60] : [5, 15, 25, 35, 45]
  const ym = isLog.value ? [0.04, 0.06, 0.07, 0.08, 0.09, 0.3, 0.4, 0.6, 0.7, 0.8, 0.9, 3] : [0.25, 0.75, 1.25, 1.75, 2.25]
  for (const v of xm) if (v > xa && v < xb) minor += `M${rx(v)} ${b}v${-TM}M${rx(v)} ${t}v${TM}`
  for (const v of ym) if (v > ya && v < yb) minor += `M${l} ${ry(v)}h${TM}M${r} ${ry(v)}h${-TM}`
  return { major, minor }
})
const now = computed(() => {
  if (!RW.value) return null
  const x = rx(N.value)
  const y = ry(sa.value)
  // above-right of the dot, or below-left near the right edge: both off the falling curve
  const right = x < MR.l + 0.7 * (RW.value - MR.l - MR.r)
  return { x, y, lx: right ? x + 10 : x - 10, ly: right ? y - 10 : y + 20, anchor: right ? 'start' : 'end' }
})
// The labels of the two horizontal lines: where the curve is above them (log: on
// the left) or below them (linear: on the right); "19.6" under the 0.28 line.
const refLab = computed(() => (isLog.value
  ? { x: MR.l + 7, anchor: 'start' }
  : { x: RW.value - MR.r - 7, anchor: 'end' }))
const crossLab = computed(() => (isLog.value
  ? { x: rx(N_2SIGMA) + 5, y: RH.value - MR.b - 8, anchor: 'start' }
  : { x: rx(N_2SIGMA) - 5, y: ry(0.28) + 17, anchor: 'end' }))

// ---- controls ------------------------------------------------------------------------------
function blurAfterClick(e) { if (e?.detail) e.currentTarget.blur() }
function pick(v, e) {
  N.value = v
  blurAfterClick(e)
}
function onInput(e) {
  N.value = clamp(Math.round(Number(e.target.value)), N_MIN, N_MAX)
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

// ---- presenter ↔ audience: the same slide in another window follows ----------------------------
const { $page, $renderContext } = useSlideContext()
const instance = Math.random().toString(36).slice(2)
const syncKey = () => `MoreYears:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
let pending = 0
let touched = false
const stateJSON = () => JSON.stringify({ n: N.value })
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch(N, () => {
  if (!chan || pending) return
  pending = requestAnimationFrame(() => {
    pending = 0
    const s = stateJSON()
    if (s === shared) return
    shared = s
    touched = true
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
      shared = m.state
      touched = true
      N.value = clamp(JSON.parse(m.state).n, N_MIN, N_MAX)
    } else if (m.type === 'hello' && touched) {
      post({ type: 'state', state: stateJSON() })
    }
  }
  post({ type: 'hello' })
}

onMounted(() => {
  ro = new ResizeObserver((entries) => {
    for (const e of entries) {
      const w = Math.round(e.contentRect.width)
      const h = Math.round(e.contentRect.height)
      if (e.target === leftBox.value) { LW.value = w; LH.value = h }
      else { RW.value = w; RH.value = h }
    }
  })
  if (leftBox.value) ro.observe(leftBox.value)
  if (rightBox.value) ro.observe(rightBox.value)
  openSync()
})
onBeforeUnmount(() => {
  ro?.disconnect()
  if (pending) cancelAnimationFrame(pending)
  chan?.close()
  chan = null
})
</script>

<template>
  <section class="my">
    <div class="my-controls">
      <div class="my-slider">
        <span class="my-sname">N</span>
        <input
          class="my-range"
          type="range"
          :min="N_MIN"
          :max="N_MAX"
          step="1"
          :value="N"
          aria-label="Years of data"
          :aria-valuetext="`${N} years`"
          @input="onInput"
          @pointerdown.stop="releaseOnPointerUp"
          @keydown.esc="$event.target.blur()"
        >
        <span class="my-sval">{{ N }}</span>
      </div>
      <div class="my-presets">
        <button
          v-for="p in PRESETS"
          :key="p"
          type="button"
          class="my-btn my-preset"
          :class="{ on: p === N }"
          @mousedown.prevent
          @pointerdown.stop
          @click="pick(p, $event)"
        >{{ p }}</button>
        <span class="my-span">years of data, 2016–{{ lastYear }}</span>
      </div>
    </div>

    <div class="my-readout">
      <div class="my-big"><span class="my-math">σ<sub>a</sub></span> = ± <b>{{ saText }}</b> °C per decade</div>
      <div class="my-z">
        a slope of 0.56 per decade:
        <b :class="sure ? 'my-ok' : 'my-warn'">{{ zText }} σ</b> from zero
      </div>
    </div>

    <figure ref="leftBox" class="my-plot">
      <svg
        v-if="LW > 0 && LH > 0"
        class="my-svg ixf"
        :width="LW"
        :height="LH"
        role="img"
        :aria-label="`Yearly means 2016 to 2025 and the lines within one sigma of the slope for ${N} years: minus 0.56 plus or minus ${saText} degrees per decade`"
      >
        <defs>
          <clipPath :id="`my-clipL-${instance}`">
            <rect :x="ML.l" :y="ML.t" :width="LW - ML.l - ML.r" :height="LH - ML.t - ML.b" />
          </clipPath>
        </defs>
        <rect v-if="shade" class="my-shade" :x="shade.x" :y="ML.t" :width="shade.w" :height="LH - ML.t - ML.b" />
        <g :clip-path="`url(#my-clipL-${instance})`">
          <path v-for="(d, i) in fan.thin" :key="'t' + i" class="my-fan" :d="d" />
          <path class="my-edge" :d="fan.up" />
          <path class="my-edge" :d="fan.down" />
          <path class="my-best" :d="fan.best" />
          <circle
            v-for="p in points"
            :key="'p' + p.i"
            :class="p.used ? 'my-pt' : 'my-pt-out'"
            :cx="p.x"
            :cy="p.y"
            r="4.4"
          />
        </g>
        <text
          v-for="l in fanLabels"
          :key="'f' + l.key"
          class="my-fanlab ixf-text"
          :x="l.x"
          :y="l.y"
          text-anchor="end"
        >{{ l.text }}</text>
        <text class="my-note ixf-text" :x="ML.l + 8" :y="ML.t + 17">{{ note }}</text>
        <rect class="ixf-frame" :x="ML.l" :y="ML.t" :width="LW - ML.l - ML.r" :height="LH - ML.t - ML.b" />
        <path class="ixf-minor" :d="ticksL.minor" />
        <path class="ixf-ticks" :d="ticksL.major" />
        <g>
          <text v-for="t in yTicksL" :key="'yl' + t" class="ixf-tl" :x="ML.l - 6.25" :y="ly(t)" text-anchor="end" dy="0.33em">{{ t }}</text>
          <text v-for="t in xTicksL" :key="'xl' + t" class="ixf-tl" :x="lx(t)" :y="LH - ML.b + 16" text-anchor="middle">{{ t }}</text>
          <text class="ixf-label" :x="(ML.l + LW - ML.r) / 2" :y="LH - 6" text-anchor="middle">year</text>
          <text class="ixf-label" :transform="`translate(14 ${(ML.t + LH - ML.b) / 2}) rotate(-90)`" text-anchor="middle">yearly mean (°C)</text>
        </g>
      </svg>
    </figure>

    <figure ref="rightBox" class="my-plot">
      <svg
        v-if="RW > 0 && RH > 0"
        class="my-svg ixf"
        :width="RW"
        :height="RH"
        role="img"
        :aria-label="`Sigma of the slope against the number of years; at ${N} years ${saText} degrees per decade`"
      >
        <defs>
          <clipPath :id="`my-clipR-${instance}`">
            <rect :x="MR.l" :y="MR.t" :width="RW - MR.l - MR.r" :height="RH - MR.t - MR.b" />
          </clipPath>
        </defs>
        <g :clip-path="`url(#my-clipR-${instance})`">
          <line class="my-ref" :x1="MR.l" :x2="RW - MR.r" :y1="ry(0.56)" :y2="ry(0.56)" />
          <line class="my-ref2" :x1="MR.l" :x2="RW - MR.r" :y1="ry(0.28)" :y2="ry(0.28)" />
          <line class="my-cross" :x1="rx(N_2SIGMA)" :x2="rx(N_2SIGMA)" :y1="ry(0.28)" :y2="RH - MR.b" />
          <line v-if="now" class="my-guide" :x1="now.x" :x2="now.x" :y1="now.y" :y2="RH - MR.b" />
          <path class="my-curve" :d="curveR" />
          <circle v-if="now" class="my-now" :cx="now.x" :cy="now.y" r="5.5" />
        </g>
        <text class="my-reflab ixf-text" :x="refLab.x" :y="ry(0.56) - 6" :text-anchor="refLab.anchor">0.56: the slope</text>
        <text class="my-reflab2 ixf-text" :x="refLab.x" :y="ry(0.28) - 6" :text-anchor="refLab.anchor">0.28: the slope at 2σ</text>
        <text class="my-crosslab ixf-text" :x="crossLab.x" :y="crossLab.y" :text-anchor="crossLab.anchor">19.6</text>
        <text v-if="now" class="my-nowlab ixf-text" :x="now.lx" :y="now.ly" :text-anchor="now.anchor">± {{ saText }}</text>
        <text class="my-formula ixf-text" :x="RW - MR.r - 8" :y="MR.t + 20" text-anchor="end"><tspan class="ixf-it">σ</tspan><tspan class="my-sub" dy="4">a</tspan><tspan dy="-4"> = </tspan><tspan class="ixf-it">σ</tspan> / √(<tspan class="ixf-it">N</tspan>(<tspan class="ixf-it">N</tspan>² − 1) / 12)</text>
        <text class="my-formula ixf-text" :x="RW - MR.r - 8" :y="MR.t + 40" text-anchor="end"><tspan class="ixf-it">σ</tspan> = 0.70 °C every year</text>
        <rect class="ixf-frame" :x="MR.l" :y="MR.t" :width="RW - MR.l - MR.r" :height="RH - MR.t - MR.b" />
        <path class="ixf-minor" :d="ticksR.minor" />
        <path class="ixf-ticks" :d="ticksR.major" />
        <g>
          <text v-for="t in yTicksR" :key="'yr' + t" class="ixf-tl" :x="MR.l - 6.25" :y="ry(t)" text-anchor="end" dy="0.33em">{{ fmt(t) }}</text>
          <text v-for="t in xTicksR" :key="'xr' + t" class="ixf-tl" :x="rx(t)" :y="RH - MR.b + 16" text-anchor="middle">{{ t }}</text>
          <text class="ixf-label" :x="(MR.l + RW - MR.r) / 2" :y="RH - 6" text-anchor="middle">years of data, <tspan class="ixf-it">N</tspan></text>
          <text class="ixf-label" :transform="`translate(14 ${(MR.t + RH - MR.b) / 2}) rotate(-90)`" text-anchor="middle"><tspan class="ixf-it">σ</tspan><tspan class="my-sub" dy="4">a</tspan><tspan dy="-4"> (°C per decade)</tspan></text>
        </g>
      </svg>
    </figure>
  </section>
</template>

<style scoped>
/* The course look (theme/styles/tokens.css). The plots' type, frame and
   ticks: ./figure-look/figure-look.css; the controls: DescentSteps.vue. */
.my {
  display: grid;
  grid-template-columns: minmax(0, 1.12fr) minmax(0, 1fr);
  grid-template-rows: auto minmax(0, 1fr);
  column-gap: 1.3rem;
  row-gap: 0.6rem;
  height: 22rem;               /* off a `class: fill` slide */
  min-height: 0;
  user-select: none;
  -webkit-user-select: none;
  color: var(--fg);
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
}
.my-plot {
  margin: 0;
  min-width: 0;
  min-height: 0;
  position: relative;
  border: 1px solid var(--hair);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.015);
  overflow: hidden;
}
.my-svg {
  position: absolute;
  inset: 0;
  display: block;
}

/* ---- left plot ---- */
.my-shade { fill: var(--fg); opacity: 0.045; }
.my-fan { fill: none; stroke: var(--warn); stroke-width: 1.25; opacity: 0.55; }
.my-edge { fill: none; stroke: var(--warn); stroke-width: 2.25; stroke-dasharray: 7 4; }
.my-best { fill: none; stroke: var(--ok); stroke-width: 3; }
.my-pt { fill: var(--fg); stroke: var(--bg); stroke-width: 1.2; }
.my-pt-out { fill: var(--bg); stroke: var(--dim); stroke-width: 1.4; }
.my-fanlab { fill: var(--warn); }
.my-note { fill: var(--fg-2); }

/* ---- right plot ---- */
.my-curve { fill: none; stroke: var(--accent); stroke-width: 2.2; stroke-linejoin: round; }
.my-ref { stroke: var(--dim); stroke-width: 1.25; stroke-dasharray: 5 4; }
.my-ref2 { stroke: var(--ok); stroke-width: 1.5; stroke-dasharray: 5 4; }
.my-cross { stroke: var(--ok); stroke-width: 1; stroke-dasharray: 1.5 3.5; stroke-linecap: round; }
.my-guide { stroke: var(--fg); stroke-width: 1; stroke-dasharray: 1.5 3.5; stroke-linecap: round; opacity: 0.7; }
.my-now { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.my-reflab { fill: var(--dim); }
.my-reflab2 { fill: var(--ok); }
.my-crosslab { fill: var(--ok); }
.my-nowlab { fill: var(--fg); }
.my-formula { fill: var(--fg-2); }
.my-sub { font-size: 0.75em; }
/* Text in the plots keeps a thin edge of the background where it crosses a line. */
.my-fanlab, .my-note, .my-reflab, .my-reflab2, .my-crosslab, .my-nowlab, .my-formula {
  paint-order: stroke; stroke: var(--bg); stroke-width: 4px; stroke-linejoin: round;
}

/* ---- controls (as DescentSteps.vue) ---- */
.my-controls { display: flex; flex-direction: column; gap: 0.3rem; min-width: 0; }
.my-slider {
  display: grid;
  grid-template-columns: 1.4rem minmax(0, 1fr) 2.6rem;
  align-items: center;
  gap: 0.7rem;
}
.my-sname,
.my-math {
  font-family: KaTeX_Math, 'Times New Roman', serif;
  font-style: italic;
}
.my-sname { font-size: 1.3em; text-align: center; }
.my-sval { font-size: 1.05rem; color: var(--accent); text-align: right; }
.my-range {
  -webkit-appearance: none;
  appearance: none;
  display: block;
  width: 100%;
  height: 30px;
  margin: 0;
  background: transparent;
  cursor: pointer;
  touch-action: none;
}
.my-range:focus { outline: none; }
.my-range::-webkit-slider-runnable-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.my-range::-moz-range-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.my-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 22px;
  height: 22px;
  margin-top: -10px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.my-range::-moz-range-thumb {
  width: 22px;
  height: 22px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.my-range:focus-visible::-webkit-slider-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.my-range:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }

.my-presets { display: flex; align-items: center; gap: 0.4rem; padding-left: 2.1rem; }
.my-span { margin-left: auto; color: var(--fg-2); font-size: 1rem; white-space: nowrap; }
.my-btn {
  font-family: var(--font-sans);
  font-size: 1rem;
  font-weight: 500;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.15rem 0.5rem;
  cursor: pointer;
  font-variant-numeric: tabular-nums;
  transition: color 0.3s var(--ease), border-color 0.3s var(--ease);
}
.my-btn:hover,
.my-btn:focus-visible { color: var(--accent); border-color: var(--accent); outline: none; }
.my-preset.on { color: var(--bg); background: var(--accent); border-color: var(--accent); }
.my-preset.on:hover { color: var(--bg); }

.my-readout {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 0.35rem;
  min-width: 0;
  white-space: nowrap;
}
.my-big { font-size: 1.15rem; }
.my-big b { font-weight: 600; color: var(--accent); }
.my-math { font-size: 1.15em; }
.my-math sub { font-size: 0.7em; }
.my-z { font-size: 1rem; color: var(--fg-2); }
.my-z b { font-weight: 600; }
.my-ok { color: var(--ok); }
.my-warn { color: var(--warn); }

@media (prefers-reduced-motion: reduce) {
  .my-btn { transition: none; }
}
</style>
