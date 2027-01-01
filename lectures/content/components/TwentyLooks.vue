<!--
  TwentyLooks — k looks at noise, each with a chance p of a false find: the
  share of runs with at least one find, computed and counted.

    <TwentyLooks src="p8_tables" field="twenty_looks"
                 instruction="Nothing is there. Press run and count the false finds."
                 class="fig-fill mt-sm" />

  Props
    src, field    the data file and the key of { k, p, seed, runs, k_min, k_max }:
                  the looks shown first, the chance of a false find in one
                  look, the seed, the number of runs, the slider's range
    instruction   the line at the foot
    syncId        a suffix for a second copy on one slide

  Draws. On top the k boxes of the run shown last, a box with a find in
  --warn. Under them one cell for each of the runs, in rows of 40: a run with
  at least one find in --warn, a run without in --dim, a run not made yet an
  outline.

  The runs are seeded (rng.js, mulberry32): for the k shown, a fresh
  generator from the seed; run j takes k numbers in [0, 1), and box i has a
  find when its number is below p. So the counts below repeat, and the data
  script (figures/src/data2027/p8_08_describing_data_and_probability.py)
  computes the same ones. "run once" adds a run; "run 1000" makes all of
  them; moving k starts again from no runs.

  Numbers checked (data2027/p8_tables.json, key twenty_looks: k 20, p 0.05,
  seed 8, 1000 runs, k from 1 to 50; p8.json twentylooks_*; brief P8, 3.5)
    k = 20   0.95²⁰ = 0.36, at least one 0.64; run 1: box 20; 616 of 1000 runs, 0.62
    k = 14   0.49 and 0.51; run 1 none, run 2 boxes 6 and 11; 487 of 1000, 0.49
    k = 1    0.95 and 0.05; 49 of 1000, 0.05
    k = 26   0.26 and 0.74; 729 of 1000 · k = 50: 0.08 and 0.92; 912 of 1000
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
import { fmt, round } from 'slidev-addon-course/demo/fmt.js'
import { mulberry32 } from 'slidev-addon-course/demo/rng.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, required: true },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const t = computed(() => data.value?.[props.field] ?? null)
const ready = computed(() => !!t.value)

// k: null = the file's k · n: the runs made
const state = useDemoSync(`TwentyLooks${props.syncId}`, { k: null, n: 0 })
const k = computed({
  get: () => state.k ?? t.value?.k ?? 1,
  set: (v) => { if (v !== k.value) { state.k = v; state.n = 0 } },
})
const runs = computed(() => t.value?.runs ?? 0)
const p = computed(() => t.value?.p ?? 0)

// every run for this k: the boxes with a find (1-based), [] when there is none
const all = computed(() => {
  if (!t.value) return []
  const next = mulberry32(t.value.seed)
  const out = []
  for (let j = 0; j < runs.value; j++) {
    const lit = []
    for (let i = 1; i <= k.value; i++) if (next() < p.value) lit.push(i)
    out.push(lit)
  }
  return out
})
const n = computed(() => Math.min(state.n, runs.value))
const hits = computed(() => { let h = 0; for (let j = 0; j < n.value; j++) if (all.value[j].length) h++; return h })
const last = computed(() => (n.value ? all.value[n.value - 1] : null))

const none = computed(() => (1 - p.value) ** k.value)
const q = computed(() => fmt(1 - p.value))
const readout = computed(() => {
  const noneText = fmt(none.value, { digits: 2 })
  return [
    { label: `no false find: ${q.value}^{${k.value}}`, value: noneText },
    // the slide's arithmetic: 1 − the rounded 0.36 = 0.64
    { label: `at least one: 1 − ${noneText}`, value: fmt(1 - round(none.value, 2), { digits: 2 }), tone: 'accent' },
    { label: 'runs with a find', value: n.value ? `${fmt(hits.value)} of ${fmt(n.value)}` : 'no run yet', tone: n.value ? null : 'dim' },
    { label: 'counted share', value: n.value ? fmt(hits.value / n.value, { digits: 2 }) : '', tone: 'accent' },
  ]
})

// ---- the picture ------------------------------------------------------------------------------------
const plot = usePlotBox()
const COLS = 40
const geo = computed(() => {
  const w = plot.w
  const h = plot.h
  if (!w || !h || !ready.value) return null
  const l = 16
  const full = w - 32
  // the k boxes of one run
  const slot = Math.min(26, full / k.value)
  const side = Math.max(4, Math.min(22, slot - 3))
  const x0 = l + (full - slot * k.value) / 2 + (slot - side) / 2
  const boxY = 30
  const boxes = Array.from({ length: k.value }, (_, i) => ({ i: i + 1, x: x0 + i * slot, lit: !!last.value?.includes(i + 1) }))
  // the runs, COLS in a row
  const rowsN = Math.ceil(runs.value / COLS)
  const gridTop = boxY + side + 44
  const cw = full / COLS
  const ch = Math.min(cw * 0.72, (h - gridTop - 12) / rowsN)
  const cells = []
  for (let j = 0; j < runs.value; j++) {
    cells.push({ j, x: l + (j % COLS) * cw, y: gridTop + Math.floor(j / COLS) * ch, state: j >= n.value ? 'todo' : all.value[j].length ? 'hit' : 'miss' })
  }
  return { l, full, boxes, side, boxY, cells, cw: Math.max(1, cw - 2), ch: Math.max(1, ch - 2), gridTop }
})
const runLine = computed(() => {
  if (!n.value) return `${fmt(k.value)} look${k.value > 1 ? 's' : ''} at noise in one run`
  const lit = last.value
  const what = !lit.length ? 'no find' : `a find in look${lit.length > 1 ? 's' : ''} ${lit.map((i) => fmt(i)).join(', ')}`
  return `run ${fmt(n.value)}: ${what}`
})
const buttons = computed(() => [
  { id: 'once', label: 'run once', disabled: n.value >= runs.value },
  { id: 'all', label: `run ${fmt(runs.value)}` },
])
function press(id) { state.n = id === 'once' ? Math.min(runs.value, n.value + 1) : runs.value }
const plotLabel = computed(() => `${k.value} looks at noise; ${n.value ? `${hits.value} of ${n.value} runs have a false find` : 'no run yet'}`)
</script>

<template>
  <DemoFrame class="tlk" :ready="ready" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="plot" :label="plotLabel">
        <template v-if="geo">
          <text class="dm-text" :x="geo.l" :y="18">{{ runLine }}</text>
          <rect v-for="b in geo.boxes" :key="'b' + b.i" class="tlk-box" :class="{ 'tlk-lit': b.lit }" :x="b.x" :y="geo.boxY" :width="geo.side" :height="geo.side" rx="2" />
          <text class="dm-text-dim" :x="geo.l" :y="geo.gridTop - 10">one cell for each of the {{ fmt(runs) }} runs</text>
          <rect class="tlk-cell tlk-hit" :x="geo.l + geo.full - 148" :y="geo.gridTop - 20" width="11" height="11" />
          <text class="dm-text-dim" :x="geo.l + geo.full - 132" :y="geo.gridTop - 10">a find</text>
          <rect class="tlk-cell tlk-miss" :x="geo.l + geo.full - 62" :y="geo.gridTop - 20" width="11" height="11" />
          <text class="dm-text-dim" :x="geo.l + geo.full - 46" :y="geo.gridTop - 10">no find</text>
          <rect v-for="c in geo.cells" :key="c.j" class="tlk-cell" :class="`tlk-${c.state}`" :x="c.x" :y="c.y" :width="geo.cw" :height="geo.ch" />
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoSlider v-if="t" v-model="k" label="looks *k*" :min="t.k_min" :max="t.k_max" :step="1" />
      <DemoButtons :buttons="buttons" :active="n >= runs && runs > 0 ? 'all' : null" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.tlk-box { fill: none; stroke: var(--dim); stroke-width: 1.2; }
.tlk-box.tlk-lit { fill: var(--warn); stroke: var(--warn); }
.tlk-cell { stroke-width: 1; }
.tlk-todo { fill: none; stroke: var(--hair-strong); }
.tlk-miss { fill: color-mix(in srgb, var(--dim) 45%, transparent); stroke: none; }
.tlk-hit { fill: var(--warn); stroke: none; }
</style>
