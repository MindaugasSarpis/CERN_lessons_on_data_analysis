<!--
  HalvingSearch — the halving loop on a list of ids, one middle a press: the
  middle id is read, compared with the wanted one, and half of what is left
  is dropped.

    <HalvingSearch src="p6_halving" class="fig-fill mt-sm" />
    <HalvingSearch src="p6_halving_file" instruction="…" class="fig-fill mt-sm" />

  Props
    src          the data file: N, log2_N, sorted, preset_order, presets
                 { name: { wanted, wanted_name, found, steps, scan,
                 in_list_place | in_list_line, tail [{ place | line, id }],
                 trace [{ left, middle_place | middle_line, middle_id, name,
                 verdict }] } }. A file with sorted: false and `sorted_first`
                 (the same searches on the sorted list, with `missed`) gets
                 the switch "as it comes" / "sorted first" and, once a
                 search has ended, the row "not found: 1192 of the N ids"
                 (empty before: the slide asks first)
    preset       the search shown first (default: the first of preset_order)
    instruction  the line at the foot
    syncId       a suffix for a second copy on one slide

  Draws, in the slides' sans: (1) the whole list as one bar, the part in play
  in C1, the dropped part in --dim, a tick at the middle with its place, id
  and name; (2) the part in play at full width, the half the verdict keeps
  bright and the half it drops faint; from 15 ids left each id is a cell with
  its last four characters, the wanted one outlined; (3) a scan from the top,
  filled to the wanted id in C2; (4) the ids left before each step, a cell a
  step. A position is a "place" on a sorted list and a "line" on the file as
  it comes. "not found" is in --warn only when the id is in the list.

  The loop itself is not run here (no id list in the browser): the traces are
  the data script's. The component follows low and high through each trace
  and reports a trace that does not fit them.

  Numbers checked (data2027/p6_halving.json, p6_halving_file.json; p6.json
  halving_*, halving_file_*)
    Vilnius LH000026730: 17 steps, place 41 656; ids left 133 041, 66 520,
      33 260, 16 629, 8314, 4156, 2077, 1038, 518, 258, 128, 64, 31, 15, 7, 3,
      1; first middle place 66 521 US1GAMT0005 CAMILLA 6.4 NE, larger; cells
      from step 14: places 41 656–41 670; a scan 41 656
    Kaunas LH000026629: 15 steps, place 41 651.  first id ACW00011604: 17.
    last id ZI000067991: 18 steps, place 133 041, ids left ending 4, 2, 1.
    not in the list LH000026731: 17 steps, not found, a scan 133 041
    the file as it comes, USS0010K06S (line 129 753): 17 steps, not found;
      step 14 reads line 129 752 USS0010k05s, larger, cells J35S … K02S, k05s,
      K06S, M01S … (lines 129 745–129 759); steps 15–17 read lines 129 748,
      129 750, 129 751; of 133 041 ids 1192 not found.  Sorted first: found in
      14 steps at place 129 752; 0 not found.  Vilnius on the file: 17 steps,
      line 41 656
-->
<script setup>
import { computed, onBeforeUnmount } from 'vue'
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
  preset: { type: String, default: '' },
  instruction: { type: String, default: 'Press step: the middle id is read, half is dropped.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const state = useDemoSync(`HalvingSearch${props.syncId}`, { preset: props.preset, step: 0, list: 'file' })
const ready = computed(() => !!data.value)

const names = computed(() => data.value?.preset_order ?? Object.keys(data.value?.presets ?? {}))
const presetName = computed(() => (names.value.includes(state.preset) ? state.preset : names.value[0]))
const hasSwitch = computed(() => data.value?.sorted === false && !!data.value?.sorted_first)
const onSorted = computed(() => hasSwitch.value && state.list === 'sorted')
const word = computed(() => (data.value?.sorted || onSorted.value ? 'place' : 'line'))
const rec = computed(() => (onSorted.value ? data.value.sorted_first.presets : data.value.presets)[presetName.value])
const N = computed(() => data.value.N)
const inList = computed(() => rec.value.in_list_place ?? rec.value.in_list_line ?? null)

// The trace with low and high followed through it: what is in play at each step, and what the verdict keeps.
const steps = computed(() => {
  let lo = 1
  let hi = N.value
  return rec.value.trace.map((t, k) => {
    const pos = t.middle_place ?? t.middle_line
    if (hi - lo + 1 !== t.left || pos !== Math.floor((lo + hi) / 2)) console.error(`[HalvingSearch] ${presetName.value}, step ${k + 1}: the trace does not fit low ${lo} and high ${hi}`)
    const row = { left: t.left, pos, id: t.middle_id, name: t.name, verdict: t.verdict, lo, hi }
    if (t.verdict === 'smaller') lo = pos + 1
    else if (t.verdict === 'larger') hi = pos - 1
    else { lo = pos; hi = pos }
    row.keepLo = lo
    row.keepHi = hi
    return row
  })
})
const total = computed(() => steps.value.length)
const step = computed(() => Math.min(state.step, total.value))
const cur = computed(() => (step.value > 0 ? steps.value[step.value - 1] : null))
const ended = computed(() => step.value === total.value)
const play = computed(() => (cur.value ? { lo: cur.value.lo, hi: cur.value.hi } : { lo: 1, hi: N.value }))
const keep = computed(() => (cur.value ? { lo: cur.value.keepLo, hi: cur.value.keepHi } : play.value))
// a wrong answer: the loop ends without the id although the list holds it
const wrong = computed(() => ended.value && !rec.value.found && inList.value != null)

const VERDICT = { smaller: 'smaller: keep the right half', larger: 'larger: keep the left half', found: 'found' }
const answer = computed(() => {
  if (!ended.value) return '\u00a0'
  if (rec.value.found) return `at ${word.value} ${fmt(cur.value.pos)}, in ${fmt(total.value)} steps`
  return wrong.value ? `not found: it is ${word.value} ${fmt(inList.value)}` : 'none left: not found'
})

// ---- the controls ------------------------------------------------------------------------------
let timer = 0
function stop() { if (timer) { clearInterval(timer); timer = 0 } }
onBeforeUnmount(stop)
function pick(id) { stop(); state.preset = names.value[id]; state.step = 0 }
function setList(id) { stop(); state.list = id; state.step = 0 }
function run(id) {
  stop()
  if (id === 'step') { if (state.step < total.value) state.step = step.value + 1; return }
  if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { state.step = total.value; return }
  if (state.step >= total.value) state.step = 0
  timer = setInterval(() => {
    if (state.step >= total.value) stop()
    else state.step += 1
  }, 150)
}
function reset() { stop(); state.$reset() }

const presetButtons = computed(() => names.value.map((name, i) => ({ id: i, label: name })))
const listButtons = [{ id: 'file', label: 'as it comes' }, { id: 'sorted', label: 'sorted first' }]
const runButtons = computed(() => [{ id: 'step', label: 'step', disabled: ended.value }, { id: 'all', label: 'all steps' }])

const readout = computed(() => {
  if (!ready.value) return []
  const c = cur.value
  const rows = [
    { label: 'wanted', value: rec.value.wanted, tone: 'accent', note: rec.value.wanted_name ?? undefined },
    { label: 'step', value: fmt(step.value) },
    { label: 'ids left', value: fmt(c ? c.left : N.value) },
    { label: `middle ${word.value}`, value: c ? fmt(c.pos) : '\u00a0' },
    { label: 'middle id', value: c ? c.id : '\u00a0' },
    { wide: c ? VERDICT[c.verdict] : '\u00a0' },
    { wide: answer.value, tone: wrong.value ? 'warn' : undefined },
    { label: 'a scan', value: fmt(rec.value.scan) },
    { label: 'log_2 *N*', value: fmt(data.value.log2_N, { digits: 2 }) },
  ]
  if (hasSwitch.value) {                                 // how many ids the loop misses: only after a search has ended
    const missed = onSorted.value ? data.value.sorted_first.missed : data.value.missed
    rows.push(ended.value ? { wide: `not found: ${fmt(missed)} of the ${fmt(N.value)} ids`, tone: missed > 0 ? 'warn' : undefined } : { wide: '\u00a0' })
  }
  return rows
})

// ---- the drawing -------------------------------------------------------------------------------
const box = usePlotBox()
const PAD = 8
const CHAR = 8.3                                       // px a character of a label takes, at most
const lay = computed(() => {
  const { w, h } = box
  const need = 292                                     // the four rows, closed up
  const gap = Math.max(0, Math.min(22, (h - need) / 3))
  const top = Math.max(0, (h - need - 3 * gap) / 2)
  const y1 = top
  const y2 = y1 + 76 + gap
  const y3 = y2 + 72 + gap
  const y4 = y3 + 40 + gap
  return { x0: PAD, W: Math.max(1, w - 2 * PAD), y1, y2, y3, y4 }
})
const xAll = (p) => lay.value.x0 + (lay.value.W * p) / N.value              // the right edge of position p
const span = (lo, hi, min = 0) => {
  if (hi < lo) return null
  const x = xAll(lo - 1)
  return { x, w: Math.max(min, xAll(hi) - x) }
}
const whole = computed(() => {
  const c = cur.value
  const L = lay.value
  const out = { play: span(play.value.lo, play.value.hi, 2), keep: c ? span(keep.value.lo, keep.value.hi, 2) : null, tick: null }
  if (c) {
    const x = Math.min(L.x0 + L.W - 1, Math.max(L.x0 + 1, (xAll(c.pos - 1) + xAll(c.pos)) / 2))
    const l1 = `${word.value} ${fmt(c.pos)} · ${c.id}`
    const half = (n) => (n * CHAR) / 2 + 2
    const clamp = (n) => Math.min(L.x0 + L.W - half(n), Math.max(L.x0 + half(n), x))
    out.tick = { x, l1, x1: clamp(l1.length), l2: c.name, x2: clamp(c.name.length) }
  }
  return out
})
// the part in play, enlarged: a bar, or (from 15 ids left) the ids as cells
const playLabel = computed(() => {
  const k = play.value.hi - play.value.lo + 1
  if (cells.value && k < cells.value.length) return `in play: ${fmt(k)} of these ${fmt(cells.value.length)} ids`
  return `in play, enlarged: ${fmt(k)} ${k === 1 ? 'id' : 'ids'}`
})
const cells = computed(() => {
  const c = cur.value
  const tail = rec.value.tail ?? []
  if (!c || c.left > 15 || !tail.length) return null
  const L = lay.value
  const cw = Math.min(L.W / tail.length, 46)
  return tail.map((t, i) => {
    const pos = t.place ?? t.line
    return {
      pos,
      x: L.x0 + i * cw,
      w: cw,
      text: t.id.slice(-4),
      on: pos >= c.lo && pos <= c.hi,
      kept: pos >= c.keepLo && pos <= c.keepHi,
      middle: pos === c.pos,
      wanted: t.id === rec.value.wanted,
    }
  })
})
const zoom = computed(() => {
  const L = lay.value
  const { lo, hi } = play.value
  const n = hi - lo + 1
  const x = (p) => L.x0 + (L.W * (p - lo + 1)) / n                           // the right edge of position p
  const c = cur.value
  const out = { lo, hi, keep: null, tick: null }
  if (c && c.keepHi >= c.keepLo) out.keep = { x: x(c.keepLo - 1), w: Math.max(2, x(c.keepHi) - x(c.keepLo - 1)) }
  if (c) out.tick = (x(c.pos - 1) + x(c.pos)) / 2
  return out
})
const ends = computed(() => {
  const L = lay.value
  const cs = cells.value
  if (cs) return { a: fmt(cs[0].pos), b: fmt(cs[cs.length - 1].pos), xb: cs[cs.length - 1].x + cs[cs.length - 1].w }
  return { a: fmt(play.value.lo), b: fmt(play.value.hi), xb: L.x0 + L.W }
})
const scan = computed(() => ({ w: Math.max(2, (lay.value.W * rec.value.scan) / N.value) }))
const lefts = computed(() => {
  const L = lay.value
  const cw = L.W / 9
  return Array.from({ length: 18 }, (_, k) => ({
    k,
    x: L.x0 + (k % 9) * cw,
    y: L.y4 + 22 + Math.floor(k / 9) * 26,
    w: cw - 4,
    text: k < step.value ? fmt(steps.value[k].left) : '',
    now: k === step.value - 1,
    used: k < total.value,
  }))
})
const label = computed(() => (ready.value ? `halving for ${rec.value.wanted}: step ${step.value}, ${fmt(cur.value ? cur.value.left : N.value)} ids left` : ''))
</script>

<template>
  <DemoFrame class="hs" :ready="ready" side="16.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <g v-if="box.w > 0">
          <!-- 1: the whole list -->
          <text class="hs-label" :x="lay.x0" :y="lay.y1 + 13">{{ word === 'place' ? 'the sorted list' : 'the file as it comes' }}: {{ word }}s 1 to {{ fmt(N) }}</text>
          <rect class="hs-all" :x="lay.x0" :y="lay.y1 + 22" :width="lay.W" height="16" />
          <rect v-if="whole.play" class="hs-going" :x="whole.play.x" :y="lay.y1 + 22" :width="whole.play.w" height="16" />
          <rect v-if="whole.keep" class="hs-play" :x="whole.keep.x" :y="lay.y1 + 22" :width="whole.keep.w" height="16" />
          <rect v-else-if="!cur" class="hs-play" :x="lay.x0" :y="lay.y1 + 22" :width="lay.W" height="16" />
          <template v-if="whole.tick">
            <path class="hs-tick" :d="`M${whole.tick.x} ${lay.y1 + 18}V${lay.y1 + 44}`" />
            <text class="hs-text" :x="whole.tick.x1" :y="lay.y1 + 58" text-anchor="middle">{{ whole.tick.l1 }}</text>
            <text class="hs-label" :x="whole.tick.x2" :y="lay.y1 + 74" text-anchor="middle">{{ whole.tick.l2 }}</text>
          </template>

          <!-- 2: the part in play, enlarged -->
          <text class="hs-label" :x="lay.x0" :y="lay.y2 + 13">{{ playLabel }}</text>
          <template v-if="cells">
            <g v-for="c in cells" :key="c.pos" class="hs-cell" :class="{ on: c.on, kept: c.kept, middle: c.middle, wanted: c.wanted, lost: c.wanted && !c.on && wrong }">
              <rect :x="c.x + 1.5" :y="lay.y2 + 28" :width="c.w - 3" height="24" rx="2" />
              <text :x="c.x + c.w / 2" :y="lay.y2 + 45" text-anchor="middle">{{ c.text }}</text>
              <path v-if="c.middle" class="hs-pointer" :d="`M${c.x + c.w / 2 - 5} ${lay.y2 + 19}h10l-5 6z`" />
            </g>
          </template>
          <template v-else>
            <rect class="hs-going" :x="lay.x0" :y="lay.y2 + 28" :width="lay.W" height="24" />
            <rect v-if="zoom.keep" class="hs-play" :x="zoom.keep.x" :y="lay.y2 + 28" :width="zoom.keep.w" height="24" />
            <rect v-else-if="!cur" class="hs-play" :x="lay.x0" :y="lay.y2 + 28" :width="lay.W" height="24" />
            <path v-if="zoom.tick != null" class="hs-tick" :d="`M${zoom.tick} ${lay.y2 + 24}V${lay.y2 + 56}`" />
          </template>
          <text class="hs-label" :x="lay.x0" :y="lay.y2 + 68">{{ word }} {{ ends.a }}</text>
          <text class="hs-label" :x="ends.xb" :y="lay.y2 + 68" text-anchor="end">{{ ends.b }}</text>

          <!-- 3: a scan from the top -->
          <text class="hs-label" :x="lay.x0" :y="lay.y3 + 13">a scan from the top: {{ fmt(rec.scan) }} {{ rec.scan === 1 ? 'id' : 'ids' }} read</text>
          <rect class="hs-all" :x="lay.x0" :y="lay.y3 + 22" :width="lay.W" height="10" />
          <rect class="hs-scan" :x="lay.x0" :y="lay.y3 + 22" :width="scan.w" height="10" />

          <!-- 4: the ids left before each step -->
          <text class="hs-label" :x="lay.x0" :y="lay.y4 + 13">ids left before each step</text>
          <g v-for="c in lefts" :key="c.k" class="hs-left" :class="{ now: c.now, used: c.used }">
            <rect :x="c.x" :y="c.y" :width="c.w" height="22" rx="2" />
            <text :x="c.x + c.w / 2" :y="c.y + 16" text-anchor="middle">{{ c.text }}</text>
          </g>
        </g>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="presetButtons" :active="names.indexOf(presetName)" @press="pick" />
      <DemoButtons v-if="hasSwitch" :buttons="listButtons" :active="state.list" @press="setList" />
      <DemoButtons :buttons="runButtons" reset @press="run" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.hs text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; font-size: var(--fig-tick-label); }
.hs-label { fill: var(--dim); }
.hs-text { fill: var(--fg); }
.hs-all { fill: var(--dim); opacity: 0.3; }
.hs-going { fill: var(--demo-c1); opacity: 0.35; }
.hs-play { fill: var(--demo-c1); }
.hs-tick { stroke: var(--fg); stroke-width: 1.5; fill: none; }
.hs-scan { fill: var(--demo-c2); }
.hs-pointer { fill: var(--fg); }
.hs-cell rect { fill: none; stroke: var(--dim); stroke-width: 1; opacity: 0.45; }
.hs-cell text { fill: var(--dim); font-family: var(--font-mono); }
.hs-cell.on rect { stroke: var(--demo-c1); opacity: 0.5; }
.hs-cell.on text { fill: var(--fg-2); }
.hs-cell.kept rect { fill: color-mix(in srgb, var(--demo-c1) 22%, transparent); opacity: 1; }
.hs-cell.kept text { fill: var(--fg); }
.hs-cell.wanted rect { stroke: var(--demo-c1); stroke-width: 2.5; opacity: 1; }
.hs-cell.lost rect { stroke: var(--warn); }
.hs-cell.lost text { fill: var(--warn); }
.hs-left rect { fill: none; stroke: var(--hair-strong); stroke-width: 1; opacity: 0; }
.hs-left.used rect { opacity: 1; }
.hs-left text { fill: var(--fg-2); }
.hs-left.now rect { stroke: var(--demo-c1); }
.hs-left.now text { fill: var(--demo-c1); }
</style>
