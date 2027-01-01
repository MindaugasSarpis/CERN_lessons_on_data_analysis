<!--
  PlusTypes — what `+` does with two values of a data file, each taken as the
  text that was read or as the number float() makes of it: two texts are
  joined end to end, two numbers are added, a text and a number are refused;
  float() refuses a text that is not a number, before `+` runs.

    <PlusTypes src="p4_plustypes" class="fig-fill mt-sm" />

  Props
    src      the data file: `left` ({ text, from }), `right` (a list of
             { id, text, from, int }) and `results`, keyed
             "leftKind|rightId|rightKind" (leftKind str or float; rightKind
             str or float, int for an operand with `int`), each
             { expr, value, type } or { expr, error }, as Python gave them
    syncId   a suffix for a second copy on one slide

  The component computes nothing: the expression, the value (Python's repr),
  its type and the error line are the file's, character for character.

  Draws, top to bottom: the line as it is typed in Python; the two operands
  (a text as a strip of characters between its quotes, a number as one solid
  tile; under a text read with float( ), the place of the number it makes);
  the `+`; the result. Until "+" is pressed the places are empty ("?").
  After it:
    text + text        the characters of both in one longer strip, each in
                       its operand's colour, between the quotes of the repr
    number + number    one number tile
    text + number      a stop mark in place of the `+`, the two lines end
                       before it, the TypeError under it in --warn
    float("average")   a stop mark in place of that number, the `+` not
                       reached, the ValueError in --warn
  Where an error is drawn: at an operand read with float( ) whose text the
  error line ends with (in quotes), else at the `+`.

  Buttons: "as read" / "float(…)" for each text operand (none for an `int`),
  the right operand (the texts of `right`), "+", reset. A change of an
  operand empties the result; "+" fills it. The "+" button's id carries the
  expression's key, so scripts/check-demos.mjs presses it once for every
  expression it reaches; so that it does, the row of "+" is the first in the
  document and the last on the slide (CSS `order`).
  Readout: the type of each operand and of the result, or "error" and where
  it came from.

  Values checked (data2027/p4_plustypes.json `results`; p4.json plus.results,
  py.s15_step1, py.s15_step2, py.s15_step3):
    str|field|str      "315.71" + "317.45"                 '315.71317.45'  str
    str|field|float    "315.71" + float("317.45")          TypeError: can only concatenate str (not "float") to str
    str|one|int        "315.71" + 1                        TypeError: can only concatenate str (not "int") to str
    str|header|str     "315.71" + "average"                '315.71average'  str
    str|header|float   "315.71" + float("average")         ValueError: could not convert string to float: 'average'
    float|field|str    float("315.71") + "317.45"          TypeError: unsupported operand type(s) for +: 'float' and 'str'
    float|field|float  float("315.71") + float("317.45")   633.16  float
    float|one|int      float("315.71") + 1                 316.71  float
    float|header|str   float("315.71") + "average"         TypeError: unsupported operand type(s) for +: 'float' and 'str'
    float|header|float float("315.71") + float("average")  ValueError: could not convert string to float: 'average'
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

const props = defineProps({
  src: { type: String, required: true },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!(data.value?.left && data.value?.right?.length && data.value?.results))
const rights = computed(() => data.value?.right ?? [])

// left, rkind: 'str' (as read) or 'float'; right: an id of `right`; done: "+" was pressed
const state = useDemoSync(`PlusTypes${props.syncId}`, { left: 'str', right: '', rkind: 'str', done: false })
const L = computed(() => data.value?.left ?? { text: '', from: '' })
const R = computed(() => rights.value.find((r) => r.id === state.right) ?? rights.value[0] ?? { id: '', text: '', from: '' })
const rKind = computed(() => (R.value.int ? 'int' : state.rkind))
const key = computed(() => `${state.left}|${R.value.id}|${rKind.value}`)
const res = computed(() => data.value?.results?.[key.value] ?? null)

// ---- what "+" gave: a value, or an error and the place it came from ----
const outcome = computed(() => {
  const r = res.value
  if (!state.done || !r) return { kind: 'none' }
  if (r.error == null) return { kind: 'value', type: r.type, value: r.value }
  const names = (op, kind) => kind === 'float' && r.error.endsWith(`'${op.text}'`)
  const at = names(L.value, state.left) ? 'left' : names(R.value, rKind.value) ? 'right' : 'plus'
  return { kind: 'error', at, error: r.error, name: r.error.split(':')[0] }
})

function set(what, v) {
  if (state[what] === v) return
  state[what] = v
  state.done = false
}
function pressRight(id) {
  if (R.value.id === id) return
  state.right = id
  state.done = false
}
const plusId = computed(() => `plus-${key.value.replace(/\|/g, '-')}`)

const KINDS = [{ id: 'str', label: 'as read' }, { id: 'float', label: 'float(…)' }]
const leftButtons = KINDS.map((k) => ({ id: `left-${k.id}`, label: k.label }))
const kindButtons = computed(() => KINDS.map((k) => ({ id: `right-${k.id}`, label: k.label, disabled: !!R.value.int })))
const rightButtons = computed(() => rights.value.map((r) => ({ id: r.id, label: r.text })))

const readout = computed(() => {
  const o = outcome.value
  const failed = (side) => o.kind === 'error' && o.at === side
  const rows = [
    failed('left') ? { label: 'left', value: 'error', tone: 'warn' } : { label: 'left', value: state.left },
    failed('right') ? { label: 'right', value: 'error', tone: 'warn' } : { label: 'right', value: rKind.value },
  ]
  if (o.kind === 'value') rows.push({ label: 'result', value: o.type, tone: 'accent' })
  else if (o.kind === 'error') rows.push({ label: 'result', value: 'error', tone: 'warn', note: `${o.name}, from ${o.at === 'plus' ? '+' : 'float()'}` })
  else rows.push({ label: 'result', value: '–', tone: 'dim' })
  return rows
})

// ---- the picture ----
const REM = 16                // px: one SVG unit is one px of the slide canvas
const MONO = 0.615            // the advance of a character of the code font, in em
const box = usePlotBox()
const geo = computed(() => {
  const { w, h } = box
  if (!ready.value || w < 300 || h < 230) return null
  const texts = [L.value, ...rights.value.filter((r) => !r.int)].map((o) => o.text.length)
  const joined = Object.values(data.value.results).filter((r) => r.type === 'str').map((r) => r.value.length - 2)
  const qw = 14                                            // a quote mark at each end of a strip
  const tag = 44                                           // a type's name beside a tile
  const cw = Math.floor(Math.max(16, Math.min(32, (w / 2 - 2 * qw - 14) / Math.max(1, ...texts), (w - 2 * qw - 2 * tag) / Math.max(1, ...joined))))
  const ch = Math.min(44, Math.round(cw * 1.35))
  const bar = 40
  const r = 16
  const rh = 50
  const fixed = bar + 24 + ch + 24 + ch + 18 + 2 * r + 18 + rh
  const g = Math.max(0, h - fixed - 6) / 4                  // the height left over, shared by the gaps
  const t1 = bar + g + 24
  const t2 = t1 + ch + 24 + g * 0.8
  const nodeY = t2 + ch + 18 + g * 0.8 + r
  const resT = nodeY + r + 18 + g * 0.8
  return { w, h, qw, cw, ch, bar, r, rh, capY: t1 - 9, t1, t2, nodeY, resT, cx: w / 2, xL: w * 0.25, xR: w * 0.75 }
})
const stripW = (n) => n * geo.value.cw + 2 * geo.value.qw
const pillW = (n, em = 1.5) => Math.max(56, n * em * REM * 0.6 + 34)
// the characters of a strip centred on x: [{ x (the cell's left edge), c }]
const cells = (text, x) => [...text].map((c, i) => ({ c, x: x - (text.length * geo.value.cw) / 2 + i * geo.value.cw }))

const ops = computed(() => {
  const G = geo.value
  if (!G) return []
  const o = outcome.value
  const make = (side, op, kind, x) => {
    const conv = kind === 'float'
    // the number float() makes: not asked for yet, made, refused, or not reached
    const made = !conv ? '' : o.kind === 'none' ? 'wait' : o.kind === 'error' && o.at === side ? 'stop' : o.kind === 'error' && o.at === 'left' && side === 'right' ? 'wait' : 'made'
    const text = kind !== 'int'
    return {
      side, x, text, conv, made,
      value: op.text,
      from: op.from,
      type: text ? 'str' : 'int',
      cells: text ? cells(op.text, x) : [],
      halfW: (text ? stripW(op.text.length) : pillW(op.text.length)) / 2,
      numW: pillW(op.text.length),
      out: made === 'stop' ? null : conv ? G.t2 + G.ch : G.t1 + G.ch,     // where its line to the `+` starts
    }
  }
  return [make('left', L.value, state.left, G.xL), make('right', R.value, rKind.value, G.xR)]
})
// the `+`: waiting, done, refusing, or not reached
const node = computed(() => {
  const o = outcome.value
  return o.kind === 'value' ? 'done' : o.kind === 'error' && o.at === 'plus' ? 'stop' : 'wait'
})
const wires = computed(() => {
  const G = geo.value
  if (!G) return []
  const gap = node.value === 'stop' ? G.r + 14 : G.r + 3
  return ops.value.filter((o) => o.out != null).map((o) => ({
    side: o.side,
    d: `M${o.x} ${o.out + 3}V${G.nodeY}H${o.side === 'left' ? G.cx - gap : G.cx + gap}`,
    end: node.value === 'stop' ? `M${o.side === 'left' ? G.cx - gap : G.cx + gap} ${G.nodeY - 7}v14` : '',
  }))
})
const result = computed(() => {
  const G = geo.value
  const o = outcome.value
  if (!G || o.kind === 'none') return null
  if (o.kind === 'error') {
    return { kind: 'error', lines: wrap(o.error, Math.max(20, Math.floor((G.w - 20) / (1.18 * REM * MONO)))) }
  }
  if (o.type === 'str') {
    const quote = o.value[0]
    const body = o.value.slice(1, -1)
    // whose characters: the left text's first, when the value is the two texts end to end
    const nLeft = body === L.value.text + R.value.text ? L.value.text.length : 0
    return { kind: 'str', quote, type: o.type, halfW: stripW(body.length) / 2, cells: cells(body, G.cx).map((c, i) => ({ ...c, side: i < nLeft ? 'left' : nLeft ? 'right' : '' })) }
  }
  return { kind: 'num', value: o.value, type: o.type, w: pillW(o.value.length, 1.875) }
})
// An error line too long for the plot, in two: after a colon when both parts fit (the error's name,
// then what it says), else at the space that leaves the two lines most alike.
function wrap(text, max) {
  if (text.length <= max) return [text]
  const fits = [...text].map((c, i) => (c === ' ' ? i : 0)).filter((i) => i > 0 && i <= max && text.length - i - 1 <= max)
  const cut = fits.find((i) => text[i - 1] === ':') ?? fits.sort((a, b) => Math.abs(2 * a - text.length) - Math.abs(2 * b - text.length))[0]
  return cut == null ? [text] : [text.slice(0, cut), text.slice(cut + 1)]
}
const label = computed(() => {
  if (!res.value) return ''
  const o = outcome.value
  return `${res.value.expr}: ${o.kind === 'value' ? `${o.value}, a ${o.type}` : o.kind === 'error' ? o.error : 'not run yet'}`
})
const cross = (x, y, k = 5.5) => `M${x - k} ${y - k}l${2 * k} ${2 * k}M${x + k} ${y - k}l${-2 * k} ${2 * k}`
</script>

<template>
  <DemoFrame class="pt" :ready="ready" side="17.5rem" instruction="Choose how each value is read, then press +.">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <g v-if="geo && res" class="pt-pic">
          <!-- the line as it is typed -->
          <rect class="pt-bar" x="1" y="1" :width="geo.w - 2" :height="geo.bar - 2" rx="3" />
          <text class="pt-prompt" x="13" :y="geo.bar / 2" dominant-baseline="central">&gt;&gt;&gt;</text>
          <text class="pt-expr data-verbatim" x="62" :y="geo.bar / 2" dominant-baseline="central">{{ res.expr }}</text>

          <!-- the two operands -->
          <g v-for="o in ops" :key="o.side" :class="`pt-${o.side}`">
            <text class="pt-cap" :x="o.x" :y="geo.capY" text-anchor="middle">{{ o.from }} · <tspan class="pt-type">{{ o.type }}</tspan></text>
            <template v-if="o.text">
              <text class="pt-quote" :x="o.x - o.halfW + geo.qw / 2" :y="geo.t1 + geo.ch / 2" text-anchor="middle" dominant-baseline="central">"</text>
              <g v-for="(c, i) in o.cells" :key="i">
                <rect class="pt-cell" :x="c.x + 1" :y="geo.t1" :width="geo.cw - 2" :height="geo.ch" rx="2" />
                <text class="pt-glyph" :x="c.x + geo.cw / 2" :y="geo.t1 + geo.ch / 2" text-anchor="middle" dominant-baseline="central">{{ c.c }}</text>
              </g>
              <text class="pt-quote" :x="o.x + o.halfW - geo.qw / 2" :y="geo.t1 + geo.ch / 2" text-anchor="middle" dominant-baseline="central">"</text>
            </template>
            <template v-else>
              <rect class="pt-num" :x="o.x - o.halfW" :y="geo.t1" :width="2 * o.halfW" :height="geo.ch" :rx="geo.ch / 2" />
              <text class="pt-figure" :x="o.x" :y="geo.t1 + geo.ch / 2" text-anchor="middle" dominant-baseline="central">{{ o.value }}</text>
            </template>

            <!-- float( ): the text goes in, a number comes out, or it stops -->
            <template v-if="o.conv">
              <path class="pt-flow" :d="`M${o.x} ${geo.t1 + geo.ch + 3}V${geo.t2 - 9}`" />
              <path class="pt-head" :d="`M${o.x - 5} ${geo.t2 - 10}h10l-5 7z`" />
              <text class="pt-code" :x="o.x + 12" :y="(geo.t1 + geo.ch + geo.t2) / 2 - 2" dominant-baseline="central">float( )</text>
              <g v-if="o.made === 'made'" :key="`made-${o.value}`" class="pt-in">
                <rect class="pt-num" :x="o.x - o.numW / 2" :y="geo.t2" :width="o.numW" :height="geo.ch" :rx="geo.ch / 2" />
                <text class="pt-figure" :x="o.x" :y="geo.t2 + geo.ch / 2" text-anchor="middle" dominant-baseline="central">{{ o.value }}</text>
                <text class="pt-tag" :x="o.x + o.numW / 2 + 8" :y="geo.t2 + geo.ch / 2" dominant-baseline="central">float</text>
              </g>
              <g v-else-if="o.made === 'stop'" class="pt-in">
                <circle class="pt-stop" :cx="o.x" :cy="geo.t2 + geo.ch / 2" :r="geo.r" />
                <path class="pt-cross" :d="cross(o.x, geo.t2 + geo.ch / 2)" />
              </g>
              <g v-else>
                <rect class="pt-empty" :x="o.x - o.numW / 2" :y="geo.t2" :width="o.numW" :height="geo.ch" :rx="geo.ch / 2" />
                <text class="pt-ask" :x="o.x" :y="geo.t2 + geo.ch / 2" text-anchor="middle" dominant-baseline="central">?</text>
              </g>
            </template>
          </g>

          <!-- the lines into the `+`, and the `+` -->
          <g v-for="wire in wires" :key="wire.side" :class="[`pt-${wire.side}`, `pt-wire-${node}`]">
            <path class="pt-wire" :d="wire.d" />
            <path v-if="wire.end" class="pt-wire" :d="wire.end" />
          </g>
          <g :class="`pt-node-${node}`">
            <circle class="pt-node" :cx="geo.cx" :cy="geo.nodeY" :r="geo.r" />
            <path v-if="node === 'stop'" class="pt-cross" :d="cross(geo.cx, geo.nodeY)" />
            <text v-else class="pt-plus" :x="geo.cx" :y="geo.nodeY" text-anchor="middle" dominant-baseline="central">+</text>
          </g>

          <!-- the result -->
          <template v-if="node === 'done'">
            <path class="pt-flow pt-flow-done" :d="`M${geo.cx} ${geo.nodeY + geo.r + 3}V${geo.resT - 9}`" />
            <path class="pt-head pt-head-done" :d="`M${geo.cx - 5} ${geo.resT - 10}h10l-5 7z`" />
          </template>
          <g v-if="!result">
            <rect class="pt-empty" :x="geo.cx - 60" :y="geo.resT" width="120" :height="geo.rh" :rx="geo.rh / 2" />
            <text class="pt-ask" :x="geo.cx" :y="geo.resT + geo.rh / 2" text-anchor="middle" dominant-baseline="central">?</text>
          </g>
          <g v-else-if="result.kind === 'str'" :key="`str-${key}`" class="pt-in">
            <text class="pt-quote" :x="geo.cx - result.halfW + geo.qw / 2" :y="geo.resT + geo.rh / 2" text-anchor="middle" dominant-baseline="central">{{ result.quote }}</text>
            <g v-for="(c, i) in result.cells" :key="i" :class="c.side ? `pt-${c.side}` : null">
              <rect class="pt-cell" :x="c.x + 1" :y="geo.resT + (geo.rh - geo.ch) / 2" :width="geo.cw - 2" :height="geo.ch" rx="2" />
              <text class="pt-glyph" :x="c.x + geo.cw / 2" :y="geo.resT + geo.rh / 2" text-anchor="middle" dominant-baseline="central">{{ c.c }}</text>
            </g>
            <text class="pt-quote" :x="geo.cx + result.halfW - geo.qw / 2" :y="geo.resT + geo.rh / 2" text-anchor="middle" dominant-baseline="central">{{ result.quote }}</text>
            <text class="pt-tag" :x="geo.cx + result.halfW + 8" :y="geo.resT + geo.rh / 2" dominant-baseline="central">{{ result.type }}</text>
          </g>
          <g v-else-if="result.kind === 'num'" :key="`num-${key}`" class="pt-in">
            <rect class="pt-num pt-num-result" :x="geo.cx - result.w / 2" :y="geo.resT" :width="result.w" :height="geo.rh" :rx="geo.rh / 2" />
            <text class="pt-figure pt-figure-result" :x="geo.cx" :y="geo.resT + geo.rh / 2" text-anchor="middle" dominant-baseline="central">{{ result.value }}</text>
            <text class="pt-tag" :x="geo.cx + result.w / 2 + 8" :y="geo.resT + geo.rh / 2" dominant-baseline="central">{{ result.type }}</text>
          </g>
          <g v-else :key="`error-${key}`" class="pt-in">
            <text v-for="(line, i) in result.lines" :key="i" class="pt-error data-verbatim" :x="geo.cx" :y="geo.resT + geo.rh / 2 + (i - (result.lines.length - 1) / 2) * 26" text-anchor="middle" dominant-baseline="central">{{ line }}</text>
          </g>
        </g>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons class="pt-row-plus" :buttons="[{ id: plusId, label: '+', title: 'run the line' }]" :active="state.done ? plusId : null" reset @press="state.done = true" @reset="state.$reset()" />
      <DemoButtons label="left" :buttons="leftButtons" :active="`left-${state.left}`" @press="(id) => set('left', id.slice(5))" />
      <DemoButtons label="right" :buttons="kindButtons" :active="R.int ? null : `right-${state.rkind}`" @press="(id) => set('rkind', id.slice(6))" />
      <DemoButtons label="right value" :buttons="rightButtons" :active="R.id" @press="pressRight" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
/* 1.18, 1.25, 1.5 and 1.875 rem: the theme's --font-size-lg and its heading steps h4, h3 and h2 */
.pt-pic text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; letter-spacing: 0; font-size: var(--fig-axis-label); }
.pt-left { --pt-c: var(--demo-c1); }
.pt-right { --pt-c: var(--demo-c2); }

.pt-bar { fill: var(--panel); stroke: var(--hair-strong); stroke-width: 1; }
.pt-pic .pt-prompt { fill: var(--dim); font-family: var(--font-mono); font-size: 1.25rem; }
.pt-pic .pt-expr { fill: var(--fg); font-family: var(--font-mono); font-size: 1.25rem; white-space: pre; }

.pt-cap { fill: var(--dim); }
.pt-pic .pt-type,
.pt-pic .pt-tag,
.pt-pic .pt-code { font-family: var(--font-mono); fill: var(--fg-2); }

/* a text: its characters one by one */
.pt-cell { fill: color-mix(in srgb, var(--pt-c, var(--fg)) 9%, transparent); stroke: var(--pt-c, var(--hair-strong)); stroke-width: 1; }
.pt-pic .pt-glyph { fill: var(--fg); font-family: var(--font-mono); font-size: 1.5rem; }
.pt-pic .pt-quote { fill: var(--dim); font-family: var(--font-mono); font-size: 1.5rem; }
/* a number: one tile */
.pt-num { fill: color-mix(in srgb, var(--pt-c, var(--fg)) 30%, transparent); stroke: var(--pt-c, var(--fg)); stroke-width: 1.5; }
.pt-pic .pt-figure { fill: var(--fg); font-size: 1.5rem; font-weight: 600; }
.pt-num.pt-num-result { fill: color-mix(in srgb, var(--fg) 16%, transparent); stroke: var(--fg); stroke-width: 2; }
.pt-pic .pt-figure.pt-figure-result { font-size: 1.875rem; }

.pt-empty { fill: none; stroke: var(--dim); stroke-width: 1; stroke-dasharray: 5 4; }
.pt-pic .pt-ask { fill: var(--dim); font-size: 1.25rem; }
.pt-flow { fill: none; stroke: var(--fg-2); stroke-width: 1.5; }
.pt-head { fill: var(--fg-2); stroke: none; }
.pt-flow.pt-flow-done { stroke: var(--fg); }
.pt-head.pt-head-done { fill: var(--fg); }

/* the lines into the `+` */
.pt-wire { fill: none; stroke: var(--dim); stroke-width: 1.5; stroke-linejoin: round; stroke-linecap: round; transition: stroke 0.3s var(--ease); }
.pt-wire-done .pt-wire { stroke: var(--pt-c); stroke-width: 2.5; }
.pt-wire-stop .pt-wire { stroke: var(--warn); stroke-width: 2.5; }
.pt-node { fill: var(--bg); stroke: var(--dim); stroke-width: 1.5; transition: stroke 0.3s var(--ease), fill 0.3s var(--ease); }
.pt-pic .pt-plus { fill: var(--fg-2); font-size: 1.5rem; font-weight: 500; }
.pt-node-done .pt-node { fill: var(--fg); stroke: var(--fg); }
.pt-pic .pt-node-done .pt-plus { fill: var(--bg); font-weight: 600; }
.pt-node-stop .pt-node,
.pt-stop { fill: color-mix(in srgb, var(--warn) 16%, transparent); stroke: var(--warn); stroke-width: 2; }
.pt-cross { fill: none; stroke: var(--warn); stroke-width: 2.5; stroke-linecap: round; }
.pt-pic .pt-error { fill: var(--warn); font-family: var(--font-mono); font-size: 1.18rem; white-space: pre; }

.pt-in { animation: pt-in 0.35s var(--ease) both; }
@keyframes pt-in {
  from { opacity: 0; transform: translateY(-8px); }
}

/* the side column: buttons at the body size; the row of "+" is first in the document and last on the slide */
.pt :deep(.demo-btn) { font-size: var(--card-text); }
.pt :deep(.demo-row-label) { font-size: var(--card-text); }
.pt :deep(.demo-row-value) { font-size: calc(var(--card-text) * 1.18); }
.pt :deep(.demo-row-note) { font-size: var(--card-text); color: var(--fg-2); }
.pt :deep(.demo-label) { min-width: 2.4rem; }
.pt :deep(.pt-row-plus) { order: 1; margin-top: 0.2rem; }
.pt :deep(.pt-row-plus .demo-btn:not(.demo-btn-reset)) { font-size: 1.25rem; font-weight: 600; line-height: 1.2; padding: 0.1rem 1.6rem; }

@media (prefers-reduced-motion: reduce) {
  .pt-in { animation: none; }
  .pt-wire, .pt-node { transition: none; }
}
</style>
