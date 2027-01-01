<!--
  SortSteps — a sort on 8, 16 or 32 station elevations, one comparison a
  press, with the comparisons counted and drawn as they are made.

    <SortSteps src="p6_sort" algorithm="selection" class="fig-fill mt-sm" />
    <SortSteps src="p6_sort" algorithm="merge" class="fig-fill mt-sm" />
    <SortSteps src="p6_sort" algorithm="insertion" class="fig-fill mt-sm" />

  Props
    src        the data file: eight [{ name, elev }] (the 8 bars), lg32
               [{ id, name, elev }] (the 32; the first 16 for the middle
               size), counts { size: { selection [comparisons, swaps],
               insertion [comparisons, moves], merge comparisons } },
               sets { size: what the bars of that size are } (the heading
               of the 16 and the 32 bars, which carry no names)
    algorithm  "selection", "merge" or "insertion": one per slide
    size       the bars shown first: 8 (default), 16 or 32
    lastMerge  (merge) only the last merge: the two sorted halves, already
               sorted, over the run they merge into; the comparisons count
               from 0 at the first comparison of that merge, and the readout
               gives the most a merge of N values needs, N − 1; no count at
               the row's end (the readout has it); at 8 bars a heading
               "elevation (m)" in place of the names
    syncId     a suffix for a second copy on one slide

  The picture is a function of (algorithm, size, comparisons made): the sort
  is run here, a state kept after every comparison, and its totals compared
  with the file's counts (an error in the console on a difference). The rules
  are the data script's: selection counts a swap only when the smallest is not
  already at the front (the pass is then marked "stays"); insertion one
  comparison per look to the left and one move per shift; merge halves at
  len // 2 and takes the left value on a tie. The swap or the shift is shown
  with the comparison that causes it, without a further press.

  Draws. Selection and insertion: the bars (names under and values over them
  at 8, values at 16, neither at 32; at 16 and 32 the file's heading for the
  set under the bars, and over the first row in merge), the two bars
  compared in C1, the sorted part in --fg, the rest in --dim; beside them one
  dot per comparison at (pass, place compared), in C6 once made: selection
  fills the triangle, insertion only the comparisons it needs, the other
  places staying open.
  Merge: one row of bars a level, a merged run under its two halves, the two
  fronts compared in C1, each level's comparisons at the row's end in C4 (merge sort's colour in
  the figures; C3 is --mark).
  After the last comparison no bar is marked as compared.

  Numbers checked (data2027/p6_sort.json; p6.json eight_*, lg16_counts, lg32_counts)
    selection: 8 bars 28 comparisons, 3 swaps (rows 7, 6, 5, 4, 3, 2, 1; after
      7 comparisons NIDA, 3 m, swaps with PALANGA: 3, 6, 106, 58, 60, 15, 77,
      156); 16 bars 120 and 12; 32 bars 496 and 27
    insertion: 8 bars 14 comparisons (a pass 1, 1, 2, 2, 5, 2, 1), 9 moves;
      16 bars 38 and 24; 32 bars 181 and 151
    merge: 8 bars 15 = 4 + 4 + 7, at most 3 × 8 = 24; 16 bars 42 = 8 + 10 +
      14 + 10, at most 64; 32 bars 116 = 16 + 20 + 27 + 22 + 31, at most 160
    last merge: 8 bars 7 (3, 6, 15, 58, 60, 77, 106 each after one
      comparison, 156 without), at most 7; 16 bars 10, at most 15; 32 bars
      31, at most 31
-->
<script setup>
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  algorithm: { type: String, required: true },
  size: { type: Number, default: 8 },
  lastMerge: { type: Boolean, default: false },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const state = useDemoSync(`SortSteps${props.syncId}`, { size: props.size, done: 0 })
const ready = computed(() => !!data.value)
const isMerge = computed(() => props.algorithm === 'merge')
const n = computed(() => state.size)

const itemsOf = (d, size) => (size === d.eight.length ? d.eight : d.lg32.slice(0, size))
const items = computed(() => itemsOf(data.value, n.value))
const sizes = computed(() => Object.keys(data.value.counts).map(Number).sort((a, b) => a - b))
const setLabel = computed(() => data.value.sets?.[n.value] ?? '')       // what the bars are, where they carry no names

// ---- the sorts: one frame after every comparison -------------------------------------------------
// A bar is known by its place in the file's order; `order` lists the bars by their place now.
function selection(v) {
  const a = v.map((_, i) => i)
  const frames = [{ order: [...a], cmp: [], sorted: 0, extra: 0, note: '' }]
  const dots = []
  let swaps = 0
  for (let start = 0; start < a.length - 1; start++) {
    let smallest = start
    for (let later = start + 1; later < a.length; later++) {
      const cmp = [a[later], a[smallest]]
      dots.push({ row: start, col: later - 1 })
      if (v[a[later]] < v[a[smallest]]) smallest = later
      let note = ''
      let sorted = start
      if (later === a.length - 1) {                          // the pass ends: the swap follows
        if (smallest !== start) {
          swaps += 1
          note = { kind: 'swap', a: a[smallest], b: a[start] }
          ;[a[start], a[smallest]] = [a[smallest], a[start]]
        } else note = { kind: 'stays', a: a[start] }
        sorted = start + 1 === a.length - 1 ? a.length : start + 1
      }
      frames.push({ order: [...a], cmp, sorted, extra: swaps, note })
    }
  }
  return { frames, dots, rows: a.length - 1, extra: swaps }
}
function insertion(v) {
  const a = v.map((_, i) => i)
  const frames = [{ order: [...a], cmp: [], sorted: 1, extra: 0, note: '' }]
  const dots = []
  let moves = 0
  for (let i = 1; i < a.length; i++) {
    let j = i - 1
    for (;;) {
      const cmp = [a[j], a[j + 1]]
      dots.push({ row: i - 1, col: j })
      let over = true
      if (v[a[j]] > v[a[j + 1]]) {                           // the larger one shifts right
        ;[a[j], a[j + 1]] = [a[j + 1], a[j]]
        moves += 1
        j -= 1
        over = j < 0
      }
      frames.push({ order: [...a], cmp, sorted: over ? i + 1 : i, extra: moves, note: '' })
      if (over) break
    }
  }
  return { frames, dots, rows: a.length - 1, extra: moves }
}
// Merge sort, the levels from the pairs up: on 8, 16 or 32 values the same merges as halving at len // 2.
function merge(v) {
  const size = v.length
  const levels = Math.round(Math.log2(size))
  if (2 ** levels !== size) console.error(`[SortSteps] merge is drawn for 8, 16 or 32 bars, not ${size}`)
  const rows = [v.map((_, i) => i)]
  for (let l = 1; l <= levels; l++) rows.push(Array(size).fill(null))
  const counts = Array(levels + 1).fill(0)
  const snap = (cmp, level, taken) => ({ rows: rows.map((r) => [...r]), cmp, level, taken, counts: [...counts] })
  const frames = [snap([], 0, null)]
  for (let l = 1; l <= levels; l++) {
    const run = 2 ** l
    for (let at = 0; at < size; at += run) {
      const left = rows[l - 1].slice(at, at + run / 2)
      const right = rows[l - 1].slice(at + run / 2, at + run)
      let i = 0
      let j = 0
      let k = at
      while (i < left.length && j < right.length) {
        const cmp = [left[i], right[j]]
        counts[l] += 1
        const taken = v[left[i]] <= v[right[j]] ? left[i++] : right[j++]
        rows[l][k++] = taken
        if (i === left.length) while (j < right.length) rows[l][k++] = right[j++]       // the rest moves without a comparison
        else if (j === right.length) while (i < left.length) rows[l][k++] = left[i++]
        frames.push(snap(cmp, l, taken))
      }
    }
  }
  return { frames, levels, counts }
}

const sorted = computed(() => {
  const v = items.value.map((x) => x.elev)
  return props.algorithm === 'merge' ? merge(v) : props.algorithm === 'insertion' ? insertion(v) : selection(v)
})
// last merge: the frames before the first comparison of the last level are skipped; `done` counts from there
const offset = computed(() => {
  if (!(isMerge.value && props.lastMerge)) return 0
  const first = sorted.value.frames.findIndex((f) => f.level === sorted.value.levels)
  return Math.max(0, first - 1)
})
const total = computed(() => sorted.value.frames.length - 1 - offset.value)
const done = computed(() => Math.min(state.done, total.value))
const frame = computed(() => sorted.value.frames[offset.value + done.value])
const ended = computed(() => done.value === total.value)

// the file's counts against the sorts run here
watch(data, (d) => {
  if (!d) return
  for (const size of Object.keys(d.counts).map(Number)) {
    const v = itemsOf(d, size).map((x) => x.elev)
    const s = selection(v)
    const i = insertion(v)
    const m = merge(v)
    const want = d.counts[size]
    if (s.frames.length - 1 !== want.selection[0] || s.extra !== want.selection[1]
      || i.frames.length - 1 !== want.insertion[0] || i.extra !== want.insertion[1]
      || m.frames.length - 1 !== want.merge) console.error(`[SortSteps] the counts on ${size} bars differ from ${props.src}.json`)
  }
}, { immediate: true })

// ---- the controls ------------------------------------------------------------------------------
const playing = ref(false)
let raf = 0
function stop() {
  if (raf) cancelAnimationFrame(raf)
  raf = 0
  playing.value = false
}
onBeforeUnmount(stop)
function run() {
  if (playing.value) { stop(); return }
  const end = total.value
  if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { state.done = end; return }
  const from = state.done >= end ? 0 : done.value
  state.done = from
  const ms = Math.min(4000, end * 130) * (1 - from / end)
  const t0 = performance.now()
  playing.value = true
  const tick = (now) => {
    const u = Math.min(1, (now - t0) / ms)
    const k = Math.round(from + (end - from) * u)
    if (k !== state.done) state.done = k
    if (u >= 1) { stop(); return }
    raf = requestAnimationFrame(tick)
  }
  raf = requestAnimationFrame(tick)
}
function press(id) {
  if (id === 'run') { run(); return }
  stop()
  if (state.done < total.value) state.done = done.value + 1
}
function setSize(size) { stop(); state.size = size; state.done = 0 }
function reset() { stop(); state.$reset() }

const runButtons = computed(() => [{ id: 'compare', label: 'compare', disabled: ended.value }, { id: 'run', label: 'run' }])
const sizeButtons = computed(() => sizes.value.map((s) => ({ id: s, label: String(s) })))

const levelSum = computed(() => {
  if (!isMerge.value) return ''
  const c = frame.value.counts.slice(1).filter((x) => x > 0)
  return c.length > 1 ? `${c.join(' + ')} = ${fmt(done.value)}` : '\u00a0'
})
const readout = computed(() => {
  if (!ready.value) return []
  const rows = [
    { label: 'bars', value: fmt(n.value) },
    { label: 'comparisons', value: fmt(done.value), tone: 'accent' },
  ]
  if (isMerge.value && props.lastMerge) {
    rows.push({ label: 'at most', value: `${fmt(n.value)} − 1 = ${fmt(n.value - 1)}` })
  } else if (isMerge.value) {
    rows.push({ wide: levelSum.value })
    rows.push({ label: 'at most', value: `${fmt(sorted.value.levels)} × ${fmt(n.value)} = ${fmt(sorted.value.levels * n.value)}` })
  } else {
    rows.push({ label: props.algorithm === 'insertion' ? 'moves' : 'swaps', value: fmt(frame.value.extra) })
    if (props.algorithm === 'selection') rows.push({ wide: ended.value ? `${fmt(n.value)} × ${fmt(n.value - 1)} ÷ 2 = ${fmt((n.value * (n.value - 1)) / 2)}` : '\u00a0' })
    else rows.push({ label: 'pairs of bars', value: fmt((n.value * (n.value - 1)) / 2) })
  }
  return rows
})

// ---- the drawing: bars (selection, insertion) ----------------------------------------------------
const box = usePlotBox()
const boxDots = usePlotBox()
const top = computed(() => Math.max(...items.value.map((x) => x.elev), 1))
const short = (v) => fmt(v, { digits: Number.isInteger(v) ? 0 : 1 })
const bars = computed(() => {
  if (isMerge.value || !box.w) return { list: [], baseline: 0 }
  const { w, h } = box
  const names = n.value <= 8
  const values = n.value <= 16
  const pad = names ? 16 : 4                                 // half of the longest name beside the first bar
  const slot = (w - 2 * pad) / n.value
  const foot = names ? 40 : setLabel.value ? 26 : 8
  const head = 26 + (values ? 18 : 0)
  const H = Math.max(10, h - foot - head)
  const f = frame.value
  const place = new Map(f.order.map((id, p) => [id, p]))
  const list = items.value.map((x, id) => {
    const p = place.get(id)
    const bh = Math.max(2, (H * Math.max(0, x.elev)) / top.value)
    return {
      id,
      name: x.name,
      value: short(x.elev),
      x: pad + p * slot + slot * 0.15,
      w: slot * 0.7,
      cx: slot * 0.35,
      y: head + H - bh,
      h: bh,
      low: p % 2 === 1,
      cmp: !ended.value && f.cmp.includes(id),
      sorted: p < f.sorted,
    }
  })
  return { list, baseline: head + H, names, values }
})
const note = computed(() => {
  const t = frame.value.note
  if (!t) return ''
  const say = (id) => `${items.value[id].name} (${short(items.value[id].elev)} m)`
  return t.kind === 'swap' ? `${say(t.a)} swaps with ${say(t.b)}` : `${say(t.a)} stays`
})
const dots = computed(() => {
  if (isMerge.value || !boxDots.w) return { list: [], counts: [] }
  const { w, h } = boxDots
  const rows = sorted.value.rows
  const labels = rows <= 7                                   // a count a row only where a figure fits the pitch
  const pitch = Math.min((w - (labels ? 34 : 8)) / rows, (h - 30) / rows, 30)
  const r = Math.max(1.6, Math.min(8, pitch * 0.34))
  const x0 = 6 + pitch / 2
  const y0 = 26 + pitch / 2
  const at = (d) => ({ cx: x0 + d.col * pitch, cy: y0 + d.row * pitch })
  const list = sorted.value.dots.map((d, k) => ({ k, ...at(d), on: k < done.value }))
  // insertion: the places it did not need stay open, so that the triangle of all pairs shows
  if (props.algorithm === 'insertion') {
    const made = new Set(sorted.value.dots.map((d) => `${d.row}-${d.col}`))
    for (let row = 0; row < rows; row++) for (let col = 0; col <= row; col++) if (!made.has(`${row}-${col}`)) list.push({ k: `o${row}-${col}`, ...at({ row, col }), on: false })
  }
  const perRow = Array(rows).fill(0)
  sorted.value.dots.forEach((d, k) => { if (k < done.value) perRow[d.row] += 1 })
  const counts = labels ? perRow.map((c, row) => ({ row, c, x: x0 + rows * pitch + 4, y: y0 + row * pitch + 5 })).filter((c) => c.c > 0) : []
  return { list, counts, r }
})

// ---- the drawing: merge, a row a level -----------------------------------------------------------
const mergeRows = computed(() => {
  if (!isMerge.value || !box.w) return { rows: [], names: [] }
  const { w, h } = box
  const f = frame.value
  const L = sorted.value.levels
  const last = props.lastMerge
  const withNames = n.value <= 8 && !last
  const values = n.value <= 8
  const headRoom = withNames ? 36 : setLabel.value || last ? 20 : 0
  const first = last ? L - 1 : 0                              // the first row drawn
  const rh = (h - headRoom - 4) / (L + 1 - first)
  const slot = (w - 44) / n.value
  const barMax = Math.max(6, rh - (values ? 18 : 4) - 12)
  // a bar of row l - 1 that has already gone down to row l
  const below = (l) => new Set(l < L ? f.rows[l + 1].filter((id) => id != null) : [])
  const rows = f.rows.map((row, l) => {
    if (l < first) return null
    const gone = below(l)
    const yBase = headRoom + (l + 1 - first) * rh - 10
    const cells = row.map((id, p) => {
      if (id == null) return null
      const bh = Math.max(2, (barMax * Math.max(0, items.value[id].elev)) / top.value)
      return {
        key: `${l}-${p}`,
        x: 4 + p * slot + slot * 0.14,
        w: slot * 0.72,
        cx: 4 + p * slot + slot / 2,
        y: yBase - bh,
        h: bh,
        value: values ? short(items.value[id].elev) : '',
        cmp: !ended.value && l === f.level - 1 && f.cmp.includes(id),
        taken: l === f.level && id === f.taken,
        gone: gone.has(id),
      }
    }).filter(Boolean)
    const run = 2 ** l
    const runs = []
    for (let at = 0; at < n.value; at += run) if (l > 0 && row[at] != null) runs.push({ key: `${l}-${at}`, x1: 4 + at * slot + slot * 0.1, x2: 4 + (at + run) * slot - slot * 0.1, y: yBase + 4 })
    return { l, cells, runs, yBase, count: l > 0 && f.counts[l] > 0 && !last ? fmt(f.counts[l]) : '', xCount: w - 4 }
  }).filter(Boolean)
  const names = withNames ? items.value.map((x, id) => ({ id, name: x.name, x: 4 + id * slot + slot / 2, y: id % 2 ? 30 : 14 })) : []
  return { rows, names }
})
const label = computed(() => (ready.value && props.lastMerge && isMerge.value ? `the last merge of ${fmt(n.value)} elevations after ${fmt(done.value)} comparisons` : ready.value ? `${props.algorithm} sort on ${fmt(n.value)} elevations after ${fmt(done.value)} comparisons` : ''))
</script>

<template>
  <DemoFrame class="ss" :ready="ready" :cols="isMerge ? '' : '1.9fr 1fr'" instruction="Press compare: one comparison a press. Then run.">
    <template #plot>
      <!-- merge: a row a level -->
      <DemoPlot v-if="isMerge" :box="box" plain :label="label">
        <g v-if="box.w > 0">
          <text v-for="t in mergeRows.names" :key="t.id" class="ss-name" :x="t.x" :y="t.y" text-anchor="middle">{{ t.name }}</text>
          <text v-if="!mergeRows.names.length && setLabel" class="ss-set" x="4" y="13">{{ setLabel }}: elevation (m)</text>
          <text v-else-if="lastMerge && !setLabel" class="ss-set" x="4" y="13">elevation (m)</text>
          <g v-for="row in mergeRows.rows" :key="row.l">
            <g v-for="c in row.cells" :key="c.key" class="ss-bar" :class="{ cmp: c.cmp, sorted: c.taken || (!c.gone && !c.cmp), gone: c.gone }">
              <rect :x="c.x" :y="c.y" :width="c.w" :height="c.h" />
              <text v-if="c.value" :x="c.cx" :y="c.y - 5" text-anchor="middle">{{ c.value }}</text>
            </g>
            <path v-for="r in row.runs" :key="r.key" class="ss-run" :d="`M${r.x1} ${r.y}H${r.x2}`" />
            <text v-if="row.count" class="ss-level" :x="row.xCount" :y="row.yBase" text-anchor="end">{{ row.count }}</text>
          </g>
        </g>
      </DemoPlot>
      <!-- selection, insertion: the bars, and the comparisons as dots -->
      <template v-else>
        <DemoPlot :box="box" plain :label="label">
          <g v-if="box.w > 0">
            <text class="ss-note" x="4" y="15">{{ note || 'elevation (m)' }}</text>
            <g v-for="b in bars.list" :key="b.id" class="ss-bar ss-move" :class="{ cmp: b.cmp, sorted: b.sorted }" :style="{ transform: `translate(${b.x}px, 0px)` }">
              <rect x="0" :y="b.y" :width="b.w" :height="b.h" />
              <text v-if="bars.values" :x="b.cx" :y="b.y - 5" text-anchor="middle">{{ b.value }}</text>
              <text v-if="bars.names" class="ss-name" :x="b.cx" :y="bars.baseline + (b.low ? 33 : 17)" text-anchor="middle">{{ b.name }}</text>
            </g>
            <path class="ss-base" :d="`M4 ${bars.baseline + 0.5}H${box.w - 4}`" />
            <text v-if="!bars.names && setLabel" class="ss-set" :x="box.w / 2" :y="bars.baseline + 18" text-anchor="middle">{{ setLabel }}</text>
          </g>
        </DemoPlot>
        <DemoPlot :box="boxDots" plain :label="`the comparisons made: ${fmt(done)}`">
          <g v-if="boxDots.w > 0">
            <text class="ss-note" x="6" y="15">a dot a comparison</text>
            <circle v-for="d in dots.list" :key="d.k" class="ss-dot" :class="{ on: d.on }" :cx="d.cx" :cy="d.cy" :r="dots.r" />
            <text v-for="c in dots.counts" :key="c.row" class="ss-count" :x="c.x" :y="c.y">{{ c.c }}</text>
          </g>
        </DemoPlot>
      </template>
    </template>
    <template #controls>
      <DemoButtons :buttons="runButtons" :active="playing ? 'run' : null" @press="press" />
      <DemoButtons label="bars" :buttons="sizeButtons" :active="state.size" reset @press="setSize" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.ss text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; font-size: var(--fig-tick-label); }
.ss-note { fill: var(--fg-2); }
.ss-bar rect { fill: var(--dim); opacity: 0.6; }
.ss-bar text { fill: var(--dim); }
.ss-bar.sorted rect { fill: var(--fg); opacity: 0.9; }
.ss-bar.sorted text { fill: var(--fg); }
.ss-bar.gone rect { fill: var(--dim); opacity: 0.4; }
.ss-bar.gone text { fill: var(--dim); }
.ss-bar.cmp rect { fill: var(--demo-c1); opacity: 1; }
.ss-bar.cmp text { fill: var(--demo-c1); }
.ss-bar text.ss-name { fill: var(--fg-2); }
.ss-name { fill: var(--fg-2); }
.ss-set { fill: var(--dim); }
.ss-move { transition: transform 0.22s ease; }
.ss-base { stroke: var(--dim); stroke-width: 1; fill: none; }
.ss-run { stroke: var(--dim); stroke-width: 1.5; fill: none; }
.ss text.ss-level { fill: var(--demo-c4); font-size: var(--fig-axis-label); }
.ss-dot { fill: none; stroke: var(--dim); stroke-width: 1; opacity: 0.5; }
.ss-dot.on { fill: var(--demo-c6); stroke: var(--demo-c6); opacity: 1; }
.ss-count { fill: var(--demo-c6); }
@media (prefers-reduced-motion: reduce) {
  .ss-move { transition: none; }
}
</style>
