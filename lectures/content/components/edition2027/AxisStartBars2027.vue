<!--
  AxisStartBars (2027) — a few bars and the start of their value axis, in
  three steps with the room: the bars alone (a show of hands on how many
  times one is the other), then the numbers, then the axis dragged to zero.

    <AxisStartBars src="p07_warm_days" :start="88" :max="88" :top="100" :stage="$clicks + 1"
                   question="How many times more warm days had 2006 than 2008?"
                   ylabel="days of 20 °C or more" source="NOAA NCEI, GHCN-Daily, Vilnius" class="fig-fill mt-sm" />

  Props
    src      the data file: labels and values, one bar each
    start    where the axis starts at the opening
    max      the highest start on the slider (below the smallest value)
    top      the top of the axis
    stage    1: no numbers on the axis or the bars, the slider locked;
             2: the numbers shown, the slider locked; 3: the slider free
             (bind it to the slide's clicks: `:stage="$clicks + 1"`)
    compare  the labels of the two bars compared (default: the largest value
             and the smallest)
    question the foot line of stage 1: what the room votes on, about the
             quantities and in their words, at most 60 characters (default:
             "How many times the value of <b> is that of <a>?"). It asks for
             the values, not for the lengths of the bars: an answer read off
             the lengths is the misreading the vote is there to show
    ylabel   the value axis
    source   the line under the plot
    instruction, syncId

  A bar is as long as value − start. The readout (from stage 2) gives the
  ratio of the two bars and the ratio of their values; the first is in the
  warning colour while the axis does not start at zero and in the pass colour
  at zero, where the two ratios are the same number.

  Numbers checked (data2027/p07_warm_days.json: 2005–2009: 96, 97, 96, 90, 93;
  p7.json days_20_2003_2009, slide54_bars_at_88)
    start 88: bars of 2006 and 2008: 9 and 2 units, 9 ÷ 2 = 4.5 times; values 97 ÷ 90 = 1.08 times
    start 60: 37 ÷ 30 = 1.23 · start 0: 97 ÷ 90 = 1.08, the same as the values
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
import { useAxis, usePlotBox, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  start: { type: Number, default: 0 },
  max: { type: Number, default: 0 },
  top: { type: Number, default: null },
  stage: { type: Number, default: 3 },
  compare: { type: Array, default: null },
  question: { type: String, default: '' },
  ylabel: { type: String, default: '' },
  source: { type: String, default: '' },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => Array.isArray(data.value?.values) && data.value.values.length > 1)
const values = computed(() => data.value.values)
const labels = computed(() => data.value.labels.map(String))
const clampStart = (v) => Math.min(props.max, Math.max(0, Math.round(v)))
const state = useDemoSync(`AxisStartBars${props.syncId}`, { axis: clampStart(props.start) })
const axis = computed({
  get: () => clampStart(state.axis),
  set: (v) => { if (props.stage >= 3) state.axis = clampStart(v) },
})
const numbers = computed(() => props.stage >= 2)
const top = computed(() => props.top ?? Math.ceil(Math.max(...values.value) / 10) * 10)

// the two bars compared: the longest and the shortest, unless the slide names them
const pair = computed(() => {
  const at = (name) => labels.value.indexOf(String(name))
  let a = props.compare ? at(props.compare[0]) : -1
  let b = props.compare ? at(props.compare[1]) : -1
  if (a < 0 || b < 0) {
    a = values.value.indexOf(Math.max(...values.value))
    b = values.value.indexOf(Math.min(...values.value))
  }
  return { a, b }
})
const ratio = computed(() => {
  const va = values.value[pair.value.a]
  const vb = values.value[pair.value.b]
  return { va, vb, la: va - axis.value, lb: vb - axis.value, bars: (va - axis.value) / (vb - axis.value), vals: va / vb }
})
const times = (x) => `${fmt(x, { digits: 2, trim: 1 })} times`

const box = usePlotBox()
const ax = useAxis(() => {
  const n = ready.value ? values.value.length : 1
  const lo = axis.value
  const hi = ready.value ? top.value : 1
  const step = niceStep(hi - lo, 6)
  const ticks = [lo]
  for (let v = Math.ceil(lo / step + 1e-9) * step; v <= hi + 1e-9; v += step) if (v - lo >= step / 2) ticks.push(Number(v.toPrecision(12)))
  const names = new Map(ready.value ? labels.value.map((t, i) => [i + 0.5, t]) : [])
  return {
    x: { min: 0, max: n, ticks: [...names.keys()], format: (v) => names.get(v) ?? '', label: false },
    y: { min: lo, max: hi, ticks, format: (v) => (numbers.value ? fmt(v) : ''), label: props.ylabel || data.value?.label || '' },
    margin: { b: props.source ? 48 : 28, t: 14 },
  }
}, box)
const bars = computed(() => {
  const A = ax.value
  const slot = A.x(1) - A.x(0)
  const w = Math.min(slot * 0.56, 90)
  return values.value.map((v, i) => {
    const cx = A.x(i + 0.5)
    const y = A.y(v)
    return { i, cx, x: cx - w / 2, w, y, h: Math.max(0, A.y(axis.value) - y), ly: y - 18 < A.box.t + 3 ? y + 18 : y - 8, value: fmt(v), on: i === pair.value.a || i === pair.value.b }
  })
})
const stops = computed(() => {
  const out = []
  for (let v = 0; v < props.max; v += 20) if (props.max - v >= 8) out.push(v)
  out.push(props.max)
  return out
})
const footLine = computed(() => {
  if (props.instruction) return props.instruction
  if (!ready.value) return ''
  const a = labels.value[pair.value.a]
  const b = labels.value[pair.value.b]
  if (props.stage <= 1) return props.question || `How many times the value of ${b} is that of ${a}?`
  if (props.stage === 2) return 'The axis and the bars now carry their numbers.'
  return `Drag the start of the axis from ${fmt(props.max)} down to 0.`
})
const readout = computed(() => {
  if (!ready.value || !numbers.value) return []
  const a = labels.value[pair.value.a]
  const b = labels.value[pair.value.b]
  const r = ratio.value
  return [
    { label: `bars, ${a} ÷ ${b}`, value: times(r.bars), tone: axis.value > 0 ? 'warn' : 'ok', note: `${fmt(r.la)} ÷ ${fmt(r.lb)} units of length` },
    { label: `values, ${a} ÷ ${b}`, value: times(r.vals), note: `${fmt(r.va)} ÷ ${fmt(r.vb)}` },
  ]
})
const label = computed(() => (ready.value ? `bars of ${labels.value.join(', ')} on a value axis from ${fmt(axis.value)} to ${fmt(top.value)}` : ''))
</script>

<template>
  <DemoFrame class="asb7" :ready="ready" :instruction="footLine">
    <template #plot>
      <DemoPlot :box="box" :label="label">
        <template v-if="ax.ready">
          <rect v-for="b in bars" :key="b.i" class="asb7-bar" :class="{ on: b.on }" :x="b.x" :y="b.y" :width="b.w" :height="b.h" />
          <DemoAxes :axis="ax" />
          <line v-if="numbers && axis > 0" class="asb7-cut" :x1="ax.box.l" :x2="ax.box.r" :y1="ax.box.b" :y2="ax.box.b" />
          <template v-if="numbers">
            <text v-for="b in bars" :key="`v${b.i}`" class="dm-text" :x="b.cx" :y="b.ly" text-anchor="middle">{{ b.value }}</text>
          </template>
          <text v-if="source" class="dm-text-dim" :x="ax.box.l" :y="ax.h - 7">Source: {{ source }}</text>
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="axis" label="the axis starts at" :min="0" :max="max" :step="1" :stops="numbers ? stops : []" :disabled="stage < 3" :text="numbers ? '' : '\u00a0'" :warn-from="numbers ? 0 : null" />
      <DemoButtons reset @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
/* a bar as the static figures draw it: a light fill edged in its colour */
.asb7-bar { fill: color-mix(in srgb, var(--demo-c1) 40%, transparent); stroke: var(--demo-c1); stroke-width: 1.2; }
.asb7-bar.on { fill: color-mix(in srgb, var(--demo-c1) 70%, transparent); }
/* the bottom side in the warning colour while the axis does not start at zero */
.asb7-cut { stroke: var(--warn); stroke-width: 2; }
</style>
