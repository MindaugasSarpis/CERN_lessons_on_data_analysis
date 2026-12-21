<!--
  LineDescent — the walk of DescentValley seen on the data: the ten yearly
  means with their error bars and the line a·x + b of each step of gradient
  descent drawn over them (left), and S, the sum of squared misses, against
  the step number on a logarithmic axis (right).

    <LineDescent class="fig-fill mt-sm" />            on a `class: fill` slide
    <LineDescent mode="one" :steps="0" />             another opening state

  Props: eta (null: 0.003 for all ten years, 0.001 for one year per step),
  steps (500; any number up to 500, or 5000 for one year per step), mode
  ('all' or 'one'), best (true: the best line drawn dashed), syncId (two on
  one slide need different ids).

  Left: x = year − 2016, the means of public/data/yearly_means.json (six
  decimals), error bars ± 0.70 °C; the line of the step shown (thick), the
  lines of steps 0 to 9 and of 20, 50, 100, 200, 500, 1000, 2000 before it
  (faint), the best line a = −0.0555 °C a year, b = 7.4099 (dashed, toggled).
  Right: S − S_min (°C²), S_min = 4.1968, 10⁻⁶ to 10², steps 0 to 500 (0 to
  5000 for one year per step). The colours are those of DescentValley: the
  path c1, the lowest point c2.

  Controls as in DescentValley: η from 0.0005 to 0.0045 (with all ten years the
  track turns warn beyond 2 / 584.35 = 0.00342, where the steps grow), the
  steps shown (0, 1, 2, 3, 10, 100, 500; and 5000 for one year per step) or
  "play": 0 to the last in 4 s on a logarithmic clock; reset. Start (0, 7).
  Above the plots: "best line" shows or hides the dashed best line.
  "each step uses": "all ten years" (gradient descent: a ← a − η Σ 2 rᵢ xᵢ,
  b ← b − η Σ 2 rᵢ, rᵢ = a·xᵢ + b − yᵢ) or "one year" (stochastic gradient
  descent, as neural networks are trained: step k uses only the year
  2016 + (k − 1) mod 10, in that fixed order, so there are no random
  numbers). The point of that year is ringed.

  Numbers (all ten years, η = 0.003, from (0, 7)): S(0, 7) = 4.7074; step 1
  a = 0.0157 a year (0.157 per decade), b = 7.0096, S = 4.6792; step 500
  a = −0.0555 (−0.555 per decade), b = 7.4098, S = 4.1968. η = 0.004: the
  steps grow, S − S_min passes 100 at step 15 ("flies off at step 15").
  One year per step, η = 0.001: step 500 a = −0.0186, b = 7.1098, S = 4.4887;
  step 5000 a = −0.0644, b = 7.4181, S = 4.2136, and S swings between 4.208
  and 4.243 within each pass of ten years: near the best line, not at it.
  (One year per step with η = 0.01 ends at S = 10.5: the last year of each
  pass, x = 9, throws the line too far.)

  In presenter mode the audience window follows the presenter's mode, η,
  steps and the best line (BroadcastChannel, same browser), as FitLine.vue.
  The plots have the look of the static figures (./figure-look/figure-look.css).
-->
<script>
const MEANS = [7.604542, 6.50782, 7.974509, 7.269653, 6.831409, 7.247797, 6.599669, 8.310183, 7.272871, 5.982078]
const X = MEANS.map((_, i) => i)
const X0 = 2016
const SIGMA = 0.7
const START = { a: 0, b: 7 }
const MODES = {
  all: { label: 'all ten years', max: 500, eta: 0.003, steps: [0, 1, 2, 3, 10, 100, 500] },
  one: { label: 'one year', max: 5000, eta: 0.001, steps: [0, 1, 2, 3, 10, 100, 500, 5000] },
}
const ETA = { min: 0.0005, max: 0.0045, step: 0.0001 }
const ETA_TICKS = [0.001, 0.002, 0.003, 0.004]
const PLAY_MS = 4000
const GHOSTS = [20, 50, 100, 200, 500, 1000, 2000]
// the plots: temperature 5 to 9.5 °C over x −0.6 to 9.6; log10(S − S_min) from −6 to 2
const YR = [5, 9.5]
const XR = [-0.6, 9.6]
const LR = [-6, 2]
const TL = 6.25
const TM = 3.125

function S(a, b) {
  let s = 0
  for (let i = 0; i < X.length; i++) s += (a * X[i] + b - MEANS[i]) ** 2
  return s
}
function grad(a, b) {
  let ga = 0, gb = 0
  for (let i = 0; i < X.length; i++) { const r = a * X[i] + b - MEANS[i]; ga += 2 * r * X[i]; gb += 2 * r }
  return [ga, gb]
}
const round = (v, d) => Number(v.toFixed(d))
function fmt(v, d) {
  const s = Number(v).toFixed(d)
  return (/^-0\.?0*$/.test(s) ? s.slice(1) : s).replace('-', '−')
}
const fmtEta = (v) => v.toFixed(4).replace(/0$/, '')

// the best line from the five sums, and 2 / λmax: the largest η with which all ten years settle
const BEST = (() => {
  const n = X.length
  let sx = 0, sy = 0, sxx = 0, sxy = 0
  for (let i = 0; i < n; i++) { sx += X[i]; sy += MEANS[i]; sxx += X[i] ** 2; sxy += X[i] * MEANS[i] }
  const d = n * sxx - sx * sx
  const a = (n * sxy - sx * sy) / d, b = (sxx * sy - sx * sxy) / d
  const h11 = 2 * sxx, h22 = 2 * n, h12 = 2 * sx
  const tr = h11 + h22, det = h11 * h22 - h12 * h12
  return { a, b, S: S(a, b), etaMax: 2 / ((tr + Math.sqrt(tr * tr - 4 * det)) / 2) }
})()
</script>

<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'
import '../figure-look/figure-look.css'

const props = defineProps({
  eta: { type: Number, default: null },
  steps: { type: Number, default: 500 },
  mode: { type: String, default: 'all' },
  best: { type: Boolean, default: true },
  syncId: { type: String, default: 'line-descent' },
})

const reduceMotion = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
const clampEta = (v) => round(Math.min(ETA.max, Math.max(ETA.min, Math.round(v / ETA.step) * ETA.step)), 4)
const clampN = (k, m) => Math.max(0, Math.min(MODES[m].max, Math.round(k)))

// ---- the descent -------------------------------------------------------------------------
const mode = ref(MODES[props.mode] ? props.mode : 'all')
const eta = ref(clampEta(props.eta ?? MODES[mode.value].eta))
const n = ref(clampN(props.steps, mode.value))
const showBest = ref(props.best)
const cfg = computed(() => MODES[mode.value])

// every step from the start: a (a year), b, S
const rows = computed(() => {
  const max = cfg.value.max
  const A = new Float64Array(max + 1), B = new Float64Array(max + 1), SS = new Float64Array(max + 1)
  let a = START.a, b = START.b
  A[0] = a; B[0] = b; SS[0] = S(a, b)
  const one = mode.value === 'one'
  for (let k = 0; k < max; k++) {
    if (one) {
      const i = k % X.length
      const r = a * X[i] + b - MEANS[i]
      a -= eta.value * 2 * r * X[i]
      b -= eta.value * 2 * r
    } else {
      const [ga, gb] = grad(a, b)
      a -= eta.value * ga
      b -= eta.value * gb
    }
    A[k + 1] = a; B[k + 1] = b; SS[k + 1] = S(a, b)
  }
  return { A, B, S: SS }
})
// the first step whose S − S_min is above the plot (or not a number), or -1
const offAt = computed(() => {
  const s = rows.value.S
  for (let k = 0; k < s.length; k++) if (!(s[k] - BEST.S <= 10 ** LR[1])) return k
  return -1
})
const flown = computed(() => offAt.value >= 0 && offAt.value <= n.value)
const etaCut = computed(() => (mode.value === 'all' ? BEST.etaMax : Infinity))
const grows = computed(() => eta.value > etaCut.value)
// the year the step shown used (one year per step)
const usedYear = computed(() => (mode.value === 'one' && n.value > 0 ? (n.value - 1) % X.length : -1))

const readout = computed(() => {
  const k = n.value
  const a = rows.value.A[k], b = rows.value.B[k]
  const [ga, gb] = grad(a, b)
  return { a10: fmt(10 * a, 3), a: fmt(a, 4), b: fmt(b, 4), S: fmt(rows.value.S[k], 4), ga: fmt(ga, 2), gb: fmt(gb, 2) }
})
const status = computed(() => {
  if (flown.value) return { warn: true, text: `flies off at step ${offAt.value}` }
  if (grows.value) return { warn: true, text: 'the steps grow' }
  return null
})

// ---- geometry -----------------------------------------------------------------------------------
const plotRef = ref(null)
const W = ref(0)
const H = ref(0)
const M = { t: 8, b: 40 }
const geo = computed(() => {
  const w = W.value, h = H.value
  if (w < 300 || h < 160) return null
  const split = Math.round(w * 0.55)
  const L = { l: 46, r: split - 14, t: M.t, b: h - M.b }          // the data
  const R = { l: split + 50, r: w - 10, t: M.t, b: h - M.b }     // S against the step
  const sx = (x) => L.l + ((x - XR[0]) / (XR[1] - XR[0])) * (L.r - L.l)
  const sy = (y) => L.b - ((y - YR[0]) / (YR[1] - YR[0])) * (L.b - L.t)
  const max = cfg.value.max
  const kx = (k) => R.l + (k / max) * (R.r - R.l)
  const ly = (v) => R.b - ((v - LR[0]) / (LR[1] - LR[0])) * (R.b - R.t)
  // ticks pointing in on all four sides; minor ticks at every 0.5 °C and odd year, every decade, every fifth of a major step
  let major = '', minor = ''
  const yT = [5, 6, 7, 8, 9]
  for (const v of yT) major += `M${L.l} ${sy(v)}h${TL}M${L.r} ${sy(v)}h${-TL}`
  for (let v = 5.5; v < YR[1]; v += 1) minor += `M${L.l} ${sy(v)}h${TM}M${L.r} ${sy(v)}h${-TM}`
  const xT = [0, 2, 4, 6, 8]
  for (const x of xT) major += `M${sx(x)} ${L.b}v${-TL}M${sx(x)} ${L.t}v${TL}`
  for (const x of [1, 3, 5, 7, 9]) minor += `M${sx(x)} ${L.b}v${-TM}M${sx(x)} ${L.t}v${TM}`
  const lT = [-6, -4, -2, 0, 2]
  for (const v of lT) major += `M${R.l} ${ly(v)}h${TL}M${R.r} ${ly(v)}h${-TL}`
  for (const v of [-5, -3, -1, 1]) minor += `M${R.l} ${ly(v)}h${TM}M${R.r} ${ly(v)}h${-TM}`
  const kStep = max / 5
  const kT = [0, 1, 2, 3, 4, 5].map((i) => i * kStep)
  for (const k of kT) major += `M${kx(k)} ${R.b}v${-TL}M${kx(k)} ${R.t}v${TL}`
  for (let k = kStep / 5; k < max; k += kStep / 5) {
    if (Math.abs(k / kStep - Math.round(k / kStep)) < 1e-9) continue
    minor += `M${kx(k)} ${R.b}v${-TM}M${kx(k)} ${R.t}v${TM}`
  }
  return { w, h, L, R, sx, sy, kx, ly, major, minor, yT, xT, lT, kT }
})

// a line that flies off is held within ±10⁵ px of the plot, so its path stays plain numbers (no 1e+21)
const px = (v) => (Number.isFinite(v) ? Math.min(1e5, Math.max(-1e5, v)) : 1e5).toFixed(1)
const lineD = (a, b, g) => `M${px(g.sx(XR[0]))} ${px(g.sy(a * XR[0] + b))}L${px(g.sx(XR[1]))} ${px(g.sy(a * XR[1] + b))}`
const errD = computed(() => {
  const g = geo.value
  if (!g) return ''
  return MEANS.map((y, i) => {
    const x = g.sx(X[i])
    return `M${x} ${g.sy(y - SIGMA)}V${g.sy(y + SIGMA)}M${x - 3.75} ${g.sy(y - SIGMA)}h7.5M${x - 3.75} ${g.sy(y + SIGMA)}h7.5`
  }).join('')
})
// the faint lines: every step before the one shown up to 9, then a few
const ghosts = computed(() => {
  const g = geo.value
  if (!g) return ''
  const ks = []
  for (let k = 0; k < Math.min(n.value, 10); k++) ks.push(k)
  for (const k of GHOSTS) if (k < n.value) ks.push(k)
  return ks.map((k) => lineD(rows.value.A[k], rows.value.B[k], g)).join('')
})
const current = computed(() => (geo.value ? lineD(rows.value.A[n.value], rows.value.B[n.value], geo.value) : ''))
const bestD = computed(() => (geo.value ? lineD(BEST.a, BEST.b, geo.value) : ''))
// log10(S − S_min), held inside a few decades beyond the plot so a path that leaves it stays drawable
const lg = (s) => {
  const d = s - BEST.S
  if (!Number.isFinite(d)) return LR[1] + 4
  return Math.min(LR[1] + 4, Math.max(LR[0] - 2, Math.log10(Math.max(d, 1e-12))))
}
const curve = computed(() => {
  const g = geo.value
  if (!g) return ''
  const s = rows.value.S
  const last = flown.value ? offAt.value : n.value
  let d = ''
  for (let k = 0; k <= last; k++) d += `${k ? 'L' : 'M'}${g.kx(k).toFixed(1)} ${g.ly(lg(s[k])).toFixed(1)}`
  return d
})
const dot = computed(() => {
  const g = geo.value
  if (!g || flown.value) return null
  const v = lg(rows.value.S[n.value])
  if (v < LR[0] || v > LR[1]) return null
  return { x: g.kx(n.value), y: g.ly(v) }
})

// ---- play: n = (max + 1)^(t / 4 s) − 1, slow at the start as DescentValley's clock ---------------------
const { $page, $renderContext } = useSlideContext()
const isActive = useIsSlideActive()
const playing = ref(false)
let play = null
let raf = 0
const stepAt = (u, max) => (u >= 1 ? max : Math.max(0, Math.floor((max + 1) ** u - 1)))
const timeOf = (k, max) => (Math.log(k + 1) / Math.log(max + 1)) * PLAY_MS
function frame(now) {
  raf = 0
  if (!play) return
  if (!isActive.value || document.hidden) { stopPlay(); return }
  const max = cfg.value.max
  const u = (now - play.t0) / PLAY_MS
  const k = stepAt(u, max)
  if (k !== n.value) n.value = k
  if (u >= 1) stopPlay()
  else raf = requestAnimationFrame(frame)
}
function stopPlay() {
  play = null
  playing.value = false
  if (raf) { cancelAnimationFrame(raf); raf = 0 }
}
function togglePlay(e) {
  if (play) stopPlay()
  else {
    const max = cfg.value.max
    const from = n.value >= max ? 0 : n.value
    if (reduceMotion) n.value = max
    else {
      n.value = from
      play = { t0: performance.now() - timeOf(from, max) }
      playing.value = true
      raf = requestAnimationFrame(frame)
    }
  }
  touched = true
  blurAfterClick(e)
}
watch(isActive, (a) => { if (!a) stopPlay() })

// ---- the controls ------------------------------------------------------------------------------
function setSteps(k, e) { stopPlay(); n.value = k; touched = true; blurAfterClick(e) }
function setMode(m, e) {
  if (m === mode.value) { blurAfterClick(e); return }
  stopPlay()
  mode.value = m
  eta.value = MODES[m].eta
  n.value = clampN(n.value, m)
  touched = true
  blurAfterClick(e)
}
function toggleBest(e) { showBest.value = !showBest.value; touched = true; blurAfterClick(e) }
function reset(e) {
  stopPlay()
  mode.value = MODES[props.mode] ? props.mode : 'all'
  eta.value = clampEta(props.eta ?? MODES[mode.value].eta)
  n.value = clampN(props.steps, mode.value)
  showBest.value = props.best
  touched = true
  blurAfterClick(e)
}
function onEta(e) { eta.value = clampEta(Number(e.target.value)); touched = true }
function pickEta(v) { eta.value = v; touched = true }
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
function blurAfterClick(e) { if (e?.detail) e.currentTarget?.blur?.() }
const etaFrac = (v) => (v - ETA.min) / (ETA.max - ETA.min)

// ---- presenter ↔ audience: the same slide in another window follows ----------------------------
const instance = Math.random().toString(36).slice(2)
const syncKey = () => `LineDescent:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
let pending = 0
let touched = false
const stateJSON = () => JSON.stringify({ m: mode.value, eta: eta.value, n: n.value, best: showBest.value })
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch([mode, eta, n, showBest], () => {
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
      stopPlay()
      shared = m.state
      touched = true
      const s = JSON.parse(m.state)
      if (MODES[s.m]) mode.value = s.m
      if (typeof s.eta === 'number') eta.value = clampEta(s.eta)
      if (typeof s.n === 'number') n.value = clampN(s.n, mode.value)
      if (typeof s.best === 'boolean') showBest.value = s.best
    } else if (m.type === 'hello' && touched) {
      post({ type: 'state', state: stateJSON() })
    }
  }
  post({ type: 'hello' })
}

const uid = `ld-${Math.random().toString(36).slice(2)}`
let ro = null
onMounted(() => {
  ro = new ResizeObserver(([e]) => {
    W.value = Math.round(e.contentRect.width)
    H.value = Math.round(e.contentRect.height)
  })
  if (plotRef.value) ro.observe(plotRef.value)
  openSync()
})
onBeforeUnmount(() => {
  ro?.disconnect()
  stopPlay()
  if (pending) cancelAnimationFrame(pending)
  chan?.close()
  chan = null
})
</script>

<template>
  <section class="ld">
    <aside class="ld-side">
      <div class="ld-group">
        <div class="ld-label">step size <i>η</i> <span class="ld-value" :class="{ 'ld-warn': grows }">{{ fmtEta(eta) }}</span></div>
        <div class="ld-slider" :style="{ '--cut': Number.isFinite(etaCut) ? etaFrac(etaCut) : 2 }">
          <input
            class="ld-range"
            type="range"
            :min="ETA.min"
            :max="ETA.max"
            :step="ETA.step"
            :value="eta"
            aria-label="Step size eta"
            :aria-valuetext="fmtEta(eta)"
            @input="onEta"
            @pointerdown.stop="releaseOnPointerUp"
            @keydown.esc="$event.target.blur()"
          >
          <div class="ld-stops" aria-hidden="true">
            <span
              v-for="v in ETA_TICKS"
              :key="v"
              class="ld-stop"
              :class="{ on: Math.abs(v - eta) < 1e-9 }"
              :style="{ left: `calc(11px + (100% - 22px) * ${etaFrac(v)})` }"
              @pointerdown.stop.prevent="pickEta(v)"
            >{{ fmtEta(v) }}</span>
          </div>
        </div>
      </div>

      <div class="ld-group">
        <div class="ld-label ld-row">
          steps <span class="ld-value ld-n">{{ n }}</span>
          <button type="button" class="ld-btn ld-btn-main" tabindex="-1" @mousedown.prevent @pointerdown.stop @click="togglePlay">
            <svg viewBox="0 0 20 20" aria-hidden="true">
              <g v-if="playing"><rect x="5" y="4" width="3.4" height="12" rx="0.8" /><rect x="11.6" y="4" width="3.4" height="12" rx="0.8" /></g>
              <path v-else d="M6 3.8v12.4a.8.8 0 0 0 1.2.7l10-6.2a.8.8 0 0 0 0-1.4l-10-6.2A.8.8 0 0 0 6 3.8z" />
            </svg>
            {{ playing ? 'pause' : 'play' }}
          </button>
          <button type="button" class="ld-btn" tabindex="-1" @mousedown.prevent @pointerdown.stop @click="reset">reset</button>
        </div>
        <span class="ld-seg" role="group" aria-label="Steps shown">
          <button v-for="k in cfg.steps" :key="k" type="button" tabindex="-1" :class="{ on: !playing && n === k }" @mousedown.prevent @pointerdown.stop @click="setSteps(k, $event)">{{ k }}</button>
        </span>
      </div>

      <div class="ld-group">
        <div class="ld-label">each step uses</div>
        <span class="ld-seg" role="group" aria-label="Years used by each step">
          <button v-for="(m, id) in MODES" :key="id" type="button" tabindex="-1" :class="{ on: mode === id }" @mousedown.prevent @pointerdown.stop @click="setMode(id, $event)">{{ m.label }}</button>
        </span>
      </div>

      <div class="ld-readout" aria-live="polite">
        <template v-if="!flown">
          <div><span class="ld-k"><i>a</i></span><b>{{ readout.a10 }}</b> °C per decade</div>
          <div class="ld-dim"><span class="ld-k" />{{ readout.a }} °C a year</div>
          <div><span class="ld-k"><i>b</i></span><b>{{ readout.b }}</b> °C<span class="ld-k ld-k2"><i>S</i></span><b>{{ readout.S }}</b></div>
          <div v-if="mode === 'all'" class="ld-dim"><span class="ld-k" />∂S/∂a {{ readout.ga }} · ∂S/∂b {{ readout.gb }}</div>
          <div v-else class="ld-dim"><span class="ld-k" />{{ usedYear >= 0 ? `step ${n} used ${X0 + usedYear} only` : 'start (0, 7)' }}</div>
        </template>
        <div v-if="status" class="ld-status" :class="{ 'ld-warn': status.warn }">{{ status.text }}</div>
      </div>
    </aside>

    <figure class="ld-fig">
      <nav class="ld-views">
        <button type="button" class="ld-turn" tabindex="-1" :class="{ on: showBest }" @mousedown.prevent @pointerdown.stop @click="toggleBest">best line</button>
      </nav>
      <div ref="plotRef" class="ld-plot">
        <svg
          v-if="geo"
          class="ld-svg ixf"
          :viewBox="`0 0 ${geo.w} ${geo.h}`"
          :width="geo.w"
          :height="geo.h"
          role="img"
          :aria-label="`The ten yearly means and the line of step ${n}: a = ${readout.a} a year, b = ${readout.b}; right, S above its lowest value against the step`"
        >
          <defs>
            <clipPath :id="`${uid}-l`"><rect :x="geo.L.l" :y="geo.L.t" :width="geo.L.r - geo.L.l" :height="geo.L.b - geo.L.t" /></clipPath>
            <clipPath :id="`${uid}-r`"><rect :x="geo.R.l" :y="geo.R.t" :width="geo.R.r - geo.R.l" :height="geo.R.b - geo.R.t" /></clipPath>
          </defs>

          <!-- left: the data and the lines -->
          <g :clip-path="`url(#${uid}-l)`">
            <path class="ld-ghost" :d="ghosts" />
            <path v-if="showBest" class="ld-best" :d="bestD" />
            <path class="ld-err" :d="errD" />
            <path class="ld-line" :d="current" />
            <circle v-if="usedYear >= 0" class="ld-used" :cx="geo.sx(X[usedYear])" :cy="geo.sy(MEANS[usedYear])" r="9" />
            <g class="ld-pts">
              <circle v-for="(y, i) in MEANS" :key="i" :cx="geo.sx(X[i])" :cy="geo.sy(y)" r="4.5" />
            </g>
          </g>
          <g class="ld-legend ixf-text" :transform="`translate(${geo.L.l + 12} ${geo.L.b - 36})`">
            <path class="ld-line" d="M0 0h22" />
            <text x="28" y="0" dy="0.33em">step {{ n }}</text>
            <template v-if="showBest">
              <path class="ld-best" d="M0 20h22" />
              <text x="28" y="20" dy="0.33em">best line</text>
            </template>
          </g>
          <rect class="ixf-frame" :x="geo.L.l" :y="geo.L.t" :width="geo.L.r - geo.L.l" :height="geo.L.b - geo.L.t" />
          <text v-for="v in geo.yT" :key="'y' + v" class="ixf-tl" :x="geo.L.l - 6.25" :y="geo.sy(v)" text-anchor="end" dy="0.33em">{{ v }}</text>
          <text v-for="x in geo.xT" :key="'x' + x" class="ixf-tl" :x="geo.sx(x)" :y="geo.L.b + 17" text-anchor="middle">{{ X0 + x }}</text>
          <text class="ixf-label" :x="(geo.L.l + geo.L.r) / 2" :y="geo.h - 4" text-anchor="middle">year</text>
          <text class="ixf-label" text-anchor="middle" :transform="`translate(13 ${(geo.L.t + geo.L.b) / 2}) rotate(-90)`">temperature (°C)</text>

          <!-- right: S above its lowest value, against the step -->
          <g :clip-path="`url(#${uid}-r)`">
            <path class="ld-curve" :d="curve" />
          </g>
          <circle v-if="dot" class="ld-dot" :cx="dot.x" :cy="dot.y" r="4" />
          <text class="ixf-text ld-note" :x="geo.R.r - 8" :y="geo.R.t + 16" text-anchor="end"><tspan class="ixf-it">S</tspan><tspan dy="0.3em" font-size="0.75em">min</tspan><tspan dy="-0.3em"> = {{ fmt(BEST.S, 4) }}</tspan></text>
          <rect class="ixf-frame" :x="geo.R.l" :y="geo.R.t" :width="geo.R.r - geo.R.l" :height="geo.R.b - geo.R.t" />
          <text v-for="v in geo.lT" :key="'l' + v" class="ixf-tl" :x="geo.R.l - 6.25" :y="geo.ly(v)" text-anchor="end" dy="0.33em">10<tspan dy="-0.5em" font-size="0.75em">{{ fmt(v, 0) }}</tspan></text>
          <text v-for="k in geo.kT" :key="'k' + k" class="ixf-tl" :x="geo.kx(k)" :y="geo.R.b + 17" text-anchor="middle">{{ k }}</text>
          <text class="ixf-label" :x="(geo.R.l + geo.R.r) / 2" :y="geo.h - 4" text-anchor="middle">step</text>
          <text class="ixf-label" text-anchor="middle" :transform="`translate(${geo.R.l - 40} ${(geo.R.t + geo.R.b) / 2}) rotate(-90)`"><tspan class="ixf-it">S</tspan> − <tspan class="ixf-it">S</tspan><tspan dy="0.3em" font-size="0.75em">min</tspan><tspan dy="-0.3em"> (°C²)</tspan></text>

          <path class="ixf-minor" :d="geo.minor" />
          <path class="ixf-ticks" :d="geo.major" />
        </svg>
      </div>
    </figure>
  </section>
</template>

<style scoped>
/* A <section> holding an <aside> and a <figure>, as DescentValley: the theme's
   rule for the direct <div> children of a fig-fill block leaves them alone. */
.ld {
  --ld-c1: var(--x3d-c1, var(--c1, #f8b64f));
  --ld-c2: var(--x3d-c2, var(--c2, #6edb98));
  display: grid;
  grid-template-columns: 15rem minmax(0, 1fr);
  grid-template-rows: minmax(0, 1fr);
  gap: 1rem;
  align-self: stretch;
  min-width: 0;
  min-height: 22rem;
  user-select: none;
  -webkit-user-select: none;
  color: var(--fg);
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
}

/* ---- the controls: those of DescentValley ---- */
.ld-side { display: flex; flex-direction: column; gap: 0.5rem; min-width: 0; min-height: 0; }
.ld-group { display: flex; flex-direction: column; gap: 0.25rem; }
.ld-label {
  display: flex;
  align-items: baseline;
  gap: 0.5rem;
  font-size: 0.875rem;
  font-weight: 500;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--dim);
}
.ld-label i { font-family: KaTeX_Math, 'Times New Roman', serif; text-transform: none; letter-spacing: 0; font-size: 1.15em; color: var(--fg); }
.ld-value { margin-left: auto; font-size: 1rem; letter-spacing: 0; text-transform: none; color: var(--accent); }
.ld-warn { color: var(--warn) !important; }

.ld-slider { position: relative; padding-bottom: 1.1rem; touch-action: none; }
.ld-range {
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
.ld-range:focus { outline: none; }
/* with all ten years the track turns warn where η is larger than 2 / 584.35: the steps grow */
.ld-range::-webkit-slider-runnable-track {
  height: 2px;
  border-radius: 1px;
  background: linear-gradient(to right,
    color-mix(in srgb, var(--dim) 60%, transparent) calc(11px + (100% - 22px) * var(--cut)),
    var(--warn) calc(11px + (100% - 22px) * var(--cut)));
}
.ld-range::-moz-range-track {
  height: 2px;
  border-radius: 1px;
  background: linear-gradient(to right,
    color-mix(in srgb, var(--dim) 60%, transparent) calc(11px + (100% - 22px) * var(--cut)),
    var(--warn) calc(11px + (100% - 22px) * var(--cut)));
}
.ld-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 22px;
  height: 22px;
  margin-top: -10px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.ld-range::-moz-range-thumb { width: 22px; height: 22px; border: none; border-radius: 50%; background: var(--accent); }
.ld-range:focus-visible::-webkit-slider-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.ld-range:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.ld-stops { position: absolute; left: 0; right: 0; bottom: 0; height: 1.1rem; }
.ld-stop {
  position: absolute;
  top: 0;
  transform: translateX(-50%);
  padding: 0 0.2rem;
  font-size: 0.875rem;
  line-height: 1.1rem;
  color: var(--dim);
  cursor: pointer;
}
.ld-stop.on { color: var(--accent); }

.ld-seg {
  display: flex;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  overflow: hidden;
}
.ld-seg button {
  flex: 1 1 auto;
  font-family: inherit;
  font-size: 0.875rem;
  font-weight: 500;
  font-variant-numeric: tabular-nums;
  color: var(--fg-2);
  background: none;
  border: none;
  padding: 0.3rem 0.2rem;
  cursor: pointer;
  white-space: nowrap;
  transition: color 0.3s, background-color 0.3s;
}
.ld-seg button + button { border-left: 1px solid var(--hair-strong); }
.ld-seg button:focus { outline: none; }
.ld-seg button:hover { color: var(--accent); }
.ld-seg button.on { color: var(--accent); background: color-mix(in srgb, var(--accent) 12%, transparent); }

.ld-row { display: flex; align-items: center; gap: 0.4rem; }
.ld-label.ld-row { align-items: center; }
.ld-n { margin-left: 0; min-width: 2.4rem; }
.ld-label .ld-btn:first-of-type { margin-left: auto; }
.ld-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-family: var(--font-sans);
  font-size: 0.875rem;
  font-weight: 500;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.22rem 0.6rem;
  cursor: pointer;
  transition: color 0.3s, border-color 0.3s;
}
.ld-btn svg { width: 14px; height: 14px; fill: currentColor; }
.ld-btn:hover { color: var(--accent); border-color: var(--accent); }
.ld-btn:focus { outline: none; }
.ld-btn-main { width: 5.6rem; justify-content: center; color: var(--accent); border-color: color-mix(in srgb, var(--accent) 55%, transparent); }

.ld-readout {
  display: flex;
  flex-direction: column;
  gap: 0.12rem;
  margin-top: auto;
  font-size: 1rem;
  line-height: 1.25;
  white-space: nowrap;
}
.ld-readout b { font-weight: 500; color: var(--accent); margin-right: 0.3rem; }
.ld-k { display: inline-block; width: 2.9rem; color: var(--dim); font-size: 0.875rem; letter-spacing: 0.06em; }
.ld-k i { font-family: KaTeX_Math, 'Times New Roman', serif; font-size: 1.15rem; letter-spacing: 0; color: var(--fg); }
.ld-dim { color: var(--dim); font-size: 0.875rem; }
.ld-k2 { width: auto; margin: 0 0.45rem 0 0.9rem; }
.ld-status { font-weight: 600; }

/* ---- the plots: the look of the static figures ---- */
.ld-fig { margin: 0; display: flex; flex-direction: column; gap: 0.3rem; min-width: 0; min-height: 0; }
.ld-views { display: flex; justify-content: flex-end; gap: 0.5rem; }
.ld-turn {
  font-family: inherit;
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.32rem 0.7rem;
  cursor: pointer;
  transition: color 0.3s, background-color 0.3s;
}
.ld-turn:hover { color: var(--accent); }
.ld-turn:focus { outline: none; }
.ld-turn.on { color: var(--accent); background: color-mix(in srgb, var(--accent) 12%, transparent); }
.ld-views .ld-seg button { padding: 0.32rem 0.7rem; }
.ld-plot { position: relative; flex: 1 1 0; min-height: 0; }
.ld-svg { position: absolute; inset: 0; display: block; overflow: visible; }

.ld-err { fill: none; stroke: var(--dim); stroke-width: 1.2; opacity: 0.55; }
.ld-pts circle { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.ld-used { fill: none; stroke: var(--ld-c1); stroke-width: 1.6; }
.ld-ghost { fill: none; stroke: var(--ld-c1); stroke-width: 1; opacity: 0.3; }
.ld-line { fill: none; stroke: var(--ld-c1); stroke-width: 2.6; stroke-linecap: round; }
.ld-best { fill: none; stroke: var(--ld-c2); stroke-width: 1.6; stroke-dasharray: 7 5; }
.ld-legend text { fill: var(--fg); paint-order: stroke; stroke: var(--bg); stroke-width: 3px; stroke-linejoin: round; }
.ld-curve { fill: none; stroke: var(--ld-c1); stroke-width: 1.8; stroke-linejoin: round; }
.ld-dot { fill: var(--ld-c1); stroke: var(--bg); stroke-width: 1.5; }
.ld-note { fill: var(--fg); }

@media (prefers-reduced-motion: reduce) {
  .ld-seg button, .ld-btn, .ld-turn { transition: none; }
}
</style>
