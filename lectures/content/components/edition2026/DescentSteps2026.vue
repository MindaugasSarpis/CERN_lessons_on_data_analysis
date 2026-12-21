<!--
  DescentSteps — gradient descent in one dimension, one step per click, on the
  smallest fit of Lecture 9: one number μ for four hours of 21 July 2019.

    <DescentSteps />                         start μ = 20, η = 0.1, no steps yet
    <DescentSteps :eta="0.3" :start="20" />  the step size and start shown first
    <DescentSteps class="fig-fill mt-sm" />  on a `class: fill` slide: takes the rest of it
    <DescentSteps sync-id="b" />             two on one slide need different ids

  Props: eta (0.01 to 0.30, in steps of 0.01), start (15 to 35 °C, in steps of
  0.5), syncId.

  The four hours: 27.3, 25.6, 24.6, 23.6 °C (20:00 to 23:00). S(μ) = Σ (yᵢ − μ)²
  = 4 (μ − 25.275)² + 7.4675, dS/dμ = −2 (101.1 − 4μ), and one step is
  μ ← μ − η · dS/dμ, so the gap to 25.275 is multiplied by 1 − 8η each step.
  The plot draws S(μ) for μ from 14 to 37 °C (S up to 600 °C²), the start (0)
  and every step as a numbered dot joined by arrows (dots too close to tell
  apart share one label, "2–5"); a step that leaves the plot ends in an arrow
  at its edge, with its μ, and the plot says which steps are off it. The table beside it lists the last six rows: step,
  μ, dS/dμ at that μ (the slope the next step uses), and μ − 25.275; numbers
  rounded to three decimals as Python's round(mu, 3) prints them.
  "step" adds one step, "5 steps" five (one every 0.3 s), "reset" goes back to
  the start; moving η or the start redraws the same number of steps. Drag the
  start dot (0) along the curve to move the start.

  Numbers (check: η = 0.1 from 20): 24.22, 25.064, 25.233, 25.267, 25.273, with
  dS/dμ −42.2, −8.44, −1.688; η = 0.3: 32.66, 14.936, 39.75, 5.011, 53.645;
  η = 0.01: 20.422, 20.81, 21.167, 21.496, 21.798; η = 0.25: 20, 30.55, 20, …
  They are the numbers of the slides "Three Steps by Hand", "A Step That Is
  Too Large" and "Each Step Multiplies the Gap by 1 − 8η".

  In presenter mode the audience window follows the presenter's η, start and
  steps (BroadcastChannel, same browser), as FitLine.vue does. The plot has
  the look of the static figures (./figure-look/figure-look.css: STIX type, a
  closed frame, ticks pointing in on all four sides); the controls keep the
  slides' type.
-->
<script>
// toFixed(3) without trailing zeros (Python's round(x, 3)), a real minus sign,
// never "−0".
function r3(v) {
  const s = String(Number(Number(v).toFixed(3)))
  return (s === '-0' ? '0' : s).replace('-', '−')
}
</script>

<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import '../figure-look/figure-look.css'

const props = defineProps({
  // The step size shown first: 0.01 to 0.30.
  eta: { type: Number, default: 0.1 },
  // The start, °C: 15 to 35, in steps of 0.5.
  start: { type: Number, default: 20 },
  // Two DescentSteps on one slide need different ids (presenter ↔ audience sync).
  syncId: { type: String, default: '' },
})

// ---- the four hours and the descent ---------------------------------------------
const HOURS = [27.3, 25.6, 24.6, 23.6]                 // 21 July 2019, 20:00 to 23:00
const N = HOURS.length
const SUM = HOURS.reduce((s, v) => s + v, 0)           // 101.1
const MU_HAT = SUM / N                                  // 25.275
const S = (mu) => HOURS.reduce((s, v) => s + (v - mu) ** 2, 0)
const dS = (mu) => -2 * (SUM - N * mu)                  // dS/dμ
const PRESETS = [1, 10, 20, 25, 30]                     // η in hundredths: the slides' values
const K_MIN = 1
const K_MAX = 30
const N_MAX = 20                                        // steps at most
const START_MIN = 15
const START_MAX = 35
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v))
const reduceMotion = typeof window !== 'undefined'
  && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches

// η is kept as a whole number of hundredths, so 1 − 8η and its sign are exact.
const k = ref(clamp(Math.round(props.eta * 100), K_MIN, K_MAX))
const mu0 = ref(clamp(Math.round(props.start * 2) / 2, START_MIN, START_MAX))
const n = ref(0)
const eta = computed(() => k.value / 100)
const etaText = computed(() => String(k.value / 100))

const mus = computed(() => {
  const out = [mu0.value]
  let mu = mu0.value
  for (let i = 0; i < n.value; i++) {
    mu = mu - eta.value * dS(mu)
    out.push(mu)
  }
  return out
})

// 1 − 8η, in hundredths, and what each step does.
const f100 = computed(() => 100 - 2 * N * k.value)
const factorText = computed(() => String(f100.value / 100).replace('-', '−'))
const regime = computed(() => {
  const f = f100.value
  if (f > 75) return { word: 'creeps', ok: true }
  if (f > 0) return { word: 'settles', ok: true }
  if (f === 0) return { word: 'one step to the bottom', ok: true }
  if (f > -100) return { word: 'zigzags, settles', ok: true }
  if (f === -100) return { word: 'swings forever', ok: false }
  return { word: 'flies off', ok: false }
})

// The last six rows: step, μ, dS/dμ at μ, μ − 25.275.
const ROWS = 6
const rows = computed(() => {
  const first = Math.max(0, mus.value.length - ROWS)
  return mus.value.slice(first).map((mu, j) => ({
    i: first + j,
    mu: r3(mu),
    slope: r3(dS(mu)),
    gap: r3(mu - MU_HAT),
    off: !inPlot(mu),
  }))
})

// ---- plot geometry ----------------------------------------------------------------
const XD = [14, 37]
const YD = [0, 600]
const boxRef = ref(null)
const svgRef = ref(null)
const W = ref(0)
const H = ref(0)
const M = { l: 52, r: 14, t: 12, b: 44 }
let ro = null

const sx = (mu) => M.l + ((mu - XD[0]) / (XD[1] - XD[0])) * (W.value - M.l - M.r)
const sy = (s) => H.value - M.b - ((s - YD[0]) / (YD[1] - YD[0])) * (H.value - M.t - M.b)
const sxInv = (px) => XD[0] + ((px - M.l) / (W.value - M.l - M.r)) * (XD[1] - XD[0])
function inPlot(mu) {
  return mu >= XD[0] - 1e-9 && mu <= XD[1] + 1e-9 && S(mu) <= YD[1]
}

const curve = computed(() => {
  if (!W.value) return ''
  let d = ''
  const steps = 160
  for (let i = 0; i <= steps; i++) {
    const mu = XD[0] + ((XD[1] - XD[0]) * i) / steps
    d += `${i ? 'L' : 'M'}${sx(mu).toFixed(1)} ${sy(S(mu)).toFixed(1)}`
  }
  return d
})

const xTicks = [15, 20, 25, 30, 35]
const yTicks = [0, 100, 200, 300, 400, 500, 600]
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
  for (const v of xTicks) major += `M${sx(v)} ${b}v${-TL}M${sx(v)} ${t}v${TL}`
  for (let v = XD[0] + 1; v < XD[1]; v++) {
    if (v % 5 === 0) continue
    minor += `M${sx(v)} ${b}v${-TM}M${sx(v)} ${t}v${TM}`
  }
  for (let v = 20; v < YD[1]; v += 20) {
    if (v % 100 === 0) continue
    minor += `M${l} ${sy(v)}h${TM}M${r} ${sy(v)}h${-TM}`
  }
  return { major, minor }
})

// Liang–Barsky: the part of the segment p → q inside the plotting area.
function clipSeg(p, q) {
  const xmin = M.l, xmax = W.value - M.r, ymin = M.t, ymax = H.value - M.b
  const dx = q.x - p.x, dy = q.y - p.y
  let t0 = 0, t1 = 1
  const tests = [[-dx, p.x - xmin], [dx, xmax - p.x], [-dy, p.y - ymin], [dy, ymax - p.y]]
  for (const [pp, qq] of tests) {
    if (pp === 0) { if (qq < 0) return null; continue }
    const t = qq / pp
    if (pp < 0) { if (t > t1) return null; if (t > t0) t0 = t }
    else { if (t < t0) return null; if (t < t1) t1 = t }
  }
  return { a: { x: p.x + t0 * dx, y: p.y + t0 * dy }, b: { x: p.x + t1 * dx, y: p.y + t1 * dy }, t0, t1 }
}

const DOT = 5
const HEAD = 8
// One arrow per step, from the dot before to the dot after, cut at the frame.
const arrows = computed(() => {
  if (!W.value) return []
  const pts = mus.value.map((mu) => ({ x: sx(mu), y: sy(S(mu)), mu }))
  const out = []
  for (let i = 1; i < pts.length; i++) {
    const c = clipSeg(pts[i - 1], pts[i])
    if (!c) continue
    const len = Math.hypot(c.b.x - c.a.x, c.b.y - c.a.y)
    const ux = (c.b.x - c.a.x) / (len || 1)
    const uy = (c.b.y - c.a.y) / (len || 1)
    const startCut = c.t0 === 0 ? DOT + 2 : 0
    const endCut = c.t1 === 1 ? DOT + 2 : 1
    if (len < startCut + endCut + 2) continue
    const ax = c.a.x + ux * startCut, ay = c.a.y + uy * startCut
    const bx = c.b.x - ux * endCut, by = c.b.y - uy * endCut
    const head = len - startCut - endCut > HEAD * 1.6
      ? `M${bx} ${by}L${bx - ux * HEAD - uy * HEAD * 0.45} ${by - uy * HEAD + ux * HEAD * 0.45}L${bx - ux * HEAD + uy * HEAD * 0.45} ${by - uy * HEAD - ux * HEAD * 0.45}Z`
      : ''
    out.push({ i, d: `M${ax} ${ay}L${bx - ux * (head ? HEAD * 0.6 : 0)} ${by - uy * (head ? HEAD * 0.6 : 0)}`, head, exit: c.t1 < 1 ? { x: c.b.x, y: c.b.y } : null })
  }
  return out
})

// Where a step leaves the plot: its number and μ, inside the frame beside the exit.
const exits = computed(() => arrows.value
  .filter((a) => a.exit)
  .map((a) => {
    const { x, y } = a.exit
    const right = x > (W.value - M.r) - 2
    const left = x < M.l + 2
    const top = y < M.t + 2
    return {
      i: a.i,
      text: `${a.i}: μ = ${r3(mus.value[a.i])}`,
      x: right ? x - 8 : left ? x + 8 : x,
      y: top ? y + 36 : y,
      anchor: right ? 'end' : left ? 'start' : (x > (M.l + W.value - M.r) / 2 ? 'end' : 'start'),
    }
  }))

const offSteps = computed(() => {
  const off = []
  mus.value.forEach((mu, i) => { if (!inPlot(mu)) off.push(i) })
  return off
})
const offText = computed(() => {
  const o = offSteps.value
  if (!o.length) return ''
  if (o.length === 1) return `step ${o[0]} off the plot`
  return `steps ${o[0]}–${o[o.length - 1]} off the plot`
})

// The dots, and their numbers: dots closer than a label merge their numbers.
const dots = computed(() => {
  if (!W.value) return []
  return mus.value
    .map((mu, i) => ({ i, mu, x: sx(mu), y: sy(S(mu)) }))
    .filter((d) => inPlot(d.mu))
})
function runText(list) {
  // 2, 3, 4, 5 → 2–5;  0, 2, 4, 6, 8 → 0, 2, …, 8
  if (list.length <= 2) return list.join(', ')
  const consecutive = list.every((v, j) => j === 0 || v === list[j - 1] + 1)
  if (consecutive) return `${list[0]}–${list[list.length - 1]}`
  if (list.length === 3) return list.join(', ')
  return `${list[0]}, ${list[1]}, …, ${list[list.length - 1]}`
}
const CH = 7.5                                         // width of a label character, px (13.75 px type)
const labels = computed(() => {
  const groups = []
  for (const d of dots.value) {
    const g = groups.find((gg) => Math.hypot(gg.x - d.x, gg.y - d.y) < 16)
    if (g) g.list.push(d.i)
    else groups.push({ x: d.x, y: d.y, mu: d.mu, list: [d.i] })
  }
  const bottom = H.value - M.b
  const lo = M.l + 3
  const hi = W.value - M.r - 3
  const allDots = dots.value
  // A label's box beside its dot, on the left or the right.
  const box = (g, left) => {
    const text = runText(g.list)
    const w = text.length * CH
    const x = g.x + (left ? -10 : 10)
    const y = bottom - g.y < 26 ? g.y - 12 : g.y + 16
    return { key: g.list[0], g, text, x, y, anchor: left ? 'end' : 'start', x0: left ? x - w : x, x1: left ? x : x + w }
  }
  const clash = (l, placed) => {
    if (l.x0 < lo || l.x1 > hi) return true
    if (placed.some((o) => o !== l && l.x0 < o.x1 + 4 && o.x0 < l.x1 + 4 && Math.abs(l.y - o.y) < 15)) return true
    return allDots.some((d) => !l.g.list.includes(d.i)
      && d.x > l.x0 - 6 && d.x < l.x1 + 6 && d.y > l.y - 17 && d.y < l.y + 6)
  }
  const place = (g, placed) => {
    const pref = g.mu < MU_HAT
    for (const left of [pref, !pref]) {
      const l = box(g, left)
      if (!clash(l, placed)) return l
    }
    return null
  }
  // A label with no free place merges its numbers into the label it meets.
  const out = []
  for (const g of groups) {
    const l = place(g, out)
    if (l) { out.push(l); continue }
    const first = box(g, g.mu < MU_HAT)
    const hit = out.find((o) => Math.hypot(o.g.x - g.x, o.g.y - g.y) < 60)
    if (!hit) { out.push(first); continue }
    hit.g.list = [...hit.g.list, ...g.list].sort((p, q) => p - q)
    Object.assign(hit, place(hit.g, out.filter((o) => o !== hit)) ?? box(hit.g, hit.g.mu < MU_HAT))
  }
  return out
})

const pathClass = computed(() => (regime.value.ok ? 'dst-ok' : 'dst-warn'))

// ---- dragging the start dot along the curve -------------------------------------------
const cursor = ref('default')
let drag = null
function toSvg(e) {
  const m = svgRef.value?.getScreenCTM()
  if (!m) return null
  const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(m.inverse())
  return { x: p.x, y: p.y, k: m.a || 1 }
}
function onStart(p, touch) {
  const r = Math.max((touch ? 22 : 12) / p.k, 12)
  return Math.hypot(p.x - sx(mu0.value), p.y - sy(S(mu0.value))) < r
}
function onDown(e) {
  if (e.pointerType === 'mouse' && e.button !== 0) return
  e.stopPropagation()                       // no Slidev swipe in the plot
  const p = toSvg(e)
  if (!p || !onStart(p, e.pointerType === 'touch')) return
  stopRun()
  drag = { id: e.pointerId }
  e.currentTarget.setPointerCapture(e.pointerId)
  cursor.value = 'grabbing'
  e.preventDefault()
}
function onMove(e) {
  const p = toSvg(e)
  if (!p) return
  if (!drag) {
    if (e.pointerType === 'mouse') cursor.value = onStart(p, false) ? 'grab' : 'default'
    return
  }
  if (e.pointerId !== drag.id) return
  mu0.value = clamp(Math.round(sxInv(p.x) * 2) / 2, START_MIN, START_MAX)
}
function onUp(e) {
  if (drag && e.pointerId === drag.id) {
    drag = null
    cursor.value = e.pointerType === 'mouse' ? 'grab' : 'default'
  }
}
function onLeave() { if (!drag) cursor.value = 'default' }

// ---- controls ------------------------------------------------------------------------
let timer = 0
function stopRun() { if (timer) clearInterval(timer); timer = 0 }
function blurAfterClick(e) { if (e?.detail) e.currentTarget.blur() }
function stepOnce(e) {
  stopRun()
  if (n.value < N_MAX) n.value++
  blurAfterClick(e)
}
function stepFive(e) {
  stopRun()
  blurAfterClick(e)
  const target = Math.min(N_MAX, n.value + 5)
  if (reduceMotion) { n.value = target; return }
  n.value = Math.min(target, n.value + 1)
  if (n.value >= target) return
  timer = setInterval(() => {
    n.value = Math.min(target, n.value + 1)
    if (n.value >= target) stopRun()
  }, 300)
}
function reset(e) {
  stopRun()
  n.value = 0
  blurAfterClick(e)
}
function pickEta(v, e) {
  stopRun()
  k.value = v
  blurAfterClick(e)
}
function onEtaInput(e) {
  stopRun()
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

// ---- presenter ↔ audience: the same slide in another window follows ----------------------
const { $page, $renderContext } = useSlideContext()
const instance = Math.random().toString(36).slice(2)
const syncKey = () => `DescentSteps:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
let pending = 0
let touched = false
const stateJSON = () => JSON.stringify({ k: k.value, mu0: mu0.value, n: n.value })
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch([k, mu0, n], () => {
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
      stopRun()
      shared = m.state
      touched = true
      const s = JSON.parse(m.state)
      k.value = s.k
      mu0.value = s.mu0
      n.value = s.n
    } else if (m.type === 'hello' && touched) {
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
  stopRun()
  if (pending) cancelAnimationFrame(pending)
  chan?.close()
  chan = null
})
</script>

<template>
  <section class="dst">
    <figure ref="boxRef" class="dst-plot">
      <svg
        v-if="W > 0 && H > 0"
        ref="svgRef"
        class="dst-svg ixf"
        :width="W"
        :height="H"
        :style="{ cursor }"
        role="img"
        :aria-label="`S of mu, a parabola with its bottom at 25.275; start ${r3(mu0)}, eta ${etaText}, ${n} steps, now at ${r3(mus[mus.length - 1])}`"
        @pointerdown="onDown"
        @pointermove="onMove"
        @pointerup="onUp"
        @pointercancel="onUp"
        @pointerleave="onLeave"
      >
        <defs>
          <clipPath :id="`dst-clip-${instance}`">
            <rect :x="M.l" :y="M.t" :width="W - M.l - M.r" :height="H - M.t - M.b" />
          </clipPath>
        </defs>
        <!-- the bottom of S: μ = 25.275 -->
        <line class="dst-min" :x1="sx(MU_HAT)" :x2="sx(MU_HAT)" :y1="M.t" :y2="H - M.b" />
        <text class="dst-minlab ixf-text" :x="sx(MU_HAT) + 6" :y="M.t + 16">25.275</text>
        <path class="dst-curve" :d="curve" />
        <g :class="pathClass" :clip-path="`url(#dst-clip-${instance})`">
          <template v-for="a in arrows" :key="'a' + a.i">
            <path class="dst-seg" :d="a.d" />
            <path v-if="a.head" class="dst-head" :d="a.head" />
          </template>
        </g>
        <g class="dst-dots" :class="pathClass">
          <circle
            v-for="d in dots"
            :key="'d' + d.i"
            :class="{ 'dst-start': d.i === 0, 'dst-last': d.i === mus.length - 1 && d.i > 0 }"
            :cx="d.x"
            :cy="d.y"
            :r="d.i === 0 ? 6.5 : DOT"
          />
        </g>
        <g class="dst-nums">
          <text
            v-for="l in labels"
            :key="'l' + l.key"
            class="ixf-text"
            :x="l.x"
            :y="l.y"
            :text-anchor="l.anchor"
          >{{ l.text }}</text>
        </g>
        <g class="dst-exits">
          <text
            v-for="x in exits"
            :key="'x' + x.i"
            class="ixf-text"
            :x="x.x"
            :y="x.y"
            :text-anchor="x.anchor"
          >{{ x.text }}</text>
        </g>
        <text v-if="offText" class="dst-off ixf-text" :x="M.l + 10" :y="M.t + 16">{{ offText }}</text>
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

    <aside class="dst-side">
      <div class="dst-eta">
        <div class="dst-slider">
          <span class="dst-sname">η</span>
          <input
            class="dst-range"
            type="range"
            :min="K_MIN"
            :max="K_MAX"
            step="1"
            :value="k"
            aria-label="Step size eta"
            :aria-valuetext="etaText"
            @input="onEtaInput"
            @pointerdown.stop="releaseOnPointerUp"
            @keydown.esc="$event.target.blur()"
          >
          <span class="dst-sval">{{ etaText }}</span>
        </div>
        <div class="dst-presets">
          <button
            v-for="p in PRESETS"
            :key="p"
            type="button"
            class="dst-btn dst-preset"
            :class="{ on: p === k }"
            @mousedown.prevent
            @pointerdown.stop
            @click="pickEta(p, $event)"
          >{{ p / 100 }}</button>
        </div>
      </div>

      <div class="dst-factor">
        <span class="dst-math">1 − 8<i>η</i> = <b>{{ factorText }}</b></span>
        <span class="dst-word" :class="pathClass">{{ regime.word }}</span>
      </div>

      <table class="dst-table">
        <thead>
          <tr><th>step</th><th><i>μ</i></th><th>d<i>S</i>/d<i>μ</i></th><th><i>μ</i> − 25.275</th></tr>
        </thead>
        <tbody>
          <tr v-for="r in rows" :key="r.i" :class="{ last: r.i === mus.length - 1, off: r.off }">
            <td>{{ r.i }}</td><td>{{ r.mu }}</td><td>{{ r.slope }}</td><td>{{ r.gap }}</td>
          </tr>
          <tr v-for="j in ROWS - rows.length" :key="'e' + j" class="empty" aria-hidden="true"><td colspan="4">&nbsp;</td></tr>
        </tbody>
      </table>

      <div class="dst-buttons">
        <button type="button" class="dst-btn dst-btn-main" :disabled="n >= N_MAX" @mousedown.prevent @pointerdown.stop @click="stepOnce">step</button>
        <button type="button" class="dst-btn" :disabled="n >= N_MAX" @mousedown.prevent @pointerdown.stop @click="stepFive">5 steps</button>
        <button type="button" class="dst-btn" @mousedown.prevent @pointerdown.stop @click="reset">reset</button>
      </div>
    </aside>
  </section>
</template>

<style scoped>
/* The course look (theme/styles/tokens.css). The plot's type, frame and
   ticks: ./figure-look/figure-look.css. */
.dst {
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
.dst-plot {
  margin: 0;
  min-width: 0;
  min-height: 0;
  position: relative;
  border: 1px solid var(--hair);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.015);
  overflow: hidden;
}
.dst-svg {
  position: absolute;
  inset: 0;
  display: block;
  touch-action: none;
  -webkit-tap-highlight-color: transparent;
}

/* ---- plot ---- */
.dst-curve { fill: none; stroke: var(--accent); stroke-width: 2.2; stroke-linejoin: round; }
.dst-min { stroke: var(--dim); stroke-width: 1; stroke-dasharray: 4 4; }
.dst-minlab { fill: var(--dim); }
.dst-seg { fill: none; stroke-width: 1.8; stroke-linecap: round; }
.dst-ok .dst-seg { stroke: var(--ok); }
.dst-warn .dst-seg { stroke: var(--warn); }
.dst-ok .dst-head { fill: var(--ok); }
.dst-warn .dst-head { fill: var(--warn); }
.dst-dots circle { stroke: var(--bg); stroke-width: 1.5; }
.dst-dots.dst-ok circle { fill: var(--ok); }
.dst-dots.dst-warn circle { fill: var(--warn); }
.dst-dots circle.dst-start { fill: var(--fg); stroke: var(--bg); }
.dst-dots circle.dst-last { stroke: var(--fg); stroke-width: 1.5; }
.dst-nums text { fill: var(--fg); }
.dst-exits text { fill: var(--warn); }
.dst-off { fill: var(--warn); }
/* Text in the plot keeps a thin edge of the background where it crosses a line. */
.dst-minlab,
.dst-nums text,
.dst-exits text,
.dst-off { paint-order: stroke; stroke: var(--bg); stroke-width: 4px; stroke-linejoin: round; }

/* ---- side panel ---- */
.dst-side {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 0.45rem;
  min-width: 0;
  min-height: 0;
}
.dst-eta { display: flex; flex-direction: column; gap: 0.3rem; }
.dst-slider {
  display: grid;
  grid-template-columns: 1.4rem minmax(0, 1fr) 3.2rem;
  align-items: center;
  gap: 0.7rem;
}
.dst-sname,
.dst-math i,
.dst-table i {
  font-family: KaTeX_Math, 'Times New Roman', serif;
  font-style: italic;
}
.dst-sname { font-size: 1.3em; text-align: center; }
.dst-sval { font-size: 1.05rem; color: var(--accent); text-align: right; }
.dst-range {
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
.dst-range:focus { outline: none; }
.dst-range::-webkit-slider-runnable-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.dst-range::-moz-range-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.dst-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 22px;
  height: 22px;
  margin-top: -10px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.dst-range::-moz-range-thumb {
  width: 22px;
  height: 22px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.dst-range:focus-visible::-webkit-slider-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.dst-range:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }

.dst-presets { display: flex; gap: 0.4rem; padding-left: 2.1rem; }
.dst-btn {
  font-family: var(--font-sans);
  font-size: 1rem;
  font-weight: 500;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.2rem 0.7rem;
  cursor: pointer;
  font-variant-numeric: tabular-nums;
  transition: color 0.3s var(--ease), border-color 0.3s var(--ease);
}
.dst-btn:hover:not(:disabled),
.dst-btn:focus-visible { color: var(--accent); border-color: var(--accent); outline: none; }
.dst-btn:disabled { opacity: 0.4; cursor: default; }
.dst-preset { padding: 0.15rem 0.5rem; }
.dst-preset.on { color: var(--bg); background: var(--accent); border-color: var(--accent); }
.dst-preset.on:hover { color: var(--bg); }

.dst-factor {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 0.8rem;
}
.dst-math {
  font-family: KaTeX_Main, 'Times New Roman', serif;
  font-size: 1.3rem;
  white-space: nowrap;
}
.dst-math b { font-weight: 400; color: var(--accent); }
.dst-word { font-size: 1.05rem; font-weight: 600; white-space: nowrap; }
.dst-word.dst-ok { color: var(--ok); }
.dst-word.dst-warn { color: var(--warn); }

.dst-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.95rem;
  line-height: 1.3;
  table-layout: fixed;
}
.dst-table th {
  font-weight: 400;
  color: var(--dim);
  text-align: right;
  padding: 0 0.3rem 0.15rem;
  border-bottom: 1px solid var(--hair-strong);
  white-space: nowrap;
}
.dst-table th i { font-size: 1.08em; }
.dst-table td {
  text-align: right;
  padding: 0.05rem 0.3rem;
  white-space: nowrap;
  color: var(--fg-2);
}
.dst-table th:first-child,
.dst-table td:first-child { width: 3.2rem; text-align: center; color: var(--dim); }
.dst-table tr.last td { color: var(--fg); font-weight: 600; }
.dst-table tr.off td:nth-child(2) { color: var(--warn); }

/* Right-aligned: Slidev's navigation sits, unseen until hovered, over the
   bottom-left 600 px of the slide and would take a click there. */
.dst-buttons { display: flex; justify-content: flex-end; gap: 0.6rem; }
.dst-btn-main { color: var(--accent); border-color: color-mix(in srgb, var(--accent) 55%, transparent); }

@media (prefers-reduced-motion: reduce) {
  .dst-btn { transition: none; }
}
</style>
