<!--
  ShellLine — one typed line and the six steps the shell takes with it, as a
  ladder of six rows shown one at a time: the line, its words, the words after
  `~` and `*` are replaced and the quotes taken off, the program the first
  word names, what is printed, and the exit status.

    <ShellLine src="p3_shell" class="fig-fill mt-sm" />

  Props
    src     the data file (p3_shell.json): shell, prompt, lines [{ typed,
            words, expanded, program { kind, path }, out, err, status }];
            words are the typed words with their quotes, expanded[i] the
            words that typed word i became, program.kind "file" (with its
            path), "builtin" or "none", out and err the lines printed on
            standard output and on standard error
    line    the line chosen at the opening, by its place in `lines` (0)
    step    the last step shown at the opening (1)
    syncId  a suffix for a second copy on one demo slide

  Every word, path, message and number drawn is the data's; the component
  only counts them and compares a typed word with what it became: the same
  (drawn plain), the same without its quotes (the quotes lit in row 2), or
  replaced (in the accent, row 2 and row 3 joined by lines in the accent).
  "arguments" are the words after the first, counted after step 3. The rows
  not yet shown keep their place, and the readout fills in step by step, so
  the room can say each result first; choosing a line goes back to step 1.
  Row 5 is as high as the lines printed (1 to 3), so the rows stand a little
  closer for a line that prints more. The data keeps standard output and
  standard error apart, not their order on the screen: the lines of standard
  error are drawn first (as the terminal shows them for the one line that
  has both, `wc -l nasa log.txt`). Typed and printed text is in monospace
  and of class `data-verbatim`; a row too long for the big size (15.625 px)
  is set in the small one (13.75 px), and cut with "…" only if it still does
  not fit (no line of the data is cut at the slide's size).

  Numbers checked (p3_shell.json; slide 10 of week 3, every line at step 6):
    wc -l data/raw/jul95.log      3 words, "nothing here", 2 arguments, /usr/bin/wc,
                                  output "1891714 data/raw/jul95.log", $? 0
    echo data/raw/*               2 words, "1 word became 2", 2 arguments, built into
                                  the shell, "data/raw/jul95.log data/raw/jul95.log.gz", 0
    echo 'data/raw/*'             2 words, "quotes taken off", 1 argument, "data/raw/*", 0
    wc -l nasa log.txt            4 words, 3 arguments, /usr/bin/wc, 2 lines of
                                  standard error and "0 total", $? 1
    wc -l "nasa log.txt"          3 words, 2 arguments, 1 line of standard error, $? 1
    hed -n 1 data/raw/jul95.log   4 words, 3 arguments, not found,
                                  "bash: hed: command not found", $? 127
    echo ~                        2 words, "1 word replaced": /c/Users/you, 1 argument, 0
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from './demo/DemoFrame.vue'
import DemoPlot from './demo/DemoPlot.vue'
import DemoButtons from './demo/DemoButtons.vue'
import DemoReadout from './demo/DemoReadout.vue'
import { useData } from './demo/useData.js'
import { useDemoSync } from './demo/useDemoSync.js'
import { usePlotBox } from './demo/useAxis.js'
import { fmt } from './demo/fmt.js'
import { monoWidth, cutEnd } from './monoText.js'

const props = defineProps({
  src: { type: String, required: true },
  line: { type: Number, default: 0 },
  step: { type: Number, default: 1 },
  syncId: { type: String, default: '' },
})

const STEPS = 6
const data = useData(() => props.src)
const lines = computed(() => data.value?.lines ?? [])
const ready = computed(() => lines.value.length > 0)
const state = useDemoSync(`ShellLine${props.syncId}`, {
  line: props.line,
  step: Math.min(STEPS, Math.max(1, props.step)),
})
const at = computed(() => (lines.value[state.line] ? state.line : 0))
const cur = computed(() => lines.value[at.value] ?? null)
const step = computed(() => Math.min(STEPS, Math.max(1, state.step)))

function choose(i, e) {
  if (e?.detail) e.currentTarget.blur()               // a press with the pointer does not keep the keyboard
  state.line = i
  state.step = 1
}
function go(id) { state.step = id === 'all' ? STEPS : Math.min(STEPS, step.value + 1) }
const stepButtons = computed(() => [
  { id: 'next', label: 'next step', disabled: step.value >= STEPS },
  { id: 'all', label: 'all steps', disabled: step.value >= STEPS },
])

// ---- what the shell did with the line ------------------------------------------------------------
const QUOTES = ["'", '"']
// a typed word and the words it became: the same, the same without its quotes, or replaced
function kindOf(word, group) {
  if (group.length === 1 && group[0] === word) return 'same'
  if (group.length === 1 && word.length > 1 && QUOTES.includes(word[0]) && word.endsWith(word[0]) && group[0] === word.slice(1, -1)) return 'unquoted'
  return 'replaced'
}
const count = (n, one, many) => `${fmt(n)} ${n === 1 ? one : many}`
const told = computed(() => {
  const c = cur.value
  if (!c) return null
  const kinds = c.words.map((w, i) => kindOf(w, c.expanded[i] ?? []))
  const flat = c.expanded.flatMap((g, i) => g.map((t) => ({ t, from: i, kind: kinds[i] })))
  const from = kinds.filter((k) => k === 'replaced').length
  const to = flat.filter((w) => w.kind === 'replaced').length
  let replaced = 'nothing here'
  if (from) replaced = to === from ? `${count(from, 'word', 'words')} replaced` : `${count(from, 'word', 'words')} became ${fmt(to)}`
  else if (kinds.includes('unquoted')) replaced = 'quotes taken off'
  const args = flat.length - 1
  const kind = c.program?.kind ?? 'none'
  return {
    kinds,
    flat,
    args,
    kind,
    words: count(c.words.length, 'word', 'words'),
    replaced,
    changed: from > 0 || kinds.includes('unquoted'),
    found: kind === 'file' ? 'a program file' : kind === 'builtin' ? 'no program file' : 'no such program',
    where: kind === 'file' ? c.program.path : kind === 'builtin' ? 'built into the shell' : 'not found',
    starts: kind === 'file'
      ? `with ${count(args, 'argument', 'arguments')}; it prints`
      : kind === 'builtin'
        ? `the shell does it itself, with ${count(args, 'argument', 'arguments')}; it prints`
        : 'nothing to start; the shell prints its own message',
    printed: [...c.err.map((t) => ({ t, err: true })), ...c.out.map((t) => ({ t, err: false }))],
    ok: c.status === 0,
    status: fmt(c.status),
    means: c.status === 0 ? `${fmt(0)} means success` : `not ${fmt(0)}: a failure`,
  }
})

// ---- the drawing ---------------------------------------------------------------------------------
const box = usePlotBox()
const BIG = 15.625                                     // --fig-axis-label
const SMALL = 13.75                                    // --fig-tick-label
const CWB = monoWidth(BIG)
const PAD = 6                                          // inside a word's box, left and right
const GAP = 9                                          // between two boxes: the space typed
const BOX_H = 26
const LINE_H = 20                                      // a printed line of row 5
const HEAD = 22                                        // the first line of row 5
const STRIP = 30                                       // the terminal's line at the top
const RAIL = 12                                        // the numbers of the steps
const NAME_X = 29
const LABELS = 156                                     // the column of the steps' names

const NAMES = [
  [{ t: 'waits for Enter' }],
  [{ t: 'splits into words' }],
  [{ t: 'replaces ' }, { t: '~', typed: true }, { t: ' and ' }, { t: '*', typed: true }],
  [{ t: 'finds the program' }],
  [{ t: 'starts it' }],
  [{ t: 'keeps the status' }],
]

// boxes in a row from x0: the big size if they fit the room, else the small one; the longest
// text is cut with "…" if they still do not fit
function fit(texts, x0, room) {
  const n = texts.length
  const chars = texts.reduce((t, s) => t + s.length, 0)
  const frame = n * 2 * PAD + Math.max(0, n - 1) * GAP
  const big = chars * CWB + frame <= room
  const cw = big ? CWB : monoWidth(SMALL)
  const over = chars - Math.floor((room - frame) / cw)
  const longest = texts.reduce((k, s, i) => (s.length > texts[k].length ? i : k), 0)
  let x = x0
  const items = texts.map((t, i) => {
    const parts = over > 0 && i === longest ? cutEnd(t, Math.max(2, t.length - over)) : [{ t }]
    const len = parts.reduce((s, q) => s + q.t.length, 0)
    const w = len * cw + 2 * PAD
    const item = { t, parts, len, x, w, mid: x + w / 2, tw: len * cw }
    x += w + GAP
    return item
  })
  return { big, cw, items, end: x - GAP }
}
// a quoted word in pieces, so its quotes can be lit
const quoted = (t) => [{ t: t[0], quote: true }, { t: t.slice(1, -1) }, { t: t.slice(-1), quote: true }]

const lay = computed(() => {
  const c = cur.value
  const d = told.value
  if (!c || !d || !box.w || !box.h) return null
  const W = box.w
  const x0 = LABELS
  const room = W - x0 - 3
  const h5 = HEAD + Math.max(1, d.printed.length) * LINE_H + 10     // row 5 is as high as its lines
  const top = STRIP + 9
  const P = Math.max(36, Math.min(62, (box.h - top - h5 - 3) / 5))
  const under = Math.min(18, P / 2 - 8.5)                           // a row's result, under its name
  const tops = [top, top + P, top + 2 * P, top + 3 * P, top + 4 * P, top + 4 * P + h5]
  const rows = tops.map((y, i) => {
    const k = i + 1
    const h = k === 5 ? h5 : P
    const yc = k === 5 ? y + HEAD / 2 + 3 : y + P / 2
    return { k, y, h, yc, name: NAMES[i], shown: k <= step.value, now: k === step.value }
  })
  const [r1, r2, r3, r4, r5, r6] = rows

  // 1: the whole line, one text, and the key that ends it
  const whole = fit([c.typed], x0, room - 66)
  r1.boxes = whole
  r1.key = { x: whole.end + 12, w: 52 }

  // 2: the typed words; 3: the words they became
  r2.sum = d.words
  r2.boxes = fit(c.words, x0, room)
  r2.boxes.items.forEach((b, i) => {
    b.kind = d.kinds[i]
    if (b.kind === 'unquoted' && b.parts.length === 1) b.parts = quoted(b.t)
  })
  r3.sum = d.replaced
  r3.tone = d.changed ? 'sl-accent' : ''
  r3.boxes = fit(d.flat.map((w) => w.t), x0, room)
  r3.boxes.items.forEach((b, i) => { b.kind = d.flat[i].kind; b.from = d.flat[i].from })
  const y23 = [r2.yc + BOX_H / 2, r3.yc - BOX_H / 2]
  const joins = r3.boxes.items.map((b, i) => {
    const a = r2.boxes.items[b.from]
    const ym = (y23[0] + y23[1]) / 2
    return { key: i, on: b.kind === 'replaced', d: `M${a.mid} ${y23[0]}C${a.mid} ${ym} ${b.mid} ${ym} ${b.mid} ${y23[1]}` }
  })

  // 4: the first word, and the program it names
  r4.sum = d.found
  r4.tone = d.kind === 'none' ? 'sl-warn' : ''
  const first = fit([d.flat[0]?.t ?? ''], x0, room)
  const ax = first.end + 8
  r4.boxes = first
  r4.arrow = { x1: ax, x2: ax + 30 }
  r4.where = d.kind === 'file' ? fit([d.where], ax + 40, room - (ax + 40 - x0)) : null
  r4.words = d.kind === 'file' ? '' : d.where
  r4.wx = ax + 40
  r4.drop = { x: first.items[0].mid, y1: r3.yc + BOX_H / 2, y2: r4.yc - BOX_H / 2 }

  // 5: what is printed, standard error and standard output told apart
  const longest = Math.max(1, ...d.printed.map((l) => l.t.length))
  const big5 = longest * CWB + 2 * PAD <= room
  const cw5 = big5 ? CWB : monoWidth(SMALL)
  const cap5 = Math.max(8, Math.floor((room - 2 * PAD) / cw5))
  r5.big = big5
  r5.lines = d.printed.map((l, i) => {
    const parts = cutEnd(l.t, cap5)
    const len = parts.reduce((s, q) => s + q.t.length, 0)
    return { ...l, parts, tw: len * cw5, y: r5.y + HEAD + 7 + (i + 0.5) * LINE_H }
  })
  r5.panel = { y: r5.y + HEAD + 4, h: d.printed.length * LINE_H + 6 }

  // 6: the exit status, and the prompt again
  const name = fit(['$?'], x0, room)
  const vx = name.end + 12
  const px = vx + Math.max(3, d.status.length) * CWB + 34
  r6.sum = d.means
  r6.tone = d.ok ? 'sl-ok' : 'sl-warn'
  r6.boxes = name
  r6.value = vx
  r6.prompt = px

  return { W, x0, room, under, rows, r1, r2, r3, r4, r5, r6, joins, rail: { y1: r1.yc, y2: r6.yc, now: rows[step.value - 1].yc } }
})

const readout = computed(() => {
  const d = told.value
  const s = step.value
  if (!d) return []
  const wait = { value: '–', tone: 'dim' }
  return [
    { label: 'words typed', ...(s >= 2 ? { value: fmt(cur.value.words.length) } : wait) },
    { label: 'arguments', note: 'the words after the first', ...(s >= 3 ? { value: fmt(d.args), tone: 'accent' } : wait) },
  ]
})
const label = computed(() => (cur.value ? `The six steps of the shell on the line ${cur.value.typed}; step ${step.value} of ${STEPS} shown` : 'The six steps of the shell'))
</script>

<template>
  <DemoFrame class="sl" :ready="ready" side="16.5rem" instruction="Pick a line, then step: what reaches the program?">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <g v-if="lay" class="sl-plot">
          <!-- the terminal's line -->
          <rect class="sl-strip" x="1" y="1" :width="lay.W - 2" :height="STRIP" rx="4" />
          <g class="data-verbatim">
            <text class="sl-mono sl-big sl-dim" x="11" :y="1 + STRIP / 2" :textLength="CWB" dominant-baseline="central">$</text>
            <text class="sl-mono sl-big" :x="11 + 2 * CWB" :y="1 + STRIP / 2" :textLength="cur.typed.length * CWB" dominant-baseline="central">{{ cur.typed }}</text>
          </g>
          <text class="sl-sans sl-dim" :x="lay.W - 11" :y="1 + STRIP / 2" text-anchor="end" dominant-baseline="central">{{ data.shell }}, in <tspan class="sl-mono data-verbatim">{{ data.prompt }}</tspan></text>

          <!-- the ladder: a number and a name for each step -->
          <line class="sl-rail" :x1="RAIL" :x2="RAIL" :y1="lay.rail.y1" :y2="lay.rail.y2" />
          <line class="sl-rail sl-rail-on" :x1="RAIL" :x2="RAIL" :y1="lay.rail.y1" :y2="lay.rail.now" />
          <g v-for="r in lay.rows" :key="r.k" class="sl-step" :class="{ 'sl-now': r.now, 'sl-later': !r.shown }">
            <rect v-if="r.now" class="sl-band" x="0" :y="r.y + 1" :width="lay.W" :height="r.h - 2" rx="4" />
            <circle class="sl-badge" :cx="RAIL" :cy="r.yc" r="10" />
            <text class="sl-sans sl-num" :x="RAIL" :y="r.yc" text-anchor="middle" dominant-baseline="central">{{ fmt(r.k) }}</text>
            <text class="sl-sans sl-name" :x="NAME_X" :y="r.yc" dominant-baseline="central"><tspan v-for="(q, j) in r.name" :key="j" :class="q.typed ? 'sl-mono data-verbatim' : null">{{ q.t }}</tspan></text>
            <text v-if="r.shown && r.sum" class="sl-sans sl-sum" :class="r.tone" :x="NAME_X" :y="r.yc + lay.under" dominant-baseline="central">{{ r.sum }}</text>
          </g>

          <!-- 1: the line, whole -->
          <g class="sl-row data-verbatim">
            <g v-for="b in lay.r1.boxes.items" :key="b.x">
              <rect class="sl-box" :x="b.x" :y="lay.r1.yc - BOX_H / 2" :width="b.w" :height="BOX_H" rx="4" />
              <text class="sl-mono" :class="lay.r1.boxes.big ? 'sl-big' : 'sl-small'" :x="b.x + PAD" :y="lay.r1.yc" :textLength="b.tw" dominant-baseline="central"><tspan v-for="(q, j) in b.parts" :key="j" :class="{ 'sl-dots': q.cut }">{{ q.t }}</tspan></text>
            </g>
          </g>
          <g class="sl-row">
            <rect class="sl-key" :x="lay.r1.key.x" :y="lay.r1.yc - 11" :width="lay.r1.key.w" height="22" rx="5" />
            <text class="sl-sans sl-key-name" :x="lay.r1.key.x + lay.r1.key.w / 2" :y="lay.r1.yc" text-anchor="middle" dominant-baseline="central">Enter</text>
          </g>

          <!-- 2: the words typed -->
          <g v-if="step >= 2" class="sl-row sl-in data-verbatim">
            <g v-for="(b, i) in lay.r2.boxes.items" :key="i" :class="{ 'sl-source': step >= 3 && b.kind === 'replaced', 'sl-quoted': step >= 3 && b.kind === 'unquoted' }">
              <rect class="sl-box" :x="b.x" :y="lay.r2.yc - BOX_H / 2" :width="b.w" :height="BOX_H" rx="4" />
              <text class="sl-mono" :class="lay.r2.boxes.big ? 'sl-big' : 'sl-small'" :x="b.x + PAD" :y="lay.r2.yc" :textLength="b.tw" dominant-baseline="central"><tspan v-for="(q, j) in b.parts" :key="j" :class="{ 'sl-dots': q.cut, 'sl-quote': q.quote }">{{ q.t }}</tspan></text>
            </g>
          </g>

          <!-- 3: the words they became -->
          <g v-if="step >= 3" class="sl-row sl-in">
            <path v-for="j in lay.joins" :key="j.key" class="sl-join" :class="{ 'sl-join-on': j.on }" :d="j.d" />
            <g class="data-verbatim">
              <g v-for="(b, i) in lay.r3.boxes.items" :key="i" :class="{ 'sl-new': b.kind === 'replaced' }">
                <rect class="sl-box" :x="b.x" :y="lay.r3.yc - BOX_H / 2" :width="b.w" :height="BOX_H" rx="4" />
                <text class="sl-mono" :class="lay.r3.boxes.big ? 'sl-big' : 'sl-small'" :x="b.x + PAD" :y="lay.r3.yc" :textLength="b.tw" dominant-baseline="central"><tspan v-for="(q, j) in b.parts" :key="j" :class="{ 'sl-dots': q.cut }">{{ q.t }}</tspan></text>
              </g>
            </g>
          </g>

          <!-- 4: the program the first word names -->
          <g v-if="step >= 4" class="sl-row sl-in">
            <line class="sl-join" :x1="lay.r4.drop.x" :x2="lay.r4.drop.x" :y1="lay.r4.drop.y1" :y2="lay.r4.drop.y2" />
            <g class="data-verbatim">
              <g v-for="b in lay.r4.boxes.items" :key="b.x">
                <rect class="sl-box" :x="b.x" :y="lay.r4.yc - BOX_H / 2" :width="b.w" :height="BOX_H" rx="4" />
                <text class="sl-mono sl-big" :x="b.x + PAD" :y="lay.r4.yc" :textLength="b.tw" dominant-baseline="central">{{ b.t }}</text>
              </g>
            </g>
            <line class="sl-arrow" :x1="lay.r4.arrow.x1" :x2="lay.r4.arrow.x2 - 5" :y1="lay.r4.yc" :y2="lay.r4.yc" />
            <path class="sl-arrow-head" :d="`M${lay.r4.arrow.x2} ${lay.r4.yc}l-8 -4.5v9z`" />
            <g v-if="lay.r4.where" class="sl-file data-verbatim">
              <g v-for="b in lay.r4.where.items" :key="b.x">
                <rect class="sl-box" :x="b.x" :y="lay.r4.yc - BOX_H / 2" :width="b.w" :height="BOX_H" rx="4" />
                <text class="sl-mono" :class="lay.r4.where.big ? 'sl-big' : 'sl-small'" :x="b.x + PAD" :y="lay.r4.yc" :textLength="b.tw" dominant-baseline="central"><tspan v-for="(q, j) in b.parts" :key="j" :class="{ 'sl-dots': q.cut }">{{ q.t }}</tspan></text>
              </g>
            </g>
            <text v-else class="sl-sans sl-words" :class="{ 'sl-warn': told.kind === 'none' }" :x="lay.r4.wx" :y="lay.r4.yc" dominant-baseline="central">{{ lay.r4.words }}</text>
          </g>

          <!-- 5: what is printed -->
          <g v-if="step >= 5" class="sl-row sl-in">
            <text class="sl-sans sl-head" :x="lay.x0" :y="lay.r5.yc" dominant-baseline="central">{{ told.starts }}</text>
            <rect class="sl-panel" :x="lay.x0" :y="lay.r5.panel.y" :width="lay.room" :height="lay.r5.panel.h" rx="4" />
            <template v-for="(l, i) in lay.r5.lines" :key="i">
              <text class="sl-sans sl-tag" :class="{ 'sl-warn': l.err }" :x="lay.x0 - 9" :y="l.y" text-anchor="end" dominant-baseline="central">{{ l.err ? 'error' : 'output' }}</text>
              <g class="data-verbatim">
                <text class="sl-mono" :class="[lay.r5.big ? 'sl-big' : 'sl-small', { 'sl-warn': l.err }]" :x="lay.x0 + PAD" :y="l.y" :textLength="l.tw" dominant-baseline="central"><tspan v-for="(q, j) in l.parts" :key="j" :class="{ 'sl-dots': q.cut }">{{ q.t }}</tspan></text>
              </g>
            </template>
          </g>

          <!-- 6: the exit status, and the prompt again -->
          <g v-if="step >= 6" class="sl-row sl-in">
            <g class="data-verbatim">
              <g v-for="b in lay.r6.boxes.items" :key="b.x">
                <rect class="sl-box" :x="b.x" :y="lay.r6.yc - BOX_H / 2" :width="b.w" :height="BOX_H" rx="4" />
                <text class="sl-mono sl-big" :x="b.x + PAD" :y="lay.r6.yc" :textLength="b.tw" dominant-baseline="central">{{ b.t }}</text>
              </g>
            </g>
            <text class="sl-mono sl-big" :class="told.ok ? 'sl-ok' : 'sl-warn'" :x="lay.r6.value" :y="lay.r6.yc" dominant-baseline="central">{{ told.status }}</text>
            <g class="data-verbatim">
              <text class="sl-mono sl-big sl-dim" :x="lay.r6.prompt" :y="lay.r6.yc" :textLength="CWB" dominant-baseline="central">$</text>
            </g>
            <rect class="sl-cursor" :x="lay.r6.prompt + 2 * CWB" :y="lay.r6.yc - 9" :width="CWB" height="18" />
            <text class="sl-sans sl-dim" :x="lay.r6.prompt + 3 * CWB + 10" :y="lay.r6.yc" dominant-baseline="central">the prompt again</text>
          </g>
        </g>
      </DemoPlot>
    </template>

    <template #controls>
      <!-- the kit's button, written out: a label of DemoButtons reads "~" and "*" as its symbol markup -->
      <div class="demo-buttons sl-lines" role="group" aria-label="the line typed">
        <button
          v-for="(l, i) in lines"
          :key="i"
          type="button"
          class="demo-btn data-verbatim"
          :class="{ on: i === at }"
          :data-demo-button="`line-${i + 1}`"
          @mousedown.prevent
          @pointerdown.stop
          @click="choose(i, $event)"
        >{{ l.typed }}</button>
      </div>
      <DemoButtons :buttons="stepButtons" reset @press="go" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout">
        <span class="demo-row-label">the program</span>
        <span v-if="step < 4" class="demo-row-value demo-tone-dim">–</span>
        <span v-else-if="told.kind === 'file'" class="demo-row-value sl-typed data-verbatim">{{ told.where }}</span>
        <span v-else class="demo-row-value" :class="{ 'demo-tone-warn': told.kind === 'none' }">{{ told.where }}</span>
        <span class="demo-row-label"><code class="data-verbatim">$?</code></span>
        <span v-if="step < 6" class="demo-row-value demo-tone-dim">–</span>
        <span v-else class="demo-row-value" :class="told.ok ? 'demo-tone-ok' : 'demo-tone-warn'">{{ told.status }}</span>
        <div class="demo-row-note">the exit status of the line</div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.sl-plot text { letter-spacing: 0; }
.sl-mono { font-family: var(--font-mono); white-space: pre; fill: var(--fg); }
.sl-big { font-size: var(--fig-axis-label); }
.sl-small { font-size: var(--fig-tick-label); }
.sl-sans { font-family: var(--font-sans); font-size: var(--fig-tick-label); fill: var(--fg-2); white-space: pre; }
.sl-sans .sl-mono { fill: inherit; }
.sl-dim { fill: var(--dim); }
.sl-accent { fill: var(--demo-c1); }
.sl-warn { fill: var(--warn); }
.sl-ok { fill: var(--ok); }
.sl-dots { fill: var(--dim); }

.sl-strip { fill: var(--panel); stroke: var(--hair-strong); stroke-width: 1; }
.sl-rail { stroke: var(--hair-strong); stroke-width: 1.5; }
.sl-rail-on { stroke: var(--demo-c1); }
.sl-band { fill: color-mix(in srgb, var(--demo-c1) 8%, transparent); stroke: none; }
.sl-badge { fill: var(--bg); stroke: var(--demo-c1); stroke-width: 1.5; }
.sl-num { fill: var(--demo-c1); }
.sl-name { fill: var(--fg-2); }
.sl-now .sl-badge { fill: var(--demo-c1); }
.sl-now .sl-num { fill: var(--bg); }
.sl-now .sl-name { fill: var(--fg); }
.sl-later .sl-badge { stroke: var(--hair-strong); }
.sl-later .sl-num,
.sl-later .sl-name { fill: var(--dim); }
.sl-sum { fill: var(--dim); }
.sl-sum.sl-accent { fill: var(--demo-c1); }
.sl-sum.sl-warn { fill: var(--warn); }
.sl-sum.sl-ok { fill: var(--ok); }

.sl-box { fill: var(--panel); stroke: var(--hair-strong); stroke-width: 1.2; }
.sl-key { fill: none; stroke: var(--dim); stroke-width: 1.2; }
.sl-key-name { fill: var(--fg-2); }
.sl-source .sl-box { stroke: var(--demo-c1); stroke-dasharray: 4 3; }
.sl-source .sl-mono,
.sl-quoted .sl-quote { fill: var(--demo-c1); }
.sl-new .sl-box { stroke: var(--demo-c1); fill: color-mix(in srgb, var(--demo-c1) 16%, transparent); }
.sl-new .sl-mono { fill: var(--demo-c1); }
.sl-join { fill: none; stroke: var(--hair-strong); stroke-width: 1.3; }
.sl-join-on { stroke: var(--demo-c1); stroke-width: 1.8; }
.sl-arrow { stroke: var(--dim); stroke-width: 1.5; }
.sl-arrow-head { fill: var(--dim); stroke: none; }
.sl-words { font-size: var(--fig-axis-label); fill: var(--fg); }
.sl-words.sl-warn { fill: var(--warn); }
.sl-head { fill: var(--fg-2); }
.sl-panel { fill: var(--panel); stroke: var(--hair); stroke-width: 1; }
.sl-tag { fill: var(--dim); }
.sl-tag.sl-warn { fill: var(--warn); }
.sl-mono.sl-warn { fill: var(--warn); }
.sl-mono.sl-ok { fill: var(--ok); }
.sl-mono.sl-dim { fill: var(--dim); }
.sl-cursor { fill: var(--fg-2); stroke: none; }
.sl-in { animation: sl-in 0.3s var(--ease, ease) both; }
@keyframes sl-in { from { opacity: 0; } }

.sl-lines { flex-direction: column; flex-wrap: nowrap; align-items: stretch; gap: 0.2rem; }
.sl-lines .demo-btn {
  font-family: var(--font-mono);
  font-size: 0.85rem;
  font-weight: 400;
  letter-spacing: 0;
  padding: 0.12rem 0.35rem;
  text-align: left;
  white-space: pre;
  overflow: hidden;
  text-overflow: ellipsis;
}
.sl-typed { font-family: var(--font-mono); font-size: 0.9rem; letter-spacing: 0; }
.demo-row-label code { font-family: var(--font-mono); font-size: inherit; color: var(--fg-2); background: none; border: none; padding: 0; }

@media (prefers-reduced-motion: reduce) {
  .sl-in { animation: none; }
}
</style>
