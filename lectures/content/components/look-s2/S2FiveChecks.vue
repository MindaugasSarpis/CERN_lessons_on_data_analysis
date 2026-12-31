<!--
  S2FiveChecks: the five checks of Lecture 7 with their counts, in the look
  proposal (r27-s2). On the slide: five names and five counts, large; a count
  above 0 in the warning colour. A press on a check opens its rule (the text
  the old form set in small type in every row); a press on a mistake plants
  it and the counts change. The data and the states are those of FiveChecks
  (data2027/p8_tables.json, key five_checks): this component runs no rule.
-->
<script setup>
import { computed, ref } from 'vue'
import { useData } from '../demo/useData.js'
import { useDemoSync } from '../demo/useDemoSync.js'

const data = useData('p8_tables')
const t = computed(() => data.value?.five_checks ?? null)
const state = useDemoSync('S2FiveChecks', { id: '', rule: '' })
const opening = computed(() => t.value?.states[0] ?? null)
const now = computed(() => t.value?.states.find((s) => s.id === state.id) ?? opening.value)
const rows = computed(() => (t.value?.rules ?? []).map((r) => {
  const c = now.value.counts
  const n = r.id === 'completeness' ? c.completeness_rows : c[r.id]
  const was = r.id === 'completeness' ? opening.value.counts.completeness_rows : opening.value.counts[r.id]
  return { ...r, n, rose: n > was }
}))
const rule = computed(() => t.value?.rules.find((r) => r.id === state.rule) ?? null)
function plant(id) { state.id = state.id === id ? '' : id }
function show(id) { state.rule = state.rule === id ? '' : id }
</script>

<template>
  <div v-if="t" class="s2-five">
    <div class="s2-five-rows">
      <button v-for="r in rows" :key="r.id" type="button" class="s2-five-row" :class="{ open: state.rule === r.id, rose: r.rose }" @click="show(r.id)">
        <span class="s2-five-name">{{ r.check }}</span>
        <span class="s2-five-n" :class="{ zero: r.n === 0 }">{{ r.n }}</span>
      </button>
    </div>
    <div class="s2-five-side">
      <div class="s2-five-label">plant a mistake</div>
      <button v-for="s in t.states.slice(1)" :key="s.id" type="button" class="demo-btn" :class="{ on: state.id === s.id }" @click="plant(s.id)">{{ s.label }}</button>
      <div class="s2-five-tab">{{ now.rows }} rows</div>
    </div>
    <div class="s2-five-line">
      <template v-if="rule"><b>{{ rule.check }}:</b> {{ rule.rule }}</template>
      <template v-else>{{ now.edit }}</template>
    </div>
  </div>
</template>

<style scoped>
.s2-five { display: grid; grid-template-columns: 1fr 13rem; gap: 0 3.5rem; align-items: start; }
.s2-five-rows { display: flex; flex-direction: column; }
.s2-five-row {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  font: inherit;
  font-size: 2rem;
  color: var(--fg);
  background: none;
  border: none;
  border-bottom: 1px solid var(--hair);
  padding: 0.32em 0;
  cursor: pointer;
  text-align: left;
}
.s2-five-row:last-child { border-bottom-color: transparent; }
.s2-five-row.open .s2-five-name { color: var(--accent); }
.s2-five-row:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.s2-five-n { font-weight: 600; font-variant-numeric: tabular-nums; color: var(--warn); }
.s2-five-n.zero { color: var(--ok); }
.s2-five-side { display: flex; flex-direction: column; align-items: flex-start; gap: 0.5rem; padding-top: 0.5rem; }
.s2-five-side .demo-btn { font-size: 1.0625rem; padding-top: 0.3em; padding-bottom: 0.3em; cursor: pointer; }
.s2-five-label { font-size: 1rem; color: var(--dim); margin-bottom: 0.2rem; }
.s2-five-tab { font-size: 1.125rem; color: var(--fg-2); margin-top: 0.8rem; font-variant-numeric: tabular-nums; }
.s2-five-line { grid-column: 1 / -1; margin-top: 1.3rem; min-height: 3.4rem; font-size: 1.25rem; line-height: 1.35; color: var(--fg-2); }
.s2-five-line b { color: var(--accent); font-weight: 500; }
</style>
