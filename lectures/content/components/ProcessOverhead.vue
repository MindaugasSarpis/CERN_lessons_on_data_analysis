<!--
  ProcessOverhead — the time of one sum done three ways, as bars on a
  logarithmic time axis, while the work grows: a Python loop, four processes
  started for the job, one array operation.

    <ProcessOverhead src="p13_overhead" class="fig-fill mt-sm" />

  Props
    src     the data file (data2027/<src>.json, written by
            figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py --measure):
            passes ({ passes, additions, loop_ms, four_ms, array_ms }, one
            entry per measured number of passes over the rows) and machine
            ({ cpu, logical_cores, system, python, start_method, date })
    syncId  a suffix for a second copy on one slide

  The slider stops only at the measured numbers of passes, so every time
  shown was measured. A time prints with three significant digits (two under
  1 ms); a ratio is made from the two times as they are printed. The fixed
  price is the four-process time at the first stop (one pass); it stays
  marked on the four-process row. "Faster from": the first measured stop
  where four processes take less time than the loop. Under the plot, on one
  line: the machine (the processor's name without the ending "8-Core
  Processor") and its logical cores, the system by its short name (what the
  file gives in brackets, "WSL2"; the whole text when there are none), the
  Python version and the date of the measurement written out. The start
  method stays in the file. Colours by role, as in the week's figure of the
  four times: the loop C1, four processes C2, the array operation C4 (not C3, the mark colour).

  Numbers checked (data2027/p13_overhead.json of 22 December 2026; p13.json
  t_*, four_faster_from_*)
    passes   additions    loop      four      array      ratio
    1        91 583       0.63 ms   14.4 ms   0.011 ms   four ÷ loop 23
    3        274 749      2.10      16.0      0.15       7.62
    10       915 830      6.94      17.9      0.23       2.58
    30       2 747 490    20.3      22.8      0.44       1.12
    100      9 158 300    66.6      32.7      1.17       loop ÷ four 2.04
    300      27 474 900   192       64.0      3.38       3.00
    1000     91 583 000   637       178       10.9       3.58
    the fixed price 14.4 ms · four processes faster from 100 passes, 9 158 300 additions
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
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const stops = computed(() => data.value?.passes ?? [])
const ready = computed(() => stops.value.length > 1)
const state = useDemoSync(`ProcessOverhead${props.syncId}`, { i: 0 })
const i = computed({
  get: () => Math.min(stops.value.length - 1, Math.max(0, state.i)),
  set: (v) => { state.i = Math.min(stops.value.length - 1, Math.max(0, Math.round(v))) },
})
const P = computed(() => stops.value[i.value])

// ---- how the numbers are written: a time as it prints, and the number that print stands for ----
const sigOf = (ms) => (ms < 1 ? 2 : 3)
const time = (ms) => fmt(ms, { sig: sigOf(ms), unit: 'ms' })
const printed = (ms) => Number(ms.toPrecision(sigOf(ms)))
const ratio = (a, b) => { const r = printed(a) / printed(b); return fmt(r, { digits: r >= 10 ? 0 : 2 }) }

const price = computed(() => stops.value[0].four_ms)
const faster = computed(() => stops.value.find((p) => p.four_ms < p.loop_ms) ?? null)

// ---- the bars ----
const box = usePlotBox()
const ax = useAxis(() => {
  const all = stops.value.flatMap((p) => [p.loop_ms, p.four_ms, p.array_ms])
  const lo = all.length ? 10 ** Math.floor(Math.log10(Math.min(...all))) : 0.001
  const hi = all.length ? 10 ** Math.ceil(Math.log10(Math.max(...all))) : 1000
  return {
    x: { min: lo, max: hi, log: true, label: 'time (ms)', format: (v) => fmt(v) },
    y: { min: 0, max: 1, ticks: [], label: false },
    margin: { l: 152, r: 20, t: 10 },
  }
}, box)
const CHW = 8.3                                       // the width of a character at 15.625 px, Figure Serif
const rows = computed(() => {
  const A = ax.value
  const p = P.value
  const list = [
    { key: 'loop', name: 'a Python loop', ms: p.loop_ms },
    { key: 'four', name: 'four processes', ms: p.four_ms },
    { key: 'array', name: 'one array operation', ms: p.array_ms },
  ]
  const band = A.box.h / list.length
  const barH = Math.min(34, band * 0.42)
  return list.map((r, n) => {
    const y = A.box.t + (n + 0.5) * band
    const x1 = A.x(r.ms)
    const text = time(r.ms)
    const inside = x1 + 8 + text.length * CHW > A.box.r - 4
    return { ...r, y, x1, barH, band, text, inside, tx: inside ? x1 - 8 : x1 + 8, anchor: inside ? 'end' : 'start' }
  })
})
// the fixed price, marked on the four-process row
const priceMark = computed(() => {
  const r = rows.value.find((q) => q.key === 'four')
  const x = ax.value.x(price.value)
  return { x, y1: r.y - r.barH / 2 - 9, y2: r.y + r.barH / 2 + 9, ty: r.y - r.barH / 2 - 15, text: `the fixed price, ${time(price.value)}` }
})

const readout = computed(() => {
  const p = P.value
  const slower = printed(p.four_ms) >= printed(p.loop_ms)
  const out = [
    { label: 'additions', value: fmt(p.additions) },
    slower
      ? { label: 'four processes ÷ loop', value: ratio(p.four_ms, p.loop_ms) }
      : { label: 'loop ÷ four processes', value: ratio(p.loop_ms, p.four_ms), tone: 'accent' },
    { label: 'the fixed price', value: time(price.value) },
  ]
  if (faster.value) out.push({ label: 'four are faster from', value: `${fmt(faster.value.passes)} passes`, note: `${fmt(faster.value.additions)} additions` })
  return out
})
const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
const dayText = (iso) => { const d = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso ?? ''); return d ? `${Number(d[3])} ${MONTHS[Number(d[2]) - 1]} ${d[1]}` : iso }
const machine = computed(() => {
  const m = data.value?.machine
  if (!m) return []
  const system = /\(([^)]+)\)\s*$/.exec(m.system ?? '')?.[1] ?? m.system
  const cpu = (m.cpu ?? '').replace(/\s+(\d+-Core\s+)?Processor$/, '')
  return [`${cpu}, ${m.logical_cores} logical cores`, system, `Python ${m.python}`, dayText(m.date)].filter(Boolean)
})
const label = computed(() => (ready.value ? `${fmt(P.value.passes)} passes over the rows: ${rows.value.map((r) => `${r.name} ${r.text}`).join(', ')}` : ''))
</script>

<template>
  <DemoFrame class="pov" :ready="ready" instruction="Give the processes more work and compare the two bars.">
    <template #plot>
      <div class="pov-left">
        <DemoPlot v-slot="{ id }" :box="box" :label="label">
          <template v-if="ax.ready && ready">
            <g v-for="r in rows" :key="r.key">
              <rect v-if="r.x1 - ax.box.l > 0.5" class="pov-bar" :class="`pov-${r.key}`" :x="ax.box.l" :y="r.y - r.barH / 2" :width="r.x1 - ax.box.l" :height="r.barH" />
              <text class="ixf-label pov-val" :class="{ inside: r.inside }" :x="r.tx" :y="r.y" :text-anchor="r.anchor" dy="0.35em">{{ r.text }}</text>
              <text class="ixf-label pov-name" :x="ax.box.l - 10" :y="r.y" text-anchor="end" dy="0.35em">{{ r.name }}</text>
            </g>
            <line class="pov-price" :x1="priceMark.x" :x2="priceMark.x" :y1="priceMark.y1" :y2="priceMark.y2" />
            <text class="dm-text-dim" :x="priceMark.x" :y="priceMark.ty" text-anchor="middle">{{ priceMark.text }}</text>
          </template>
          <DemoAxes :axis="ax" :clip="id" />
        </DemoPlot>
        <div v-if="machine.length" class="pov-machine data-verbatim">{{ machine.join(' · ') }}</div>
      </div>
    </template>

    <template #controls>
      <DemoSlider v-if="ready" v-model="i" label="passes over the rows" :min="0" :max="stops.length - 1" :step="1" :text="fmt(P.passes)" />
      <DemoButtons reset @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with pov-. */
.pov-left {
  display: grid;
  grid-template-rows: minmax(0, 1fr) auto;
  gap: 0.3rem;
  min-width: 0;
  min-height: 0;
}
.pov-bar.pov-loop { fill: var(--demo-c1); }
.pov-bar.pov-four { fill: var(--demo-c2); }
.pov-bar.pov-array { fill: var(--demo-c4); }    /* not c3: that is --demo-mark */
.pov-val { fill: var(--fg); }
.pov-val.inside { fill: var(--bg); }
.pov-name { fill: var(--fg); }
.pov-price { stroke: var(--fg); stroke-width: 1.4; stroke-dasharray: 3 3; }
.pov-machine { font-size: 0.85rem; line-height: 1.25; color: var(--dim); }
</style>
