<!--
  PullPanel — a histogram of one draw against a predicted count, and under it
  the pull of each bin: how far the count is from the prediction, in bars.

    <PullPanel src="p07_draws" class="fig-fill mt-sm" />

  Props
    src         the data file: edges (the bins' edges), record (the counts of
                the whole record), days (its size), size (days in a draw),
                draws (the counts of every draw, recorded), record_1900_1915
                (the counts of the days of 1900–1915), days_1900_1915
    prediction  the prediction shown first: "record", "early" or "warmer"
    first       the draw shown first (1)
    bin         the bin picked first, by its left edge (20)
    least       the days a bin needs to get a pull (10)
    instruction, syncId

  One plot, two panels on one axis of temperature. Above, the draw: a point
  for each bin with days, with ± the square root of its count, and the
  expected count as a stepped line. Below, the pull of each bin of `least`
  days or more, pull = (count − expected count) ÷ √count, as a point; a band
  out to one bar, a lighter one out to two; the pull axis ends at ±5 and a
  pull beyond it is a triangle at the edge (the readout has its value).
  A bin farther than two bars is in the second series colour in both panels.

  Three predictions of the counts:
    whole record     record ÷ days × size (the draws come from it)
    1900–1915 only   record_1900_1915 ÷ days_1900_1915 × size
    1 °C warmer      the whole record with every day 1 °C up: the expected
                     count of a bin is that of the bin 1 °C below (0 for the
                     first bin)

  Controls: "draw again" (the next recorded draw), "200 draws" (every draw at
  once: a dot for each count above and for each pull below, the draws side by
  side inside their bin; press it again, or "draw again", to leave), the
  three predictions, "reset". A press on the plot picks a bin: a band marks
  it in both panels, its pull is written beside the band, and the readout
  writes its arithmetic, (67 − 52.66) ÷ 8.19 = +1.75 bars: the expected
  count and the bar to two decimals in this line, so that it adds up (one
  decimal in the rows above it, as the deck prints them), the pull from
  the unrounded values. A pull is printed with two decimals, and with one more
  when two would print it as exactly 1 or 2 (16–17 °C in draw 1: +1.001,
  outside one bar). With "200 draws" on, the readout gives the picked bin's
  lowest and highest count and the draws in which it is beyond two bars.

  Nothing is drawn at random in the browser: the draws are those of the file
  (figures/src/data2027/p7_07_data_visualisation.py, numpy default_rng(7)),
  so slide, note and demo show the same numbers.

  Numbers checked (data2027/p07_draws.json; p7.json pull_predictions,
  pull_draws_1_2, pull_within_all_draws, pull_running_draws, pull_bin_20_21,
  pull_beyond_five, within_one_bar, within_two_bars, bins_10_or_more,
  pull_20_21, draw2_7_8, farthest_two, pulls_all_draws)
                      draw 1: bins of 10+, within one, within two, largest   draw 2          200 draws: bins of 10+, within one, within two, beyond two, draws with a bin beyond two
    whole record      37, 26, 37, 1.75 (20–21 °C)                             38, 29, 36      7701, 5442, 7392, 309, 157
    1900–1915 only    37, 20, 31, 3.31 (20–21 °C)                             38, 22, 32      7701, 3720, 6247, 1454, 200
    1 °C warmer       37, 21, 32, 2.84 (2–3 °C)                               38, 19, 32      7701, 4267, 6735, 966, 197
    draws with a bin beyond two bars, after draws 1 to 6: whole record 0, 1, 2, 2, 3, 4; the other two 1, 2, 3, 4, 5, 6
    20–21 °C, draw 1: 67 ± 8.2 days; expected 52.7, 39.9, 49.9; pull +1.75, +3.31, +2.08
      200 draws: 33 to 74 days; beyond two bars in 7, 84, 10 draws
    draw 2, 7–8 °C, whole record: 24 days, expected 37.0, bar 4.9, pull −2.66; its other far bin: −4 to −3 °C, +2.23
    draw 1, whole record, just outside one bar: 16–17 °C +1.001, 24–25 °C +1.02, 18–19 °C +1.03
    pulls beyond five bars (triangles): 0, 11, 2 of the 7701; the farthest −6.80 (1900–1915 only, draw 121, 0–1 °C)
    the count axis ends at 110: the largest count of any draw 92, plus its bar 9.6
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
import { fmt, round } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  prediction: { type: String, default: 'record' },
  first: { type: Number, default: 1 },
  bin: { type: Number, default: 20 },
  least: { type: Number, default: 10 },
  instruction: { type: String, default: 'Draw again, 200 draws, then 1900–1915 only. Tap a bin.' },
  syncId: { type: String, default: '' },
})

const PREDICTIONS = [
  { id: 'record', label: 'whole record', legend: 'expected from the whole record', name: 'the whole record' },
  { id: 'early', label: '1900–1915 only', legend: 'expected from 1900–1915 only', name: '1900–1915 only' },
  { id: 'warmer', label: '1 °C warmer', legend: 'expected if 1 °C warmer', name: 'the record 1 °C warmer' },
]
const RANGE = 5                    // the pull axis, bars each way
const GAP = 10                     // px between the two panels
const data = useData(() => props.src)
const ready = computed(() => !!data.value?.draws?.length)
const state = useDemoSync(`PullPanel${props.syncId}`, {
  n: props.first,
  all: false,
  pred: PREDICTIONS.some((p) => p.id === props.prediction) ? props.prediction : 'record',
  pick: props.bin,
})

// ---- the draws and the three predictions ---------------------------------------------------------
const edges = computed(() => data.value.edges)
const bins = computed(() => edges.value.length - 1)
const total = computed(() => data.value.draws.length)
const n = computed(() => Math.min(total.value, Math.max(1, Math.round(state.n))))
const pred = computed(() => PREDICTIONS.find((p) => p.id === state.pred) ?? PREDICTIONS[0])
const picked = computed(() => {
  const i = edges.value.indexOf(state.pick)
  return i >= 0 && i < bins.value ? i : 0
})
const binName = (i) => {
  const a = edges.value[i]
  const b = edges.value[i + 1]
  return a < 0 || b < 0 ? `${fmt(a)} to ${fmt(b)} °C` : `${fmt(a)}–${fmt(b)} °C`
}
const predictions = computed(() => {
  const d = data.value
  const up = Math.round(1 / (d.edges[1] - d.edges[0]))          // bins in 1 °C
  return {
    record: d.record.map((c) => (c / d.days) * d.size),
    early: d.record_1900_1915.map((c) => (c / d.days_1900_1915) * d.size),
    warmer: d.record.map((_, i) => (i >= up ? (d.record[i - up] / d.days) * d.size : 0)),
  }
})
const expected = computed(() => predictions.value[pred.value.id])
const pullOf = (c, e) => (c >= props.least ? (c - e) / Math.sqrt(c) : null)
// every draw against the prediction chosen: the pulls and how many lie where
const table = computed(() => {
  const ex = expected.value
  return data.value.draws.map((row) => {
    const pulls = row.map((c, i) => pullOf(c, ex[i]))
    let tall = 0
    let in1 = 0
    let in2 = 0
    for (const p of pulls) {
      if (p == null) continue
      tall += 1
      if (Math.abs(p) <= 1) in1 += 1
      if (Math.abs(p) <= 2) in2 += 1
    }
    return { pulls, tall, in1, in2, far: tall - in2 }
  })
})
const current = computed(() => data.value.draws[n.value - 1])
const now = computed(() => table.value[n.value - 1])
const withFar = (rows) => rows.filter((r) => r.far > 0).length
const sums = computed(() => table.value.reduce((s, r) => ({ tall: s.tall + r.tall, in1: s.in1 + r.in1, in2: s.in2 + r.in2, far: s.far + r.far }), { tall: 0, in1: 0, in2: 0, far: 0 }))
// the picked bin over every draw
const pickedAll = computed(() => {
  const i = picked.value
  let lo = Infinity
  let hi = -Infinity
  let tall = 0
  let far = 0
  data.value.draws.forEach((row, j) => {
    lo = Math.min(lo, row[i])
    hi = Math.max(hi, row[i])
    const p = table.value[j].pulls[i]
    if (p != null) { tall += 1; if (Math.abs(p) > 2) far += 1 }
  })
  return { lo, hi, tall, far }
})
// two decimals; one more where two would print a pull just outside a band as exactly 1 or 2
function pullText(p) {
  let d = 2
  while (d < 4 && [1, 2].includes(Math.abs(round(p, d))) && ![1, 2].includes(Math.abs(p))) d += 1
  return fmt(p, { digits: d, sign: true })
}

// ---- the axes: two panels, one above the other, on the same axis of temperature -------------------
const box = usePlotBox()
const M = { l: 52, r: 12, t: 12, b: 46 }
const panels = computed(() => {
  const h = Math.max(0, box.h - M.t - M.b - GAP)
  const low = Math.round(h * 0.42)
  return { up: h - low, low }
})
const top = computed(() => {
  let big = 0
  for (const row of data.value.draws) for (const c of row) if (c > big) big = c
  big += Math.sqrt(big)
  for (const list of Object.values(predictions.value)) for (const e of list) if (e > big) big = e
  const step = niceStep(big, 5)
  return { max: Math.ceil(big / (step / 2)) * (step / 2), step }      // the axis may end on half a step
})
const xAxis = (extra) => ({ min: ready.value ? edges.value[0] : 0, max: ready.value ? edges.value[bins.value] : 1, step: 10, minor: 2, ...extra })
const up = useAxis(() => ({
  x: xAxis({ format: () => '', label: false }),
  y: { min: 0, max: ready.value ? top.value.max : 1, step: ready.value ? top.value.step : 1, minor: 2, label: `days per ${ready.value ? fmt(edges.value[1] - edges.value[0]) : 1} °C` },
  margin: { ...M, b: M.b + panels.value.low + GAP },
}), box)
const lo = useAxis(() => ({
  x: xAxis({ label: 'daily maximum (°C)' }),
  y: { min: -RANGE, max: RANGE, step: 2, minor: 2, label: 'pull (bars)' },
  margin: { ...M, t: M.t + panels.value.up + GAP },
}), box)
const drawn = computed(() => up.value.ready && lo.value.ready && panels.value.low > 20)

const px = (v) => Number(v.toFixed(1))
const cols = computed(() => edges.value.slice(0, -1).map((e, i) => {
  const x0 = up.value.x(e)
  const x1 = up.value.x(edges.value[i + 1])
  return { x0, w: x1 - x0, cx: (x0 + x1) / 2 }
}))
const expPath = computed(() => {
  const A = up.value
  let d = ''
  expected.value.forEach((v, i) => {
    d += `${i ? 'L' : 'M'}${px(cols.value[i].x0)} ${px(A.y(v))}H${px(cols.value[i].x0 + cols.value[i].w)}`
  })
  return d
})
const pickBand = computed(() => {
  const c = cols.value[picked.value]
  return { x: px(c.x0), w: px(c.w) }
})
const bands = computed(() => {
  const A = lo.value
  return { y2: A.y(2), h2: A.y(-2) - A.y(2), y1: A.y(1), h1: A.y(-1) - A.y(1), y0: A.y(0) }
})
// a pull beyond the axis: a triangle at the edge, pointing out
const offMark = (cx, p, s = 3.6) => {
  const A = lo.value
  const tip = p > 0 ? A.box.t + 2 : A.box.b - 2
  const back = p > 0 ? tip + 1.7 * s : tip - 1.7 * s
  return `M${px(cx)} ${px(tip)}L${px(cx - s)} ${px(back)}H${px(cx + s)}Z`
}

// ---- one draw: a point and a bar for each bin with days, a point for each pull ---------------------
const view = computed(() => {
  const U = up.value
  const L = lo.value
  const cap = Math.min(2.6, cols.value[0].w * 0.3)
  const points = []
  const pulls = []
  let bars = ''
  let barsFar = ''
  let off = ''
  current.value.forEach((c, i) => {
    if (c <= 0) return
    const { cx } = cols.value[i]
    const p = now.value.pulls[i]
    const far = p != null && Math.abs(p) > 2
    const r = Math.sqrt(c)
    const yLo = px(U.y(Math.max(0, c - r)))
    const yHi = px(U.y(c + r))
    const bar = `M${px(cx)} ${yLo}V${yHi}M${px(cx - cap)} ${yLo}h${px(2 * cap)}M${px(cx - cap)} ${yHi}h${px(2 * cap)}`
    if (far) barsFar += bar
    else bars += bar
    const on = i === picked.value
    points.push({ i, cx: px(cx), cy: px(U.y(c)), far, on })
    if (p == null) return
    if (Math.abs(p) > RANGE) off += offMark(cx, p)
    else pulls.push({ i, cx: px(cx), cy: px(L.y(p)), far, on })
  })
  return { points, pulls, bars, barsFar, off }
})
// the picked bin's pull, written beside the band of its bin: at the top of the lower panel, at its foot when the point is up there
const pickLabel = computed(() => {
  const p = now.value.pulls[picked.value]
  if (p == null) return null
  const L = lo.value
  const { cx } = cols.value[picked.value]
  const { w } = cols.value[picked.value]
  const y = p > RANGE - 2 ? L.box.b - 8 : L.box.t + 17
  const left = cx > L.box.r - 96
  return { x: px(left ? cx - w / 2 - 5 : cx + w / 2 + 5), y: px(y), anchor: left ? 'end' : 'start', text: `${pullText(p)} bars`, far: Math.abs(p) > 2 }
})

// ---- every draw at once: a dot for each count and each pull, the draws side by side in their bin ----
const cloud = computed(() => {
  const U = up.value
  const L = lo.value
  const rows = table.value
  const last = Math.max(1, rows.length - 1)
  const out = { counts: '', countsFar: '', pulls: '', pullsFar: '', off: '' }
  data.value.draws.forEach((row, j) => {
    const f = j / last
    row.forEach((c, i) => {
      if (c <= 0) return
      const col = cols.value[i]
      const x = px(col.x0 + 1.2 + f * Math.max(0, col.w - 2.4))
      const p = rows[j].pulls[i]
      const far = p != null && Math.abs(p) > 2
      const dot = `M${x} ${px(U.y(c))}h0`
      if (far) out.countsFar += dot
      else out.counts += dot
      if (p == null) return
      if (Math.abs(p) > RANGE) out.off += offMark(x, p, 2.6)
      else if (far) out.pullsFar += `M${x} ${px(L.y(p))}h0`
      else out.pulls += `M${x} ${px(L.y(p))}h0`
    })
  })
  return out
})

// ---- controls and readout ------------------------------------------------------------------------
const drawButtons = computed(() => [
  { id: 'draw', label: 'draw again', disabled: !state.all && n.value >= total.value },
  { id: 'all', label: `${fmt(total.value)} draws` },
])
const predButtons = PREDICTIONS.map((p) => ({ id: p.id, label: p.label }))
function press(id) {
  if (id === 'draw') {
    state.n = Math.min(total.value, n.value + 1)
    state.all = false
  } else if (id === 'all') state.all = !state.all
  else if (PREDICTIONS.some((p) => p.id === id)) state.pred = id
}
function tap(p) {
  const A = up.value
  if (!drawn.value || p.x < A.box.l || p.x > A.box.r) return
  const v = A.xInv(p.x)
  let i = edges.value.findIndex((e, k) => k < bins.value && v < edges.value[k + 1])
  if (i < 0) i = bins.value - 1
  state.pick = edges.value[i]
}
const readout = computed(() => {
  if (!ready.value) return []
  const i = picked.value
  const e = expected.value[i]
  const least = fmt(props.least)
  if (state.all) {
    const s = sums.value
    const a = pickedAll.value
    return [
      { label: 'draws', value: fmt(total.value) },
      { label: `bins of ${least} days or more`, value: fmt(s.tall) },
      { label: 'within one bar', value: fmt(s.in1) },
      { label: 'within two bars', value: fmt(s.in2) },
      { label: 'beyond two bars', value: fmt(s.far), tone: s.far ? 'far' : null },
      { label: 'draws with a bin beyond two', value: `${fmt(withFar(table.value))} of ${fmt(total.value)}`, tone: s.far ? 'far' : null },
      { label: `days at ${binName(i)}`, value: `${fmt(a.lo)} to ${fmt(a.hi)}` },
      { label: 'expected', value: fmt(e, { digits: 1 }), tone: 'accent' },
      a.tall
        ? { label: `${binName(i)} beyond two`, value: `${fmt(a.far)} of ${fmt(a.tall)}`, tone: a.far ? 'far' : null }
        : { wide: `no draw reaches ${least} days: no pull`, tone: 'dim' },
    ]
  }
  const r = now.value
  const c = current.value[i]
  const p = r.pulls[i]
  const bar = fmt(Math.sqrt(c), { digits: 1 })
  return [
    { label: 'draw', value: `${fmt(n.value)} of ${fmt(total.value)}` },
    { label: `bins of ${least} days or more`, value: fmt(r.tall) },
    { label: 'within one bar', value: fmt(r.in1) },
    { label: 'within two bars', value: fmt(r.in2) },
    { label: 'beyond two bars', value: fmt(r.far), tone: r.far ? 'far' : null },
    { label: 'draws with a bin beyond two', value: `${fmt(withFar(table.value.slice(0, n.value)))} of ${fmt(n.value)}` },
    { label: `days at ${binName(i)}`, value: c > 0 ? `${fmt(c)} ± ${bar}` : fmt(c) },
    { label: 'expected', value: fmt(e, { digits: 1 }), tone: 'accent' },
    p == null
      ? { wide: `under ${least} days: no pull`, tone: 'dim' }
      : { wide: `(${fmt(c)} − ${fmt(e, { digits: 2 })}) ÷ ${fmt(Math.sqrt(c), { digits: 2 })} = ${pullText(p)} bars`, tone: Math.abs(p) > 2 ? 'far' : 'fg' },
  ]
})
const label = computed(() => {
  if (!ready.value) return ''
  if (state.all) return `${fmt(total.value)} draws against ${pred.value.name}: ${fmt(sums.value.far)} of ${fmt(sums.value.tall)} bins beyond two bars`
  return `draw ${fmt(n.value)} against ${pred.value.name}: ${fmt(now.value.in1)} of ${fmt(now.value.tall)} bins within one bar, ${fmt(now.value.in2)} within two`
})
</script>

<template>
  <DemoFrame class="pp" :ready="ready" side="16.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="box" :label="label" interactive @press="tap">
        <template v-if="drawn">
          <!-- the picked bin, in both panels -->
          <rect class="pp-pick" :x="pickBand.x" :y="up.box.t" :width="pickBand.w" :height="up.box.h" />
          <rect class="pp-pick" :x="pickBand.x" :y="lo.box.t" :width="pickBand.w" :height="lo.box.h" />
          <!-- out to two bars, out to one, and no distance at all -->
          <rect class="pp-band" :x="lo.box.l" :y="bands.y2" :width="lo.box.w" :height="bands.h2" />
          <rect class="pp-band" :x="lo.box.l" :y="bands.y1" :width="lo.box.w" :height="bands.h1" />
          <line class="pp-zero" :x1="lo.box.l" :x2="lo.box.r" :y1="bands.y0" :y2="bands.y0" />

          <template v-if="!state.all">
            <path class="pp-exp" :d="expPath" />
            <path class="pp-bars" :d="view.bars" />
            <path class="pp-bars pp-far" :d="view.barsFar" />
            <circle v-for="p in view.points" :key="`c${p.i}`" class="pp-pt" :class="{ 'pp-far': p.far }" :cx="p.cx" :cy="p.cy" :r="p.on ? 3.4 : 2.5" />
            <circle v-for="p in view.pulls" :key="`p${p.i}`" class="pp-pt" :class="{ 'pp-far': p.far }" :cx="p.cx" :cy="p.cy" :r="p.on ? 4 : 3" />
            <path class="pp-off" :d="view.off" />
          </template>
          <template v-else>
            <path class="pp-cloud" :d="cloud.counts" />
            <path class="pp-cloud pp-far" :d="cloud.countsFar" />
            <path class="pp-exp" :d="expPath" />
            <path class="pp-cloud" :d="cloud.pulls" />
            <path class="pp-cloud pp-far" :d="cloud.pullsFar" />
            <path class="pp-off" :d="cloud.off" />
          </template>

          <DemoAxes :axis="up" />
          <DemoAxes :axis="lo" />
          <text class="dm-text dm-halo" :x="up.box.l + 10" :y="up.box.t + 20">{{ state.all ? `${fmt(total)} draws of` : `draw ${fmt(n)}:` }} {{ fmt(data.size) }} days</text>
          <text class="dm-text-accent dm-halo" :x="up.box.l + 10" :y="up.box.t + 39">{{ pred.legend }}</text>
          <text v-if="!state.all && pickLabel" class="dm-text dm-halo" :class="{ 'pp-far-text': pickLabel.far }" :x="pickLabel.x" :y="pickLabel.y" :text-anchor="pickLabel.anchor">{{ pickLabel.text }}</text>
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="drawButtons" :active="state.all ? 'all' : null" @press="press" />
      <DemoButtons label="expected from" :buttons="predButtons" :active="pred.id" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.pp-pick { fill: var(--fg); opacity: 0.14; stroke: none; }
.pp-band { fill: var(--fg); opacity: 0.08; stroke: none; }
.pp-zero { stroke: var(--demo-c1); stroke-width: 1.6; }
.pp-exp { fill: none; stroke: var(--demo-c1); stroke-width: 1.6; stroke-linejoin: miter; }
.pp-bars { fill: none; stroke: var(--fg); stroke-width: 1.2; }
.pp-bars.pp-far { stroke: var(--demo-c2); }
.pp-pt { fill: var(--fg); stroke: var(--bg); stroke-width: 0.8; }
.pp-pt.pp-far { fill: var(--demo-c2); }
.pp-off { fill: var(--demo-c2); stroke: none; }
.pp-cloud { fill: none; stroke: var(--fg); stroke-width: 1.8; stroke-linecap: round; opacity: 0.45; }
.pp-cloud.pp-far { stroke: var(--demo-c2); opacity: 0.9; }
.pp-far-text { fill: var(--demo-c2); }
.pp :deep(.demo-tone-far) { color: var(--demo-c2); }
.pp :deep(.demo-tone-fg) { color: var(--fg); }
</style>
