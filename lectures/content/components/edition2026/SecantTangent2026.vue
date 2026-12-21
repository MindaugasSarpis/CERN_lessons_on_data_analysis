<!--
  SecantTangent — the derivative as the limit of a secant, on the smallest fit
  of Lecture 9: one number μ for four hours of 21 July 2019.

    <SecantTangent />                          μ = 25, h = 1
    <SecantTangent :h="0.001" />               the step shown first
    <SecantTangent class="fig-fill mt-sm" />   on a `class: fill` slide: takes the rest of it
    <SecantTangent sync-id="b" />              two on one slide need different ids

  Props: mu (23.5 to 27 °C, in steps of 0.025), h (one of 1, 0.5, 0.2, 0.1,
  0.05, 0.02, 0.01, 0.005, 0.002, 0.001), syncId.

  The four hours: 27.3, 25.6, 24.6, 23.6 °C (20:00 to 23:00). S(μ) = Σ (yᵢ − μ)²
  = 7.4675 + 4 (μ − 25.275)². The plot draws S(μ) for μ from 23 to 28 °C, the
  point at μ, the point at μ + h, the secant through both drawn across the
  plot, and, faint and dashed, the tangent at μ, slope dS/dμ = −2 Σ (yᵢ − μ)
  = −8 (25.275 − μ). The secant's slope is (S(μ + h) − S(μ)) / h
  = −8 (25.275 − μ) + 4h: it differs from the tangent's by exactly 4h, so as h
  shrinks the secant turns onto the tangent.

  The readout: S(μ), S(μ + h), the secant's slope as the slide computes it,
  the tangent's slope, and their difference (= 4h). μ moves in steps of 0.025
  and h on a 1-2-5 scale, so every S(μ + h) has at most six decimals and the
  readout shows it exactly.

  Numbers (μ = 25): S(25) = 7.77, tangent −2.2; h = 1: S(26) = 9.57, slope 1.8;
  h = 0.1: S(25.1) = 7.59, slope −1.8; h = 0.01: S(25.01) = 7.7484, slope
  −2.16; h = 0.001: S(25.001) = 7.767804, slope −2.196. They are the numbers of
  the slides "S Is Smallest at the Mean" and "The Derivative: How Fast S
  Changes".

  Moves: the h slider (left 1, right 0.001) or its buttons 1, 0.1, 0.01,
  0.001; the μ slider, or drag the point at μ along the curve. In presenter
  mode the audience window follows the presenter's μ and h (BroadcastChannel,
  same browser), as FitLine.vue does. The plot has the look of the static
  figures (./figure-look/figure-look.css); the controls keep the slides' type.
-->
<script>
// toFixed(d) without trailing zeros, a real minus sign, never "−0".
function fmt(v, d = 6) {
  const s = String(Number(Number(v).toFixed(d)))
  return (s === '-0' ? '0' : s).replace('-', '−')
}
</script>

<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import '../figure-look/figure-look.css'

const props = defineProps({
  // μ shown first, °C: 23.5 to 27, in steps of 0.025.
  mu: { type: Number, default: 25 },
  // h shown first: one of the values of H_LIST.
  h: { type: Number, default: 1 },
  // Two SecantTangent on one slide need different ids (presenter ↔ audience sync).
  syncId: { type: String, default: '' },
})

// ---- the four hours -----------------------------------------------------------------
const HOURS = [27.3, 25.6, 24.6, 23.6]                 // 21 July 2019, 20:00 to 23:00
const N = HOURS.length
const MU_HAT = HOURS.reduce((s, v) => s + v, 0) / N    // 25.275
const S = (mu) => HOURS.reduce((s, v) => s + (v - mu) ** 2, 0)
const dS = (mu) => -2 * N * (MU_HAT - mu)              // −8 (25.275 − μ)
const H_LIST = [1, 0.5, 0.2, 0.1, 0.05, 0.02, 0.01, 0.005, 0.002, 0.001]
const PRESETS = [0, 3, 6, 9]                           // indices of 1, 0.1, 0.01, 0.001
// μ is kept in thousandths: 23500 to 27000 in steps of 25.
const M_MIN = 23500
const M_MAX = 27000
const M_STEP = 25
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v))
const snapM = (m) => clamp(Math.round(m / M_STEP) * M_STEP, M_MIN, M_MAX)

function nearestH(h) {
  let best = 0
  H_LIST.forEach((v, i) => { if (Math.abs(Math.log(v / h)) < Math.abs(Math.log(H_LIST[best] / h))) best = i })
  return best
}

const m = ref(snapM(props.mu * 1000))
const hi = ref(nearestH(props.h > 0 ? props.h : 1))
const mu = computed(() => m.value / 1000)
const h = computed(() => H_LIST[hi.value])
const muH = computed(() => (m.value + h.value * 1000) / 1000)
const S0 = computed(() => S(mu.value))
const S1 = computed(() => S(muH.value))
const secant = computed(() => (S1.value - S0.value) / h.value)
const tangent = computed(() => dS(mu.value))

// ---- plot geometry ----------------------------------------------------------------
const XD = [23, 28]
const YD = [0, 40]
const boxRef = ref(null)
const svgRef = ref(null)
const W = ref(0)
const H = ref(0)
const M = { l: 48, r: 14, t: 12, b: 44 }
let ro = null

const sx = (v) => M.l + ((v - XD[0]) / (XD[1] - XD[0])) * (W.value - M.l - M.r)
const sy = (s) => H.value - M.b - ((s - YD[0]) / (YD[1] - YD[0])) * (H.value - M.t - M.b)
const sxInv = (px) => XD[0] + ((px - M.l) / (W.value - M.l - M.r)) * (XD[1] - XD[0])

const curve = computed(() => {
  if (!W.value) return ''
  let d = ''
  const steps = 160
  for (let i = 0; i <= steps; i++) {
    const v = XD[0] + ((XD[1] - XD[0]) * i) / steps
    d += `${i ? 'L' : 'M'}${sx(v).toFixed(1)} ${sy(S(v)).toFixed(1)}`
  }
  return d
})

// A straight line through (μ, S(μ)) with the given slope, across the whole plot
// (clipped to the frame by the clip path).
function lineAcross(slope) {
  if (!W.value) return { x1: 0, y1: 0, x2: 0, y2: 0 }
  const at = (v) => S0.value + slope * (v - mu.value)
  return { x1: sx(XD[0]), y1: sy(at(XD[0])), x2: sx(XD[1]), y2: sy(at(XD[1])) }
}
const secLine = computed(() => lineAcross(secant.value))
const tanLine = computed(() => lineAcross(tangent.value))

const p0 = computed(() => ({ x: sx(mu.value), y: sy(S0.value) }))
const p1 = computed(() => ({ x: sx(muH.value), y: sy(S1.value) }))

// The run h and the rise ΔS, drawn when they are long enough to read.
const run = computed(() => p1.value.x - p0.value.x)
const rise = computed(() => p0.value.y - p1.value.y)
const showRun = computed(() => run.value > 26)
const showRise = computed(() => Math.abs(rise.value) > 26 && run.value > 8)
// "μ + h" to the right of its line, unless it would leave the frame (μ + h near 28).
const p1Right = computed(() => p1.value.x + 46 < W.value - M.r)

const xTicks = [23, 24, 25, 26, 27, 28]
const yTicks = [0, 10, 20, 30, 40]
const TL = 6.25
const TM = 3.125
const tickPaths = computed(() => {
  if (!W.value) return { major: '', minor: '' }
  const l = M.l
  const r = W.value - M.r
  const t = M.t
  const b = H.value - M.b
  let major = ''
  let minor = ''
  for (const v of yTicks) {
    if (v === YD[0] || v === YD[1]) continue
    major += `M${l} ${sy(v)}h${TL}M${r} ${sy(v)}h${-TL}`
  }
  for (const v of xTicks) {
    if (v === XD[0] || v === XD[1]) continue
    major += `M${sx(v)} ${b}v${-TL}M${sx(v)} ${t}v${TL}`
  }
  for (let k = XD[0] * 5 + 1; k < XD[1] * 5; k++) {
    if (k % 5 === 0) continue
    minor += `M${sx(k / 5)} ${b}v${-TM}M${sx(k / 5)} ${t}v${TM}`
  }
  for (let v = YD[0] + 2; v < YD[1]; v += 2) {
    if (v % 10 === 0) continue
    minor += `M${l} ${sy(v)}h${TM}M${r} ${sy(v)}h${-TM}`
  }
  return { major, minor }
})

// ---- dragging the point at μ along the curve ----------------------------------------------
const cursor = ref('default')
let drag = null
function toSvg(e) {
  const mtx = svgRef.value?.getScreenCTM()
  if (!mtx) return null
  const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(mtx.inverse())
  return { x: p.x, y: p.y, k: mtx.a || 1 }
}
// On the point at μ, or on the curve near it.
function onCurve(p, touch) {
  const r = Math.max((touch ? 22 : 12) / p.k, 12)
  if (Math.hypot(p.x - p0.value.x, p.y - p0.value.y) < r) return true
  const v = sxInv(p.x)
  if (v < XD[0] || v > XD[1]) return false
  return Math.abs(p.y - sy(S(v))) < r && Math.abs(p.x - p0.value.x) < 80
}
function setFromX(px) { m.value = snapM(sxInv(px) * 1000) }
function onDown(e) {
  if (e.pointerType === 'mouse' && e.button !== 0) return
  e.stopPropagation()                       // no Slidev swipe in the plot
  const p = toSvg(e)
  if (!p || !onCurve(p, e.pointerType === 'touch')) return
  drag = { id: e.pointerId }
  e.currentTarget.setPointerCapture(e.pointerId)
  cursor.value = 'grabbing'
  setFromX(p.x)
  e.preventDefault()
}
function onMove(e) {
  const p = toSvg(e)
  if (!p) return
  if (!drag) {
    if (e.pointerType === 'mouse') cursor.value = onCurve(p, false) ? 'grab' : 'default'
    return
  }
  if (e.pointerId !== drag.id) return
  setFromX(p.x)
}
function onUp(e) {
  if (drag && e.pointerId === drag.id) {
    drag = null
    cursor.value = e.pointerType === 'mouse' ? 'grab' : 'default'
  }
}
function onLeave() { if (!drag) cursor.value = 'default' }

// ---- controls ------------------------------------------------------------------------
function blurAfterClick(e) { if (e?.detail) e.currentTarget.blur() }
function pickH(i, e) {
  hi.value = i
  blurAfterClick(e)
}
function onHInput(e) { hi.value = clamp(Math.round(Number(e.target.value)), 0, H_LIST.length - 1) }
function onMuInput(e) { m.value = snapM(Number(e.target.value)) }
// After a drag of a slider, arrows go back to the deck.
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

// ---- presenter ↔ audience: the same slide in another window follows ----------------------
const { $page, $renderContext } = useSlideContext()
const instance = Math.random().toString(36).slice(2)
const syncKey = () => `SecantTangent:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
let pending = 0
let touched = false
const stateJSON = () => JSON.stringify({ m: m.value, hi: hi.value })
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch([m, hi], () => {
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
  chan.onmessage = ({ data: msg }) => {
    if (!msg || msg.key !== syncKey() || msg.from === instance) return
    if (msg.type === 'state') {
      shared = msg.state
      touched = true
      const s = JSON.parse(msg.state)
      m.value = s.m
      hi.value = s.hi
    } else if (msg.type === 'hello' && touched) {
      post({ type: 'state', state: stateJSON() })
    }
  }
  post({ type: 'hello' })
}

onMounted(() => {
  ro = new ResizeObserver(([e]) => {
    W.value = Math.round(e.contentRect.width)
    H.value = Math.round(e.contentRect.height)
  })
  if (boxRef.value) ro.observe(boxRef.value)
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
  <section class="sct">
    <figure ref="boxRef" class="sct-plot">
      <svg
        v-if="W > 0 && H > 0"
        ref="svgRef"
        class="sct-svg ixf"
        :width="W"
        :height="H"
        :style="{ cursor }"
        role="img"
        :aria-label="`S of mu, a parabola; at mu ${fmt(mu, 3)} with h ${fmt(h)}: secant slope ${fmt(secant)}, tangent slope ${fmt(tangent)}`"
        @pointerdown="onDown"
        @pointermove="onMove"
        @pointerup="onUp"
        @pointercancel="onUp"
        @pointerleave="onLeave"
      >
        <defs>
          <clipPath :id="`sct-clip-${instance}`">
            <rect :x="M.l" :y="M.t" :width="W - M.l - M.r" :height="H - M.t - M.b" />
          </clipPath>
        </defs>
        <g :clip-path="`url(#sct-clip-${instance})`">
          <!-- μ and μ + h on the axis -->
          <line class="sct-drop" :x1="p0.x" :x2="p0.x" :y1="p0.y" :y2="H - M.b" />
          <line class="sct-drop" :x1="p1.x" :x2="p1.x" :y1="p1.y" :y2="H - M.b" />
          <path class="sct-curve" :d="curve" />
          <line class="sct-tan" :x1="tanLine.x1" :y1="tanLine.y1" :x2="tanLine.x2" :y2="tanLine.y2" />
          <line class="sct-sec" :x1="secLine.x1" :y1="secLine.y1" :x2="secLine.x2" :y2="secLine.y2" />
          <!-- the run h and the rise ΔS -->
          <template v-if="showRun">
            <line class="sct-rr" :x1="p0.x" :x2="p1.x" :y1="p0.y" :y2="p0.y" />
            <line class="sct-rr" :x1="p1.x" :x2="p1.x" :y1="p0.y" :y2="p1.y" />
            <text class="sct-rrlab ixf-text" :x="(p0.x + p1.x) / 2" :y="p0.y + (rise > 0 ? 18 : -8)" text-anchor="middle"><tspan class="ixf-it">h</tspan></text>
            <text v-if="showRise" class="sct-rrlab ixf-text" :x="p1.x + 7" :y="(p0.y + p1.y) / 2" dy="0.33em">Δ<tspan class="ixf-it">S</tspan></text>
          </template>
        </g>
        <circle class="sct-p1" :cx="p1.x" :cy="p1.y" r="5" />
        <circle class="sct-p0" :cx="p0.x" :cy="p0.y" r="6.5" />
        <!-- labels of the two points, on the axis, facing away from each other -->
        <text class="sct-axlab ixf-text" :x="p0.x - 5" :y="H - M.b - 9" text-anchor="end"><tspan class="ixf-it">μ</tspan></text>
        <text class="sct-axlab ixf-text" :x="p1Right ? p1.x + 5 : p1.x - 5" :y="H - M.b - 9" :text-anchor="p1Right ? 'start' : 'end'"><tspan class="ixf-it">μ</tspan> + <tspan class="ixf-it">h</tspan></text>
        <!-- legend, no frame -->
        <g class="sct-legend">
          <line class="sct-sec" :x1="M.l + 12" :x2="M.l + 40" :y1="M.t + 18" :y2="M.t + 18" />
          <text class="ixf-text" :x="M.l + 48" :y="M.t + 18" dy="0.33em">secant</text>
          <line class="sct-tan" :x1="M.l + 12" :x2="M.l + 40" :y1="M.t + 38" :y2="M.t + 38" />
          <text class="ixf-text" :x="M.l + 48" :y="M.t + 38" dy="0.33em">tangent at <tspan class="ixf-it">μ</tspan></text>
        </g>
        <rect class="ixf-frame" :x="M.l" :y="M.t" :width="W - M.l - M.r" :height="H - M.t - M.b" />
        <path class="ixf-minor" :d="tickPaths.minor" />
        <path class="ixf-ticks" :d="tickPaths.major" />
        <g>
          <text v-for="t in yTicks" :key="'y' + t" class="ixf-tl" :x="M.l - 6.25" :y="sy(t)" text-anchor="end" dy="0.33em">{{ t }}</text>
          <text v-for="t in xTicks" :key="'x' + t" class="ixf-tl" :x="sx(t)" :y="H - M.b + 16" text-anchor="middle">{{ t }}</text>
          <text class="ixf-label" :x="(M.l + W - M.r) / 2" :y="H - 6" text-anchor="middle"><tspan class="ixf-it">μ</tspan> (°C)</text>
          <text class="ixf-label" :transform="`translate(15 ${(M.t + H - M.b) / 2}) rotate(-90)`" text-anchor="middle"><tspan class="ixf-it">S</tspan>(<tspan class="ixf-it">μ</tspan>) (°C²)</text>
        </g>
      </svg>
    </figure>

    <aside class="sct-side">
      <div class="sct-controls">
        <div class="sct-slider">
          <span class="sct-sname">h</span>
          <input
            class="sct-range"
            type="range"
            min="0"
            :max="H_LIST.length - 1"
            step="1"
            :value="hi"
            aria-label="Step h, from 1 down to 0.001"
            :aria-valuetext="fmt(h)"
            @input="onHInput"
            @pointerdown.stop="releaseOnPointerUp"
            @keydown.esc="$event.target.blur()"
          >
          <span class="sct-sval">{{ fmt(h) }}</span>
        </div>
        <div class="sct-presets">
          <button
            v-for="p in PRESETS"
            :key="p"
            type="button"
            class="sct-btn"
            :class="{ on: p === hi }"
            @mousedown.prevent
            @pointerdown.stop
            @click="pickH(p, $event)"
          >{{ fmt(H_LIST[p]) }}</button>
        </div>
        <div class="sct-slider">
          <span class="sct-sname">μ</span>
          <input
            class="sct-range"
            type="range"
            :min="M_MIN"
            :max="M_MAX"
            :step="M_STEP"
            :value="m"
            aria-label="mu, degrees Celsius"
            :aria-valuetext="fmt(mu, 3)"
            @input="onMuInput"
            @pointerdown.stop="releaseOnPointerUp"
            @keydown.esc="$event.target.blur()"
          >
          <span class="sct-sval">{{ fmt(mu, 3) }}</span>
        </div>
      </div>

      <div class="sct-math">
        ({{ fmt(S1) }} − {{ fmt(S0) }}) / {{ fmt(h) }} = <b>{{ fmt(secant) }}</b>
      </div>

      <table class="sct-table">
        <tbody>
          <tr><th><i>S</i>(<i>μ</i>)</th><td>{{ fmt(S0) }}</td></tr>
          <tr><th><i>S</i>(<i>μ</i> + <i>h</i>)</th><td>{{ fmt(S1) }}</td></tr>
          <tr class="sec"><th>secant slope</th><td>{{ fmt(secant) }}</td></tr>
          <tr class="tan"><th>tangent slope</th><td>{{ fmt(tangent) }}</td></tr>
          <tr><th>secant − tangent</th><td>{{ fmt(secant - tangent) }} = 4<i>h</i></td></tr>
        </tbody>
      </table>
      <p class="sct-foot">Exactly 4<i>h</i> for this parabola:<br><span class="nw"><i>S</i> = 7.4675 + 4 (<i>μ</i> − 25.275)²</span></p>
    </aside>
  </section>
</template>

<style scoped>
/* The course look (theme/styles/tokens.css). The plot's type, frame and
   ticks: ./figure-look/figure-look.css. Controls as in DescentSteps.vue. */
.sct {
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr);
  grid-template-rows: minmax(0, 1fr);
  gap: 1.3rem;
  height: 21rem;               /* off a `class: fill` slide */
  min-height: 0;
  user-select: none;
  -webkit-user-select: none;
  color: var(--fg);
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
}
.sct-plot {
  margin: 0;
  min-width: 0;
  min-height: 0;
  position: relative;
  border: 1px solid var(--hair);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.015);
  overflow: hidden;
}
.sct-svg {
  position: absolute;
  inset: 0;
  display: block;
  touch-action: none;
  -webkit-tap-highlight-color: transparent;
}

/* ---- plot ---- */
.sct-curve { fill: none; stroke: var(--accent); stroke-width: 2.2; stroke-linejoin: round; }
.sct-sec { stroke: var(--warn); stroke-width: 1.8; stroke-linecap: round; }
.sct-tan { stroke: var(--fg); stroke-width: 1.4; stroke-dasharray: 6 4; opacity: 0.6; }
.sct-drop { stroke: var(--dim); stroke-width: 1; stroke-dasharray: 2 3; }
.sct-rr { stroke: var(--dim); stroke-width: 1; stroke-dasharray: 4 3; }
.sct-rrlab { fill: var(--fg-2); }
.sct-p0 { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.sct-p1 { fill: var(--warn); stroke: var(--bg); stroke-width: 1.5; }
.sct-axlab { fill: var(--fg-2); }
.sct-legend text { fill: var(--fg); }
/* Text in the plot keeps a thin edge of the background where it crosses a line. */
.sct-rrlab,
.sct-axlab,
.sct-legend text { paint-order: stroke; stroke: var(--bg); stroke-width: 4px; stroke-linejoin: round; }

/* ---- side panel ---- */
.sct-side {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 0.45rem;
  min-width: 0;
  min-height: 0;
}
.sct-controls { display: flex; flex-direction: column; gap: 0.3rem; }
.sct-slider {
  display: grid;
  grid-template-columns: 1.4rem minmax(0, 1fr) 4.2rem;
  align-items: center;
  gap: 0.7rem;
}
.sct-sname,
.sct-math,
.sct-table i,
.sct-foot i {
  font-family: KaTeX_Math, 'Times New Roman', serif;
  font-style: italic;
}
.sct-sname { font-size: 1.3em; text-align: center; }
.sct-sval { font-size: 1.05rem; color: var(--accent); text-align: right; }
.sct-range {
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
.sct-range:focus { outline: none; }
.sct-range::-webkit-slider-runnable-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.sct-range::-moz-range-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.sct-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 22px;
  height: 22px;
  margin-top: -10px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.sct-range::-moz-range-thumb {
  width: 22px;
  height: 22px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.sct-range:focus-visible::-webkit-slider-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.sct-range:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }

.sct-presets { display: flex; gap: 0.4rem; padding-left: 2.1rem; }
.sct-btn {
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
.sct-btn:hover,
.sct-btn:focus-visible { color: var(--accent); border-color: var(--accent); outline: none; }
.sct-btn.on { color: var(--bg); background: var(--accent); border-color: var(--accent); }
.sct-btn.on:hover { color: var(--bg); }

.sct-math {
  font-family: KaTeX_Main, 'Times New Roman', serif;
  font-style: normal;
  font-size: 1.2rem;
  white-space: nowrap;
}
.sct-math b { font-weight: 400; color: var(--warn); }

.sct-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 1rem;
  line-height: 1.35;
}
.sct-table th {
  font-weight: 400;
  color: var(--dim);
  text-align: left;
  padding: 0.05rem 0.3rem 0.05rem 0;
  white-space: nowrap;
}
.sct-table th i { color: var(--fg-2); font-size: 1.08em; }
.sct-table td {
  text-align: right;
  padding: 0.05rem 0;
  white-space: nowrap;
  color: var(--fg);
}
.sct-table td i { color: var(--dim); }
.sct-table tr + tr th,
.sct-table tr + tr td { border-top: 1px solid var(--hair); }
.sct-table tr.sec td { color: var(--warn); font-weight: 600; }
.sct-table tr.tan td { font-weight: 600; }

.sct-foot {
  margin: 0;
  font-size: 0.9rem;
  line-height: 1.3;
  color: var(--dim);
}
.sct-foot .nw { white-space: nowrap; }

@media (prefers-reduced-motion: reduce) {
  .sct-btn { transition: none; }
}
</style>
