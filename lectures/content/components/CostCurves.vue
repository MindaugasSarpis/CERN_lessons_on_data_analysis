<!--
  CostCurves — how the steps of three algorithms grow with the length N of
  the list: a scan (N), merge sort (N log₂ N) and selection sort, which
  compares all pairs (N (N − 1) ÷ 2), on logarithmic or linear axes.

    <CostCurves src="p6_cost" :n-min="8" :n-max="133041" class="fig-fill mt-sm" />

  Props
    src      the data file: n_min, n_max, presets [N], rows { N: [N, N log₂ N
             rounded, pairs, N²] }, counted { merge [[N, comparisons]],
             selection [[N, comparisons]] }
    nMin     the smallest N (default: the file's n_min)
    nMax     the largest N (default: the file's n_max)
    linear   linear axes at the opening (default: logarithmic)
    n        the N shown first (default: nMin)
    syncId   a suffix for a second copy on one slide

  Both axes run a little past nMin, nMax and the largest count, so that the
  marks at the ends stand clear of the frame.

  The slider moves in whole steps of a logarithmic travel and N follows from
  it; a preset sets N exactly. The curves come from the three expressions; at
  every preset the values computed here are compared with the file's rows (an
  error in the console on a difference). The open dots are the comparisons
  counted by the sorts of the slides: selection sort's lie on the pairs
  curve, merge sort's under N log₂ N. The readout gives each count and how
  many times it grew from the N shown before the last preset (after a step
  up; after a step down the column is empty).

  Numbers checked (data2027/p6_cost.json; p6.json cost_presets, cost_ratio_*)
    8: 8, 24, 28 (N² 64)                 1000: 1000, 9966, 499 500
    2000: 2000, 21 932, 1 999 000; from 1000: × 2, 2.2, 4.0
    10 000: 10 000, 132 877, 49 995 000; from 1000: × 10, 13.3, 100
    133 041: 133 041, 2 264 559, 8 849 887 320 (N² 17 699 907 681); from
      10 000: × 13.3, 17.0, 177
    counted: selection 28, 120, 496 at 8, 16, 32; merge 15, 42, 116 and
      2 096 728 at 133 041 (under 2 264 559)
    the slider's ends: 8 and 133 041; its middle: 1032
-->
<script setup>
import { computed, watch } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, pow10 } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  nMin: { type: Number, default: null },
  nMax: { type: Number, default: null },
  linear: { type: Boolean, default: false },
  n: { type: Number, default: null },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
// n: 0 stands for the smallest N; from: the N shown before the last preset (0: none yet)
const state = useDemoSync(`CostCurves${props.syncId}`, { n: props.n ?? 0, from: 0, linear: props.linear })
const ready = computed(() => !!data.value)

const lo = computed(() => props.nMin ?? data.value.n_min)
const hi = computed(() => props.nMax ?? data.value.n_max)
const N = computed(() => Math.min(hi.value, Math.max(lo.value, state.n || lo.value)))

const CURVES = [
  { id: 'scan', cls: 'cc-scan', row: '*N*', legend: 'a scan: *N*', f: (n) => n },
  { id: 'merge', cls: 'cc-merge', row: '*N* log_2 *N*', legend: 'merge sort: *N* log_2 *N*', f: (n) => n * Math.log2(n), round: true },
  { id: 'pairs', cls: 'cc-pairs', row: 'all pairs', legend: 'selection sort, all pairs: *N* (*N* − 1) ÷ 2', f: (n) => (n * (n - 1)) / 2 },
]
const valueOf = (c, n) => (c.round ? Math.round(c.f(n)) : c.f(n))

// the file's rows against the three expressions
watch(data, (d) => {
  if (!d) return
  for (const [n, row] of Object.entries(d.rows)) {
    const mine = [...CURVES.map((c) => valueOf(c, Number(n))), Number(n) ** 2]
    if (JSON.stringify(mine) !== JSON.stringify(row)) console.error(`[CostCurves] N = ${n}: ${mine.join(', ')} computed, ${row.join(', ')} in ${props.src}.json`)
  }
}, { immediate: true })

// ---- the slider: whole steps of a logarithmic travel --------------------------------------------
const STEPS = 200
const nAt = (s) => (s <= 0 ? lo.value : s >= STEPS ? hi.value : Math.round(lo.value * (hi.value / lo.value) ** (s / STEPS)))
const stepOf = (n) => Math.round((STEPS * Math.log(n / lo.value)) / Math.log(hi.value / lo.value))
const travel = computed({
  get: () => (ready.value ? stepOf(N.value) : 0),
  set: (s) => { if (s !== stepOf(N.value)) state.n = nAt(s) },
})
function press(id) {
  if (id === 'linear') { state.linear = !state.linear; return }
  if (id !== N.value) { state.from = N.value < id ? N.value : 0; state.n = id }   // the × column only for a step up
}
const presets = computed(() => (data.value?.presets ?? []).filter((p) => p >= lo.value && p <= hi.value).map((p) => ({ id: p, label: fmt(p) })))

const times = (now, before) => {
  const r = now / before
  return fmt(r, { digits: Number.isInteger(r) || r >= 100 ? 0 : 1 })
}
const table = computed(() => CURVES.map((c) => ({
  id: c.id,
  cls: c.cls,
  row: c.row,
  steps: fmt(valueOf(c, N.value)),
  times: state.from ? times(valueOf(c, N.value), valueOf(c, state.from)) : '',
})))

// ---- the plot ----------------------------------------------------------------------------------
const box = usePlotBox()
const most = computed(() => (hi.value * (hi.value - 1)) / 2)           // the largest count: all pairs at nMax
const ROOM = 1.5                                                        // the logarithmic N axis runs this factor past nMin and nMax
const ax = useAxis(() => {
  if (!ready.value) return { x: { min: 0, max: 1 }, y: { min: 0, max: 1 } }
  if (state.linear) {
    const unit = 10 ** Math.floor(Math.log10(most.value))
    const step = 10 ** Math.floor(Math.log10(hi.value)) / 2
    const part = step / 5                                               // the N axis ends on the first minor mark past nMax
    return {
      x: { min: 0, max: (Math.floor(hi.value / part) + 1) * part, step, minor: 5, label: '*N*' },
      y: { min: 0, max: Math.ceil((1.05 * most.value) / unit) * unit, step: 2 * unit, minor: 2, format: (v) => fmt(v / unit), label: `steps (${pow10(Math.round(Math.log10(unit)))})` },
    }
  }
  return {
    x: { min: lo.value / ROOM, max: hi.value * ROOM, log: true, label: '*N*' },
    y: { min: 1, max: 10 ** Math.ceil(Math.log10(2 * most.value)), log: true, every: 2, label: 'steps' },
  }
}, box)
const paths = computed(() => {
  if (!ready.value || !ax.value.ready) return []
  const A = ax.value
  const PIECES = 140
  return CURVES.map((c) => {
    let d = ''
    for (let i = 0; i <= PIECES; i++) {
      const n = state.linear ? lo.value + ((hi.value - lo.value) * i) / PIECES : lo.value * (hi.value / lo.value) ** (i / PIECES)
      d += `${i ? 'L' : 'M'}${A.x(n).toFixed(1)} ${A.y(c.f(n)).toFixed(1)}`
    }
    return { ...c, d, cx: A.x(N.value), cy: A.y(c.f(N.value)) }
  })
})
// the marker at N: from the axis up to the highest of the three dots, so that it stays out of the legend
const markTop = computed(() => Math.min(...paths.value.map((p) => p.cy)))
const counted = computed(() => {
  if (!ready.value || !ax.value.ready) return []
  const A = ax.value
  const dots = (list, cls) => list.filter(([n]) => n >= lo.value && n <= hi.value).map(([n, v]) => ({ key: `${cls}${n}`, cls, cx: A.x(n), cy: A.y(v) }))
  return [...dots(data.value.counted.selection, 'cc-pairs'), ...dots(data.value.counted.merge, 'cc-merge')]
})
const legend = computed(() => {
  const A = ax.value
  return { x: A.box.l + 14, y: A.box.t + 20 }
})
const label = computed(() => (ready.value ? `steps against N on ${state.linear ? 'linear' : 'logarithmic'} axes, N = ${fmt(N.value)}` : ''))
</script>

<template>
  <DemoFrame class="cc" :ready="ready" side="18.5rem" instruction="Move N or press a preset. Then switch to linear axes.">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <g v-if="ax.ready && ready" :clip-path="`url(#${id})`">
          <line v-if="paths.length" class="dm-ref" :x1="ax.x(N)" :x2="ax.x(N)" :y1="markTop" :y2="ax.box.b" />
          <path v-for="p in paths" :key="p.id" class="cc-line" :class="p.cls" :d="p.d" />
          <circle v-for="c in counted" :key="c.key" class="cc-open" :class="c.cls" :cx="c.cx" :cy="c.cy" r="4.5" />
        </g>
        <g v-if="ax.ready && ready">
          <g v-for="(c, i) in CURVES" :key="c.id">
            <path class="cc-line" :class="c.cls" :d="`M${legend.x} ${legend.y + i * 19 - 4}h22`" />
            <text class="dm-text" :x="legend.x + 30" :y="legend.y + i * 19"><DemoSym svg :text="c.legend" /></text>
          </g>
          <circle class="cc-open cc-key" :cx="legend.x + 11" :cy="legend.y + 3 * 19 - 4" r="4.5" />
          <text class="dm-text-dim" :x="legend.x + 30" :y="legend.y + 3 * 19">comparisons counted</text>
        </g>
        <DemoAxes :axis="ax" :clip="id" />
        <!-- outside the clip: on linear axes two of the three stand on the floor line -->
        <g v-if="ax.ready && ready">
          <circle v-for="p in paths" :key="`d${p.id}`" class="cc-dot" :class="p.cls" :cx="p.cx" :cy="p.cy" r="5.5" />
        </g>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="travel" label="*N*" :min="0" :max="STEPS" :step="1" :text="fmt(N)" />
      <DemoButtons :buttons="presets" :active="N" @press="press" />
      <DemoButtons :buttons="[{ id: 'linear', label: 'linear axes' }]" :active="state.linear ? 'linear' : null" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout>
        <table class="demo-table">
          <thead>
            <tr><th /><th>steps</th><th>{{ state.from ? `× from ${fmt(state.from)}` : '\u00a0' }}</th></tr>
          </thead>
          <tbody>
            <tr v-for="r in table" :key="r.id">
              <td :class="r.cls"><DemoSym :text="r.row" /></td><td>{{ r.steps }}</td><td>{{ r.times }}</td>
            </tr>
          </tbody>
        </table>
        <span class="demo-row-label"><DemoSym text="*N*^2" /></span>
        <span class="demo-row-value">{{ fmt(N * N) }}</span>
        <div class="demo-row-note">the pairs are half of it</div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.cc-line { fill: none; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
.cc-line.cc-scan { stroke: var(--demo-c2); }
.cc-line.cc-merge { stroke: var(--demo-c4); }
.cc-line.cc-pairs { stroke: var(--demo-c6); }
.cc-dot { stroke: var(--bg); stroke-width: 1.5; }
.cc-dot.cc-scan { fill: var(--demo-c2); }
.cc-dot.cc-merge { fill: var(--demo-c4); }
.cc-dot.cc-pairs { fill: var(--demo-c6); }
.cc-open { fill: var(--bg); stroke-width: 1.5; }
.cc-open.cc-merge { stroke: var(--demo-c4); }
.cc-open.cc-pairs { stroke: var(--demo-c6); }
.cc-open.cc-key { stroke: var(--dim); }
.cc .demo-table td.cc-scan,
.cc .demo-table td.cc-scan :deep(.dm-i) { color: var(--demo-c2); }
.cc .demo-table td.cc-merge,
.cc .demo-table td.cc-merge :deep(.dm-i) { color: var(--demo-c4); }
.cc .demo-table td.cc-pairs { color: var(--demo-c6); }
.cc .demo-table { margin-bottom: 0.35rem; }
</style>
