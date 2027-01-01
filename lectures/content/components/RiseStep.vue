<!--
  RiseStep — a step of n years on a record of yearly means: a run from the
  start year's mean and a riser to the mean n years later. Moving the step
  shows that the rise over n years is not one number; widening it shows that
  a rise grows with the width.

    <RiseStep src="p4_co2" :from="1959" :years="10" unit="ppm"
              y-label="yearly mean CO₂ (ppm)" class="fig-fill mt-sm" />

  Props
    src      the data file
    series   the key in it that holds { "<year>": mean } ("yearly")
    from     the start year shown first (default: the first year of the table)
    years    the width shown first (10)
    unit     "ppm"
    digits   decimals of the means and of the rise (2)
    yLabel   the y axis ("yearly mean (<unit>)")
    presets  start years as buttons (default: `from` and the last start year
             that the opening width allows)
    syncId   a suffix for a second copy on one slide

  Draws the yearly means as points, the step in --demo-c1 with its two labels
  ("10 years", "+8.64 ppm"; one label, "+0.93 ppm in 1 year", when the run is
  narrower than its label), and the opening step as a thin line in --dim once
  the step has moved. Sliders "from" and "years"; a drag in the plot moves the
  start year. The start year is held at the last year minus the width, so the
  maximum of "from" follows "years"; narrowing the step again gives the start
  year back.

  The rise is the difference of the two means as the file prints them (two
  decimals), so each line checks by hand: 324.62 − 315.98 = 8.64.

  Numbers checked (data2027/p4_co2.json, key "yearly"; p4.json co2.rise10_*,
  co2.rise_*):
    from 1959, 10 years: 315.98, 324.62, +8.64 (the smallest of the 57 starts)
    from 1987: 349.31, 363.88, +14.57      from 2015: 401.01, 427.35, +26.34 (the largest)
    from 1959: 1 year +0.93, 20 years 336.84, +20.86, 66 years 427.35, +111.37
    the checker's states: years 1 with from at 2015: 404.41, +3.40;
      years 34: from held at 1991 (355.70), +71.65; years 66: from 1959, +111.37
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
import { useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  series: { type: String, default: 'yearly' },
  from: { type: Number, default: null },
  years: { type: Number, default: 10 },
  unit: { type: String, default: 'ppm' },
  digits: { type: Number, default: 2 },
  yLabel: { type: String, default: '' },
  presets: { type: Array, default: null },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const table = computed(() => data.value?.[props.series] ?? null)
const pts = computed(() => (table.value
  ? Object.keys(table.value).map(Number).sort((a, b) => a - b).map((year) => ({ year, v: table.value[year] }))
  : []))
const ready = computed(() => pts.value.length > 2)
const first = computed(() => pts.value[0].year)
const last = computed(() => pts.value[pts.value.length - 1].year)
const at = (year) => table.value[year]

const state = useDemoSync(`RiseStep${props.syncId}`, { from: props.from, years: props.years })
const span = computed(() => last.value - first.value)
const years = computed({
  get: () => Math.max(1, Math.min(span.value, state.years)),
  set: (v) => { state.years = Math.max(1, Math.min(span.value, Math.round(v))) },
})
const maxFrom = computed(() => last.value - years.value)
const from = computed({
  get: () => Math.max(first.value, Math.min(maxFrom.value, state.from ?? first.value)),
  set: (v) => { state.from = Math.max(first.value, Math.min(maxFrom.value, Math.round(v))) },
})
const to = computed(() => from.value + years.value)
const a = computed(() => at(from.value))
const b = computed(() => at(to.value))
const rise = computed(() => b.value - a.value)

// the opening step, kept as a thin reference once the step has moved
const open = computed(() => {
  const n = Math.max(1, Math.min(span.value, props.years))
  const f = Math.max(first.value, Math.min(last.value - n, props.from ?? first.value))
  return { from: f, to: f + n }
})
const moved = computed(() => open.value.from !== from.value || open.value.to !== to.value)

const box = usePlotBox()
const ax = useAxis(() => {
  const vs = pts.value.map((p) => p.v)
  return {
    x: { min: Math.floor((first.value - 1) / 5) * 5, max: Math.ceil((last.value + 1) / 5) * 5, step: 10, minor: 2, format: (v) => String(v), label: 'year' },
    // 15 under the lowest mean and 15 above the highest: the run's label sits under the step, clear of the
    // axis marks, and the rise's label over the step's top when there is no room beside it
    y: { min: Math.floor((Math.min(...vs) - 15) / 5) * 5, max: Math.ceil((Math.max(...vs) + 15) / 5) * 5, step: 20, minor: 4, label: props.yLabel || `yearly mean (${props.unit})` },
    margin: { r: 22 },
  }
}, box)

const stepPath = (f, t) => { const A = ax.value; return `M${A.x(f)} ${A.y(at(f))}H${A.x(t)}V${A.y(at(t))}` }
const runText = computed(() => `${fmt(years.value)} ${years.value === 1 ? 'year' : 'years'}`)
const riseText = computed(() => fmt(rise.value, { digits: props.digits, sign: true, unit: props.unit }))
const WIDE = 7.2                                   // px a character of a label takes, for keeping it in the frame
const labels = computed(() => {
  const A = ax.value
  const x0 = A.x(from.value)
  const x1 = A.x(to.value)
  const yA = A.y(a.value)
  const yB = A.y(b.value)
  const runW = runText.value.length * WIDE
  // A run narrower than its label has no room under it: one label then, "+0.93 ppm in 1 year".
  const narrow = x1 - x0 < runW
  const riseLabel = narrow ? `${riseText.value} in ${runText.value}` : riseText.value
  const riseW = riseLabel.length * WIDE
  const runX = Math.max(A.box.l + runW / 2 + 6, Math.min(A.box.r - runW / 2 - 6, (x0 + x1) / 2))
  // Beside the riser and under its top, where the later points (all higher) do not reach;
  // with no room there, over the step's top and to the left, where the earlier points are lower.
  const right = x1 + 9 + riseW <= A.box.r - 4
  return {
    run: narrow ? null : { x: runX, y: yA + 17 },
    rise: right
      ? { x: x1 + 9, y: Math.max((yA + yB) / 2 + 5, yB + 15), anchor: 'start', text: riseLabel }
      : { x: Math.max(A.box.l + riseW + 6, x1 - 9), y: yB - 10, anchor: 'end', text: riseLabel },
  }
})

const readout = computed(() => [
  { label: String(from.value), value: fmt(a.value, { digits: props.digits }), unit: props.unit },
  { label: String(to.value), value: fmt(b.value, { digits: props.digits }), unit: props.unit },
  { label: 'rise', value: fmt(rise.value, { digits: props.digits, sign: true }), unit: props.unit, tone: 'accent' },
  { label: 'years', value: fmt(years.value) },
])
const presetYears = computed(() => props.presets ?? [...new Set([open.value.from, last.value - (open.value.to - open.value.from)])])
const buttons = computed(() => presetYears.value.map((y) => ({ id: y, label: String(y) })))
function drag(p) { from.value = ax.value.xInv(p.x) }
</script>

<template>
  <DemoFrame class="rst" :ready="ready" instruction="Slide the step along the record; then widen it.">
    <template #plot>
      <DemoPlot
        v-slot="{ id }"
        :box="box"
        interactive
        :label="ready ? `the yearly means ${first} to ${last}; from ${from} to ${to} the rise is ${riseText}` : ''"
        @press="drag"
        @drag="drag"
      >
        <g v-if="ax.ready" :clip-path="`url(#${id})`">
          <path v-if="moved" class="dm-ref-solid" :d="stepPath(open.from, open.to)" />
          <circle v-for="p in pts" :key="p.year" class="dm-point" :cx="ax.x(p.year)" :cy="ax.y(p.v)" r="3" />
          <path class="rst-step" :d="stepPath(from, to)" />
          <circle class="dm-dot" :cx="ax.x(from)" :cy="ax.y(a)" r="5" />
          <circle class="dm-dot" :cx="ax.x(to)" :cy="ax.y(b)" r="5" />
          <text v-if="labels.run" class="dm-text-accent dm-halo" :x="labels.run.x" :y="labels.run.y" text-anchor="middle">{{ runText }}</text>
          <text class="dm-text-accent dm-halo" :x="labels.rise.x" :y="labels.rise.y" :text-anchor="labels.rise.anchor">{{ labels.rise.text }}</text>
        </g>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="from" label="from" :min="first" :max="maxFrom" :step="1" :text="String(from)" :disabled="maxFrom <= first" />
      <DemoSlider v-model="years" label="years" :min="1" :max="span" :step="1" />
      <DemoButtons :buttons="buttons" :active="from" reset @press="(y) => (from = y)" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.rst-step { fill: none; stroke: var(--demo-c1); stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
</style>
