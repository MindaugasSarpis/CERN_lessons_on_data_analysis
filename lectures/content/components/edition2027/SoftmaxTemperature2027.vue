<!--
  SoftmaxTemperature (2027) — the scores of a few next words into shares, at
  a chosen temperature, and twenty words drawn with those shares.

    <SoftmaxTemperature src="p14_text" prompt="of" :words="['the', 'wood', 'potassium', 'paper']"
                        :scores="[5.799, 2.197, 1.946, 1.792]" :t="1" class="fig-fill mt-sm" />

  Props
    src      the data file; its block `softmax` holds { prompt, words, counts,
             scores, seed, draws, temperatures, tally { T: [first press,
             second press] } }
    prompt, words, scores   what the slide shows; they must be the block's
             (an error in the console otherwise). Left out, the block's are used
    t        the temperature shown first (one of the block's temperatures)
    instruction, syncId

  share = e^(score ÷ T) ÷ the total over the words; every step is a column:
  score, score ÷ T, e to that power, share (also as a bar), and the number
  of the twenty drawn words. A score is ln of the word's count in the block:
  it is printed to three decimals (the slide's `scores`) and used with every
  digit, so e^score is the count itself (330, not 329.97). "draw" draws `draws` words with the shares of
  the temperature shown; pressing it again draws another twenty; a change of
  temperature empties the tally. Beside it: the temperature and how likely two
  draws give the same word, the sum of the squared shares.

  The draws use the kit's generator, mulberry32(seed + n − 1) for the n-th
  press: a word is the first whose running share passes r × the total. The
  data script draws with the same generator and stores the tallies of the
  first two presses at each temperature; a difference is an error in the
  console.

  Colours: what the model computes (the shares) --c4; what is read off (the
  drawn words) --c3.

  Numbers checked (data2027/p14_text.json, softmax; p14.json softmax_of,
  softmax_draws_of), the words the, wood, potassium, paper after "of"
    T = 1: e 330, 9, 7, 6, total 352; shares 0.938, 0.026, 0.020, 0.017;
      drawn 20, 0, 0, 0 then 17, 3, 0, 0
    T = 0.5: scores ÷ T 11.598, 4.394, 3.892, 3.584; e 108 900, 81, 49, 36,
      total 109 066; shares 0.998, 0.001, 0.000, 0.000; drawn 20, 0, 0, 0
      twice
    T = 2: e 18.17, 3.00, 2.65, 2.45, total 26.26; shares 0.692, 0.114, 0.101,
      0.093; drawn 16, 1, 1, 2 then 15, 1, 1, 3
    T = 3: 0.543, 0.164, 0.150, 0.143; drawn 14, 2, 1, 3 then 14, 1, 1, 4
    T = 0.1: shares 1.000, 0.000, 0.000, 0.000; drawn 20, 0, 0, 0 twice
    two draws agree (p14.json softmax_of): T = 0.1 1.000 · 0.5 0.997 · 1 0.880 ·
      2 0.510 · 3 0.365
-->
<script setup>
import { computed, watchEffect } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, pow10 } from 'slidev-addon-course/demo/fmt.js'
import { mulberry32 } from 'slidev-addon-course/demo/rng.js'

const props = defineProps({
  src: { type: String, required: true },
  prompt: { type: String, default: '' },
  words: { type: Array, default: null },
  scores: { type: Array, default: null },
  t: { type: Number, default: 1 },
  instruction: { type: String, default: 'Press a temperature, then “draw”.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const D = computed(() => data.value?.softmax ?? null)
const ready = computed(() => !!D.value)
// T: the temperature; press: how often "draw" was pressed at it (0: nothing drawn)
const state = useDemoSync(`SoftmaxTemperature${props.syncId}`, { T: props.t, press: 0 })

const words = computed(() => props.words ?? D.value.words)
const scores = computed(() => (props.scores ?? D.value.scores).map(Number))      // as the slide prints them
const exact = computed(() => D.value.counts.map((c) => Math.log(c)))             // the arithmetic keeps every digit
const prompt = computed(() => props.prompt || D.value.prompt)
watchEffect(() => {
  if (!ready.value) return
  const d = D.value
  if (JSON.stringify(words.value) !== JSON.stringify(d.words) || prompt.value !== d.prompt || scores.value.some((v, k) => Math.abs(v - d.scores[k]) > 5e-4))
    console.error(`[SoftmaxTemperature] the slide's words and scores (${words.value.join(', ')}; ${scores.value.join(', ')}) are not those of ${props.src}.json (${d.words.join(', ')}; ${d.scores.join(', ')})`)
})

// ---- scores into shares -----------------------------------------------------------------------------
function sharesAt(T) {
  const z = exact.value.map((v) => v / T)
  const top = Math.max(...z)
  const shifted = z.map((v) => Math.exp(v - top))        // the same ratios, no overflow
  const total = shifted.reduce((a, b) => a + b, 0)
  return { z, e: z.map((v) => Math.exp(v)), shifted, share: shifted.map((v) => v / total) }
}
const now = computed(() => sharesAt(state.T))

// ---- twenty words -------------------------------------------------------------------------------------
function drawAt(T, press) {
  const { shifted } = sharesAt(T)
  const total = shifted.reduce((a, b) => a + b, 0)
  const next = mulberry32(D.value.seed + press - 1)
  const seq = []
  for (let n = 0; n < D.value.draws; n++) {
    const x = next() * total
    let run = 0
    let pick = shifted.length - 1
    for (let k = 0; k < shifted.length; k++) { run += shifted[k]; if (x < run) { pick = k; break } }
    seq.push(pick)
  }
  return seq
}
const tallyOf = (seq) => words.value.map((_, k) => seq.filter((v) => v === k).length)
const drawn = computed(() => (state.press ? drawAt(state.T, state.press) : null))
const tally = computed(() => (drawn.value ? tallyOf(drawn.value) : null))
watchEffect(() => {
  if (!ready.value) return
  for (const [T, stored] of Object.entries(D.value.tally)) {
    stored.forEach((want, k) => {
      const mine = tallyOf(drawAt(Number(T), k + 1))
      if (JSON.stringify(mine) !== JSON.stringify(want)) console.error(`[SoftmaxTemperature] T = ${T}, press ${k + 1}: drawn ${mine.join(', ')}, ${want.join(', ')} in ${props.src}.json`)
    })
  }
})

// ---- how the numbers are written ----------------------------------------------------------------------
// a share below 0.0000005 prints as 0.000 (fmt cannot round a number JavaScript writes with an exponent)
const three = (v) => fmt(Math.abs(v) < 5e-7 ? 0 : v, { digits: 3 })
// e to a power: whole when it is a whole number (a count, its square), else four digits; a power of ten from 10⁶
function big(v) {
  if (v < 1e6) return Math.abs(v - Math.round(v)) < 1e-6 * v ? fmt(Math.round(v)) : fmt(v, { sig: 4 })
  const k = Math.floor(Math.log10(v))
  return `${fmt(v / 10 ** k, { digits: 1 })} × ${pow10(k)}`
}

// ---- the picture --------------------------------------------------------------------------------------
const box = usePlotBox()
const pic = computed(() => {
  const w = box.w
  const h = box.h
  if (!w || !h || !ready.value) return null
  const n = words.value.length
  const l = 16
  const cScore = l + Math.max(118, w * 0.21)
  const cOver = cScore + Math.max(82, w * 0.125)
  const cExp = cOver + Math.max(96, w * 0.15)
  const barX = cExp + 22
  const cDrawn = w - 16
  const barMax = Math.max(40, cDrawn - 52 - barX - 52)
  const head = 26
  const foot = 62                                   // the line of drawn words
  const pitch = Math.min(52, (h - head - foot - 34) / (n + 1))
  const rows = words.value.map((word, k) => {
    const y = head + 14 + k * pitch
    return {
      word, mid: y + pitch / 2,
      score: three(scores.value[k]), over: three(now.value.z[k]), e: big(now.value.e[k]),
      bw: Math.max(1, barMax * now.value.share[k]), share: three(now.value.share[k]),
      drawn: tally.value ? fmt(tally.value[k]) : '',
    }
  })
  const totalY = head + 14 + n * pitch
  const perLine = Math.ceil(D.value.draws / 2)
  const seq = drawn.value ? drawn.value.map((k) => words.value[k]) : []
  return {
    w, l, cScore, cOver, cExp, barX, cDrawn, head, rows, bh: Math.min(18, pitch - 16),
    total: { y: totalY, mid: totalY + pitch / 2, e: big(now.value.e.reduce((a, b) => a + b, 0)), share: fmt(1) },
    lines: [seq.slice(0, perLine).join(' '), seq.slice(perLine).join(' ')],
    lineY: h - foot + 22,
    lineHead: drawn.value ? `after “${prompt.value}”, ${fmt(D.value.draws)} words drawn:` : `after “${prompt.value}”: nothing drawn yet`,
  }
})

const temps = computed(() => (D.value?.temperatures ?? []).map((v) => ({ id: v, label: fmt(v) })))
function press(id) {
  if (id === 'draw') state.press += 1
  else if (id !== state.T) { state.T = id; state.press = 0 }
}
const readout = computed(() => [
  { label: '*T*', value: fmt(state.T) },
  { label: 'two draws agree', value: three(now.value.share.reduce((sum, v) => sum + v * v, 0)), tone: 'own' },
])
const label = computed(() => (ready.value ? `the scores of ${words.value.join(', ')} after “${prompt.value}” at temperature ${fmt(state.T)}: shares ${now.value.share.map(three).join(', ')}` : ''))
</script>

<template>
  <DemoFrame class="smt" :ready="ready" side="12.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="box" :label="label">
        <template v-if="pic">
          <text class="smt-dim" :x="pic.l" :y="pic.head">next word</text>
          <text class="smt-dim" :x="pic.cScore" :y="pic.head" text-anchor="end">score</text>
          <text class="smt-dim" :x="pic.cOver" :y="pic.head" text-anchor="end"><DemoSym svg text="score ÷ *T*" /></text>
          <text class="smt-dim" :x="pic.cExp" :y="pic.head" text-anchor="end"><DemoSym svg text="e^{score ÷ T}" /></text>
          <text class="smt-dim" :x="pic.barX" :y="pic.head">share</text>
          <text class="smt-dim" :x="pic.cDrawn" :y="pic.head" text-anchor="end">drawn</text>
          <line class="smt-rule" :x1="pic.l" :x2="pic.w - 16" :y1="pic.head + 9" :y2="pic.head + 9" />
          <g v-for="r in pic.rows" :key="r.word">
            <text class="smt-word" :x="pic.l" :y="r.mid" dy="0.33em">{{ r.word }}</text>
            <text class="smt-fg" :x="pic.cScore" :y="r.mid" dy="0.33em" text-anchor="end">{{ r.score }}</text>
            <text class="smt-fg" :x="pic.cOver" :y="r.mid" dy="0.33em" text-anchor="end">{{ r.over }}</text>
            <text class="smt-fg" :x="pic.cExp" :y="r.mid" dy="0.33em" text-anchor="end">{{ r.e }}</text>
            <rect class="smt-bar" :x="pic.barX" :y="r.mid - pic.bh / 2" :width="r.bw" :height="pic.bh" />
            <text class="smt-own" :x="pic.barX + r.bw + 7" :y="r.mid" dy="0.33em">{{ r.share }}</text>
            <text class="smt-read" :x="pic.cDrawn" :y="r.mid" dy="0.33em" text-anchor="end">{{ r.drawn }}</text>
          </g>
          <line class="smt-rule" :x1="pic.l" :x2="pic.w - 16" :y1="pic.total.y" :y2="pic.total.y" />
          <text class="smt-dim" :x="pic.l" :y="pic.total.mid" dy="0.33em">total</text>
          <text class="smt-fg" :x="pic.cExp" :y="pic.total.mid" dy="0.33em" text-anchor="end">{{ pic.total.e }}</text>
          <text class="smt-fg" :x="pic.barX" :y="pic.total.mid" dy="0.33em">{{ pic.total.share }}</text>
          <text class="smt-dim" :x="pic.l" :y="pic.lineY - 20">{{ pic.lineHead }}</text>
          <text class="smt-read" :x="pic.l" :y="pic.lineY">{{ pic.lines[0] }}</text>
          <text class="smt-read" :x="pic.l" :y="pic.lineY + 19">{{ pic.lines[1] }}</text>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons label="*T*" :buttons="temps" :active="state.T" @press="press" />
      <DemoButtons :buttons="[{ id: 'draw', label: ready ? `draw ${fmt(D.draws)} words` : 'draw' }]" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.smt text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; font-size: var(--fig-tick-label); }
.smt text.smt-word,
.smt text.smt-fg,
.smt text.smt-own,
.smt text.smt-read { font-size: var(--fig-axis-label); }
.smt-word { fill: var(--fg); }
.smt-dim { fill: var(--dim); }
.smt-fg { fill: var(--fg); }
.smt-own { fill: var(--demo-c4); }
.smt-read { fill: var(--demo-c3); }
.smt-bar { fill: var(--demo-c4); stroke: none; }
.smt-rule { stroke: var(--hair-strong); stroke-width: 1; }
.smt :deep(.demo-tone-own) { color: var(--demo-c4); }
</style>
