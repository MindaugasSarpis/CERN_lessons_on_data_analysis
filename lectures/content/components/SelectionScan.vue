<!--
  SelectionScan — the K⁻π⁺ mass of the rows that pass a cut on each of three
  columns, with the fit of the lecture (a Gaussian on a straight line), and
  under it the fitted mass with its ± on an axis 1 MeV/c² long, beside the
  world average and the mass with no cut. "all 120" draws the fitted mass of
  every selection, each with its own ±.

    <SelectionScan src="p11_selections" class="fig-fill mt-sm" />

  Props
    src        the data file: { bins: { lo, hi, width }, ref,
               cuts: { <column>: { op, values, unit } }, fit_columns,
               nocut: { rows, mu, err }, reference: { mass, err },
               selections: [{ cuts: [index per column], rows, counts, fit, err, chi2 }] }
               A value of null (0 is read the same) is "no cut on this column".
    all        open with all the selections drawn
    within     the standard errors inside which a mass "agrees" (2)
    instruction, syncId

  Nothing is fitted in the browser: each selection's 45 counts and its fit are
  those of figures/src/data2027/p11_11_a_signal_on_a_background.py (SciPy's
  curve_fit). The curve is that fit, read as the script reads it:
    expected(m) = N_sig × bin width ÷ (σ √(2π)) × e^(−½ ((m − μ) ÷ σ)²) + a (m − ref) + b
  What is computed here, from the stored μ and ± of each selection:
    standard errors below the world average = (world average − μ) ÷ √(±² + its ±²)
    a mass within k of its own ± of the mass with no cut: |μ − μ_no cut| ≤ k × ±
  printed to one decimal (to two where one decimal would hide the side of
  "within" it lies on: 1.97, 2.02).

  The lower plot: every selection has its row, in order of its fitted mass
  (the lowest at the foot), so a selection stays in its place when "all 120"
  adds the others. Before that, the selections shown earlier stay as faint
  marks; the readout counts them and keeps the closest to the world average.

  Colours as in the week's figures: counts in the text colour, the model in
  the fourth series colour, its background line in the second (dashed), the
  selection read out in the third, the world average in the sixth, the mass
  with no cut as a dashed line in the second text colour.

  Numbers checked (data2027/p11_selections.json; p11.json sel.*)
    selection                               rows     N_sig          μ ± its ±         below the world average
    no cut                                  91 534   20 982 ± 276   1864.47 ± 0.10    3.5
    PT > 3500                               27 527   11 618 ± 159   1864.22 ± 0.11    5.5 (the furthest)
    PT > 4000                               16 761   8568 ± 127     1864.25 ± 0.12    4.7
    IPCHI2 < 5                              40 777   15 068 ± 189   1864.47 ± 0.10    3.6
    TAU > 0.0005                            27 316   9757 ± 154     1864.58 ± 0.12    2.1
    PT > 4000, IPCHI2 < 50, TAU > 0.0005    4295     3648 ± 65      1864.65 ± 0.15    1.2 (the closest)
    PT > 4000, IPCHI2 < 5, TAU > 0.0005     2803     2580 ± 53      1864.51 ± 0.17    1.9 (the fewest rows)
    all 120: μ from 1864.22 to 1864.65, ± from 0.08 to 0.17; below the world average from 1.2 to 5.5
      (median 4.1; 91 at 3 or more); within 1 of their own ± of the mass with no cut (1864.474): 70,
      within 2: 116 (the other 4: PT > 3500 with IPCHI2 none, < 10, < 5; PT > 3200 with IPCHI2 < 5)
    within 2 of the world average: 6 of 120, all with TAU > 0.0005: PT > 3500 with IPCHI2 < 50 (1.6)
      and < 20 (1.97); PT > 4000 with IPCHI2 none (1.8), < 50 (1.2), < 20 (1.5), < 5 (1.9);
      the next two: 2.02 and 2.04
    the stored fits give the stored χ² from the stored counts to 0.0005 (all 120)
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep, pathOf } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, pm } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  all: { type: Boolean, default: false },
  within: { type: Number, default: 2 },
  instruction: { type: String, default: 'Choose a cut on each column and read the fitted mass.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!(data.value?.selections?.length && data.value?.cuts && data.value?.bins && data.value?.reference))
// cut: the index chosen in each column's list (none yet: the first, no cut);
// tried: the selections shown before this one, by their indices ("4,0,3")
const state = useDemoSync(`SelectionScan${props.syncId}`, { cut: [], all: props.all, tried: [] })

// ---- the cuts -----------------------------------------------------------------------------------
const isNone = (v) => v == null || v === 0
const unitSym = (u) => (u || '').replace(/\/c\b/, '/*c*')
const columns = computed(() => Object.entries(data.value.cuts).map(([name, c]) => ({
  name,
  op: c.op,
  values: c.values,
  unit: unitSym(c.unit),
  label: `${name}${c.unit ? ` (${unitSym(c.unit)})` : ''} ${c.op}`,
  buttons: c.values.map((v, i) => ({ id: `${name}-${i}`, label: isNone(v) ? 'none' : fmt(v) })),
})))
const chosen = computed(() => columns.value.map((c, k) => {
  const i = state.cut[k]
  return Number.isInteger(i) && i >= 0 && i < c.values.length ? i : 0
}))
function nameOf(cuts) {
  const parts = []
  columns.value.forEach((c, k) => {
    const v = c.values[cuts[k]]
    if (!isNone(v)) parts.push(`${c.name} ${c.op} ${fmt(v)}${c.unit ? ` ${c.unit}` : ''}`)
  })
  return parts.length ? parts.join(', ') : 'no cut (the 49 rows without TAU left out)'
}

// ---- the selections -----------------------------------------------------------------------------
const col = (name) => data.value.fit_columns.indexOf(name)
const refMass = computed(() => data.value.reference.mass)
const refErr = computed(() => data.value.reference.err)
const selections = computed(() => {
  const iMu = col('mu')
  const list = data.value.selections.map((s, i) => {
    const mu = s.fit[iMu]
    const err = s.err[iMu]
    return { i, key: s.cuts.join(','), cuts: s.cuts, rows: s.rows, mu, err, z: (refMass.value - mu) / Math.hypot(err, refErr.value), rank: 0 }
  })
  list.slice().sort((a, b) => a.mu - b.mu || a.i - b.i).forEach((s, r) => { s.rank = r })
  return list
})
const byKey = computed(() => new Map(selections.value.map((s) => [s.key, s])))
const now = computed(() => byKey.value.get(chosen.value.join(',')) ?? selections.value[0])
const raw = computed(() => data.value.selections[now.value.i])
const tried = computed(() => {
  const seen = state.tried.map((k) => byKey.value.get(k)).filter((s) => s && s.i !== now.value.i)
  return [...new Set(seen)]
})
const closest = computed(() => [...tried.value, now.value].reduce((a, s) => (Math.abs(s.z) < Math.abs(a.z) ? s : a)))
const summary = computed(() => {
  const S = selections.value
  const mu0 = data.value.nocut.mu
  return {
    n: S.length,
    muLo: Math.min(...S.map((s) => s.mu)), muHi: Math.max(...S.map((s) => s.mu)),
    errLo: Math.min(...S.map((s) => s.err)), errHi: Math.max(...S.map((s) => s.err)),
    in1: S.filter((s) => Math.abs(s.mu - mu0) <= s.err).length,
    in2: S.filter((s) => Math.abs(s.mu - mu0) <= 2 * s.err).length,
    agree: S.filter((s) => Math.abs(s.z) <= props.within).length,
  }
})

// ---- the histogram of the selection and its fit -------------------------------------------------
const MARGIN = { l: 62, r: 24 }
const bins = computed(() => data.value.bins)
const par = computed(() => Object.fromEntries(data.value.fit_columns.map((k, i) => [k, raw.value.fit[i]])))
const parErr = computed(() => Object.fromEntries(data.value.fit_columns.map((k, i) => [k, raw.value.err[i]])))
const peak = (m) => ((par.value.N_sig * bins.value.width) / (par.value.sigma * Math.sqrt(2 * Math.PI))) * Math.exp(-0.5 * ((m - par.value.mu) / par.value.sigma) ** 2)
const background = (m) => par.value.a * (m - data.value.ref) + par.value.b
const expected = (m) => peak(m) + background(m)

const box = usePlotBox()
const ax = useAxis(() => {
  const top = Math.max(...raw.value.counts.map((c) => c + Math.sqrt(c)))
  const step = niceStep(top, state.all ? 3 : 4)          // the plot is lower beside all the masses
  return {
    x: { min: bins.value.lo, max: bins.value.hi, step: 20, minor: 2, label: '*m*(K^−π^+) (MeV/*c*^2)' },
    y: { min: 0, max: Math.ceil((top * 1.02) / step) * step, step, minor: 2, label: `candidates per ${fmt(bins.value.width)} MeV/*c*^2` },
    margin: { ...MARGIN, t: 28 },
  }
}, box)
const points = computed(() => raw.value.counts.map((c, i) => {
  const r = Math.sqrt(c)
  return { i, x: ax.value.x(bins.value.lo + (i + 0.5) * bins.value.width), y: ax.value.y(c), lo: ax.value.y(c - r), hi: ax.value.y(c + r) }
}))
const modelPath = computed(() => pathOf(ax.value, expected, bins.value.lo, bins.value.hi, 360))
const linePath = computed(() => pathOf(ax.value, background, bins.value.lo, bins.value.hi, 2))
const legend = computed(() => [
  { kind: 'model', text: 'model: line + Gaussian' },
  { kind: 'line', text: 'its background line' },
].map((e, i) => ({ ...e, y: ax.value.box.t + 17 + 19 * i })))
const title = computed(() => nameOf(now.value.cuts))

// ---- the fitted masses --------------------------------------------------------------------------
const PAD = 7                    // px between the frame and the first and the last row
const box2 = usePlotBox()
const ax2 = useAxis(() => {
  const S = selections.value
  const lo = Math.min(...S.map((s) => s.mu - s.err))
  const hi = Math.max(refMass.value + refErr.value, ...S.map((s) => s.mu + s.err))
  return {
    x: { min: Math.floor((lo - 0.05) * 10) / 10, max: Math.ceil((hi + 0.05) * 10) / 10, step: 0.2, minor: 2, digits: 1, label: 'fitted mass *μ* (MeV/*c*^2)' },
    y: { min: 0, max: 1, ticks: [], label: 'in order of mass' },
    margin: { ...MARGIN, t: 26 },              // the two names stand above the frame
  }
}, box2)
function rowY(rank) {
  const b = ax2.value.box
  const n = selections.value.length
  const span = Math.max(0, b.h - 2 * PAD)
  return b.b - PAD - (n > 1 ? rank / (n - 1) : 0.5) * span
}
const mark = (s) => ({ i: s.i, x: ax2.value.x(s.mu), lo: ax2.value.x(s.mu - s.err), hi: ax2.value.x(s.mu + s.err), y: rowY(s.rank) })
const faint = computed(() => (state.all ? selections.value.filter((s) => s.i !== now.value.i) : tried.value).map(mark))
const nowMark = computed(() => mark(now.value))
const world = computed(() => ({ x: ax2.value.x(refMass.value), lo: ax2.value.x(refMass.value - refErr.value), hi: ax2.value.x(refMass.value + refErr.value) }))
const noCutX = computed(() => ax2.value.x(data.value.nocut.mu))
const mass = (v) => fmt(v, { digits: 2 })
const worldText = computed(() => `world average: ${mass(refMass.value)} ± ${mass(refErr.value)}`)
const noCutText = computed(() => `no cut: ${mass(data.value.nocut.mu)}`)
const allText = computed(() => {
  const s = summary.value
  return [`${fmt(s.n)} selections`, `${mass(s.muLo)} to ${mass(s.muHi)}`, `each ± ${mass(s.errLo)} to ${mass(s.errHi)}`]
})

// ---- controls and readout -----------------------------------------------------------------------
function choose(k, id) {
  const i = columns.value[k].buttons.findIndex((b) => b.id === id)
  if (i < 0 || i === chosen.value[k]) return
  const before = now.value.key
  if (!state.tried.includes(before)) state.tried = [...state.tried, before]
  state.cut = chosen.value.map((v, j) => (j === k ? i : v))
}
function act(id) {
  if (id === 'all') state.all = !state.all
}
// one decimal; two where one would hide the side of `within` the number lies on
const zText = (z) => fmt(Math.abs(z), { digits: Math.abs(Math.abs(z) - props.within) < 0.05 ? 2 : 1 })
const side = (z) => (z >= 0 ? 'below' : 'above')
const readout = computed(() => {
  const s = now.value
  const out = [
    { label: 'rows kept', value: `${fmt(s.rows)} of ${fmt(data.value.nocut.rows)}` },
    { label: '*N*_{sig}', value: pm(par.value.N_sig, parErr.value.N_sig) },
    { label: '*μ* (MeV/*c*^2)', value: `${mass(s.mu)} ± ${mass(s.err)}` },
    { label: 'world average', value: `${mass(refMass.value)} ± ${mass(refErr.value)}`, tone: 'dim' },
    { label: `standard errors ${side(s.z)} it`, value: zText(s.z), tone: 'accent' },
  ]
  if (state.all) {
    const a = summary.value
    out.push({ label: 'within 1, 2 of their ± of no cut', value: `${fmt(a.in1)}, ${fmt(a.in2)}` })
    out.push({ label: `within ${fmt(props.within)} of the world average`, value: `${fmt(a.agree)} of ${fmt(a.n)}` })
  } else {
    out.push({ label: 'tried so far', value: `${fmt(tried.value.length + 1)} of ${fmt(summary.value.n)}` })
    out.push({ label: 'closest so far', value: `${zText(closest.value.z)} ${side(closest.value.z)}` })
  }
  return out
})
const label = computed(() => (ready.value ? `the mass of the ${fmt(now.value.rows)} rows of the selection ${title.value.replace(/\*/g, '')}, with its fit` : ''))
const label2 = computed(() => (ready.value ? `the fitted mass ${mass(now.value.mu)} ± ${mass(now.value.err)}, ${zText(now.value.z)} standard errors ${side(now.value.z)} the world average` : ''))
</script>

<template>
  <DemoFrame class="sls" :ready="ready" side="21rem" :instruction="instruction">
    <template #plot>
      <div class="sls-stack" :class="{ 'sls-all': state.all }">
        <DemoPlot v-slot="{ id }" :box="box" :label="label">
          <template v-if="ax.ready">
            <g :clip-path="`url(#${id})`">
              <path class="sls-line" :d="linePath" />
              <path class="sls-model" :d="modelPath" />
              <g v-for="p in points" :key="p.i">
                <line class="dm-bar" :x1="p.x" :x2="p.x" :y1="p.lo" :y2="p.hi" />
                <circle class="dm-point" :cx="p.x" :cy="p.y" r="2.6" />
              </g>
            </g>
            <g v-for="e in legend" :key="e.kind">
              <path :class="e.kind === 'model' ? 'sls-model' : 'sls-line'" :d="`M${ax.box.r - 34} ${e.y}h24`" />
              <text class="dm-text dm-halo" :x="ax.box.r - 40" :y="e.y" dy="0.33em" text-anchor="end">{{ e.text }}</text>
            </g>
            <text class="sls-now-text" :x="ax.box.l" :y="ax.box.t - 9"><DemoSym svg :text="title" /></text>
          </template>
          <DemoAxes :axis="ax" :clip="id" />
        </DemoPlot>
        <DemoPlot v-slot="{ id }" :box="box2" :label="label2">
          <template v-if="ax2.ready">
            <g :clip-path="`url(#${id})`">
              <rect class="sls-world-band" :x="world.lo" :y="ax2.box.t" :width="world.hi - world.lo" :height="ax2.box.h" />
              <line class="sls-world-line" :x1="world.x" :x2="world.x" :y1="ax2.box.t" :y2="ax2.box.b" />
              <g v-for="m in faint" :key="m.i" :class="state.all ? 'sls-each' : 'sls-tried'">
                <line :x1="m.lo" :x2="m.hi" :y1="m.y" :y2="m.y" />
                <circle :cx="m.x" :cy="m.y" :r="state.all ? 1.5 : 2.6" />
              </g>
              <line class="sls-nocut" :x1="noCutX" :x2="noCutX" :y1="ax2.box.t" :y2="ax2.box.b" />
              <g class="sls-now">
                <line :x1="nowMark.lo" :x2="nowMark.hi" :y1="nowMark.y" :y2="nowMark.y" />
                <circle :cx="nowMark.x" :cy="nowMark.y" r="4" />
              </g>
            </g>
            <text class="sls-nocut-text" :x="noCutX + 14" :y="ax2.box.t - 8" text-anchor="end">{{ noCutText }}</text>
            <text class="sls-world-text" :x="ax2.box.r" :y="ax2.box.t - 8" text-anchor="end">{{ worldText }}</text>
            <template v-if="state.all">
              <text v-for="(t, i) in allText" :key="i" class="dm-text dm-halo" :x="ax2.box.l + 10" :y="ax2.box.t + 18 + 17 * i">{{ t }}</text>
            </template>
          </template>
          <DemoAxes :axis="ax2" :clip="id" />
        </DemoPlot>
      </div>
    </template>
    <template #controls>
      <div v-for="(c, k) in columns" :key="c.name" class="sls-cut" :style="{ '--sls-n': c.buttons.length }">
        <DemoButtons :label="c.label" :buttons="c.buttons" :active="`${c.name}-${chosen[k]}`" @press="choose(k, $event)" />
      </div>
      <DemoButtons :buttons="[{ id: 'all', label: `all ${fmt(summary.n)}` }]" :active="state.all ? 'all' : null" reset @press="act" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.sls-stack { display: grid; grid-template-rows: minmax(0, 1.5fr) minmax(0, 1fr); gap: 0.4rem; min-width: 0; min-height: 0; }
.sls-all { grid-template-rows: minmax(0, 1fr) minmax(0, 1fr); }
/* a column's name on its own line, its choices in equal cells under it */
.sls-cut :deep(.demo-buttons) { display: grid; grid-template-columns: repeat(var(--sls-n), minmax(0, 1fr)); row-gap: 0.1rem; }
.sls-cut :deep(.demo-buttons > .demo-label) { grid-column: 1 / -1; margin: 0; }
.sls-cut :deep(.demo-btn) { padding-left: 0; padding-right: 0; min-width: 0; text-align: center; }
.sls-model { fill: none; stroke: var(--demo-c4); stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
.sls-line { fill: none; stroke: var(--demo-c2); stroke-width: 1.8; stroke-dasharray: 6 4; }
.sls-now-text { fill: var(--demo-c3); font-size: var(--fig-tick-label); }
.sls-world-band { fill: var(--demo-c6); opacity: 0.3; }
.sls-world-line { stroke: var(--demo-c6); stroke-width: 1.6; }
.sls-world-text { fill: var(--demo-c6); font-size: var(--fig-tick-label); }
.sls-nocut { stroke: var(--fg-2); stroke-width: 1.2; stroke-dasharray: 5 4; }
.sls-nocut-text { fill: var(--fg-2); font-size: var(--fig-tick-label); }
.sls-tried line { stroke: var(--dim); stroke-width: 1.2; opacity: 0.7; }
.sls-tried circle { fill: var(--dim); stroke: var(--bg); stroke-width: 1; }
.sls-each line { stroke: var(--dim); stroke-width: 1; opacity: 0.5; }
.sls-each circle { fill: var(--fg); }
.sls-now line { stroke: var(--demo-c3); stroke-width: 2.4; stroke-linecap: round; }
.sls-now circle { fill: var(--demo-c3); stroke: var(--bg); stroke-width: 1.5; }
</style>
