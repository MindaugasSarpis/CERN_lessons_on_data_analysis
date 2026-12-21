<!--
  DemoReadout — the numbers of a demo's state, label and value in rows, in
  tabular figures.

    <DemoReadout :rows="[
      { label: '*S*', value: fmt(S, { digits: 3 }), unit: '°C²', tone: 'accent' },
      { label: '*σ_i*', value: '0.724', unit: '°C', note: 'the scatter of one year about the line' },
      { wide: '0.90 + 0.20 + 0.21 + 1.74 ≈ 3.06' },
    ]" />

  A row: label and value (both take the kit's symbol markup; a value is a text
  already printed by fmt.js), unit, tone ('accent', 'warn', 'ok', 'dim'), note
  (a line in --dim under the row), or wide (one text across both columns).
  The default slot follows the rows (a table, a status line).
-->
<script setup>
import DemoSym from './DemoSym.vue'
import './demo.css'

defineProps({
  rows: { type: Array, default: () => [] },
})
</script>

<template>
  <div class="demo-readout">
    <template v-for="(r, i) in rows" :key="i">
      <div v-if="r.wide != null" class="demo-row-wide" :class="r.tone ? `demo-tone-${r.tone}` : null"><DemoSym :text="r.wide" /></div>
      <template v-else>
        <span class="demo-row-label"><DemoSym :text="r.label" /></span>
        <span class="demo-row-value" :class="r.tone ? `demo-tone-${r.tone}` : null"><DemoSym :text="String(r.value)" /><span v-if="r.unit" class="demo-row-unit">{{ r.unit === '%' ? '' : ' ' }}{{ r.unit }}</span></span>
        <div v-if="r.note" class="demo-row-note"><DemoSym :text="r.note" /></div>
      </template>
    </template>
    <slot />
  </div>
</template>
