<!--
  FourDraws — a few values drawn at random from a column, again and again:
  the sum of their squared deviations from their own mean, divided by their
  number and by one less, averaged over the draws and set against the
  column's own mean square. The last draw's squares taken from the column's
  mean stand under those from its own mean, which are always the smaller.

    <FourDraws src="p8_penguins" field="bill_length_mm" hist="bill_hist" unit="mm"
               x-label="bill length (mm)" count-label="bills" :size="4" :seed="8"
               :batches="[1000, 100000]"
               instruction="Draw four bills, then many: compare ÷ 4 with ÷ 3."
               class="fig-fill mt-sm" />

  Props
    src, field    the data file and the key of the column (a list, in file order)
    hist          the key of its histogram { start, width, counts }
    unit, xLabel, countLabel   the unit of the values; the axes' words
    size          the values in one draw (4)
    seed          the seed of the draws
    batches       the buttons that go to that many draws ([1000, 100000])
    drawLabel     the button that adds one draw ("draw four")
    instruction   the line at the foot
    syncId        a suffix for a second copy on one slide

  Draws. Top: the column as a histogram outline in --dim, its mean in --c4
  (the mean's colour in the week's figures); the values of the last draw as
  --fg dots and their own mean as an --fg tick (not --c1: that is one species
  in week 8, and a draw mixes the species). Bottom: two bars, the mean over
  the draws of Σ (xᵢ − x̄)² ÷ size and ÷ (size − 1), and a dashed line at the
  column's Σ ÷ N; the scale ends at twice that value, and a bar beyond it is
  drawn to the edge with an arrow and its number.

  The draws are seeded (rng.js, mulberry32): draw j takes `size` numbers u in
  [0, 1), each the value at index floor(u × N) of the list. The state is the
  number of draws; the draws are replayed from the seed, so the numbers
  repeat and the data script computes the same ones.

  Numbers checked (data2027/p8_penguins.json, keys bill_length_mm and
  bill_hist; p8.json fourdraws_seeded, draws_*, bills_*; seed 8)
    the column    342 bills, mean 43.92 mm, Σ ÷ 342 = 29.72 mm²
    draw 1        34.5, 45.7, 37.8, 51.3 mm; mean 42.3 mm; Σ = 173.6 mm²; ÷ 4 = 43.4, ÷ 3 = 57.9;
                  the same four from 43.92 mm: 183.8 mm²
    draw 2        45.2, 48.7, 46.1, 36.7 mm; mean 44.2 mm; 81.1 mm²; 20.3 and 27.0;
                  means over the two draws 31.8 and 42.5
    1000 draws    22.1 and 29.5 mm² · 100 000 draws: 22.3 and 29.7 mm² (22.280, 29.707)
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
import { makeAxis, usePlotBox, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { mulberry32 } from 'slidev-addon-course/demo/rng.js'
import { mean, sumSquares } from 'slidev-addon-course/demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, required: true },
  hist: { type: String, default: '' },
  unit: { type: String, default: '' },
  xLabel: { type: String, default: '' },
  countLabel: { type: String, default: 'count' },
  size: { type: Number, default: 4 },
  seed: { type: Number, default: 1 },
  batches: { type: Array, default: () => [1000, 100000] },
  drawLabel: { type: String, default: 'draw four' },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const xs = computed(() => data.value?.[props.field] ?? [])
const bins = computed(() => data.value?.[props.hist] ?? null)
const ready = computed(() => xs.value.length > 0)
const state = useDemoSync(`FourDraws${props.syncId}`, { n: 0 })

// ---- the numbers ----------------------------------------------------------------------------------
const decimalsOf = (v) => (String(Number(v.toPrecision(12))).split('.')[1] ?? '').length
const dec = computed(() => Math.max(0, ...xs.value.slice(0, 50).map(decimalsOf)))      // the data's decimals
const column = computed(() => (ready.value ? { n: xs.value.length, mean: mean(xs.value), ms: sumSquares(xs.value) / xs.value.length } : null))
// n draws replayed from the seed: the last one, and the means of the two results over all of them
const sim = computed(() => {
  const list = xs.value
  const n = state.n
  if (!list.length || n < 1) return null
  const next = mulberry32(props.seed)
  const k = props.size
  const m = mean(list)
  let a = 0
  let b = 0
  let last = null
  for (let j = 0; j < n; j++) {
    const d = []
    for (let i = 0; i < k; i++) d.push(list[Math.floor(next() * list.length)])
    const q = sumSquares(d)
    a += q / k
    b += q / (k - 1)
    if (j === n - 1) last = { values: d, mean: mean(d), ss: q, ssColumn: d.reduce((t, v) => t + (v - m) ** 2, 0), overN: q / k, overN1: q / (k - 1) }
  }
  return { last, meanOverN: a / n, meanOverN1: b / n }
})
const u2 = computed(() => `${props.unit}²`)
const one = (v) => fmt(v, { digits: dec.value })
const two = (v) => fmt(v, { digits: dec.value + 1 })
const readout = computed(() => {
  const c = column.value
  if (!c) return []
  const out = [{ label: `all ${fmt(c.n)}: Σ ÷ ${fmt(c.n)}`, value: two(c.ms), unit: u2.value }]
  const s = sim.value
  if (!s) return [...out, { wide: 'no draw yet', tone: 'dim' }]
  out.push({ wide: `draw ${fmt(state.n)} (${props.unit})`, tone: 'dim' })
  out.push({ wide: s.last.values.map(one).join(', ') })
  out.push({ label: 'their mean', value: one(s.last.mean), unit: props.unit })
  out.push({ label: 'Σ (*x_i* − their mean)²', value: one(s.last.ss), unit: u2.value })
  out.push({ label: `Σ (*x_i* − ${two(c.mean)})²`, value: one(s.last.ssColumn), unit: u2.value, tone: 'dim' })
  out.push({ label: `÷ ${props.size}`, value: one(s.last.overN), unit: u2.value })
  out.push({ label: `÷ ${props.size - 1}`, value: one(s.last.overN1), unit: u2.value })
  out.push({ wide: `mean over ${state.n > 1 ? `the ${fmt(state.n)} draws` : 'one draw'}`, tone: 'dim' })
  out.push({ label: `of ÷ ${props.size}`, value: one(s.meanOverN), unit: u2.value })
  out.push({ label: `of ÷ ${props.size - 1}`, value: one(s.meanOverN1), unit: u2.value, tone: 'accent' })
  return out
})

// ---- the picture: the column on top, the two bars under it --------------------------------------------
const plot = usePlotBox()
const split = computed(() => Math.round(plot.h * 0.58))
const upper = computed(() => {
  const b = bins.value
  const lo = b ? b.start : Math.floor(Math.min(...xs.value))
  const hi = b ? b.start + b.width * b.counts.length : Math.ceil(Math.max(...xs.value))
  const most = b ? Math.max(...b.counts) : 1
  const st = niceStep(most * 1.25, 4)
  return makeAxis({
    x: { min: lo, max: hi, step: niceStep(hi - lo, 7), minor: 2, label: props.xLabel || false },
    y: { min: 0, max: Math.ceil((most * 1.25) / st) * st, step: st, minor: 2, label: props.countLabel },
  }, { w: plot.w, h: split.value })
})
const scaleMax = computed(() => {
  const ref = column.value?.ms ?? 1
  const st = niceStep(2 * ref, 6)
  return { max: Math.ceil((2 * ref) / st - 1e-9) * st, step: st }
})
const lower = computed(() => makeAxis({
  x: { min: 0, max: scaleMax.value.max, step: scaleMax.value.step, minor: 2, label: `mean over the draws (${u2.value})` },
  y: { min: 0, max: 1, ticks: [], label: false },
  margin: { l: 56, t: 24 },
}, { w: plot.w, h: Math.max(0, plot.h - split.value) }))

const outline = computed(() => {
  const a = upper.value
  const b = bins.value
  if (!a.ready || !b) return ''
  let d = `M${a.x(b.start).toFixed(1)} ${a.box.b}`
  b.counts.forEach((c, i) => { d += `V${a.y(c).toFixed(1)}H${a.x(b.start + b.width * (i + 1)).toFixed(1)}` })
  return `${d}V${a.box.b}`
})
const dots = computed(() => {
  const a = upper.value
  const s = sim.value
  if (!a.ready || !s) return null
  const seen = new Map()
  const pts = s.last.values.map((v, i) => {
    const k = seen.get(v) || 0
    seen.set(v, k + 1)
    return { i, x: a.x(v), y: a.box.b - 9 - k * 12 }
  })
  const xm = a.x(s.last.mean)
  const right = xm > a.box.r - 150
  return { pts, xm, y1: a.box.b, y2: a.box.b - 40, label: { x: xm + (right ? -7 : 7), y: a.box.b - 44, anchor: right ? 'end' : 'start' } }
})
const columnMark = computed(() => {
  const a = upper.value
  const c = column.value
  if (!a.ready || !c) return null
  const x = a.x(c.mean)
  return { x, text: `mean of all ${fmt(c.n)}: ${fmt(c.mean, { digits: dec.value + 1, unit: props.unit })}` }
})
const bars = computed(() => {
  const a = lower.value
  const c = column.value
  if (!a.ready || !c) return null
  const h = Math.max(10, Math.min(24, (a.box.h - 18) / 2))
  const gap = (a.box.h - 2 * h) / 3
  const s = sim.value
  const row = (i, label, v) => {
    const y = a.box.t + gap + i * (h + gap)
    const over = v != null && v > scaleMax.value.max
    const x2 = v == null ? a.box.l : over ? a.box.r - 12 : a.x(v)
    // the number after the bar, or inside its end when the frame's edge is too near
    const inside = over || x2 > a.box.r - 46
    return {
      label, y, h, w: Math.max(0, x2 - a.box.l), shown: v != null, over,
      text: v == null ? '' : one(v),
      tx: over ? a.box.r - 18 : inside ? x2 - 7 : x2 + 7, anchor: inside ? 'end' : 'start', inside,
      arrow: over ? `M${a.box.r - 2} ${y + h / 2}l-10 -${h / 2}v${h}z` : '',
    }
  }
  return {
    rows: [row(0, `÷ ${props.size}`, s?.meanOverN), row(1, `÷ ${props.size - 1}`, s?.meanOverN1)],
    ref: { x: a.x(c.ms), text: `all ${fmt(c.n)}, Σ ÷ ${fmt(c.n)}: ${fmt(c.ms, { digits: dec.value + 1 })} ${u2.value}` },
  }
})

const buttons = computed(() => [
  { id: 'one', label: props.drawLabel },
  ...props.batches.map((b) => ({ id: `to-${b}`, label: `${fmt(b)} draws` })),
])
const active = computed(() => (props.batches.includes(state.n) ? `to-${state.n}` : null))
function press(id) { state.n = id === 'one' ? state.n + 1 : Number(String(id).slice(3)) }
const plotLabel = computed(() => {
  const s = sim.value
  return s
    ? `${state.n} draws of ${props.size}; mean of the sum of squares divided by ${props.size}: ${one(s.meanOverN)}, by ${props.size - 1}: ${one(s.meanOverN1)}`
    : 'The column as a histogram; no draw yet'
})
</script>

<template>
  <DemoFrame class="fdr" :ready="ready" side="17rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="plot" :label="plotLabel">
        <template v-if="upper.ready">
          <path class="fdr-outline" :d="outline" />
          <template v-if="columnMark">
            <line class="fdr-column" :x1="columnMark.x" :x2="columnMark.x" :y1="upper.box.t" :y2="upper.box.b" />
            <text class="fdr-column-text dm-halo" :x="columnMark.x + 7" :y="upper.box.t + 17">{{ columnMark.text }}</text>
          </template>
          <template v-if="dots">
            <line class="fdr-own" :x1="dots.xm" :x2="dots.xm" :y1="dots.y1" :y2="dots.y2" />
            <text class="dm-text dm-halo" :x="dots.label.x" :y="dots.label.y" :text-anchor="dots.label.anchor">their mean {{ fmt(sim.last.mean, { digits: dec, unit }) }}</text>
            <circle v-for="p in dots.pts" :key="p.i" class="dm-point" :cx="p.x" :cy="p.y" r="5" />
          </template>
          <DemoAxes :axis="upper" :clip="id" />
        </template>
        <g v-if="lower.ready && bars" :transform="`translate(0 ${split})`">
          <template v-for="r in bars.rows" :key="r.label">
            <text class="ixf-tl" :x="lower.box.l - 8" :y="r.y + r.h / 2" text-anchor="end" dy="0.33em">{{ r.label }}</text>
            <template v-if="r.shown">
              <rect class="fdr-bar" :x="lower.box.l" :y="r.y" :width="r.w" :height="r.h" />
              <path v-if="r.over" class="fdr-arrow" :d="r.arrow" />
              <text :class="r.inside ? 'fdr-inside' : 'dm-text dm-halo'" :x="r.tx" :y="r.y + r.h / 2" :text-anchor="r.anchor" dy="0.33em">{{ r.text }}</text>
            </template>
          </template>
          <line class="dm-ref" :x1="bars.ref.x" :x2="bars.ref.x" :y1="lower.box.t" :y2="lower.box.b" />
          <text class="dm-text-dim" :x="bars.ref.x" :y="lower.box.t - 7" text-anchor="middle">{{ bars.ref.text }}</text>
          <DemoAxes :axis="lower" />
        </g>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="buttons" :active="active" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.fdr-outline { fill: color-mix(in srgb, var(--dim) 10%, transparent); stroke: var(--dim); stroke-width: 1.2; stroke-linejoin: miter; }
.fdr-column { stroke: var(--demo-c4); stroke-width: 2; }
.fdr-column-text { fill: var(--demo-c4); font-size: var(--fig-tick-label); }
.fdr-own { stroke: var(--fg); stroke-width: 2; }
.fdr-bar { fill: color-mix(in srgb, var(--fg) 72%, transparent); stroke: var(--fg); stroke-width: 1; }
.fdr-arrow { fill: var(--fg); stroke: none; }
.fdr-inside { fill: var(--bg); font-size: var(--fig-tick-label); stroke: none; }
</style>
