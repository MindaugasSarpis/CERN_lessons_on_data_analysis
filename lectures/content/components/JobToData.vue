<!--
  JobToData — the time to the result of one piece of work (read every byte
  and sum a column) done in two ways: copy the data to your site and run
  there, or send the job to the sites that hold the data. Each way in its
  three parts, as bars on one logarithmic axis of time.

    <JobToData src="p13_jobs" size="pb" :mbit="100000" :jobs="1" class="fig-fill mt-sm" />

  Props
    src     the data file (data2027/<src>.json, written by
            figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py, function
            job_to_data): model, round_trip_ms, script ({ name, bytes }),
            rate_bytes_per_s (bytes read and summed a second, measured),
            sizes ({ id, label, bytes }), mbit_stops, job_stops
    size    the size shown first (its id); unset: the first of the file
    mbit    the bandwidth shown first, in Mbit/s (a stop of the file)
    jobs    the number of jobs shown first (a stop of the file)
    syncId  a suffix for a second copy on one slide

  The model (the file's `model`). The work is cut into J jobs that run side
  by side, each on size ÷ J bytes:
    copy the data   round trip + size × 8 ÷ bandwidth + (size ÷ J) ÷ rate
    send the job    round trip + script × 8 ÷ bandwidth + (size ÷ J) ÷ rate
                    + round trip (the answer comes back)
  1 Mbit = 10⁶ bit; no queue, no lost packets, no slow start. Every number
  comes from the file: nothing of it is held here.

  Draws: your site and the sites with the data, the script going one way and
  the data the other, each with its time on the link; under it, for each way,
  a thick bar of its total and three thin bars of its parts (waiting, sending,
  computing), all from the left edge of one logarithmic axis marked 1 ms, 1 s,
  1 min, 1 h, 1 day, 1 year (small marks at 10 and 100 of a unit; a year is
  365 days). The axis does not move: it ends at the first of 1, 10, 100 years
  above the longest total of all the file's states. A part under 1 ms is a
  stub at the left edge; its number is printed. The largest part of a way is
  printed in the text colour, the others dimmer. The way that finishes first
  has its total in the accent colour, with "N times sooner" after its bar
  (inside the bar's end when the bar leaves no room after it).
  Prints: a table of the parts and the total of both ways, and which way
  finishes first, how many times sooner.

  How a time is written: under 0.1 ms in µs and under 10 ms in ms, two
  significant digits; to 2 min in s; to 1 h in min; to 48 h in h; to 730 days
  in days; then years.

  Numbers checked (data2027/p13_jobs.json: round trip 42 ms, script 1769
  bytes, rate 123 997 135 bytes a second = 3 926 142 bytes in 31.7 ms)
    1 PB, 100 Gbit/s, 1 job (the opening state):
      copy 0.042 s + 22.2 h + 93 days = 94 days (8 144 702 s)
      job 0.084 s + 0.14 µs + 93 days = 93 days (8 064 703 s); 1.01 times sooner
    10 jobs: 10 days and 9.3 days, 1.1 · 100 jobs: 44.6 h and 22.4 h, 2.0 ·
      1000 jobs: 24.5 h and 2.2 h, 11
    10 000 jobs: computing 13 min; copy 22.2 h + 13 min = 22.4 h; job 13 min;
      the job 100 times sooner
    100 000 jobs: computing 81 s; copy 22.2 h; job 81 s; 992 times sooner
    1 PB, 100 Mbit/s, 1 job: copy 0.042 s + 2.5 years + 93 days = 2.8 years
      (88 064 702 s), the longest total of the file, so the axis ends at
      10 years; job 93 days; 11 times
    1 PB, 100 Mbit/s, 100 000 jobs: copy 2.5 years, job 81 s; 991 000 times
    1 TB, 100 Mbit/s, 1 job: copy 22.2 h + 2.2 h = 24.5 h; job 2.2 h; 11 times
    3.9 MB, 100 Mbit/s, 1 job: copy 0.042 + 0.314 + 0.032 = 0.39 s;
      job 0.084 + 0.00014 (0.14 ms) + 0.032 = 0.12 s; the job 3.3 times sooner
    3.9 MB, 1 Gbit/s, 1 job: copy 0.042 + 0.031 + 0.032 = 0.11 s, job 0.12 s:
      the copy 1.1 times sooner (sending 3.9 MB takes less than a round trip)
    3.9 MB, 100 Gbit/s, 100 000 jobs: copy 0.042 s, job 0.084 s, the copy 2.0
      times sooner; computing 0.32 µs, sending the script 0.14 µs (both stubs)
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { TICK, log10scale, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  size: { type: String, default: '' },
  mbit: { type: Number, default: 100000 },
  jobs: { type: Number, default: 1 },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => (data.value?.sizes?.length ?? 0) > 0
  && (data.value?.mbit_stops?.length ?? 0) > 1 && (data.value?.job_stops?.length ?? 0) > 1
  && data.value.rate_bytes_per_s > 0)
const state = useDemoSync(`JobToData${props.syncId}`, { size: props.size, mbit: props.mbit, jobs: props.jobs })

// ---- the state: a size, a bandwidth, a number of jobs ----
const sizes = computed(() => data.value?.sizes ?? [])
const S = computed(() => sizes.value.find((s) => s.id === state.size) ?? sizes.value[0])
const nearest = (stops, v) => stops.reduce((a, s) => (Math.abs(Math.log(s / v)) < Math.abs(Math.log(a / v)) ? s : a), stops[0])
const stopIndex = (stops, value, key) => computed({
  get: () => Math.max(0, stops.value.indexOf(value.value)),
  set: (v) => { state[key] = stops.value[Math.min(stops.value.length - 1, Math.max(0, Math.round(v)))] },
})
const mbitStops = computed(() => data.value?.mbit_stops ?? [])
const jobStops = computed(() => data.value?.job_stops ?? [])
const mbit = computed(() => nearest(mbitStops.value, state.mbit > 0 ? state.mbit : mbitStops.value[0]))
const jobs = computed(() => nearest(jobStops.value, state.jobs > 0 ? state.jobs : jobStops.value[0]))
const mbitIndex = stopIndex(mbitStops, mbit, 'mbit')
const jobsIndex = stopIndex(jobStops, jobs, 'jobs')

// ---- the model ----
function times(bytes, mb, j) {
  const d = data.value
  const rtt = d.round_trip_ms / 1000
  const bits = mb * 1e6
  const compute = bytes / j / d.rate_bytes_per_s
  const copy = { wait: rtt, send: (bytes * 8) / bits, compute }
  const job = { wait: 2 * rtt, send: (d.script.bytes * 8) / bits, compute }
  for (const w of [copy, job]) w.total = w.wait + w.send + w.compute
  return { copy, job }
}
const T = computed(() => times(S.value.bytes, mbit.value, jobs.value))
const first = computed(() => (T.value.copy.total < T.value.job.total ? 'copy' : 'job'))
const ratio = computed(() => {
  const a = T.value.copy.total
  const b = T.value.job.total
  return Math.max(a, b) / Math.min(a, b)
})
const same = computed(() => ratio.value < 1.005)

// ---- how the numbers are written ----
const MIN = 60
const HOUR = 3600
const DAY = 86400
const YEAR = 365 * DAY
const linkText = (m) => (m >= 1000 ? fmt(m / 1000, { unit: 'Gbit/s' }) : fmt(m, { unit: 'Mbit/s' }))
function dur(s, total = false) {
  if (!(s > 0)) return fmt(0, { unit: 's' })
  if (s < 1e-4) return fmt(s * 1e6, { sig: 2, unit: 'µs' })
  if (s < 0.01) return fmt(s * 1000, { sig: 2, unit: 'ms' })
  if (s < 10) return fmt(s, { digits: s >= 1 || (total && s >= 0.1) ? 2 : 3, unit: 's' })
  if (s < 2 * MIN) return fmt(s, { digits: 0, unit: 's' })
  if (s < HOUR) return fmt(s / MIN, { digits: s < 10 * MIN ? 1 : 0, unit: 'min' })
  if (s < 2 * DAY) return fmt(s / HOUR, { digits: 1, unit: 'h' })
  if (s < 2 * YEAR) return fmt(s / DAY, { digits: s < 10 * DAY ? 1 : 0, unit: 'days' })
  return fmt(s / YEAR, { digits: 1, unit: 'years' })
}
function timesText(r) {
  if (r < 1.095) return fmt(r, { digits: 2 })
  if (r < 9.95) return fmt(r, { digits: 1 })
  if (r < 1000) return fmt(r, { digits: 0 })
  return fmt(Number(r.toPrecision(3)))
}
const soonerText = computed(() => (same.value ? '' : `${timesText(ratio.value)} times sooner`))
const WAYS = [
  { id: 'copy', name: 'copy the data', short: 'the copy', send: 'sending the data' },
  { id: 'job', name: 'send the job', short: 'the job', send: 'sending the script' },
]
const PARTS = [
  { id: 'wait', name: 'waiting' },
  { id: 'send', name: 'sending' },
  { id: 'compute', name: 'computing' },
]

// ---- the axis: fixed for the file, so the bars move and the axis does not ----
const AXIS_MIN = 1e-3
const axisMax = computed(() => {
  let longest = 0
  for (const s of sizes.value) {
    for (const m of mbitStops.value) {
      for (const j of jobStops.value) {
        const t = times(s.bytes, m, j)
        longest = Math.max(longest, t.copy.total, t.job.total)
      }
    }
  }
  return [1, 10, 100, 1000].map((n) => n * YEAR).find((v) => v > longest) ?? 1000 * YEAR
})
const MARKS = [
  { v: 1e-3, text: '1 ms' }, { v: 1, text: '1 s' }, { v: MIN, text: '1 min' },
  { v: HOUR, text: '1 h' }, { v: DAY, text: '1 day' }, { v: YEAR, text: '1 year' },
]
const SMALL = [0.01, 0.1, 10, 10 * MIN, 10 * HOUR, 10 * DAY, 100 * DAY, 10 * YEAR, 100 * YEAR]

// ---- the drawing ----
const box = usePlotBox()
const CH = 6.6                                        // about the width of a character at 13.75 px, Figure Serif
const G = computed(() => {
  const w = box.w
  const h = box.h
  if (w < 360 || h < 250 || !ready.value) return null
  const t = T.value
  // the picture: two boxes and the two arrows between them
  const pic = { y0: 8, y1: 76, lx0: 8, lx1: 100, rx0: w - 8 - 152, rx1: w - 8 }
  pic.ax0 = pic.lx1 + 8
  pic.ax1 = pic.rx0 - 8
  pic.ya = pic.y0 + 24
  pic.yb = pic.y1 - 10
  // the bars
  const l = 136
  const r = w - 82
  const top = pic.y1 + 14
  const bottom = h - 46
  const x = log10scale(AXIS_MIN, axisMax.value, l, r)
  const unit = (bottom - top) / 10.1                  // 2 totals of 1.45, 6 parts of 1, 0.6 between the ways, 0.3 at each end
  const rows = []
  let y = top + 0.3 * unit
  for (const way of WAYS) {
    const tw = t[way.id]
    const isFirst = !same.value && first.value === way.id
    const yt = y + 0.725 * unit
    const xe = Math.max(l + 2, x(Math.max(AXIS_MIN, tw.total)))
    const row = { kind: 'total', id: way.id, name: way.name, y: yt, bh: Math.min(22, unit * 0.9), x1: xe, value: dur(tw.total, true), first: isFirst }
    if (isFirst) {
      const tw2 = soonerText.value.length * CH
      const after = xe + 8 + tw2 < r - 4               // after the bar; or inside it, at its end
      row.sooner = after || xe - l < tw2 + 16 ? { x: xe + 8, anchor: 'start', inside: false } : { x: xe - 8, anchor: 'end', inside: true }
    }
    rows.push(row)
    y += 1.45 * unit
    const largest = PARTS.reduce((a, p) => (tw[p.id] > tw[a.id] ? p : a), PARTS[0]).id
    for (const p of PARTS) {
      rows.push({
        kind: p.id, id: `${way.id}-${p.id}`, name: p.id === 'send' ? way.send : p.name, y: y + 0.5 * unit, bh: Math.min(10, unit * 0.45),
        x1: tw[p.id] > AXIS_MIN ? x(tw[p.id]) : l + 2, value: dur(tw[p.id]), top: p.id === largest,
      })
      y += unit
    }
    if (way.id === WAYS[0].id) { y += 0.6 * unit }
  }
  const mid = top + (0.3 + 1.45 + 3 + 0.3) * unit
  const inside = (v) => v > AXIS_MIN * 1.0001 && v < axisMax.value * 0.9999
  const r2 = (v) => Math.round(v * 100) / 100
  let major = ''
  let minor = ''
  for (const m of MARKS) if (inside(m.v)) major += `M${r2(x(m.v))} ${bottom}v${-TICK.major}M${r2(x(m.v))} ${top}v${TICK.major}`
  for (const v of SMALL) if (inside(v)) minor += `M${r2(x(v))} ${bottom}v${-TICK.minor}M${r2(x(v))} ${top}v${TICK.minor}`
  const marks = MARKS.filter((m) => m.v >= AXIS_MIN && m.v <= axisMax.value).map((m) => ({ ...m, p: x(m.v) }))
  return { w, h, l, r, top, bottom, mid, rows, major, minor, marks, pic }
})
const head = (x, y, dir) => `M${x} ${y}l${-9 * dir} -5v10Z`

// ---- controls and readout ----
const sizeButtons = computed(() => sizes.value.map((s) => ({ id: s.id, label: s.label })))
const table = computed(() => {
  const t = T.value
  const row = (id, name, total = false) => ({ id, name, copy: dur(t.copy[id], total), job: dur(t.job[id], total) })
  return [...PARTS.map((p) => row(p.id, p.name)), row('total', 'total', true)]
})
const verdict = computed(() => (same.value
  ? 'both take the same time'
  : `${WAYS.find((w) => w.id === first.value).short}: ${soonerText.value}`))
const label = computed(() => (ready.value
  ? `${S.value.label}, ${linkText(mbit.value)}, ${fmt(jobs.value)} jobs side by side. Copy the data: ${dur(T.value.copy.total, true)}. Send the job: ${dur(T.value.job.total, true)}. ${verdict.value}`
  : ''))
</script>

<template>
  <DemoFrame class="jtd" :ready="ready" instruction="Raise the number of jobs; read the part that stays.">
    <template #plot>
      <DemoPlot :box="box" :label="label" plain>
        <template v-if="G">
          <!-- your site, the sites with the data, and what travels between them -->
          <rect class="jtd-box" :x="G.pic.lx0" :y="G.pic.y0" :width="G.pic.lx1 - G.pic.lx0" :height="G.pic.y1 - G.pic.y0" rx="5" />
          <rect class="jtd-box" :x="G.pic.rx0" :y="G.pic.y0" :width="G.pic.rx1 - G.pic.rx0" :height="G.pic.y1 - G.pic.y0" rx="5" />
          <text class="ixf-tl jtd-fg" :x="(G.pic.lx0 + G.pic.lx1) / 2" :y="(G.pic.y0 + G.pic.y1) / 2" text-anchor="middle" dy="0.35em">your site</text>
          <text class="ixf-tl jtd-fg" :x="(G.pic.rx0 + G.pic.rx1) / 2" :y="G.pic.y0 + 26" text-anchor="middle">the sites with the data</text>
          <text class="ixf-tl jtd-fg2" :x="(G.pic.rx0 + G.pic.rx1) / 2" :y="G.pic.y1 - 16" text-anchor="middle">{{ S.label }}, {{ fmt(jobs) }} {{ jobs === 1 ? 'job' : 'jobs' }}</text>
          <line class="jtd-arrow" :x1="G.pic.ax0" :x2="G.pic.ax1 - 8" :y1="G.pic.ya" :y2="G.pic.ya" />
          <path class="jtd-head" :d="head(G.pic.ax1, G.pic.ya, 1)" />
          <text class="ixf-tl jtd-fg" :x="(G.pic.ax0 + G.pic.ax1) / 2" :y="G.pic.ya - 7" text-anchor="middle">{{ data.script.name }}, {{ fmt(data.script.bytes) }} bytes: {{ dur(T.job.send) }}</text>
          <line class="jtd-arrow jtd-back" :x1="G.pic.ax0 + 8" :x2="G.pic.ax1" :y1="G.pic.yb" :y2="G.pic.yb" />
          <path class="jtd-head" :d="head(G.pic.ax0, G.pic.yb, -1)" />
          <text class="ixf-tl jtd-fg" :x="(G.pic.ax0 + G.pic.ax1) / 2" :y="G.pic.yb - 7" text-anchor="middle">{{ S.label }} of data: {{ dur(T.copy.send) }}</text>

          <!-- the two ways, each a total and its three parts -->
          <path v-for="m in G.marks.slice(1)" :key="m.text" class="jtd-grid" :d="`M${m.p} ${G.top}V${G.bottom}`" />
          <path class="jtd-grid" :d="`M${G.l} ${G.mid}H${G.r}`" />
          <g v-for="b in G.rows" :key="b.id">
            <rect :class="[`jtd-${b.kind}`, { 'jtd-first': b.first }]" :x="G.l" :y="b.y - b.bh / 2" :width="b.x1 - G.l" :height="b.bh" />
            <text v-if="b.kind === 'total'" class="ixf-label jtd-name" :x="G.l - 9" :y="b.y" text-anchor="end" dy="0.35em">{{ b.name }}</text>
            <text v-else class="ixf-tl jtd-part" :class="{ 'jtd-top': b.top }" :x="G.l - 9" :y="b.y" text-anchor="end" dy="0.35em">{{ b.name }}</text>
            <text v-if="b.kind === 'total'" class="ixf-label jtd-name" :class="{ 'jtd-first': b.first }" :x="G.r + 8" :y="b.y" dy="0.35em">{{ b.value }}</text>
            <text v-else class="ixf-tl jtd-part" :class="{ 'jtd-top': b.top }" :x="G.r + 8" :y="b.y" dy="0.35em">{{ b.value }}</text>
            <text v-if="b.sooner" class="ixf-tl" :class="b.sooner.inside ? 'jtd-sooner-in' : 'jtd-sooner dm-halo'" :x="b.sooner.x" :y="b.y" :text-anchor="b.sooner.anchor" dy="0.35em">{{ soonerText }}</text>
          </g>
          <rect class="ixf-frame" :x="G.l" :y="G.top" :width="G.r - G.l" :height="G.bottom - G.top" />
          <path class="ixf-minor" :d="G.minor" />
          <path class="ixf-ticks" :d="G.major" />
          <text v-for="m in G.marks" :key="m.text" class="ixf-tl" :x="m.p" :y="G.bottom + TICK.pad + 11" text-anchor="middle">{{ m.text }}</text>
          <text class="ixf-label" :x="(G.l + G.r) / 2" :y="G.h - 7" text-anchor="middle">time to the result (logarithmic axis)</text>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <template v-if="ready">
        <DemoSlider v-model="mbitIndex" label="bandwidth" :min="0" :max="mbitStops.length - 1" :step="1" :text="linkText(mbit)" />
        <DemoSlider v-model="jobsIndex" label="jobs side by side" :min="0" :max="jobStops.length - 1" :step="1" :text="fmt(jobs)" />
        <DemoButtons :buttons="sizeButtons" :active="S.id" reset @press="state.size = $event" @reset="state.$reset()" />
      </template>
    </template>

    <template #readout>
      <DemoReadout v-if="ready">
        <table class="demo-table">
          <thead>
            <tr><th /><th>{{ WAYS[0].short }}</th><th>{{ WAYS[1].short }}</th></tr>
          </thead>
          <tbody>
            <tr v-for="r in table" :key="r.id" :class="{ 'jtd-sum': r.id === 'total' }">
              <td>{{ r.name }}</td>
              <td :class="{ 'jtd-won': r.id === 'total' && !same && first === 'copy' }">{{ r.copy }}</td>
              <td :class="{ 'jtd-won': r.id === 'total' && !same && first === 'job' }">{{ r.job }}</td>
            </tr>
          </tbody>
        </table>
        <div class="demo-row-wide demo-tone-accent">{{ verdict }}</div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with jtd-. */
.jtd-box { fill: none; stroke: var(--fg-2); stroke-width: 1.2; }
.jtd-fg { fill: var(--fg); }
.jtd-fg2 { fill: var(--fg-2); }
.jtd-arrow { fill: none; stroke: var(--demo-c4); stroke-width: 2; }
.jtd-back { stroke-dasharray: 7 5; }
.jtd-head { fill: var(--demo-c4); }
.jtd-grid { fill: none; stroke: var(--hair-strong); stroke-width: 1; }
.jtd-total { fill: var(--dim); }
.jtd-total.jtd-first { fill: var(--demo-c1); }
.jtd-wait { fill: var(--demo-c2); }
.jtd-send { fill: var(--demo-c4); }
.jtd-compute { fill: var(--demo-c6); }    /* not c3: that is --demo-mark */
.jtd-name { fill: var(--fg); font-weight: 700; }
.jtd-name.jtd-first { fill: var(--accent); }
.jtd-part { fill: var(--fg-2); }
.jtd-part.jtd-top { fill: var(--fg); }
.jtd-sooner { fill: var(--accent); }
.jtd-sooner-in { fill: var(--bg); }
.jtd .demo-table { margin-bottom: 0.3rem; }
.jtd .demo-table tr.jtd-sum td { color: var(--fg); border-top: 1px solid var(--hair-strong); }
.jtd .demo-table tr.jtd-sum td.jtd-won { color: var(--accent); }
</style>
