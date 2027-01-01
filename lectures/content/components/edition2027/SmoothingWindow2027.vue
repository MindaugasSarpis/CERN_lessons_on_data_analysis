<!--
  SmoothingWindow (2027) — a record (thin line) and its running mean over a
  window chosen with a slider (thick line).

    <SmoothingWindow src="p07_daily" class="fig-fill mt-sm" />
    <SmoothingWindow src="p4_co2" unit="ppm" step="month" mode="trailing" :window="1"
                     zoom-from="2016-01" y-label="CO₂ (ppm)" class="fig-fill mt-sm" />

  Props
    src        the data file: a list of values and the date of the first one
               (`start` "2008-01-01" for days, `first` "1958-03" for months)
    series     the key of the list (default: the first list of numbers in the file)
    unit       "°C"
    step       "day" (default) or "month": what one value is
    mode       "centred" (default): the mean of the value and the same number
               of values on each side, with partial windows at the two ends;
               windows 1, 3, 5, …
               "trailing": the mean of the value and the window − 1 values
               before it, full windows only, so the thick line starts at
               value number `window`; windows 1, 2, 3, …
    window     shown first (21 centred, 1 trailing)
    maxWindow  the slider's end (61 centred, 24 trailing)
    stops      the windows printed under the slider
    zoomFrom   "YYYY-MM": adds the buttons "whole record" and "<year>–<last year>"
    digits     decimals of the readout (default: those of the values)
    yLabel     the y axis (default "temperature (°C)"; with another unit "mean (<unit>)")
    instruction, syncId

  Readout: the window; the lowest and the highest point of the thick line;
  in trailing mode "falls in k of m months": the steps of the thick line that
  go down. A step goes down when the value that enters the window is below
  the one that leaves it, so the count compares values of the file and no sums.
  All three cover the part of the record the plot shows: the whole record, or,
  with the zoom button pressed, the points from `zoomFrom` on and the steps
  between them.

  Numbers checked
    data2027/p07_daily.json (731 days of 2008 and 2009), centred:
      1 day −12.9 to 31.0 °C · 21 days −4.3 to 24.6 · 31 days −4.3 to 24.6 (the lowest is the
      partial window at the end of the record) · 41 days −4.0 to 23.9 · 61 days −1.9 to 23.2
    data2027/p4_co2.json (825 months), trailing; the falls equal falls_by_window of the file:
      1 month 312.42 to 432.34 ppm, falls in 306 of 824 · 6: 314.02 to 430.59, 369 of 819 ·
      12: 315.37 to 429.09, 8 of 813 · 13: 315.47 to 428.89, 118 of 812 · 24: 315.73 to 428.13, 1 of 801
    the same file from 2016-01 on (131 months, 130 steps; p4.json co2.zoom2016.*):
      1 month 401.23 to 432.34 ppm, falls in 47 of 130 · 6: 400.08 to 430.59, 54 of 130 ·
      12: 401.23 to 429.09 (the lowest is 401.225 exactly; fmt.js rounds half up), 0 of 130 ·
      24: 400.11 to 428.13, 0 of 130
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep, TICK } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  series: { type: String, default: '' },
  unit: { type: String, default: '°C' },
  step: { type: String, default: 'day' },
  mode: { type: String, default: 'centred' },
  window: { type: Number, default: null },
  maxWindow: { type: Number, default: null },
  stops: { type: Array, default: null },
  zoomFrom: { type: String, default: '' },
  digits: { type: Number, default: null },
  yLabel: { type: String, default: '' },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const trailing = props.mode === 'trailing'
const monthly = props.step === 'month'
const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']

const data = useData(() => props.src)
const isNumbers = (v) => Array.isArray(v) && v.length > 1 && v.every((x) => typeof x === 'number')
const values = computed(() => {
  const d = data.value
  if (!d) return []
  const key = props.series || Object.keys(d).find((k) => isNumbers(d[k]))
  return isNumbers(d[key]) ? d[key] : []
})
const n = computed(() => values.value.length)
const ready = computed(() => n.value > 1)
const start = computed(() => String(data.value?.start ?? data.value?.first ?? ''))
const startYear = computed(() => Number(start.value.slice(0, 4)))
const startMonth = computed(() => Number(start.value.slice(5, 7)) || 1)
const decimals = computed(() => props.digits ?? Math.min(3, Math.max(0, ...values.value.map((v) => (String(v).split('.')[1] ?? '').length))))

// ---- the window ----
const wMax = computed(() => props.maxWindow ?? (trailing ? 24 : 61))
const wStep = trailing ? 1 : 2
const legal = (w) => {
  const k = Math.round((Math.max(1, Math.min(wMax.value, w)) - 1) / wStep)
  return 1 + k * wStep
}
const state = useDemoSync(`SmoothingWindow${props.syncId}`, { window: props.window ?? (trailing ? 1 : 21), zoom: false })
const win = computed({
  get: () => legal(state.window),
  set: (v) => { state.window = legal(v) },
})
const stopList = computed(() => {
  if (props.stops) return props.stops
  const m = wMax.value
  if (trailing) return [...new Set([1, Math.round(m / 4), Math.round(m / 2), m])]
  const out = []
  for (let w = 1; w <= m; w += 10) out.push(w)
  return out
})
const unitWord = (k) => (monthly ? (k === 1 ? 'month' : 'months') : (k === 1 ? 'day' : 'days'))
const winText = computed(() => `${fmt(win.value)} ${unitWord(win.value)}`)

// ---- the running mean: { i0, v } with v[k] the mean at value number i0 + k ----
const smooth = computed(() => {
  const t = values.value
  const w = win.value
  const out = []
  if (trailing) {
    for (let i = w - 1; i < t.length; i++) {
      let s = 0
      for (let j = i - w + 1; j <= i; j++) s += t[j]
      out.push(s / w)
    }
    return { i0: w - 1, v: out }
  }
  const h = (w - 1) / 2
  for (let i = 0; i < t.length; i++) {
    const a = Math.max(0, i - h)
    const b = Math.min(t.length - 1, i + h)
    let s = 0
    for (let j = a; j <= b; j++) s += t[j]
    out.push(s / (b - a + 1))
  }
  return { i0: 0, v: out }
})

// ---- time: a month record is drawn against the year, a day record against the day number ----
const xOf = (i) => (monthly ? startYear.value + (startMonth.value - 1 + i) / 12 : i)
const zoomIndex = computed(() => {
  if (!props.zoomFrom || !monthly) return 0
  const i = (Number(props.zoomFrom.slice(0, 4)) - startYear.value) * 12 + (Number(props.zoomFrom.slice(5, 7)) || 1) - startMonth.value
  return Math.max(0, Math.min(n.value - 2, i))
})
const hasZoom = computed(() => zoomIndex.value > 0)
const lastYear = computed(() => Math.floor(xOf(n.value - 1)))
const shownFrom = computed(() => (state.zoom && hasZoom.value ? zoomIndex.value : 0))

// ---- the readout covers the part of the record the plot shows ----
const shownSmooth = computed(() => smooth.value.v.slice(Math.max(0, shownFrom.value - smooth.value.i0)))
const lowest = computed(() => Math.min(...shownSmooth.value))
const highest = computed(() => Math.max(...shownSmooth.value))
const falls = computed(() => {
  const t = values.value
  const w = win.value
  const first = Math.max(w, shownFrom.value + 1)     // the first step with both its ends on the plot
  let k = 0
  for (let i = first; i < t.length; i++) if (t[i] < t[i - w]) k += 1
  return { k, m: t.length - first }
})

const dayOf = (iso) => Math.round((Date.parse(`${iso}T00:00:00Z`) - Date.parse(`${start.value.slice(0, 10)}T00:00:00Z`)) / 86400000)
const monthStarts = computed(() => {             // a day record: the first of each month, with its name on the quarters
  if (monthly || !ready.value) return []
  const out = []
  for (let y = startYear.value; y < startYear.value + 60; y++) {
    for (let m = 1; m <= 12; m++) {
      const i = dayOf(`${y}-${String(m).padStart(2, '0')}-01`)
      if (i > n.value - 1) return out
      if (i >= 0) out.push({ i, text: m % 3 === 1 ? (m === 1 ? `Jan ${y}` : MONTHS[m - 1]) : '' })
    }
  }
  return out
})

const box = usePlotBox()
const ax = useAxis(() => {
  const t = values.value
  const i0 = shownFrom.value
  let lo = Infinity
  let hi = -Infinity
  for (let i = i0; i < t.length; i++) { if (t[i] < lo) lo = t[i]; if (t[i] > hi) hi = t[i] }
  const ys = niceStep(hi - lo, 5)
  const lead = Math.round(ys / 10 ** Math.floor(Math.log10(ys)))      // 1, 2 or 5
  const edge = lead === 5 ? ys : ys / 2                                // the axis ends on half a step (a whole one of 5)
  const y = { min: Math.floor(lo / edge) * edge, max: Math.ceil(hi / edge) * edge, step: ys, minor: lead === 2 ? 4 : 5, label: props.yLabel || (props.unit === '°C' ? 'temperature (°C)' : `mean (${props.unit})`) }
  if (!monthly) {
    const named = monthStarts.value.filter((m) => m.text)
    const names = new Map(named.map((m) => [m.i, m.text]))
    return { x: { min: 0, max: t.length - 1, ticks: named.map((m) => m.i), format: (v) => names.get(v) ?? '', label: false }, y }
  }
  const x0 = Math.floor(xOf(i0) + 1e-9)
  const x1 = Math.ceil(xOf(t.length - 1) + 1 / 12 - 1e-9)
  const xs = niceStep(x1 - x0, 6)
  return { x: { min: x0, max: x1, step: xs, minor: xs >= 10 ? 2 : xs, format: (v) => String(v), label: 'year' }, y }
}, box)
const monthTicks = computed(() => {
  const A = ax.value
  let d = ''
  for (const m of monthStarts.value) if (!m.text && m.i > 0) d += `M${A.x(m.i).toFixed(1)} ${A.box.b}v${-TICK.minor}M${A.x(m.i).toFixed(1)} ${A.box.t}v${TICK.minor}`
  return d
})
function pathOf(list, i0) {
  const A = ax.value
  let d = ''
  for (let k = 0; k < list.length; k++) d += `${k ? 'L' : 'M'}${A.x(xOf(i0 + k)).toFixed(1)} ${A.y(list[k]).toFixed(1)}`
  return d
}
const rawPath = computed(() => (ax.value.ready ? pathOf(values.value, 0) : ''))
const smoothPath = computed(() => (ax.value.ready ? pathOf(smooth.value.v, smooth.value.i0) : ''))

const readout = computed(() => {
  const d = decimals.value
  const rows = [
    { label: 'window', value: winText.value },
    { label: 'lowest', value: fmt(lowest.value, { digits: d }), unit: props.unit, tone: 'accent' },
    { label: 'highest', value: fmt(highest.value, { digits: d }), unit: props.unit, tone: 'accent' },
  ]
  if (trailing) rows.push({ wide: `falls in ${fmt(falls.value.k)} of ${fmt(falls.value.m)} ${unitWord(falls.value.m)}` })
  return rows
})
const zoomButtons = computed(() => [
  { id: 'all', label: 'whole record' },
  { id: 'zoom', label: `${props.zoomFrom.slice(0, 4)}–${lastYear.value}` },
])
const footLine = computed(() => props.instruction || `Slide the window from 1 to ${fmt(wMax.value)} ${unitWord(wMax.value)}.`)
</script>

<template>
  <DemoFrame class="smw7" :ready="ready" :instruction="footLine">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="ready ? `the record and its mean over ${winText}: ${fmt(lowest, { digits: decimals })} to ${fmt(highest, { digits: decimals })} ${unit}` : ''">
        <g v-if="ax.ready" :clip-path="`url(#${id})`">
          <path class="smw7-raw" :d="rawPath" />
          <path class="smw7-smooth" :d="smoothPath" />
        </g>
        <DemoAxes :axis="ax" :clip="id" />
        <g v-if="ax.ready">
          <path v-if="monthTicks" class="ixf-minor" :d="monthTicks" />
          <path class="smw7-raw" :d="`M${ax.box.l + 14} ${ax.box.t + 17}h26`" />
          <text class="dm-text" :x="ax.box.l + 48" :y="ax.box.t + 22">every {{ unitWord(1) }}</text>
          <path class="smw7-smooth" :d="`M${ax.box.l + 14} ${ax.box.t + 36}h26`" />
          <text class="dm-text" :x="ax.box.l + 48" :y="ax.box.t + 41">mean over {{ winText }}</text>
        </g>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="win" label="window" :min="1" :max="wMax" :step="wStep" :text="winText" :stops="stopList" />
      <DemoButtons :buttons="hasZoom ? zoomButtons : []" :active="state.zoom ? 'zoom' : 'all'" reset @press="(id) => (state.zoom = id === 'zoom')" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.smw7-raw { fill: none; stroke: var(--dim); stroke-width: 1; stroke-linejoin: round; }
.smw7-smooth { fill: none; stroke: var(--demo-c1); stroke-width: 2.6; stroke-linejoin: round; stroke-linecap: round; }
</style>
