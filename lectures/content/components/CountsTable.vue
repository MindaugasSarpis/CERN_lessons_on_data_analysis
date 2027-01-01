<!--
  CountsTable — a table of counts with its margins, and a condition as a
  smaller table: a click on a column or a row counts only its rows, and each
  cell left shows its count ÷ the margin.

    <CountsTable src="p8_penguins" field="species_by_island" margin-label="all"
                 instruction="Click an island or a species to count only its birds."
                 class="fig-fill mt-sm" />

  Props
    src, field    the data file and the key of { rows, cols, counts } (counts
                  by row, then by column)
    marginLabel   the word of the margins ("all")
    instruction   the line at the foot
    syncId        a suffix for a second copy on one slide

  Controls. A click on a column head or a row head makes it the condition:
  the rest dims, its head and its margin are outlined, and each of its cells
  shows count ÷ margin; the readout writes P(row | column) for each. A click
  on a cell writes both conditionals of that cell. "no condition": each cell
  as a share of the total. A second click on the condition, or "reset", gives
  the table of counts back. A share prints with two decimals, and bare when
  it is exactly 0 or 1.

  Colours. In week 8 --c1, --c2 and --c3 are the species (the swatches before
  the row heads) and --accent has the hue of --c1, so the condition is marked
  by dimming the rest and an outline in --fg, not by a fill.

  Numbers checked (data2027/p8_penguins.json, key species_by_island; p8.json
  cond_given_*, shares_of_344; brief P8, section 3.3)
    the table   Adelie 44, 56, 52 | 152 · Chinstrap 0, 68, 0 | 68 · Gentoo 124, 0, 0 | 124 ·
                all 168, 124, 52 | 344
    Dream       56 ÷ 124 = 0.45, 68 ÷ 124 = 0.55, 0 ÷ 124 = 0
    Adelie      44 ÷ 152 = 0.29, 56 ÷ 152 = 0.37, 52 ÷ 152 = 0.34
    Biscoe      0.26, 0, 0.74 · Torgersen 52 ÷ 52 = 1, 0, 0 · Chinstrap 0, 1, 0 · Gentoo 1, 0, 0
    the cell (Adelie, Dream)   P(Adelie | Dream) = 56 ÷ 124 = 0.45, P(Dream | Adelie) = 56 ÷ 152 = 0.37
    no condition   56 ÷ 344 = 0.16 (0.13, 0.16, 0.15 · 0, 0.20, 0 · 0.36, 0, 0)
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, required: true },
  marginLabel: { type: String, default: 'all' },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const t = computed(() => data.value?.[props.field] ?? null)
const ready = computed(() => !!t.value)
const rows = computed(() => t.value?.rows ?? [])
const cols = computed(() => t.value?.cols ?? [])
const counts = computed(() => t.value?.counts ?? [])
const rowSum = computed(() => counts.value.map((r) => r.reduce((s, v) => s + v, 0)))
const colSum = computed(() => cols.value.map((_, c) => counts.value.reduce((s, r) => s + r[c], 0)))
const total = computed(() => rowSum.value.reduce((s, v) => s + v, 0))

// cond: null (the counts) · { kind: 'col' | 'row', k } · { kind: 'cell', r, c } · { kind: 'none' }
const state = useDemoSync(`CountsTable${props.syncId}`, { cond: null })
const cond = computed(() => state.cond)
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b)
function set(next) { state.cond = same(state.cond, next) ? null : next }

const share = (n, of) => {
  const v = n / of
  return v === 0 || v === 1 ? fmt(v) : fmt(v, { digits: 2 })
}
const lit = (r, c) => {
  const k = cond.value
  if (!k) return true
  if (k.kind === 'none') return true
  if (k.kind === 'col') return c === k.k
  if (k.kind === 'row') return r === k.k
  return r === k.r && c === k.c
}
// what a cell divides by, when it shows a division
const below = (r, c) => {
  const k = cond.value
  if (!k || k.kind === 'cell') return null
  if (k.kind === 'none') return total.value
  if (k.kind === 'col') return c === k.k ? colSum.value[c] : null
  return r === k.k ? rowSum.value[r] : null
}
const cells = computed(() => rows.value.map((_, r) => cols.value.map((_, c) => {
  const n = counts.value[r][c]
  const of = below(r, c)
  return { n: fmt(n), lit: lit(r, c), division: of ? `÷ ${fmt(of)} = ${share(n, of)}` : '', picked: cond.value?.kind === 'cell' && cond.value.r === r && cond.value.c === c }
})))
const headOn = (kind, k) => {
  const c = cond.value
  if (!c) return false
  if (c.kind === kind) return c.k === k
  if (c.kind === 'cell') return (kind === 'row' ? c.r : c.c) === k
  return false
}
const marginOn = (kind, k) => cond.value?.kind === kind && cond.value.k === k
const dimHead = (kind, k) => {
  const c = cond.value
  if (!c || c.kind === 'none') return false
  if (c.kind === 'cell') return !headOn(kind, k)
  return c.kind === kind ? c.k !== k : false
}

const given = (a, b) => `P(${a} | ${b})`
const readout = computed(() => {
  const k = cond.value
  if (!k) return [{ label: `${props.marginLabel}`, value: fmt(total.value) }]
  if (k.kind === 'none') return [{ wide: 'each count ÷ the total', tone: 'dim' }, { label: 'the total', value: fmt(total.value) }]
  if (k.kind === 'col') {
    return [
      { label: `${cols.value[k.k]}`, value: fmt(colSum.value[k.k]) },
      ...rows.value.map((name, r) => ({ wide: `${given(name, cols.value[k.k])} = ${share(counts.value[r][k.k], colSum.value[k.k])}` })),
    ]
  }
  if (k.kind === 'row') {
    return [
      { label: `${rows.value[k.k]}`, value: fmt(rowSum.value[k.k]) },
      ...cols.value.map((name, c) => ({ wide: `${given(name, rows.value[k.k])} = ${share(counts.value[k.k][c], rowSum.value[k.k])}` })),
    ]
  }
  const n = counts.value[k.r][k.c]
  return [
    { wide: given(rows.value[k.r], cols.value[k.c]), tone: 'dim' },
    { wide: `= ${fmt(n)} ÷ ${fmt(colSum.value[k.c])} = ${share(n, colSum.value[k.c])}` },
    { wide: given(cols.value[k.c], rows.value[k.r]), tone: 'dim' },
    { wide: `= ${fmt(n)} ÷ ${fmt(rowSum.value[k.r])} = ${share(n, rowSum.value[k.r])}` },
  ]
})
const active = computed(() => (cond.value?.kind === 'none' ? 'none' : null))
</script>

<template>
  <DemoFrame class="ctb" :ready="ready" :instruction="instruction">
    <template #plot>
      <div class="ctb-wrap">
        <table class="ctb-table" :style="{ '--ctb-cols': cols.length }">
          <thead>
            <tr>
              <th class="ctb-corner" />
              <th
                v-for="(name, c) in cols"
                :key="name"
                class="ctb-head ctb-click"
                :class="{ 'ctb-on': headOn('col', c), 'ctb-dim': dimHead('col', c) }"
                :data-demo-button="`col-${name}`"
                @pointerdown.stop
                @click="set({ kind: 'col', k: c })"
              >{{ name }}</th>
              <th class="ctb-head ctb-margin">{{ marginLabel }}</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="(name, r) in rows" :key="name">
              <th
                class="ctb-head ctb-rowhead ctb-click"
                :class="{ 'ctb-on': headOn('row', r), 'ctb-dim': dimHead('row', r) }"
                :data-demo-button="`row-${name}`"
                @pointerdown.stop
                @click="set({ kind: 'row', k: r })"
              ><span class="ctb-swatch" :style="{ background: `var(--demo-c${r + 1})` }" />{{ name }}</th>
              <td
                v-for="(cell, c) in cells[r]"
                :key="c"
                class="ctb-cell ctb-click"
                :class="{ 'ctb-dim': !cell.lit, 'ctb-picked': cell.picked }"
                :data-demo-button="`cell-${name}-${cols[c]}`"
                @pointerdown.stop
                @click="set({ kind: 'cell', r, c })"
              ><span class="ctb-n">{{ cell.n }}</span><span class="ctb-div">{{ cell.division || ' ' }}</span></td>
              <td class="ctb-cell ctb-margin" :class="{ 'ctb-on': marginOn('row', r), 'ctb-dim': cond && cond.kind !== 'none' && !headOn('row', r) }"><span class="ctb-n">{{ fmt(rowSum[r]) }}</span><span class="ctb-div"> </span></td>
            </tr>
            <tr class="ctb-foot">
              <th class="ctb-head ctb-rowhead ctb-margin">{{ marginLabel }}</th>
              <td v-for="(n, c) in colSum" :key="c" class="ctb-cell ctb-margin" :class="{ 'ctb-on': marginOn('col', c), 'ctb-dim': cond && cond.kind !== 'none' && !headOn('col', c) }"><span class="ctb-n">{{ fmt(n) }}</span></td>
              <td class="ctb-cell ctb-margin" :class="{ 'ctb-on': cond && cond.kind === 'none' }"><span class="ctb-n">{{ fmt(total) }}</span></td>
            </tr>
          </tbody>
        </table>
      </div>
    </template>

    <template #controls>
      <DemoButtons :buttons="[{ id: 'none', label: 'no condition' }]" :active="active" reset @press="set({ kind: 'none' })" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.ctb-wrap {
  display: flex;
  align-items: center;
  justify-content: center;
  min-width: 0;
  min-height: 0;
  border: 1px solid var(--hair);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.015);
  padding: 0.4rem 0.8rem;
  overflow: hidden;
}
.ctb-table {
  width: 100%;
  table-layout: fixed;
  border-collapse: separate;
  border-spacing: 0.3rem 0.25rem;
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
  margin: 0;
}
.ctb-table tr { border: none; background: none; }
.ctb-table th,
.ctb-table td {
  border: 1px solid transparent;
  border-radius: 5px;
  padding: 0.42rem 0.5rem;
  text-align: right;
  vertical-align: baseline;          /* a row's name on the line of its counts */
  font-weight: 400;
  color: var(--fg);
  background: none;
  transition: opacity 0.3s var(--ease), border-color 0.3s var(--ease);
}
.ctb-head { color: var(--fg-2); font-size: 0.82rem; line-height: 1.2; white-space: nowrap; }
.ctb-rowhead { text-align: left !important; }
.ctb-corner { width: 7.2rem; }
.ctb-click { cursor: pointer; }
.ctb-click:hover { border-color: var(--hair-strong); }
.ctb-swatch { display: inline-block; width: 0.6rem; height: 0.6rem; border-radius: 2px; margin-right: 0.45rem; }
.ctb-cell { line-height: 1.2; }
.ctb-n { display: block; font-size: 0.9rem; }
.ctb-div { display: block; min-height: 1.05rem; font-size: 0.82rem; line-height: 1.05rem; color: var(--fg-2); white-space: nowrap; }
.ctb-margin { color: var(--dim) !important; }
.ctb-margin .ctb-n { color: var(--dim); }
.ctb-foot .ctb-cell,
.ctb-foot .ctb-head { border-top-color: transparent; }
.ctb-on { border-color: var(--fg) !important; color: var(--fg) !important; }
.ctb-on .ctb-n { color: var(--fg); }
.ctb-picked { border-color: var(--fg) !important; }
.ctb-dim { opacity: 0.32; }
@media (prefers-reduced-motion: reduce) {
  .ctb-table th,
  .ctb-table td { transition: none; }
}
</style>
