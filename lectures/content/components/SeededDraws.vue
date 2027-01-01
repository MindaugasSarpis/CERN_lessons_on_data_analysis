<!--
  SeededDraws — a step that draws at random, run without a seed and with one:
  the years of its first draw, the 1000 slopes, the ± and the checksum of the
  file it writes, run after run.

    <SeededDraws src="p12_seeds" class="fig-fill mt-sm" />

  Props
    src      the data file: years (the years drawn from); draws (how many times);
             file (the file the step writes); trend, trend_se (the slope of the
             line through all the years and its ± by the formula, °C per
             decade); hist { lo, width, bins } (one bin grid for every run);
             unseeded (recorded runs without a seed, shown in turn, from the
             first again after the last); seeded.<seed> (the run with that
             seed). A run: first (the years of its first draw, one for each of
             `years`), error (the ±: the scatter of its slopes, six decimals),
             sha256_16 (the first 16 hex digits of the sha256 of the file),
             line (the file's one line), mean (of its slopes), counts (its
             slopes on the bin grid)
    syncId   a suffix for a second copy on one slide

  The buttons "no seed" and one for each seed of the file (the largest first)
  choose how the step is started; "run" runs it once and adds the run to the
  log. Nothing is drawn at random here: a run is looked up in the file, so a
  run with a seed is the same run every time, and the runs without a seed are
  the recorded ones in their order.

  The plot shows the newest run. Top: the years on a line, a dot for each year
  of its first draw, dots stacked where a year was drawn twice or more; a year
  with no dot was not drawn. Under it the histogram of its slopes (bars), the
  run before as an outline, the trend by the formula as a dashed line, and
  mean ± scatter of each of the two runs as a bracket. At the side: the last
  four runs (seed, the first three years of the first draw, the ± with four
  decimals, the checksum), the checksums equal to the newest one in --ok, and
  the file's line after the newest run.

  State (shared with the audience's window): the chosen seed and the log, at
  most four runs, each { n: its number, seed, u: runs without a seed so far }.

  Numbers checked (data2027/p12_seeds.json; figures/src/data2027/p12_*.py,
  seed_part; figures/data/p12/trend_resampled.py):
    no seed, run 1: 1982, 1972, 1974, …  ± 0.0101  90069b4da9588751
             run 2: 2004, 2017, 1970, …  ± 0.0099  1e91914547c5e466
    seed 2027: 1976, 1995, 1970, …  ± 0.0094  ba818f81bce68d1b, mean 0.2020,
      38 different years in the first draw; the same on a second run
    seed 1: 1977, 2017, 2012, …  ± 0.0098  4b3284036bc61df0
    by the formula: 0.2021 ± 0.0087 °C per decade, 1970–2025
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { linear, useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, pm } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  syncId: { type: String, default: '' },
})

const NONE = 'none'
const ROWS = 4                                     // runs kept in the log
const UNIT = '°C per decade'

const data = useData(() => props.src)
const state = useDemoSync(`SeededDraws${props.syncId}`, { seed: NONE, log: [] })
const ready = computed(() => {
  const d = data.value
  return !!(d?.hist && d.seeded && Array.isArray(d.years) && d.years.length > 1 && Array.isArray(d.unseeded) && d.unseeded.length)
})

// ---- the runs: looked up in the file ----
const seeds = computed(() => Object.keys(data.value.seeded).sort((a, b) => Number(b) - Number(a)))
const recorded = (e) => {
  const d = data.value
  return e.seed === NONE ? d.unseeded[(e.u - 1) % d.unseeded.length] : d.seeded[e.seed]
}
const multiplicity = (first) => {
  const m = new Map()
  for (const y of first) m.set(y, (m.get(y) ?? 0) + 1)
  return m
}
const runs = computed(() => state.log.map((e) => {
  const q = recorded(e)
  if (!q) return null
  const error = Number(q.error)
  return {
    n: e.n,
    seed: e.seed === NONE ? 'none' : e.seed,
    first: q.first,
    starts: `${q.first.slice(0, 3).join(', ')}, …`,
    error,
    pm: fmt(error, { digits: 4 }),
    sha: q.sha256_16,
    line: q.line.trim(),
    mean: q.mean,
    counts: q.counts,
  }
}).filter(Boolean))
const now = computed(() => runs.value[runs.value.length - 1] ?? null)
const before = computed(() => runs.value[runs.value.length - 2] ?? null)
// the runs of the log whose checksum is the newest one's
const same = computed(() => (now.value ? runs.value.filter((q) => q.sha === now.value.sha) : []))
const rows = computed(() => runs.value.map((q) => ({ ...q, same: same.value.length > 1 && q.sha === now.value.sha })))

function run() {
  const d = data.value
  if (state.seed !== NONE && !d.seeded[state.seed]) return
  const last = state.log[state.log.length - 1]
  const entry = { n: (last?.n ?? 0) + 1, seed: state.seed, u: (last?.u ?? 0) + (state.seed === NONE ? 1 : 0) }
  state.log = [...state.log.slice(-(ROWS - 1)), entry]
}
function press(id) {
  if (id === 'run') run()
  else state.seed = id
}

// ---- the plot: the years of the first draw over the histogram of the slopes ----
const box = usePlotBox()
const all = computed(() => [...data.value.unseeded, ...Object.values(data.value.seeded)])
const tallest = computed(() => Math.max(...all.value.flatMap((q) => q.counts)))
const deepest = computed(() => Math.max(...all.value.map((q) => Math.max(...multiplicity(q.first).values()))))
const MARGIN_B = 46
const HEAD = 64                                    // px over the tallest bar: the trend's label and two brackets
const stripH = computed(() => Math.round(Math.min(124, Math.max(86, box.h * 0.3))))
const ax = useAxis(() => {
  const h = data.value.hist
  const room = Math.max(60, box.h - stripH.value - MARGIN_B)
  const top = Math.ceil(tallest.value / Math.max(0.35, 1 - HEAD / room) / 10) * 10
  return {
    x: { min: h.lo, max: Number((h.lo + h.bins * h.width).toPrecision(12)), step: 0.01, minor: 4, digits: 2, label: `slope of a draw (${UNIT})` },
    y: { min: 0, max: top, step: 50, minor: 5, label: 'draws' },
    margin: { l: 50, t: stripH.value, b: MARGIN_B },
  }
}, box)
const r1 = (v) => Math.round(v * 10) / 10

// the strip: a place for each year, a dot for each time it was drawn
const strip = computed(() => {
  const X = ax.value
  const years = data.value.years
  const x = linear(years[0] - 1, years[years.length - 1] + 1, X.box.l, X.box.r)
  const base = stripH.value - 32                   // the line of the years
  const step = Math.abs(x(years[1]) - x(years[0]))
  const pitch = Math.min(step, (base - 28) / deepest.value)
  const r = Math.min(3.4, step * 0.45, pitch * 0.46)
  const ticks = years.map((y) => ({ y, x: r1(x(y)), long: y % 10 === 0 }))
  const dots = []
  if (now.value) {
    for (const [y, c] of multiplicity(now.value.first)) for (let j = 0; j < c; j++) dots.push({ key: `${y}-${j}`, cx: r1(x(y)), cy: r1(base - 5 - r - j * pitch) })
  }
  return { base, r: r1(r), ticks, dots, labels: ticks.filter((t) => t.long) }
})
const caption = computed(() => {
  const d = data.value
  const n = d.years.length
  if (!now.value) return `draw 1 of ${fmt(d.draws)}: ${fmt(n)} years drawn from the ${fmt(n)}, each put back`
  const different = multiplicity(now.value.first).size
  return `run ${fmt(now.value.n)}, draw 1 of ${fmt(d.draws)}: ${fmt(different)} different years, ${fmt(n - different)} not drawn`
})

// the histogram: bars for the newest run, an outline for the run before
const edge = (i) => ax.value.x(data.value.hist.lo + i * data.value.hist.width)
const bars = computed(() => {
  if (!now.value) return []
  const X = ax.value
  return now.value.counts.map((c, i) => ({ i, c, x: r1(edge(i) + 0.5), w: r1(Math.max(1, edge(i + 1) - edge(i) - 1)), y: r1(X.y(c)), h: r1(X.box.b - X.y(c)) })).filter((b) => b.c > 0)
})
const outline = computed(() => {
  if (!before.value) return ''
  const X = ax.value
  let d = `M${r1(edge(0))} ${X.box.b}`
  before.value.counts.forEach((c, i) => { d += `V${r1(X.y(c))}H${r1(edge(i + 1))}` })
  return `${d}V${X.box.b}`
})
const trendX = computed(() => r1(ax.value.x(data.value.trend)))
const bracket = (q, row) => {
  if (!q) return null
  const X = ax.value
  return { x1: r1(X.x(q.mean - q.error)), x2: r1(X.x(q.mean + q.error)), xm: r1(X.x(q.mean)), y: X.box.t + 36 + 17 * row, text: `± ${q.pm}` }
}
const brackets = computed(() => [{ k: 'now', ...bracket(now.value, 0) }, { k: 'before', ...bracket(before.value, 1) }].filter((b) => b.x1 != null))

// ---- controls and readout ----
const seedButtons = computed(() => [{ id: NONE, label: 'no seed' }, ...seeds.value.map((s) => ({ id: s, label: `seed ${s}` }))])
const list = (ns) => (ns.length > 1 ? `${ns.slice(0, -1).join(', ')} and ${ns[ns.length - 1]}` : String(ns[0]))
const status = computed(() => {
  if (!now.value || !before.value) return null
  if (same.value.length > 1) return { ok: true, text: `runs ${list(same.value.map((q) => fmt(q.n)))}: the same checksum` }
  return { ok: false, text: `runs ${fmt(before.value.n)} and ${fmt(now.value.n)}: two checksums` }
})
const numbers = computed(() => {
  const d = data.value
  const out = []
  if (now.value) out.push({ label: `run ${fmt(now.value.n)}: mean ± scatter`, value: `${fmt(now.value.mean, { digits: 4 })} ± ${now.value.pm}`, unit: UNIT, tone: 'accent' })
  out.push({ label: 'by the formula', value: pm(d.trend, d.trend_se), unit: UNIT })
  return out
})
const label = computed(() => {
  if (!ready.value) return ''
  if (!now.value) return 'The years to draw from and the axes of the histogram of the slopes; no run yet'
  const q = now.value
  return `Run ${q.n}, ${q.seed === 'none' ? 'no seed' : `seed ${q.seed}`}: the years of the first draw and the histogram of the ${data.value.draws} slopes, plus or minus ${q.pm}`
})
</script>

<template>
  <DemoFrame class="sd" :ready="ready" side="27.5rem" instruction="Choose a seed, press run; compare the checksums.">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <template v-if="ax.ready">
          <!-- the years of the first draw -->
          <text class="dm-text-dim" :x="ax.box.l" y="17">{{ caption }}</text>
          <line class="sd-base" :x1="ax.box.l" :x2="ax.box.r" :y1="strip.base" :y2="strip.base" />
          <line v-for="t in strip.ticks" :key="t.y" class="sd-base" :x1="t.x" :x2="t.x" :y1="strip.base" :y2="strip.base + (t.long ? 6 : 3)" />
          <text v-for="t in strip.labels" :key="t.y" class="dm-text" :x="t.x" :y="strip.base + 19" text-anchor="middle">{{ t.y }}</text>
          <circle v-for="p in strip.dots" :key="p.key" class="sd-dot" :cx="p.cx" :cy="p.cy" :r="strip.r" />

          <!-- the slopes -->
          <g :clip-path="`url(#${id})`">
            <rect v-for="b in bars" :key="b.i" class="sd-bar" :x="b.x" :y="b.y" :width="b.w" :height="b.h" />
            <path v-if="outline" class="sd-before" :d="outline" />
            <line class="dm-ref" :x1="trendX" :x2="trendX" :y1="ax.box.t" :y2="ax.box.b" />
          </g>
          <text class="dm-text-dim dm-halo" :x="trendX + 6" :y="ax.box.t + 18">{{ fmt(data.trend, { digits: 4 }) }}, by the formula</text>
          <g v-for="b in brackets" :key="b.k" :class="b.k === 'now' ? 'sd-pm' : 'sd-pm sd-pm-before'">
            <line :x1="b.x1" :x2="b.x2" :y1="b.y" :y2="b.y" />
            <line :x1="b.x1" :x2="b.x1" :y1="b.y - 4" :y2="b.y + 4" />
            <line :x1="b.x2" :x2="b.x2" :y1="b.y - 4" :y2="b.y + 4" />
            <circle :cx="b.xm" :cy="b.y" r="2.6" />
            <text class="dm-halo" :x="b.x2 + 7" :y="b.y + 4.5">{{ b.text }}</text>
          </g>
          <template v-if="now">
            <text class="dm-text-accent dm-halo" :x="ax.box.l + 10" :y="ax.box.t + 18">bars: run {{ fmt(now.n) }}</text>
            <text v-if="before" class="dm-text-dim dm-halo" :x="ax.box.l + 10" :y="ax.box.t + 35">outline: run {{ fmt(before.n) }}</text>
          </template>
          <text v-else class="dm-text-dim" :x="ax.box.l + 10" :y="ax.box.t + 18">no run yet</text>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="seedButtons" :active="state.seed" @press="press" />
      <DemoButtons :buttons="[{ id: 'run', label: 'run' }]" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout>
        <table class="demo-table sd-table">
          <thead>
            <tr><th>run</th><th>seed</th><th>first years of draw 1</th><th>±</th><th>sha256, first 16</th></tr>
          </thead>
          <tbody>
            <tr v-for="q in rows" :key="q.n" :class="{ 'sd-same': q.same }">
              <td>{{ fmt(q.n) }}</td>
              <td>{{ q.seed }}</td>
              <td>{{ q.starts }}</td>
              <td>{{ q.pm }}</td>
              <td><code class="sd-code">{{ q.sha }}</code></td>
            </tr>
            <tr v-if="!rows.length"><td colspan="5" class="sd-empty">no run yet</td></tr>
          </tbody>
        </table>
        <div v-if="status" class="sd-status" :class="{ 'sd-ok': status.ok }">{{ status.text }}</div>
        <div class="sd-file">
          <div><code class="sd-code">{{ data.file }}</code><span class="sd-dim">{{ now ? `after run ${fmt(now.n)}` : 'not written yet' }}</span></div>
          <div v-if="now"><code class="sd-code">{{ now.line }}</code></div>
        </div>
        <DemoReadout class="sd-more" :rows="numbers" />
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.sd-base { stroke: var(--dim); stroke-width: 1; }
.sd-dot { fill: var(--demo-c1); }
.sd-bar { fill: color-mix(in srgb, var(--demo-c1) 55%, transparent); }
.sd-before { fill: none; stroke: var(--fg); stroke-width: 1.3; stroke-linejoin: round; opacity: 0.6; }
.sd-pm line { stroke: var(--demo-c1); stroke-width: 2; }
.sd-pm circle { fill: var(--demo-c1); }
.sd-pm text { fill: var(--demo-c1); font-size: var(--fig-tick-label); }
.sd-pm-before line { stroke: var(--fg); stroke-width: 1.3; opacity: 0.6; }
.sd-pm-before circle { fill: var(--dim); }
.sd-pm-before text { fill: var(--dim); }

.sd-code { font-family: var(--font-mono); font-size: 0.85rem; color: inherit; background: none; border: none; padding: 0; }
.sd :deep(.sd-table) td { color: var(--fg-2); }
.sd :deep(.sd-table) tr:last-child td { color: var(--fg); }
.sd :deep(.sd-table) td:first-child { color: var(--dim); }
.sd :deep(.sd-table) tr:last-child td:first-child { color: var(--fg); }
.sd :deep(.sd-table) tr:last-child td.sd-empty { color: var(--dim); }
.sd :deep(.sd-table) tr.sd-same td:last-child { color: var(--ok); }
.sd :deep(.sd-table) td:nth-child(2), .sd :deep(.sd-table) th:nth-child(2) { text-align: left; }
.sd-status { color: var(--fg-2); font-size: 0.85rem; line-height: 1.25; margin-top: 0.3rem; }
.sd-status.sd-ok { color: var(--ok); }
.sd-file { margin-top: 0.4rem; line-height: 1.3; color: var(--fg); white-space: nowrap; }
.sd-dim { color: var(--dim); font-size: 0.85rem; margin-left: 0.6rem; }
.sd-more { margin-top: 0.5rem; }
</style>
