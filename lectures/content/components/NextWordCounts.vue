<!--
  NextWordCounts — the words that follow a chosen word in a text, counted, and
  a line generated from those counts one word at a time.

    <NextWordCounts src="p14_text" class="fig-fill mt-sm" />
    <NextWordCounts src="p14_text" word="of" class="fig-fill mt-sm" />     opens on a word

  Props
    src      the data file: passage (shown, its words can be clicked), vocab
             (the different words, the place in the list is the id), count
             (per id), pairs { id: [follower id, count, …] most frequent
             first }, checked_words (offered as buttons: a word need not be
             in the passage), excerpts { word: { lecture, text } } (the
             sentences shown instead of the passage once that word is chosen:
             for words the passage does not hold), generate { seed, words, start, top, drawn [] }
    word     the word chosen at the opening (none)
    bars     how many followers get a bar (8)
    instruction, syncId

  Left: the passage, or the sentences of the chosen word's excerpt; a click on
  a word chooses it; every place of it is marked, and the word after it
  underlined. A follower without an excerpt keeps the text shown. Right: a bar
  per follower of the chosen word, the `bars` most frequent, each with its
  count and its share of the word's followers, then "… n more"; a click on a
  bar chooses that follower. The bars have one scale for every word, the share
  from 0 to 1 (the faint track).
  "generate" writes a line of generate.words words after the chosen word (the
  file's start word when none is chosen): with "most frequent" each word is
  the first bar of the word before it; with "drawn" each word is drawn with
  its share. Pressing "drawn" or "most frequent" while a line is shown writes
  the line again from the same word; "generate" again on "drawn" draws another
  line. A word is cut as the script cuts it: letters, with one apostrophe
  inside, lower case.

  Drawn lines use the kit's generator, mulberry32(seed + n − 1) for the n-th
  line: a follower is the first whose running count passes r × the word's
  count of followers. The data script draws with the same generator and
  stores the first three lines from the start word; a difference is an error
  in the console.

  Numbers checked (data2027/p14_text.json; p14.json
  candle_followers_question, candle_generate_because)
    of (1156): the 330 (0.285), a 63, this 58, water 39, air 35, it 29,
      carbon 26, these 25; 228 different, 220 more
    piece (57): of 51 (0.895), and 3, on 1, which 1, started 1; 5 different
    the (2271): air 137, candle 115, water 94; 524 different, 516 more
    because (69): the 16, it 15, we 10, you 5, of 5; 15 different
    water (295): and 48, in 13, i 12; 93 different
    carbonic (64): acid 63 (0.984), oxide 1
    most frequent from "because": because the air and the air and the air and
      the air and
    drawn from "because": because of the light the bladder will do not merely
      let us and; again: because when i am about to do not sour it still
      higher you; a third time: because of sugar or chalk to understand
      thoroughly these pieces of being changed
-->
<script setup>
import { computed, watchEffect } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { mulberry32 } from 'slidev-addon-course/demo/rng.js'

const props = defineProps({
  src: { type: String, required: true },
  word: { type: String, default: '' },
  bars: { type: Number, default: 8 },
  instruction: { type: String, default: 'Click a word, then a bar. Then press “generate”.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!data.value?.vocab)
// word: the chosen word ('' none); text: the word whose excerpt is shown ('' the passage); line: 0 no line, n the n-th line; mode: 'top' or 'drawn'
const state = useDemoSync(`NextWordCounts${props.syncId}`, { word: props.word, text: '', line: 0, mode: 'top' })

const idOf = computed(() => new Map((data.value?.vocab ?? []).map((w, k) => [w, k])))
const WORD = /\p{L}+(?:'\p{L}+)?/gu
const norm = (s) => s.replace(/’/g, "'").replace(/_/g, ' ').toLowerCase()

// the followers of a word: [{ word, n }] most frequent first, and their total
function followers(word) {
  const id = idOf.value.get(word)
  const flat = id == null ? [] : (data.value.pairs[id] ?? [])
  const list = []
  let total = 0
  for (let k = 0; k < flat.length; k += 2) { list.push({ word: data.value.vocab[flat[k]], n: flat[k + 1] }); total += flat[k + 1] }
  return { list, total }
}

// ---- the passage ----------------------------------------------------------------------------------
const excerpt = computed(() => data.value.excerpts?.[state.text] ?? null)
const tokens = computed(() => {
  const text = excerpt.value?.text ?? data.value.passage
  const out = []
  let at = 0
  for (const m of norm(text).matchAll(WORD)) {
    if (m.index > at) out.push({ text: text.slice(at, m.index) })
    out.push({ text: text.slice(m.index, m.index + m[0].length), word: m[0] })
    at = m.index + m[0].length
  }
  if (at < text.length) out.push({ text: text.slice(at) })
  // the word after each place of the chosen word
  const spoken = out.filter((t) => t.word)
  spoken.forEach((t, k) => { t.next = k > 0 && spoken[k - 1].word === chosen.value })
  return out
})

// ---- the chosen word ------------------------------------------------------------------------------
const chosen = computed(() => (idOf.value.has(state.word) ? state.word : ''))
const after = computed(() => followers(chosen.value))
const count = computed(() => (chosen.value ? data.value.count[idOf.value.get(chosen.value)] : 0))
function choose(word) {
  if (!idOf.value.has(word)) return
  state.word = word
  state.line = 0
  // a word with an excerpt shows it; a word of the passage brings the passage back
  if (data.value.excerpts?.[word]) state.text = word
  else if (data.value.checked_words?.includes(word)) state.text = ''
}

// ---- a generated line -------------------------------------------------------------------------------
const startWord = computed(() => chosen.value || data.value.generate.start)
function lineFrom(start, mode, n) {
  const g = data.value.generate
  const next = mode === 'drawn' ? mulberry32(g.seed + n - 1) : null
  const out = [start]
  for (let k = 0; k < g.words; k++) {
    const f = followers(out[out.length - 1])
    if (!f.list.length) break
    let pick = 0
    if (next) {
      const x = next() * f.total
      let run = 0
      pick = f.list.length - 1
      for (let j = 0; j < f.list.length; j++) { run += f.list[j].n; if (x < run) { pick = j; break } }
    }
    out.push(f.list[pick].word)
  }
  return out.join(' ')
}
const line = computed(() => (state.line ? lineFrom(startWord.value, state.mode, state.line) : ''))
// the stored lines against the ones made here
watchEffect(() => {
  if (!ready.value) return
  const g = data.value.generate
  if (lineFrom(g.start, 'top', 1) !== g.top) console.error(`[NextWordCounts] the most frequent line from “${g.start}” differs from ${props.src}.json`)
  g.drawn.forEach((stored, k) => {
    if (lineFrom(g.start, 'drawn', k + 1) !== stored) console.error(`[NextWordCounts] drawn line ${k + 1} from “${g.start}” differs from ${props.src}.json`)
  })
})
function press(id) {
  if (id === 'generate') {
    if (!chosen.value) choose(data.value.generate.start)
    state.line = state.mode === 'drawn' && state.line ? state.line + 1 : 1
  } else if (id === 'top' || id === 'drawn') {
    state.mode = id
    if (state.line) state.line = 1
  } else if (id.startsWith('word-')) choose(id.slice(5))
}
const chips = computed(() => (data.value?.checked_words ?? []).map((w) => ({ id: `word-${w}`, label: w })))

// ---- the bars -------------------------------------------------------------------------------------
const box = usePlotBox()
const shareOf = (n) => fmt(n / after.value.total, { digits: 3 })
const plot = computed(() => {
  const w = box.w
  const h = box.h
  if (!w || !h || !ready.value) return null
  const shown = after.value.list.slice(0, props.bars)
  const top = 34
  const foot = 26
  const pitch = Math.min(34, (h - top - foot) / props.bars)
  const bar = Math.min(16, pitch - 12)
  const l = 14
  const name = 80                       // the column of the followers' names
  const tail = 84                       // the column of the counts and shares
  const full = Math.max(10, w - l - name - tail - 12)      // the share 1
  return {
    l, top, name, full,
    title: chosen.value ? `after “${chosen.value}”, ${fmt(count.value)} in the text` : '',
    rows: shown.map((f, k) => {
      const y = top + k * pitch
      return { ...f, k, y, mid: y + pitch / 2, by: y + (pitch - bar) / 2, bh: bar, bw: Math.max(2, (full * f.n) / after.value.total), h: pitch, text: `${fmt(f.n)} · ${shareOf(f.n)}` }
    }),
    more: after.value.list.length > shown.length ? `… ${fmt(after.value.list.length - shown.length)} more` : '',
    moreY: top + shown.length * pitch + 16,
    w,
  }
})

const readout = computed(() => {
  if (!chosen.value) return [{ wide: 'no word chosen', tone: 'dim' }]
  const f = after.value
  const rows = [
    { label: 'word', value: `“${chosen.value}”` },
    { label: 'count', value: fmt(count.value) },
    { label: 'different followers', value: fmt(f.list.length) },
  ]
  if (f.list.length) {
    rows.push({ wide: `share of “${f.list[0].word}”`, tone: 'dim' })
    rows.push({ wide: `${fmt(f.list[0].n)} ÷ ${fmt(f.total)} = ${shareOf(f.list[0].n)}`, tone: 'accent' })
  }
  return rows
})
const label = computed(() => (chosen.value ? `the words that follow “${chosen.value}” in the text, the ${props.bars} most frequent as bars` : 'no word chosen'))
</script>

<template>
  <DemoFrame class="nwc" :ready="ready" cols="1fr 1.15fr" side="14.5rem" :instruction="instruction">
    <template #plot>
      <div class="nwc-text">
        <p class="nwc-passage demo-plot">
          <template v-for="(t, k) in tokens" :key="k">
            <span
              v-if="t.word"
              class="nwc-word"
              :class="{ 'nwc-on': t.word === chosen, 'nwc-next': t.next && t.word !== chosen }"
              @pointerdown.stop
              @click="choose(t.word)"
            >{{ t.text }}</span><template v-else>{{ t.text }}</template>
          </template>
          <span v-if="excerpt" class="nwc-from"> Lecture {{ excerpt.lecture }}</span>
        </p>
        <p class="nwc-line demo-plot" :class="{ 'nwc-line-empty': !line }">
          <span class="nwc-line-head">{{ line ? (state.mode === 'drawn' ? `drawn, line ${state.line}` : 'most frequent') : 'generated line' }}</span>
          <span class="nwc-line-words">{{ line || '…' }}</span>
        </p>
      </div>
      <DemoPlot :box="box" :label="label">
        <template v-if="plot">
          <text v-if="plot.title" class="dm-text" :x="plot.l" y="21">{{ plot.title }}</text>
          <text v-else class="dm-text-dim" :x="plot.l" y="21">Click a word of the passage.</text>
          <g
            v-for="r in plot.rows"
            :key="r.word"
            class="nwc-row"
            :data-demo-button="`follower-${r.k}`"
            @pointerdown.stop
            @click="choose(r.word)"
          >
            <rect class="nwc-hit" :x="0" :y="r.y" :width="plot.w" :height="r.h" />
            <text class="dm-text" :x="plot.l + plot.name - 8" :y="r.mid" dy="0.33em" text-anchor="end">{{ r.word }}</text>
            <rect class="nwc-track" :x="plot.l + plot.name" :y="r.by" :width="plot.full" :height="r.bh" />
            <rect class="nwc-bar" :x="plot.l + plot.name" :y="r.by" :width="r.bw" :height="r.bh" />
            <text class="dm-text" :x="plot.w - 12" :y="r.mid" dy="0.33em" text-anchor="end">{{ r.text }}</text>
          </g>
          <text v-if="plot.more" class="dm-text-dim" :x="plot.l + plot.name" :y="plot.moreY">{{ plot.more }}</text>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="chips" :active="chosen ? `word-${chosen}` : null" @press="press" />
      <DemoButtons label="next word" :buttons="[{ id: 'top', label: 'most frequent' }, { id: 'drawn', label: 'drawn' }]" :active="state.mode" @press="press" />
      <DemoButtons :buttons="[{ id: 'generate', label: 'generate' }]" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.nwc-text {
  display: grid;
  grid-template-rows: minmax(0, 1fr) auto;
  gap: 0.4rem;
  min-width: 0;
  min-height: 0;
}
.nwc-passage,
.nwc-line {
  margin: 0;
  padding: 0.4rem 0.65rem;
  font-family: var(--font-sans);
  font-size: 0.85rem;
  line-height: 1.45;
  color: var(--fg-2);
  overflow: hidden;
}
.nwc-word { cursor: pointer; border-radius: 3px; padding: 0 0.08em; margin: 0 -0.08em; }
.nwc-word:hover { color: var(--fg); background: color-mix(in srgb, var(--fg) 10%, transparent); }
.nwc-on,
.nwc-on:hover { color: var(--bg); background: var(--demo-c1); }
.nwc-next { color: var(--fg); text-decoration: underline; text-decoration-color: var(--demo-c1); text-decoration-thickness: 2px; text-underline-offset: 3px; }
.nwc-from { color: var(--dim); }
.nwc-track { fill: color-mix(in srgb, var(--fg) 7%, transparent); stroke: none; }
.nwc-line { display: flex; flex-direction: column; min-height: 4.1rem; }
.nwc-line-head { color: var(--dim); font-size: 0.85rem; }
.nwc-line-words { color: var(--fg); }
.nwc-line-empty .nwc-line-words { color: var(--dim); }
.nwc-row { cursor: pointer; }
.nwc-hit { fill: transparent; stroke: none; }
.nwc-row:hover .nwc-hit { fill: color-mix(in srgb, var(--fg) 6%, transparent); }
.nwc-bar { fill: var(--demo-c1); stroke: none; }
.nwc :deep(.demo-row-value) { white-space: nowrap; }
</style>
