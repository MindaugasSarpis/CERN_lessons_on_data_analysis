<!--
  IntervalCoverage — what "± one standard error" claims: of many intervals
  mean ± s ÷ √n, each built from its own n draws, how many hold the mean the
  draws come from.

    <IntervalCoverage src="p9_michelson" draws="p9_michelson_draws" :n="20" :per-set="50"
                      :levels="[1, 2]" unit="km/s" y-label="mean of 20 draws − 299 000 (km/s)"
                      class="fig-fill mt-sm" />

  Props
    src, field   the data file and the key of its values ("speed"): x̄ and s come from them
    draws        the file of stored draws, block `intervals20`: { n, sums10 }, the
                 sum ÷ 10 of each of 2000 draws of n values, each value put back
    n            the values per mean (20); compared with the file's n
    perSet       the intervals shown at a time (50)
    levels       the half-widths offered, in standard errors ([1, 2])
    yMin, yMax   the axis of the means (750 to 950)
    unit, yLabel, instruction, syncId

  Left: the intervals of the set shown, mean ± half-width, the line at x̄; an
  interval that holds x̄ (|mean − x̄| ≤ half-width) in the text colour, one
  that does not in --warn. Right: one dot per set seen so far at its count of
  intervals that hold, equal counts side by side, the set shown ringed; a
  dashed line at perSet × the Gaussian share. "next 50" shows the next set,
  "all 2000" counts every set. Nothing is drawn at random in the browser: the
  means are those of figures/src/data2027/p9_09_uncertainty_of_a_measurement.py
  (numpy default_rng(2027).choice(speed, size=(2000, 20))), the draws behind
  the figure viz_p09_intervals.

  Numbers checked (p9.json slide39.hold, per_set_1, per_set_2, running_1,
  running_2, set_ranges, gauss_expected; blocks.expected_scatter)
    ± 1 (17.7 km/s): sets 40, 35, 35, 36, 33, 34, 30, 35 …; so far 75 of 100;
      all: 1368 of 2000, 68.4%; sets from 27 to 42; Gaussian 68.3%, 34.1 of 50
    ± 2 (35.3 km/s): first set 49 of 50; 97 of 100; all: 1923 of 2000, 96.2%;
      sets from 43 to 50; Gaussian 95.4%, 47.7 of 50
-->
<script setup>
import { computed, watchEffect } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { mean } from 'slidev-addon-course/demo/fits.js'
import { gaussArea, sd } from 'slidev-addon-course/demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, default: 'speed' },
  draws: { type: String, default: '' },
  n: { type: Number, default: 20 },
  perSet: { type: Number, default: 50 },
  levels: { type: Array, default: () => [1, 2] },
  yMin: { type: Number, default: 750 },
  yMax: { type: Number, default: 950 },
  unit: { type: String, default: '' },
  yLabel: { type: String, default: '' },
  instruction: { type: String, default: 'Draw 50 more; then widen to ± 2 standard errors.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const stored = useData(() => props.draws || `${props.src}_draws`)
const values = computed(() => data.value?.[props.field] ?? [])
const block = computed(() => stored.value?.intervals20 ?? null)
const ready = computed(() => values.value.length > 1 && !!block.value)
watchEffect(() => {
  if (block.value && block.value.n !== props.n) console.error(`[IntervalCoverage] the slide says ${props.n} draws per mean; the stored means are of ${block.value.n}`)
})
const xbar = computed(() => mean(values.value))
const se = computed(() => sd(values.value) / Math.sqrt(block.value.n))
const means = computed(() => block.value.sums10.map((v) => (v * 10) / block.value.n))
const nSets = computed(() => Math.floor(means.value.length / props.perSet))

const state = useDemoSync(`IntervalCoverage${props.syncId}`, { set: 0, seen: 1, level: props.levels[0] })
const half = computed(() => state.level * se.value)
const holds = computed(() => means.value.map((m) => Math.abs(m - xbar.value) <= half.value))
const perSetHold = computed(() => {
  const out = []
  for (let k = 0; k < nSets.value; k++) {
    let c = 0
    for (let i = 0; i < props.perSet; i++) if (holds.value[k * props.perSet + i]) c += 1
    out.push(c)
  }
  return out
})
const seen = computed(() => Math.min(nSets.value, Math.max(state.seen, state.set + 1)))
const soFar = computed(() => perSetHold.value.slice(0, seen.value).reduce((a, b) => a + b, 0))
const gauss = computed(() => gaussArea(state.level))

// ---- the intervals of the set shown
const boxI = usePlotBox()
const axI = useAxis(() => ({
  x: { min: 0, max: props.perSet + 1, ticks: [1, 10, 20, 30, 40, 50].filter((t) => t <= props.perSet), minor: 0, label: `repetition, set ${state.set + 1} of ${nSets.value}` },
  y: { min: props.yMin, max: props.yMax, step: 50, minor: 5, label: props.yLabel },
}), boxI)
const bars = computed(() => {
  const A = axI.value
  const from = state.set * props.perSet
  return means.value.slice(from, from + props.perSet).map((m, i) => ({
    i, x: A.x(i + 1), y: A.y(m), lo: A.y(m - half.value), hi: A.y(m + half.value), hold: holds.value[from + i],
  }))
})

// ---- one dot per set at its count
const boxC = usePlotBox()
const countRange = computed(() => {
  // the axis holds the counts of every set at every level offered, so it stays when the level changes
  let lo = props.perSet
  for (const level of props.levels) {
    const h = level * se.value
    for (let k = 0; k < nSets.value; k++) {
      let c = 0
      for (let i = 0; i < props.perSet; i++) if (Math.abs(means.value[k * props.perSet + i] - xbar.value) <= h) c += 1
      lo = Math.min(lo, c)
    }
  }
  return { lo: Math.floor((lo - 1) / 5) * 5, hi: props.perSet }
})
const axC = useAxis(() => ({
  x: { min: 0, max: 1, ticks: [], label: 'sets so far' },
  y: { min: countRange.value.lo, max: countRange.value.hi + 2, step: 5, minor: 5, label: `intervals of ${props.perSet} that hold ${fmt(xbar.value, { digits: 1 })}` },
  margin: { r: 10 },
}), boxC)
const dots = computed(() => {
  const A = axC.value
  const counts = perSetHold.value.slice(0, seen.value)
  const most = new Map()
  for (const c of perSetHold.value) most.set(c, (most.get(c) ?? 0) + 1)
  const widest = Math.max(1, ...most.values())
  const step = Math.min(7.4, (A.box.w - 12) / widest)
  const at = new Map()
  return counts.map((c, k) => {
    const j = at.get(c) ?? 0
    at.set(c, j + 1)
    return { k, x: A.box.l + 8 + j * step, y: A.y(c), now: k === state.set }
  })
})
const expected = computed(() => ({ y: axC.value.y(props.perSet * gauss.value), text: fmt(props.perSet * gauss.value, { digits: 1 }) }))

const actions = computed(() => [
  { id: 'next', label: `next ${fmt(props.perSet)}` },
  { id: 'all', label: `all ${fmt(means.value.length)}` },
])
const levelButtons = computed(() => props.levels.map((l) => ({ id: `level-${l}`, label: `± ${fmt(l)}`, level: l })))
function act(id) {
  if (id === 'all') state.seen = nSets.value
  else {
    state.set = (state.set + 1) % nSets.value
    state.seen = Math.max(state.seen, state.set + 1)
  }
}
function setLevel(id) { state.level = levelButtons.value.find((b) => b.id === id).level }
const pct = (a, b) => fmt((100 * a) / b, { digits: 1, unit: '%' })
const readout = computed(() => [
  { label: `half-width, ${fmt(state.level)} × *s* ÷ √${fmt(block.value.n)}`, value: fmt(half.value, { digits: 1 }), unit: props.unit },
  { label: `this set, ${state.set + 1} of ${nSets.value}: hold`, value: `${perSetHold.value[state.set]} of ${props.perSet}` },
  { label: `so far, of ${fmt(seen.value * props.perSet)}: hold`, value: `${fmt(soFar.value)}, ${pct(soFar.value, seen.value * props.perSet)}`, tone: 'accent' },
  { label: `a Gaussian within ± ${fmt(state.level)}`, value: fmt(100 * gauss.value, { digits: 1, unit: '%' }), tone: 'dim' },
])
const label = computed(() => (ready.value ? `${props.perSet} means of ${props.n} draws, each with an interval of plus or minus ${fmt(half.value, { digits: 1 })}: ${perSetHold.value[state.set]} hold ${fmt(xbar.value, { digits: 1 })}` : ''))
</script>

<template>
  <DemoFrame class="icv" :ready="ready" cols="1fr 0.44fr" side="17.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="boxI" :label="label">
        <g v-if="axI.ready" :clip-path="`url(#${id})`">
          <line class="icv-mean" :x1="axI.box.l" :x2="axI.box.r" :y1="axI.y(xbar)" :y2="axI.y(xbar)" />
          <g v-for="b in bars" :key="b.i" :class="b.hold ? 'icv-hold' : 'icv-miss'">
            <line :x1="b.x" :x2="b.x" :y1="b.lo" :y2="b.hi" />
            <line :x1="b.x - 2.4" :x2="b.x + 2.4" :y1="b.lo" :y2="b.lo" />
            <line :x1="b.x - 2.4" :x2="b.x + 2.4" :y1="b.hi" :y2="b.hi" />
            <circle :cx="b.x" :cy="b.y" r="2.3" />
          </g>
          <text class="icv-meantext ixf-text dm-halo" :x="axI.box.r - 8" :y="axI.box.t + 17" text-anchor="end">{{ fmt(xbar, { digits: 1 }) }}, the mean of the {{ fmt(values.length) }}</text>
        </g>
        <DemoAxes :axis="axI" :clip="id" />
      </DemoPlot>
      <DemoPlot v-slot="{ id }" :box="boxC" :label="`one dot per set at the number of its intervals that hold the mean; ${seen} of ${nSets} sets`">
        <g v-if="axC.ready" :clip-path="`url(#${id})`">
          <line class="icv-expected" :x1="axC.box.l" :x2="axC.box.r" :y1="expected.y" :y2="expected.y" />
          <circle v-for="d in dots" :key="d.k" :class="d.now ? 'icv-now' : 'icv-set'" :cx="d.x" :cy="d.y" :r="d.now ? 3.6 : 3" />
          <text class="dm-text-accent dm-halo" :x="axC.box.r - 6" :y="axC.box.b - 9" text-anchor="end">Gaussian: {{ expected.text }}</text>
        </g>
        <DemoAxes :axis="axC" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="actions" :active="seen === nSets ? 'all' : null" @press="act" />
      <DemoButtons label="standard errors" :buttons="levelButtons" :active="`level-${state.level}`" reset @press="setLevel" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.icv-mean { stroke: var(--demo-c4); stroke-width: 2; }
.icv-meantext { fill: var(--demo-c4); }
.icv-hold line { stroke: var(--fg); stroke-width: 1.4; }
.icv-hold circle { fill: var(--fg); }
.icv-miss line { stroke: var(--warn); stroke-width: 1.4; }
.icv-miss circle { fill: var(--warn); }
.icv-expected { stroke: var(--demo-c1); stroke-width: 1.4; stroke-dasharray: 5 4; }
.icv-set { fill: var(--fg-2); stroke: var(--bg); stroke-width: 1; }
.icv-now { fill: var(--bg); stroke: var(--demo-c1); stroke-width: 2; }
</style>
