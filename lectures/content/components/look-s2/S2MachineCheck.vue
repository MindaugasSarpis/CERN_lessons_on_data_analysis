<!--
  S2MachineCheck: a result by hand beside the machine's, in the look proposal
  (r27-s2). On the slide: the two results, large. A press (Slidev's click 1)
  opens what stood in small type on the old form: what was asked, of which
  tool, when, whether code ran, and the two results in full.

    ---
    clicks: 1
    ---
    <S2MachineCheck hand-short="43.92 mm" machine-short="43.92 mm" machine-note="in all three runs"
      asked="…" tool="…" date="…" ran="…" hand="…" machine="…" />
-->
<script setup>
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'

defineProps({
  handShort: { type: String, required: true },
  handNote: { type: String, default: '' },
  machineShort: { type: String, required: true },
  machineNote: { type: String, default: '' },
  asked: { type: String, default: '' },
  tool: { type: String, default: '' },
  date: { type: String, default: '' },
  ran: { type: String, default: '' },
  hand: { type: String, default: '' },
  machine: { type: String, default: '' },
})
const { $clicks, $nav } = useSlideContext()
const open = computed(() => ($clicks?.value ?? 0) >= 1)
function toggle() { if ($nav?.value) $nav.value.clicks = open.value ? 0 : 1 }
</script>

<template>
  <div class="s2-mc">
    <div class="s2-mc-pair">
      <div><div class="s2-mc-who">By hand</div><div class="s2-mc-val">{{ handShort }}</div><div class="s2-mc-note">{{ handNote }}</div></div>
      <div><div class="s2-mc-who">The machine</div><div class="s2-mc-val">{{ machineShort }}</div><div class="s2-mc-note">{{ machineNote }}</div></div>
    </div>
    <button type="button" class="s2-mc-more" :aria-expanded="open" @click="toggle">{{ open ? 'close' : 'what was asked' }}</button>
    <dl v-if="open" class="s2-mc-detail">
      <dt>Asked</dt><dd>“{{ asked }}”</dd>
      <dt>Of</dt><dd>{{ tool }}</dd>
      <dt>When</dt><dd>{{ date }} · code ran: {{ ran }}</dd>
      <dt>By hand</dt><dd>{{ hand }}</dd>
      <dt>The machine</dt><dd>{{ machine }}</dd>
    </dl>
  </div>
</template>

<style scoped>
.s2-mc-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 3rem; }
.s2-mc-who { font-size: 1.25rem; color: var(--dim); margin-bottom: 0.5rem; }
.s2-mc-val { font-size: 4.75rem; font-weight: 600; line-height: 1; letter-spacing: -0.04em; color: var(--num); white-space: nowrap; font-variant-numeric: tabular-nums; }
.s2-mc-note { font-size: 1.25rem; color: var(--num-name); margin-top: 0.7rem; min-height: 1.6rem; }
.s2-mc-more {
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
.s2-mc-more:hover, .s2-mc-more:focus-visible { border-color: var(--accent); color: var(--accent); outline: none; }
.s2-mc-detail {
  position: absolute;
  left: 0;
  right: 0;
  top: 5.2rem;
  bottom: 0;
  z-index: 2;
  margin: 0;
  background: var(--bg);
  padding: 0.6rem 3.5rem 4.6rem;
  display: grid;
  grid-template-columns: 8rem 1fr;
  gap: 0.75rem 1.4rem;
  align-content: center;
  font-size: 1.125rem;
  line-height: 1.35;
}
.s2-mc-detail dt { color: var(--dim); }
.s2-mc-detail dd { margin: 0; color: var(--fg); }
</style>
