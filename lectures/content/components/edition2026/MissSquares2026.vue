<!--
  MissSquares — one number μ for four hours of 21 July 2019, and how far it
  misses each of them: the picture of the slides "One Number for Four Hours"
  to "S Is Smallest at the Mean", built up one layer per slide.

    <MissSquares stage="misses" class="fig-fill mt-sm" />   the points, the line μ and the misses
    <MissSquares stage="squares" class="fig-fill mt-sm" />  + each miss squared, drawn as a square
    <MissSquares class="fig-fill mt-sm" />                  + S(μ) on the right, its tangent, its bottom
    <MissSquares :mu="26" />                                μ shown first (23.5 to 27, steps of 0.025)
    <MissSquares sync-id="b" />                             two on one slide need different ids

  Props: stage ('misses' | 'squares' | 'curve', default 'curve'), mu (default
  25), syncId. The left plot keeps its scale and place in all three stages, so
  going from slide to slide the same picture gains layers; its two axes have
  the same number of pixels per °C, so a square looks square.

  The four hours: 27.3, 25.6, 24.6, 23.6 °C (20:00 to 23:00). A miss is
  yᵢ − μ (above the line: amber, below: teal), its square is drawn on its
  stick, to the right of it. S(μ) = Σ (yᵢ − μ)² = 4 (μ − 25.275)² + 7.4675,
  dS/dμ = −2 Σ (yᵢ − μ) = −2 (101.1 − 4μ). All in whole multiples of 0.025 °C,
  so the numbers are exact: S(23.5) = 20.07, S(24) = 13.97, S(25) = 7.77
  (5.29 + 0.36 + 0.16 + 1.96, dS/dμ = −2.2), S(25.275) = 7.4675 → 7.47
  (dS/dμ = 0.0), S(26) = 9.57 (+5.8), S(27) = 19.37. The squares are shown to
  two decimals; where that rounds them (μ not a multiple of 0.1) the sum is
  written with ≈.

  Controls: the slider μ, the buttons "25", "26" and "the mean"; a press or a
  drag in the left plot puts the line there, in the right plot puts μ there.
  In presenter mode the audience window follows the presenter's μ
  (BroadcastChannel, same browser), as FitLine.vue does. The plots have the
  look of the static figures (./figure-look/figure-look.css); the controls
  keep the slides' type.
-->
<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import '../figure-look/figure-look.css'

const props = defineProps({
  // 'misses', 'squares' or 'curve': how many layers the picture has.
  stage: { type: String, default: 'curve' },
  // μ shown first, °C: 23.5 to 27, in steps of 0.025.
  mu: { type: Number, default: 25 },
  // Two MissSquares on one slide need different ids (presenter ↔ audience sync).
  syncId: { type: String, default: '' },
})
const stage = computed(() => (['misses', 'squares', 'curve'].includes(props.stage) ? props.stage : 'curve'))
const showSquares = computed(() => stage.value !== 'misses')
const showCurve = computed(() => stage.value === 'curve')

// ---- the four hours, in whole 1/40 °C ---------------------------------------------
const HOURS = [20, 21, 22, 23]
const VALUES = [27.3, 25.6, 24.6, 23.6]                // 21 July 2019, 20:00 to 23:00
const Y40 = VALUES.map((v) => Math.round(v * 40))       // 1092, 1024, 984, 944
const SUM40 = Y40.reduce((s, v) => s + v, 0)            // 4044 = 101.1 · 40
const MEAN = SUM40 / 160                                // 25.275
const K_MIN = 23.5 * 40                                 // μ = k / 40
const K_MAX = 27 * 40
const K_MEAN = SUM40 / 4                                // 1011
const PRESETS = [
  { k: 1000, text: '25' },
  { k: 1040, text: '26' },
  { k: K_MEAN, text: 'the mean' },
]
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v))
const kOf = (mu) => clamp(Math.round(mu * 40), K_MIN, K_MAX)
const Sof = (mu) => VALUES.reduce((s, v) => s + (v - mu) ** 2, 0)

const k = ref(kOf(props.mu))
const mu = computed(() => k.value / 40)

// Numbers as Python's round(x, 3) prints them, with a real minus sign.
function r3(v) {
  const s = String(Number(Number(v).toFixed(3)))
  return (s === '-0' ? '0' : s).replace('-', '−')
}
const signed = (s) => (s.startsWith('−') || s === '0' ? s : `+${s}`)
const muText = computed(() => r3(mu.value))

// Each hour: its miss (in 1/40 °C), the miss and its square as text.
const rows = computed(() => Y40.map((y, i) => {
  const d = y - k.value
  const sq = d * d                                       // in 1/1600 °C²
  return {
    i,
    hour: `${HOURS[i]}:00`,
    value: VALUES[i].toFixed(1),
    d,
    miss: signed(r3(d / 40)),
    square: (Math.round(sq / 16) / 100).toFixed(2),
    exact: sq % 16 === 0,
  }
}))
const S1600 = computed(() => rows.value.reduce((s, r) => s + r.d * r.d, 0))
const SText = computed(() => (Math.round(S1600.value / 16) / 100).toFixed(2))
const sumText = computed(() => rows.value.map((r) => r.square).join(' + '))
// The plain sum of the misses: "2.3 + 0.6 − 0.4 − 1.4", and its total.
const missSumText = computed(() => rows.value.map((r, j) => {
  const m = r.miss.replace(/^[+−]/, '')
  if (j === 0) return r.d < 0 ? `−${m}` : m
  return `${r.d < 0 ? '−' : '+'} ${m}`
}).join(' '))
const missTotal = computed(() => signed(r3((SUM40 - 4 * k.value) / 40)))
const sumSign = computed(() => (rows.value.every((r) => r.exact) ? '=' : '≈'))
// dS/dμ = −2 Σ dᵢ / 40, in tenths: 2k − 2022 (exact).
const slope10 = computed(() => 2 * k.value - SUM40 / 2)
const slopeText = computed(() => {
  const v = slope10.value
  if (v === 0) return '0.0'
  return `${v > 0 ? '+' : '−'}${(Math.abs(v) / 10).toFixed(1)}`
})

// ---- the left plot: the hours, the line μ, the misses -------------------------------------
const leftRef = ref(null)
const leftSvg = ref(null)
const LW = ref(0)
const LH = ref(0)
const ML = { l: 44, r: 12, t: 12, b: 44 }
const U = 2.45                     // °C of the y axis per hour of the x axis: a 2.4 °C square fits
const XN = [19.72, 24.1]           // hours that must show: the first label, the last square
const YN = [22.9, 28.05]           // °C that must show: the labels above and below the points
const lgeo = computed(() => {
  const pw = Math.max(1, LW.value - ML.l - ML.r)
  const ph = Math.max(1, LH.value - ML.t - ML.b)
  const ppc = Math.min(pw / ((XN[1] - XN[0]) * U), ph / (YN[1] - YN[0]))   // px per °C, both axes
  const xc = (XN[0] + XN[1]) / 2
  const yc = (YN[0] + YN[1]) / 2
  const xh = pw / ppc / U / 2
  const yh = ph / ppc / 2
  return { pw, ph, ppc, x0: xc - xh, x1: xc + xh, y0: yc - yh, y1: yc + yh }
})
const lx = (h) => ML.l + ((h - lgeo.value.x0) / (lgeo.value.x1 - lgeo.value.x0)) * lgeo.value.pw
const ly = (t) => ML.t + lgeo.value.ph - ((t - lgeo.value.y0) / (lgeo.value.y1 - lgeo.value.y0)) * lgeo.value.ph
const lyInv = (py) => lgeo.value.y0 + ((ML.t + lgeo.value.ph - py) / lgeo.value.ph) * (lgeo.value.y1 - lgeo.value.y0)

const TL = 6.25
const TM = 3.125
const lYTicks = computed(() => {
  const out = []
  for (let t = Math.ceil(lgeo.value.y0); t <= lgeo.value.y1; t++) out.push(t)
  return out
})
const lXTicks = computed(() => {
  const out = []
  for (let h = Math.ceil(lgeo.value.x0); h <= lgeo.value.x1; h++) out.push(h)
  return out
})
const lTicks = computed(() => {
  if (!LW.value) return { major: '', minor: '' }
  const l = ML.l
  const r = ML.l + lgeo.value.pw
  const t = ML.t
  const b = ML.t + lgeo.value.ph
  let major = ''
  let minor = ''
  for (const v of lYTicks.value) major += `M${l} ${ly(v)}h${TL}M${r} ${ly(v)}h${-TL}`
  for (const h of lXTicks.value) major += `M${lx(h)} ${b}v${-TL}M${lx(h)} ${t}v${TL}`
  for (let v = Math.ceil(lgeo.value.y0 * 5) / 5; v < lgeo.value.y1; v += 0.2) {
    if (Math.abs(v - Math.round(v)) < 1e-6) continue
    minor += `M${l} ${ly(v)}h${TM}M${r} ${ly(v)}h${-TM}`
  }
  for (let h = Math.ceil(lgeo.value.x0 * 4) / 4; h < lgeo.value.x1; h += 0.25) {
    if (Math.abs(h - Math.round(h)) < 1e-6) continue
    minor += `M${lx(h)} ${b}v${-TM}M${lx(h)} ${t}v${TM}`
  }
  return { major, minor }
})

// One stick per hour from the line to the point; its square to the right of it.
const sticks = computed(() => {
  if (!LW.value) return []
  const yl = ly(mu.value)
  const side = lgeo.value.ppc
  return rows.value.map((r) => {
    const x = lx(HOURS[r.i])
    const yp = ly(VALUES[r.i])
    const up = r.d > 0
    const a = Math.abs(r.d / 40) * side                  // the side of the square, px
    return {
      ...r,
      x,
      yl,
      yp,
      cls: r.d > 0 ? 'mss-up' : r.d < 0 ? 'mss-down' : 'mss-zero',
      sq: { x, y: Math.min(yl, yp), w: a, h: a },
      lab: { x: x - 3, y: up || r.d === 0 ? yp - 9 : yp + 19 },   // from the stick rightwards, clear of the square before
    }
  })
})

// ---- the right plot: S(μ) ------------------------------------------------------------------
const rightRef = ref(null)
const rightSvg = ref(null)
const RW = ref(0)
const RH = ref(0)
const MR = { l: 40, r: 12, t: 12, b: 42 }
const XD = [23.5, 27]
const YD = [5, 21]
const rx = (m) => MR.l + ((m - XD[0]) / (XD[1] - XD[0])) * (RW.value - MR.l - MR.r)
const ry = (s) => RH.value - MR.b - ((s - YD[0]) / (YD[1] - YD[0])) * (RH.value - MR.t - MR.b)
const rxInv = (px) => XD[0] + ((px - MR.l) / (RW.value - MR.l - MR.r)) * (XD[1] - XD[0])
const rXTicks = [24, 25, 26, 27]
const rYTicks = [5, 10, 15, 20]
const rTicks = computed(() => {
  if (!RW.value) return { major: '', minor: '' }
  const l = MR.l
  const r = RW.value - MR.r
  const t = MR.t
  const b = RH.value - MR.b
  let major = ''
  let minor = ''
  for (const v of rYTicks) {
    if (v === YD[0]) continue
    major += `M${l} ${ry(v)}h${TL}M${r} ${ry(v)}h${-TL}`
  }
  for (const v of rXTicks) {
    if (v === XD[1]) continue
    major += `M${rx(v)} ${b}v${-TL}M${rx(v)} ${t}v${TL}`
  }
  for (let v = 6; v < YD[1]; v++) {
    if (v % 5 === 0) continue
    minor += `M${l} ${ry(v)}h${TM}M${r} ${ry(v)}h${-TM}`
  }
  for (let i = 1; i < 14; i++) {
    const v = XD[0] + i * 0.25
    if (Math.abs(v - Math.round(v)) < 1e-6) continue
    minor += `M${rx(v)} ${b}v${-TM}M${rx(v)} ${t}v${TM}`
  }
  return { major, minor }
})
const curve = computed(() => {
  if (!RW.value) return ''
  let d = ''
  const n = 120
  for (let i = 0; i <= n; i++) {
    const m = XD[0] + ((XD[1] - XD[0]) * i) / n
    d += `${i ? 'L' : 'M'}${rx(m).toFixed(1)} ${ry(Sof(m)).toFixed(1)}`
  }
  return d
})
// The tangent at μ: 60 px each way along its direction on the screen.
const tangent = computed(() => {
  if (!RW.value) return null
  const x = rx(mu.value)
  const y = ry(Sof(mu.value))
  const pxPerMu = (RW.value - MR.l - MR.r) / (XD[1] - XD[0])
  const pxPerS = (RH.value - MR.t - MR.b) / (YD[1] - YD[0])
  const dx = 1
  const dy = -(slope10.value / 10) * (pxPerS / pxPerMu)
  const len = Math.hypot(dx, dy)
  const L = 60
  return { x1: x - (dx / len) * L, y1: y - (dy / len) * L, x2: x + (dx / len) * L, y2: y + (dy / len) * L, x, y }
})

// ---- pointer: press or drag in a plot moves μ ---------------------------------------------
let drag = null
function svgPoint(svg, e) {
  const m = svg?.getScreenCTM()
  if (!m) return null
  return new DOMPoint(e.clientX, e.clientY).matrixTransform(m.inverse())
}
function muFrom(which, e) {
  if (which === 'left') {
    const p = svgPoint(leftSvg.value, e)
    return p ? lyInv(p.y) : null
  }
  const p = svgPoint(rightSvg.value, e)
  return p ? rxInv(p.x) : null
}
function onDown(which, e) {
  if (e.pointerType === 'mouse' && e.button !== 0) return
  e.stopPropagation()                       // no Slidev swipe in the plot
  const m = muFrom(which, e)
  if (m == null) return
  drag = { id: e.pointerId, which }
  e.currentTarget.setPointerCapture(e.pointerId)
  k.value = kOf(m)
  e.preventDefault()
}
function onMove(e) {
  if (!drag || e.pointerId !== drag.id) return
  const m = muFrom(drag.which, e)
  if (m != null) k.value = kOf(m)
}
function onUp(e) {
  if (drag && e.pointerId === drag.id) drag = null
}

// ---- controls ---------------------------------------------------------------------------------
function blurAfterClick(e) { if (e?.detail) e.currentTarget.blur() }
function pick(v, e) {
  k.value = v
  blurAfterClick(e)
}
function onMuInput(e) {
  k.value = clamp(Math.round(Number(e.target.value)), K_MIN, K_MAX)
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
const syncKey = () => `MissSquares:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
let pending = 0
let touched = false
const stateJSON = () => JSON.stringify({ k: k.value })
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch(k, () => {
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
      k.value = kOf(JSON.parse(m.state).k / 40)
    } else if (m.type === 'hello' && touched) {
      post({ type: 'state', state: stateJSON() })
    }
  }
  post({ type: 'hello' })
}

let ro = null
function observe(el) { if (el && ro) ro.observe(el) }
onMounted(() => {
  ro = new ResizeObserver((entries) => {
    for (const e of entries) {
      const w = Math.round(e.contentRect.width)
      const h = Math.round(e.contentRect.height)
      if (e.target === leftRef.value) { LW.value = w; LH.value = h }
      if (e.target === rightRef.value) { RW.value = w; RH.value = h }
    }
  })
  observe(leftRef.value)
  observe(rightRef.value)
  openSync()
})
watch(rightRef, (el, old) => {
  if (old && ro) ro.unobserve(old)
  observe(el)
})
onBeforeUnmount(() => {
  ro?.disconnect()
  if (pending) cancelAnimationFrame(pending)
  chan?.close()
  chan = null
})
</script>

<template>
  <section class="mss">
    <div class="mss-left">
    <figure ref="leftRef" class="mss-plot">
      <svg
        v-if="LW > 0 && LH > 0"
        ref="leftSvg"
        class="mss-svg ixf"
        :width="LW"
        :height="LH"
        role="img"
        :aria-label="`The four hours of 21 July 2019 and the line mu = ${muText}; misses ${rows.map((r) => r.miss).join(', ')}`"
        @pointerdown="onDown('left', $event)"
        @pointermove="onMove"
        @pointerup="onUp"
        @pointercancel="onUp"
      >
        <defs>
          <clipPath :id="`mss-lclip-${instance}`">
            <rect :x="ML.l" :y="ML.t" :width="lgeo.pw" :height="lgeo.ph" />
          </clipPath>
        </defs>
        <g :clip-path="`url(#mss-lclip-${instance})`">
          <g v-if="showSquares" class="mss-squares">
            <rect
              v-for="s in sticks"
              :key="'q' + s.i"
              :class="s.cls"
              :x="s.sq.x"
              :y="s.sq.y"
              :width="s.sq.w"
              :height="s.sq.h"
            />
          </g>
          <line class="mss-guess" :x1="ML.l" :x2="ML.l + lgeo.pw" :y1="ly(mu)" :y2="ly(mu)" />
          <g class="mss-sticks">
            <line v-for="s in sticks" :key="'s' + s.i" :class="s.cls" :x1="s.x" :x2="s.x" :y1="s.yl" :y2="s.yp" />
          </g>
          <g class="mss-points">
            <circle v-for="s in sticks" :key="'p' + s.i" :cx="s.x" :cy="s.yp" r="4.5" />
          </g>
          <g class="mss-labs">
            <text v-for="s in sticks" :key="'l' + s.i" :class="s.cls" class="ixf-text" :x="s.lab.x" :y="s.lab.y" text-anchor="start">{{ s.miss }}</text>
          </g>
          <text class="mss-guesslab ixf-text" :x="ML.l + lgeo.pw - 8" :y="ly(mu) - 7" text-anchor="end"><tspan class="ixf-it">μ</tspan> = {{ muText }}</text>
        </g>
        <rect class="ixf-frame" :x="ML.l" :y="ML.t" :width="lgeo.pw" :height="lgeo.ph" />
        <path class="ixf-minor" :d="lTicks.minor" />
        <path class="ixf-ticks" :d="lTicks.major" />
        <g>
          <text v-for="t in lYTicks" :key="'ly' + t" class="ixf-tl" :x="ML.l - 6.25" :y="ly(t)" text-anchor="end" dy="0.33em">{{ t }}</text>
          <text v-for="h in lXTicks.filter((v) => v >= 20 && v <= 23)" :key="'lx' + h" class="ixf-tl" :x="lx(h)" :y="ML.t + lgeo.ph + 16" text-anchor="middle">{{ h }}:00</text>
          <text class="ixf-label" :x="ML.l + lgeo.pw / 2" :y="LH - 6" text-anchor="middle">hour, 21 July 2019</text>
          <text class="ixf-label" :transform="`translate(15 ${ML.t + lgeo.ph / 2}) rotate(-90)`" text-anchor="middle">temperature (°C)</text>
        </g>
      </svg>
    </figure>
    <div class="mss-read">
      <div class="mss-line">
        Σ (<i>y<sub>i</sub></i> − <i>μ</i>) = {{ missSumText }} = <b>{{ missTotal }}</b>
      </div>
      <div class="mss-line" :class="{ 'mss-hidden': !showSquares }" :aria-hidden="!showSquares">
        <i>S</i> = Σ (<i>y<sub>i</sub></i> − <i>μ</i>)² = {{ sumText }} {{ sumSign }} <b>{{ SText }}</b>
      </div>
    </div>
    </div>

    <aside class="mss-side">
      <div class="mss-mu">
        <div class="mss-slider">
          <span class="mss-sname">μ</span>
          <input
            class="mss-range"
            type="range"
            :min="K_MIN"
            :max="K_MAX"
            step="1"
            :value="k"
            aria-label="The guess mu, degrees Celsius"
            :aria-valuetext="muText"
            @input="onMuInput"
            @pointerdown.stop="releaseOnPointerUp"
            @keydown.esc="$event.target.blur()"
          >
          <span class="mss-sval">{{ muText }}</span>
        </div>
        <div class="mss-presets">
          <button
            v-for="p in PRESETS"
            :key="p.k"
            type="button"
            class="mss-btn"
            :class="{ on: p.k === k }"
            @mousedown.prevent
            @pointerdown.stop
            @click="pick(p.k, $event)"
          >{{ p.text }}</button>
        </div>
      </div>

      <figure v-if="showCurve" ref="rightRef" class="mss-plot mss-right">
        <svg
          v-if="RW > 0 && RH > 0"
          ref="rightSvg"
          class="mss-svg ixf"
          :width="RW"
          :height="RH"
          role="img"
          :aria-label="`S of mu, a parabola with its bottom at 25.275; at mu = ${muText}, S = ${SText}, slope ${slopeText}`"
          @pointerdown="onDown('right', $event)"
          @pointermove="onMove"
          @pointerup="onUp"
          @pointercancel="onUp"
        >
          <defs>
            <clipPath :id="`mss-rclip-${instance}`">
              <rect :x="MR.l" :y="MR.t" :width="RW - MR.l - MR.r" :height="RH - MR.t - MR.b" />
            </clipPath>
          </defs>
          <line class="mss-min" :x1="rx(MEAN)" :x2="rx(MEAN)" :y1="MR.t" :y2="RH - MR.b" />
          <text class="mss-minlab ixf-text" :x="rx(MEAN) + 6" :y="MR.t + 16">25.275</text>
          <g :clip-path="`url(#mss-rclip-${instance})`">
            <path class="mss-curve" :d="curve" />
            <line v-if="tangent" class="mss-tan" :x1="tangent.x1" :y1="tangent.y1" :x2="tangent.x2" :y2="tangent.y2" />
          </g>
          <circle class="mss-bottom" :cx="rx(MEAN)" :cy="ry(7.4675)" r="4" />
          <circle v-if="tangent" class="mss-dot" :cx="tangent.x" :cy="tangent.y" r="5.5" />
          <rect class="ixf-frame" :x="MR.l" :y="MR.t" :width="RW - MR.l - MR.r" :height="RH - MR.t - MR.b" />
          <path class="ixf-minor" :d="rTicks.minor" />
          <path class="ixf-ticks" :d="rTicks.major" />
          <g>
            <text v-for="t in rYTicks" :key="'ry' + t" class="ixf-tl" :x="MR.l - 6.25" :y="ry(t)" text-anchor="end" dy="0.33em">{{ t }}</text>
            <text v-for="t in rXTicks" :key="'rx' + t" class="ixf-tl" :x="rx(t)" :y="RH - MR.b + 16" :text-anchor="t === 27 ? 'end' : 'middle'">{{ t }}</text>
            <text class="ixf-label" :x="(MR.l + RW - MR.r) / 2" :y="RH - 6" text-anchor="middle"><tspan class="ixf-it">μ</tspan> (°C)</text>
            <text class="ixf-label" :transform="`translate(14 ${(MR.t + RH - MR.b) / 2}) rotate(-90)`" text-anchor="middle"><tspan class="ixf-it">S</tspan>(<tspan class="ixf-it">μ</tspan>) (°C²)</text>
          </g>
        </svg>
      </figure>

      <table v-else class="mss-table">
        <thead>
          <tr>
            <th>hour</th><th>value (°C)</th><th>miss (°C)</th>
            <th v-if="showSquares">square (°C²)</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="r in rows" :key="r.i">
            <td>{{ r.hour }}</td><td>{{ r.value }}</td>
            <td :class="r.d > 0 ? 'mss-up' : r.d < 0 ? 'mss-down' : ''">{{ r.miss }}</td>
            <td v-if="showSquares">{{ r.square }}</td>
          </tr>
        </tbody>
      </table>

      <div v-if="showCurve" class="mss-line mss-slope">
        d<i>S</i>/d<i>μ</i> = −2 Σ (<i>y<sub>i</sub></i> − <i>μ</i>) = <b>{{ slopeText }}</b>
      </div>
    </aside>
  </section>
</template>

<style scoped>
/* The course look (theme/styles/tokens.css). The plots' type, frame and
   ticks: ./figure-look/figure-look.css. */
.mss {
  display: grid;
  grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr);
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
.mss-left {
  display: flex;
  flex-direction: column;
  gap: 0.45rem;
  min-width: 0;
  min-height: 0;
}
.mss-left .mss-plot { flex: 1 1 0; }
.mss-plot {
  margin: 0;
  min-width: 0;
  min-height: 0;
  position: relative;
  border: 1px solid var(--hair);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.015);
  overflow: hidden;
}
.mss-svg {
  position: absolute;
  inset: 0;
  display: block;
  touch-action: none;
  cursor: pointer;
  -webkit-tap-highlight-color: transparent;
}

/* ---- left plot ---- */
.mss-guess { stroke: var(--accent); stroke-width: 2.2; }
.mss-guesslab { fill: var(--accent); }
.mss-sticks line { stroke-width: 2.2; stroke-linecap: butt; }
.mss-sticks .mss-up { stroke: var(--warn); }
.mss-sticks .mss-down { stroke: var(--ok); }
.mss-squares rect { stroke-width: 1.2; }
.mss-squares .mss-up { fill: color-mix(in srgb, var(--warn) 16%, transparent); stroke: var(--warn); }
.mss-squares .mss-down { fill: color-mix(in srgb, var(--ok) 16%, transparent); stroke: var(--ok); }
.mss-squares .mss-zero { display: none; }
.mss-points circle { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.mss-labs .mss-up { fill: var(--warn); }
.mss-labs .mss-down { fill: var(--ok); }
.mss-labs .mss-zero { fill: var(--fg-2); }

/* ---- right plot ---- */
.mss-curve { fill: none; stroke: var(--accent); stroke-width: 2.2; stroke-linejoin: round; }
.mss-min { stroke: var(--dim); stroke-width: 1; stroke-dasharray: 4 4; }
.mss-minlab { fill: var(--dim); }
.mss-tan { stroke: var(--fg); stroke-width: 1.5; stroke-linecap: round; }
.mss-bottom { fill: var(--bg); stroke: var(--dim); stroke-width: 1.5; }
.mss-dot { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
/* Text in a plot keeps a thin edge of the background where it crosses a line. */
.mss-labs text,
.mss-guesslab,
.mss-minlab { paint-order: stroke; stroke: var(--bg); stroke-width: 4px; stroke-linejoin: round; }

/* ---- side panel ---- */
.mss-side {
  display: flex;
  flex-direction: column;
  gap: 0.6rem;
  min-width: 0;
  min-height: 0;
}
.mss-right { flex: 1 1 0; }
.mss-mu { display: flex; flex-direction: column; gap: 0.3rem; }
.mss-slider {
  display: grid;
  grid-template-columns: 1.4rem minmax(0, 1fr) 4.2rem;
  align-items: center;
  gap: 0.7rem;
}
.mss-sname,
.mss-table i {
  font-family: KaTeX_Math, 'Times New Roman', serif;
  font-style: italic;
}
.mss-sname { font-size: 1.3em; text-align: center; }
.mss-sval { font-size: 1.05rem; color: var(--accent); text-align: right; }
.mss-range {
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
.mss-range:focus { outline: none; }
.mss-range::-webkit-slider-runnable-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.mss-range::-moz-range-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.mss-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 22px;
  height: 22px;
  margin-top: -10px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.mss-range::-moz-range-thumb {
  width: 22px;
  height: 22px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.mss-range:focus-visible::-webkit-slider-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.mss-range:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }

.mss-presets { display: flex; gap: 0.4rem; padding-left: 2.1rem; }
.mss-btn {
  font-family: var(--font-sans);
  font-size: 1rem;
  font-weight: 500;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.15rem 0.6rem;
  cursor: pointer;
  font-variant-numeric: tabular-nums;
  transition: color 0.3s var(--ease), border-color 0.3s var(--ease);
}
.mss-btn:hover,
.mss-btn:focus-visible { color: var(--accent); border-color: var(--accent); outline: none; }
.mss-btn.on { color: var(--bg); background: var(--accent); border-color: var(--accent); }
.mss-btn.on:hover { color: var(--bg); }

.mss-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 1rem;
  line-height: 1.45;
  margin-top: 0.4rem;
}
.mss-table th {
  font-weight: 400;
  font-size: 0.95rem;
  color: var(--dim);
  text-align: right;
  padding: 0 0.4rem 0.2rem;
  border-bottom: 1px solid var(--hair-strong);
  white-space: nowrap;
}
.mss-table td {
  text-align: right;
  padding: 0.1rem 0.4rem;
  white-space: nowrap;
  color: var(--fg-2);
}
.mss-table th:first-child,
.mss-table td:first-child { text-align: left; color: var(--dim); }
.mss-table td.mss-up { color: var(--warn); }
.mss-table td.mss-down { color: var(--ok); }

.mss-read {
  display: flex;
  flex-direction: column;
  gap: 0.1rem;
  padding-left: 0.3rem;
}
.mss-hidden { visibility: hidden; }
.mss-slope { padding-left: 0.3rem; }
/* The readouts in the plots' face: its minus sign has the width of its plus. */
.mss-line {
  font-family: var(--font-figure);
  font-size: 1.15rem;
  white-space: nowrap;
}
.mss-line b { font-weight: 400; color: var(--accent); }
.mss-line i { font-style: italic; }
.mss-line sub { font-size: 0.7em; }

@media (prefers-reduced-motion: reduce) {
  .mss-btn { transition: none; }
}
</style>
