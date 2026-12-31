<!--
  TracebackSteps — a recorded traceback, read from the last line up by
  clicks: the last line says what went wrong, the frame above it where, the
  frame above that who called it. A clicked frame shows the lines of the file
  it names, its own line lit. The traceback takes the full width of the slide,
  in the larger steps of the theme's scale; what the clicks found stands in a
  row under it, with "reset" at its end.

    <TracebackSteps src="p4_tracebacks" case="1" class="fig-fill mt-sm" />
    <TracebackSteps src="p4_tracebacks" case="2" choose class="fig-fill mt-sm" />

  Props
    src      the data file: for each case { text, frames, last, files }
             (written by the week's data script from a recorded run):
             frames [{ file, line, func, code, rows }] in the order Python
             prints them, `rows` the first and the last line of `text` that
             belong to the frame (from 0); last { type, message, row };
             files { name: [its lines] } for the files that are recorded;
             a case may add fixes [{ id, label, change, installed, command,
             output, says }], the ways out of its error
    case     the key of the case ("1")
    around   lines of the file shown on each side of the frame's line (2)
    choose   offer the case's `fixes` to the room (false). Without it, or
             for a case that has no `fixes`, nothing below is drawn
    start    the parts read in the opening state, e.g. "what,where" (default
             none); the last one is selected, so its file window shows; with
             `choose` and every part read, the panel asks which thing to change
    syncId   a suffix for a second copy on one slide

  Every part of the traceback is a button: the last line ("what"), the frame
  just above it ("where") and each frame above that ("called from"). The
  readout fills in as they are clicked, in any order; "reset" empties it.
  A frame whose file is not recorded has no file window: its own quoted line
  in the traceback is what is lit.

  With `choose`, a button a fix stands beside the traceback, its label from
  the data; the buttons are greyed until every part has been read. A chosen
  fix dims the traceback and fills the panel under it: what changed (the
  words of `change` before its first ": "), how (the rest of `change`; drawn
  as a typed line when it starts with a prompt; `installed` under it), the
  command run next (`command`) and what it gave (`output`). The readout
  gains the cell "fixed by" with the fix's `says` and stands in two rows, a
  label before its value (what and where, then the fix). The other fix can
  be chosen after it and takes the panel; "reset" empties everything. The
  label of a button takes the kit's symbol markup (DemoButtons). Sizes: the
  traceback at 1.18 of the body size (as case 1), the panel's typed lines at
  1.05, its words at the body size; on a slide with a two-line title the
  panel is 163 px high and the longer fix fills 140 px of it.

  Text checked (data2027/p4_tracebacks.json; p4.json run.traceback_case1,
  run.traceback_case2, py.module_not_found_numpy):
    case 1, seven lines: what = ValueError: invalid literal for int() with
      base 10: 'year'; where = co2.py, line 9, rows.append([int(parts[0]),
      float(parts[3]), float(parts[6])]), shown in lines 7 to 11;
      called from = rise.py, line 3, rows = co2.read_rows("co2_mm_mlo.csv"),
      shown in lines 1 to 5
    case 2, four lines: what = ModuleNotFoundError: No module named 'numpy';
      where = machine_rise.py, line 2, import numpy as np; no file window
    case 2 with `choose` (fixes[].label, change, installed, command, output,
      says):
      "edit the script": the script, rewritten with the standard library
        only, as rise.py; (analysis) $ python rise.py gives 825 8.64 26.34;
        fixed by = the script changed; the environment did not
      "install into analysis": the environment, (analysis) $ conda install
        numpy pandas matplotlib, 3 packages asked for, 115 installed (Linux);
        (analysis) $ python machine_rise.py co2_mm_mlo.csv gives: the three
        imports run; run 1 goes on to its fitted lines, 8.10 ppm per decade
        (1960s) to 26.15 (2020s); fixed by = the environment changed: write
        it down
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
  choose: { type: Boolean, default: false },
  start: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const tb = computed(() => data.value?.[String(props.case)] ?? null)
const ready = computed(() => !!tb.value?.frames?.length)
const lines = computed(() => tb.value.text.split('\n'))

// prop `start`: the parts read in the opening state ("what,where"), the last of them selected
const startIds = props.start.split(',').map((x) => x.trim()).filter(Boolean)
const state = useDemoSync(`TracebackSteps${props.syncId}`, { seen: [...startIds], sel: startIds.at(-1) ?? null, fix: null })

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

// the ways out of the error (prop `choose`), offered once every part has been read
const fixes = computed(() => (props.choose ? tb.value?.fixes ?? [] : []))
const choosing = computed(() => fixes.value.length > 0)
const allRead = computed(() => parts.value.every((p) => state.seen.includes(p.id)))
const fix = computed(() => fixes.value.find((f) => f.id === state.fix) ?? null)
const fixButtons = computed(() => fixes.value.map((f) => ({ id: f.id, label: f.label, disabled: !allRead.value })))
function chooseFix(id) {
  if (!allRead.value) return
  state.fix = id
  state.sel = null
}
// `change` is "what changed: how". The how is a typed line when it starts with a prompt.
const PROMPT = /^(\([^)]*\) )?[$>] /
const change = computed(() => {
  const text = fix.value?.change ?? ''
  const at = text.indexOf(': ')
  const how = at > 0 ? text.slice(at + 2) : text
  return { what: at > 0 ? text.slice(0, at) : '', how, typed: PROMPT.test(how) }
})
const typed = (text) => [{ lines: [{ text }] }]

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
      tone: state.sel === p.id ? 'lit' : fix.value ? 'dim' : state.seen.includes(p.id) ? 'seen' : '',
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

const readout = computed(() => {
  const cells = parts.value.map((p) => ({
    label: p.label,
    value: state.seen.includes(p.id) ? p.says : '–',
    on: state.sel === p.id,
    seen: state.seen.includes(p.id),
    code: p.id === 'what',
  }))
  if (choosing.value) cells.push({ label: 'fixed by', value: fix.value?.says ?? '–', on: !!fix.value && !sel.value, seen: !!fix.value, fix: true })
  return cells
})
const startedAll = computed(() => startIds.length > 0 && parts.value.every((p) => startIds.includes(p.id)))
const instruction = computed(() => {
  if (choosing.value) return startedAll.value ? 'Choose a fix, then the other one.' : 'Click the last line, then each frame. Then choose a fix.'
  return startIds.length ? 'Read on up: click the frame above.' : 'Click the last line, then each frame above it.'
})
// before a choice the panel asks the question: what each fix changes, from the data
const question = computed(() => `${fixes.value.map((f) => String(f.change ?? '').split(': ')[0]).filter(Boolean).join(', or ')}?`)
</script>

<template>
  <DemoFrame class="tbs" :class="[hasFiles ? 'tbs-two' : 'tbs-one', { 'tbs-fixes': choosing }]" :ready="ready" :instruction="instruction">
    <template #plot>
      <figure class="demo-plot demo-plot-plain tbs-plot" :class="{ 'tbs-choose': choosing }">
        <CodeLines :blocks="blocks" @press="press" />
        <div v-if="choosing" class="tbs-choice">
          <DemoButtons :buttons="fixButtons" :active="state.fix" @press="chooseFix" />
        </div>
        <div v-if="hasFiles" class="tbs-file" :style="{ '--tbs-lines': windowLines }">
          <template v-if="file">
            <CodeLines numbered :blocks="file.blocks" />
            <div class="tbs-name">{{ file.name }}</div>
          </template>
        </div>
        <div v-if="choosing" class="tbs-panel" :class="{ 'tbs-panel-on': fix }">
          <div v-if="!fix && allRead" class="tbs-question">{{ question }}</div>
          <template v-if="fix">
            <div class="tbs-changed">{{ change.what }}</div>
            <div class="tbs-step">
              <div v-if="change.typed" class="tbs-typed data-verbatim"><CodeLines :blocks="typed(change.how)" /></div>
              <div v-else class="tbs-words">{{ change.how }}</div>
              <div v-if="fix.installed" class="tbs-installed">{{ fix.installed }}</div>
            </div>
            <div class="tbs-step tbs-run">
              <div class="tbs-typed data-verbatim"><CodeLines :blocks="typed(fix.command)" /></div>
              <div class="tbs-output">{{ fix.output }}</div>
            </div>
          </template>
        </div>
      </figure>
    </template>
    <template #controls>
      <DemoButtons reset @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout>
        <div v-for="r in readout" :key="r.label" class="tbs-cell" :class="{ 'tbs-cell-fix': r.fix }">
          <div class="tbs-cell-label">{{ r.label }}</div>
          <div class="tbs-cell-value" :class="{ 'tbs-on': r.on, 'tbs-none': !r.seen, 'tbs-code': r.code && r.seen }">{{ r.value }}</div>
        </div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.tbs-panel { position: relative; }
.tbs-question { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; color: var(--fg-2); font-size: var(--font-size-xl, 1.6rem); }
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
/* Python's own line in its own type: the sans face draws ' (U+0027) slanted, so 'numpy' read as typographic quotes */
.tbs-cell-value.tbs-code { font-family: var(--font-mono); }
/* a frame's file and line, or the label 'called from', stay on one line; Python's line wraps */
.tbs-cell-label, .tbs-cell:not(:first-child) .tbs-cell-value:not(.tbs-code) { white-space: nowrap; }
.tbs-cell-fix .tbs-cell-value { white-space: normal; }

/* with `choose`: a button a fix beside the traceback, the chosen fix in a panel that takes the
   rest of the height (it is there, empty, before a choice, so nothing moves). The traceback is
   set at 1.18, as the one of two files; the panel's typed lines at 1.05, its words at the body
   size. */
.tbs-plot.tbs-choose {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  grid-template-rows: auto minmax(0, 1fr);
  gap: 0.5rem 1rem;
  --slidev-code-font-size: calc(var(--card-text) * 1.18);
  --slidev-code-line-height: 24px;
}
.tbs-two .tbs-plot.tbs-choose { grid-template-rows: auto auto minmax(0, 1fr); }
.tbs-choose > .tbs-file,
.tbs-choose > .tbs-panel { grid-column: 1 / -1; }
.tbs-choice { display: flex; flex-direction: column; justify-content: center; min-width: 0; }
.tbs-choice :deep(.demo-buttons) { flex-direction: column; align-items: stretch; gap: 0.5rem; }
.tbs-choice :deep(.demo-btn) { font-size: calc(var(--card-text) * 1.18); padding: 0.3rem 0.9rem; }
/* before a choice: the place of the panel, faint */
.tbs-panel {
  min-width: 0;
  min-height: 0;
  border-left: 2px solid color-mix(in srgb, var(--dim) 35%, transparent);
  border-radius: 3px;
  background: color-mix(in srgb, var(--dim) 5%, transparent);
}
.tbs-panel-on {
  display: grid;
  grid-template-columns: auto minmax(0, 1fr);
  align-content: center;
  align-items: start;
  gap: 0.3rem 1.1rem;
  padding: 0.25rem 0.8rem;
  border-left-color: var(--accent);
  background: color-mix(in srgb, var(--accent) 7%, transparent);
  font-size: var(--card-text);
  line-height: 1.3;
  --slidev-code-font-size: calc(var(--card-text) * 1.05);
  --slidev-code-line-height: 21px;
}
/* what changed, on the line of the typed text or the words beside it (the padding and the
   border of a box of typed text: 0.35rem and 1px) */
.tbs-changed,
.tbs-words { padding-top: calc(0.35rem + 1px); font-size: calc(var(--card-text) * 1.05); line-height: 21px; }
.tbs-changed { grid-row: 1 / span 2; color: var(--accent); font-weight: 600; white-space: nowrap; }
.tbs-step { grid-column: 2; display: flex; flex-direction: column; gap: 0.15rem; min-width: 0; }
.tbs-typed :deep(.cl) { padding-left: 0.6rem; }
.tbs-typed :deep(.cl-gutter) { display: none; }
.tbs-words { padding-bottom: calc(0.35rem + 1px); color: var(--fg); }
.tbs-installed { color: var(--fg-2); }
.tbs-output { color: var(--fg); }
/* the readout in two rows, a label before its value: what and where, then the fix */
.tbs-fixes :deep(.demo-readout) { flex-wrap: wrap; }
.tbs-fixes .tbs-cell { flex-direction: row; align-items: baseline; gap: 0.5rem; }
.tbs-fixes .tbs-cell-fix { flex: 0 0 100%; }
</style>
