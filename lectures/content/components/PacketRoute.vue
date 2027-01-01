<!--
  PacketRoute — the time to move a file over a link, in its two parts: the
  wait for one answer (a round trip) and the bytes at the link's rate.

    <PacketRoute src="p13_route" :size-bytes="3926142" :rtt-ms="42" :mbit="100" class="fig-fill mt-sm" />

  Props
    src        the data file (data2027/<src>.json, written by
               figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py): near,
               far, km, routers_drawn (how many diamonds stand on the line:
               a drawing, not a count, so no number of routers is printed),
               far_label, light_round_trip_ms, round_trip_max_ms,
               round_trip_step_ms, packet_bytes, files
               ({ id, label, bytes[, rows] }), mbit_stops
    sizeBytes  the file shown first (the entry of `files` with these bytes)
    rttMs      the round trip shown first, in ms
    mbit       the bandwidth shown first, in Mbit/s (a stop of the file)
    syncId     a suffix for a second copy on one slide

  The model (the file's `model`): time = round trip + size × 8 ÷ bandwidth;
  one wait, then the bytes at the full rate; no slow start, no lost packets.
  With "one request per row" the wait is paid once for every row of the file
  that has rows; pressing it shows that file, and pressing a file without
  rows turns it off. packets = size ÷ packet_bytes, rounded up; with one
  request per row every answer travels on its own, so there is at least one
  packet per row. The round trip cannot go under the file's
  light_round_trip_ms. A part under 1 ms prints in ms (0.31 ms) and in the
  sum with one significant digit (0.0003), never as 0.000.

  Draws: the route from `near` to `far` with routers on it, the file as
  packets moving along it (a dashed line that runs; still under reduced
  motion), and one bar of the transfer time cut into its two parts. Prints:
  the packets, the requests, both parts, their sum, and which part is the
  larger.

  Numbers checked (data2027/p13_route.json; p13.json file_time_100mbit,
  packets_1500, one_request_*, tb_time_*)
    3.9 MB, 100 Mbit/s, 42 ms: 2618 packets; 0.042 + 0.314 = 0.36 s; sending is the larger part
    1 Gbit/s: 0.042 + 0.031 = 0.07 s; waiting is the larger part
    10 Mbit/s: 0.042 + 3.141 = 3.18 s · 100 Gbit/s: sending 0.31 ms,
      0.042 + 0.0003 = 0.04 s
    round trip 16.5 ms (the limit set by light): 0.017 + 0.314 = 0.33 s · 300 ms: 0.61 s
    1 TB, 100 Mbit/s: 666 666 667 packets; 0.042 s + 22 h = 22 h
    one request per row, 3.9 MB: 91 583 requests, 91 583 packets, one row of
      about 43 bytes each (3 926 142 ÷ 91 583 = 42.9); 64 min + 0.314 s =
      64 min; at 1 Gbit/s still 64 min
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
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  sizeBytes: { type: Number, default: 0 },
  rttMs: { type: Number, default: 0 },
  mbit: { type: Number, default: 100 },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => (data.value?.files?.length ?? 0) > 0 && (data.value?.mbit_stops?.length ?? 0) > 1)
// file: the id of the file shown; null = the one the props name
const state = useDemoSync(`PacketRoute${props.syncId}`, { mbit: props.mbit, rtt: props.rttMs, file: null, perRow: false })

const files = computed(() => data.value?.files ?? [])
const F = computed(() => files.value.find((f) => f.id === state.file) ?? files.value.find((f) => f.bytes === props.sizeBytes) ?? files.value[0])
const rowsFile = computed(() => files.value.find((f) => f.rows))
const perRow = computed(() => state.perRow && !!F.value.rows)

// ---- the two sliders ----
const stops = computed(() => data.value?.mbit_stops ?? [])
const nearest = (v) => stops.value.reduce((a, s) => (Math.abs(Math.log(s / v)) < Math.abs(Math.log(a / v)) ? s : a), stops.value[0])
const mbit = computed(() => nearest(state.mbit))
const mbitIndex = computed({
  get: () => Math.max(0, stops.value.indexOf(mbit.value)),
  set: (v) => { state.mbit = stops.value[Math.min(stops.value.length - 1, Math.max(0, Math.round(v)))] },
})
const rttMin = computed(() => data.value.light_round_trip_ms)
const rttMax = computed(() => data.value.round_trip_max_ms)
const rtt = computed({
  get: () => Math.min(rttMax.value, Math.max(rttMin.value, state.rtt || rttMin.value)),
  set: (v) => { state.rtt = v },
})
const atLight = computed(() => rtt.value <= rttMin.value + 1e-9)

// ---- the time ----
const T = computed(() => {
  const requests = perRow.value ? F.value.rows : 1
  const wait = (requests * rtt.value) / 1000
  const send = (F.value.bytes * 8) / (mbit.value * 1e6)
  const full = Math.ceil(F.value.bytes / data.value.packet_bytes)
  // every answer is sent on its own: one request per row cannot take fewer packets than rows
  return { requests, wait, send, total: wait + send, packets: perRow.value ? Math.max(requests, full) : full }
})

// ---- how the numbers are written ----
const linkText = (m) => (m >= 1000 ? fmt(m / 1000, { unit: 'Gbit/s' }) : fmt(m, { unit: 'Mbit/s' }))
function dur(s, digits = 2) {
  if (s > 0 && s < 0.001) return fmt(s * 1000, { sig: 2, unit: 'ms' })
  if (s < 10) return fmt(s, { digits, unit: 's' })
  if (s < 100) return fmt(s, { digits: 0, unit: 's' })
  if (s < 7200) return fmt(s / 60, { digits: 0, unit: 'min' })
  if (s < 172800) return fmt(s / 3600, { digits: s < 36000 ? 1 : 0, unit: 'h' })
  return fmt(s / 86400, { digits: s < 864000 ? 1 : 0, unit: 'days' })
}
const small = computed(() => T.value.wait < 10 && T.value.send < 10)
// seconds without the unit, for the sum: three decimals, one significant digit under 1 ms
const secs = (s) => (s > 0 && s < 0.001 ? fmt(s, { sig: 1 }) : fmt(s, { digits: 3 }))
const sumText = computed(() => {
  const t = T.value
  if (small.value) return `${secs(t.wait)} + ${secs(t.send)} = ${dur(t.total)}`
  return `${dur(t.wait, 3)} + ${dur(t.send, 3)} = ${dur(t.total)}`
})
const larger = computed(() => (T.value.wait > T.value.send ? 'waiting is the larger part' : 'sending is the larger part'))
const packetText = computed(() => (perRow.value
  ? `${fmt(T.value.packets)} packets, one row of about ${fmt(Math.round(F.value.bytes / F.value.rows))} bytes each`
  : `${F.value.label} in ${fmt(T.value.packets)} packets of ${fmt(data.value.packet_bytes)} bytes`))
const waitName = computed(() => (perRow.value ? `waiting for ${fmt(T.value.requests)} answers` : 'waiting for the answer'))

// ---- the drawing ----
const box = usePlotBox()
const G = computed(() => {
  const w = box.w
  const h = box.h
  if (w < 240 || h < 160 || !ready.value) return null
  const x0 = 34
  const x1 = w - 34
  const yr = Math.round(h * 0.27)                    // the route
  const yb = Math.round(h * 0.74)                    // the bar of the time
  const n = data.value.routers_drawn ?? 0
  const routers = Array.from({ length: n }, (_, j) => x0 + ((x1 - x0) * (j + 1)) / (n + 1))
  const t = T.value
  const full = x1 - x0
  const ww = t.total > 0 ? Math.min(full - 2, Math.max(2, (full * t.wait) / t.total)) : 2
  return { w, h, x0, x1, yr, yb, routers, split: x0 + ww, barH: 28 }
})
const diamond = (x, y, r) => `M${x} ${y - r}L${x + r} ${y}L${x} ${y + r}L${x - r} ${y}Z`

// ---- controls and readout ----
const fileButtons = computed(() => files.value.map((f) => ({ id: f.id, label: f.label })))
function press(id) {
  if (id === 'rows') {
    if (!perRow.value && rowsFile.value) { state.file = rowsFile.value.id; state.perRow = true } else state.perRow = false
    return
  }
  state.file = id
  if (!files.value.find((f) => f.id === id)?.rows) state.perRow = false
}
const readout = computed(() => {
  const t = T.value
  return [
    { label: 'packets', value: fmt(t.packets) },
    { label: 'requests', value: fmt(t.requests) },
    { label: 'waiting', value: dur(t.wait, 3), ...(atLight.value ? { note: 'the round trip at the limit set by light' } : {}) },
    { label: 'sending', value: dur(t.send, 3) },
    { label: 'transfer time', value: dur(t.total), tone: 'accent' },
    { wide: larger.value },
  ]
})
const label = computed(() => (ready.value ? `${F.value.label} from ${data.value.near} to ${data.value.far} at ${linkText(mbit.value)}, round trip ${fmt(rtt.value)} ms: ${sumText.value}` : ''))
</script>

<template>
  <DemoFrame class="prt" :ready="ready" instruction="Change the link, then the file. Which part is larger?">
    <template #plot>
      <DemoPlot :box="box" :label="label" plain>
        <template v-if="G">
          <!-- the route -->
          <line class="prt-line" :x1="G.x0" :x2="G.x1" :y1="G.yr" :y2="G.yr" />
          <line class="prt-flow" :x1="G.x0 + 10" :x2="G.x1 - 10" :y1="G.yr" :y2="G.yr" />
          <path v-for="x in G.routers" :key="x" class="prt-router" :d="diamond(x, G.yr, 8)" />
          <circle class="prt-end" :cx="G.x0" :cy="G.yr" r="8" />
          <circle class="prt-end" :cx="G.x1" :cy="G.yr" r="8" />
          <text class="ixf-label prt-fg" :x="G.x0 - 12" :y="G.yr - 20">{{ data.near }}</text>
          <text class="ixf-label prt-fg" :x="G.x1 + 12" :y="G.yr - 20" text-anchor="end">{{ data.far }}</text>
          <text class="ixf-tl prt-dim" :x="(G.x0 + G.x1) / 2" :y="G.yr - 20" text-anchor="middle">{{ packetText }}</text>
          <text class="ixf-tl prt-dim" :x="(G.x0 + G.x1) / 2" :y="G.yr + 30" text-anchor="middle">{{ fmt(data.km) }} km along the surface; routers on the way</text>
          <text class="ixf-tl prt-dim" :x="G.x1 + 12" :y="G.yr + 52" text-anchor="end">{{ data.far_label }}</text>
          <!-- the time, in its two parts -->
          <text class="ixf-tl prt-wait-text" :x="G.x0" :y="G.yb - G.barH / 2 - 10">{{ waitName }} · {{ dur(T.wait, 3) }}</text>
          <text class="ixf-tl prt-send-text" :x="G.x1" :y="G.yb - G.barH / 2 - 10" text-anchor="end">sending the bytes · {{ dur(T.send, 3) }}</text>
          <rect class="prt-wait" :x="G.x0" :y="G.yb - G.barH / 2" :width="G.split - G.x0" :height="G.barH" />
          <rect class="prt-send" :x="G.split" :y="G.yb - G.barH / 2" :width="G.x1 - G.split" :height="G.barH" />
          <text class="ixf-label prt-fg" :x="(G.x0 + G.x1) / 2" :y="G.yb + G.barH / 2 + 24" text-anchor="middle">{{ sumText }}</text>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <template v-if="ready">
        <DemoSlider v-model="mbitIndex" label="bandwidth" :min="0" :max="stops.length - 1" :step="1" :text="linkText(mbit)" />
        <DemoSlider v-model="rtt" label="round trip" :min="rttMin" :max="rttMax" :step="data.round_trip_step_ms" :text="`${fmt(rtt)} ms`" />
        <DemoButtons :buttons="fileButtons" :active="F.id" @press="press" />
        <DemoButtons :buttons="[{ id: 'rows', label: 'one request per row' }]" :active="perRow ? 'rows' : null" reset @press="press" @reset="state.$reset()" />
      </template>
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with prt-. */
.prt-line { stroke: var(--dim); stroke-width: 1.4; }
.prt-flow { stroke: var(--demo-c1); stroke-width: 5; stroke-dasharray: 9 15; animation: prt-run 0.9s linear infinite; }
@keyframes prt-run { to { stroke-dashoffset: -24; } }
.prt-router { fill: var(--bg); stroke: var(--fg-2); stroke-width: 1.4; }
.prt-end { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.prt-fg { fill: var(--fg); }
.prt-dim { fill: var(--dim); }
.prt-wait { fill: var(--demo-c2); }
.prt-send { fill: var(--demo-c1); }
.prt-wait-text { fill: var(--demo-c2); }
.prt-send-text { fill: var(--demo-c1); }
@media (prefers-reduced-motion: reduce) {
  .prt-flow { animation: none; }
}
</style>
