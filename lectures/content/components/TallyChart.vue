<!--
  TallyChart — a tally drawn: one step or one bar for each row, a cursor on
  one row with its key and its count, and the same lines counted by another
  key at a press.

    <TallyChart src="p3_pipe" keyname="day_hour" class="fig-fill mt-sm" />

  Props
    src      the data file (p3_pipe.json): keys.<key> { command, piece_key,
             with_sort.tally [[count, key], …] }; file { requests,
             lines_read, last_time }; days [{ day, weekday, weekend }];
             launch { key, time, what }
    keyname  the key at the opening: "day_hour", "day" or "hour_of_day"
    row      the row under the cursor at the opening (default: the largest)
    syncId   a suffix for a second copy on one demo slide

  Draws. Day and hour: the rows that are hours as a step line in the order of
  the file (the data script checks that they are every hour from the first to
  the last), Saturdays and Sundays shaded, a --dim line at the mean hour, a
  mark at the lift-off once its button is pressed, the place where the file ends. Day, hour of the day:
  bars. The row the piece of a line becomes is counted in "rows" and in
  "counts added" and is not drawn. The cursor (the slider, a press or a drag
  on the plot, "largest", "smallest") is in the accent. The mean hour is
  computed here from the tally: requests ÷ hours.

  Numbers checked (p3_pipe.json; p3.json: hour_mean 2857.6, hour_fewest,
  requests_per_day_1_28, hour_of_day_counts_00_23; slides 40 and 52):
    day and hour   663 rows: 662 hours and the piece; counts added 1 891 715;
                   largest row 298, 13/Jul/1995:09: 14 926 = 5.2 × the mean hour 2858;
                   row 1 01/Jul/1995:00: 3565; row 662 28/Jul/1995:13: 1905;
                   smallest row 413, 18/Jul/1995:04: 316
    day            29 rows; 13: 134 203; 08, 09, 15, 16, 22, 23: 38 867, 35 272,
                   45 532, 47 854, 35 267, 39 199; 28: 27 121; smallest 28
    hour of day    25 rows; 14: 122 479; 05: 31 919 (smallest); 09: 99 969
    the file ends 28 July 13:32; lift-off 13 July 09:41:55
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
import { fmt, THIN } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  keyname: { type: String, default: 'day_hour' },
  row: { type: Number, default: null },
  syncId: { type: String, default: '' },
})

const WORDS = {
  day_hour: { name: 'day and hour', unit: 'hours', x: 'date (July 1995)', y: 'requests per hour' },
  day: { name: 'day', unit: 'days', x: 'day of July 1995', y: 'requests per day' },
  hour_of_day: { name: 'hour of the day', unit: 'hours', x: 'hour of the day', y: 'requests per hour of the day' },
}

const data = useData(() => props.src)
const state = useDemoSync(`TallyChart${props.syncId}`, { key: props.keyname, row: props.row, launch: false })
const entry = computed(() => data.value?.keys?.[state.key] ?? null)
const ready = computed(() => !!entry.value?.with_sort?.tally?.length)
const words = computed(() => WORDS[state.key] ?? { name: state.key, unit: 'rows', x: 'key', y: 'lines' })
const stepped = computed(() => state.key === 'day_hour')

// ---- the tally: the rows that are drawn, and the one that is not ------------------------------
const tally = computed(() => entry.value?.with_sort?.tally ?? [])
const bars = computed(() => tally.value.filter(([, k]) => k !== entry.value.piece_key).map(([n, key], i) => ({ i, n, key })))
const added = computed(() => tally.value.reduce((t, [n]) => t + n, 0))
const requests = computed(() => bars.value.reduce((t, b) => t + b.n, 0))
const mean = computed(() => requests.value / Math.max(1, bars.value.length))
const extreme = (pick) => bars.value.reduce((best, b) => (best == null || pick(b.n, bars.value[best].n) ? b.i : best), null)
const largest = computed(() => extreme((a, b) => a > b))
const smallest = computed(() => extreme((a, b) => a < b))
const row = computed({
  get: () => Math.min(bars.value.length, Math.max(1, state.row ?? (largest.value ?? 0) + 1)),
  set: (v) => { state.row = Math.min(bars.value.length, Math.max(1, Math.round(v))) },
})
const cur = computed(() => bars.value[row.value - 1] ?? null)
function setKey(id) { state.key = id; state.row = null }
function go(id) {
  if (id === 'launch') { state.launch = !(state.launch && stepped.value); if (!stepped.value) setKey('day_hour'); return }
  row.value = (id === 'largest' ? largest.value : smallest.value) + 1
}

const keyButtons = computed(() => Object.keys(WORDS).filter((k) => data.value?.keys?.[k]).map((id) => ({ id, label: WORDS[id].name })))
const jump = computed(() => [
  { id: 'largest', label: 'largest' },
  { id: 'smallest', label: 'smallest' },
  ...(data.value?.launch ? [{ id: 'launch', label: data.value.launch.what }] : []),
])
const jumpOn = computed(() => [
  cur.value?.i === largest.value && 'largest',
  cur.value?.i === smallest.value && 'smallest',
  state.launch && stepped.value && 'launch',
].filter(Boolean))

// ---- the axes -------------------------------------------------------------------------------------
const box = usePlotBox()
// a top with 3 to 5 steps of 1, 2, 4 or 5 times a power of ten, the lowest that clears the largest count
const yAxis = computed(() => {
  const need = Math.max(1, ...bars.value.map((b) => b.n)) * 1.05
  let best = null
  for (let p = 10 ** Math.floor(Math.log10(need) - 1); p <= need; p *= 10) {
    for (const m of [1, 2, 4, 5]) {
      const step = m * p
      const parts = Math.ceil(need / step)
      if (parts >= 3 && parts <= 5 && (!best || parts * step < best.top)) best = { step, top: parts * step }
    }
  }
  return best ?? { step: need / 4, top: need }
})
const grouped = (v) => String(Math.round(v)).replace(/\B(?=(\d{3})+(?!\d))/g, THIN)        // a column of four and five digits: all grouped
const xSpec = computed(() => {
  const n = bars.value.length
  if (stepped.value) {
    const days = data.value?.days?.length ?? Math.ceil(n / 24)
    return { min: 0, max: days * 24, step: 168, minor: 7, format: (v) => String(v / 24 + 1), label: words.value.x }
  }
  if (state.key === 'day') return { min: 0.5, max: n + 0.5, step: 7, ticks: [1, 8, 15, 22].filter((d) => d <= n), minor: 7, label: words.value.x }
  return { min: -0.5, max: n - 0.5, step: 6, ticks: [0, 6, 12, 18].filter((h) => h < n), minor: 6, format: (v) => String(v).padStart(2, '0'), label: words.value.x }
})
const ax = useAxis(() => ({
  x: xSpec.value,
  y: { min: 0, max: yAxis.value.top, step: yAxis.value.step, minor: 4, format: yAxis.value.top >= 10000 ? grouped : null, label: words.value.y },
  margin: { l: yAxis.value.top >= 100000 ? 74 : 66 },
}), box)
// where bar i stands on the x axis: hour i of the file, day i + 1, hour i of the day
const xOf = (i) => (stepped.value ? i : state.key === 'day' ? i + 1 : i)

// ---- the marks ----------------------------------------------------------------------------------
const r1 = (v) => Math.round(v * 10) / 10
const steps = computed(() => {
  const a = ax.value
  if (!a.ready || !stepped.value || !bars.value.length) return ''
  let d = `M${r1(a.x(0))} ${r1(a.y(bars.value[0].n))}`
  bars.value.forEach((b, i) => { d += `${i ? `V${r1(a.y(b.n))}` : ''}H${r1(a.x(i + 1))}` })
  return d
})
const rects = computed(() => {
  const a = ax.value
  if (!a.ready || stepped.value) return []
  return bars.value.map((b) => {
    const x0 = a.x(xOf(b.i) - 0.38)
    const x1 = a.x(xOf(b.i) + 0.38)
    return { i: b.i, x: x0, y: a.y(b.n), w: x1 - x0, h: a.box.b - a.y(b.n), on: b.i === cur.value?.i }
  })
})
const weekends = computed(() => {
  const a = ax.value
  const days = data.value?.days ?? []
  if (!a.ready || state.key === 'hour_of_day') return []
  return days.filter((d) => d.weekend).map((d) => {
    const x0 = stepped.value ? a.x((d.day - 1) * 24) : a.x(d.day - 0.5)
    const x1 = stepped.value ? a.x(d.day * 24) : a.x(d.day + 0.5)
    return { day: d.day, x: x0, w: x1 - x0 }
  })
})
const shadedDays = computed(() => [...new Set((data.value?.days ?? []).filter((d) => d.weekend).map((d) => d.weekday))])
const cursor = computed(() => {
  const a = ax.value
  if (!a.ready || !cur.value) return null
  const x = a.x(xOf(cur.value.i) + (stepped.value ? 0.5 : 0))
  return { x, y: a.y(cur.value.n) }
})
const launch = computed(() => {
  const a = ax.value
  const l = data.value?.launch
  if (!a.ready || !l || !stepped.value || !state.launch) return null
  const at = bars.value.find((b) => b.key === l.key)
  if (!at) return null
  const [, m, s] = String(l.time).split(':').map(Number)
  const x = a.x(at.i + (m * 60 + s) / 3600)
  return { x, text: `${l.what} ${l.time}` }
})
const ends = computed(() => {
  const t = data.value?.file?.last_time
  return t && state.key !== 'hour_of_day' ? `the file ends ${t.day} July ${t.time}` : ''
})

function at(p) {
  const a = ax.value
  if (!a.ready) return
  const v = a.xInv(p.x)
  row.value = (stepped.value ? Math.floor(v) : state.key === 'day' ? Math.round(v) - 1 : Math.round(v)) + 1
}

// ---- the readout -----------------------------------------------------------------------------------
const readout = computed(() => {
  if (!cur.value) return []
  const out = [{
    label: 'requests',
    value: fmt(cur.value.n),
    tone: 'accent',
    note: stepped.value ? `${fmt(cur.value.n / mean.value, { digits: 1 })} × the mean hour, ${fmt(mean.value, { digits: 0 })}` : '',
  }]
  out.push({ label: 'rows', value: fmt(tally.value.length), note: `${fmt(bars.value.length)} ${words.value.unit} and the broken last line` })
  out.push({ label: 'counts added', value: fmt(added.value) })
  return out
})
const label = computed(() => (cur.value
  ? `The tally by ${words.value.name}: ${bars.value.length} ${words.value.unit}; row ${row.value}, ${cur.value.key}: ${cur.value.n} requests`
  : 'The tally'))
</script>

<template>
  <DemoFrame class="tc" :ready="ready" side="13rem" instruction="Drag along the rows; then count by another key.">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" interactive :label="label" @press="at" @drag="at">
        <template v-if="ax.ready">
          <rect v-for="w in weekends" :key="'w' + w.day" class="tc-weekend" :x="w.x" :y="ax.box.t" :width="w.w" :height="ax.box.h" />
          <g :clip-path="`url(#${id})`">
            <template v-if="stepped">
              <line class="dm-ref" :x1="ax.box.l" :x2="ax.box.r" :y1="ax.y(mean)" :y2="ax.y(mean)" />
              <path class="tc-steps" :d="steps" />
            </template>
            <rect v-for="r in rects" :key="'b' + r.i" class="tc-bar" :class="{ 'tc-bar-on': r.on }" :x="r.x" :y="r.y" :width="r.w" :height="r.h" />
            <line v-if="cursor && stepped" class="tc-cursor" :x1="cursor.x" :x2="cursor.x" :y1="ax.box.b" :y2="cursor.y" />
          </g>
          <template v-if="stepped">
            <text class="dm-text-dim dm-halo" :x="ax.box.r - 8" :y="ax.y(mean) - 6" text-anchor="end">the mean hour, {{ fmt(mean, { digits: 0 }) }}</text>
            <template v-if="launch">
              <path class="tc-launch" :d="`M${launch.x - 5} ${ax.box.t}h10l-5 9z`" />
              <text class="dm-text dm-halo" :x="launch.x + 7" :y="ax.box.t + 30">{{ launch.text }}</text>
            </template>
          </template>
          <text v-if="weekends.length" class="dm-text-dim dm-halo" :x="ax.box.l + 9" :y="ax.box.t + 17">shaded: {{ shadedDays.join(', ') }}</text>
          <text v-if="ends" class="dm-text-dim dm-halo" :x="ax.box.r - 8" :y="ax.box.t + 17" text-anchor="end">{{ ends }}</text>
          <circle v-if="cursor && stepped" class="dm-dot" :cx="cursor.x" :cy="cursor.y" r="4.5" />
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="row" label="row" :min="1" :max="Math.max(2, bars.length)" :step="1" :text="`${fmt(row)} of ${fmt(bars.length)}`" />
      <DemoButtons label="count by" :buttons="keyButtons" :active="state.key" @press="setKey" />
      <DemoButtons :buttons="jump" :active="jumpOn" reset @press="go" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout>
        <div v-if="cur" class="tc-cell">
          <div class="tc-cell-label">row {{ fmt(row) }}, the key <code>{{ entry.command }}</code></div>
          <div class="tc-key data-verbatim">{{ cur.key }}</div>
        </div>
        <template v-for="r in readout" :key="r.label">
          <span class="demo-row-label">{{ r.label }}</span>
          <span class="demo-row-value" :class="r.tone ? `demo-tone-${r.tone}` : null">{{ r.value }}</span>
          <div v-if="r.note" class="demo-row-note">{{ r.note }}</div>
        </template>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.tc-steps { fill: none; stroke: var(--fg); stroke-width: 1.1; stroke-linejoin: miter; }
.tc-weekend { fill: color-mix(in srgb, var(--dim) 17%, transparent); stroke: none; }
.tc-bar { fill: color-mix(in srgb, var(--fg) 14%, transparent); stroke: var(--fg-2); stroke-width: 1; }
.tc-bar-on { fill: color-mix(in srgb, var(--demo-c1) 38%, transparent); stroke: var(--demo-c1); stroke-width: 1.5; }
.tc-cursor { stroke: var(--demo-c1); stroke-width: 1.5; }
.tc-launch { fill: var(--fg); stroke: none; }
.tc-cell { display: flex; flex-direction: column; margin-bottom: 0.2rem; min-width: 0; }
.tc-cell-label { color: var(--dim); font-size: 0.85rem; line-height: 1.25; }
.tc-cell-label code { font-family: var(--font-mono); font-size: inherit; color: var(--fg-2); background: none; border: none; padding: 0; }
.tc-key { font-family: var(--font-mono); font-size: 0.9rem; line-height: 1.3; color: var(--demo-c1); white-space: nowrap; }
</style>
