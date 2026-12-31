<!--
  S2DataCard: the data set of a lecture in the look proposal (r27-s2): its
  size as one number, one row of the file as it stands, and its source in one
  line. A press (Slidev's click 1) opens the rest of the registry's entry:
  who made it, the address and licence, the columns, how the file marks what
  it does not know. A second press closes it. Reads the same registry as
  DataCard (lectures/content/datasets.json), so both forms say the same.

    ---
    clicks: 1
    ---
    <S2DataCard id="palmer-penguins" deck="p8" count="344" unit="birds, one row each" credit="Palmer Station LTER, CC0" />
-->
<script setup>
import { computed, h } from 'vue'
import { useSlideContext } from '@slidev/client'
import registry from '../../datasets.json'

const props = defineProps({
  id: { type: String, required: true },
  deck: { type: String, required: true },
  count: { type: String, required: true },
  unit: { type: String, required: true },
  credit: { type: String, default: '' },
})
const { $clicks, $nav } = useSlideContext()
const open = computed(() => ($clicks?.value ?? 0) >= 1)
function toggle() { if ($nav?.value) $nav.value.clicks = open.value ? 0 : 1 }
const entry = computed(() => registry[props.id] || {})
const common = computed(() => entry.value.common || {})
const own = computed(() => entry.value.decks?.[props.deck] || {})
const Rich = (p) => String(p.text ?? '').split('`').map((part, i) => (i % 2 ? h('code', part) : part))
Rich.props = ['text']
</script>

<template>
  <div class="s2-data">
    <div class="s2-num">{{ count }}<span class="unit">{{ unit }}</span></div>
    <pre v-if="own.row_verbatim" class="s2-data-row"><code>{{ own.row_verbatim }}</code></pre>
    <p v-if="own.row_reading" class="s2-data-reading"><Rich :text="own.row_reading" /></p>
    <button type="button" class="s2-data-more" :aria-expanded="open" @click="toggle">{{ open ? 'close' : 'source and licence' }}</button>
    <div v-if="open" class="s2-data-detail">
      <dl>
        <dt>What</dt><dd><Rich :text="own.what" /></dd>
        <dt>Who made it</dt><dd><Rich :text="common.maker" /></dd>
        <dt>Address and licence</dt><dd>{{ common.address }}<br><Rich :text="common.licence" /></dd>
        <dt>Columns and size</dt><dd><Rich :text="own.columns_used" /><br><Rich :text="common.size" /></dd>
        <dt>What it does not know</dt><dd><Rich :text="common.mark" /></dd>
      </dl>
    </div>
    <div v-if="credit && !open" class="s2-data-credit">{{ credit }}</div>
  </div>
</template>

<style scoped>
.s2-data-row {
  margin: 1.8rem 0 0;
  padding: 0;
  background: none;
  font-family: var(--font-mono);
  font-size: 1.5rem;
  color: var(--fg);
  white-space: pre-wrap;
  overflow-wrap: anywhere;
}
.s2-data-row code { background: none; padding: 0; color: inherit; font-size: 1em; }
.s2-data-reading { margin: 0.5rem 0 0 !important; font-size: 1.25rem; color: var(--fg-2); max-width: 46rem; }
.s2-data-more {
  position: absolute;
  right: 3.5rem;
  bottom: 2rem;
  z-index: 3;
  font: inherit;
  font-size: 1rem;
  color: var(--fg);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 999px;
  padding: 0.3em 0.95em;
  cursor: pointer;
}
.s2-data-more:hover, .s2-data-more:focus-visible { border-color: var(--accent); color: var(--accent); outline: none; }
.s2-data-credit { position: absolute; left: 3.5rem; bottom: 2.25rem; font-size: 1rem; color: var(--dim); }
.s2-data-detail {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  top: 5.2rem;
  z-index: 2;
  background: var(--bg);
  padding: 0.6rem 3.5rem 4.6rem;
  display: flex;
  align-items: center;
}
.s2-data-detail dl { margin: 0; display: grid; grid-template-columns: 11.5rem 1fr; gap: 0.7rem 1.4rem; font-size: 1.125rem; line-height: 1.35; }
.s2-data-detail dt { color: var(--dim); }
.s2-data-detail dd { margin: 0; color: var(--fg); overflow-wrap: anywhere; }
.s2-data-detail :deep(code) { background: none; padding: 0; color: var(--num-name); font-size: 0.92em; }
</style>
