<!--
  MergeOrConflict — two people have changed one file on the same commit, one
  has pushed, the other pulls: where the first one edited decides whether Git
  merges the two edits by itself or stops with a conflict. Smiltė's edit is
  fixed (one line); the room chooses where Tomas edits, predicts, then the
  pull is pressed. A replay of recorded pulls, not a sandbox: the data script
  played each case with git in copies of the three repositories; nothing is
  merged here.

    <MergeOrConflict src="p5_merge_cases" class="fig-fill mt-sm" />

  Props
    src     the data file: { file, base, before: [lines], smilte: { commit,
            line, text, after: [lines] }, cases: [{ id, how: edit | insert,
            line, text, commit, tomas_after: [lines], pull: [lines], status,
            conflict, after: [lines], merge_parents: [ids] }] }
    syncId  a suffix for a second copy on one slide

  Drawn, before the pull: the lines of the common commit, numbered as in it,
  with the two edits laid over them: the line Smiltė's commit put there in
  --c1 and the line of Tomas's commit in --c2, each with the name and the
  commit id beside it. A line Tomas added has "+" for a number and the lines
  under it move down a row. Between the two edits a bracket with the number
  of unchanged lines (none is drawn when there are none). An unchanged line
  longer than the column is cut with "…"; an edited line is never cut, it
  goes on in a second row, indented.
  After the pull: the same place holds the file as it is in Smiltė's folder,
  with its own line numbers: both edits in their colours, or the conflict
  block (Git's three marker lines and the two sides) framed in --warn; a
  line of his side that he did not change (Git copies the common line 3
  into the block when he added a line under it) dim, "as in 2bf681e". When
  the file does not fit above the box of printed lines, the unchanged lines
  farthest from an edit give way to a row that counts them ("… 6 more
  lines"); an edited line and a line of the block are always shown. Under it
  what Git printed at the pull, as printed.
  Readout: the place of each edit, the unchanged lines between them, the
  result of the pull (merged with the number of parents of the merge commit,
  or conflict) and the line of `git status --short`.

  The places of the edits and the number of lines between them are counted
  here from the texts (`before` against `smilte.after` and `tomas_after`),
  not read from `line`; the button labels use `how` and `line`.

  Numbers checked (data2027/p5_merge_cases.json; the data script stops unless
  case line-3 gives the story's 983a52e and its recorded conflict)
    common commit 2bf681e, README.md 12 lines; Smiltė 2e9914a, line 3
    line 1 (3be0d86): 1 unchanged line between; "Merge made by the 'ort'
      strategy."; merged, 2 parents (2e9914a, 3be0d86); 12 lines; status
      prints nothing
    line 3 (983a52e): 0 between; "CONFLICT (content): Merge conflict in
      README.md"; 16 lines, the block is lines 3 to 7; "UU README.md"
    new line 4 (8f65ba2): 0 between; the same three printed lines; 17 lines,
      the block is lines 3 to 8, Tomas's side holds line 3 of 2bf681e and
      his new line; "UU README.md"
    line 12 (e238cb4): 8 between; merged, 2 parents (2e9914a, e238cb4); 12 lines
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { plural, wrapRows } from 'slidev-addon-course/demo/gitDiagram.js'
import 'slidev-addon-course/demo/git-diagram.css'

const props = defineProps({
  src: { type: String, required: true },
  syncId: { type: String, default: '' },
})

const NAMES = { hers: 'Smiltė', his: 'Tomas' }
const data = useData(() => props.src)
const ready = computed(() => Array.isArray(data.value?.cases) && Array.isArray(data.value?.before))
const state = useDemoSync(`MergeOrConflict${props.syncId}`, { case: null, pulled: false })
const cur = computed(() => data.value?.cases.find((c) => c.id === state.case) ?? null)
const pulled = computed(() => !!cur.value && state.pulled === true)

// ---- what a commit changed in the common file ----
// The lines of `before` it replaced (from … to, counted from 1; to < from: none,
// its lines were added before line `from`) and the lines it put there.
function edit(before, after) {
  let p = 0
  while (p < before.length && p < after.length && before[p] === after[p]) p++
  let s = 0
  while (s < before.length - p && s < after.length - p && before[before.length - 1 - s] === after[after.length - 1 - s]) s++
  return { from: p + 1, to: before.length - s, lines: after.slice(p, after.length - s) }
}
const hers = computed(() => edit(data.value.before, data.value.smilte.after))
const hisOf = (c) => edit(data.value.before, c.tomas_after)

// The common file with the edits laid over it: a line is { no, text, who }.
function overlay(c) {
  const before = data.value.before
  const edits = [[hers.value, 'hers']]
  if (c) edits.push([hisOf(c), 'his'])
  const out = []
  for (let i = 1; i <= before.length + 1; i++) {
    for (const [e, who] of edits) {
      if (e.from === i) e.lines.forEach((text, j) => out.push({ who, text, no: e.from + j <= e.to ? e.from + j : '+' }))
    }
    if (i <= before.length && !edits.some(([e]) => i >= e.from && i <= e.to)) out.push({ who: null, text: before[i - 1], no: i })
  }
  return out
}
// The unchanged lines between the two edits.
function between(lines) {
  const at = (who) => lines.map((l, i) => (l.who === who ? i : -1)).filter((i) => i >= 0)
  const a = at('hers')
  const b = at('his')
  if (!a.length || !b.length) return null
  const [first, second] = a[0] < b[0] ? [a, b] : [b, a]
  return lines.slice(first[first.length - 1] + 1, second[0]).filter((l) => !l.who).length
}
// The file after the pull, with its own numbers: whose each changed line is, and Git's conflict block.
function pulledLines(c) {
  const lines = c.after
  if (c.conflict) {
    const a = lines.findIndex((l) => l.startsWith('<<<<<<< '))
    const m = lines.findIndex((l, i) => i > a && l === '=======')
    const z = lines.findIndex((l, i) => i > m && l.startsWith('>>>>>>> '))
    // on his side, a line he did not change (the common file's, as Git copies it into the block): drawn dim
    const his = new Set(hisOf(c).lines)
    const common = new Set(data.value.before)
    return lines.map((text, i) => {
      const old = i > m && i < z && common.has(text) && !his.has(text)
      return {
        no: i + 1,
        text,
        who: i > a && i < m ? 'hers' : i > m && i < z && !old ? 'his' : null,
        old,
        mark: i === a || i === m || i === z,
        block: i >= a && i <= z,
      }
    })
  }
  const span = edit(data.value.before, lines)
  const mine = new Set(hers.value.lines)
  const theirs = new Set(hisOf(c).lines)
  const end = span.from + span.lines.length
  return lines.map((text, i) => ({
    no: i + 1,
    text,
    who: i + 1 < span.from || i + 1 >= end ? null : mine.has(text) ? 'hers' : theirs.has(text) ? 'his' : null,
  }))
}

// ---- the picture ----
const CODE = 14                    // px, the slides' code size (git-diagram.css)
const CHAR = 0.612 * CODE          // the advance of a character of the code font (Space Mono); no fallback is wider
const HEAD = 26                    // the heading row
const NUM = 30                     // the right edge of the line numbers
const TX = 40                      // where a line starts
const NOTE = 144                   // the column of names and counts at the right
const STRIP_ROW = 18
const STRIP_PAD = 7
const box = usePlotBox()

const cut = (text, cols) => (text.length > cols ? `${text.slice(0, cols - 1).trimEnd()}…` : text)
// a line in rows: an edited line and a line of the conflict block whole, an unchanged line cut
function rowsOf(l, cols) {
  if (!l.who && !l.mark && !l.old) return [{ ...l, text: cut(l.text, cols), first: true }]
  return wrapRows(l.text, cols).map((text, j) => ({ ...l, text, first: j === 0 }))
}
// The rows of a file that does not fit: the unchanged lines farthest from an edit (the last
// ones first) give way to one row that counts them, until the rest fits.
function folded(lines, groups, fits) {
  const key = lines.map((l, i) => (l.who || l.mark || l.block ? i : -1)).filter((i) => i >= 0)
  const far = (i) => (key.length ? Math.min(...key.map((k) => Math.abs(k - i))) : i)
  const order = lines.map((_, i) => i).filter((i) => !key.includes(i)).sort((a, b) => far(b) - far(a) || b - a)
  const away = new Set()
  const build = () => {
    const rows = []
    let run = null
    groups.forEach((g, i) => {
      if (!away.has(i)) { rows.push(...g); run = null } else if (run) run.n++
      else rows.push(run = { fold: true, n: 1 })
    })
    return rows
  }
  let rows = build()
  for (const i of order) {
    if (rows.length <= fits) break
    away.add(i)
    rows = build()
  }
  return rows
}
const lay = computed(() => {
  const { w, h } = box
  const d = data.value
  const cols = Math.max(16, Math.floor((w - NOTE - TX - 6) / CHAR))
  const count = (lines) => lines.reduce((n, l) => n + rowsOf(l, cols).length, 0)
  const before = Math.max(...[null, ...d.cases].map((c) => count(overlay(c))))
  const merged = Math.max(1, ...d.cases.filter((c) => !c.conflict).map((c) => count(pulledLines(c))))
  const stripH = Math.max(...d.cases.map((c) => c.pull.length)) * STRIP_ROW + 2 * STRIP_PAD
  const room = h - HEAD - stripH - 8                    // above the box of printed lines
  // one row height for every state: every case fits before the pull, a merged file fits whole above the box
  const rowH = Math.max(14, Math.min(19, Math.floor(Math.min((h - HEAD - 2) / before, room / merged))))
  return { cols, rowH, stripH, fits: Math.max(2, Math.floor(room / rowH)) }
})

const pic = computed(() => {
  const { w, h } = box
  if (!ready.value || !w || !h) return null
  const d = data.value
  const c = cur.value
  const { cols, rowH, stripH, fits } = lay.value
  const lines = pulled.value ? pulledLines(c) : overlay(c)
  const groups = lines.map((l) => rowsOf(l, cols))
  const top = (i) => HEAD + i * rowH
  const base = (i) => top(i) + rowH / 2 + 5
  // after the pull the file stands above the box of printed lines
  const rows = (pulled.value ? folded(lines, groups, fits) : groups.flat()).map((r, i) => (r.fold ? { fold: true, y: base(i), words: `… ${plural(r.n, 'more line')}` } : {
    ...r,
    x: r.first ? TX : TX + 2 * CHAR,
    y: base(i),
    tone: r.mark ? 'gd-twarn gd-strong' : r.who === 'hers' ? 'gd-tc1' : r.who === 'his' ? 'gd-tc2' : 'gd-t2',
    numTone: r.who === 'hers' ? 'gd-tc1 gd-strong' : r.who === 'his' ? 'gd-tc2 gd-strong' : r.mark ? 'gd-twarn' : 'gd-tdim',
  }))
  const right = w - NOTE
  // the rows of one edit, tinted, with whose it is
  const bands = []
  rows.forEach((r, i) => {
    if (!r.who) return
    const last = bands[bands.length - 1]
    if (last && last.who === r.who && last.to === i) last.to = i + 1
    else bands.push({ who: r.who, from: i, to: i + 1 })
  })
  for (const b of bands) {
    Object.assign(b, { y: top(b.from) + 1, h: (b.to - b.from) * rowH - 2, text: base(b.from), id: b.who === 'hers' ? d.smilte.commit : c.commit })
  }
  // a line of his side that he did not change: as in the common commit
  const olds = rows.filter((r) => r.old && r.first).map((r) => ({ y: r.y, words: `as in ${d.base}` }))
  // the conflict block, marker line to marker line
  const inBlock = rows.map((r, i) => (r.block ? i : -1)).filter((i) => i >= 0)
  const block = inBlock.length ? { y: top(inBlock[0]), h: (inBlock.length) * rowH, text: base(inBlock[0]) } : null
  // before the pull: the unchanged lines between the two edits
  let gap = null
  const n = pulled.value ? null : between(lines)
  if (n && bands.length === 2) {
    const y1 = top(bands[0].to) + 3
    const y2 = top(bands[1].from) - 3
    const x = right + 9
    gap = { x, mid: (y1 + y2) / 2 + 5, d: `M${x - 5} ${y1}H${x}V${y2}H${x - 5}`, words: plural(n, 'unchanged line') }
  }
  // what Git printed at the pull
  const sy = h - stripH - 1
  const printed = pulled.value ? c.pull.map((t, i) => ({
    text: cut(t, Math.floor((w - 20) / CHAR)),
    y: sy + STRIP_PAD + i * STRIP_ROW + 13,
    warn: c.conflict && /^CONFLICT\b/.test(t),
  })) : null
  const fileEnd = TX + d.file.length * CHAR + 10
  return {
    rows, bands, block, gap, olds, printed, right, fileEnd,
    strip: { y: sy, h: stripH, w: w - 1, label: (c?.pull[0]?.length ?? 0) * CHAR + 150 < w },
  }
})

// ---- the controls ----
const where = (c) => `${c.how === 'insert' ? 'new line' : 'line'} ${fmt(c.line)}`
const caseButtons = computed(() => (data.value?.cases ?? []).map((c) => ({ id: c.id, label: where(c) })))
// the id of "pull" names the case, so that check-demos presses it once for each
const pullId = computed(() => (cur.value ? `pull:${cur.value.id}` : 'pull'))
const pullButtons = computed(() => [{ id: pullId.value, label: 'pull', disabled: !cur.value }])
function choose(id) {
  if (state.case === id && !state.pulled) return
  state.case = id
  state.pulled = false
}
function pull() { if (cur.value) state.pulled = true }

// ---- the readout ----
const rows = computed(() => {
  if (!ready.value) return []
  const c = cur.value
  const h = hers.value
  const n = c ? between(overlay(c)) : null
  const done = pulled.value
  return [
    { label: `${NAMES.hers}’s edit`, value: `line ${fmt(h.from)}`, cls: 'gd-c1' },
    { label: `${NAMES.his}’s edit`, value: c ? where(c) : '–', cls: c ? 'gd-c2' : '' },
    { label: 'unchanged lines between', value: n == null ? '–' : fmt(n) },
    { label: 'after the pull', value: !done ? '–' : c.conflict ? 'conflict' : `merged, ${plural(c.merge_parents.length, 'parent')}`, cls: done && c.conflict ? 'demo-tone-warn' : '' },
    done && c.status
      ? { label: 'git status --short', value: c.status, cls: 'gd-mono data-verbatim' }
      : { label: 'git status --short', value: done ? 'prints nothing' : '–', cls: done ? 'demo-tone-dim' : '' },
  ]
})
</script>

<template>
  <DemoFrame class="mc" :ready="ready" instruction="Choose where Tomas edits, predict, then pull.">
    <template #plot>
      <DemoPlot :box="box" plain :label="`${data.file}: the edits of ${NAMES.hers} and ${NAMES.his}, and the file after the pull`">
        <g v-if="pic" class="gd">
          <!-- which file, in which state -->
          <text class="gd-code gd-strong" :x="TX" y="16">{{ data.file }}</text>
          <text v-if="pulled" class="gd-tdim" :x="pic.fileEnd" y="16">in {{ NAMES.hers }}’s folder after the pull: {{ plural(cur.after.length, 'line') }}</text>
          <text v-else class="gd-tdim" :x="pic.fileEnd" y="16">the {{ fmt(data.before.length) }} lines of <tspan class="mc-id">{{ data.base }}</tspan> and {{ cur ? 'both edits' : `${NAMES.hers}’s edit` }}</text>
          <!-- the conflict block -->
          <template v-if="pic.block">
            <rect class="mc-block" x="0.75" :y="pic.block.y" :width="pic.right - 1.5" :height="pic.block.h" rx="3" />
            <text class="gd-twarn gd-strong" :x="pic.right + 12" :y="pic.block.text">conflict</text>
          </template>
          <!-- the lines of each edit, with whose they are -->
          <template v-for="b in pic.bands" :key="`${b.who}${b.from}`">
            <rect :class="`mc-band mc-band-${b.who}`" x="3" :y="b.y" :width="pic.right - 6" :height="b.h" rx="2" />
            <rect :class="`mc-bar-${b.who}`" x="3" :y="b.y" width="3.5" :height="b.h" />
            <text class="gd-strong" :class="b.who === 'hers' ? 'gd-tc1' : 'gd-tc2'" :x="pic.right + 12" :y="b.text">{{ NAMES[b.who] }} <tspan class="mc-id">{{ b.id }}</tspan></text>
          </template>
          <text v-for="(o, i) in pic.olds" :key="`o${i}`" class="gd-tdim" :x="pic.right + 12" :y="o.y">{{ o.words }}</text>
          <!-- the lines -->
          <template v-for="(r, i) in pic.rows" :key="i">
            <text v-if="r.fold" class="gd-tdim" :x="TX" :y="r.y">{{ r.words }}</text>
            <template v-else>
              <text v-if="r.first" class="gd-code" :class="r.numTone" :x="NUM" :y="r.y" text-anchor="end">{{ r.no }}</text>
              <text v-if="r.text" class="gd-code mc-pre data-verbatim" :class="r.tone" :x="r.x" :y="r.y">{{ r.text }}</text>
            </template>
          </template>
          <!-- the unchanged lines between the two edits -->
          <template v-if="pic.gap">
            <path class="mc-gap" :d="pic.gap.d" />
            <text class="gd-t2" :x="pic.gap.x + 7" :y="pic.gap.mid">{{ pic.gap.words }}</text>
          </template>
          <!-- what Git printed at the pull -->
          <template v-if="pic.printed">
            <rect class="mc-strip" x="0.5" :y="pic.strip.y" :width="pic.strip.w" :height="pic.strip.h" rx="6" />
            <text v-if="pic.strip.label" class="gd-tdim" :x="pic.strip.w - 9" :y="pic.printed[0].y" text-anchor="end">{{ NAMES.hers }}: git pull</text>
            <text v-for="(p, i) in pic.printed" :key="`p${i}`" class="gd-code mc-pre data-verbatim" :class="{ 'gd-twarn': p.warn }" x="10" :y="p.y">{{ p.text }}</text>
          </template>
        </g>
      </DemoPlot>
    </template>
    <template #controls>
      <!-- "pull" comes first here and last on screen (mc-last): check-demos presses the buttons in this order, so each case is pulled -->
      <DemoButtons class="mc-last" :buttons="pullButtons" :active="pulled ? pullId : null" reset @press="pull" @reset="state.$reset()" />
      <DemoButtons :label="`${NAMES.his} edits`" :buttons="caseButtons" :active="state.case" @press="choose" />
    </template>
    <template #readout>
      <DemoReadout>
        <div v-for="r in rows" :key="r.label" class="mc-row">
          <span class="demo-row-label">{{ r.label }}</span>
          <span class="demo-row-value" :class="r.cls">{{ r.value }}</span>
        </div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: every class starts with mc- (the shared parts are git-diagram.css). */
.mc-last { order: 1; }
/* a row of the readout with its own widths: a long label beside a short value, and the other way round */
.mc-row { display: flex; align-items: baseline; justify-content: space-between; gap: 0.8rem; min-width: 0; }
.gd text.mc-pre { white-space: pre; }
.gd tspan.mc-id { font-family: var(--font-mono); font-size: var(--slidev-code-font-size, 14px); }
.mc-band-hers { fill: color-mix(in srgb, var(--c1) 16%, transparent); }
.mc-band-his { fill: color-mix(in srgb, var(--c2) 16%, transparent); }
.mc-bar-hers { fill: var(--c1); }
.mc-bar-his { fill: var(--c2); }
.mc-block { fill: color-mix(in srgb, var(--warn) 7%, transparent); stroke: var(--warn); stroke-width: 1.5; }
.mc-gap { fill: none; stroke: var(--fg-2); stroke-width: 1.5; stroke-linecap: round; stroke-linejoin: round; }
.mc-strip { fill: var(--slidev-code-background, rgba(255, 255, 255, 0.025)); stroke: var(--hair); stroke-width: 1; }
</style>
