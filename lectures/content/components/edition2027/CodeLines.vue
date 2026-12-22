<!--
  CodeLines — lines of a program, or of what a program printed, in the theme's
  code type (14 px on 21 px lines), for the diagram demos that step through
  code (TraceLoop, TracebackSteps). A helper of those demos, not a demo: it
  has no state and no data.

    <CodeLines :blocks="[{ lines: [{ text: 'total = 0.0', tone: 'lit' }, { text: 'count = 0', pointer: true }] }]" />
    <CodeLines numbered :blocks="blocks" @press="onPress" />

  Props
    blocks    [{ key, lines, tone, button, label }]: lines that belong together.
              A block with `button` (an id) is one button: a press anywhere on
              its lines emits press(id), and scripts/check-demos.mjs presses
              it (data-demo-button). `label` is its accessible name.
    numbered  a gutter with each line's number `n`
  A line: { text, n, tone, pointer }. `pointer` draws an arrow in the gutter:
  the line the program is at. Tones, of a line or of a whole block:
    lit    the lines run in this step, or the block chosen (the accent, on a faint ground)
    dim    lines not run, or not part of the reading (--dim)
    seen   a block pressed before (a thin bar in the accent at its left)
  Text is drawn as it is written: spaces kept, no wrapping.
-->
<script setup>
defineProps({
  blocks: { type: Array, default: () => [] },
  numbered: { type: Boolean, default: false },
})
const emit = defineEmits(['press'])
function press(b, e) {
  if (e?.detail) e.currentTarget.blur()             // a press with the pointer does not keep the keyboard
  emit('press', b.button)
}
</script>

<template>
  <div class="cl" :class="{ 'cl-numbered': numbered }">
    <template v-for="(b, i) in blocks" :key="b.key ?? i">
      <button
        v-if="b.button"
        type="button"
        class="cl-block cl-press"
        :class="b.tone ? `cl-${b.tone}` : null"
        :data-demo-button="b.button"
        :aria-label="b.label"
        :aria-pressed="b.tone === 'lit'"
        @mousedown.prevent
        @pointerdown.stop
        @click="press(b, $event)"
      >
        <span v-for="(l, j) in b.lines" :key="j" class="cl-line" :class="l.tone ? `cl-${l.tone}` : null"><span class="cl-gutter">{{ numbered ? l.n : '' }}</span><span class="cl-text">{{ l.text }}</span></span>
      </button>
      <div v-else class="cl-block" :class="b.tone ? `cl-${b.tone}` : null">
        <span v-for="(l, j) in b.lines" :key="j" class="cl-line" :class="l.tone ? `cl-${l.tone}` : null"><span class="cl-gutter"><svg v-if="l.pointer" class="cl-pointer" viewBox="0 0 12 12" aria-hidden="true"><path d="M1 6h8M6 2.5l3.5 3.5l-3.5 3.5" /></svg><template v-else-if="numbered">{{ l.n }}</template></span><span class="cl-text">{{ l.text }}</span></span>
      </div>
    </template>
  </div>
</template>

<style>
/* Not scoped: the classes are the helper's own, every one starts with cl-. */
.cl {
  display: flex;
  flex-direction: column;
  min-width: 0;
  padding: 0.35rem 0.5rem 0.35rem 0.25rem;
  border: 1px solid var(--hair);
  border-radius: var(--slidev-code-radius, 6px);
  background: var(--slidev-code-background, var(--panel));
  font-family: var(--font-mono);
  font-size: var(--slidev-code-font-size, 14px);
  line-height: var(--slidev-code-line-height, 21px);
  font-variant-ligatures: none;
  letter-spacing: 0;
  color: var(--fg);
  text-align: left;
}
.cl-block {
  display: flex;
  flex-direction: column;
  margin: 0;
  padding: 0;
  border: none;
  border-left: 2px solid transparent;
  border-radius: 3px;
  background: none;
  color: inherit;
  font: inherit;
  text-align: left;
}
.cl-press { cursor: pointer; }
.cl-press:hover,
.cl-press:focus-visible { outline: none; background: color-mix(in srgb, var(--accent) 7%, transparent); }
.cl-line { display: flex; white-space: pre; border-radius: 3px; }
.cl-gutter { flex: 0 0 1.4rem; display: inline-flex; align-items: center; justify-content: flex-end; padding-right: 0.5rem; color: var(--dim); }
.cl-numbered .cl-gutter { flex-basis: 1.75rem; }
.cl-pointer { width: 12px; height: 12px; fill: none; stroke: var(--accent); stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
.cl-text { flex: 0 0 auto; padding-right: 0.25rem; }
.cl-dim,
.cl-dim .cl-text { color: var(--dim); }
.cl-line.cl-lit,
.cl-block.cl-lit { background: color-mix(in srgb, var(--accent) 13%, transparent); }
.cl-line.cl-lit .cl-text,
.cl-block.cl-lit .cl-text { color: var(--accent); }
.cl-block.cl-lit { border-left-color: var(--accent); }
.cl-block.cl-seen { border-left-color: color-mix(in srgb, var(--accent) 55%, transparent); }
</style>
