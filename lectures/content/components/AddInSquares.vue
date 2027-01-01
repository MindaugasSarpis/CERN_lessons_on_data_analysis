<!--
  AddInSquares — two independent uncertainties add in squares: the long side
  of a right-angled triangle beside the spread of 2000 stored sums.

    <AddInSquares src="p9_normal_draws" :sigma1="3" :sigma2="4"
                  :presets="[[1, 1], [79, 79], [10, 1]]" :draws="2000" :seed="2027"
                  class="fig-fill mt-sm" />

  Props
    src        the data file: { seed, draws, z1, z2 }, two lists of standard normal draws
    sigma1, sigma2   the two uncertainties shown first (reset returns to them)
    presets    the buttons, pairs [σ₁, σ₂]
    draws, seed   what the slide says the file holds (2000, 2027); a mismatch is a console error
    sigmaMax   the sliders run from 1 to this (100)
    instruction, syncId

  Nothing is drawn at random in the browser: first deviation = σ₁ × z1,
  second = σ₂ × z2, with z1 and z2 the stored draws of
  figures/src/data2027/p9_09_uncertainty_of_a_measurement.py (numpy
  default_rng(2027), four decimals; the largest |z| is 4.23).

  Left: the triangle with sides σ₁ and σ₂ (second colour) and its long side
  (third colour), the same px per unit on both sides, so with 100 and 1 it is
  as flat as the numbers say; the long side's number stands off the line on
  its outer side at every shape. Right: the histograms of
  the first deviation, the second deviation and their sum in three rows on one
  axis, ± 4.3 long sides wide, each row scaled to its own tallest bar; under
  each, a bracket of ± its spread with the number, clear of the ticks of the
  axis below.

  Numbers checked (p9.json slide32.stored_spreads, slide32.presets, slide33.sqrt_3_4)
    3 and 4:   long side 5.00, sums 5.03, plain sum 7 (first 3.03, second 4.00)
    1 and 1:   1.41, sums 1.42, 2
    79 and 79: 111.7, sums 112.5, 158
    10 and 1:  10.05, sums 10.16, 11
-->
<script setup>
import { computed, watchEffect } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { bin, sd } from 'slidev-addon-course/demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  sigma1: { type: Number, default: 3 },
  sigma2: { type: Number, default: 4 },
  presets: { type: Array, default: () => [] },
  draws: { type: Number, default: null },
  seed: { type: Number, default: null },
  sigmaMax: { type: Number, default: 100 },
  instruction: { type: String, default: 'Set two uncertainties; compare the long side with the sums.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!(data.value?.z1?.length && data.value.z2?.length === data.value.z1.length))
watchEffect(() => {
  const d = data.value
  if (d && ((props.draws != null && props.draws !== d.draws) || (props.seed != null && props.seed !== d.seed)))
    console.error(`[AddInSquares] the slide says ${props.draws} draws, seed ${props.seed}; ${props.src}.json holds ${d.draws}, seed ${d.seed}`)
})

const state = useDemoSync(`AddInSquares${props.syncId}`, { s1: props.sigma1, s2: props.sigma2 })
const s1 = computed({ get: () => state.s1, set: (v) => { state.s1 = v } })
const s2 = computed({ get: () => state.s2, set: (v) => { state.s2 = v } })
const long = computed(() => Math.hypot(state.s1, state.s2))
const num = (v) => fmt(v, { digits: v >= 100 ? 1 : 2 })

// ---- the triangle
const boxT = usePlotBox()
const tri = computed(() => {
  const m = { l: 70, r: 22, t: 30, b: 38 }
  const w = Math.max(1, boxT.w - m.l - m.r)
  const h = Math.max(1, boxT.h - m.t - m.b)
  const u = Math.min(w / state.s1, h / state.s2)
  const a = state.s1 * u
  const b = state.s2 * u
  const ox = m.l + (w - a) / 2
  const oy = m.t + h - (h - b) / 2
  const q = Math.min(9, a, b)
  // the long side's number: 12 px off its middle, on the side away from the right angle
  const len = Math.hypot(a, b) || 1
  const nx = b / len
  const ny = a / len
  const lx = ox + a / 2 + 12 * nx
  const ly = oy - b / 2 - 12 * ny + 5 * (1 - ny)
  return { ox, oy, a, b, q, lx, ly, show: boxT.w > 0 && boxT.h > 0 }
})

// ---- the three histograms
const BINS = 43
const HALF = 4.3
const rowsData = computed(() => {
  const d = data.value
  const first = d.z1.map((v) => state.s1 * v)
  const second = d.z2.map((v) => state.s2 * v)
  const sum = first.map((v, i) => v + second[i])
  const L = long.value
  const w = (2 * HALF * L) / BINS
  return [
    { id: 'first', name: 'first deviation', values: first },
    { id: 'second', name: 'second deviation', values: second },
    { id: 'sum', name: 'their sum', values: sum },
  ].map((r) => ({ ...r, spread: sd(r.values), counts: bin(r.values, -HALF * L, w, BINS), width: w }))
})
const boxH = usePlotBox()
const ax = useAxis(() => {
  const L = long.value
  return {
    x: { min: -HALF * L, max: HALF * L, step: niceStep(2 * HALF * L, 6), minor: 2, label: 'deviation' },
    y: { min: 0, max: 1, ticks: [], label: false },
    margin: { l: 14 },
  }
}, boxH)
const rows = computed(() => {
  const A = ax.value
  const L = long.value
  const rowH = A.box.h / 3
  return rowsData.value.map((r, i) => {
    const top = A.box.t + i * rowH
    const base = top + rowH - 26
    const tall = rowH - 26 - 8
    const peak = Math.max(1, ...r.counts)
    let d = ''
    r.counts.forEach((c, k) => {
      if (!c) return
      const x0 = A.x(-HALF * L + k * r.width)
      const x1 = A.x(-HALF * L + (k + 1) * r.width)
      d += `M${x0.toFixed(1)} ${base.toFixed(1)}V${(base - (tall * c) / peak).toFixed(1)}H${x1.toFixed(1)}V${base.toFixed(1)}`
    })
    const y = base + 10
    const xa = A.x(-r.spread)
    const xb = A.x(r.spread)
    return {
      id: r.id, name: r.name, top, base, bars: d, y, xb,
      bracket: `M${xa.toFixed(1)} ${y}H${xb.toFixed(1)}M${xa.toFixed(1)} ${y - 4}v8M${xb.toFixed(1)} ${y - 4}v8`,
      text: `± ${num(r.spread)}`,
    }
  })
})
const sumSpread = computed(() => rowsData.value[2].spread)

const buttons = computed(() => props.presets.map(([a, b]) => ({ id: `${a}-and-${b}`, label: `${fmt(a)} and ${fmt(b)}`, a, b })))
const active = computed(() => buttons.value.find((p) => p.a === state.s1 && p.b === state.s2)?.id ?? null)
function preset(id) {
  const p = buttons.value.find((q) => q.id === id)
  state.s1 = p.a
  state.s2 = p.b
}
const readout = computed(() => [
  { label: 'long side, √(*σ*_1² + *σ*_2²)', value: num(long.value), tone: 'out' },
  { label: `spread of the ${fmt(data.value.draws)} sums`, value: num(sumSpread.value), tone: 'out' },
  { label: 'plain sum, *σ*_1 + *σ*_2', value: fmt(state.s1 + state.s2), tone: 'dim' },
])
</script>

<template>
  <DemoFrame class="ais" :ready="ready" cols="1fr 1.35fr" side="17.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="boxT" :label="`a right-angled triangle with sides ${fmt(state.s1)} and ${fmt(state.s2)}: the long side is ${num(long)}`">
        <g v-if="tri.show">
          <path v-if="tri.q >= 6" class="ais-corner" :d="`M${tri.ox + tri.q} ${tri.oy}v${-tri.q}h${-tri.q}`" />
          <line class="ais-side" :x1="tri.ox" :y1="tri.oy" :x2="tri.ox + tri.a" :y2="tri.oy" />
          <line class="ais-side" :x1="tri.ox" :y1="tri.oy" :x2="tri.ox" :y2="tri.oy - tri.b" />
          <line class="ais-long" :x1="tri.ox" :y1="tri.oy - tri.b" :x2="tri.ox + tri.a" :y2="tri.oy" />
          <text class="ais-in ixf-text" :x="tri.ox + tri.a / 2" :y="tri.oy + 22" text-anchor="middle"><DemoSym svg :text="`*σ*_1 = ${fmt(state.s1)}`" /></text>
          <text class="ais-in ixf-text" :x="tri.ox - 9" :y="tri.oy - tri.b / 2 + 5" text-anchor="end"><DemoSym svg :text="`*σ*_2 = ${fmt(state.s2)}`" /></text>
          <text class="ais-out ixf-text dm-halo" :x="tri.lx" :y="tri.ly">{{ num(long) }}</text>
        </g>
      </DemoPlot>
      <DemoPlot v-slot="{ id }" :box="boxH" :label="`histograms of the first deviation, the second deviation and their sum; the sums spread by ${num(sumSpread)}`">
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <g v-for="(r, i) in rows" :key="r.id" :class="r.id === 'sum' ? 'ais-row-out' : 'ais-row-in'">
              <line v-if="i" class="ais-rule" :x1="ax.box.l" :x2="ax.box.r" :y1="r.top" :y2="r.top" />
              <path class="ais-bars" :d="r.bars" />
              <line class="ais-base" :x1="ax.box.l" :x2="ax.box.r" :y1="r.base" :y2="r.base" />
              <path class="ais-bracket" :d="r.bracket" />
              <text class="ais-num ixf-text" :x="r.xb + 8" :y="r.y" dy="0.33em">{{ r.text }}</text>
              <text class="dm-text" :x="ax.box.l + 9" :y="r.top + 18">{{ r.name }}</text>
            </g>
          </g>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="s1" label="first, *σ*_1" :min="1" :max="sigmaMax" :step="1" :format="{ digits: 0 }" />
      <DemoSlider v-model="s2" label="second, *σ*_2" :min="1" :max="sigmaMax" :step="1" :format="{ digits: 0 }" />
      <DemoButtons :buttons="buttons" :active="active" reset @press="preset" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.ais-side { stroke: var(--demo-c2); stroke-width: 2.6; stroke-linecap: round; }
.ais-long { stroke: var(--demo-c3); stroke-width: 2.6; stroke-linecap: round; }
.ais-corner { fill: none; stroke: var(--dim); stroke-width: 1; }
.ais-in { fill: var(--demo-c2); }
.ais-out { fill: var(--demo-c3); }
.ais-rule { stroke: var(--hair-strong); stroke-width: 1; }
.ais-base { stroke: var(--dim); stroke-width: 1; }
.ais-row-in .ais-bars { fill: color-mix(in srgb, var(--demo-c2) 38%, transparent); stroke: var(--demo-c2); stroke-width: 0.8; }
.ais-row-out .ais-bars { fill: color-mix(in srgb, var(--demo-c3) 38%, transparent); stroke: var(--demo-c3); stroke-width: 0.8; }
.ais-row-in .ais-bracket { fill: none; stroke: var(--demo-c2); stroke-width: 2; }
.ais-row-out .ais-bracket { fill: none; stroke: var(--demo-c3); stroke-width: 2; }
.ais-row-in .ais-num { fill: var(--demo-c2); }
.ais-row-out .ais-num { fill: var(--demo-c3); }
.ais :deep(.demo-tone-out) { color: var(--demo-c3); }
</style>
