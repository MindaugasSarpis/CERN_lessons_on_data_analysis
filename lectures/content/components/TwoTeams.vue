<!--
  TwoTeams — two analyses of the global temperature, year by year: each on its
  own baseline, or both on one reference period.

    <TwoTeams src="p12_two_teams" mode="series" :year="2024" sync-id="series" class="fig-fill mt-sm" />
    <TwoTeams src="p12_two_teams" mode="difference" :starts="[1970, 1980, 1990, 2000]"
              sync-id="difference" class="fig-fill mt-sm" />

  Props
    src      the data file: columns, rows [year, gistemp_own, hadcrut5_own,
             hadcrut5_lower, hadcrut5_upper]; series.<key> { name, own_period };
             reference_period; trend_period; near (the "within ±" of the count)
    mode     "series": the two yearly series as lines.
             "difference": the second series minus the first, a bar a year,
             with the second series' own 95% interval as a band around zero
             (the same distance each way: half of upper − lower)
    starts   mode difference: the first years offered for a line through the
             differences, each fitted from that year to the last one
    year     the year marked at the opening (none when left out)
    both     true: the opening state is "both on the reference period"
    syncId   a suffix for a second copy on one slide

  The first series (GISTEMP) is in --c1, the second (HadCRUT5) in --c2, as on
  the static figures of the lecture; the difference of the two in --c4; a
  fitted line in the text colour.

  The component subtracts and fits itself, so every number shown is the number
  used. "own baselines": nothing is subtracted. "both on 1961–1990": each
  series loses its own mean over the reference period (the file's
  reference_means are the same two numbers). A trend is the slope of the
  least-squares line over trend_period, times 10. The line of mode difference:
  least squares on the differences from the chosen year, slope ± its standard
  error (scatter about the line ÷ √Σ(x − x̄)²), in °C per decade. A press or a
  drag in the plot marks a year. In mode difference the side column is 19.5rem,
  so that "line from" and four start years share one row and "reset" stands
  alone on the next.

  Numbers checked (data2027/p12_two_teams.json; figures/src/data2027/p12_*.py
  prints the same; brief P12, section 4):
    subtracted: 0 and 0; then 0.100 and 0.008 °C
    mean difference over 146 years: 0.083 °C, GISTEMP higher; then 0.009 °C,
      HadCRUT5 higher. 2024: 1.28 and 1.19; then 1.18 and 1.18
    trends 1970–2025: +0.2021 and +0.2067 °C per decade in both states
    difference (HadCRUT5 − GISTEMP), own baselines: mean −0.083, mean size
      0.086 °C, below zero in 137 of 146 years, within ± 0.05 °C in 27,
      largest −0.23 °C (1892), inside the band in 50
    both on 1961–1990: mean +0.009, mean size 0.039 °C, below zero in 59,
      within ± 0.05 °C in 104, largest +0.15 °C (1937), inside the band in 128
    the band, each way: 0.12 °C in 1880, 0.10 in 1950, 0.04 in 2024
    line from 1970: +0.0046 ± 0.0016, scatter 0.020 °C; 1980: +0.0009 ± 0.0020,
      0.018; 1990: −0.0056 ± 0.0026, 0.016; 2000: −0.0097 ± 0.0036, 0.014
      (the file's difference_lines; the same on either baseline)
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
import { useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, pm } from 'slidev-addon-course/demo/fmt.js'
import { lineFit, mean } from 'slidev-addon-course/demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  mode: { type: String, default: 'series' },
  starts: { type: Array, default: () => [] },
  year: { type: Number, default: null },
  both: { type: Boolean, default: false },
  syncId: { type: String, default: '' },
})
const isDiff = props.mode === 'difference'

const data = useData(() => props.src)
const state = useDemoSync(`TwoTeams${props.syncId}`, { both: props.both, year: props.year, line: null })

// ---- the file: two series, the second with its two limits ----
const table = computed(() => {
  const d = data.value
  if (!d?.rows || !d.columns || !d.series) return null
  const keys = Object.keys(d.series)
  if (keys.length !== 2) return null
  const col = (name) => d.columns.indexOf(name)
  const [ia, ib, il, iu] = [`${keys[0]}_own`, `${keys[1]}_own`, `${keys[1]}_lower`, `${keys[1]}_upper`].map(col)
  if (Math.min(col('year'), ia, ib, il, iu) < 0) return null
  const years = d.rows.map((r) => r[col('year')])
  const [r0, r1] = d.reference_period
  const inRef = (y) => y >= r0 && y <= r1
  const a = d.rows.map((r) => r[ia])
  const b = d.rows.map((r) => r[ib])
  return {
    years,
    a,
    b,
    half: d.rows.map((r) => (r[iu] - r[il]) / 2),
    names: keys.map((k) => d.series[k].name),
    own: keys.map((k) => d.series[k].own_period),
    ref: [r0, r1],
    // the mean of each series over the reference period: what "both on" subtracts
    means: [mean(a.filter((_, i) => inRef(years[i]))), mean(b.filter((_, i) => inRef(years[i])))],
    trend: d.trend_period,
    near: d.near,
  }
})
const ready = computed(() => !!table.value)
const span = (p) => `${p[0]}–${p[1]}`

// ---- the state shown: what is subtracted, the two series, their difference ----
const minus = computed(() => (state.both ? table.value.means : [0, 0]))
const A = computed(() => table.value.a.map((v) => v - minus.value[0]))
const B = computed(() => table.value.b.map((v) => v - minus.value[1]))
const D = computed(() => B.value.map((v, i) => v - A.value[i]))          // the second minus the first
const count = computed(() => table.value.years.length)

function fitFrom(values, from, to) {
  const x = []
  const y = []
  table.value.years.forEach((yr, i) => { if (yr >= from && yr <= to) { x.push(yr - from); y.push(values[i]) } })
  const f = lineFit(x, y)
  return { from, to, n: f.n, slope: 10 * f.a, se: 10 * f.sigmaA, scatter: f.sigmaI, at: (yr) => f.a * (yr - from) + f.b }
}
const trends = computed(() => [A.value, B.value].map((v) => fitFrom(v, table.value.trend[0], table.value.trend[1])))
const stats = computed(() => {
  const d = D.value
  const t = table.value
  let big = 0
  d.forEach((v, i) => { if (Math.abs(v) > Math.abs(d[big])) big = i })
  return {
    mean: mean(d),
    size: mean(d.map(Math.abs)),
    below: d.filter((v) => v < 0).length,
    near: d.filter((v) => Math.abs(v) <= t.near).length,
    inside: d.filter((v, i) => Math.abs(v) <= t.half[i]).length,
    big: { year: t.years[big], value: d[big] },
  }
})
const lastYear = computed(() => table.value.years[count.value - 1])
const line = computed(() => (isDiff && state.line != null ? fitFrom(D.value, state.line, lastYear.value) : null))
const at = computed(() => {
  const i = table.value.years.indexOf(state.year)
  return i < 0 ? null : { i, year: state.year, a: A.value[i], b: B.value[i], d: D.value[i], half: table.value.half[i] }
})

// ---- the plot ----
const box = usePlotBox()
const range = computed(() => {
  // one axis for both states: the series on their own baselines and on the reference period
  const t = table.value
  const all = [...t.a, ...t.b, ...t.a.map((v) => v - t.means[0]), ...t.b.map((v) => v - t.means[1])]
  const both = t.b.map((v, i) => v - t.a[i])
  const shift = t.means[0] - t.means[1]
  const size = Math.max(...t.half, ...both.map(Math.abs), ...both.map((v) => Math.abs(v + shift)))
  return { lo: Math.min(...all), hi: Math.max(...all), size }
})
const ax = useAxis(() => {
  const t = table.value
  const x = { min: t.years[0] - 5, max: lastYear.value + 5, step: 50, minor: 5, format: (v) => String(v), label: 'year' }
  if (isDiff) {
    const top = Math.ceil(range.value.size * 10 + 0.5) / 10
    return { x, y: { min: -top, max: top, step: 0.1, minor: 2, digits: 1, label: `${t.names[1]} − ${t.names[0]} (°C)` }, margin: { l: 60 } }
  }
  // room under the lowest value for the bars of the reference periods
  return { x, y: { min: Math.floor(range.value.lo * 2 - 0.6) / 2, max: Math.ceil(range.value.hi * 2 + 0.2) / 2, step: 0.5, minor: 5, digits: 1, label: 'temperature anomaly (°C)' }, margin: { l: 60 } }
}, box)
const r1 = (v) => Math.round(v * 10) / 10
const pathOf = (values) => values.map((v, i) => `${i ? 'L' : 'M'}${r1(ax.value.x(table.value.years[i]))} ${r1(ax.value.y(v))}`).join('')
const paths = computed(() => [pathOf(A.value), pathOf(B.value)])
const zeroY = computed(() => ax.value.y(0))
// mode series: the reference period of each series, a bar over the year axis
const refBars = computed(() => {
  const X = ax.value
  const t = table.value
  return [0, 1].map((k) => {
    const p = state.both ? t.ref : t.own[k]
    return { k, x1: X.x(p[0] - 0.5), x2: X.x(p[1] + 0.5), y: X.box.b - 24 + 9 * k, text: span(p) }
  })
})
// mode difference: a bar a year, the band, the line
const bars = computed(() => {
  const X = ax.value
  const t = table.value
  const w = Math.max(1.2, 0.68 * Math.abs(X.x(t.years[1]) - X.x(t.years[0])))
  return D.value.map((v, i) => {
    const y = X.y(v)
    return { year: t.years[i], x: r1(X.x(t.years[i]) - w / 2), y: r1(Math.min(y, zeroY.value)), h: r1(Math.max(0.6, Math.abs(y - zeroY.value))), w: r1(w) }
  })
})
const band = computed(() => {
  const X = ax.value
  const t = table.value
  const up = t.years.map((yr, i) => `${r1(X.x(yr))} ${r1(X.y(t.half[i]))}`)
  const down = t.years.map((yr, i) => `${r1(X.x(yr))} ${r1(X.y(-t.half[i]))}`).reverse()
  return `M${up.join('L')}L${down.join('L')}Z`
})
const linePx = computed(() => {
  const f = line.value
  if (!f) return null
  const X = ax.value
  return { x1: X.x(f.from), y1: X.y(f.at(f.from)), x2: X.x(f.to), y2: X.y(f.at(f.to)) }
})
const mark = computed(() => {
  const p = at.value
  if (!p) return null
  const X = ax.value
  return { x: X.x(p.year), ya: X.y(p.a), yb: X.y(p.b), yd: X.y(p.d), left: X.x(p.year) > X.box.l + X.box.w * 0.6 }
})
function pick(p) {
  const t = table.value
  state.year = Math.max(t.years[0], Math.min(lastYear.value, Math.round(ax.value.xInv(p.x))))
}

// ---- controls and readout ----
const baseButtons = computed(() => [{ id: 'own', label: 'own baselines' }, { id: 'both', label: `both on ${span(table.value.ref)}` }])
const lineButtons = computed(() => props.starts.map((y) => ({ id: y, label: String(y) })))
const of = (n) => `${fmt(n)} of ${fmt(count.value)}`
const higher = computed(() => table.value.names[stats.value.mean < 0 ? 0 : 1])
const rows = computed(() => {
  const s = stats.value
  const t = table.value
  if (!isDiff) return [
    { label: 'mean difference', value: fmt(Math.abs(s.mean), { digits: 3 }), unit: '°C', tone: 'accent', note: `${higher.value} higher; the mean of ${fmt(count.value)} years` },
  ]
  const out = [
    { label: 'mean', value: fmt(s.mean, { digits: 3, sign: true }), unit: '°C', tone: 'accent' },
    { label: 'mean size', value: fmt(s.size, { digits: 3 }), unit: '°C' },
    { label: 'below zero', value: of(s.below) },
    { label: `within ± ${fmt(t.near)} °C`, value: of(s.near) },
    { label: 'largest', value: `${fmt(s.big.value, { digits: 2, sign: true })} °C (${s.big.year})` },
    { label: 'inside the band', value: of(s.inside) },
  ]
  const f = line.value
  if (f) out.push({ label: `line from ${f.from}`, value: pm(f.slope, f.se, { sign: true }), tone: 'accent', note: `°C per decade; scatter about it ${fmt(f.scatter, { digits: 3 })} °C` })
  const p = at.value
  if (p) out.push({ label: `in ${p.year}`, value: fmt(p.d, { digits: 2, sign: true }), unit: '°C', note: `the band there: ± ${fmt(p.half, { digits: 2 })} °C` })
  return out
})
const label = computed(() => {
  if (!ready.value) return ''
  const t = table.value
  const where = state.both ? `both on ${span(t.ref)}` : 'each on its own baseline'
  return isDiff
    ? `${t.names[1]} minus ${t.names[0]}, a bar a year, ${where}: mean ${fmt(stats.value.mean, { digits: 3, sign: true })} degrees`
    : `${t.names[0]} and ${t.names[1]}, yearly, ${where}`
})
</script>

<template>
  <DemoFrame class="tt" :ready="ready" :side="isDiff ? '19.5rem' : '18rem'" :instruction="isDiff ? 'Press a baseline, then a first year for the line.' : 'Press a baseline; read the mean difference.'">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" interactive :label="label" @press="pick" @drag="pick">
        <g v-if="ax.ready" :clip-path="`url(#${id})`">
          <template v-if="isDiff">
            <path class="tt-band" :d="band" />
            <line class="dm-ref-solid" :x1="ax.box.l" :x2="ax.box.r" :y1="zeroY" :y2="zeroY" />
            <rect v-for="b in bars" :key="b.year" class="tt-bar" :class="{ 'tt-bar-on': b.year === state.year }" :x="b.x" :y="b.y" :width="b.w" :height="b.h" />
            <template v-if="linePx">
              <line class="tt-fit" :x1="linePx.x1" :y1="linePx.y1" :x2="linePx.x2" :y2="linePx.y2" />
              <circle class="dm-dot-fg" :cx="linePx.x1" :cy="linePx.y1" r="3.6" />
              <circle class="dm-dot-fg" :cx="linePx.x2" :cy="linePx.y2" r="3.6" />
            </template>
            <text class="tt-key tt-key-b dm-halo" :x="ax.box.l + 12" :y="ax.box.t + 22">band: {{ table.names[1] }}’s 95% interval, around zero</text>
            <text v-if="mark" class="tt-key dm-halo" :x="mark.x + (mark.left ? -7 : 7)" :y="ax.box.b - 12" :text-anchor="mark.left ? 'end' : 'start'">{{ at.year }}</text>
          </template>
          <template v-else>
            <line class="dm-ref" :x1="ax.box.l" :x2="ax.box.r" :y1="zeroY" :y2="zeroY" />
            <line v-if="mark" class="tt-year" :x1="mark.x" :x2="mark.x" :y1="ax.box.t" :y2="ax.box.b" />
            <path class="tt-line tt-a" :d="paths[0]" />
            <path class="tt-line tt-b" :d="paths[1]" />
            <template v-if="mark">
              <circle class="tt-dot tt-dot-a" :cx="mark.x" :cy="mark.ya" r="4" />
              <circle class="tt-dot tt-dot-b" :cx="mark.x" :cy="mark.yb" r="4" />
              <text class="tt-key dm-halo" :x="mark.x + (mark.left ? -7 : 7)" :y="ax.box.t + 20" :text-anchor="mark.left ? 'end' : 'start'">{{ at.year }}</text>
            </template>
            <line v-for="b in refBars" :key="b.k" class="tt-ref" :class="b.k ? 'tt-b' : 'tt-a'" :x1="b.x1" :x2="b.x2" :y1="b.y" :y2="b.y" />
            <text class="tt-key dm-halo" :x="Math.min(refBars[0].x1, refBars[1].x1) - 8" :y="ax.box.b - 15" text-anchor="end">reference period</text>
          </template>
        </g>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="baseButtons" :active="state.both ? 'both' : 'own'" :reset="!lineButtons.length" @press="(id) => (state.both = id === 'both')" @reset="state.$reset()" />
      <DemoButtons v-if="lineButtons.length" label="line from" :buttons="lineButtons" :active="state.line" reset @press="(y) => (state.line = y)" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout v-if="isDiff" :rows="rows" />
      <DemoReadout v-else>
        <table class="demo-table tt-table">
          <thead>
            <tr><th>°C</th><th>minus</th><th>{{ at ? at.year : '' }}</th><th>trend</th></tr>
          </thead>
          <tbody>
            <tr v-for="k in [0, 1]" :key="k">
              <td><i class="tt-swatch" :class="k ? 'tt-swatch-b' : 'tt-swatch-a'" />{{ table.names[k] }}</td>
              <td :class="{ 'tt-moved': state.both }">{{ fmt(minus[k], { digits: 3 }) }}</td>
              <td>{{ at ? fmt(k ? at.b : at.a, { digits: 2 }) : '' }}</td>
              <td>{{ fmt(trends[k].slope, { digits: 4, sign: true }) }}</td>
            </tr>
          </tbody>
        </table>
        <div class="tt-note">trend: the line through {{ span(table.trend) }}, °C per decade</div>
        <DemoReadout class="tt-more" :rows="rows" />
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.tt-line { fill: none; stroke-width: 1.7; stroke-linejoin: round; stroke-linecap: round; }
.tt-a { stroke: var(--demo-c1); }
.tt-b { stroke: var(--demo-c2); }
.tt-dot { stroke: var(--bg); stroke-width: 1.5; }
.tt-dot-a { fill: var(--demo-c1); }
.tt-dot-b { fill: var(--demo-c2); }
.tt-year { stroke: var(--dim); stroke-width: 1; }
.tt-ref { stroke-width: 4; stroke-linecap: butt; }
.tt-key { fill: var(--dim); font-size: var(--fig-tick-label); }
.tt-key-b { fill: var(--demo-c2); }
.tt-band { fill: color-mix(in srgb, var(--demo-c2) 20%, transparent); stroke: none; }
.tt-bar { fill: var(--demo-c4); }
.tt-bar-on { fill: var(--fg); }
.tt-fit { stroke: var(--fg); stroke-width: 2.2; stroke-linecap: round; }

.tt-swatch { display: inline-block; width: 0.9rem; height: 0; margin-right: 0.4rem; vertical-align: middle; border-top: 3px solid var(--demo-c1); }
.tt-swatch-b { border-top-color: var(--demo-c2); }
.tt :deep(.tt-table) td:first-child { color: var(--fg); }
.tt :deep(.tt-table) td.tt-moved { color: var(--accent); }
.tt-note { color: var(--dim); font-size: 0.85rem; line-height: 1.25; margin-top: 0.3rem; }
.tt-more { margin-top: 0.5rem; }
</style>
