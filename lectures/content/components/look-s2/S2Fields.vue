<!--
  S2Fields: one line of a file, read field by field (look proposal, r27-s2).

    ---
    clicks: 6
    ---
    <S2Fields :fields="[{ text: '199.72.81.55', name: 'host', says: 'the computer that asked' }, …]" :wrap="3" />

  The line stands whole; each press lights the next field and writes its name
  and meaning under the line. `wrap`: the index of the field that starts the
  second row (a line of 87 characters does not fit one row at a size a room
  reads). A field can also be pressed with the pointer.
-->
<script setup>
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'

const props = defineProps({
  fields: { type: Array, required: true },
  wrap: { type: Number, default: -1 },
})
const { $clicks, $nav } = useSlideContext()
const at = computed(() => Math.min(props.fields.length, $clicks?.value ?? 0) - 1)
const now = computed(() => (at.value >= 0 ? props.fields[at.value] : null))
function pick(i) { if ($nav?.value) $nav.value.clicks = i + 1 }
</script>

<template>
  <div class="s2-fields">
    <div class="s2-fields-line">
      <template v-for="(f, i) in fields" :key="i">
        <span v-if="i === wrap" class="s2-fields-break"></span>
        <button type="button" class="s2-field" :class="{ on: i === at, seen: i < at }" @click="pick(i)">{{ f.text }}</button>
      </template>
    </div>
    <div class="s2-fields-read">
      <template v-if="now">
        <span class="s2-fields-name">{{ now.name }}</span>
        <span class="s2-fields-says">{{ now.says }}</span>
      </template>
      <span v-else class="s2-fields-hint">{{ fields.length }} fields, separated by spaces</span>
    </div>
  </div>
</template>

<style scoped>
.s2-fields-line {
  display: flex;
  flex-wrap: wrap;
  gap: 0.55rem 1ch;
  font-family: var(--font-mono);
  font-size: 1.9rem;
  line-height: 1.3;
}
.s2-fields-break { flex-basis: 100%; height: 0; }
.s2-field {
  font: inherit;
  color: var(--fg);
  background: none;
  border: none;
  border-bottom: 2px solid transparent;
  padding: 0 0 0.12em;
  cursor: pointer;
  white-space: pre;
  transition: color 0.25s var(--ease), border-color 0.25s var(--ease);
}
.s2-field.seen { color: var(--dim); }
.s2-field.on { color: var(--mark); border-bottom-color: var(--mark); }
.s2-field:focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; }
.s2-fields-read { margin-top: 2.6rem; min-height: 5.2rem; display: flex; flex-direction: column; gap: 0.3rem; }
.s2-fields-name { font-size: 2.6rem; font-weight: 600; letter-spacing: -0.02em; color: var(--mark); line-height: 1.05; }
.s2-fields-says { font-size: 1.5rem; color: var(--fg); }
.s2-fields-says :deep(code), .s2-fields-says { font-variant-numeric: tabular-nums; }
.s2-fields-hint { font-size: 1.5rem; color: var(--fg-2); }
</style>
