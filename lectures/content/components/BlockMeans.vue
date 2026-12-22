<!--
  BlockMeans — the values of a file in the order they were measured, in blocks
  of neighbours, and the same values in a shuffled order: the scatter of the
  block means beside s ÷ √(block length), what independent values would give.

    <BlockMeans src="p9_michelson" field="speed" draws="p9_michelson_draws" :block="20"
                :reference="734.5" unit="km/s" y-label="speed − 299 000 (km/s)"
                :y-min="590" :y-max="1160" class="fig-fill mt-sm" />

  Props
    src, field   the data file and the key of its values, in the order measured
    draws        the file of stored orders, block `blocks`: { block, shuffles, orders,
                 rms, reach } (default: src + "_draws")
    block        the values per block (20); compared with the file's
    reference    a dashed line (734.5); yMin, yMax the axis of the left plot
    unit, yLabel, instruction, syncId

  Left: the values as dots against their place in the order, the block
  boundaries, each block's mean as a line with its number, the reference
  dashed. Right, on its own scale: the block means as dots, and two brackets
  about the mean of all values: ± the scatter of the block means (the colour
  of the means) and ± s ÷ √block (the first colour). "shuffle" shows the next
  of the stored orders; "as measured" the file's.

  Nothing is shuffled in the browser: the orders are the first three of 1000
  calls of numpy default_rng(2027).permutation(100) in
  figures/src/data2027/p9_09_uncertainty_of_a_measurement.py, which also gives
  the root mean square of the 1000 scatters and how many reach the measured one.

  Numbers checked (p9.json blocks.means, blocks.s_of_means, blocks.expected_scatter,
  slide42.shuffled_means, slide42.shuffled_scatter, slide42.shuffled_1000)
    as measured: 909.0, 856.0, 845.0, 820.5, 831.5; scatter 34.4 against s ÷ √20 = 17.7
    shuffle 1: 865.5, 872.5, 843.0, 827.0, 854.0; scatter 18.1
    shuffle 2: 866.0, 840.0, 856.5, 837.0, 862.5; scatter 13.2
    shuffle 3: 860.0, 848.5, 864.5, 847.0, 842.0; scatter 9.4
    1000 shuffled orders: typical scatter 17.4; as large as measured: 1
-->
<script setup>
import { computed, watchEffect } from 'vue'
import DemoFrame from './demo/DemoFrame.vue'
import DemoPlot from './demo/DemoPlot.vue'
import DemoAxes from './demo/DemoAxes.vue'
import DemoButtons from './demo/DemoButtons.vue'
import DemoReadout from './demo/DemoReadout.vue'
import { useData } from './demo/useData.js'
import { useDemoSync } from './demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep } from './demo/useAxis.js'
import { fmt } from './demo/fmt.js'
import { mean } from './demo/fits.js'
import { sd } from './demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, default: 'speed' },
  draws: { type: String, default: '' },
  block: { type: Number, default: 20 },
  reference: { type: Number, default: null },
  yMin: { type: Number, default: null },
  yMax: { type: Number, default: null },
  unit: { type: String, default: '' },
  yLabel: { type: String, default: '' },
  instruction: { type: String, default: 'Shuffle the order of the runs; compare the scatter.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const stored = useData(() => props.draws || `${props.src}_draws`)
const values = computed(() => data.value?.[props.field] ?? [])
const shuffles = computed(() => stored.value?.blocks ?? null)
const ready = computed(() => values.value.length > 1 && !!shuffles.value)
watchEffect(() => {
  if (shuffles.value && shuffles.value.block !== props.block) console.error(`[BlockMeans] the slide says blocks of ${props.block}; the stored numbers are for blocks of ${shuffles.value.block}`)
})

const state = useDemoSync(`BlockMeans${props.syncId}`, { order: 0 })   // 0: as measured; k: the k-th stored order
const nOrders = computed(() => shuffles.value.orders.length)
const blocksOf = (list) => {
  const out = []
  for (let i = 0; i + props.block <= list.length; i += props.block) out.push(mean(list.slice(i, i + props.block)))
  return out
}
const inOrder = (k) => (k ? shuffles.value.orders[k - 1].map((i) => values.value[i]) : values.value)
const shown = computed(() => inOrder(Math.min(state.order, nOrders.value)))
const blockMeans = computed(() => blocksOf(shown.value))
const scatter = computed(() => sd(blockMeans.value))
const xbar = computed(() => mean(values.value))
const expected = computed(() => sd(values.value) / Math.sqrt(props.block))
const measured = computed(() => sd(blocksOf(values.value)))

// ---- the values in order
const boxR = usePlotBox()
const axR = useAxis(() => {
  const n = values.value.length
  const ticks = [1]
  for (let t = props.block; t <= n; t += props.block) ticks.push(t)
  return {
    x: { min: 0, max: n + 1, ticks, step: props.block, minor: 4, label: state.order ? 'place in the shuffled order' : 'run, in the order of measuring' },
    y: { min: props.yMin ?? Math.min(...values.value) - 30, max: props.yMax ?? Math.max(...values.value) + 90, step: 100, minor: 2, label: props.yLabel },
  }
}, boxR)
const points = computed(() => shown.value.map((v, i) => ({ i, x: axR.value.x(i + 1), y: axR.value.y(v) })))
const lines = computed(() => blockMeans.value.map((m, b) => {
  const A = axR.value
  const lo = b * props.block + 0.5
  const hi = lo + props.block
  return { b, x1: A.x(lo + 0.6), x2: A.x(hi - 0.6), y: A.y(m), edge: b ? A.x(lo) : null, mid: A.x((lo + hi) / 2), text: fmt(m, { digits: 1 }) }
}))

// ---- the block means on their own scale, the same for every order
const boxM = usePlotBox()
const range = computed(() => {
  let lo = xbar.value - measured.value
  let hi = xbar.value + measured.value
  for (let k = 0; k <= nOrders.value; k++) for (const m of blocksOf(inOrder(k))) { lo = Math.min(lo, m); hi = Math.max(hi, m) }
  return { lo: Math.floor((lo - 6) / 10) * 10, hi: Math.ceil((hi + 14) / 10) * 10 }
})
const axM = useAxis(() => ({
  x: { min: 0, max: 1, ticks: [], label: 'block means' },
  y: { min: range.value.lo, max: range.value.hi, step: niceStep(range.value.hi - range.value.lo, 5), minor: 2, label: false },
  margin: { l: 46, r: 10 },
}), boxM)
const side = computed(() => {
  const A = axM.value
  const x = (f) => A.box.l + f * A.box.w
  const bracket = (f, half) => {
    const top = A.y(xbar.value + half)
    const bot = A.y(xbar.value - half)
    return { d: `M${x(f)} ${top.toFixed(1)}V${bot.toFixed(1)}M${x(f) - 5} ${top.toFixed(1)}h10M${x(f) - 5} ${bot.toFixed(1)}h10`, x: x(f), top }
  }
  return {
    dots: blockMeans.value.map((m, b) => ({ b, x: x(0.5), y: A.y(m) })),
    mean: A.y(xbar.value),
    scatter: bracket(0.24, scatter.value),
    expected: bracket(0.8, expected.value),
  }
})

const buttons = [{ id: 'measured', label: 'as measured' }, { id: 'shuffle', label: 'shuffle' }]
function press(id) {
  state.order = id === 'measured' ? 0 : (state.order % nOrders.value) + 1
}
const num = (v) => fmt(v, { digits: 1 })
const readout = computed(() => [
  { wide: state.order ? `order: shuffled, ${state.order} of ${nOrders.value}` : 'order: as measured' },
  { label: 'scatter of the block means', value: num(scatter.value), unit: props.unit, tone: 'mean' },
  { label: `independent runs: *s* ÷ √${fmt(props.block)}`, value: num(expected.value), unit: props.unit, tone: 'accent' },
  { label: `${fmt(shuffles.value.shuffles)} shuffled orders: typical`, value: num(shuffles.value.rms), unit: props.unit },
  { label: `of them, as large as ${num(measured.value)}`, value: fmt(shuffles.value.reach) },
])
const label = computed(() => (ready.value ? `the ${values.value.length} values ${state.order ? 'in a shuffled order' : 'in the order measured'}, in blocks of ${props.block}: the block means scatter by ${num(scatter.value)}` : ''))
</script>

<template>
  <DemoFrame class="bkm" :ready="ready" cols="1fr 0.42fr" side="17.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="boxR" :label="label">
        <g v-if="axR.ready" :clip-path="`url(#${id})`">
          <template v-for="l in lines" :key="'e' + l.b">
            <line v-if="l.edge != null" class="bkm-edge" :x1="l.edge" :x2="l.edge" :y1="axR.box.t" :y2="axR.box.b" />
          </template>
          <template v-if="reference != null">
            <line class="dm-ref" :x1="axR.box.l" :x2="axR.box.r" :y1="axR.y(reference)" :y2="axR.y(reference)" />
            <text class="dm-text-dim dm-halo" :x="axR.box.r - 8" :y="axR.y(reference) + 17" text-anchor="end">reference {{ fmt(reference, { digits: 1 }) }}</text>
          </template>
          <circle v-for="p in points" :key="p.i" class="dm-point" :cx="p.x" :cy="p.y" r="2.9" />
          <g v-for="l in lines" :key="'m' + l.b">
            <line class="bkm-mean" :x1="l.x1" :x2="l.x2" :y1="l.y" :y2="l.y" />
            <text class="bkm-text ixf-text dm-halo" :x="l.mid" :y="axR.box.t + 19" text-anchor="middle">{{ l.text }}</text>
          </g>
        </g>
        <DemoAxes :axis="axR" :clip="id" />
      </DemoPlot>
      <DemoPlot v-slot="{ id }" :box="boxM" :label="`the block means and two brackets: their scatter ${num(scatter)} and ${num(expected)} for independent runs`">
        <g v-if="axM.ready" :clip-path="`url(#${id})`">
          <line class="dm-ref-solid" :x1="axM.box.l" :x2="axM.box.r" :y1="side.mean" :y2="side.mean" />
          <path class="bkm-scatter" :d="side.scatter.d" />
          <path class="bkm-expected" :d="side.expected.d" />
          <circle v-for="d in side.dots" :key="d.b" class="bkm-dot" :cx="d.x" :cy="d.y" r="4.2" />
          <text class="bkm-text ixf-text dm-halo" :x="side.scatter.x" :y="side.scatter.top - 8" text-anchor="middle">± {{ num(scatter) }}</text>
          <text class="dm-text-accent dm-halo" :x="side.expected.x" :y="side.expected.top - 8" text-anchor="middle">± {{ num(expected) }}</text>
        </g>
        <DemoAxes :axis="axM" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons label="order" :buttons="buttons" :active="state.order ? 'shuffle' : 'measured'" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.bkm-edge { stroke: var(--dim); stroke-width: 0.8; }
.bkm-mean { stroke: var(--demo-c4); stroke-width: 2.8; }
.bkm-text { fill: var(--demo-c4); }
.bkm-dot { fill: var(--demo-c4); stroke: var(--bg); stroke-width: 1.5; }
.bkm-scatter { fill: none; stroke: var(--demo-c4); stroke-width: 2; }
.bkm-expected { fill: none; stroke: var(--demo-c1); stroke-width: 2; }
.bkm :deep(.demo-tone-mean) { color: var(--demo-c4); }
</style>
