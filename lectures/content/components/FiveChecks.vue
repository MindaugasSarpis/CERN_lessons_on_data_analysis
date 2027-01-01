<!--
  FiveChecks — the table of five checks with their counts, and the same
  checks counted again after one mistake is planted in the table: a zero says
  something only if the rule can catch a mistake.

    <FiveChecks src="p8_tables" field="five_checks"
                instruction="Plant a mistake and read which check counts it."
                class="fig-fill mt-sm" />

  Props
    src, field    the data file and the key of { rules, states }: rules is
                  [{ id, check, rule }]; a state is { id, label, edit, rows,
                  counts, found } (the first one the table as published)
    instruction   the line at the foot
    syncId        a suffix for a second copy on one slide

  The component runs no rule. The week's data script runs the five rules on
  the table once per state (figures/src/data2027/
  p8_08_describing_data_and_probability.py, run_checks) and writes the counts
  and what was found; a button shows that state. A count above 0 is --warn, a
  zero --ok. Under the table: what was planted. In the column: the buttons,
  the number of rows, and the checks whose count rose.

  Numbers checked (data2027/p8_tables.json, key five_checks; p8.json na_*,
  check_*, fivechecks_*; brief P8, slide 10)
    opening          Completeness 11 rows (19 cells) · Validity 0 · Uniqueness 0 ·
                     Consistency 0 (2 birds have none; smallest length − depth 13.5 mm) ·
                     Units 0 (found 32.1–59.6, 13.1–21.5, 172–231 mm, 2700–6300 g)
    "mass in kg"     row 1: 3750 → 3.75: Units 1, found 3.75–6300 g
    "row 1 twice"    345 rows: Uniqueness 1
    "NA as −999"     rows 4 and 272, 8 cells: Completeness 11 (11 cells), Consistency 2
                     (none without measurements; smallest length − depth 0 mm), Units 2
    "a depth erased" row 1: 18.7 → NA: Completeness 12 (20 cells), Consistency 1
    "adelie"         row 1: Adelie → adelie: Validity 1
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
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const t = computed(() => data.value?.[props.field] ?? null)
const ready = computed(() => !!t.value)
const state = useDemoSync(`FiveChecks${props.syncId}`, { id: '' })
const opening = computed(() => t.value?.states[0] ?? null)
const now = computed(() => t.value?.states.find((s) => s.id === state.id) ?? opening.value)
const buttons = computed(() => (t.value?.states ?? []).slice(1).map((s) => ({ id: s.id, label: s.label })))
function plant(id) { state.id = state.id === id ? '' : id }

const span = (lo, hi) => (lo < 0 ? `${fmt(lo)} to ${fmt(hi)}` : `${fmt(lo)}–${fmt(hi)}`)
// "32.1–59.6, 13.1–21.5, 172–231 mm, 2700–6300 g": a unit once, after the last range that has it
const found = (ranges) => ranges.map((r, i) => `${span(r.min, r.max)}${ranges[i + 1]?.unit === r.unit ? '' : ` ${r.unit}`}`).join(', ')
const count = (s, id) => (id === 'completeness' ? s.counts.completeness_rows : s.counts[id])
const detail = (s, id) => {
  if (id === 'completeness') return ` (${fmt(s.counts.completeness_cells)} cells)`
  if (id === 'validity') return ', the NA aside'
  if (id === 'consistency') {
    const none = s.found.none_measured
    return ` (${none ? `${fmt(none)} bird${none > 1 ? 's have' : ' has'} none` : 'no bird has none'}; smallest length − depth: ${fmt(s.found.min_length_minus_depth)} ${s.found.ranges[0]?.unit ?? ''})`
  }
  if (id === 'units') return ` (found: ${found(s.found.ranges)})`
  return ''
}
const lines = computed(() => {
  const s = now.value
  const o = opening.value
  if (!s) return []
  return t.value.rules.map((r) => {
    const n = count(s, r.id)
    return { ...r, n: fmt(n), bad: n > 0, detail: detail(s, r.id), rose: n > count(o, r.id), changed: n !== count(o, r.id) || detail(s, r.id) !== detail(o, r.id) }
  })
})
const readout = computed(() => {
  const s = now.value
  if (!s) return []
  const out = [{ label: 'rows in the table', value: fmt(s.rows) }]
  if (s !== opening.value) {
    const rose = lines.value.filter((l) => l.rose)
    out.push({ wide: 'counted by', tone: 'dim' })
    for (const l of rose) out.push({ wide: l.check, tone: 'warn' })
    if (!rose.length) out.push({ wide: 'no check' })
  }
  return out
})
// a text in the pieces a line may break between: after each comma and semicolon
const parts = (text) => String(text ?? '').split(/(?<=[,;]) /)
</script>

<template>
  <DemoFrame class="fck" :ready="ready" side="12rem" :instruction="instruction">
    <template #plot>
      <div v-if="now" class="fck-wrap">
        <table class="fck-table">
          <thead>
            <tr><th>Check</th><th>The rule, written before the count</th><th>Rows that break it</th></tr>
          </thead>
          <tbody>
            <tr v-for="l in lines" :key="l.id" :class="{ 'fck-changed': l.changed }">
              <td class="fck-name">{{ l.check }}</td>
              <td><template v-for="(g, k) in parts(l.rule)" :key="k"><span class="fck-part">{{ g }}</span>{{ ' ' }}</template></td>
              <td><span class="fck-n" :class="l.bad ? 'fck-bad' : 'fck-good'">{{ l.n }}</span><span class="fck-detail"><template v-for="(g, k) in parts(l.detail)" :key="k"><span class="fck-part">{{ g }}</span>{{ ' ' }}</template></span></td>
            </tr>
          </tbody>
        </table>
        <p class="fck-edit" :class="{ 'fck-planted': now !== opening }">{{ now.edit }}</p>
      </div>
    </template>

    <template #controls>
      <DemoButtons :buttons="buttons" :active="state.id || null" reset @press="plant" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.fck-wrap {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 0.5rem;
  min-width: 0;
  min-height: 0;
  border: 1px solid var(--hair);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.015);
  padding: 0.5rem 0.8rem;
  overflow: hidden;
}
.fck-table {
  width: 100%;
  table-layout: fixed;          /* the columns hold still from one mistake to the next */
  border-collapse: collapse;
  font-family: var(--font-sans);
  font-size: 0.9rem;
  line-height: 1.3;
  font-variant-numeric: tabular-nums;
  margin: 0;
}
.fck-table tr { border: none; background: none; }
.fck-table th {
  font-weight: 400;
  font-size: 0.82rem;
  color: var(--dim);
  text-align: left;
  padding: 0 0.6rem 0.2rem 0;
  border: none;
  border-bottom: 1px solid var(--hair-strong);
  background: none;
  white-space: nowrap;
}
.fck-table td {
  text-align: left;
  vertical-align: top;
  padding: 0.28rem 0.6rem 0.28rem 0;
  color: var(--fg-2);
  border: none;
  border-bottom: 1px solid var(--hair);
  background: none;
}
.fck-table th:first-child { width: 7.4rem; }
.fck-table th:nth-child(2) { width: 38%; }
.fck-table th:last-child,
.fck-table td:last-child { padding-right: 0; }
.fck-name { color: var(--fg) !important; white-space: nowrap; }
/* a line breaks after a comma or a semicolon, never inside a range or before its unit */
.fck-part { white-space: nowrap; }
.fck-n { font-weight: 600; }
.fck-good { color: var(--ok); }
.fck-bad { color: var(--warn); }
.fck-detail { color: var(--fg-2); }
.fck-changed .fck-detail { color: var(--fg); }
.fck-edit { margin: 0; font-size: 0.9rem; line-height: 1.3; color: var(--dim); }
.fck-edit.fck-planted { color: var(--fg); }
</style>
