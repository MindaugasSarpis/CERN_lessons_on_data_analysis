<!--
  BinWidthExplorer (2027) — one list of values as a histogram whose bin width
  is chosen with a button: wide bins hide the shape, narrow ones show the step
  the file is written in.

    <BinWidthExplorer :bin="10" src="p07_hist" class="fig-fill mt-sm" />

  Props
    src      the data file: days, k0 (the first value, in tenths), counts (the
             days at each tenth from k0 on), sample { days, counts } (one draw
             of the same record, counted the same way)
    bin      the bin width shown first (10)
    widths   the widths offered, widest first (10, 5, 2, 1, 0.5, 0.1, 0.05)
    zoomTo   the range of the zoom button ([0, 2])
    zoom, density, sample   on at the opening (all off)
    unit     "°C"
    instruction, syncId

  The x range comes from the data: from the first to the last value, widened
  to whole multiples of the widest bin (−30 to 40 °C), so every width starts
  on the same edge. A value on an edge belongs to the bin on its right. Bins
  no wider than the file's step (0.1) are centred on the values, so at 0.05
  every other bin is empty. Positions are whole numbers of half the narrowest
  width, so no edge is a rounded decimal.

  Switches: "counts" (y: days per bin) or "density" (count ÷ days ÷ width, per
  °C); "all days" or the sample, whose bars carry ± the square root of their
  count (not shown for all days: this slide comes before the error bar);
  the whole range or the zoom. A press on a bar picks it for the readout;
  until then the readout names the fullest bin shown. With 14 bins or fewer
  each bar carries its count.

  The readout counts the bins from the first one with a day to the last one
  (of those shown) and names that range under the count; the empty bins
  beyond the two ends, which only the axis has, are not counted. On the
  whole range 1400 widths of 0.05 share the plot (about 0.36 px each on the
  980 px slide) and the bars merge into one shape: the comb shows after
  "0 to 2 °C", so the instruction line ends on that press.

  Numbers checked (data2027/p07_hist.json; p7.json)
    all 42 439 days · 10 °C: 7 bins (−30 to 40 °C), 13 574 at 0–10 (11 927 at 10–20, 9470 at 20–30)
      5 °C: 14 bins, 8329 at 0–5, 5138 at 10–15, 6789 at 15–20 · 2 °C: 32 bins (−28 to 36 °C)
      1 °C: 63 bins (−27 to 36 °C), 62 with days, 1 empty; 2016 at 1–2, 1490 at 20–21;
        density at 1–2: 0.0475 per °C · 0.5 °C: 125 bins, 122 with days
      0.1 °C: 625 bins (−27 to 35.4 °C), 566 with days, 59 empty
      0.05 °C: 1249 bins, 566 with days, 683 empty (p7.json bins005_all);
        on 0 to 2 °C: 41 bins, 20 empty
    the sample of 1500 · 10 °C: 6 bins with days, 480 ± 21.9 at 0–10, 441 ± 21.0, 334 ± 18.3
      5 °C: 11, 288 ± 17.0 at 0–5 · 1 °C: 52 of 54 (−20 to 34 °C), 69 ± 8.3 at 1–2
      0.5 °C: 97 of 107, 38 ± 6.2 at 0.5–1.0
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
  bin: { type: Number, default: 10 },
  widths: { type: Array, default: () => [10, 5, 2, 1, 0.5, 0.1, 0.05] },
  zoomTo: { type: Array, default: () => [0, 2] },
  zoom: { type: Boolean, default: false },
  density: { type: Boolean, default: false },
  sample: { type: Boolean, default: false },
  unit: { type: String, default: '°C' },
  instruction: { type: String, default: 'Press 5, 1, 0.05, then 0 to 2 °C. Tap a bar for its count.' },
  syncId: { type: String, default: '' },
})

const STEP = 0.1                                  // the file counts by tenths
const LABELS_UP_TO = 14                           // bars that still carry their count
const data = useData(() => props.src)
const ready = computed(() => Array.isArray(data.value?.counts))
const state = useDemoSync(`BinWidthExplorer${props.syncId}`, {
  w: props.widths.includes(props.bin) ? props.bin : props.widths[0],
  zoom: props.zoom,
  density: props.density,
  sample: props.sample,
  pick: null,
})

// ---- positions as whole numbers: U units per degree, half the narrowest width is one unit ----
const U = Math.round(2 / Math.min(...props.widths))
const T = Math.round(U * STEP)                    // units per tenth
const wide = Math.max(...props.widths)
function deg(e) {
  const nd = e % U === 0 ? 0 : (e * 10) % U === 0 ? 1 : (e * 100) % U === 0 ? 2 : 3
  return fmt(e / U, { digits: nd })
}
const hasSample = computed(() => Array.isArray(data.value?.sample?.counts))
const sampled = computed(() => state.sample && hasSample.value)
const source = computed(() => (sampled.value ? data.value.sample : data.value))
const range = computed(() => {
  const d = data.value
  const first = d.k0 * STEP
  const last = (d.k0 + d.counts.length - 1) * STEP
  return [Math.floor(first / wide + 1e-9) * wide * U, Math.ceil(last / wide - 1e-9) * wide * U]
})
const width = computed(() => (props.widths.includes(state.w) ? state.w : props.widths[0]))
const wU = computed(() => Math.round(width.value * U))
const centred = computed(() => width.value <= STEP + 1e-9)
const off = computed(() => (centred.value ? wU.value / 2 : 0))

const bins = computed(() => {
  const d = data.value
  const list = source.value.counts
  const [lo, hi] = range.value
  const n = Math.round((hi - lo) / wU.value) + (centred.value ? 1 : 0)
  const c = new Array(n).fill(0)
  for (let i = 0; i < list.length; i++) {
    if (!list[i]) continue
    const j = Math.floor((T * (d.k0 + i) - lo + off.value) / wU.value)
    if (j >= 0 && j < n) c[j] += list[i]
  }
  return c.map((count, j) => ({ j, a: lo - off.value + j * wU.value, b: lo - off.value + (j + 1) * wU.value, count }))
})
const view = computed(() => (state.zoom ? [props.zoomTo[0] * U - off.value, props.zoomTo[1] * U + off.value] : range.value))
const shown = computed(() => bins.value.filter((b) => b.b > view.value[0] && b.a < view.value[1]))
const fullest = computed(() => shown.value.reduce((best, b) => (b.count > best.count ? b : best), shown.value[0]))
const picked = computed(() => (state.pick == null ? null : shown.value.find((b) => state.pick >= b.a && state.pick < b.b) ?? null))
const focus = computed(() => picked.value ?? fullest.value)
// the bins counted: from the first one with a day to the last one, of those shown
const counted = computed(() => {
  const v = shown.value
  const first = v.findIndex((b) => b.count > 0)
  if (first < 0) return []
  let last = v.length - 1
  while (v[last].count === 0) last--
  return v.slice(first, last + 1)
})
const withDays = computed(() => counted.value.filter((b) => b.count > 0).length)
// ... and their range: bin edges, or the first and last value where the bins are centred on the values
const countedRange = computed(() => {
  const v = counted.value
  if (!v.length) return ''
  return `${deg(v[0].a + off.value)} to ${deg(v[v.length - 1].b - off.value)} ${props.unit}`
})
const mean = computed(() => {
  const d = data.value
  let s = 0
  let m = 0
  source.value.counts.forEach((c, i) => { s += c * (d.k0 + i); m += c })
  return (s / m) * STEP
})

// ---- what a bar's height is ----
const scale = computed(() => (state.density ? 1 / (source.value.days * width.value) : 1))
const height = (b) => b.count * scale.value
const root = (b) => Math.sqrt(b.count) * scale.value

const box = usePlotBox()
const ax = useAxis(() => {
  if (!ready.value) return { x: { min: 0, max: 1 }, y: { min: 0, max: 1 } }
  const [v0, v1] = view.value
  let top = 0
  for (const b of shown.value) top = Math.max(top, height(b) + (sampled.value ? root(b) : 0))
  top = Math.max(top, scale.value) * (shown.value.length <= LABELS_UP_TO && !state.density ? 1.08 : 1.02)
  const step = niceStep(top, 5)
  const lead = Math.round(step / 10 ** Math.floor(Math.log10(step) + 1e-9))
  const xs = state.zoom ? niceStep((v1 - v0) / U, 4) : wide
  return {
    x: { min: v0 / U, max: v1 / U, step: xs, minor: state.zoom ? 5 : 2, label: `daily maximum (${props.unit})` },
    y: {
      min: 0,
      max: Math.ceil(top / (step / 2) - 1e-9) * (step / 2),
      step,
      minor: lead === 2 ? 4 : 5,
      format: (v) => (state.density ? fmt(v, { digits: Math.max(0, -Math.floor(Math.log10(step) + 1e-9)) }) : fmt(v)),
      label: state.density ? `density (per ${props.unit})` : 'days per bin',
    },
    margin: { l: 70 },
  }
}, box)

const px = (e) => ax.value.x(e / U)
const stepPath = computed(() => {
  const A = ax.value
  const v = shown.value
  if (!v.length) return ''
  const y0 = A.y(0).toFixed(1)
  let d = `M${px(v[0].a).toFixed(2)} ${y0}`
  for (const b of v) d += `V${A.y(height(b)).toFixed(2)}H${px(b.b).toFixed(2)}`
  return `${d}V${y0}`
})
const focusRect = computed(() => {
  const A = ax.value
  const b = focus.value
  const x = px(b.a)
  return { x, w: px(b.b) - x, y: A.y(height(b)), h: A.y(0) - A.y(height(b)) }
})
const errorBars = computed(() => {
  if (!sampled.value) return []
  const A = ax.value
  const cap = Math.min(3.5, (px(wU.value) - px(0)) * 0.3)
  return shown.value.filter((b) => b.count > 0).map((b) => ({
    j: b.j,
    x: (px(b.a) + px(b.b)) / 2,
    lo: A.y(Math.max(0, height(b) - root(b))),
    hi: A.y(height(b) + root(b)),
    cap: cap >= 1.5 ? cap : 0,
  }))
})
const barLabels = computed(() => {
  if (state.density || shown.value.length > LABELS_UP_TO) return []
  const A = ax.value
  return shown.value.filter((b) => b.count > 0).map((b) => ({
    j: b.j,
    x: (px(b.a) + px(b.b)) / 2,
    y: A.y(height(b) + (sampled.value ? root(b) : 0)) - 6,
    text: fmt(b.count),
  }))
})
const meanLine = computed(() => {
  const A = ax.value
  const x = A.x(mean.value)
  if (x <= A.box.l || x >= A.box.r) return null
  return { x, text: `mean ${fmt(mean.value, { digits: 2 })} ${props.unit}` }
})

// ---- controls ----
const widthButtons = computed(() => props.widths.map((w) => ({ id: `w${w}`, label: fmt(w) })))
const zoomButtons = computed(() => [
  { id: 'full', label: `${deg(range.value[0])} to ${deg(range.value[1])} ${props.unit}` },
  { id: 'zoom', label: `${fmt(props.zoomTo[0])} to ${fmt(props.zoomTo[1])} ${props.unit}` },
])
const sampleButtons = computed(() => [
  { id: 'all', label: 'all days' },
  { id: 'sample', label: `a sample of ${fmt(data.value.sample?.days ?? 0)}`, disabled: !hasSample.value },
])
function press(id) {
  if (id === 'counts' || id === 'density') state.density = id === 'density'
  else if (id === 'all' || id === 'sample') state.sample = id === 'sample'
  else if (id === 'full' || id === 'zoom') state.zoom = id === 'zoom'
  else state.w = props.widths.find((w) => `w${w}` === id) ?? state.w
}
function pick(p) {
  const A = ax.value
  if (p.x < A.box.l || p.x > A.box.r || p.y < A.box.t || p.y > A.box.b) return
  state.pick = Math.round(A.xInv(p.x) * U * 100) / 100
}

const readout = computed(() => {
  if (!ready.value) return []
  const b = focus.value
  const rows = [
    { label: 'bins', value: fmt(counted.value.length), note: countedRange.value },
    { label: 'with days', value: fmt(withDays.value), note: withDays.value < counted.value.length ? `${fmt(counted.value.length - withDays.value)} empty` : 'none empty' },
    { label: picked.value ? 'bin' : 'fullest bin', value: `${deg(b.a)} to ${deg(b.b)}`, unit: props.unit },
    { label: 'days in it', value: sampled.value ? `${fmt(b.count)} ± ${fmt(Math.sqrt(b.count), { digits: 1 })}` : fmt(b.count), tone: 'accent' },
  ]
  if (state.density) rows.push({ label: 'its density', value: fmt(height(b), { sig: 3 }), unit: `per ${props.unit}`, tone: 'accent' })
  return rows
})
const label = computed(() => (ready.value ? `histogram of ${fmt(source.value.days)} days in bins of ${fmt(width.value)} ${props.unit}: ${fmt(counted.value.length)} bins, the fullest ${deg(fullest.value.a)} to ${deg(fullest.value.b)} ${props.unit} with ${fmt(fullest.value.count)} days` : ''))
</script>

<template>
  <DemoFrame class="bwx7" :class="{ 'bwx7-sample': sampled }" :ready="ready" side="16.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" interactive :label="label" @press="pick">
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <path class="bwx7-fill" :d="stepPath" />
            <rect class="bwx7-focus" :x="focusRect.x" :y="focusRect.y" :width="focusRect.w" :height="focusRect.h" />
            <path class="bwx7-step" :d="stepPath" />
            <g v-for="e in errorBars" :key="e.j" class="bwx7-err">
              <line :x1="e.x" :x2="e.x" :y1="e.lo" :y2="e.hi" />
              <template v-if="e.cap">
                <line :x1="e.x - e.cap" :x2="e.x + e.cap" :y1="e.lo" :y2="e.lo" />
                <line :x1="e.x - e.cap" :x2="e.x + e.cap" :y1="e.hi" :y2="e.hi" />
              </template>
            </g>
            <line v-if="meanLine" class="dm-ref" :x1="meanLine.x" :x2="meanLine.x" :y1="ax.box.t" :y2="ax.box.b" />
          </g>
          <DemoAxes :axis="ax" :clip="id" />
          <text v-for="t in barLabels" :key="t.j" class="dm-text dm-halo" :x="t.x" :y="t.y" text-anchor="middle">{{ t.text }}</text>
          <text v-if="meanLine" class="dm-text-dim dm-halo" :x="meanLine.x + 6" :y="ax.box.t + 17">{{ meanLine.text }}</text>
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :label="`bin width, ${unit}`" :buttons="widthButtons" :active="`w${width}`" @press="press" />
      <DemoButtons :buttons="[{ id: 'counts', label: 'counts' }, { id: 'density', label: 'density' }]" :active="state.density ? 'density' : 'counts'" @press="press" />
      <DemoButtons :buttons="sampleButtons" :active="sampled ? 'sample' : 'all'" @press="press" />
      <DemoButtons :buttons="zoomButtons" :active="state.zoom ? 'zoom' : 'full'" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
/* the whole record in the first series colour; the sample in the text colour, as the static figures draw a sample */
.bwx7-fill { fill: var(--demo-c1); fill-opacity: 0.28; stroke: none; }
.bwx7-step { fill: none; stroke: var(--demo-c1); stroke-width: 1.4; stroke-linejoin: miter; }
.bwx7-focus { fill: var(--demo-c1); fill-opacity: 0.45; stroke: none; }
.bwx7-sample .bwx7-fill { fill: var(--fg); fill-opacity: 0.14; }
.bwx7-sample .bwx7-step { stroke: var(--fg); stroke-width: 1.2; }
.bwx7-sample .bwx7-focus { fill: var(--fg); fill-opacity: 0.3; }
.bwx7-err line { stroke: var(--fg); stroke-width: 1.2; }
</style>
