<!--
  CountAgain — the count of one bin, measured again and again: each draw is
  another sample of the same size from the same record, and the count of the
  chosen bin lands somewhere else.

    <CountAgain src="p07_draws" :bins="[1, 20, 10, 31]" :bin="1" :first="1" :bars="false" class="fig-fill mt-sm" />

  Props
    src     the data file: edges (the bins' edges), record (the counts of the
            whole record), days (its size), size (days in a draw), draws (the
            counts of every draw, recorded), middle (how many of the sorted
            counts the bracket spans)
    bins    the bins offered, by their left edges
    bin     the bin shown first
    first   the draw shown first (1)
    bars    "bars" on at the opening
    instruction, syncId

  Draws, in one plot with one axis of days for both parts. Left, the histogram
  of the draw shown, the chosen bin filled, the expected counts (record ÷ days
  × size) as a thin stepped line. Right, the chosen bin alone: a dot for each
  draw so far at the height of its count, the newest ringed, a line at the
  expected count; after the last draw the middle counts keep the text colour,
  the others dim, and a bracket spans the middle. With "bars" on, the right
  part shows the last ten draws side by side, each count with ± its square
  root, in the second series colour where the bar does not reach the expected
  count; the histogram's chosen bin carries the newest bar.
  The axis of days ends above the largest count plus its bar, so no bar is cut.

  Nothing is drawn at random in the browser: the draws are those of the file
  (figures/src/data2027/p7_07_data_visualisation.py, numpy default_rng(7)),
  so slide, note and demo show the same numbers. A bar "reaches" when
  |count − expected| ≤ √count. The middle 136 of 200: the sorted counts from
  the 33rd to the 168th.

  Numbers checked (data2027/p07_draws.json; p7.json spread4, draws_bar_reaches_running)
    bin        expected (root)  draws 1–6            reach 6 / 200  middle 136, half  lowest, highest
    1–2 °C     71.3 (8.4)       69 69 74 69 90 77    5 / 133        62–79, 8.5        51, 92
    20–21 °C   52.7 (7.3)       67 59 67 56 45 59    3 / 149        46–59, 6.5        33, 74
    10–11 °C   35.2 (5.9)       35 38 22 35 29 24    3 / 136        29–40, 5.5        22, 51
    31–32 °C   4.0 (2.0)        7 5 6 3 5 3          5 / 132        2–6, 2.0          0, 11
    1–2 °C, bars that reach after draws 1 to 11: 1, 2, 3, 4, 4, 5, 5, 5, 5, 6, 7
    draw 1: 69 ± 8.3; draw 6: 77 ± 8.8; the largest count of any bin in any draw: 92
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  bins: { type: Array, default: () => [] },
  bin: { type: Number, default: null },
  first: { type: Number, default: 1 },
  bars: { type: Boolean, default: false },
  instruction: { type: String, default: 'Press draw again three times, then 200 draws.' },
  syncId: { type: String, default: '' },
})

const LAST = 10                    // draws shown side by side with their bars
const data = useData(() => props.src)
const ready = computed(() => !!data.value?.draws?.length)
const state = useDemoSync(`CountAgain${props.syncId}`, { n: props.first, bin: props.bin, bars: props.bars })

// ---- the draws -----------------------------------------------------------------------------------
const edges = computed(() => data.value.edges)
const total = computed(() => data.value.draws.length)
const n = computed(() => Math.min(total.value, Math.max(1, Math.round(state.n))))
const binList = computed(() => (props.bins.length ? props.bins : [edges.value[0]]).filter((b) => edges.value.indexOf(b) >= 0 && edges.value.indexOf(b) < edges.value.length - 1))
const bin = computed(() => (binList.value.includes(state.bin) ? state.bin : binList.value[0]))
const bi = computed(() => edges.value.indexOf(bin.value))
const binName = (b) => `${fmt(b)}–${fmt(edges.value[edges.value.indexOf(b) + 1])} °C`
const expectedAll = computed(() => data.value.record.map((c) => (c / data.value.days) * data.value.size))
const expected = computed(() => expectedAll.value[bi.value])
const expText = computed(() => fmt(expected.value, { digits: 1 }))
const current = computed(() => data.value.draws[n.value - 1])
const allCounts = computed(() => data.value.draws.map((row) => row[bi.value]))
const counts = computed(() => allCounts.value.slice(0, n.value))
const count = computed(() => counts.value[n.value - 1])
const reaches = (c) => Math.abs(c - expected.value) <= Math.sqrt(c)
const reached = computed(() => counts.value.filter(reaches).length)
const done = computed(() => n.value >= total.value)
// the middle of the sorted counts, once every draw is in
const rank = computed(() => {
  const order = allCounts.value.map((c, i) => [c, i]).sort((a, b) => a[0] - b[0] || a[1] - b[1])
  const r = new Array(order.length)
  order.forEach(([, i], k) => { r[i] = k })
  return { order, r }
})
const middle = computed(() => {
  const m = Math.min(total.value, data.value.middle ?? total.value)
  const k = Math.floor((total.value - m) / 2)
  const lo = rank.value.order[k][0]
  const hi = rank.value.order[total.value - 1 - k][0]
  return { m, k, lo, hi, half: (hi - lo) / 2 }
})

// ---- the axes: one plot, the histogram at the left and the bin's counts at the right, one scale of days ----
const box = usePlotBox()
const top = computed(() => {
  let big = 0
  for (const row of data.value.draws) for (const c of row) if (c > big) big = c
  const step = niceStep(big + Math.sqrt(big), 5)
  return { max: Math.ceil((big + Math.sqrt(big)) / (step / 2)) * (step / 2), step }      // the axis may end on half a step
})
const split = computed(() => Math.round(box.w * 0.6))
const yAxis = (extra) => ({ min: 0, max: ready.value ? top.value.max : 1, step: ready.value ? top.value.step : 1, minor: 2, ...extra })
const hx = useAxis(() => ({
  x: { min: ready.value ? edges.value[0] : 0, max: ready.value ? edges.value[edges.value.length - 1] : 1, step: 10, minor: 2, label: 'daily maximum (°C)' },
  y: yAxis({ label: `days per ${ready.value ? fmt(edges.value[1] - edges.value[0]) : 1} °C` }),
  margin: { l: 52, r: Math.max(0, box.w - split.value), t: 12, b: 46 },
}), box)
const lastShown = computed(() => {
  const from = Math.max(1, n.value - LAST + 1)
  return counts.value.slice(from - 1).map((c, k) => ({ draw: from + k, c, slot: k }))
})
const sx = useAxis(() => {
  const shown = ready.value ? lastShown.value : []
  const names = new Map(shown.length ? [[0.5, fmt(shown[0].draw)], [shown.length - 0.5, fmt(shown[shown.length - 1].draw)]] : [])
  return {
    x: state.bars
      ? { min: 0, max: LAST, ticks: [...names.keys()], format: (v) => names.get(v) ?? '', label: ready.value ? `${binName(bin.value)}: the last ${shown.length === 1 ? 'draw' : `${shown.length} draws`}` : '' }
      : { min: 0, max: 1, ticks: [], label: ready.value ? `${binName(bin.value)}: a dot for each draw` : '' },
    y: yAxis({ format: () => '' }),
    margin: { l: split.value + 16, r: 10, t: 12, b: 46 },
  }
}, box)

// ---- the histogram of the draw shown ----
const stepPath = (values) => {
  const A = hx.value
  let d = ''
  values.forEach((v, i) => {
    d += `${i ? 'L' : 'M'}${A.x(edges.value[i]).toFixed(1)} ${A.y(v).toFixed(1)}H${A.x(edges.value[i + 1]).toFixed(1)}`
  })
  return d
}
const drawPath = computed(() => {
  const A = hx.value
  return `M${A.x(edges.value[0]).toFixed(1)} ${A.y(0).toFixed(1)}${stepPath(current.value).replace(/^M[\d.-]+ /, 'V')}V${A.y(0).toFixed(1)}`
})
const expPath = computed(() => stepPath(expectedAll.value))
const binRect = computed(() => {
  const A = hx.value
  const x = A.x(edges.value[bi.value])
  return { x, w: A.x(edges.value[bi.value + 1]) - x, y: A.y(count.value), h: A.y(0) - A.y(count.value), cx: (x + A.x(edges.value[bi.value + 1])) / 2 }
})
const whisker = (cx, c, A) => {
  const r = Math.sqrt(c)
  return { cx, y: A.y(c), lo: A.y(Math.max(0, c - r)), hi: A.y(c + r), miss: !reaches(c) }
}
const binBar = computed(() => whisker(binRect.value.cx, count.value, hx.value))

// ---- the chosen bin's counts, a dot for each draw ----
const pitch = computed(() => {
  const most = new Map()
  let big = 1
  for (const c of allCounts.value) { const k = (most.get(c) ?? 0) + 1; most.set(c, k); if (k > big) big = k }
  return Math.max(1.5, Math.min(5.4, (sx.value.box.w - 16) / (big + 0.5)))
})
const dots = computed(() => {
  const A = sx.value
  const seen = new Map()
  const { k } = middle.value
  return counts.value.map((c, i) => {
    const col = seen.get(c) ?? 0
    seen.set(c, col + 1)
    const r = rank.value.r[i]
    return {
      i,
      x: A.box.l + 9 + (col + (c % 2 ? 0.5 : 0)) * pitch.value,
      y: A.y(c),
      now: i === n.value - 1,
      outer: done.value && (r < k || r > total.value - 1 - k),
    }
  })
})
const nowDot = computed(() => dots.value[n.value - 1])
const dotR = computed(() => Math.min(2.3, Math.max(1.2, pitch.value * 0.46)))
const bracket = computed(() => {
  const A = sx.value
  const x = A.box.r - 9
  return { x, d: `M${x - 6} ${A.y(middle.value.hi).toFixed(1)}H${x}V${A.y(middle.value.lo).toFixed(1)}H${x - 6}`, ty: A.y(middle.value.hi) - 7 }
})
const lastBars = computed(() => {
  const A = sx.value
  return lastShown.value.map((b) => ({ ...b, ...whisker(A.x(b.slot + 0.5), b.c, A), now: b.draw === n.value }))
})
// from the top of the chosen bin to its newest dot
const guide = computed(() => {
  const H = hx.value
  const to = state.bars ? lastBars.value[lastBars.value.length - 1].cx : nowDot.value.x
  return `M${(binRect.value.x + binRect.value.w).toFixed(1)} ${H.y(count.value).toFixed(1)}H${(to - 5).toFixed(1)}`
})
const expY = computed(() => sx.value.y(expected.value))

// ---- controls and readout ----
const drawButtons = computed(() => [
  { id: 'draw', label: 'draw again', disabled: done.value },
  { id: 'all', label: `${fmt(total.value)} draws` },
])
const binButtons = computed(() => binList.value.map((b) => ({ id: `bin${b}`, label: binName(b) })))
function press(id) {
  if (id === 'draw') state.n = Math.min(total.value, n.value + 1)
  else if (id === 'all') state.n = total.value
  else if (id === 'bars') state.bars = !state.bars
  else state.bin = binList.value.find((b) => `bin${b}` === id)
}
const readout = computed(() => {
  if (!ready.value) return []
  const rows = [
    { label: 'draw', value: `${fmt(n.value)} of ${fmt(total.value)}` },
    { label: `days at ${binName(bin.value)}`, value: state.bars ? `${fmt(count.value)} ± ${fmt(Math.sqrt(count.value), { digits: 1 })}` : fmt(count.value), tone: state.bars && binBar.value.miss ? 'miss' : null },
    { label: 'expected', value: expText.value, tone: 'accent' },
  ]
  if (state.bars) {
    rows.push({ label: `root of ${expText.value}`, value: fmt(Math.sqrt(expected.value), { digits: 1 }) })
    rows.push({ label: `bars that reach ${expText.value}`, value: `${fmt(reached.value)} of ${fmt(n.value)}` })
    return rows
  }
  rows.push({ label: 'so far', value: `${fmt(Math.min(...counts.value))} to ${fmt(Math.max(...counts.value))}` })
  if (done.value) {
    rows.push({ label: `middle ${fmt(middle.value.m)}`, value: `${fmt(middle.value.lo)} to ${fmt(middle.value.hi)}`, tone: 'mid' })
    rows.push({ label: 'half of it', value: fmt(middle.value.half, { digits: 1 }), tone: 'mid' })
  }
  return rows
})
const label = computed(() => (ready.value ? `draw ${n.value} of ${total.value}: ${count.value} days at ${binName(bin.value)}, expected ${expText.value}` : ''))
</script>

<template>
  <DemoFrame class="ca" :ready="ready" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="box" :label="label">
        <template v-if="hx.ready && sx.ready">
          <!-- the histogram of the draw shown -->
          <path class="ca-fill" :d="drawPath" />
          <rect class="ca-bin" :x="binRect.x" :y="binRect.y" :width="binRect.w" :height="binRect.h" />
          <path class="ca-step" :d="drawPath" />
          <path class="ca-exp" :d="expPath" />
          <path class="dm-ref" :d="guide" />
          <g v-if="state.bars" :class="binBar.miss ? 'ca-miss' : 'ca-hit'">
            <line :x1="binBar.cx" :x2="binBar.cx" :y1="binBar.lo" :y2="binBar.hi" />
            <line :x1="binBar.cx - 3.5" :x2="binBar.cx + 3.5" :y1="binBar.lo" :y2="binBar.lo" />
            <line :x1="binBar.cx - 3.5" :x2="binBar.cx + 3.5" :y1="binBar.hi" :y2="binBar.hi" />
          </g>
          <DemoAxes :axis="hx" />
          <text class="dm-text" :x="hx.box.l + 10" :y="hx.box.t + 20">draw {{ fmt(n) }}</text>
          <text class="dm-text-accent" :x="hx.box.l + 10" :y="hx.box.t + 39">expected</text>

          <!-- the chosen bin, draw by draw -->
          <line class="ca-exp" :x1="sx.box.l" :x2="sx.box.r" :y1="expY" :y2="expY" />
          <template v-if="!state.bars">
            <circle v-for="p in dots" :key="p.i" :class="p.now ? 'ca-now' : p.outer ? 'ca-outer' : 'ca-dot'" :cx="p.x" :cy="p.y" :r="p.now ? dotR + 1.6 : dotR" />
            <g v-if="done" class="ca-mid">
              <path :d="bracket.d" />
              <text class="dm-halo" :x="bracket.x" :y="bracket.ty" text-anchor="end">middle {{ fmt(middle.m) }}</text>
            </g>
          </template>
          <template v-else>
            <g v-for="b in lastBars" :key="b.draw" :class="b.miss ? 'ca-miss' : 'ca-hit'">
              <line :x1="b.cx" :x2="b.cx" :y1="b.lo" :y2="b.hi" />
              <line :x1="b.cx - 3.5" :x2="b.cx + 3.5" :y1="b.lo" :y2="b.lo" />
              <line :x1="b.cx - 3.5" :x2="b.cx + 3.5" :y1="b.hi" :y2="b.hi" />
              <circle :cx="b.cx" :cy="b.y" :r="b.now ? 4.2 : 3.2" />
            </g>
          </template>
          <DemoAxes :axis="sx" />
          <text class="dm-text-accent dm-halo" :x="sx.box.l + 8" :y="sx.box.t + 20">expected {{ expText }}</text>
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="drawButtons" @press="press" />
      <DemoButtons label="bin" :buttons="binButtons" :active="`bin${bin}`" @press="press" />
      <DemoButtons :buttons="[{ id: 'bars', label: 'bars' }]" :active="state.bars ? 'bars' : null" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.ca-fill { fill: var(--fg); opacity: 0.14; stroke: none; }
.ca-step { fill: none; stroke: var(--fg); stroke-width: 1.2; stroke-linejoin: miter; }
.ca-bin { fill: var(--fg); stroke: none; }
.ca-exp { fill: none; stroke: var(--demo-c1); stroke-width: 1.6; stroke-linejoin: miter; }
.ca-dot { fill: var(--fg); opacity: 0.9; }
.ca-outer { fill: var(--dim); opacity: 0.75; }
.ca-now { fill: var(--fg); stroke: var(--demo-c1); stroke-width: 1.6; }
.ca-mid path { fill: none; stroke: var(--demo-c2); stroke-width: 1.6; }
.ca-mid text { fill: var(--demo-c2); font-size: var(--fig-tick-label); }
.ca-hit line { stroke: var(--fg); stroke-width: 1.4; }
.ca-hit circle { fill: var(--fg); stroke: var(--bg); stroke-width: 1.2; }
.ca-miss line { stroke: var(--demo-c2); stroke-width: 1.4; }
.ca-miss circle { fill: var(--demo-c2); stroke: var(--bg); stroke-width: 1.2; }
.ca :deep(.demo-tone-miss),
.ca :deep(.demo-tone-mid) { color: var(--demo-c2); }
</style>
