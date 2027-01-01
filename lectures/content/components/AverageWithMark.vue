<!--
  AverageWithMark — one column of a data file as a spreadsheet shows it, and
  three ways to take its mean: AVERAGE (every cell, the marks too), AVERAGEIF
  (the cells above 0) and a script that skips the cells below 0. The cells
  each one uses are lit; a mark that enters a result is in --warn.

    <AverageWithMark src="p4_co2" class="fig-fill mt-sm" />

  Props
    src      the data file: the column as a list, `first` ("1958-03": the month
             of its first value), `first_line` (the line of the file, and so
             the row of the sheet, that holds it) and `columns` (the names of
             the lists, in the file's order after year, month, decimal date)
    column   the list ("sdev")
    year     the twelve rows shown (1974)
    unit     "ppm"
    letter   the sheet's letter of the column (default: from `columns`; G for sdev)
    syncId   a suffix for a second copy on one slide
    script   the third button, "script" (default true); false leaves AVERAGE
             and AVERAGEIF alone, for a deck whose loop demo prints the
             script's result later (L04, 31 Dec 2026: TraceLoop with-if)

  Draws the formula bar, the rows of the year (the sheet's row number, column
  A the year, B the month, the column itself) and, with "whole column", every
  cell of the column as a tick under the grid, the rows of the grid marked on
  it. A mark is a value below 0. Buttons AVERAGE, AVERAGEIF, script; the
  switch "12 cells" / "whole column"; reset. The three results stay in the
  readout ("–" until pressed) and follow the switch.

  Numbers checked (data2027/p4_co2.json; p4.json co2.sdev_1974.*, co2.sdev.*,
  co2.marks.sdev, co2.sheet_sdev_range, run.sdev_mean_py):
    1974 is rows 233 to 244: −9.99 four times, then 0.31, 0.37, 0.24, 0.31,
      0.47, 0.22, 0.43, 0.29
    12 cells: =AVERAGE(G233:G244) −37.32 ÷ 12 = −3.11 ppm, 4 marks;
      =AVERAGEIF(G233:G244;">0") 2.64 ÷ 8 = 0.33 ppm; the script prints 8 0.33
    whole column: G43:G867, 825 cells, 196 marks: −1638.20 ÷ 825 = −1.99 ppm;
      0.51 ppm from 629 cells; the script prints 629 0.51
    no cell is exactly 0, so "above 0" and "not below 0" take the same cells
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, round } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  column: { type: String, default: 'sdev' },
  year: { type: Number, default: 1974 },
  unit: { type: String, default: 'ppm' },
  letter: { type: String, default: '' },
  syncId: { type: String, default: '' },
  script: { type: Boolean, default: true },
})

const data = useData(() => props.src)
const col = computed(() => data.value?.[props.column] ?? [])
const ready = computed(() => col.value.length > 0)
const firstLine = computed(() => data.value?.first_line ?? 1)
// The file's columns: year, month, decimal date, then the lists named in `columns`.
const letter = computed(() => props.letter || String.fromCharCode(65 + 3 + Math.max(0, (data.value?.columns ?? []).indexOf(props.column))))
const i0 = computed(() => {
  const [y, m] = String(data.value?.first ?? '').split('-').map(Number)
  return (props.year - y) * 12 + 1 - m              // the place of January of `year` in the list
})
const rows = computed(() => Array.from({ length: 12 }, (_, k) => ({ i: i0.value + k, line: firstLine.value + i0.value + k, month: k + 1, v: col.value[i0.value + k] })))

const state = useDemoSync(`AverageWithMark${props.syncId}`, { shown: [], last: null, range: 'cells' })
const whole = computed(() => state.range === 'column')
const span = computed(() => (whole.value ? [0, col.value.length - 1] : [i0.value, i0.value + 11]))
const rangeText = computed(() => `${letter.value}${firstLine.value + span.value[0]}:${letter.value}${firstLine.value + span.value[1]}`)

const KINDS = props.script ? ['average', 'averageif', 'script'] : ['average', 'averageif']
const takes = { average: () => true, averageif: (v) => v > 0, script: (v) => !(v < 0) }
function result(kind) {
  let total = 0
  let count = 0
  let marks = 0
  for (let i = span.value[0]; i <= span.value[1]; i++) {
    const v = col.value[i]
    if (!takes[kind](v)) continue
    total = total + v
    count = count + 1
    if (v < 0) marks += 1
  }
  return { count, marks, mean: total / count }
}
const results = computed(() => Object.fromEntries(KINDS.map((k) => [k, result(k)])))
const used = (i) => state.last != null && i >= span.value[0] && i <= span.value[1] && takes[state.last](col.value[i])
const formula = computed(() => ({
  average: `=AVERAGE(${rangeText.value})`,
  averageif: `=AVERAGEIF(${rangeText.value};">0")`,
  script: 'a script: cells below 0 skipped',
}[state.last] ?? ''))

function press(kind) {
  if (!state.shown.includes(kind)) state.shown.push(kind)
  state.last = kind
}
const cellsWord = (k) => `${fmt(k)} ${k === 1 ? 'cell' : 'cells'}`
const readout = computed(() => KINDS.map((kind) => {
  const label = { average: 'AVERAGE', averageif: 'AVERAGEIF', script: 'script prints' }[kind]
  if (!state.shown.includes(kind)) return { label, value: '–', tone: 'dim' }
  const r = results.value[kind]
  const tone = r.marks ? 'warn' : state.last === kind ? 'accent' : undefined
  if (kind === 'script') return { label, value: `${fmt(r.count)} ${fmt(round(r.mean, 2))}`, tone }
  return { label, value: fmt(r.mean, { digits: 2 }), unit: props.unit, tone, note: r.marks ? `${cellsWord(r.count)}, ${fmt(r.marks)} of them marks` : cellsWord(r.count) }
}))

// ---- the sheet: a formula bar, a header row and twelve rows; under them the whole column as ticks ----
const box = usePlotBox()
const geo = computed(() => {
  const { w, h } = box
  if (w < 200 || h < 150) return null
  const bar = 28
  const strip = 36
  const rowH = Math.max(14, Math.min(24, (h - bar - 8 - strip - 8 - 2) / 13))
  const top = bar + 8
  const num = 52
  const rest = w - 2 - num
  const widths = [num, rest * 0.24, rest * 0.24, rest * 0.14, rest * 0.38]
  const xs = [1]
  for (const cw of widths) xs.push(xs[xs.length - 1] + cw)
  const bottom = top + 13 * rowH
  return { w, bar, rowH, top, xs, widths, bottom, stripY: bottom + 12, right: xs[5] }
})
const mid = (k) => geo.value.xs[k] + geo.value.widths[k] / 2
const rowY = (r) => geo.value.top + (r + 1) * geo.value.rowH       // the top of data row r (0 to 11)
const ticks = computed(() => {
  const g = geo.value
  const out = { plain: '', used: '', mark: '' }
  if (!g || !whole.value) return out
  const n = col.value.length
  const x0 = g.xs[0]
  const wide = g.right - x0
  for (let i = 0; i < n; i++) {
    const x = (x0 + ((i + 0.5) / n) * wide).toFixed(2)
    const seg = `M${x} ${g.stripY + 17}v13`
    if (!used(i)) out.plain += seg
    else if (col.value[i] < 0) out.mark += seg
    else out.used += seg
  }
  const a = x0 + (i0.value / n) * wide
  const b = x0 + ((i0.value + 12) / n) * wide
  out.window = { a, b, mid: (a + b) / 2 }
  return out
})
const label = computed(() => (ready.value ? `column ${letter.value}, rows ${firstLine.value + i0.value} to ${firstLine.value + i0.value + 11}; ${formula.value || 'no formula yet'}` : ''))
</script>

<template>
  <DemoFrame class="awm" :ready="ready" side="16.5rem" instruction="Press each button: which cells does it use?">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <g v-if="geo" class="awm-sheet">
          <rect class="awm-bar" x="1" y="1" :width="geo.right - 1" :height="geo.bar - 2" rx="3" />
          <text class="awm-fx" x="13" :y="geo.bar / 2" dominant-baseline="central">fx</text>
          <text class="awm-formula" :class="{ 'awm-words': state.last === 'script' }" x="44" :y="geo.bar / 2" dominant-baseline="central">{{ formula }}</text>

          <!-- the header: the column letters -->
          <rect class="awm-head" :x="geo.xs[0]" :y="geo.top" :width="geo.right - geo.xs[0]" :height="geo.rowH" />
          <text class="awm-letter" :x="mid(1)" :y="geo.top + geo.rowH / 2" text-anchor="middle" dominant-baseline="central">A</text>
          <text class="awm-letter" :x="mid(2)" :y="geo.top + geo.rowH / 2" text-anchor="middle" dominant-baseline="central">B</text>
          <text class="awm-letter" :x="mid(3)" :y="geo.top + geo.rowH / 2" text-anchor="middle" dominant-baseline="central">…</text>
          <text class="awm-letter" :x="mid(4)" :y="geo.top + geo.rowH / 2" text-anchor="middle" dominant-baseline="central">{{ letter }}</text>

          <!-- the grid lines -->
          <path class="awm-grid" :d="Array.from({ length: 14 }, (_, r) => `M${geo.xs[0]} ${geo.top + r * geo.rowH}H${geo.right}`).join('') + geo.xs.map((x) => `M${x} ${geo.top}V${geo.bottom}`).join('')" />

          <g v-for="(row, r) in rows" :key="row.line">
            <rect v-if="used(row.i)" class="awm-lit" :class="{ 'awm-lit-mark': row.v < 0 }" :x="geo.xs[4] + 1" :y="rowY(r) + 1" :width="geo.widths[4] - 2" :height="geo.rowH - 2" rx="2" />
            <text class="awm-num" :x="mid(0)" :y="rowY(r) + geo.rowH / 2" text-anchor="middle" dominant-baseline="central">{{ row.line }}</text>
            <text class="awm-cell awm-quiet" :x="geo.xs[2] - 12" :y="rowY(r) + geo.rowH / 2" text-anchor="end" dominant-baseline="central">{{ year }}</text>
            <text class="awm-cell awm-quiet" :x="geo.xs[3] - 12" :y="rowY(r) + geo.rowH / 2" text-anchor="end" dominant-baseline="central">{{ row.month }}</text>
            <text class="awm-cell" :class="{ 'awm-mark': row.v < 0 && used(row.i), 'awm-skipped': state.last != null && !used(row.i) }" :x="geo.xs[5] - 12" :y="rowY(r) + geo.rowH / 2" text-anchor="end" dominant-baseline="central">{{ fmt(row.v, { digits: 2 }) }}</text>
          </g>

          <!-- the whole column, a tick a cell -->
          <g v-if="whole">
            <path class="awm-tick" :d="ticks.plain" />
            <path class="awm-tick awm-tick-used" :d="ticks.used" />
            <path class="awm-tick awm-tick-mark" :d="ticks.mark" />
            <path class="awm-window" :d="`M${ticks.window.a} ${geo.stripY + 13}v-4H${ticks.window.b}v4`" />
            <text class="awm-note" :x="ticks.window.mid" :y="geo.stripY + 4" text-anchor="middle">rows {{ firstLine + i0 }}–{{ firstLine + i0 + 11 }}</text>
            <text class="awm-note" :x="geo.right" :y="geo.stripY + 4" text-anchor="end">column {{ letter }}, rows {{ firstLine }}–{{ firstLine + col.length - 1 }}: a tick a cell</text>
          </g>
        </g>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="[{ id: 'average', label: 'AVERAGE' }, { id: 'averageif', label: 'AVERAGEIF' }, ...(script ? [{ id: 'script', label: 'script' }] : [])]" :active="state.last" @press="press" />
      <DemoButtons :buttons="[{ id: 'cells', label: '12 cells' }, { id: 'column', label: 'whole column' }]" :active="state.range" reset @press="(id) => (state.range = id)" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.awm-sheet text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; letter-spacing: 0; font-size: var(--fig-tick-label); }
.awm-bar { fill: var(--panel); stroke: var(--hair-strong); stroke-width: 1; }
.awm-sheet .awm-fx { fill: var(--dim); font-style: italic; font-family: var(--font-figure); font-size: var(--fig-axis-label); }
.awm-sheet .awm-formula { fill: var(--fg); font-family: var(--font-mono); font-size: var(--fig-axis-label); }
.awm-sheet .awm-formula.awm-words { font-family: var(--font-sans); }
.awm-head { fill: var(--panel); }
.awm-grid { fill: none; stroke: var(--hair-strong); stroke-width: 1; }
.awm-letter, .awm-num, .awm-note { fill: var(--dim); }
.awm-cell { fill: var(--fg); }
.awm-cell.awm-quiet { fill: var(--fg-2); }
.awm-cell.awm-skipped { fill: var(--dim); }
.awm-cell.awm-mark { fill: var(--warn); }
.awm-lit { fill: color-mix(in srgb, var(--demo-c1) 14%, transparent); stroke: var(--demo-c1); stroke-width: 1; }
.awm-lit.awm-lit-mark { fill: color-mix(in srgb, var(--warn) 14%, transparent); stroke: var(--warn); }
.awm-tick { fill: none; stroke: var(--dim); stroke-width: 0.6; opacity: 0.55; }
.awm-tick.awm-tick-used { stroke: var(--demo-c1); opacity: 1; }
.awm-tick.awm-tick-mark { stroke: var(--warn); opacity: 1; stroke-width: 0.8; }
.awm-window { fill: none; stroke: var(--fg); stroke-width: 1; }
</style>
