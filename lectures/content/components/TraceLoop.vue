<!--
  TraceLoop — a loop that keeps a running total and a count, run one turn at
  a time: the list with the item of this turn, the code with a pointer and
  the line it prints under it; at the right, under the buttons, a table that
  starts with the values before the loop and gains a row a turn.
  Code, list and table are in the larger step of the theme's scale
  (--font-size-lg), to be read from the back of a room.

    <TraceLoop src="p4_co2" values="year_1959" unit="ppm" class="fig-fill mt-sm" />
    <TraceLoop src="p4_co2" values="sdev_1974" name="cells" unit="ppm" with-if class="fig-fill mt-sm" />

  Props
    src      the data file
    values   the key of the list in it
    name     the list's name in the code drawn (default: `values`)
    unit     of the total ("ppm")
    withIf   adds the switch "with the if": two lines, `if value < 0:` and
             `continue`, enter the loop and the trace starts again
    syncId   a suffix for a second copy on one slide

  The code drawn (the two lines in brackets with the switch on):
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
-->
<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import DemoFrame from './demo/DemoFrame.vue'
import DemoButtons from './demo/DemoButtons.vue'
import CodeLines from './edition2027/CodeLines.vue'
import { useData } from './demo/useData.js'
import { useDemoSync } from './demo/useDemoSync.js'
import { fmt, round } from './demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  values: { type: String, required: true },
  name: { type: String, default: '' },
  unit: { type: String, default: 'ppm' },
  withIf: { type: Boolean, default: false },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const list = computed(() => data.value?.[props.values] ?? [])
const N = computed(() => list.value.length)
const ready = computed(() => N.value > 0)

const state = useDemoSync(`TraceLoop${props.syncId}`, { turn: 0, useIf: false })
const useIf = computed(() => props.withIf && state.useIf)
const turn = computed(() => Math.max(0, Math.min(N.value, state.turn)))

// ---- the trace: what every turn did, in the loop's own order ----
const trace = computed(() => {
  let total = 0.0
  let count = 0
  return list.value.map((value, pos) => {
    const skipped = useIf.value && value < 0
    if (!skipped) { total = total + value; count = count + 1 }
    return { pos, value, skipped, total, count }
  })
})
const now = computed(() => (turn.value ? trace.value[turn.value - 1] : { total: 0.0, count: 0 }))
const done = computed(() => turn.value === N.value && N.value > 0)
const printed = computed(() => (done.value && now.value.count ? `${fmt(now.value.count)} ${fmt(round(now.value.total / now.value.count, 2))}` : '–'))

// ---- the code and the lines of a turn ----
const code = computed(() => {
  const L = [
    { id: 'total0', text: 'total = 0.0' },
    { id: 'count0', text: 'count = 0' },
    { id: 'for', text: `for value in ${props.name || props.values}:` },
  ]
  if (useIf.value) L.push({ id: 'if', text: '    if value < 0:' }, { id: 'continue', text: '        continue' })
  L.push({ id: 'total', text: '    total = total + value' }, { id: 'count', text: '    count = count + 1' }, { id: 'print', text: 'print(count, round(total / count, 2))' })
  return L
})
// The lines turn k runs, in order; the last is where the pointer rests.
const path = computed(() => {
  if (!turn.value) return ['total0', 'count0', 'for']
  const t = trace.value[turn.value - 1]
  const p = ['for']
  if (useIf.value) p.push('if')
  if (t.skipped) p.push('continue')
  else p.push('total', 'count')
  p.push(done.value ? 'print' : 'for')
  return p
})
const skippedNow = computed(() => turn.value > 0 && trace.value[turn.value - 1].skipped)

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
watch(() => [state.turn, state.useIf], ([t], [was]) => {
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
    tone: path.value.includes(l.id) && !(l.id === 'for' && !turn.value) ? 'lit' : skippedNow.value && (l.id === 'total' || l.id === 'count') ? 'dim' : '',
  })),
}])

// ---- run: a turn every 250 ms (a loop's turns take the same time each) ----
const playing = ref(false)
let playTimer = 0
function stopPlay() { if (playTimer) clearTimeout(playTimer); playTimer = 0; playing.value = false }
function tick() {
  if (turn.value >= N.value) { stopPlay(); return }
  state.turn = turn.value + 1
  if (turn.value >= N.value) { stopPlay(); return }
  playTimer = setTimeout(tick, 250)
}
function run() {
  if (playing.value) { stopPlay(); return }
  if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { state.turn = N.value; return }
  if (turn.value >= N.value) state.turn = 0
  playing.value = true
  playTimer = setTimeout(tick, 250)
}
function step() {
  stopPlay()
  if (turn.value < N.value) state.turn = turn.value + 1
}
function press(id) {
  if (id === 'step') step()
  else if (id === 'run') run()
  else if (id === 'if') { stopPlay(); state.useIf = !state.useIf; state.turn = 0 }
}
function reset() { stopPlay(); stopWalk(); state.$reset() }
onBeforeUnmount(() => { stopPlay(); stopWalk() })

// ---- the list and the table ----
const val = (v) => fmt(v, { digits: 2 })
const cells = computed(() => list.value.map((value, pos) => {
  const t = trace.value[pos]
  const past = pos < turn.value
  return { pos, text: val(value), current: pos === turn.value - 1, past, skipped: past && t.skipped, mark: past && !t.skipped && value < 0 }
}))
// the first row is the two lines before the loop: total 0.0, count 0
const allRows = computed(() => [
  { pos: -1, value: null, total: 0.0, count: 0 },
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

const buttons = computed(() => [
  { id: 'step', label: 'step', disabled: done.value },
  { id: 'run', label: playing.value ? 'stop' : 'run' },
  ...(props.withIf ? [{ id: 'if', label: 'with the if' }] : []),
])
const label = computed(() => (ready.value ? `the loop over ${N.value} values after ${turn.value} turns: total ${val(round(now.value.total, 2))}, count ${now.value.count}` : ''))
</script>

<template>
  <DemoFrame class="tl" :ready="ready" side="19rem" instruction="Step: say the next total before it appears.">
    <template #plot>
      <figure class="demo-plot demo-plot-plain tl-plot" role="img" :aria-label="label">
        <div class="tl-list">
          <div v-for="c in cells" :key="c.pos" class="tl-cell" :class="{ 'tl-current': c.current, 'tl-past': c.past, 'tl-skipped': c.skipped, 'tl-mark': c.mark }">
            <span class="tl-pos">{{ c.pos }}</span>
            <span class="tl-val">{{ c.text }}</span>
          </div>
        </div>
        <CodeLines :blocks="blocks" />
        <div class="tl-out"><span class="tl-out-label">printed</span><span class="tl-out-text" :class="{ 'tl-out-none': !done }">{{ printed }}</span></div>
      </figure>
    </template>
    <template #controls>
      <DemoButtons :buttons="buttons" :active="state.useIf ? 'if' : null" reset @press="press" @reset="reset" />
    </template>
    <template #readout>
      <div ref="tableBox" class="tl-table">
        <table class="demo-table">
          <thead><tr><th>position</th><th>value</th><th>total ({{ unit }})</th><th>count</th></tr></thead>
          <tbody>
            <tr v-if="cut"><td>…</td><td /><td /><td /></tr>
            <tr v-for="r in rows" :key="r.pos" :class="{ on: r.pos === turn - 1, 'tl-row-mark': r.value !== null && r.value < 0 }">
              <template v-if="r.pos < 0"><td>start</td><td /><td>0.0</td><td>0</td></template>
              <template v-else><td>{{ r.pos }}</td><td>{{ val(r.value) }}</td><td>{{ val(round(r.total, 2)) }}</td><td>{{ r.count }}</td></template>
            </tr>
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
.tl-past .tl-val { color: var(--fg-2); }
.tl-skipped .tl-val { color: var(--dim); }
.tl-mark .tl-val { color: var(--warn); }
.tl-current .tl-val { border-color: var(--demo-c1); background: color-mix(in srgb, var(--demo-c1) 13%, transparent); color: var(--fg); }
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
.tl-table tr { height: 23px; }
.tl-table th { height: 25px; font-size: 0.8em; line-height: 1.2; }
.tl-table td { line-height: 1.2; }
.tl-table .demo-table tr.tl-row-mark td { color: var(--warn); }
</style>
