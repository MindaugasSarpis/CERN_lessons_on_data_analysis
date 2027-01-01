<!--
  PairSum (2027) — a sum on many cores: n numbers added in rounds of pairs.

    <PairSum src="p13_cards" :n="32" class="fig-fill mt-sm" />

  Props
    src     the data file (data2027/<src>.json, written by
            figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py): cards,
            the numbers in the order of the room's cards
    n       how many of them are shown first (2 to the number of cards)
    syncId  a suffix for a second copy on one slide

  The top row holds the numbers. Each round adds neighbours in pairs, all at
  once (one core a pair); an odd one out passes down unchanged (dashed).
  "next round" shows one round per press, "all rounds" the whole tree; moving
  the slider goes back to the numbers only; "reset" gives the opening state.

  Numbers checked (data2027/p13_cards.json; p13.json cards_sum_32,
  cards_sum_16, rounds_*)
    rounds = log₂ n rounded up, additions one after another = n − 1
    32 cards: 5 rounds (16, 8, 4, 2, 1 additions at once), 31 in a row, sum 155
    16: 4 rounds, 15, sum 80 · 8: 3 rounds, 7, sum 31 (4 5 14 8, then 9 22)
    17: 5 rounds, 16, sum 82 (the 17th passes down four times) · 2: 1 round, 1, sum 4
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
  n: { type: Number, default: 8 },
  syncId: { type: String, default: '' },
})

const N_MIN = 2
const data = useData(() => props.src)
const cards = computed(() => data.value?.cards ?? [])
const ready = computed(() => cards.value.length >= N_MIN)
const nMax = computed(() => Math.max(N_MIN, cards.value.length))
const state = useDemoSync(`PairSum${props.syncId}`, { n: Math.max(N_MIN, Math.round(props.n)), shown: 0 })
const n = computed({
  get: () => Math.min(nMax.value, Math.max(N_MIN, state.n)),
  set: (v) => { state.n = Math.min(nMax.value, Math.max(N_MIN, Math.round(v))); state.shown = 0 },
})

// levels[0] = the numbers; levels[k] = after round k. A node: its value, its
// place in units of one number, its children one level up, whether it passed down unchanged.
const levels = computed(() => {
  const first = cards.value.slice(0, n.value).map((v, i) => ({ v, u: i, kids: [], pass: false }))
  const out = [first]
  let cur = first
  while (cur.length > 1) {
    const next = []
    for (let i = 0; i < cur.length; i += 2) {
      if (i + 1 < cur.length) next.push({ v: cur[i].v + cur[i + 1].v, u: (cur[i].u + cur[i + 1].u) / 2, kids: [i, i + 1], pass: false })
      else next.push({ v: cur[i].v, u: cur[i].u, kids: [i], pass: true })
    }
    out.push(next)
    cur = next
  }
  return out
})
const rounds = computed(() => levels.value.length - 1)
const shown = computed(() => Math.min(rounds.value, Math.max(0, state.shown)))
const total = computed(() => levels.value[rounds.value]?.[0]?.v ?? 0)
const additionsIn = (k) => levels.value[k].filter((d) => !d.pass).length
const done = computed(() => shown.value >= rounds.value)

// ---- geometry ----
const box = usePlotBox()
const LABEL_W = 84                                  // the names of the rows, at the left
const geo = computed(() => {
  const w = box.w
  const h = box.h
  if (w < 200 || h < 100 || !ready.value) return null
  const cnt = n.value
  const avail = w - LABEL_W - 8
  const slot = Math.min(84, avail / cnt)
  const x0 = LABEL_W + (avail - cnt * slot) / 2 + slot / 2
  const rows = rounds.value + 1
  const rowH = Math.min(70, (h - 8) / rows)
  const y0 = (h - rows * rowH) / 2 + rowH / 2
  const bh = Math.min(32, Math.max(20, rowH * 0.56))
  const lv = levels.value.map((nodes, k) => {
    const xs = nodes.map((d) => x0 + d.u * slot)
    let gap = Infinity                              // one node alone has the whole row
    for (let i = 1; i < xs.length; i++) gap = Math.min(gap, xs[i] - xs[i - 1])
    const small = gap < 22
    const digits = Math.max(...nodes.map((d) => String(d.v).length))
    const need = digits * (small ? 7 : 10) + 8      // a box never narrower than its number
    return { y: y0 + k * rowH, xs, bw: Math.min(52, Math.max(gap * 0.88, Math.min(need, gap - 2))), small }
  })
  return { lv, bh }
})
function linksOf(k) {
  const g = geo.value
  const up = g.lv[k - 1]
  const me = g.lv[k]
  const y1 = up.y + g.bh / 2
  const y2 = me.y - g.bh / 2
  return levels.value[k].map((d, i) => ({
    key: i,
    pass: d.pass,
    d: d.kids.map((c) => `M${up.xs[c].toFixed(1)} ${y1.toFixed(1)}L${me.xs[i].toFixed(1)} ${y2.toFixed(1)}`).join(''),
  }))
}

// ---- controls and readout ----
const buttons = computed(() => [
  { id: 'next', label: 'next round', disabled: done.value },
  { id: 'all', label: 'all rounds', disabled: done.value },
])
function press(id) {
  if (id === 'next') state.shown = Math.min(rounds.value, shown.value + 1)
  else state.shown = rounds.value
}
const readout = computed(() => [
  { label: 'rounds in pairs', value: fmt(rounds.value) },
  { label: 'additions in a row', value: fmt(n.value - 1) },
  { label: 'rounds shown', value: `${fmt(shown.value)} of ${fmt(rounds.value)}` },
  { label: 'sum', value: done.value ? fmt(total.value) : '–', tone: 'accent' },
])
const label = computed(() => `${n.value} numbers added in pairs: ${shown.value} of ${rounds.value} rounds shown${done.value ? `, sum ${total.value}` : ''}`)
</script>

<template>
  <DemoFrame class="pairsum" :ready="ready" side="13.5rem" instruction="Press “next round”: every pair is added at once.">
    <template #plot>
      <DemoPlot :box="box" :label="label" plain>
        <template v-if="geo">
          <g v-for="k in shown" :key="`r${n}-${k}`" :class="{ 'pairsum-new': k === shown }">
            <path v-for="l in linksOf(k)" :key="l.key" class="pairsum-link" :class="{ 'pairsum-pass': l.pass }" :d="l.d" />
          </g>
          <template v-for="(nodes, k) in levels" :key="`l${n}-${k}`">
            <g v-if="k <= shown">
              <text class="ixf-tl pairsum-name" x="2" :y="geo.lv[k].y" :dy="k ? '-0.25em' : '0.35em'">{{ k ? `round ${k}` : 'numbers' }}</text>
              <text v-if="k" class="ixf-tl pairsum-name" x="2" :y="geo.lv[k].y" dy="0.95em">{{ additionsIn(k) }} at once</text>
              <g :class="{ 'pairsum-new': k === shown && k > 0, 'pairsum-top': k === 0 }">
                <g v-for="(d, i) in nodes" :key="i" :class="{ 'pairsum-pass': d.pass, 'pairsum-last': k === rounds }">
                  <rect class="pairsum-box" :x="geo.lv[k].xs[i] - geo.lv[k].bw / 2" :y="geo.lv[k].y - geo.bh / 2" :width="geo.lv[k].bw" :height="geo.bh" rx="3" />
                  <text class="pairsum-num" :class="geo.lv[k].small ? 'ixf-tl' : 'ixf-label'" :x="geo.lv[k].xs[i]" :y="geo.lv[k].y" dy="0.35em" text-anchor="middle">{{ d.v }}</text>
                </g>
              </g>
            </g>
          </template>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoSlider v-if="ready" v-model="n" label="numbers" :min="N_MIN" :max="nMax" :step="1" />
      <DemoButtons :buttons="buttons" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with pairsum-. */
.pairsum-name { fill: var(--dim); }
.pairsum-box { fill: var(--bg); stroke: var(--fg-2); stroke-width: 1.2; }
.pairsum-num { fill: var(--fg); }
.pairsum-top .pairsum-box { stroke: var(--dim); }
.pairsum-pass .pairsum-box { stroke-dasharray: 3 3; stroke: var(--dim); }
.pairsum-pass .pairsum-num { fill: var(--fg-2); }
.pairsum-link { fill: none; stroke: var(--dim); stroke-width: 1.2; }
.pairsum-link.pairsum-pass { stroke-dasharray: 3 3; }
/* the round just added, in the accent */
.pairsum-new .pairsum-box { stroke: var(--demo-c1); stroke-width: 1.6; }
.pairsum-new .pairsum-num { fill: var(--demo-c1); }
.pairsum-new .pairsum-link { stroke: var(--demo-c1); }
.pairsum-new .pairsum-pass .pairsum-box { stroke-width: 1.2; }
.pairsum-new .pairsum-last .pairsum-box { stroke-width: 2.2; }
</style>
