<!--
  DiffHunks — a change as Git lists it: the lines that went and the lines
  that came. (A hunk is Git's word for one block of changed lines with its
  unchanged neighbours; the word is not shown.)

    <DiffHunks mode="pair" src="p5_diff_table"
               :labels="['Smiltė’s copy', 'the copy Tomas sent back']" class="fig-fill mt-sm" />
    <DiffHunks mode="stat" src="p5_agent_diff" guard="data/raw" class="fig-fill mt-sm" />

  mode="pair"  two versions of one file side by side, numbered; "the line
               that differs" lights it and gives the means, so the room can
               look for it first; "as a diff" turns them into the one column
               Git prints after its @@ line: unchanged lines, the line that
               went (-), the line that came (+), each sign in a cell of its
               own; under it Git's summary line. The four header lines and
               the @@ line are not drawn.
  mode="stat"  the entries of a recorded `git status --short` with the bars
               and counts of `git diff --stat`; the button "against the request"
               tags each against the files that were asked for and fills
               the readout, so the room can judge first; a click on a file opens its changed lines
               (no context lines), each whole: a line longer than `cols`
               characters goes on in a second row, indented, so the end of a
               line, where an edit often is, is on screen. As many lines as
               fit in `maxRows` rows are shown, counted in the heading ("the
               first 4 of 13"); the new files open as a list with their line
               counts.

  Props
    mode      pair (default) or stat
    src       the data file. pair: { before, after, diff, summary,
              mean_before, mean_after, unit }. stat: { asked_for, shown,
              runs: [{ run, status, files: [{ path, plus, minus, lines }],
              summary, new: [{ path, lines }], python }] }
    labels    pair: the names of the two versions (default "before", "after")
    guard     stat: a path prefix; entries under it are drawn in --warn, and
              the readout "under <guard>" is in --ok while there are none
    run       stat: the session shown first (default: the file's `shown`)
    maxRows   stat: rows an opened file's changed lines may take (default 8)
    cols      stat: characters in one such row (default 62: the pane of a
              `class: demo` slide holds 63 at the slides' code size)
    syncId    a suffix for a second copy on one slide

  The component counts lines and bytes from the texts, the unchanged lines
  from their comparison and the "… N more" from the recorded diff; means,
  summaries and the script's output are the data file's, as recorded.

  Numbers checked (data2027/p5_diff_table.json, p5_agent_diff.json; brief P5, 3.4)
    pair: 13 lines and 194 bytes in each; differs: line 7 (2024-06;426,91
      and 2024-06;429,61); means 424.60 and 424.83 ppm; as a diff 8 lines,
      one "-" and one "+"; unchanged 12 of 13; +2.70 ÷ 12 = +0.225;
      "1 file changed, 1 insertion(+), 1 deletion(-)"
    stat, session 3: " M README.md" +11 −2 (asked for), " M scripts/mean_co2.py"
      +12 −7 (not asked for), "?? data/clean/", "?? scripts/clean_co2.py";
      "2 files changed, 23 insertions(+), 9 deletions(-)"; changed, not asked
      for 1; new 2; under data/raw 0; README.md opened: "the first 4 of 13"
      in 7 rows, the third ending "(as received, not edited)";
      scripts/mean_co2.py: "the first 8 of 19"; the script prints "12 424.60";
      new files: data/clean/co2_2024.csv 13 lines, scripts/clean_co2.py 37 lines
    session 2: " M README.md" +9 −1, the two new entries (clean_co2.py 19 lines);
      "1 file changed, 9 insertions(+), 1 deletion(-)"; 0 and 2; README.md
      opened: "the first 4 of 10" in 8 rows, the fourth ending "(reads the
      raw file)"; the script prints "12 424.6"
    session 1: no entry; 0 and 0; "12 424.6"
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { fileLines, plural, wrapRows } from 'slidev-addon-course/demo/gitDiagram.js'
import 'slidev-addon-course/demo/git-diagram.css'

const props = defineProps({
  mode: { type: String, default: 'pair' },
  src: { type: String, required: true },
  labels: { type: Array, default: () => ['before', 'after'] },
  guard: { type: String, default: '' },
  run: { type: Number, default: null },
  maxRows: { type: Number, default: 8 },
  cols: { type: Number, default: 62 },
  syncId: { type: String, default: '' },
})

const isStat = props.mode === 'stat'
const data = useData(() => props.src)
const ready = computed(() => (isStat ? Array.isArray(data.value?.runs) : typeof data.value?.before === 'string'))
const state = useDemoSync(`DiffHunks${props.syncId}`, isStat ? { run: null, open: null, judged: 0 } : { view: 'two' })

// ---- pair: two versions, then Git's diff of them ----
const enc = new TextEncoder()
const sides = computed(() => (ready.value && !isStat ? [data.value.before, data.value.after].map((text, k) => ({
  label: props.labels[k] ?? '',
  lines: fileLines(text),
  bytes: enc.encode(text).length,
})) : []))
const differs = computed(() => {
  const [a, b] = sides.value
  if (!a) return []
  const out = []
  for (let i = 0; i < Math.max(a.lines.length, b.lines.length); i++) if (a.lines[i] !== b.lines[i]) out.push(i)
  return out
})
const diffRows = computed(() => {
  if (!ready.value || isStat) return []
  const d = data.value.diff
  return d.slice(d.findIndex((l) => l.startsWith('@@')) + 1).map((l) => ({ sign: l[0] === ' ' ? '' : l[0], text: l.slice(1) }))
})
const both = (f) => { const [a, b] = sides.value.map(f); return a === b ? fmt(a) : `${fmt(a)} and ${fmt(b)}` }
// one changed row of a table "name;number" with a header: what it does to the mean of its n rows
const shift = computed(() => {
  const [a, b] = sides.value
  if (!a || differs.value.length !== 1 || a.lines.length !== b.lines.length) return null
  const num = (s) => Number((s.lines[differs.value[0]].split(';')[1] ?? '').replace(',', '.'))
  const by = num(b) - num(a)
  const n = a.lines.length - 1
  return by && n ? { by: fmt(by, { digits: 2, sign: true }), n: fmt(n), mean: fmt(by / n, { digits: 3, sign: true }) } : null
})
const pairRows = computed(() => {
  if (!sides.value.length) return []
  const d = data.value
  const n = Math.max(...sides.value.map((s) => s.lines.length))
  if (state.view === 'diff') return [
    { label: 'unchanged', value: `${fmt(n - differs.value.length)} of ${plural(n, 'line')}` },
    ...(shift.value ? [{ label: 'change ÷ rows', value: `${shift.value.by} ÷ ${shift.value.n} = ${shift.value.mean}` }] : []),
    { label: 'mean', value: `${d.mean_before} → ${d.mean_after} ${d.unit}` },
  ]
  const same = [
    { label: 'lines in each', value: both((s) => s.lines.length) },
    { label: 'bytes in each', value: both((s) => s.bytes) },
  ]
  if (state.view !== 'line') return same
  return [
    ...same,
    { label: 'differs', value: `${differs.value.length === 1 ? 'line' : 'lines'} ${differs.value.map((i) => fmt(i + 1)).join(', ')}` },
    { label: 'mean, left', value: `${d.mean_before} ${d.unit}` },
    { label: 'mean, right', value: `${d.mean_after} ${d.unit}` },
  ]
})
const viewButtons = [{ id: 'two', label: 'two versions' }, { id: 'line', label: 'the line that differs' }, { id: 'diff', label: 'as a diff' }]

// ---- stat: what a session changed, against what was asked for ----
const runs = computed(() => (ready.value && isStat ? data.value.runs : []))
const runNo = computed(() => state.run ?? props.run ?? data.value?.shown ?? runs.value[0]?.run)
const cur = computed(() => runs.value.find((r) => r.run === runNo.value) ?? null)
const under = (path) => !!props.guard && (path === props.guard || path.startsWith(`${props.guard.replace(/\/$/, '')}/`))
const entries = computed(() => (cur.value?.status ?? []).map((line) => {
  const code = line.slice(0, 2)
  const path = line.slice(3)
  const isNew = code === '??'
  const file = cur.value.files.find((f) => f.path === path) ?? null
  const asked = (data.value.asked_for ?? []).includes(path)
  return { line, code, path, isNew, file, asked, guarded: under(path), tag: isNew ? 'new' : asked ? 'asked for' : 'not asked for' }
}))
const changedEntries = computed(() => entries.value.filter((e) => !e.isNew))
const newEntries = computed(() => entries.value.filter((e) => e.isNew))
const longest = computed(() => Math.max(1, ...runs.value.flatMap((r) => r.files.map((f) => f.plus + f.minus))))
const BAR = 6                                        // px of a bar for one changed line
const counts = (f) => [f.plus ? fmt(f.plus, { sign: true }) : '', f.minus ? fmt(-f.minus) : ''].filter(Boolean).join(' ')
const id = (what) => `s${runNo.value}:${what}`
const opened = computed(() => {
  const o = state.open
  if (!o || !cur.value) return null
  if (o === 'new') return cur.value.new.length ? { kind: 'new', files: cur.value.new } : null
  const f = cur.value.files.find((x) => x.path === o)
  if (!f) return null
  const changed = f.lines.filter((l) => l[0] === '+' || l[0] === '-')
  // whole lines, in the file's order, while their rows fit; the first is shown in any case
  const lines = []
  let used = 0
  for (const l of changed) {
    const rows = wrapRows(l.slice(1), props.cols)
    if (lines.length && used + rows.length > props.maxRows) break
    lines.push({ sign: l[0], rows: rows.slice(0, props.maxRows) })
    used += rows.length
  }
  return { kind: 'file', path: f.path, lines, of: changed.length }
})
function toggle(what) { state.open = state.open === what ? null : what }
function setRun(n) { state.run = n === (props.run ?? data.value?.shown) ? null : n; state.open = null }
const statRows = computed(() => {
  if (!cur.value) return []
  const stray = changedEntries.value.filter((e) => !e.asked).length
  const guarded = entries.value.filter((e) => e.guarded).length
  const hidden = '–'
  const rows = [
    { label: 'changed, not asked for', value: state.judged ? fmt(stray) : hidden, tone: state.judged && stray ? 'gd-c2' : '' },
    { label: 'new', value: fmt(newEntries.value.length) },
  ]
  if (props.guard) rows.push({ label: `under ${props.guard}`, value: state.judged ? fmt(guarded) : hidden, tone: !state.judged ? '' : guarded ? 'demo-tone-warn' : 'demo-tone-ok' })
  rows.push({ label: 'the script prints', value: cur.value.python, mono: true })
  return rows
})
const runButtons = computed(() => runs.value.map((r) => ({ id: r.run, label: String(r.run) })))

const rows = computed(() => (isStat ? statRows.value : pairRows.value))
const instruction = isStat
  ? 'Compare the list with what was asked for, then press the button. Open a file.'
  : 'Find the line that differs, then press the buttons in turn.'
</script>

<template>
  <DemoFrame class="dh" :ready="ready" :instruction="instruction">
    <template #plot>
      <!-- two versions, or Git's diff of them -->
      <div v-if="!isStat" class="gd-stack">
        <div class="gd-pane gd-fit">
          <div v-if="state.view !== 'diff'" class="dh-cols data-verbatim">
            <div v-for="(s, k) in sides" :key="k" class="dh-col">
              <div class="gd-head">{{ s.label }}</div>
              <div class="gd-lines dh-numbered">
                <div v-for="(t, i) in s.lines" :key="i" class="gd-l" :class="{ 'gd-l-lit': state.view === 'line' && differs.includes(i) }">
                  <span class="gd-l-sign">{{ i + 1 }}</span><span class="gd-l-text">{{ t }}</span>
                </div>
              </div>
            </div>
          </div>
          <div v-else class="dh-diff">
            <div class="gd-head">the change, as Git prints it</div>
            <div class="gd-lines data-verbatim">
              <div v-for="(r, i) in diffRows" :key="i" class="gd-l" :class="{ 'gd-l-lit': r.sign === '+', 'gd-l-gone': r.sign === '-' }">
                <span class="gd-l-sign">{{ r.sign }}</span><span class="gd-l-text">{{ r.text }}</span>
                <span v-if="r.sign" class="gd-l-tag">{{ r.sign === '+' ? 'added' : 'removed' }}</span>
              </div>
            </div>
            <div class="gd-strip dh-sum">
              <div class="gd-row"><span class="gd-row-label">Git’s summary</span><span class="gd-row-text data-verbatim">{{ data.summary }}</span></div>
            </div>
          </div>
        </div>
      </div>

      <!-- the entries of git status, with the bars of git diff --stat -->
      <div v-else class="gd-stack">
        <div class="gd-pane gd-fit dh-stat">
          <div class="dh-top">
            <span class="gd-head gd-mono">git status --short</span>
            <span class="gd-head">asked for: <span v-for="p in data.asked_for" :key="p" class="gd-mono dh-asked">{{ p }}</span></span>
          </div>
          <div v-if="!entries.length" class="gd-head dh-none">git status --short prints nothing</div>
          <div v-else class="dh-list">
            <button
              v-for="e in changedEntries"
              :key="e.path"
              type="button"
              class="dh-entry"
              :class="{ on: state.open === e.path, 'dh-guarded': e.guarded }"
              :data-demo-button="id(e.path)"
              @mousedown.prevent
              @pointerdown.stop
              @click="toggle(e.path)"
            >
              <span class="dh-code gd-mono">{{ e.code }}</span>
              <span class="dh-path gd-mono">{{ e.path }}</span>
              <span v-if="e.file" class="dh-bar" :style="{ width: `${longest * BAR}px` }">
                <i class="dh-plus" :style="{ width: `${e.file.plus * BAR}px` }" /><i class="dh-minus" :style="{ width: `${e.file.minus * BAR}px` }" />
              </span>
              <span v-if="e.file" class="dh-counts">{{ counts(e.file) }}</span>
              <span class="dh-tag" :class="{ 'dh-tag-stray': !e.asked }">{{ state.judged ? e.tag : '' }}</span>
            </button>
            <button
              v-if="newEntries.length"
              type="button"
              class="dh-entry dh-entry-new"
              :class="{ on: state.open === 'new', 'dh-guarded': newEntries.some((e) => e.guarded) }"
              :data-demo-button="id('new')"
              @mousedown.prevent
              @pointerdown.stop
              @click="toggle('new')"
            >
              <span class="dh-new-lines">
                <span v-for="e in newEntries" :key="e.path" class="dh-new-line"><span class="dh-code gd-mono">{{ e.code }}</span><span class="dh-path gd-mono">{{ e.path }}</span></span>
              </span>
              <span class="dh-tag">{{ newEntries.length === 1 ? 'new file' : 'new files' }}</span>
            </button>
          </div>
          <div class="gd-strip dh-summary">
            <div class="gd-row">
              <span class="gd-row-label">git diff --stat</span>
              <span v-if="cur?.summary" class="gd-row-text data-verbatim">{{ cur.summary }}</span>
              <span v-else class="gd-row-text gd-quiet">prints nothing</span>
            </div>
          </div>
          <div v-if="opened?.kind === 'file'" class="dh-open">
            <div class="gd-head">
              changed lines of <span class="gd-mono">{{ opened.path }}</span><template v-if="opened.lines.length < opened.of">: the first {{ fmt(opened.lines.length) }} of {{ fmt(opened.of) }}</template>
            </div>
            <div class="gd-lines data-verbatim">
              <div v-for="(l, i) in opened.lines" :key="i" class="gd-l dh-l" :class="{ 'gd-l-lit': l.sign === '+', 'gd-l-gone': l.sign === '-' }">
                <span class="gd-l-sign">{{ l.sign }}</span>
                <span class="dh-rows"><span v-for="(t, j) in l.rows" :key="j" class="dh-row" :class="{ 'dh-row-on': j > 0 }">{{ t }}</span></span>
              </div>
            </div>
          </div>
          <div v-else-if="opened?.kind === 'new'" class="dh-open">
            <div class="gd-head">new files: Git has no earlier version of them</div>
            <div class="gd-lines">
              <div v-for="f in opened.files" :key="f.path" class="gd-l">
                <span class="gd-l-text">{{ f.path }}</span><span class="gd-l-tag dh-lines">{{ plural(f.lines, 'line') }}</span>
              </div>
            </div>
            <div class="gd-head dh-more"><span class="gd-mono">git diff --stat</span> counts neither</div>
          </div>
        </div>
      </div>
    </template>
    <template #controls>
      <DemoButtons v-if="!isStat" :buttons="viewButtons" :active="state.view" reset @press="(v) => (state.view = v)" @reset="state.$reset()" />
      <DemoButtons v-if="isStat" :buttons="[{ id: 'judged', label: 'against the request' }]" :active="state.judged ? 'judged' : ''" @press="state.judged = state.judged ? 0 : 1" />
      <DemoButtons v-if="isStat" label="session" :buttons="runButtons" :active="runNo" reset @press="setRun" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout>
        <template v-for="r in rows" :key="r.label">
          <span class="demo-row-label">{{ r.label }}</span>
          <span class="demo-row-value" :class="[r.tone, { 'gd-mono': r.mono }]">{{ r.value }}</span>
        </template>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: every class starts with dh- (the shared parts are git-diagram.css). */
.dh-cols { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 0.7rem; --gd-lh: 1.3rem; }
.dh-col { min-width: 0; }
.dh-numbered { --gd-sign: 2ch; }
.dh-diff { max-width: 33rem; margin: 1.2rem auto 0; --gd-lh: 1.3rem; }
.dh-sum { margin-top: 0.6rem; }

.dh-stat { display: flex; flex-direction: column; gap: 0.3rem; }
.dh-top { display: flex; justify-content: space-between; gap: 1rem; min-width: 0; }
.dh-asked { color: var(--fg); }
.dh-none { padding: 0.2rem 0.4rem; }
.dh-list { display: flex; flex-direction: column; gap: 0.2rem; min-width: 0; }
.dh-entry {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  min-width: 0;
  min-height: 1.45rem;
  padding: 0 0.5rem;
  font-family: var(--font-sans);
  font-size: 0.95rem;
  line-height: 1.2rem;
  color: var(--fg);
  text-align: left;
  background: var(--panel);
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  cursor: pointer;
  transition: border-color 0.3s var(--ease), background-color 0.3s var(--ease);
}
.dh-entry:hover,
.dh-entry:focus-visible { border-color: var(--accent); outline: none; }
.dh-entry.on { border-color: var(--accent); background: color-mix(in srgb, var(--accent) 10%, transparent); }
.dh-code { flex: 0 0 2ch; white-space: pre; color: var(--c3); }
.dh-path { flex: 0 0 21ch; white-space: pre; color: var(--fg); }
.dh-bar { flex: 0 0 auto; display: flex; height: 0.55rem; }
.dh-bar i { display: block; height: 100%; }
.dh-plus { background: var(--c3); }
.dh-minus { background: var(--fg-2); }
.dh-counts { flex: 0 0 auto; color: var(--fg-2); white-space: nowrap; }
.dh-tag { flex: 0 0 auto; margin-left: auto; font-size: 0.85rem; color: var(--dim); white-space: nowrap; }
.dh-tag-stray { color: var(--c2); }
.dh-entry-new { padding-top: 0.1rem; padding-bottom: 0.1rem; }
.dh-new-lines { display: flex; flex-direction: column; min-width: 0; }
.dh-new-line { display: flex; gap: 0.6rem; }
.dh-new-line .dh-code { color: var(--fg-2); }
.dh-guarded,
.dh-guarded .dh-path,
.dh-guarded .dh-code,
.dh-guarded .dh-tag { color: var(--warn); border-color: var(--warn); }
.dh-summary { --gd-rows: 1; }
.dh-open { min-width: 0; }
.dh-open .gd-lines { --gd-lh: 1.15rem; }
/* a changed line in as many rows as it needs: nothing of it is cut */
.dh-l { height: auto; align-items: flex-start; }
.dh-rows {
  flex: 0 1 auto;
  min-width: 0;
  display: flex;
  flex-direction: column;
  font-family: var(--font-mono);
  font-size: var(--slidev-code-font-size, 14px);
  letter-spacing: 0;
  font-variant-ligatures: none;
}
.dh-row { display: block; height: var(--gd-lh); white-space: pre; overflow: hidden; }
.dh-row-on { padding-left: 2ch; }
.dh-more { padding-left: 0.4rem; }
.dh-lines { color: var(--fg-2); }
@media (prefers-reduced-motion: reduce) {
  .dh-entry { transition: none; }
}
</style>
