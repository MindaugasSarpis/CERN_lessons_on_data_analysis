<!--
  TraceLoop — a loop run one turn at a time: the list with the item of this
  turn, the code with a pointer and the line it prints under it; at the
  right, under the buttons, a table that starts with the values before the
  loop and gains a row a turn. Three loops (prop `mode`): a running total and
  a count (the default), the largest value so far, and a scan for one id.
  Code, list and table are in the larger step of the theme's scale
  (--font-size-lg), to be read from the back of a room.

    <TraceLoop src="p4_co2" values="year_1959" unit="ppm" class="fig-fill mt-sm" />
    <TraceLoop src="p4_co2" values="sdev_1974" name="cells" unit="ppm" with-if class="fig-fill mt-sm" />
    <TraceLoop mode="max" src="p6_lh22" values="stations" field="elev" name="elevations" unit="m" class="fig-fill mt-sm" />
    <TraceLoop mode="find" src="p6_lh22" values="stations" field="id" name="ids"
               targets="LH000026502 LH000026730 LH000026731" class="fig-fill mt-sm" />

  Props
    src      the data file
    values   the key of the list in it
    name     the list's name in the code drawn (default: `values`)
    unit     of the total, or of the largest value ("ppm")
    withIf   (mode mean) adds the switch "with the if": two lines,
             `if value < 0:` and `continue`, enter the loop and the trace
             starts again
    mode     "mean" (default), "max" or "find"
    field    (max, find) the list holds objects: the key of the value read
             ("elev", "id"); an object's `name` is written in the table
    targets  (find) the ids the buttons look for, separated by spaces; a
             button is labelled with the station's name, or "not in the
             list" for an id the list does not hold. The first is chosen at
             the start.
    syncId   a suffix for a second copy on one slide

  mode "mean", the code drawn (the two lines in brackets with the switch on):
      total = 0.0
      count = 0
      for value in <name>:
          [if value < 0:]
              [continue]
          total = total + value
          count = count + 1
      print(count, round(total / count, 2))
  A turn is one item. After a turn the lines it ran are lit, the lines a
  `continue` skipped are dim, and the pointer is back on the `for` line; after
  the last turn it is on `print`. A skipped item adds no row. "step" takes
  one turn (the pointer walks the lines of the turn), "run" the rest, a turn
  every quarter of a second.

  mode "max", the code drawn:
      largest = <name>[0]
      steps = 0
      for value in <name>[1:]:
          steps = steps + 1
          if value > largest:
              largest = value
      print(largest, steps)
  Cell 0 is read before the loop; a turn is one of the cells 1 … N − 1, so
  N − 1 turns. The cell that holds `largest` is ringed in --mark; after a turn
  whose value is not larger, the line `largest = value` is dim.

  mode "find", the code drawn:
      wanted = "<target>"
      steps = 0
      for station in <name>:
          steps = steps + 1
          if station == wanted:
              break
      print(steps)
  A turn is one cell from the top; the loop ends at the cell that holds the
  id (ringed in --mark) or after the last cell. `break` is dim on a turn that
  did not find it. A press on another target starts the trace again. A cell
  shows the id's last five characters.

  Totals are added in the loop's own order, as Python adds them, and shown as
  round(total, 2): unrounded, the second total of 1959 is 632.0699999999999
  and the second with the `if` 0.6799999999999999. The printed line is what
  Python prints, with the minus sign of the slides (U+2212) for its hyphen.

  Numbers checked (data2027/p4_co2.json; p4.json co2.totals_1959,
  co2.trace_1974_no_if, co2.trace_1974_with_if, py.s24_*):
    year_1959: 315.58, 632.07, 948.72, 1266.44, 1584.73, 1902.88, 2219.42,
      2534.22, 2848.06, 3161.39, 3476.20, 3791.78; count 12; prints 12 315.98
    sdev_1974 without the if: −9.99, −19.98, −29.97, −39.96, −39.65, −39.28,
      −39.04, −38.73, −38.26, −38.04, −37.61, −37.32; prints 12 −3.11
    with the if: four turns add no row, then 0.31, 0.68, 0.92, 1.23, 1.70,
      1.92, 2.35, 2.64; count 8; prints 8 0.33
  (data2027/p6_lh22.json; p6.json lh_elevations, lh_largest_elev,
  lh_scan_vilnius, lh_scan_varena):
    max on the 22 LH elevations: `largest` 15, then 64 (cell 1), 153 (3),
      166 (4), 168 (8, DUKSTAS) and no change after; prints 168 21
    find: PALANGA LH000026502 prints 1; VILNIUS LH000026730 21; an id not
      in the list, LH000026731, 22 (every cell read)
  Under the list, max writes nothing more than the values; after the last
  turn the printed line is followed by the cell and the name of the largest
  ("cell 8: DUKSTAS"). find writes each id's last three characters in its
  cell (the 22 LH ids differ only there); the names are in the table.
-->
<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import CodeLines from 'slidev-addon-course/components/CodeLines.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { fmt, round } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  values: { type: String, required: true },
  name: { type: String, default: '' },
  unit: { type: String, default: 'ppm' },
  withIf: { type: Boolean, default: false },
  mode: { type: String, default: 'mean' },
  field: { type: String, default: '' },
  targets: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const isMax = props.mode === 'max'
const isFind = props.mode === 'find'
const isMean = !isMax && !isFind

const data = useData(() => props.src)
const items = computed(() => data.value?.[props.values] ?? [])
const list = computed(() => items.value.map((x) => (props.field ? x?.[props.field] : x)))
const names = computed(() => items.value.map((x) => (x && typeof x === 'object' ? x.name ?? '' : '')))
const N = computed(() => list.value.length)
const ready = computed(() => N.value > 0)
const listName = computed(() => props.name || props.values)

const state = useDemoSync(`TraceLoop${props.syncId}`, isFind ? { turn: 0, useIf: false, target: 0 } : { turn: 0, useIf: false })
const useIf = computed(() => isMean && props.withIf && state.useIf)

// ---- find: the ids looked for ----
const targetIds = computed(() => props.targets.split(/\s+/).filter(Boolean))
const wanted = computed(() => targetIds.value[Math.max(0, Math.min(targetIds.value.length - 1, state.target ?? 0))] ?? '')
const foundAt = computed(() => list.value.indexOf(wanted.value))

// ---- the turns: mean N, max N − 1 (cell 0 is read before the loop), find up to the cell found ----
const T = computed(() => (isMax ? Math.max(0, N.value - 1) : isFind ? (foundAt.value >= 0 ? foundAt.value + 1 : N.value) : N.value))
const turn = computed(() => Math.max(0, Math.min(T.value, state.turn)))

// ---- the trace: what every turn did, in the loop's own order ----
const trace = computed(() => {
  if (isMax) {
    let largest = list.value[0]
    let best = 0
    return list.value.slice(1, 1 + T.value).map((value, k) => {
      const pos = k + 1
      const larger = value > largest
      if (larger) { largest = value; best = pos }
      return { pos, value, larger, largest, best, steps: k + 1 }
    })
  }
  if (isFind) {
    return list.value.slice(0, T.value).map((value, pos) => ({ pos, value, equal: value === wanted.value, steps: pos + 1 }))
  }
  let total = 0.0
  let count = 0
  return list.value.map((value, pos) => {
    const skipped = useIf.value && value < 0
    if (!skipped) { total = total + value; count = count + 1 }
    return { pos, value, skipped, total, count }
  })
})
const start = computed(() => (isMax ? { largest: list.value[0], best: 0, steps: 0 } : isFind ? { steps: 0 } : { total: 0.0, count: 0 }))
const now = computed(() => (turn.value ? trace.value[turn.value - 1] : start.value))
const done = computed(() => turn.value === T.value && N.value > 0)
const num = (v) => fmt(v, { digits: Number.isInteger(v) ? 0 : 1 })
// max: where the largest value stands, once the loop has ended
const printedNote = computed(() => (isMax && done.value ? `cell ${now.value.best}: ${names.value[now.value.best] || ''}`.replace(/: $/, '') : ''))
const printed = computed(() => {
  if (!done.value) return '–'
  if (isMax) return `${num(now.value.largest)} ${fmt(now.value.steps)}`
  if (isFind) return fmt(now.value.steps)
  return now.value.count ? `${fmt(now.value.count)} ${fmt(round(now.value.total / now.value.count, 2))}` : '–'
})

// ---- the code and the lines of a turn ----
const code = computed(() => {
  if (isMax) {
    return [
      { id: 'largest0', text: `largest = ${listName.value}[0]` },
      { id: 'steps0', text: 'steps = 0' },
      { id: 'for', text: `for value in ${listName.value}[1:]:` },
      { id: 'steps', text: '    steps = steps + 1' },
      { id: 'if', text: '    if value > largest:' },
      { id: 'largest', text: '        largest = value' },
      { id: 'print', text: 'print(largest, steps)' },
    ]
  }
  if (isFind) {
    return [
      { id: 'wanted0', text: `wanted = "${wanted.value}"` },
      { id: 'steps0', text: 'steps = 0' },
      { id: 'for', text: `for station in ${listName.value}:` },
      { id: 'steps', text: '    steps = steps + 1' },
      { id: 'if', text: '    if station == wanted:' },
      { id: 'break', text: '        break' },
      { id: 'print', text: 'print(steps)' },
    ]
  }
  const L = [
    { id: 'total0', text: 'total = 0.0' },
    { id: 'count0', text: 'count = 0' },
    { id: 'for', text: `for value in ${listName.value}:` },
  ]
  if (useIf.value) L.push({ id: 'if', text: '    if value < 0:' }, { id: 'continue', text: '        continue' })
  L.push({ id: 'total', text: '    total = total + value' }, { id: 'count', text: '    count = count + 1' }, { id: 'print', text: 'print(count, round(total / count, 2))' })
  return L
})
// The lines turn k runs, in order; the last is where the pointer rests.
const path = computed(() => {
  if (!turn.value) return isMax ? ['largest0', 'steps0', 'for'] : isFind ? ['wanted0', 'steps0', 'for'] : ['total0', 'count0', 'for']
  const t = trace.value[turn.value - 1]
  const p = ['for']
  if (isMax) {
    p.push('steps', 'if')
    if (t.larger) p.push('largest')
  } else if (isFind) {
    p.push('steps', 'if')
    if (t.equal) p.push('break')
  } else {
    if (useIf.value) p.push('if')
    if (t.skipped) p.push('continue')
    else p.push('total', 'count')
  }
  p.push(done.value ? 'print' : 'for')
  return p
})
// the lines this turn passed over: the body a `continue` skipped, an assignment or a `break` not run
const dimNow = computed(() => {
  if (!turn.value) return []
  const t = trace.value[turn.value - 1]
  if (isMax) return t.larger ? [] : ['largest']
  if (isFind) return t.equal ? [] : ['break']
  return t.skipped ? ['total', 'count'] : []
})

// The pointer walks the lines of a single step; in a run, or in a window that is not live, it is at its rest.
const walk = ref(-1)
let walkTimer = 0
let lastChange = 0
const stopWalk = () => { if (walkTimer) clearTimeout(walkTimer); walkTimer = 0; walk.value = -1 }
function startWalk() {
  stopWalk()
  if (typeof window === 'undefined' || window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) return
  walk.value = 0
  const next = () => {
    if (walk.value >= path.value.length - 1) { walk.value = -1; walkTimer = 0; return }
    walk.value += 1
    walkTimer = setTimeout(next, 150)
  }
  walkTimer = setTimeout(next, 150)
}
watch(() => [state.turn, state.useIf, state.target], ([t], [was]) => {
  const t0 = typeof performance !== 'undefined' ? performance.now() : 0
  const single = state.$live && t === was + 1 && t0 - lastChange > 600
  lastChange = t0
  if (single) startWalk()
  else stopWalk()
})
const pointerAt = computed(() => (walk.value >= 0 ? path.value[Math.min(walk.value, path.value.length - 1)] : path.value[path.value.length - 1]))
const blocks = computed(() => [{
  lines: code.value.map((l) => ({
    text: l.text,
    pointer: l.id === pointerAt.value,
    tone: path.value.includes(l.id) && !(l.id === 'for' && !turn.value) ? 'lit' : dimNow.value.includes(l.id) ? 'dim' : '',
  })),
}])

// ---- run: a turn every 250 ms (a loop's turns take the same time each) ----
const playing = ref(false)
let playTimer = 0
function stopPlay() { if (playTimer) clearTimeout(playTimer); playTimer = 0; playing.value = false }
function tick() {
  if (turn.value >= T.value) { stopPlay(); return }
  state.turn = turn.value + 1
  if (turn.value >= T.value) { stopPlay(); return }
  playTimer = setTimeout(tick, 250)
}
function run() {
  if (playing.value) { stopPlay(); return }
  if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { state.turn = T.value; return }
  if (turn.value >= T.value) state.turn = 0
  playing.value = true
  playTimer = setTimeout(tick, 250)
}
function step() {
  stopPlay()
  if (turn.value < T.value) state.turn = turn.value + 1
}
function press(id) {
  if (id === 'step') step()
  else if (id === 'run') run()
  else if (id === 'if') { stopPlay(); state.useIf = !state.useIf; state.turn = 0 }
}
function pick(i) { stopPlay(); state.target = i; state.turn = 0 }
function reset() { stopPlay(); stopWalk(); state.$reset() }
onBeforeUnmount(() => { stopPlay(); stopWalk() })

// ---- the list and the table ----
const val = (v) => (isMean ? fmt(v, { digits: 2 }) : isFind ? `…${String(v).slice(-3)}` : num(v))
// the cell of this turn: mean and find read cell k − 1 on turn k, max cell k
const curPos = computed(() => (isMax ? (turn.value ? turn.value : -1) : turn.value - 1))
const cells = computed(() => list.value.map((value, pos) => {
  if (!isMean) {
    const past = isMax ? pos <= turn.value : pos < turn.value
    const best = isMax ? pos === now.value.best : done.value && pos === foundAt.value
    return { pos, text: val(value), name: '', current: pos === curPos.value, past, best, skipped: false, mark: false }
  }
  const t = trace.value[pos]
  const past = pos < turn.value
  return { pos, text: val(value), name: '', current: pos === turn.value - 1, past, skipped: past && t.skipped, mark: past && !t.skipped && value < 0 }
}))
// the first row is the lines before the loop
const allRows = computed(() => [
  { pos: -1, ...start.value },
  ...trace.value.slice(0, turn.value).filter((t) => !t.skipped),
])
// The table shows as many turns as its box holds: the last ones, under a row "…".
const ROW = 23    // px, the row height set in the style below
const HEAD = 25
const tableBox = ref(null)
const tableH = ref(0)
let ro = null
onMounted(() => {
  ro = new ResizeObserver(([e]) => { tableH.value = e.contentRect.height })
  if (tableBox.value) ro.observe(tableBox.value)
})
watch(tableBox, (el) => { if (el && ro) ro.observe(el) })
onBeforeUnmount(() => ro?.disconnect())
const maxRows = computed(() => (tableH.value ? Math.max(3, Math.floor((tableH.value - HEAD) / ROW)) : 13))
const rows = computed(() => (allRows.value.length <= maxRows.value ? allRows.value : allRows.value.slice(allRows.value.length - (maxRows.value - 1))))
const cut = computed(() => allRows.value.length > maxRows.value)
const cols = isMax ? 5 : 4

const buttons = computed(() => [
  { id: 'step', label: 'step', disabled: done.value },
  { id: 'run', label: playing.value ? 'stop' : 'run' },
  ...(isMean && props.withIf ? [{ id: 'if', label: 'with the if' }] : []),
])
const targetButtons = computed(() => targetIds.value.map((id, i) => {
  const at = list.value.indexOf(id)
  return { id: i, label: at >= 0 ? names.value[at] || id : 'not in the list', title: id }
}))
const label = computed(() => {
  if (!ready.value) return ''
  if (isMax) return `the loop over ${N.value} values after ${turn.value} turns: largest ${num(now.value.largest)}, steps ${now.value.steps}`
  if (isFind) return `a scan of ${N.value} ids for ${wanted.value} after ${turn.value} turns: steps ${now.value.steps}${done.value ? (foundAt.value >= 0 ? ', found' : ', not in the list') : ''}`
  return `the loop over ${N.value} values after ${turn.value} turns: total ${val(round(now.value.total, 2))}, count ${now.value.count}`
})
const instruction = isMax ? 'Step: say whether the next value is larger.' : isFind ? 'Pick a station; say the steps before you run.' : 'Step: say the next total before it appears.'
</script>

<template>
  <DemoFrame class="tl" :class="{ 'tl-wide': !isMean }" :ready="ready" side="19rem" :instruction="instruction">
    <template #plot>
      <figure class="demo-plot demo-plot-plain tl-plot" role="img" :aria-label="label">
        <div class="tl-list">
          <div v-for="c in cells" :key="c.pos" class="tl-cell" :class="{ 'tl-current': c.current, 'tl-past': c.past, 'tl-skipped': c.skipped, 'tl-mark': c.mark, 'tl-best': c.best }">
            <span class="tl-pos">{{ c.pos }}</span>
            <span class="tl-val">{{ c.text }}</span>
            <span v-if="c.name" class="tl-name">{{ c.name }}</span>
          </div>
        </div>
        <CodeLines :blocks="blocks" />
        <div class="tl-out"><span class="tl-out-label">printed</span><span class="tl-out-text" :class="{ 'tl-out-none': !done }">{{ printed }}</span><span v-if="printedNote" class="tl-out-label">{{ printedNote }}</span></div>
      </figure>
    </template>
    <template #controls>
      <DemoButtons v-if="isFind" label="wanted" :buttons="targetButtons" :active="state.target" @press="pick" />
      <DemoButtons :buttons="buttons" :active="state.useIf ? 'if' : null" reset @press="press" @reset="reset" />
    </template>
    <template #readout>
      <div ref="tableBox" class="tl-table">
        <table class="demo-table">
          <thead>
            <tr v-if="isMax"><th>position</th><th>value</th><th>larger?</th><th>largest ({{ unit }})</th><th>steps</th></tr>
            <tr v-else-if="isFind"><th>position</th><th>station</th><th>equal?</th><th>steps</th></tr>
            <tr v-else><th>position</th><th>value</th><th>total ({{ unit }})</th><th>count</th></tr>
          </thead>
          <tbody>
            <tr v-if="cut"><td v-for="k in cols" :key="k">{{ k === 1 ? '…' : '' }}</td></tr>
            <template v-if="isMax">
              <tr v-for="r in rows" :key="r.pos" :class="{ on: r.pos === curPos, 'tl-row-best': r.pos >= 0 && r.larger }">
                <template v-if="r.pos < 0"><td>start</td><td>{{ num(list[0]) }}</td><td>the first</td><td>{{ num(r.largest) }}</td><td>0</td></template>
                <template v-else><td>{{ r.pos }}</td><td>{{ num(r.value) }}</td><td>{{ r.larger ? 'yes' : 'no' }}</td><td>{{ num(r.largest) }}</td><td>{{ r.steps }}</td></template>
              </tr>
            </template>
            <template v-else-if="isFind">
              <tr v-for="r in rows" :key="r.pos" :class="{ on: r.pos === curPos, 'tl-row-best': r.pos >= 0 && r.equal }">
                <template v-if="r.pos < 0"><td>start</td><td /><td /><td>0</td></template>
                <template v-else><td>{{ r.pos }}</td><td>{{ names[r.pos] || val(r.value) }}</td><td>{{ r.equal ? 'yes' : 'no' }}</td><td>{{ r.steps }}</td></template>
              </tr>
            </template>
            <template v-else>
              <tr v-for="r in rows" :key="r.pos" :class="{ on: r.pos === turn - 1, 'tl-row-mark': r.value !== null && r.value !== undefined && r.value < 0 }">
                <template v-if="r.pos < 0"><td>start</td><td /><td>0.0</td><td>0</td></template>
                <template v-else><td>{{ r.pos }}</td><td>{{ val(r.value) }}</td><td>{{ val(round(r.total, 2)) }}</td><td>{{ r.count }}</td></template>
              </tr>
            </template>
          </tbody>
        </table>
      </div>
    </template>
  </DemoFrame>
</template>

<style scoped>
.tl { --tl-type: calc(var(--card-text) * 1.18); }            /* the theme's --font-size-lg, of 1rem */
.tl-plot { display: flex; flex-direction: column; gap: 0.6rem; font-size: var(--card-text); }
/* the list in two rows of six, so that its numbers are as large as the code */
.tl-list { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 0.25rem 0.4rem; min-width: 0; }
/* max, find: 22 cells in two rows of eleven, a name under each */
.tl-wide .tl-list { grid-template-columns: repeat(11, minmax(0, 1fr)); gap: 0.2rem 0.25rem; }
.tl-wide .tl-plot { gap: 0.45rem; }
.tl-wide :deep(.cl) { --slidev-code-line-height: 23px; }
.tl-cell { min-width: 0; display: flex; flex-direction: column; align-items: stretch; }
.tl-pos { text-align: center; font-size: 0.92em; line-height: 1.05rem; color: var(--dim); }
.tl-val {
  text-align: center;
  font-size: var(--font-size-lg);
  line-height: 1.65rem;
  white-space: nowrap;
  color: var(--fg);
  border: 1px solid var(--hair-strong);
  border-radius: 3px;
  background: var(--panel);
}
.tl-wide .tl-val { font-size: var(--card-text); }
.tl-name { text-align: center; font-size: 0.56em; line-height: 0.95rem; letter-spacing: -0.02em; color: var(--fg-2); white-space: nowrap; }
.tl-past .tl-val { color: var(--fg-2); }
.tl-skipped .tl-val { color: var(--dim); }
.tl-mark .tl-val { color: var(--warn); }
.tl-best .tl-val { border-color: var(--demo-mark); box-shadow: inset 0 0 0 1px var(--demo-mark); color: var(--demo-mark); }
.tl-best .tl-name { color: var(--demo-mark); }
.tl-current .tl-val { border-color: var(--demo-c1); background: color-mix(in srgb, var(--demo-c1) 13%, transparent); color: var(--fg); }
.tl-current.tl-best .tl-val { border-color: var(--demo-mark); background: color-mix(in srgb, var(--demo-mark) 13%, transparent); color: var(--demo-mark); }
.tl-current.tl-mark .tl-val { border-color: var(--warn); background: color-mix(in srgb, var(--warn) 13%, transparent); color: var(--warn); }
.tl-current.tl-skipped .tl-val { border-color: var(--dim); background: none; color: var(--dim); }
.tl-current .tl-pos { color: var(--fg); }
.tl :deep(.cl) { --slidev-code-font-size: var(--tl-type); --slidev-code-line-height: 26px; flex: 0 0 auto; }
/* the printed line, in the code's column of text (the block's border and padding, the gutter) */
.tl-out { display: flex; align-items: baseline; gap: 0.9rem; padding-left: calc(1.65rem + 3px); font-size: var(--tl-type); line-height: 1.5rem; }
.tl-out-label { color: var(--dim); font-size: 0.86em; }
.tl-out-text { font-family: var(--font-mono); letter-spacing: 0; white-space: pre; color: var(--fg); }
.tl-out-text.tl-out-none { color: var(--dim); }
.tl :deep(.demo-btn) { font-size: var(--card-text); }
/* no overflow: hidden here: a table wider than its place has to show in scripts/check-demos.mjs */
.tl-table { flex: 1 1 0; min-width: 0; min-height: 0; font-size: var(--card-text); }
.tl-table .demo-table { font-size: var(--font-size-lg); }
.tl-wide .tl-table .demo-table { font-size: var(--card-text); }
.tl-table tr { height: 23px; }
.tl-table th { height: 25px; font-size: 0.8em; line-height: 1.2; }
.tl-table td { line-height: 1.2; }
.tl-table .demo-table tr.tl-row-mark td { color: var(--warn); }
.tl-table .demo-table tr.tl-row-best td { color: var(--demo-c3); }
</style>
