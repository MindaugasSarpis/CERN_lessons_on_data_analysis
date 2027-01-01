<!--
  DescentSteps (2027) — gradient descent on one number, one step per press:
  μ ← μ − η · dS/dμ on S(μ) of a few values.

    <DescentSteps src="p10_yearly_means" :eta="0.1" :start="5" class="fig-fill mt-sm" />

  Props
    src, series   the data file and the key in it that holds { years, means } ("four")
    eta           the step size shown first (0.01 to 0.30 in steps of 0.01)
    start         the start shown first
    xMin, xMax    the μ the plot spans (default: the whole unit nearest the
                  mean, minus 8 and plus 9); the start moves between xMin + 2 and xMax − 3
    maxSteps      steps at most (20)
    unit          "°C"
    syncId        a suffix for a second copy on one slide

  Draws S(μ), the start (0) and every step as a numbered dot joined by
  arrows; dots too close to tell apart share a label ("2–5"); a step that
  leaves the plot ends at its edge with its μ. The table lists the last six
  rows: step, μ, the slope of S there (the one the next step uses) and the
  gap to the lowest point. Each step multiplies the gap by 1 − 2Nη, so the
  steps settle for η below 1 ÷ N; from there on the slider turns --warn.
  "step" adds one step, "5 steps" five; drag dot 0 along the curve to move the
  start; moving η or the start redraws the same number of steps.

  Numbers checked (data2027/p10_yearly_means.json, key "four", mean 8.095,
  N = 4: gap × (1 − 8η), settles below 0.25; brief P10, 1.3), from μ = 5:
    η = 0.1    7.476, 7.971, 8.070, 8.090, 8.094   slopes −24.76, −4.95, −0.99
    η = 0.125  8.095 in one step
    η = 0.2    9.952, 6.981, 8.764, 7.694, 8.336
    η = 0.25   11.19, 5, 11.19, 5
    η = 0.3    12.428, 2.029, 16.588, −3.795
    η = 0.01   5.248, 5.475, 5.685, 5.878, 6.055
  The plot spans μ from 0 to 17; the start moves between 2 and 14.
-->
<script setup>
import { computed, onBeforeUnmount } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, pathOf, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { mean, sum, sumSquares } from 'slidev-addon-course/demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  series: { type: String, default: 'four' },
  eta: { type: Number, default: 0.1 },
  start: { type: Number, default: 5 },
  xMin: { type: Number, default: null },
  xMax: { type: Number, default: null },
  maxSteps: { type: Number, default: 20 },
  unit: { type: String, default: '°C' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ys = computed(() => data.value?.[props.series]?.means ?? [])
const ready = computed(() => ys.value.length > 0)
const N = computed(() => ys.value.length)
const best = computed(() => (ready.value ? Number(mean(ys.value).toPrecision(12)) : 0))
const x0 = computed(() => props.xMin ?? Math.round(best.value) - 8)
const x1 = computed(() => props.xMax ?? Math.round(best.value) + 9)
const startLo = computed(() => x0.value + 2)
const startHi = computed(() => x1.value - 3)
const Sof = (m) => sumSquares(ys.value, m)
const dS = (m) => -2 * (sum(ys.value) - N.value * m)

const state = useDemoSync(`DescentSteps${props.syncId}`, { eta: props.eta, start: props.start, n: 0 })
const mus = computed(() => {
  const out = [state.start]
  let m = state.start
  for (let i = 0; i < state.n; i++) { m -= state.eta * dS(m); out.push(m) }
  return out
})
const limit = computed(() => 1 / N.value)                      // the steps settle below it
const factor = computed(() => Number((1 - 2 * N.value * state.eta).toPrecision(10)))
const regime = computed(() => {
  const f = factor.value
  if (f > 0.75) return { word: 'creeps', ok: true }
  if (f > 0) return { word: 'settles', ok: true }
  if (f === 0) return { word: 'one step to the lowest point', ok: true }
  if (f > -1) return { word: 'zigzags, settles', ok: true }
  if (f === -1) return { word: 'swings for ever', ok: false }
  return { word: 'flies off', ok: false }
})

// ---- the plot ---------------------------------------------------------------------------------
const box = usePlotBox()
const yTop = computed(() => Math.ceil(Math.max(Sof(x0.value), Sof(x1.value)) / 50) * 50)
const ax = useAxis(() => ({
  x: { min: x0.value, max: x1.value, step: niceStep(x1.value - x0.value, 6), minor: 5, label: `the guess *μ* (${props.unit})` },
  y: { min: 0, max: yTop.value, step: niceStep(yTop.value, 5), minor: 5, label: `*S* (${props.unit}²)` },
}), box)
const curve = computed(() => (ax.value.ready ? pathOf(ax.value, Sof, x0.value, x1.value, 170) : ''))
const inPlot = (m) => m >= x0.value - 1e-9 && m <= x1.value + 1e-9 && Sof(m) <= yTop.value

// Liang–Barsky: the part of the segment p → q inside the plotting area.
function clipSeg(p, q) {
  const b = ax.value.box
  const dx = q.x - p.x
  const dy = q.y - p.y
  let t0 = 0
  let t1 = 1
  for (const [pp, qq] of [[-dx, p.x - b.l], [dx, b.r - p.x], [-dy, p.y - b.t], [dy, b.b - p.y]]) {
    if (pp === 0) { if (qq < 0) return null; continue }
    const t = qq / pp
    if (pp < 0) { if (t > t1) return null; if (t > t0) t0 = t } else { if (t < t0) return null; if (t < t1) t1 = t }
  }
  return { a: { x: p.x + t0 * dx, y: p.y + t0 * dy }, b: { x: p.x + t1 * dx, y: p.y + t1 * dy }, t0, t1 }
}
const far = (v) => Math.max(-1e6, Math.min(1e6, v))
const pts = computed(() => mus.value.map((m, i) => ({ i, m, x: far(ax.value.x(m)), y: far(ax.value.y(Sof(m))) })))
const DOT = 5
const HEAD = 8
const arrows = computed(() => {
  if (!ax.value.ready) return []
  const out = []
  for (let i = 1; i < pts.value.length; i++) {
    const c = clipSeg(pts.value[i - 1], pts.value[i])
    if (!c) continue
    const len = Math.hypot(c.b.x - c.a.x, c.b.y - c.a.y)
    const ux = (c.b.x - c.a.x) / (len || 1)
    const uy = (c.b.y - c.a.y) / (len || 1)
    const a0 = c.t0 === 0 ? DOT + 2 : 0
    const b0 = c.t1 === 1 ? DOT + 2 : 1
    if (len < a0 + b0 + 2) continue
    const ax0 = c.a.x + ux * a0
    const ay0 = c.a.y + uy * a0
    const bx = c.b.x - ux * b0
    const by = c.b.y - uy * b0
    const head = len - a0 - b0 > HEAD * 1.6
      ? `M${bx} ${by}L${bx - ux * HEAD - uy * HEAD * 0.45} ${by - uy * HEAD + ux * HEAD * 0.45}L${bx - ux * HEAD + uy * HEAD * 0.45} ${by - uy * HEAD - ux * HEAD * 0.45}Z`
      : ''
    out.push({ i, d: `M${ax0} ${ay0}L${bx - ux * (head ? HEAD * 0.6 : 0)} ${by - uy * (head ? HEAD * 0.6 : 0)}`, head, exit: c.t1 < 1 ? c.b : null })
  }
  return out
})
const exits = computed(() => arrows.value.filter((a) => a.exit).map((a) => {
  const b = ax.value.box
  const right = a.exit.x > b.r - 2
  const left = a.exit.x < b.l + 2
  const top = a.exit.y < b.t + 2
  const big = Math.abs(mus.value[a.i]) >= 1000
  return {
    i: a.i,
    text: `${a.i}: μ = ${big ? fmt(mus.value[a.i], { sig: 2 }) : fmt(mus.value[a.i], { digits: 3 })}`,
    x: right ? a.exit.x - 8 : left ? a.exit.x + 8 : a.exit.x + (a.exit.x > (b.l + b.r) / 2 ? -8 : 8),
    y: top ? a.exit.y + 18 + 16 * (a.i % 3) : a.exit.y,
    anchor: right ? 'end' : left ? 'start' : a.exit.x > (b.l + b.r) / 2 ? 'end' : 'start',
  }
}).slice(0, 2))
const dots = computed(() => (ax.value.ready ? pts.value.filter((p) => inPlot(p.m)) : []))
function runText(list) {
  if (list.length <= 2) return list.join(', ')
  if (list.every((v, j) => j === 0 || v === list[j - 1] + 1)) return `${list[0]}–${list[list.length - 1]}`
  if (list.length === 3) return list.join(', ')
  return `${list[0]}, ${list[1]}, …, ${list[list.length - 1]}`
}
const labels = computed(() => {
  const groups = []
  for (const d of dots.value) {
    const g = groups.find((q) => Math.hypot(q.x - d.x, q.y - d.y) < 16)
    if (g) g.list.push(d.i)
    else groups.push({ x: d.x, y: d.y, m: d.m, list: [d.i] })
  }
  const b = ax.value.box
  return groups.map((g) => {
    const text = runText(g.list)
    const room = text.length * 7.5 + 14
    const left = g.m < best.value ? g.x - room > b.l : g.x + room > b.r
    const low = b.b - g.y < 26
    return { key: g.list[0], text, x: g.x + (left ? -10 : 10), y: low ? g.y - 11 : g.y + 5, anchor: left ? 'end' : 'start' }
  })
})

// ---- the table: the last six rows -----------------------------------------------------------------
const ROWS = 6
const rows = computed(() => {
  const first = Math.max(0, mus.value.length - ROWS)
  const wide = (v, d, sign = false) => (Math.abs(v) >= 1e5 ? fmt(v, { sig: 2, sign }) : fmt(v, { digits: d, sign }))
  return mus.value.slice(first).map((m, j) => ({
    i: first + j,
    mu: wide(m, 3),
    slope: wide(dS(m), 2, true),
    gap: wide(m - best.value, 3, true),
    off: !inPlot(m),
  }))
})

// ---- controls ------------------------------------------------------------------------------------
const still = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
let timer = 0
function stop() { if (timer) { clearInterval(timer); timer = 0 } }
function press(id) {
  stop()
  const add = () => { if (state.n < props.maxSteps) state.n += 1 }
  add()
  if (id === 'step') return
  if (still) { for (let k = 0; k < 4; k++) add(); return }
  let left = 4
  timer = setInterval(() => { add(); if (--left <= 0) stop() }, 300)
}
function reset() { stop(); state.$reset() }
onBeforeUnmount(stop)

let grabbed = false
function onPress(p) {
  const s = pts.value[0]
  grabbed = Math.hypot(p.x - s.x, p.y - s.y) < 22
  if (grabbed) onDrag(p)
}
function onDrag(p) {
  if (!grabbed) return
  const v = Math.round(ax.value.xInv(p.x) * 2) / 2
  state.start = Math.min(startHi.value, Math.max(startLo.value, v))
}
</script>

<template>
  <DemoFrame class="dst" :ready="ready" side="17rem" instruction="Press step. Drag dot 0 to move the start.">
    <template #plot>
      <DemoPlot
        v-slot="{ id }"
        :box="box"
        interactive
        :label="`S against mu with ${state.n} steps of gradient descent from ${fmt(state.start)}, step size ${fmt(state.eta)}`"
        @press="onPress"
        @drag="onDrag"
        @release="grabbed = false"
      >
        <g v-if="ax.ready" :clip-path="`url(#${id})`">
          <line class="dm-ref" :x1="ax.x(best)" :x2="ax.x(best)" :y1="ax.box.t" :y2="ax.box.b" />
          <path class="dm-line" :d="curve" />
          <g v-for="a in arrows" :key="'a' + a.i" class="dst-arrow">
            <path :d="a.d" />
            <path v-if="a.head" class="dst-head" :d="a.head" />
          </g>
          <circle v-for="d in dots" :key="'d' + d.i" :class="d.i === 0 ? 'dst-start dm-grab' : 'dst-dot'" :cx="d.x" :cy="d.y" :r="d.i === 0 ? 6 : DOT" />
          <text v-for="l in labels" :key="'l' + l.key" class="dm-text dm-halo" :x="l.x" :y="l.y" :text-anchor="l.anchor">{{ l.text }}</text>
          <text v-for="e in exits" :key="'e' + e.i" class="dm-text-warn dm-halo" :x="e.x" :y="e.y" :text-anchor="e.anchor">{{ e.text }}</text>
        </g>
        <text v-if="ax.ready" class="dm-text-dim dm-halo" :x="ax.x(best) + 6" :y="ax.box.t + 16">{{ fmt(best, { digits: 3, trim: 1 }) }}</text>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider
        v-model="state.eta"
        label="step size *η*"
        :min="0.01"
        :max="0.3"
        :step="0.01"
        :format="{ digits: 2 }"
        :warn-from="limit - 0.005"
        :stops="[0.1, 0.2, limit, 0.3]"
        :stop-format="{ digits: 2, trim: 1 }"
      />
      <DemoButtons :buttons="[{ id: 'step', label: 'step' }, { id: 'five', label: '5 steps' }]" reset @press="press" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="[]">
        <table class="demo-table">
          <thead>
            <tr>
              <th>step</th>
              <th><DemoSym text="*μ*" /></th>
              <th>slope <DemoSym text="[*dS*|*dμ*]" /></th>
              <th><DemoSym :text="`*μ* − ${fmt(best, { digits: 3, trim: 1 })}`" /></th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="r in rows" :key="r.i" :class="{ on: r.i === state.n, 'dst-off': r.off }">
              <td>{{ r.i }}</td><td>{{ r.mu }}</td><td>{{ r.slope }}</td><td>{{ r.gap }}</td>
            </tr>
            <tr v-for="k in Math.max(0, ROWS - rows.length)" :key="'e' + k" aria-hidden="true"><td>&nbsp;</td><td /><td /><td /></tr>
          </tbody>
        </table>
        <div class="demo-row-wide" :class="regime.ok ? 'demo-tone-dim' : 'demo-tone-warn'">
          each step: gap × {{ fmt(factor, { digits: 2, trim: 1 }) }}: {{ regime.word }}
        </div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.dst-arrow path { fill: none; stroke: var(--fg); stroke-width: 1.4; }
.dst-arrow .dst-head { fill: var(--fg); stroke: none; }
.dst-dot { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.dst-start { fill: var(--demo-c2); stroke: var(--bg); stroke-width: 1.5; }
.dst-off td { color: var(--warn) !important; }
</style>
