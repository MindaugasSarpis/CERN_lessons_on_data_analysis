<!--
  PoissonCounts — counts of particles per interval for a chosen mean: the 1910
  table, stored simulated sets of the same number of intervals, and the
  average of many such sets.

    <PoissonCounts src="p9_rutherford" :mean="3.8715" :intervals="2608" :moments="100000"
                   :seed="2027" class="fig-fill mt-sm" />
    <PoissonCounts src="p9_rutherford" :mean="100" … gaussian class="fig-fill mt-sm" />

  Props
    src          the data file: { particles, intervals, interval_s, sim }
    mean         the mean shown first: the nearest of sim.means (1, 3.8715, 16, 100)
    intervals, moments, seed   what the simulation was made with (2608, 100 000,
                 2027). They are compared with sim.intervals, sim.moments and
                 sim.seed: a mismatch is a console error and no simulated set
    gaussian     also the Gaussian with centre = mean and width = √mean, times
                 the number of intervals (the For the Curious slide), in the
                 third series colour: the average of the sets keeps the first
    bars         "± √n" on at the start
    instruction  the line at the foot
    syncId       a suffix for a second copy on one slide

  Nothing is drawn at random in the browser. The sets, their averages and the
  spread of each bar are stored by figures/src/data2027/p9_09_uncertainty_of_a_measurement.py
  (numpy default_rng(2027)): one interval is 100 000 moments with a particle
  in each with chance mean ÷ 100 000 (a binomial count); the average is that
  of 100 000 sets. So slide, note and demo show the same numbers.

  Draws: the bars of the 1910 table (where the mean is the table's); the
  simulated set shown, narrower, in the sixth series colour; the average as a
  stepped line; with "± √n" a dot and a bar ± √n on each count shown, in the
  second colour where the bar does not reach the average (counted over the
  bars the average gives at least 3 intervals: 0 to 11 at 3.87). The bars
  ± √n are those of the counts shown, the set when one is shown and the
  table otherwise, and the readout names which. A press on a bar picks it
  for the readout.

  Numbers checked (data2027/p9_rutherford.json; p9.json slide14.*, ftc2.*)
    3.87, the 1910 table: √3.87 = 1.97, s = 1.92, bar at 4: 532
    set 1 to 5: bar at 4 537, 512, 522, 522, 488; s 1.92, 1.93, 1.98, 1.97, 1.98
    average at 4: 508.4, spread 20.3 · within ± √n: table 8 of 12, set 1: 7, set 2: 10
    mean 100: s 10.05 and 10.03, average at 100: 104.0, spread 10.0;
      from 90 to 110: set 1 1822 of 2608, 69.9%; set 2 1856, 71.2%;
      the average of the sets 70.7% (Poisson 70.65%)
    mean 16: s 4.01 and 4.00, average at 16: 258.7, spread 15.3
    mean 1: s 1.00 and 1.00 (bars 1004, 925, 485, 145, 37, 12), average at 1: 959.4, spread 24.5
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
import { useAxis, usePlotBox, niceStep, pathOf } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { gaussPdf, tableStats } from 'slidev-addon-course/demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  mean: { type: Number, default: null },
  intervals: { type: Number, default: null },
  moments: { type: Number, default: null },
  seed: { type: Number, default: null },
  gaussian: { type: Boolean, default: false },
  bars: { type: Boolean, default: false },
  instruction: { type: String, default: 'Choose a mean, then simulate 2608 intervals.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const sim = computed(() => data.value?.sim ?? null)
const ready = computed(() => !!(sim.value && data.value.intervals))
// the stored sets are those of the slide only if they were made with the slide's numbers
const simOk = computed(() => {
  const s = sim.value
  if (!s) return false
  return (props.intervals == null || props.intervals === s.intervals)
    && (props.moments == null || props.moments === s.moments)
    && (props.seed == null || props.seed === s.seed)
})
watchEffect(() => {
  if (sim.value && !simOk.value) console.error(`[PoissonCounts] the slide asks for ${props.intervals} intervals, ${props.moments} moments, seed ${props.seed}; ${props.src}.json holds ${sim.value.intervals}, ${sim.value.moments}, ${sim.value.seed}: no simulated set is shown`)
})

const state = useDemoSync(`PoissonCounts${props.syncId}`, { mean: props.mean, set: 0, avg: false, bars: props.bars, pick: null })

const table = computed(() => tableStats(data.value.particles[0], data.value.intervals))
const nearest = (m) => {
  let best = 0
  sim.value.at.forEach((a, i) => { if (Math.abs(a.mean - m) < Math.abs(sim.value.at[best].mean - m)) best = i })
  return best
}
const at = computed(() => sim.value.at[nearest(state.mean ?? table.value.mean)])
const hasTable = computed(() => Math.abs(at.value.mean - table.value.mean) < 1e-3)
const first = computed(() => at.value.first)
const last = computed(() => first.value + at.value.avg.length - 1)
const tableBars = computed(() => {
  if (!hasTable.value) return null
  const p0 = data.value.particles[0]
  return at.value.avg.map((_, k) => data.value.intervals[first.value + k - p0] ?? 0)
})
// the set shown: 0 is the table alone; a mean without a table starts at its first set
const nSets = computed(() => (simOk.value ? at.value.sets.length : 0))
const set = computed(() => {
  if (!nSets.value) return 0
  const k = Math.min(state.set, nSets.value)
  return hasTable.value ? k : Math.max(1, k)
})
const setBars = computed(() => (set.value ? at.value.sets[set.value - 1] : null))
const shown = computed(() => setBars.value ?? tableBars.value ?? [])
const shownStats = computed(() => tableStats(first.value, shown.value))
// the counts the readout speaks of: the set shown, or the table
const shownName = computed(() => (set.value ? `set ${set.value}` : 'table'))
const avgOn = computed(() => state.avg && simOk.value)
const pick = computed(() => {
  const p = state.pick ?? Math.round(at.value.mean)
  return Math.min(last.value, Math.max(first.value, p))
})
const k = computed(() => pick.value - first.value)

// ± √n: the bars that reach the average, over the bars the average gives enough intervals
const reach = computed(() => {
  const [c0, c1] = at.value.compare
  const miss = []
  let hit = 0
  for (let n = c0; n <= c1; n++) {
    const c = shown.value[n - first.value] ?? 0
    if (Math.abs(c - at.value.avg[n - first.value]) <= Math.sqrt(c)) hit += 1
    else miss.push(n)
  }
  return { hit, of: c1 - c0 + 1, miss, c0, c1 }
})

const box = usePlotBox()
const yTop = computed(() => {
  let top = Math.max(...at.value.avg)
  for (const b of at.value.sets) top = Math.max(top, ...b)
  if (tableBars.value) top = Math.max(top, ...tableBars.value)
  top += Math.sqrt(top)
  const step = niceStep(top, 5)
  return { top: Math.ceil(top / step) * step, step }
})
const ax = useAxis(() => {
  const span = last.value - first.value
  const step = span <= 16 ? 1 : span <= 40 ? 5 : 10
  return {
    x: { min: first.value - 0.7, max: last.value + 0.7, step, minor: step === 1 ? 0 : 5, label: `particles in ${fmt(data.value.interval_s)} s` },
    y: { min: 0, max: yTop.value.top, step: yTop.value.step, minor: 2, label: 'intervals' },
  }
}, box)
const rects = (bars, half) => {
  const A = ax.value
  return bars.map((c, i) => {
    const n = first.value + i
    const x = A.x(n - half)
    return { n, c, x, w: A.x(n + half) - x, y: A.y(c), h: A.y(0) - A.y(c) }
  }).filter((r) => r.c > 0)
}
const tableRects = computed(() => (tableBars.value ? rects(tableBars.value, 0.41) : []))
const setRects = computed(() => (setBars.value ? rects(setBars.value, tableBars.value ? 0.22 : 0.41) : []))
const stairs = computed(() => {
  const A = ax.value
  let d = ''
  at.value.avg.forEach((v, i) => {
    const n = first.value + i
    d += `${i ? 'L' : 'M'}${A.x(n - 0.5).toFixed(1)} ${A.y(v).toFixed(1)}H${A.x(n + 0.5).toFixed(1)}`
  })
  return d
})
const sigma = computed(() => Math.sqrt(at.value.mean))
const bell = computed(() => pathOf(ax.value, (x) => sim.value.intervals * gaussPdf(x, at.value.mean, sigma.value), first.value - 0.7, last.value + 0.7, 200))
const roots = computed(() => {
  const A = ax.value
  return shown.value.map((c, i) => {
    const n = first.value + i
    const r = Math.sqrt(c)
    return { n, c, x: A.x(n), y: A.y(c), lo: A.y(Math.max(0, c - r)), hi: A.y(c + r), miss: avgOn.value && reach.value.miss.includes(n) }
  }).filter((r) => r.c > 0)
})
const pickBand = computed(() => {
  const A = ax.value
  const x = A.x(pick.value - 0.5)
  return { x, w: A.x(pick.value + 0.5) - x }
})
const legend = computed(() => {
  const out = []
  if (tableBars.value) out.push({ kind: 'table', text: 'the 1910 table' })
  if (setBars.value) out.push({ kind: 'set', text: `simulated set ${set.value} of ${nSets.value}` })
  if (avgOn.value) out.push({ kind: 'avg', text: `average of ${fmt(sim.value.averaged)} sets` })
  if (props.gaussian) out.push({ kind: 'bell', text: `Gaussian: centre ${meanText.value}, width ${fmt(sigma.value, { digits: 2, trim: 0 })}` })
  return out.map((e, i) => ({ ...e, y: ax.value.box.t + 17 + 19 * i }))
})

const meanText = computed(() => fmt(at.value.mean, { digits: 2, trim: 0 }))
const chips = computed(() => sim.value.at.map((a) => ({ id: `mean-${a.mean}`, label: fmt(a.mean, { digits: 2, trim: 0 }), mean: a.mean })))
const actions = computed(() => [
  { id: 'simulate', label: `simulate ${fmt(sim.value.intervals)} intervals`, disabled: !simOk.value },
  { id: 'average', label: `average of ${fmt(sim.value.averaged)} simulations`, disabled: !simOk.value },
  { id: 'roots', label: '± √*n*' },
])
const active = computed(() => [avgOn.value ? 'average' : null, state.bars ? 'roots' : null].filter(Boolean))
function setMean(id) {
  state.mean = chips.value.find((c) => c.id === id).mean
  state.set = 0
  state.pick = null
}
function act(id) {
  if (id === 'simulate') state.set = (set.value % nSets.value) + 1
  else if (id === 'average') state.avg = !state.avg
  else if (id === 'roots') state.bars = !state.bars
}
function press(p) {
  const n = Math.round(ax.value.xInv(p.x))
  if (n >= first.value && n <= last.value) state.pick = n
}

const readout = computed(() => {
  const rows = [
    { label: '√mean', value: `√${meanText.value} = ${fmt(sigma.value, { digits: 2 })}` },
    { label: set.value ? `*s*, set ${set.value} of ${nSets.value}` : '*s*, the 1910 table', value: fmt(shownStats.value.s, { digits: 2 }) },
  ]
  if (tableBars.value) rows.push({ label: `bar at ${pick.value}, the 1910 table`, value: fmt(tableBars.value[k.value]) })
  if (setBars.value) rows.push({ label: `bar at ${pick.value}, set ${set.value} of ${nSets.value}`, value: fmt(setBars.value[k.value]), tone: 'set' })
  if (avgOn.value) {
    rows.push({ label: `bar at ${pick.value}, average`, value: fmt(at.value.avg[k.value], { digits: 1 }), tone: 'accent' })
    rows.push({ label: 'its spread from set to set', value: fmt(at.value.spread[k.value], { digits: 1 }) })
  }
  if (state.bars && avgOn.value) rows.push({ label: `${shownName.value}: bars within ± √*n*`, value: `${reach.value.hit} of ${reach.value.of}` })
  if (props.gaussian) {
    const lo = Math.ceil(at.value.mean - sigma.value - 1e-9)
    const hi = Math.floor(at.value.mean + sigma.value + 1e-9)
    const within = (bars) => bars.reduce((a, c, i) => (first.value + i >= lo && first.value + i <= hi ? a + c : a), 0)
    const inside = within(shown.value)
    rows.push({ label: `${shownName.value}: counts ${lo} to ${hi}`, value: `${fmt(inside)}, ${fmt((100 * inside) / shownStats.value.n, { digits: 1, unit: '%' })}` })
    if (avgOn.value) rows.push({ label: `average: counts ${lo} to ${hi}`, value: fmt((100 * within(at.value.avg)) / sim.value.intervals, { digits: 1, unit: '%' }), tone: 'accent' })
  }
  return rows
})
const label = computed(() => (ready.value ? `intervals against particles per interval at mean ${meanText.value}: ${set.value ? `simulated set ${set.value}` : 'the 1910 table'}, s ${fmt(shownStats.value.s, { digits: 2 })}` : ''))
</script>

<template>
  <DemoFrame class="psc" :ready="ready" side="17.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" interactive :label="label" @press="press">
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <rect class="psc-pick" :x="pickBand.x" :y="ax.box.t" :width="pickBand.w" :height="ax.box.h" />
            <rect v-for="r in tableRects" :key="'t' + r.n" class="psc-table" :x="r.x" :y="r.y" :width="r.w" :height="r.h" />
            <rect v-for="r in setRects" :key="'s' + r.n" class="psc-set" :x="r.x" :y="r.y" :width="r.w" :height="r.h" />
            <path v-if="avgOn" class="psc-avg" :d="stairs" />
            <path v-if="gaussian" class="psc-bell" :d="bell" />
            <template v-if="state.bars">
              <g v-for="r in roots" :key="'r' + r.n" :class="r.miss ? 'psc-miss' : 'psc-root'">
                <line :x1="r.x" :x2="r.x" :y1="r.lo" :y2="r.hi" />
                <line :x1="r.x - 3.5" :x2="r.x + 3.5" :y1="r.lo" :y2="r.lo" />
                <line :x1="r.x - 3.5" :x2="r.x + 3.5" :y1="r.hi" :y2="r.hi" />
                <circle :cx="r.x" :cy="r.y" r="3" />
              </g>
            </template>
          </g>
          <g v-for="e in legend" :key="e.kind">
            <rect v-if="e.kind === 'table'" class="psc-table" :x="ax.box.r - 30" :y="e.y - 6" width="18" height="11" />
            <rect v-else-if="e.kind === 'set'" class="psc-set" :x="ax.box.r - 30" :y="e.y - 6" width="18" height="11" />
            <path v-else-if="e.kind === 'avg'" class="psc-avg" :d="`M${ax.box.r - 32} ${e.y + 3}h8v-6h8v3h6`" />
            <path v-else class="psc-bell" :d="`M${ax.box.r - 32} ${e.y}h22`" />
            <text class="dm-text dm-halo" :x="ax.box.r - 38" :y="e.y" dy="0.33em" text-anchor="end">{{ e.text }}</text>
          </g>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons label="mean" :buttons="chips" :active="`mean-${at.mean}`" @press="setMean" />
      <DemoButtons :buttons="actions" :active="active" reset @press="act" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.psc-pick { fill: var(--fg); opacity: 0.07; }
.psc-table { fill: color-mix(in srgb, var(--fg) 30%, transparent); stroke: var(--fg); stroke-width: 1; }
.psc-set { fill: color-mix(in srgb, var(--demo-c6) 55%, transparent); stroke: var(--demo-c6); stroke-width: 1; }
.psc-avg { fill: none; stroke: var(--demo-c1); stroke-width: 1.8; stroke-linejoin: miter; }
.psc-bell { fill: none; stroke: var(--demo-c3); stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
.psc-root line { stroke: var(--fg); stroke-width: 1.5; }
.psc-root circle { fill: var(--fg); stroke: var(--bg); stroke-width: 1; }
.psc-miss line { stroke: var(--demo-c2); stroke-width: 1.5; }
.psc-miss circle { fill: var(--demo-c2); stroke: var(--bg); stroke-width: 1; }
.psc :deep(.demo-tone-set) { color: var(--demo-c6); }
</style>
