<!--
  TracebackSteps — a recorded traceback, read from the last line up by
  clicks: the last line says what went wrong, the frame above it where, the
  frame above that who called it. A clicked frame shows the lines of the file
  it names, its own line lit. The traceback takes the full width of the slide,
  in the larger steps of the theme's scale; what the clicks found stands in a
  row under it, with "reset" at its end.

    <TracebackSteps src="p4_tracebacks" case="1" class="fig-fill mt-sm" />
    <TracebackSteps src="p4_tracebacks" case="2" class="fig-fill mt-sm" />

  Props
    src      the data file: for each case { text, frames, last, files }
             (written by the week's data script from a recorded run):
             frames [{ file, line, func, code, rows }] in the order Python
             prints them, `rows` the first and the last line of `text` that
             belong to the frame (from 0); last { type, message, row };
             files { name: [its lines] } for the files that are recorded
    case     the key of the case ("1")
    around   lines of the file shown on each side of the frame's line (2)
    syncId   a suffix for a second copy on one slide

  Every part of the traceback is a button: the last line ("what"), the frame
  just above it ("where") and each frame above that ("called from"). The
  readout fills in as they are clicked, in any order; "reset" empties it.
  A frame whose file is not recorded has no file window: its own quoted line
  in the traceback is what is lit.

  Text checked (data2027/p4_tracebacks.json; p4.json run.traceback_case1,
  run.traceback_case2, py.module_not_found_numpy):
    case 1, seven lines: what = ValueError: invalid literal for int() with
      base 10: 'year'; where = co2.py, line 9, rows.append([int(parts[0]),
      float(parts[3]), float(parts[6])]), shown in lines 7 to 11;
      called from = rise.py, line 3, rows = co2.read_rows("co2_mm_mlo.csv"),
      shown in lines 1 to 5
    case 2, four lines: what = ModuleNotFoundError: No module named 'numpy';
      where = machine_rise.py, line 2, import numpy as np; no file window
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from './demo/DemoFrame.vue'
import DemoButtons from './demo/DemoButtons.vue'
import DemoReadout from './demo/DemoReadout.vue'
import CodeLines from './edition2027/CodeLines.vue'
import { useData } from './demo/useData.js'
import { useDemoSync } from './demo/useDemoSync.js'

const props = defineProps({
  src: { type: String, required: true },
  case: { type: [String, Number], default: '1' },
  around: { type: Number, default: 2 },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const tb = computed(() => data.value?.[String(props.case)] ?? null)
const ready = computed(() => !!tb.value?.frames?.length)
const lines = computed(() => tb.value.text.split('\n'))

const state = useDemoSync(`TracebackSteps${props.syncId}`, { seen: [], sel: null })

// The parts, in reading order: the last line, then the frames from the innermost out.
const parts = computed(() => {
  const t = tb.value
  const out = [{ id: 'what', label: 'what', rows: [t.last.row, t.last.row], says: `${t.last.type}: ${t.last.message}` }]
  const inner = [...t.frames].reverse()
  inner.forEach((f, k) => out.push({
    id: k === 0 ? 'where' : k === 1 ? 'from' : `from${k}`,
    label: k === 0 ? 'where' : 'called from',
    rows: f.rows,
    says: `${f.file}, line ${f.line}`,
    frame: f,
  }))
  return out
})
const partOf = (id) => parts.value.find((p) => p.id === id) ?? null
const sel = computed(() => partOf(state.sel))
function press(id) {
  if (!state.seen.includes(id)) state.seen.push(id)
  state.sel = id
}

// the traceback: its first line, then a button a part, in the order printed
const blocks = computed(() => {
  const L = lines.value
  const printed = [...parts.value].sort((a, b) => a.rows[0] - b.rows[0])
  const out = []
  let at = 0
  for (const p of printed) {
    if (p.rows[0] > at) out.push({ key: `t${at}`, tone: 'dim', lines: L.slice(at, p.rows[0]).map((text) => ({ text })) })
    out.push({
      key: p.id,
      button: p.id,
      label: `${p.label}: ${p.says}`,
      tone: state.sel === p.id ? 'lit' : state.seen.includes(p.id) ? 'seen' : '',
      lines: L.slice(p.rows[0], p.rows[1] + 1).map((text) => ({ text })),
    })
    at = p.rows[1] + 1
  }
  if (at < L.length) out.push({ key: `t${at}`, tone: 'dim', lines: L.slice(at).map((text) => ({ text })) })
  return out
})

// the file a clicked frame names: a window of lines around its line
const hasFiles = computed(() => Object.keys(tb.value?.files ?? {}).length > 0)
const windowLines = computed(() => 2 * props.around + 1)
const file = computed(() => {
  const f = sel.value?.frame
  const all = f ? tb.value.files?.[f.file] : null
  if (!all) return null
  const n = Math.min(windowLines.value, all.length)
  const first = Math.max(1, Math.min(all.length - n + 1, f.line - props.around))
  return {
    name: f.file,
    first,
    last: first + n - 1,
    blocks: [{ lines: all.slice(first - 1, first - 1 + n).map((text, k) => ({ text, n: first + k, tone: first + k === f.line ? 'lit' : '' })) }],
  }
})

const readout = computed(() => parts.value.map((p) => ({
  label: p.label,
  value: state.seen.includes(p.id) ? p.says : '–',
  on: state.sel === p.id,
  seen: state.seen.includes(p.id),
})))
</script>

<template>
  <DemoFrame class="tbs" :class="hasFiles ? 'tbs-two' : 'tbs-one'" :ready="ready" instruction="Click the last line, then each frame above it.">
    <template #plot>
      <figure class="demo-plot demo-plot-plain tbs-plot">
        <CodeLines :blocks="blocks" @press="press" />
        <div v-if="hasFiles" class="tbs-file" :style="{ '--tbs-lines': windowLines }">
          <template v-if="file">
            <CodeLines numbered :blocks="file.blocks" />
            <div class="tbs-name">{{ file.name }}</div>
          </template>
        </div>
      </figure>
    </template>
    <template #controls>
      <DemoButtons reset @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout>
        <div v-for="r in readout" :key="r.label" class="tbs-cell">
          <div class="tbs-cell-label">{{ r.label }}</div>
          <div class="tbs-cell-value" :class="{ 'tbs-on': r.on, 'tbs-none': !r.seen }">{{ r.value }}</div>
        </div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
/* the frame's side column becomes a row under the traceback */
.tbs :deep(.demo-body) { grid-template-columns: minmax(0, 1fr); grid-template-rows: minmax(0, 1fr) auto; gap: 0.5rem; }
.tbs :deep(.demo-side) { flex-direction: row; align-items: flex-end; gap: 1.2rem; font-size: var(--card-text); }
.tbs :deep(.demo-readouts) { order: 1; flex: 1 1 auto; }
.tbs :deep(.demo-controls) { order: 2; flex: 0 0 auto; }
.tbs :deep(.demo-btn) { font-size: var(--card-text); }
.tbs :deep(.demo-readout) { display: flex; gap: 0 1.6rem; padding-top: 0.3rem; }
.tbs-plot { display: flex; flex-direction: column; gap: 0.5rem; }
.tbs-plot > :deep(.cl) { flex: 0 0 auto; }
/* 1.18 and 1.25: the theme's --font-size-lg and --font-size-xl, of the body size */
.tbs-two { --slidev-code-font-size: calc(var(--card-text) * 1.18); --slidev-code-line-height: 24px; }
.tbs-one { --slidev-code-font-size: calc(var(--card-text) * 1.25); --slidev-code-line-height: 29px; }
/* line 9 of co2.py, 70 characters and its number, has to fit the slide's width with room at its
   end: the file window is set at 1.05, the theme's --font-size-md */
.tbs-file { --slidev-code-font-size: calc(var(--card-text) * 1.05); }
.tbs-file :deep(.cl) { padding-left: 0.1rem; padding-right: 0.4rem; }
.tbs-file :deep(.cl-gutter) { flex-basis: 1.4rem; padding-right: 0.4rem; }
.tbs-file :deep(.cl-text) { padding-right: 0; }
/* the file window keeps its height before a frame is clicked, so nothing moves */
.tbs-file { position: relative; flex: 0 0 auto; min-width: 0; min-height: calc(var(--tbs-lines) * var(--slidev-code-line-height) + 0.7rem + 2px); }
.tbs-name { position: absolute; top: 0.35rem; right: 0.7rem; font-family: var(--font-mono); font-size: var(--card-text); line-height: 1.5rem; color: var(--fg-2); }
.tbs-cell { display: flex; flex-direction: column; min-width: 0; }
.tbs-cell-label { color: var(--dim); font-size: 0.92em; line-height: 1.2; }
.tbs-cell-value { color: var(--fg); line-height: 1.35; overflow-wrap: anywhere; }
.tbs-cell-value.tbs-on { color: var(--accent); }
.tbs-cell-value.tbs-none { color: var(--dim); }
</style>
