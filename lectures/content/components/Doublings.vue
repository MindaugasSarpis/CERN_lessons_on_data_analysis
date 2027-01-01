<!--
  Doublings — the number of patterns as bits are added, one box a bit, each
  holding twice the count of the box before; and the count of things the
  patterns are asked to number, marked where the doubling first reaches it.

    <Doublings src="p01_bits" :start="3" class="fig-fill mt-sm" />

  Props
    src      the data file: { max_bits, patterns: [2, 4, …], targets: [{ id,
             label, one, count }] } (p01_bits.json: 31 days, 51 041 rows)
    start    the bits shown first (default 1)
    target   the id of the count shown first (default: the file's first)
    syncId   a suffix for a second copy on one demo slide

  Draws (SVG, eight boxes to a row): above each box its number of bits (no
  power of two: the slide after this one introduces that notation); the
  last box that is too few in --warn, the first that is enough in --ok, the
  count on a line between them in the accent. Until the count is reached
  the last box shown is the one marked "too few".
  Readout: bits; patterns, and under them the product (written out up to
  five twos); the count to number; "too few", or "enough" with the patterns
  left unused.
  The bits needed and the unused patterns are computed here from `patterns`
  and `count`; the file's own `bits`, `too_few`, `enough` and `unused` are
  the data script's check of the same numbers.

  Numbers checked (data2027/p01_bits.json; p1.json bits.needed_31,
  bits.needed_51041, vilnius.bits_unused_16):
    3 bits: 2 × 2 × 2 = 8, too few for 31 days       4 bits: 16, too few
    5 bits: 32, enough, 1 pattern unused              9 bits: 512, 481 unused
    16 bits: 65 536; 65 505 unused for 31 days
    51 041 rows: 15 bits 32 768 too few; 16 bits 65 536 enough, 14 495 unused
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  start: { type: Number, default: 1 },
  target: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const PER_ROW = 8                                     // a row of boxes is a byte's worth of bits
const GAP = 10                                        // between two boxes, px
const WRITTEN_OUT = 5                                 // up to five twos the product is written out
const data = useData(() => props.src)
const state = useDemoSync(`Doublings${props.syncId}`, { bits: Math.max(1, Math.round(props.start)), target: props.target || null })

const ready = computed(() => Array.isArray(data.value?.patterns) && Array.isArray(data.value?.targets))
const patterns = computed(() => data.value?.patterns ?? [])
const maxBits = computed(() => data.value?.max_bits ?? patterns.value.length)
const target = computed(() => data.value?.targets.find((t) => t.id === state.target) ?? data.value?.targets[0] ?? null)
const bits = computed({
  get: () => Math.min(state.bits, maxBits.value || state.bits),
  set: (v) => { state.bits = v },
})
const count = computed(() => patterns.value[bits.value - 1])
// The fewest bits whose patterns reach the count (0: the file's patterns never do).
const needed = computed(() => patterns.value.findIndex((p) => p >= target.value.count) + 1)
const reached = computed(() => needed.value > 0 && bits.value >= needed.value)
const things = computed(() => `${fmt(target.value.count)} ${target.value.label}`)

// ---- the strip ----
const box = usePlotBox()
const lay = computed(() => {
  const { w, h } = box
  const rows = Math.ceil(maxBits.value / PER_ROW)
  const pitch = Math.min(96, (w - 4 + GAP) / PER_ROW)
  const bw = pitch - GAP
  const rowH = Math.min(122, (h - 4) / rows)
  const bh = Math.max(26, Math.min(46, rowH - 70))
  const left = (w - (PER_ROW * pitch - GAP)) / 2
  const top = Math.max(2, (h - rows * rowH) / 2)
  return { pitch, bw, bh, rowH, left, top }
})
const boxes = computed(() => {
  const L = lay.value
  const few = reached.value ? needed.value - 1 : bits.value
  return patterns.value.slice(0, bits.value).map((p, j) => {
    const k = j + 1
    const x = L.left + (j % PER_ROW) * L.pitch
    const y = L.top + Math.floor(j / PER_ROW) * L.rowH + 22
    const tone = k === few ? 'few' : reached.value && k === needed.value ? 'enough' : ''
    return { k, bits: `${fmt(k)} ${k === 1 ? 'bit' : 'bits'}`, p: fmt(p), x, y, cx: x + L.bw / 2, tone, word: tone === 'few' ? 'too few' : tone === 'enough' ? 'enough' : '', arrow: j % PER_ROW > 0 && !(reached.value && k === needed.value) }   // the count's line stands in that gap
  })
})
const marker = computed(() => {
  if (!reached.value) return null
  const b = boxes.value[needed.value - 1]
  const L = lay.value
  const x = b.x - GAP / 2
  return { x, y1: b.y - 20, y2: b.y + L.bh + 24, tx: Math.max(x, 50), ty: b.y + L.bh + 42 }
})
const label = computed(() => (ready.value ? `${fmt(bits.value)} bits, ${fmt(count.value)} patterns, to number ${things.value}` : ''))

// ---- the controls and the readout ----
const targetButtons = computed(() => (data.value?.targets ?? []).map((t) => ({ id: `target-${t.id}`, label: `${fmt(t.count)} ${t.label}` })))
const rows = computed(() => {
  if (!ready.value) return []
  const k = bits.value
  const p = count.value
  const product = k === 1 ? null : k <= WRITTEN_OUT ? `${Array(k).fill('2').join(' × ')} = ${fmt(p)}` : `${fmt(k)} twos multiplied = ${fmt(p)}`
  const unused = p - target.value.count
  return [
    { label: 'bits', value: fmt(k) },
    { label: 'patterns', value: fmt(p) },
    ...(product ? [{ wide: product }] : []),          // one bit: no product yet
    { label: 'to number', value: things.value, tone: 'accent' },
    reached.value
      ? { wide: `enough: ${unused === 0 ? 'no pattern' : unused === 1 ? '1 pattern' : `${fmt(unused)} patterns`} unused`, tone: 'ok' }
      : { wide: `too few for ${things.value}`, tone: 'warn' },
  ]
})
const instruction = computed(() => (target.value ? `Add a bit until every ${target.value.one} has its own pattern.` : ''))
</script>

<template>
  <DemoFrame class="db" :ready="ready" side="16.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <g v-for="b in boxes" :key="b.k" class="db-box" :class="b.tone ? `db-${b.tone}` : null">
          <path v-if="b.arrow" class="db-arrow" :d="`M${b.x - GAP / 2 - 2} ${b.y + lay.bh / 2 - 4}l4 4l-4 4`" />
          <text class="db-bits" :x="b.cx" :y="b.y - 7" text-anchor="middle">{{ b.bits }}</text>
          <rect class="db-rect" :x="b.x" :y="b.y" :width="lay.bw" :height="lay.bh" rx="4" />
          <text class="db-count" :x="b.cx" :y="b.y + lay.bh / 2" text-anchor="middle" dominant-baseline="central">{{ b.p }}</text>
          <text v-if="b.word" class="db-word" :x="b.cx" :y="b.y + lay.bh + 18" text-anchor="middle">{{ b.word }}</text>
        </g>
        <template v-if="marker">
          <line class="db-mark" :x1="marker.x" :y1="marker.y1" :x2="marker.x" :y2="marker.y2" />
          <text class="db-mark-text" :x="marker.tx" :y="marker.ty" text-anchor="middle">{{ things }}</text>
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="bits" label="bits" :min="1" :max="maxBits" :step="1" />
      <DemoButtons label="to number" :buttons="targetButtons" :active="`target-${target.id}`" reset @press="(id) => (state.target = id.slice(7))" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="rows" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.db-box text,
.db-mark-text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; }
.db-rect { fill: var(--panel); stroke: var(--hair-strong); stroke-width: 1.2; }
.db-count { fill: var(--fg); font-size: var(--fig-axis-label); }
.db-bits { fill: var(--dim); font-size: var(--fig-tick-label); }
.db-word { font-size: var(--fig-tick-label); }
.db-arrow { fill: none; stroke: var(--dim); stroke-width: 1.2; stroke-linecap: round; stroke-linejoin: round; }
.db-few .db-rect { stroke: var(--warn); }
.db-few .db-count,
.db-few .db-word { fill: var(--warn); }
.db-enough .db-rect { stroke: var(--ok); }
.db-enough .db-count,
.db-enough .db-word { fill: var(--ok); }
.db-mark { stroke: var(--demo-c1); stroke-width: 1.8; }
.db-mark-text { fill: var(--demo-c1); font-size: var(--fig-axis-label); font-weight: 700; }
</style>
