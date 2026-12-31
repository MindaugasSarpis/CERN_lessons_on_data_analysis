<!--
  S2Term: a terminal the lecturer steps through (look proposal, r27-s2).

    ---
    clicks: 1
    ---
    <S2Term :steps="[{ cmd: 'head -n 1 data/raw/jul95.log', out: ['199.72.81.55 - - …'] }]"
            :parts="[{ text: 'head', name: 'program' }, { text: '-n 1', name: 'option' }, …]" />

  One press, one thing: the first command stands typed; a press prints its
  output, the next press types the next command. `parts` names the words of
  the first command under them. The state is Slidev's click, so the
  presenter's window and the room's show the same.
-->
<script setup>
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'

const props = defineProps({
  steps: { type: Array, required: true },
  parts: { type: Array, default: () => [] },
  shell: { type: String, default: 'zsh · Git Bash' },
})
const { $clicks } = useSlideContext()
// events in order: cmd 0, out 0, cmd 1, out 1 …; the first is shown at once
const shown = computed(() => ($clicks?.value ?? 0) + 1)
const rows = computed(() => props.steps.map((s, i) => ({
  ...s,
  cmdOn: shown.value > 2 * i,
  outOn: shown.value > 2 * i + 1,
  typed: i > 0 && shown.value === 2 * i + 1,
})))
</script>

<template>
  <div class="s2-term">
    <div class="s2-term-shell">{{ shell }}</div>
    <template v-for="(r, i) in rows" :key="i">
      <div v-if="r.cmdOn" class="s2-term-cmd">
        <span class="s2-term-prompt">$</span>
        <span v-if="i === 0 && parts.length" class="s2-term-parts">
          <span v-for="(p, k) in parts" :key="k" class="s2-term-part"><span class="s2-term-word">{{ p.text }}</span><span class="s2-term-name">{{ p.name }}</span></span>
        </span>
        <span v-else class="s2-term-line" :class="{ typed: r.typed }" :style="{ '--n': r.cmd.length }">{{ r.cmd }}</span>
      </div>
      <pre v-if="r.outOn && r.out?.length" class="s2-term-out">{{ r.out.join('\n') }}</pre>
    </template>
    <span v-if="shown % 2 === 0 || shown >= steps.length * 2" class="s2-term-caret" aria-hidden="true"></span>
  </div>
</template>

<style scoped>
.s2-term {
  position: relative;
  font-family: var(--font-mono);
  font-size: 1.75rem;
  line-height: 1.45;
  background: var(--surface);
  border: 1px solid var(--hair);
  border-radius: 12px;
  padding: 2.2rem 2rem 1.8rem;
  min-height: 15rem;
}
.s2-term-shell {
  position: absolute;
  top: 0.7rem;
  right: 1.1rem;
  font-family: var(--font-sans);
  font-size: 0.8125rem;
  color: var(--dim);
}
.s2-term-cmd { display: flex; gap: 0.7em; align-items: flex-start; color: var(--fg); margin-top: 0.5rem; }
.s2-term-cmd:first-of-type { margin-top: 0; }
.s2-term-prompt { color: var(--dim); }
.s2-term-line { white-space: pre; display: inline-block; overflow: hidden; }
.s2-term-line.typed { animation: s2-type calc(var(--n) * 28ms) steps(var(--n)) both; }
@keyframes s2-type { from { max-width: 0; } to { max-width: calc(var(--n) * 1ch); } }
.s2-term-parts { display: inline-flex; gap: 1ch; }
.s2-term-part { display: inline-flex; flex-direction: column; align-items: flex-start; }
.s2-term-word { white-space: pre; border-bottom: 2px solid var(--num-name); padding-bottom: 0.1em; }
.s2-term-name { font-family: var(--font-sans); font-size: 1.125rem; color: var(--num-name); margin-top: 0.3em; }
.s2-term-out {
  margin: 0.7rem 0 0;
  padding: 0;
  font: inherit;
  font-size: 0.72em;
  color: var(--fg-2);
  white-space: pre-wrap;
  overflow-wrap: anywhere;
  background: none;
}
.s2-term-caret {
  display: inline-block;
  width: 0.6ch;
  height: 1.1em;
  margin-top: 0.6rem;
  background: var(--fg-2);
  vertical-align: text-bottom;
  animation: s2-blink 1.1s steps(1) infinite;
}
@keyframes s2-blink { 50% { opacity: 0; } }
@media (prefers-reduced-motion: reduce) {
  .s2-term-line.typed, .s2-term-caret { animation: none; }
}
</style>
