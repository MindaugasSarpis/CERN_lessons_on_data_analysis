<!--
  MonthHistograms (2027) — the histogram of one month's values over the
  outline of all values ÷ 12, on one fixed scale: the two peaks of the whole
  record are the cold months and the warm ones.

    <MonthHistograms src="p07_month_hist" class="fig-fill mt-sm" />

  Props
    src       the data file: edges [first, last] of the bins, counts (12 lists,
              one bin per whole unit), means and days (12 each)
    month     the month shown first, 1 = January (1)
    interval  seconds on each month while it plays (1.2)
    unit      "°C"
    instruction, syncId

  Controls: the month on a slider; "play" steps through the months from the
  one shown (from January when it shows December) and stops at December;
  "reset". The window where "play" was pressed keeps the clock; the others
  follow its state. With "reduce motion" set, play goes to December at once.

  Readout: the month, its mean, its days, its fullest bin.

  Numbers checked (data2027/p07_month_hist.json; p7.json monthly_means, monthly_days)
    January: mean −2.8 °C, 3560 days, fullest 0 to 1 °C with 392
    July: mean 22.9 °C, 3643 days, fullest 21 to 22 °C with 352
    December: mean −0.7 °C, 3426 days, fullest 1 to 2 °C with 426 (the tallest bar of any month)
    all days ÷ 12 at 1 to 2 °C: 2016 ÷ 12 = 168
-->
<script setup>
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import { useIsSlideActive } from '@slidev/client'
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
  month: { type: Number, default: 1 },
  interval: { type: Number, default: 1.2 },
  unit: { type: String, default: '°C' },
  instruction: { type: String, default: 'Press play, or slide the month.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => Array.isArray(data.value?.counts))
const state = useDemoSync(`MonthHistograms${props.syncId}`, { month: Math.min(12, Math.max(1, Math.round(props.month))), playing: false })
const monthName = new Intl.DateTimeFormat('en-GB', { month: 'long', timeZone: 'UTC' })
const nameOf = (m) => monthName.format(new Date(Date.UTC(2001, m - 1, 1)))
const m = computed({
  get: () => Math.min(12, Math.max(1, Math.round(state.month))),
  set: (v) => { stop(); state.month = v },
})

const first = computed(() => data.value.edges[0])
const counts = computed(() => data.value.counts[m.value - 1])
const share = computed(() => {                       // all days ÷ 12
  const all = data.value.counts
  return all[0].map((_, k) => all.reduce((s, row) => s + row[k], 0) / all.length)
})
const fullest = computed(() => {
  let k = 0
  counts.value.forEach((c, i) => { if (c > counts.value[k]) k = i })
  return { a: first.value + k, b: first.value + k + 1, count: counts.value[k] }
})

const box = usePlotBox()
const ax = useAxis(() => {
  if (!ready.value) return { x: { min: 0, max: 1 }, y: { min: 0, max: 1 } }
  let top = 0
  for (const row of data.value.counts) for (const c of row) if (c > top) top = c
  const step = niceStep(top * 1.04, 5)
  return {
    x: { min: data.value.edges[0], max: data.value.edges[1], step: 10, minor: 2, label: `daily maximum (${props.unit})` },
    y: { min: 0, max: Math.ceil((top * 1.04) / (step / 2)) * (step / 2), step, minor: 2, label: `days per 1 ${props.unit}` },
  }
}, box)
function steps(values, closed) {
  const A = ax.value
  const y0 = A.y(0).toFixed(1)
  let d = `M${A.x(first.value).toFixed(1)} ${closed ? y0 : A.y(values[0]).toFixed(1)}`
  values.forEach((v, k) => { d += `V${A.y(v).toFixed(1)}H${A.x(first.value + k + 1).toFixed(1)}` })
  return closed ? `${d}V${y0}` : d
}
const monthPath = computed(() => steps(counts.value, true))
const sharePath = computed(() => steps(share.value, false))
const meanX = computed(() => ax.value.x(data.value.means[m.value - 1]))

// ---- play: the window that pressed it keeps the clock ----
const active = useIsSlideActive()
let timer = 0
const driving = ref(false)
function stop() {
  if (timer) clearTimeout(timer)
  timer = 0
  if (driving.value) { driving.value = false; state.playing = false }
}
function tick() {
  timer = 0
  if (!driving.value) return
  if (m.value >= 12) { stop(); return }
  state.month = m.value + 1
  if (state.month >= 12) { stop(); return }
  timer = setTimeout(tick, props.interval * 1000)
}
function play() {
  if (state.playing) { stop(); state.playing = false; return }
  if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { state.month = 12; return }
  if (m.value >= 12) state.month = 1
  driving.value = true
  state.playing = true
  timer = setTimeout(tick, props.interval * 1000)
}
watch(() => state.playing, (p) => { if (!p && driving.value) stop() })
watch(active, (a) => { if (!a) stop() })
onBeforeUnmount(stop)
function reset() { stop(); state.$reset() }

const readout = computed(() => {
  if (!ready.value) return []
  const d = data.value
  return [
    { label: 'month', value: nameOf(m.value), tone: 'accent' },
    { label: 'its mean', value: fmt(d.means[m.value - 1], { digits: 1 }), unit: props.unit },
    { label: 'its days', value: fmt(d.days[m.value - 1]) },
    { label: 'fullest bin', value: `${fmt(fullest.value.a)} to ${fmt(fullest.value.b)}`, unit: props.unit },
    { label: 'days in it', value: fmt(fullest.value.count) },
  ]
})
const label = computed(() => (ready.value ? `the daily maxima of ${nameOf(m.value)} in bins of 1 ${props.unit}, over the outline of all days divided by 12; mean ${fmt(data.value.means[m.value - 1], { digits: 1 })} ${props.unit}` : ''))
</script>

<template>
  <DemoFrame class="mh7" :ready="ready" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <path class="mh7-fill" :d="monthPath" />
            <path class="mh7-step" :d="monthPath" />
            <path class="mh7-all" :d="sharePath" />
            <line class="dm-ref" :x1="meanX" :x2="meanX" :y1="ax.box.t" :y2="ax.box.b" />
          </g>
          <DemoAxes :axis="ax" :clip="id" />
          <path class="mh7-step" :d="`M${ax.box.l + 12} ${ax.box.t + 17}h26`" />
          <text class="dm-text" :x="ax.box.l + 46" :y="ax.box.t + 22">{{ nameOf(m) }}</text>
          <path class="mh7-all" :d="`M${ax.box.l + 12} ${ax.box.t + 36}h26`" />
          <text class="dm-text" :x="ax.box.l + 46" :y="ax.box.t + 41">all days ÷ 12</text>
          <path class="dm-ref" :d="`M${ax.box.l + 12} ${ax.box.t + 55}h26`" />
          <text class="dm-text" :x="ax.box.l + 46" :y="ax.box.t + 60">mean {{ fmt(data.means[m - 1], { digits: 1 }) }} {{ unit }}</text>
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="m" label="month" :min="1" :max="12" :step="1" :text="ready ? nameOf(m) : ''" />
      <DemoButtons :buttons="[{ id: 'play', label: state.playing ? 'pause' : 'play' }]" :active="state.playing ? 'play' : null" reset @press="play" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.mh7-fill { fill: var(--demo-c1); fill-opacity: 0.28; stroke: none; }
.mh7-step { fill: none; stroke: var(--demo-c1); stroke-width: 1.5; stroke-linejoin: miter; }
.mh7-all { fill: none; stroke: var(--dim); stroke-width: 1.3; stroke-linejoin: miter; }
</style>
