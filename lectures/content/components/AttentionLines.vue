<!--
  AttentionLines — three words of context, a weight on each from the score of
  a pair, the weighted mean of what each word says about the next word, and
  the mean loss of that mean over the places of the text, against the score.

    <AttentionLines src="p14_attention" context="piece" :score="3" class="fig-fill mt-sm" />
    <AttentionLines src="p14_attention" context="piece" :score="3" :rules="true" class="fig-fill mt-sm" />

  Props
    src      the data file: words (the next words given a share), score_grid,
             contexts { key: { text [3 words], shares [3 rows of shares],
             scores [the score of each word with the last one; one is not 0],
             next_in_words { word: places in the text }, places,
             mean_loss_by_score [per value of score_grid], mean_loss_limit } },
             and for `rules`: loss_table_score, loss_table_words { context:
             the next word }, loss_table { attention, two_back, last:
             { context: −ln of the word's share } }
    context  the context shown first (a key of contexts)
    score    the score shown first
    rules    true: the readout gains three ways to place the weight,
             compared on one next word (below)
    instruction, syncId

  The word of the context whose score in the file is not 0 gets the score of
  the slider; the two others keep 0. Weights: e to each score, divided by
  their total (softmax). Weighted mean: weight × share, added over the three
  words, for each next word. Mean loss: −ln of the weighted mean's share of
  the word the text holds, averaged over the places of the text where one of
  the listed words follows the context.

  Left: the context with a line from its last word (the one that asks) to
  each word, as wide as the weight; under each word its shares; then the
  weighted mean as bars and how often each word follows in the text. Right:
  the mean loss against the score, the score shown marked, the value it
  approaches dashed. Everything is computed here from the shares and the
  counts; the file's mean_loss_by_score is compared with it (a difference is
  an error in the console).

  With `rules`, the readout gains, for the context shown and at the score of
  the file (3) whatever the slider shows: −ln of the weighted mean's share of one
  next word (the file names it for each context) under three ways to place
  the weight. "by the lists": the score on the word the file's scores mark
  for this context. "always two back": the score on the middle word in every
  context. "always one back": the score on the last word in every context.
  The six numbers are computed here from the shares and compared with the
  file's loss_table.

  Colours: what the model computes (lines, weighted mean, the curve) --c4;
  the value read out (the point of the score shown) --c3.

  Numbers checked (data2027/p14_attention.json; p14.json candle_attention)
    "a piece of", score 3: weights 0.045, 0.909, 0.045; weighted mean 0.13,
      0.34, 0.29, 0.24, 0.00; mean loss 1.28 over 8 places (wood 1,
      potassium 4, paper 3)
    score 0: weights 0.333 each, mean loss 2.03 · 6: 0.002, 0.995, 0.002, 1.21;
      approaches 1.20
    "of the carbonic": 0.70 at 0, 0.07 at 3 (weighted mean 0.07, 0, 0, 0,
      0.93), 0.00 at 6 (0.004); 5 places, all "acid"; approaches 0
    rules, score 3, weights 0.045, 0.909, 0.045 two back and 0.045, 0.045,
      0.909 one back:
      "a piece of", −ln p of "potassium": by the lists 1.23 (share 0.292),
        always two back 1.23, always one back 3.33 (share 0.036)
      "of the carbonic", −ln p of "acid": by the lists 0.07, always two back
        0.88 (share 0.413), always one back 0.07
-->
<script setup>
import { computed, watchEffect } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, pathOf } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  context: { type: String, default: '' },
  score: { type: Number, default: 0 },
  rules: { type: Boolean, default: false },
  instruction: { type: String, default: 'Move the score. Then switch the context.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const state = useDemoSync(`AttentionLines${props.syncId}`, { context: props.context, score: props.score })
const ready = computed(() => !!data.value?.contexts)
const key = computed(() => (data.value.contexts[state.context] ? state.context : Object.keys(data.value.contexts)[0]))
const C = computed(() => data.value.contexts[key.value])
const words = computed(() => data.value.words)
const grid = computed(() => data.value.score_grid)

// ---- the arithmetic -------------------------------------------------------------------------------
const softmax = (scores) => {
  const e = scores.map((v) => Math.exp(v))
  const total = e.reduce((a, b) => a + b, 0)
  return e.map((v) => v / total)
}
const scored = (c) => c.scores.findIndex((v) => v !== 0)            // the word that answers the last one
const weightsAt = (c, s) => softmax(c.scores.map((_, k) => (k === scored(c) ? s : 0)))
const mix = (c, w) => words.value.map((_, j) => c.shares.reduce((sum, row, k) => sum + w[k] * row[j], 0))
function meanLoss(c, w) {
  const m = mix(c, w)
  let sum = 0
  words.value.forEach((word, j) => { const n = c.next_in_words[word]; if (n) sum += n * -Math.log(m[j]) })
  return sum / c.places
}
const weights = computed(() => weightsAt(C.value, state.score))
const mean_ = computed(() => mix(C.value, weights.value))
const loss = computed(() => meanLoss(C.value, weights.value))
watchEffect(() => {
  if (!ready.value) return
  for (const [name, c] of Object.entries(data.value.contexts)) {
    grid.value.forEach((s, k) => {
      const mine = meanLoss(c, weightsAt(c, s))
      if (Math.abs(mine - c.mean_loss_by_score[k]) > 5e-7) console.error(`[AttentionLines] ${name}, score ${s}: mean loss ${mine} computed, ${c.mean_loss_by_score[k]} in ${props.src}.json`)
    })
  }
})
const two = (v) => fmt(v, { digits: 2 })
const three = (v) => fmt(v, { digits: 3 })

// ---- three ways to place the weight, on one next word (prop rules) ----------------------------------
const RULES = [
  { id: 'attention', label: 'by the lists', scores: (c, s) => c.scores.map((_, k) => (k === scored(c) ? s : 0)) },
  { id: 'two_back', label: 'always two back', scores: (c, s) => [0, s, 0] },
  { id: 'last', label: 'always one back', scores: (c, s) => [0, 0, s] },
]
const ruleLoss = (c, word, rule, s) => -Math.log(mix(c, softmax(rule.scores(c, s)))[words.value.indexOf(word)])
const ruled = computed(() => {
  const d = data.value
  if (!props.rules || !d.loss_table) return null
  const word = d.loss_table_words[key.value]
  if (!word) return null
  const s = d.loss_table_score
  return [
    { wide: `at the score ${fmt(s)}:`, tone: 'dim' },
    { wide: `−ln *p* of “${word}”`, tone: 'dim' },
    ...RULES.map((r) => ({ label: r.label, value: two(ruleLoss(C.value, word, r, s)), tone: 'own' })),
  ]
})
watchEffect(() => {
  if (!ready.value || !props.rules) return
  const d = data.value
  if (!d.loss_table) { console.error(`[AttentionLines] no loss_table in ${props.src}.json`); return }
  for (const [name, c] of Object.entries(d.contexts)) {
    const word = d.loss_table_words[name]
    for (const r of RULES) {
      const mine = ruleLoss(c, word, r, d.loss_table_score)
      if (Math.abs(mine - d.loss_table[r.id][name]) > 5e-7) console.error(`[AttentionLines] ${name}, ${r.label}: −ln p of “${word}” ${mine} computed, ${d.loss_table[r.id][name]} in ${props.src}.json`)
    }
  }
})

// ---- the context, its lines and its rows ------------------------------------------------------------
const box = usePlotBox()
const pic = computed(() => {
  const w = box.w
  const h = box.h
  if (!w || !h || !ready.value) return null
  const c = C.value
  const l = 12
  const tail = 34                                    // how often the word follows in the text
  const mean = 76                                    // the bar of the weighted mean and its number
  const name = Math.max(66, Math.min(80, w * 0.19))  // the column of the next words
  const colW = Math.max(44, Math.min(72, (w - l - name - mean - tail - 20) / 3))
  const cx = (k) => l + name + colW * (k + 0.5)
  const wordY = 62
  const weightY = 83
  const headY = 118
  const top = 128
  const pitch = Math.min(40, (h - top - 8) / words.value.length)
  const barX = l + name + 3 * colW + 10
  const from = cx(2)
  const base = wordY - 16
  const lines = c.text.map((word, k) => {
    const wt = weights.value[k]
    const width = 1.2 + 7 * wt
    // an arc from the last word to word k; for the last word itself a loop
    const lift = 12 + 10 * (2 - k)
    const d = k === 2
      ? `M${from + 4} ${base}a9 9 0 1 1 10 0`
      : `M${from - 4} ${base}C${from - 4} ${base - lift * 1.5} ${cx(k)} ${base - lift * 1.5} ${cx(k)} ${base}`
    return { word, k, x: cx(k), d, width, weight: three(wt) }
  })
  const most = Math.max(...mean_.value, 0.5)
  const rows = words.value.map((word, j) => {
    const y = top + j * pitch
    const n = c.next_in_words[word]
    return {
      word, y, mid: y + pitch / 2,
      cells: c.shares.map((row, k) => ({ x: cx(k), text: row[j] === 0 || row[j] === 1 ? fmt(row[j]) : two(row[j]) })),
      bw: Math.max(1, ((mean - 40) * mean_.value[j]) / most),
      mean: two(mean_.value[j]),
      n: n ? fmt(n) : '',
      inText: n > 0,
    }
  })
  return { w, l, name, wordY, weightY, headY, top, pitch, barX, tailX: w - 14, lines, rows, bh: Math.min(15, pitch - 14) }
})

// ---- the mean loss against the score ----------------------------------------------------------------
const lossBox = usePlotBox()
const yMax = computed(() => {
  let top = 0
  for (const c of Object.values(data.value.contexts)) top = Math.max(top, ...c.mean_loss_by_score)
  return Math.ceil(top * 2 + 0.2) / 2
})
const ax = useAxis(() => {
  if (!ready.value) return { x: { min: 0, max: 1 }, y: { min: 0, max: 1 } }
  const g = grid.value
  return {
    x: { min: g[0], max: g[g.length - 1], step: 1, minor: 2, label: 'score of the pair' },
    y: { min: 0, max: yMax.value, step: 0.5, minor: 5, digits: 1, label: 'mean loss' },
    margin: { r: 18 },
  }
}, lossBox)
const curve = computed(() => pathOf(ax.value, (s) => meanLoss(C.value, weightsAt(C.value, s)), grid.value[0], grid.value[grid.value.length - 1], 96))
const dot = computed(() => ({ x: ax.value.x(state.score), y: ax.value.y(loss.value) }))
const limit = computed(() => {
  const v = C.value.mean_loss_limit
  const y = ax.value.y(v)
  return { y, text: `approaches ${two(v)}` }
})

// the context the slide opens on stands first
const contexts = computed(() => Object.entries(data.value?.contexts ?? {})
  .map(([id, c]) => ({ id, label: c.text.join(' ') }))
  .sort((a, b) => (b.id === props.context) - (a.id === props.context)))
const readout = computed(() => [
  { label: 'places in the text', value: fmt(C.value.places) },
  { label: 'mean loss', value: two(loss.value), tone: 'read' },
  { label: 'approaches', value: two(C.value.mean_loss_limit) },
  ...(ruled.value ?? []),
])
const label = computed(() => (ready.value ? `the context “${C.value.text.join(' ')}” with the weights ${weights.value.map(three).join(', ')} and the weighted mean of the three rows` : ''))
</script>

<template>
  <DemoFrame class="atl" :ready="ready" cols="1.7fr 1fr" side="12rem" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="box" :label="label">
        <template v-if="pic">
          <path v-for="a in pic.lines" :key="`a${a.k}`" class="atl-arc" :d="a.d" :style="{ strokeWidth: a.width }" />
          <text v-for="a in pic.lines" :key="`w${a.k}`" class="atl-word" :class="{ 'atl-asks': a.k === 2 }" :x="a.x" :y="pic.wordY" text-anchor="middle">{{ a.word }}</text>
          <text class="atl-word atl-gap" :x="pic.barX" :y="pic.wordY">___</text>
          <text class="atl-dim" :x="pic.l" :y="pic.weightY">weight</text>
          <text v-for="a in pic.lines" :key="`n${a.k}`" class="atl-weight" :x="a.x" :y="pic.weightY" text-anchor="middle">{{ a.weight }}</text>
          <text class="atl-dim" :x="pic.l" :y="pic.headY">share of</text>
          <text class="atl-dim" :x="pic.barX" :y="pic.headY - 16">weighted</text>
          <text class="atl-dim" :x="pic.barX" :y="pic.headY">mean</text>
          <text class="atl-dim" :x="pic.tailX" :y="pic.headY" text-anchor="end">places</text>
          <line class="atl-rule" :x1="pic.l" :x2="pic.w - 12" :y1="pic.top - 2" :y2="pic.top - 2" />
          <g v-for="r in pic.rows" :key="r.word">
            <text class="atl-name" :class="{ 'atl-in': r.inText }" :x="pic.l" :y="r.mid" dy="0.33em">{{ r.word }}</text>
            <text v-for="(cell, k) in r.cells" :key="k" class="atl-cell" :x="cell.x" :y="r.mid" dy="0.33em" text-anchor="middle">{{ cell.text }}</text>
            <rect class="atl-bar" :x="pic.barX" :y="r.mid - pic.bh / 2" :width="r.bw" :height="pic.bh" />
            <text class="atl-mean" :x="pic.barX + r.bw + 6" :y="r.mid" dy="0.33em">{{ r.mean }}</text>
            <text class="atl-name atl-in" :x="pic.tailX" :y="r.mid" dy="0.33em" text-anchor="end">{{ r.n }}</text>
          </g>
        </template>
      </DemoPlot>
      <DemoPlot v-slot="{ id }" :box="lossBox" label="the mean loss against the score of the pair">
        <template v-if="ax.ready && ready">
          <line class="dm-ref" :x1="ax.box.l" :x2="ax.box.r" :y1="limit.y" :y2="limit.y" />
          <line class="dm-ref" :x1="ax.box.l + 12" :x2="ax.box.l + 32" :y1="ax.box.t + 15" :y2="ax.box.t + 15" />
          <text class="dm-text-dim atl-fig" :x="ax.box.l + 38" :y="ax.box.t + 19.5">{{ limit.text }}</text>
          <g :clip-path="`url(#${id})`">
            <path class="atl-curve" :d="curve" />
          </g>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
        <circle v-if="ax.ready && ready" class="atl-dot" :cx="dot.x" :cy="dot.y" r="5.5" />
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="contexts" :active="ready ? key : null" @press="(id) => (state.context = id)" />
      <DemoSlider v-if="ready" v-model="state.score" label="score" :min="grid[0]" :max="grid[grid.length - 1]" :step="grid[1] - grid[0]" :format="{ digits: 1 }" />
      <DemoButtons reset @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.atl text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; font-size: var(--fig-tick-label); }
.atl :deep(.demo-axes) text,
.atl text.atl-fig { font-family: var(--font-figure); font-variant-numeric: normal; }
.atl :deep(.demo-axes) text.ixf-label { font-size: var(--fig-axis-label); }
.atl text.atl-word { fill: var(--fg); }
.atl text.atl-asks { font-weight: 600; }
.atl text.atl-gap { fill: var(--dim); }
.atl-dim { fill: var(--dim); }
.atl-weight { fill: var(--demo-c4); }
.atl-name { fill: var(--fg-2); }
.atl-in { fill: var(--fg); }
.atl-cell { fill: var(--fg-2); }
.atl-mean { fill: var(--fg); }
.atl-arc { fill: none; stroke: var(--demo-c4); stroke-linecap: round; }
.atl-rule { stroke: var(--hair-strong); stroke-width: 1; }
.atl-bar { fill: var(--demo-c4); stroke: none; }
.atl-curve { fill: none; stroke: var(--demo-c4); stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
.atl-dot { fill: var(--demo-c3); stroke: var(--bg); stroke-width: 1.5; }
.atl :deep(.demo-tone-read) { color: var(--demo-c3); }
.atl :deep(.demo-tone-own) { color: var(--demo-c4); }
</style>
