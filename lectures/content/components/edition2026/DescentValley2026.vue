<!--
  DescentValley — S(a, b) = Σ (a·x + b − y)² of a straight line through the
  ten yearly means of the weather log, as a surface over the slope a and the
  intercept b that turns in 3D, with the path of gradient descent on it
  recomputed live from the step size η, the number of steps and the start.

    <DescentValley class="fig-fill mt-sm" />          on a `class: fill` slide
    <DescentValley :eta="0.004" :steps="10" />        another opening state

  Props: eta (0.003), steps (500; one of 0 to 500), start (0, 1 or 2: the
  presets below), syncId (two on one slide need different ids).

  The look and the turning are those of the explainer line-fit-valley of
  slidev-addon-explain3d (its engine draws the frame: prepareScene, drawFrame,
  createMotion, createPainter, openSync): the same axes, surface, views and
  presenter ↔ audience sync, the view kept when η changes. A drag turns and
  tilts it, a double-click or double-tap goes back to the opening view; it
  turns by itself (60 s a turn) only while its slide is shown.

  Controls at the left: η from 0.0005 to 0.0045 (the track turns warn beyond
  2 / 584.35 = 0.00342, where the steep direction swings ever wider), the steps
  shown (0, 1, 2, 3, 10, 100, 500, or "play": 0 to 500 in 4 s on a logarithmic
  clock, so the first steps are seen one by one), three starts on the surface:
  (0, 7), (0.4, 7.1), (−1.0, 7.7), slope in °C per decade. A path that leaves
  the box is cut at its edge, and the readout says "flies off at step k".

  Numbers (x = year − 2016, y the yearly means of public/data/yearly_means.json,
  six decimals): at (0, 7) S = 4.7074, ∂S/∂a = −5.24, ∂S/∂b = −3.20 (a in °C a
  year); step 1 with η = 0.003: a = 0.0157 a year (0.157 per decade), b = 7.0096;
  step 500: −0.0555 a year (−0.555 per decade), 7.4098, S = 4.1968; the lowest
  point (−0.5553 per decade, 7.4099), S = 4.1968. The steepness across the
  valley and along it: 584.35 and 5.647, 103 times.
-->
<script>
const MEANS = [7.604542, 6.50782, 7.974509, 7.269653, 6.831409, 7.247797, 6.599669, 8.310183, 7.272871, 5.982078]
const X = MEANS.map((_, i) => i)
const MAX_STEPS = 500
const STEP_CHOICES = [0, 1, 2, 3, 10, 100, 500]
const ETA = { min: 0.0005, max: 0.0045, step: 0.0001 }
const ETA_TICKS = [0.001, 0.002, 0.003, 0.004]
const PLAY_MS = 4000
// The box (slope in °C per decade, intercept, S), as in line-fit-valley.
const BOX = [[-1.2, 0.5], [6.85, 7.75], [4.0, 5.4]]
const GRID = { nx: 97, ny: 97 }
// Starts on the surface (S below its rim at 5.4): slope per decade, intercept.
const STARTS = [
  { a: 0, b: 7, label: '(0, 7)' },
  { a: 0.4, b: 7.1, label: '(0.4, 7.1)' },
  { a: -1.0, b: 7.7, label: '(−1.0, 7.7)' },
]
const TICK_LEN = 6.25            // the explainers' tick length (LOOK.tickLen)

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
// toFixed with a real minus sign and never "−0.000".
function fmt(v, d) {
  const s = Number(v).toFixed(d)
  return (/^-0\.?0*$/.test(s) ? s.slice(1) : s).replace('-', '−')
}
// η as the slides write it: 0.003, 0.0035, 0.004.
const fmtEta = (v) => v.toFixed(4).replace(/0$/, '')

// The best line, from the five sums, and the steepest direction: 2 / λmax is the largest η that settles.
const BEST = (() => {
  const n = X.length
  let sx = 0, sy = 0, sxx = 0, sxy = 0
  for (let i = 0; i < n; i++) { sx += X[i]; sy += MEANS[i]; sxx += X[i] ** 2; sxy += X[i] * MEANS[i] }
  const d = n * sxx - sx * sx
  const a = (n * sxy - sx * sy) / d, b = (sxx * sy - sx * sxy) / d
  const h11 = 2 * sxx, h22 = 2 * n, h12 = 2 * sx
  const tr = h11 + h22, det = h11 * h22 - h12 * h12
  const lmax = (tr + Math.sqrt(tr * tr - 4 * det)) / 2
  return { a, b, S: S(a, b), etaMax: 2 / lmax }
})()

// The surface: 97 × 97 heights over the box's floor (slope per decade), as line-fit-valley's make.mjs.
const HEIGHTS = (() => {
  const z = []
  for (let j = 0; j < GRID.ny; j++) {
    const b = BOX[1][0] + ((BOX[1][1] - BOX[1][0]) * j) / (GRID.ny - 1)
    for (let i = 0; i < GRID.nx; i++) {
      const a10 = BOX[0][0] + ((BOX[0][1] - BOX[0][0]) * i) / (GRID.nx - 1)
      z.push(round(S(a10 / 10, b), 4))
    }
  }
  return z
})()

const AXES = [
  { label: 'slope a (°C per decade)', lo: BOX[0][0], hi: BOX[0][1], len: 1.7, ticks: [-1, -0.5, 0, 0.5], decimals: 1 },
  { label: 'intercept b (°C)', lo: BOX[1][0], hi: BOX[1][1], len: 1.25, ticks: [7, 7.25, 7.5, 7.75], decimals: 2 },
  { label: 'S (°C²)', lo: BOX[2][0], hi: BOX[2][1], len: 0.9, ticks: [4.5, 5.0], decimals: 1 },
]
const BASE_SPEC = {
  explain3d: 1,
  name: 'descent-valley',
  label: 'S(a, b) of a straight line through the ten yearly means, as a surface over the slope and the intercept: a narrow valley, with the path of gradient descent on it; drag to turn',
  axes: AXES,
  view: { azim: 150, elev: 35, dist: 5, turn: 60 },
  views: [
    { id: 'along', label: 'along the valley', azim: 147.5, elev: 10 },
    { id: 'across', label: 'across it', azim: 57.5, elev: 10 },
    { id: 'above', label: 'from above', azim: -90, elev: 90 },
  ],
  key: { label: 'S (°C²)', ticks: [4.2, 4.5, 5, 5.4], decimals: 1 },
  layers: [
    { type: 'surface', grid: { nx: GRID.nx, ny: GRID.ny }, z: 'data:S', palette: 'viridis', range: [4.19, 5.4] },
    { type: 'marker', at: [round(10 * BEST.a, 4), round(BEST.b, 4), round(BEST.S, 4)], label: '(−0.56, 7.41)', color: 'c2', lift: 0.1, dx: 10, dy: 14 },
  ],
}

const inBox = (p) => p.every((v, k) => Number.isFinite(v) && v >= BOX[k][0] && v <= BOX[k][1])
// From q (in the box) towards p (out of it): where the segment meets the box.
function exitPoint(q, p) {
  let t = 1
  for (let k = 0; k < 3; k++) {
    const d = p[k] - q[k]
    if (!Number.isFinite(p[k])) { t = 0; continue }
    if (p[k] > BOX[k][1]) t = Math.min(t, (BOX[k][1] - q[k]) / d)
    else if (p[k] < BOX[k][0]) t = Math.min(t, (BOX[k][0] - q[k]) / d)
  }
  return q.map((v, k) => v + (Number.isFinite(p[k]) ? (p[k] - v) * t : 0))
}
</script>

<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref, shallowRef, watch } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'
import { prepareScene, drawFrame, createMotion, createPainter, openSync } from 'slidev-addon-explain3d'

const props = defineProps({
  eta: { type: Number, default: 0.003 },
  steps: { type: Number, default: MAX_STEPS },
  start: { type: Number, default: 0 },
  syncId: { type: String, default: 'descent-valley' },
})

const reduceMotion = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
const clampEta = (v) => Math.min(ETA.max, Math.max(ETA.min, Math.round(v / ETA.step) * ETA.step))

// ---- the descent -------------------------------------------------------------------------
const eta = ref(round(clampEta(props.eta), 4))
const n = ref(Math.max(0, Math.min(MAX_STEPS, Math.round(props.steps))))
const startId = ref(STARTS[props.start] ? props.start : 0)

// every step from the start: [a (a year), b, S]
const rows = computed(() => {
  const s = STARTS[startId.value]
  let a = s.a / 10, b = s.b
  const out = [[a, b, S(a, b)]]
  for (let k = 0; k < MAX_STEPS; k++) {
    const [ga, gb] = grad(a, b)
    a -= eta.value * ga
    b -= eta.value * gb
    out.push([a, b, S(a, b)])
  }
  return out
})
// the first step whose point is out of the box (slope per decade), or -1
const offAt = computed(() => rows.value.findIndex((r) => !inBox([10 * r[0], r[1], r[2]])))
const flown = computed(() => offAt.value >= 0 && offAt.value <= n.value)
const grows = computed(() => eta.value > BEST.etaMax)

const readout = computed(() => {
  const [a, b, s] = rows.value[n.value]
  const [ga, gb] = grad(a, b)
  return {
    a10: fmt(10 * a, 3), a: fmt(a, 4), b: fmt(b, 4), S: fmt(s, 4),
    ga: fmt(ga, 2), gb: fmt(gb, 2),
  }
})
const status = computed(() => {
  if (flown.value) return { warn: true, text: `flies off at step ${offAt.value}` }
  if (grows.value) return { warn: true, text: 'the steps grow' }
  return null
})

// the path's layers: the line up to step n, cut where it leaves the box; the start; where it ends
function pathSpec() {
  const pa = [], pb = [], ps = []
  let end = null
  for (let k = 0; k <= n.value; k++) {
    const r = rows.value[k]
    const p = [10 * r[0], r[1], r[2]]
    if (inBox(p)) { pa.push(p[0]); pb.push(p[1]); ps.push(p[2]); end = p; continue }
    end = exitPoint(end, p)
    pa.push(end[0]); pb.push(end[1]); ps.push(end[2])
    break
  }
  const s = STARTS[startId.value]
  const r4 = (v) => round(v, 5)
  return {
    explain3d: 1,
    name: 'descent-path',
    label: 'the path of gradient descent',
    axes: AXES,
    layers: [
      { type: 'line', x: pa.map(r4), y: pb.map(r4), z: ps.map(r4), color: 'c1', width: 2.4, lift: 0.08 },
      { type: 'marker', at: [s.a, s.b, round(S(s.a / 10, s.b), 4)], label: `start ${s.label}`, color: 'c1', lift: 0.1 },
      { type: 'marker', at: end.map(r4), label: flown.value ? 'flies off' : '', color: flown.value ? 'warn' : 'c1', radius: 3.8, lift: 0.09, dx: 10, dy: 14 },
    ],
  }
}

// ---- the scene -------------------------------------------------------------------------------
const failed = ref('')
let scene = null
let baseLayers = []
let motion = null
let pathDirty = true
try {
  scene = prepareScene(BASE_SPEC, { S: HEIGHTS })
  baseLayers = scene.layers
  motion = createMotion(scene, { reduceMotion })
} catch (e) {
  failed.value = String(e?.message || e)
  console.error(`[DescentValley] ${failed.value}`)
}
const ready = ref(!!scene)
function rebuildPath() {
  pathDirty = false
  scene.layers = [...baseLayers, ...prepareScene(pathSpec(), {}).layers]
}

// ---- size ---------------------------------------------------------------------------------------
const plotRef = ref(null)
const itemsG = ref(null)
const W = ref(0)
const H = ref(0)
let ro = null
let painter = null

// ---- drawing and the clock ---------------------------------------------------------------------
const { $page, $renderContext } = useSlideContext()
const isActive = useIsSlideActive()
const live = computed(() => $renderContext?.value === 'slide' || $renderContext?.value === 'presenter')
const thumb = computed(() => $renderContext?.value === 'overview' || $renderContext?.value === 'previewNext')
const frame = shallowRef(null)
const tick = ref(0)
let raf = 0
let dragging = null
let slow = false
let tooSlow = false
let lastAt = 0
let gap = 0
let gapN = 0
let play = null                   // { t0 }: the path grows from step 0 to 500

function draw(coarse) {
  if (!scene || !W.value || !H.value || !itemsG.value || failed.value) return
  try {
    if (pathDirty) rebuildPath()
    painter ||= createPainter(itemsG.value)
    const f = drawFrame(scene, { azim: motion.azim, elev: motion.elev, state: motion.state }, { width: W.value, height: H.value }, { live: true, coarse: coarse || thumb.value })
    painter.paint(f.items)
    frame.value = f
  } catch (e) {
    failed.value = String(e?.message || e)
    console.error(`[DescentValley] ${failed.value}`)
  }
}
// play: a logarithmic clock, n = 501^(t / 4 s) − 1: step 1 at 0.45 s, 3 at 0.9 s, 10 at 1.5 s, 100 at 3 s
const stepAt = (u) => (u >= 1 ? MAX_STEPS : Math.max(0, Math.floor((MAX_STEPS + 1) ** u - 1)))
const timeOf = (k) => (Math.log(k + 1) / Math.log(MAX_STEPS + 1)) * PLAY_MS
function loop(now) {
  raf = 0
  if (!motion || failed.value) return
  const shown = isActive.value && live.value && !document.hidden
  let moving = motion.step(now, shown && !dragging) || !!dragging
  if (play) {
    if (!shown) stopPlay()
    else {
      const u = (now - play.t0) / PLAY_MS
      const k = stepAt(u)
      if (k !== n.value) { n.value = k; changed(false) }
      if (u >= 1) stopPlay(); else moving = true
    }
  }
  draw(moving && slow)
  if (moving) {
    if (lastAt) {
      const g = now - lastAt
      gap = gapN ? 0.8 * gap + 0.2 * g : g
      gapN++
      if (gapN > 8 && gap > 34 && !slow) { slow = true; gapN = 0 }
      else if (gapN > 8 && gap > 80 && slow && !tooSlow) { tooSlow = true; motion.spinning = false; tick.value++ }
    }
    lastAt = now
    kick()
  } else {
    lastAt = 0
    tick.value++
  }
}
function kick() { if (!raf && typeof requestAnimationFrame !== 'undefined') raf = requestAnimationFrame(loop) }
watch([ready, W, H], () => nextTick(() => { draw(false); kick() }))
watch([isActive, live], () => kick())
// a new η, start or number of steps: a new path, the view as it is
watch([eta, startId, n], () => { pathDirty = true; kick() }, { flush: 'sync' })

// ---- the controls ----------------------------------------------------------------------------
const playing = ref(false)
function stopPlay() { play = null; playing.value = false }
function togglePlay(e) {
  if (!ready.value) return
  if (play) stopPlay()
  else {
    const from = n.value >= MAX_STEPS ? 0 : n.value
    if (reduceMotion) n.value = MAX_STEPS
    else {
      n.value = from
      play = { t0: performance.now() - timeOf(from) }
      playing.value = true
    }
  }
  touchedHere = true
  blurAfterClick(e)
  changed()
}
function setSteps(k, e) { stopPlay(); n.value = k; touchedHere = true; blurAfterClick(e); changed() }
function setStart(i, e) { startId.value = i; touchedHere = true; blurAfterClick(e); changed() }
function reset(e) {
  stopPlay()
  eta.value = round(clampEta(props.eta), 4)
  startId.value = STARTS[props.start] ? props.start : 0
  n.value = Math.max(0, Math.min(MAX_STEPS, Math.round(props.steps)))
  touchedHere = true
  blurAfterClick(e)
  changed()
}
function onEta(e) {
  eta.value = round(clampEta(Number(e.target.value)), 4)
  touchedHere = true
  changed()
}
function pickEta(v) { eta.value = v; touchedHere = true; changed() }
// a slider dragged with the pointer gives the arrow keys back to the deck when let go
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

// ---- pointer on the picture: drag to turn and tilt, double-click or double-tap to reset ------------
let lastTap = { t: 0, x: 0, y: 0 }
function onDown(e) {
  if (!ready.value || (e.pointerType === 'mouse' && e.button !== 0)) return
  e.stopPropagation()
  e.preventDefault()
  const now = performance.now()
  if (now - lastTap.t < 380 && Math.hypot(e.clientX - lastTap.x, e.clientY - lastTap.y) < 30) {
    lastTap.t = 0
    motion.toView(null, now)
    changed()
    return
  }
  lastTap = { t: now, x: e.clientX, y: e.clientY }
  const r = plotRef.value.getBoundingClientRect()
  dragging = { id: e.pointerId, x: e.clientX, y: e.clientY, w: r.width, h: r.height, moved: false }
  e.currentTarget.setPointerCapture?.(e.pointerId)
}
function onMove(e) {
  if (!dragging || e.pointerId !== dragging.id) return
  const dx = e.clientX - dragging.x
  const dy = e.clientY - dragging.y
  if (!dragging.moved && Math.hypot(dx, dy) < 3) return
  dragging.moved = true
  dragging.x = e.clientX
  dragging.y = e.clientY
  motion.drag(dx / dragging.w, dy / dragging.h)
  changed()
}
function onUp(e) {
  if (!dragging || e.pointerId !== dragging.id) return
  dragging = null
  kick()
}
function toView(id, e) { if (!ready.value) return; motion.toView(id, performance.now()); blurAfterClick(e); changed() }
function toggleSpin(e) { if (!ready.value || tooSlow) return; motion.toggleSpin(); blurAfterClick(e); changed() }

// ---- presenter ↔ audience ---------------------------------------------------------------------
let sync = null
let pending = 0
let touchedHere = false
function changed(redraw = true) {
  tick.value++
  if (redraw) kick()
  if (!sync || pending) return
  pending = requestAnimationFrame(() => { pending = 0; sync?.post() })
}
watch(ready, (r) => {
  if (!r || sync || !live.value) return
  nextTick(() => {
    sync = openSync({
      key: `DescentValley:${$page.value}:${props.syncId}`,
      get: () => ({ ...motion.snapshot(), eta: eta.value, n: n.value, s: startId.value }),
      set: (s) => {
        stopPlay()
        motion.apply(s, performance.now())
        if (typeof s.eta === 'number') eta.value = s.eta
        if (typeof s.n === 'number') n.value = s.n
        if (typeof s.s === 'number' && STARTS[s.s]) startId.value = s.s
        touchedHere = true
        tick.value++
        kick()
      },
      hasMoved: () => motion.touched || touchedHere,
    })
  })
}, { immediate: true })

const ui = computed(() => {
  tick.value // eslint-disable-line no-unused-expressions
  if (!motion) return { spinning: false, view: null, canTurn: false }
  return { spinning: motion.spinning, view: motion.view, canTurn: motion.canTurn && !tooSlow }
})
const gid = `dv-key-${Math.random().toString(36).slice(2)}`
const keyTicks = (k) => k.ticks.map((t) => `M${k.x + k.width} ${t.y}h-${TICK_LEN}`).join('')

onMounted(() => {
  ro = new ResizeObserver(([e]) => {
    W.value = Math.round(e.contentRect.width)
    H.value = Math.round(e.contentRect.height)
  })
  if (plotRef.value) ro.observe(plotRef.value)
})
onBeforeUnmount(() => {
  ro?.disconnect()
  if (raf) cancelAnimationFrame(raf)
  if (pending) cancelAnimationFrame(pending)
  stopPlay()
  sync?.close()
  sync = null
})
</script>

<template>
  <section class="dv" :data-state="failed ? 'failed' : 'live'">
    <aside class="dv-side">
      <div class="dv-group">
        <div class="dv-label">step size <i>η</i> <span class="dv-value" :class="{ 'dv-warn': grows }">{{ fmtEta(eta) }}</span></div>
        <div class="dv-slider" :style="{ '--cut': etaFrac(BEST.etaMax) }">
          <input
            class="dv-range"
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
          <div class="dv-stops" aria-hidden="true">
            <span
              v-for="v in ETA_TICKS"
              :key="v"
              class="dv-stop"
              :class="{ on: Math.abs(v - eta) < 1e-9 }"
              :style="{ left: `calc(11px + (100% - 22px) * ${etaFrac(v)})` }"
              @pointerdown.stop.prevent="pickEta(v)"
            >{{ fmtEta(v) }}</span>
          </div>
        </div>
      </div>

      <div class="dv-group">
        <div class="dv-label dv-row">
          steps <span class="dv-value dv-n">{{ n }}</span>
          <button type="button" class="dv-btn dv-btn-main" tabindex="-1" :disabled="!ready" @mousedown.prevent @pointerdown.stop @click="togglePlay">
            <svg viewBox="0 0 20 20" aria-hidden="true">
              <g v-if="playing"><rect x="5" y="4" width="3.4" height="12" rx="0.8" /><rect x="11.6" y="4" width="3.4" height="12" rx="0.8" /></g>
              <path v-else d="M6 3.8v12.4a.8.8 0 0 0 1.2.7l10-6.2a.8.8 0 0 0 0-1.4l-10-6.2A.8.8 0 0 0 6 3.8z" />
            </svg>
            {{ playing ? 'pause' : 'play' }}
          </button>
          <button type="button" class="dv-btn" tabindex="-1" :disabled="!ready" @mousedown.prevent @pointerdown.stop @click="reset">reset</button>
        </div>
        <span class="dv-seg" role="group" aria-label="Steps shown">
          <button v-for="k in STEP_CHOICES" :key="k" type="button" tabindex="-1" :class="{ on: !playing && n === k }" @mousedown.prevent @pointerdown.stop @click="setSteps(k, $event)">{{ k }}</button>
        </span>
      </div>

      <div class="dv-group">
        <div class="dv-label">start (a, b)</div>
        <span class="dv-seg" role="group" aria-label="Start">
          <button v-for="(s, i) in STARTS" :key="i" type="button" tabindex="-1" :class="{ on: startId === i }" @mousedown.prevent @pointerdown.stop @click="setStart(i, $event)">{{ s.label }}</button>
        </span>
      </div>

      <div class="dv-readout" aria-live="polite">
        <template v-if="!flown">
          <div><span class="dv-k"><i>a</i></span><b>{{ readout.a10 }}</b> °C per decade</div>
          <div class="dv-dim"><span class="dv-k" />{{ readout.a }} °C a year</div>
          <div><span class="dv-k"><i>b</i></span><b>{{ readout.b }}</b> °C<span class="dv-k dv-k2"><i>S</i></span><b>{{ readout.S }}</b></div>
          <div class="dv-dim"><span class="dv-k" />∂S/∂a {{ readout.ga }} · ∂S/∂b {{ readout.gb }}</div>
        </template>
        <div v-if="status" class="dv-status" :class="{ 'dv-warn': status.warn }">{{ status.text }}</div>
      </div>
    </aside>

    <figure class="dv-fig">
      <nav class="dv-views">
        <button
          v-if="ui.canTurn"
          type="button"
          class="dv-turn"
          tabindex="-1"
          :aria-label="ui.spinning ? 'Stop turning' : 'Turn'"
          :class="{ on: ui.spinning }"
          @mousedown.prevent
          @pointerdown.stop
          @click="toggleSpin"
        >{{ ui.spinning ? 'stop turning' : 'turn' }}</button>
        <span class="dv-seg" role="group" aria-label="View">
          <button v-for="v in BASE_SPEC.views" :key="v.id" type="button" tabindex="-1" :class="{ on: ui.view === v.id }" @mousedown.prevent @pointerdown.stop @click="toView(v.id, $event)">{{ v.label }}</button>
        </span>
      </nav>
      <div ref="plotRef" class="dv-plot">
        <p v-if="failed" class="dv-msg">{{ failed }}</p>
        <svg
          v-show="!failed"
          class="dv-svg"
          :viewBox="`0 0 ${Math.max(W, 1)} ${Math.max(H, 1)}`"
          :width="Math.max(W, 1)"
          :height="Math.max(H, 1)"
          role="img"
          :aria-label="BASE_SPEC.label"
          @pointerdown="onDown"
          @pointermove="onMove"
          @pointerup="onUp"
          @pointercancel="onUp"
        >
          <title>Drag to turn; double-click or double-tap: back to the start</title>
          <defs v-if="frame?.key">
            <linearGradient :id="gid" x1="0" y1="1" x2="0" y2="0">
              <stop v-for="s in frame.key.stops" :key="s.off" :offset="s.off" :stop-color="s.col" />
            </linearGradient>
          </defs>
          <g v-if="frame" class="dv-edges">
            <line v-for="(e, i) in frame.edges" :key="i" :x1="e.x1" :y1="e.y1" :x2="e.x2" :y2="e.y2" />
          </g>
          <g ref="itemsG" class="dv-items" />
          <template v-if="frame">
            <g v-for="ax in frame.axes" :key="'a' + ax.k" class="dv-axis">
              <g v-for="t in ax.ticks" :key="t.text">
                <line :x1="t.x" :y1="t.y" :x2="t.x2" :y2="t.y2" />
                <text :x="t.lx" :y="t.ly" :text-anchor="ax.anchor" dominant-baseline="central">{{ t.text }}</text>
              </g>
              <text class="dv-name" :x="ax.name.x" :y="ax.name.y" :text-anchor="ax.name.anchor" dominant-baseline="central">{{ ax.name.text }}</text>
            </g>
            <text v-for="(l, i) in frame.labels" :key="'l' + i" class="dv-label3d" :x="l.x" :y="l.y" :text-anchor="l.anchor" :fill="l.fill" dominant-baseline="central">{{ l.text }}</text>
            <g v-if="frame.key" class="dv-key">
              <text class="dv-name" :x="frame.key.x + frame.key.width / 2" :y="frame.key.top - 18" text-anchor="middle">{{ frame.key.label }}</text>
              <rect class="dv-keybar" :x="frame.key.x" :y="frame.key.top" :width="frame.key.width" :height="frame.key.bottom - frame.key.top" :fill="`url(#${gid})`" />
              <path class="dv-keyticks" :d="keyTicks(frame.key)" />
              <text v-for="t in frame.key.ticks" :key="t.text" :x="frame.key.x + frame.key.width + TICK_LEN" :y="t.y" dominant-baseline="central">{{ t.text }}</text>
            </g>
          </template>
        </svg>
      </div>
    </figure>
  </section>
</template>

<style scoped>
/* A <section> holding an <aside> and a <figure>: the theme's rule for the
   direct <div> children of a fig-fill block leaves them alone. */
.dv {
  display: grid;
  grid-template-columns: 16rem minmax(0, 1fr);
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

/* ---- the controls ---- */
.dv-side {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  min-width: 0;
  min-height: 0;
}
.dv-group { display: flex; flex-direction: column; gap: 0.25rem; }
.dv-label {
  display: flex;
  align-items: baseline;
  gap: 0.5rem;
  font-size: 0.875rem;
  font-weight: 500;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--dim);
}
.dv-label i { font-family: KaTeX_Math, 'Times New Roman', serif; text-transform: none; letter-spacing: 0; font-size: 1.15em; color: var(--fg); }
.dv-value { margin-left: auto; font-size: 1rem; letter-spacing: 0; text-transform: none; color: var(--accent); }
.dv-warn { color: var(--warn) !important; }

.dv-slider { position: relative; padding-bottom: 1.1rem; touch-action: none; }
.dv-range {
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
.dv-range:focus { outline: none; }
/* the track turns warn where η is larger than 2 / 584.35: the steps across the valley grow */
.dv-range::-webkit-slider-runnable-track {
  height: 2px;
  border-radius: 1px;
  background: linear-gradient(to right,
    color-mix(in srgb, var(--dim) 60%, transparent) calc(11px + (100% - 22px) * var(--cut)),
    var(--warn) calc(11px + (100% - 22px) * var(--cut)));
}
.dv-range::-moz-range-track {
  height: 2px;
  border-radius: 1px;
  background: linear-gradient(to right,
    color-mix(in srgb, var(--dim) 60%, transparent) calc(11px + (100% - 22px) * var(--cut)),
    var(--warn) calc(11px + (100% - 22px) * var(--cut)));
}
.dv-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 22px;
  height: 22px;
  margin-top: -10px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.dv-range::-moz-range-thumb { width: 22px; height: 22px; border: none; border-radius: 50%; background: var(--accent); }
.dv-range:focus-visible::-webkit-slider-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.dv-range:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.dv-stops { position: absolute; left: 0; right: 0; bottom: 0; height: 1.1rem; }
.dv-stop {
  position: absolute;
  top: 0;
  transform: translateX(-50%);
  padding: 0 0.2rem;
  font-size: 0.875rem;
  line-height: 1.1rem;
  color: var(--dim);
  cursor: pointer;
}
.dv-stop.on { color: var(--accent); }

.dv-seg {
  display: flex;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  overflow: hidden;
}
.dv-seg button {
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
.dv-seg button + button { border-left: 1px solid var(--hair-strong); }
.dv-seg button:focus { outline: none; }
.dv-seg button:hover { color: var(--accent); }
.dv-seg button.on { color: var(--accent); background: color-mix(in srgb, var(--accent) 12%, transparent); }

.dv-row { display: flex; align-items: center; gap: 0.5rem; }
.dv-label.dv-row { align-items: center; }
.dv-n { margin-left: 0; min-width: 1.9rem; }
.dv-label.dv-row { gap: 0.4rem; }
.dv-label .dv-btn:first-of-type { margin-left: auto; }
.dv-btn {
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
.dv-btn svg { width: 14px; height: 14px; fill: currentColor; }
.dv-btn:hover:not(:disabled) { color: var(--accent); border-color: var(--accent); }
.dv-btn:focus { outline: none; }
.dv-btn-main { width: 5.6rem; justify-content: center; color: var(--accent); border-color: color-mix(in srgb, var(--accent) 55%, transparent); }
.dv-btn:disabled { opacity: 0.4; cursor: default; }

.dv-readout {
  display: flex;
  flex-direction: column;
  gap: 0.12rem;
  margin-top: auto;
  font-size: 1rem;
  line-height: 1.25;
  white-space: nowrap;
}
.dv-readout b { font-weight: 500; color: var(--accent); margin-right: 0.3rem; }
.dv-k { display: inline-block; width: 2.9rem; color: var(--dim); font-size: 0.875rem; letter-spacing: 0.06em; }
.dv-k i { font-family: KaTeX_Math, 'Times New Roman', serif; font-size: 1.15rem; letter-spacing: 0; color: var(--fg); }
.dv-dim { color: var(--dim); font-size: 0.875rem; }
.dv-readout > .dv-dim { font-size: 0.875rem; }
.dv-k2 { width: auto; margin: 0 0.45rem 0 0.9rem; }
.dv-status { font-weight: 600; }

/* ---- the picture: the look of slidev-addon-explain3d ---- */
.dv-fig {
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 0.3rem;
  min-width: 0;
  min-height: 0;
}
.dv-views { display: flex; justify-content: flex-end; gap: 0.5rem; }
.dv-turn {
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
.dv-turn:hover { color: var(--accent); }
.dv-turn:focus { outline: none; }
.dv-turn.on { color: var(--accent); background: color-mix(in srgb, var(--accent) 12%, transparent); }
.dv-views .dv-seg button { padding: 0.32rem 0.7rem; }
.dv-plot { position: relative; flex: 1 1 0; min-height: 0; }
.dv-svg {
  position: absolute;
  inset: 0;
  display: block;
  cursor: grab;
  touch-action: none;
  -webkit-tap-highlight-color: transparent;
  font-family: var(--x3d-font, var(--font-figure, 'Figure Serif', 'STIX Two Text', 'STIXGeneral', 'Times New Roman', serif));
  font-weight: 400;
  font-variant-numeric: normal;
  letter-spacing: 0;
}
.dv-svg:active { cursor: grabbing; }
.dv-edges line { stroke: var(--hair-strong); stroke-width: 1; }
.dv-items { stroke-linecap: round; stroke-linejoin: round; }
.dv-axis line, .dv-keyticks { fill: none; stroke: var(--fg); stroke-width: 1; }
.dv-keybar { stroke: var(--fg); stroke-width: 1; }
.dv-axis text, .dv-key text { fill: var(--fg); font-size: var(--x3d-tick-size, var(--fig-tick-label, 13.75px)); }
.dv-axis .dv-name, .dv-key .dv-name { font-size: var(--x3d-name-size, var(--fig-axis-label, 15.625px)); }
.dv-label3d {
  font-size: var(--x3d-tick-size, var(--fig-tick-label, 13.75px));
  font-weight: 700;
  paint-order: stroke;
  stroke: var(--bg);
  stroke-width: 3.5px;
  stroke-linejoin: round;
  pointer-events: none;
}
.dv-msg { position: absolute; inset: 0; display: grid; place-items: center; margin: 0; color: var(--warn); font-size: 0.875rem; }

@media (prefers-reduced-motion: reduce) {
  .dv-seg button, .dv-btn, .dv-turn { transition: none; }
}
</style>
