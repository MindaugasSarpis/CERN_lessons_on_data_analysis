<!--
  TwoAnswers — one month of daily maxima as bars and the mean as a line; the
  mean moves as the reading of the file changes. One component, three views.

    <TwoAnswers src="p01_july2025" class="fig-fill mt-sm" />              steps
    <TwoAnswers src="p01_july2025" blanks class="fig-fill mt-sm" />       blanks
    <TwoAnswers src="p01_flagged_months" flags class="fig-fill mt-sm" />  flags

  Views
    steps   (default) the two choices the file does not make: divide by the
            days measured or by all the days of the month (the blank days
            then count as 0), and divide by 10 or not. The bars do not move
            when the 10 is dropped: the axis is read in tenths of °C.
    blanks  a slider gives the blank days one value, from the month's lowest
            measured maximum to its highest; the mean of all the days follows.
    flags   a month with a maximum that failed a quality check: the value
            left in, or left out. Buttons for the months of the file.

  Props
    src      the data file. steps, blanks: one month, { label, month, entries:
             [{ day, tmax, tmax_attributes }] } with tmax in tenths of °C and
             null for a blank day (p01_july2025.json). flags: { months: [the
             same per month, with id and tmin in each entry] }
             (p01_flagged_months.json)
    blanks   the view "blanks"
    flags    the view "flags"
    syncId   a suffix for a second copy on one demo slide

  Every number is computed from the entries: the sum, the counts, the means.
  A quality flag is read at the second place of tmax_attributes (",X,E").
  Drawn as the static figures of the week draw them: bars in --c1, the mean
  in --c2, a blank day as a dashed slot; --warn for a blank counted as 0 and
  for a flagged value.

  Numbers checked (data2027/p1.json vilnius.july2025.*, vilnius.july1904.*,
  vilnius.august1911.*; brief P1, 3.4):
    steps   sum 6428, 26 of 31 days: 6428 ÷ 26 ≈ 247.2, ÷ 10 ≈ 24.7 °C;
            all 31 days: 6428 ÷ 31 ≈ 207.4, ÷ 10 ≈ 20.7 °C
    blanks  17.0 °C: 6428 + 5 × 170 = 7278, ÷ 31 ÷ 10 ≈ 23.5 °C; 22.6: 7558,
            24.4 °C; 24.7: 7663, 24.7 °C; 28.2: 7838, 25.3 °C
    flags   July 1904: 7420 ÷ 31 ÷ 10 ≈ 23.9 °C, highest 168.0 °C (10 July,
            minimum 11.0 °C); left out 5740 ÷ 30 ÷ 10 ≈ 19.1 °C, highest
            32.2 °C (17 July). August 1911 (6 August blank): 8652 ÷ 30 ÷ 10
            ≈ 28.8 °C, highest 198.0 °C (27 August, minimum 15.5 °C); left
            out 6672 ÷ 29 ÷ 10 ≈ 23.0 °C, highest 29.0 °C (7, 13, 14 August)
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
import { niceStep, useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, round } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  blanks: { type: Boolean, default: false },
  flags: { type: Boolean, default: false },
  syncId: { type: String, default: '' },
})

const view = props.flags ? 'flags' : props.blanks ? 'blanks' : 'steps'
const data = useData(() => props.src)
// measured: divide by the days measured; div10: divide by 10 (steps). value: what the
// blank days are given, in °C; null is the month's lowest maximum (blanks).
// leaveOut: the flagged value left out; month: the id of the month, null the first (flags).
const state = useDemoSync(`TwoAnswers-${view}${props.syncId}`, { measured: true, div10: true, value: null, leaveOut: false, month: null })

// ---- the month and its days ----
const months = computed(() => (view === 'flags' ? data.value?.months ?? [] : data.value ? [data.value] : []))
const month = computed(() => months.value.find((m) => m.id === state.month) ?? months.value[0] ?? null)
const ready = computed(() => Array.isArray(month.value?.entries) && month.value.entries.length > 0)
const flagOf = (e) => (e.tmax == null ? '' : String(e.tmax_attributes ?? '').split(',')[1] ?? '')   // the second place
const daysOf = (m) => m.entries.map((e) => ({ day: e.day, v: e.tmax, tmin: e.tmin ?? null, blank: e.tmax == null, flag: flagOf(e), flagged: flagOf(e) !== '' }))
const days = computed(() => (ready.value ? daysOf(month.value) : []))
const N = computed(() => days.value.length)
const measured = computed(() => days.value.filter((d) => !d.blank))
const blankDays = computed(() => days.value.filter((d) => d.blank))
const plain = computed(() => measured.value.filter((d) => !d.flagged))
const total = (list) => list.reduce((s, d) => s + d.v, 0)
const deg = (tenths) => fmt(tenths / 10, { digits: 1, unit: '°C' })

// ---- the blanks view: the slider, in °C ----
const lowest = computed(() => Math.min(...plain.value.map((d) => d.v)) / 10)
const highest = computed(() => Math.max(...plain.value.map((d) => d.v)) / 10)
const meanMeasured = computed(() => total(measured.value) / measured.value.length)   // tenths
const given = computed({
  get: () => state.value ?? lowest.value,
  set: (v) => { state.value = v },
})
const givenTenths = computed(() => Math.round(given.value * 10))

// ---- what is added, what it is divided by, the mean (in tenths of °C) ----
const calc = computed(() => {
  if (!ready.value) return null
  if (view === 'blanks') {
    const sum = total(measured.value) + blankDays.value.length * givenTenths.value
    return { used: measured.value, sum, by: N.value, mean: sum / N.value }
  }
  if (view === 'flags') {
    const used = state.leaveOut ? plain.value : measured.value
    return { used, sum: total(used), by: used.length, mean: total(used) / used.length }
  }
  const sum = total(measured.value)
  const by = state.measured ? measured.value.length : N.value
  return { used: measured.value, sum, by, mean: sum / by }
})
const inDegrees = computed(() => view !== 'steps' || state.div10)
const asShown = (tenths) => (inDegrees.value ? deg(tenths) : fmt(tenths, { digits: 1 }))
// The line left where the mean of the measured days is, once the mean has moved.
const refMean = computed(() => (view === 'blanks' || (view === 'steps' && !state.measured) ? meanMeasured.value : null))

// ---- the plot ----
const box = usePlotBox()
const top = computed(() => {
  const all = months.value.flatMap((m) => daysOf(m)).filter((d) => !d.blank && !(view === 'flags' && state.leaveOut && d.flagged))
  const hi = Math.max(...all.map((d) => d.v))
  const step = niceStep(hi, 5)
  return { step, max: Math.ceil((hi + 1) / step) * step }
})
const ax = useAxis(() => ({
  x: { min: 0.2, max: N.value + 0.8, ticks: [1, ...Array.from({ length: Math.floor(N.value / 5) }, (_, i) => 5 * (i + 1))], step: 5, minor: 5, label: `day of ${month.value?.label ?? ''}` },
  y: { min: 0, max: top.value.max, step: top.value.step, minor: 5, format: (v) => fmt(inDegrees.value ? v / 10 : v), label: `daily maximum (${inDegrees.value ? '°C' : 'tenths of °C'})` },
  margin: { r: 62 },
}), box)
const bars = computed(() => {
  const A = ax.value
  if (!A.ready) return []
  const w = 0.7 * Math.abs(A.x(2) - A.x(1))
  const y0 = A.y(0)
  return days.value.map((d) => {
    const x = A.x(d.day) - w / 2
    const cx = A.x(d.day)
    if (d.blank) {
      if (view === 'blanks') return { ...d, kind: 'given', x, cx, w, y: A.y(givenTenths.value), h: y0 - A.y(givenTenths.value) }
      if (view === 'steps' && !state.measured) return { ...d, kind: 'zero', x, cx, w, y: y0, h: 0 }
      return { ...d, kind: 'slot', x, cx, w, y: A.box.t + 5, h: y0 - A.box.t - 5 }
    }
    if (d.flagged && view === 'flags') {
      const left = d.day > N.value / 2                   // the label on the side with room for it
      if (state.leaveOut) return { ...d, kind: 'out', x, cx, w, y: A.box.t + 5, h: y0 - A.box.t - 5, left }
      return { ...d, kind: 'flag', x, cx, w, y: A.y(d.v), h: y0 - A.y(d.v), left }
    }
    return { ...d, kind: 'bar', x, cx, w, y: A.y(d.v), h: y0 - A.y(d.v) }
  })
})
const lines = computed(() => {
  const A = ax.value
  if (!A.ready || !calc.value) return null
  const y = A.y(calc.value.mean)
  const yRef = refMean.value == null ? null : A.y(refMean.value)
  return {
    x1: A.box.l, x2: A.box.r, tx: A.box.r + 7, y, text: asShown(calc.value.mean),
    ref: yRef == null ? null : { y: yRef, text: asShown(refMean.value), label: Math.abs(yRef - y) >= 15 },
  }
})
const label = computed(() => (calc.value ? `the daily maxima of ${month.value.label} and their mean, ${asShown(calc.value.mean)}` : ''))

// ---- the controls ----
const nMeasured = computed(() => measured.value.length)
const dayButtons = computed(() => [
  { id: 'days-measured', label: `${fmt(nMeasured.value)} days measured` },
  { id: 'days-all', label: `all ${fmt(N.value)} days` },
])
const tenButtons = [{ id: 'div10-yes', label: 'yes' }, { id: 'div10-no', label: 'no' }]
const flagButtons = [{ id: 'flag-in', label: 'left in' }, { id: 'flag-out', label: 'left out' }]
const monthButtons = computed(() => months.value.map((m) => ({ id: `month-${m.id}`, label: m.label })))
const stops = computed(() => [lowest.value, round(meanMeasured.value / 10, 1), highest.value])

// ---- the readout ----
const dayList = (list) => `${list.join(', ')} ${month.value.month}`
const rows = computed(() => {
  const c = calc.value
  if (!c) return []
  const nb = blankDays.value.length
  if (view === 'blanks') return [
    { label: `one blank day, in ${data.value.unit ?? 'tenths'}`, value: fmt(givenTenths.value) },
    { wide: `${fmt(total(measured.value))} + ${fmt(nb)} × ${fmt(givenTenths.value)} = ${fmt(c.sum)}` },
    { wide: `${fmt(c.sum)} ÷ ${fmt(c.by)} ÷ 10 ≈ ${deg(c.mean)}` },
    { label: `mean of ${fmt(c.by)} days`, value: deg(c.mean), cls: 'ta-mean' },
    { label: `mean of the ${fmt(nMeasured.value)} measured`, value: deg(meanMeasured.value), cls: 'demo-tone-dim' },
  ]
  if (view === 'flags') {
    const hi = Math.max(...c.used.map((d) => d.v))
    const at = c.used.filter((d) => d.v === hi)
    const out = [
      { label: 'days used', value: fmt(c.by) },
      { wide: `${fmt(c.sum)} ÷ ${fmt(c.by)} ÷ 10 ≈ ${deg(c.mean)}` },
      { label: 'mean', value: deg(c.mean), cls: 'ta-mean' },
      { label: `highest (${dayList(at.map((d) => d.day))})`, value: deg(hi), cls: at.some((d) => d.flagged) ? 'demo-tone-warn' : '' },
    ]
    if (at.length === 1 && at[0].tmin != null) out.push({ label: 'minimum that day', value: deg(at[0].tmin) })
    return out
  }
  const per = c.sum / c.by
  return [
    { label: `sum of the ${fmt(nMeasured.value)} values`, value: fmt(c.sum) },
    state.measured
      ? { wide: `${fmt(nb)} blank days left out`, cls: 'demo-tone-dim' }
      : { wide: `${fmt(nb)} blank days counted as 0`, cls: 'demo-tone-warn' },
    { wide: `${fmt(c.sum)} ÷ ${fmt(c.by)} ≈ ${fmt(per, { digits: 1 })}` },
    state.div10
      ? { wide: `${fmt(per, { digits: 1 })} ÷ 10 ≈ ${deg(per)}` }
      : { wide: 'not divided by 10', cls: 'demo-tone-warn' },
    { label: 'mean', value: asShown(per), cls: 'ta-mean' },
  ]
})

const instruction = computed(() => ({
  steps: 'Change a step and read the mean.',
  blanks: `Move the slider and read the mean of ${fmt(N.value)} days.`,
  flags: 'Leave the flagged value out and read the mean.',
}[view]))
</script>

<template>
  <DemoFrame class="ta" :ready="ready" :side="view === 'blanks' ? '16.5rem' : '20rem'" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <g v-if="ax.ready && lines" :clip-path="`url(#${id})`">
          <template v-for="b in bars" :key="b.day">
            <rect v-if="b.kind === 'bar'" class="ta-bar" :x="b.x" :y="b.y" :width="b.w" :height="b.h" />
            <rect v-else-if="b.kind === 'flag'" class="ta-bar ta-flag" :x="b.x" :y="b.y" :width="b.w" :height="b.h" />
            <rect v-else-if="b.kind === 'given'" class="ta-given" :x="b.x + 0.75" :y="b.y" :width="b.w - 1.5" :height="b.h" />
            <rect v-else-if="b.kind === 'slot' || b.kind === 'out'" class="ta-slot" :class="{ 'ta-slot-out': b.kind === 'out' }" :x="b.x + 0.5" :y="b.y" :width="b.w - 1" :height="b.h" />
            <path v-else class="ta-zero" :d="`M${b.x} ${b.y - 1.5}h${b.w}`" />
          </template>
          <line v-if="lines.ref" class="dm-ref" :x1="lines.x1" :y1="lines.ref.y" :x2="lines.x2" :y2="lines.ref.y" />
          <line class="ta-mean-line" :x1="lines.x1" :y1="lines.y" :x2="lines.x2" :y2="lines.y" />
        </g>
        <template v-if="ax.ready && lines">
          <template v-for="b in bars" :key="`t${b.day}`">
            <text v-if="b.kind === 'zero'" class="dm-text-warn" :x="b.cx" :y="b.y - 8" text-anchor="middle">0</text>
            <text v-else-if="b.kind === 'out' || b.kind === 'flag'" class="dm-text-warn" :x="b.left ? b.x - 7 : b.x + b.w + 7" :y="b.y + 13" :text-anchor="b.left ? 'end' : 'start'">{{ deg(b.v) }}, flag {{ b.flag }}{{ b.kind === 'out' ? ', left out' : '' }}</text>
          </template>
          <text v-if="lines.ref && lines.ref.label" class="dm-text-dim" :x="lines.tx" :y="lines.ref.y" dy="0.33em">{{ lines.ref.text }}</text>
          <text class="ta-mean-text" :x="lines.tx" :y="lines.y" dy="0.33em">{{ lines.text }}</text>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <template v-if="view === 'steps'">
        <DemoButtons label="divide by" :buttons="dayButtons" :active="state.measured ? 'days-measured' : 'days-all'" @press="(id) => (state.measured = id === 'days-measured')" />
        <DemoButtons label="then by 10" :buttons="tenButtons" :active="state.div10 ? 'div10-yes' : 'div10-no'" reset @press="(id) => (state.div10 = id === 'div10-yes')" @reset="state.$reset()" />
      </template>
      <template v-else-if="view === 'blanks'">
        <DemoSlider v-model="given" :label="`value given to the ${fmt(blankDays.length)} blank days`" :min="lowest" :max="highest" :step="0.1" :format="{ digits: 1 }" unit="°C" :stops="stops" />
        <DemoButtons reset @reset="state.$reset()" />
      </template>
      <template v-else>
        <DemoButtons label="flagged value" :buttons="flagButtons" :active="state.leaveOut ? 'flag-out' : 'flag-in'" @press="(id) => (state.leaveOut = id === 'flag-out')" />
        <DemoButtons label="month" :buttons="monthButtons" :active="`month-${month.id}`" reset @press="(id) => (state.month = id.slice(6))" @reset="state.$reset()" />
      </template>
    </template>
    <template #readout>
      <DemoReadout>
        <template v-for="(r, i) in rows" :key="i">
          <div v-if="r.wide != null" class="demo-row-wide" :class="r.cls">{{ r.wide }}</div>
          <template v-else>
            <span class="demo-row-label">{{ r.label }}</span>
            <span class="demo-row-value" :class="r.cls">{{ r.value }}</span>
          </template>
        </template>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.ta-bar { fill: var(--demo-c1); }
.ta-flag { fill: var(--warn); }
.ta-given { fill: none; stroke: var(--fg); stroke-width: 1.5; }
.ta-slot { fill: none; stroke: var(--dim); stroke-width: 1; stroke-dasharray: 3 3; }
.ta-slot-out { stroke: var(--warn); }
.ta-zero { fill: none; stroke: var(--warn); stroke-width: 3; }
.ta-mean-line { fill: none; stroke: var(--demo-c2); stroke-width: 2.2; }
.ta-mean-text { fill: var(--demo-c2); font-size: var(--fig-tick-label); }
.ta-mean { color: var(--demo-c2); }
</style>
