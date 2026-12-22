<!--
  TextBytes — text as a row of characters over the row of their bytes (two
  hexadecimal digits each); a character of two bytes spans two byte cells.

    <TextBytes text="Vilnius" class="fig-fill mt-sm" />                         a word, two tables
    <TextBytes mode="line" src="p01_lines" line="1915-07-31" :mark="[83, 89]"
               checksum-label="checksum (the last byte of the sum)" class="fig-fill mt-sm" />
    <TextBytes mode="sum" src="p3_line1" checksum-label="sum of the bytes mod 256" class="fig-fill mt-sm" />
    <TextBytes text="24.7" static class="mt-md" />                              the cells alone

  Modes
    word   (default with `text`) a word in UTF-8: characters, code points,
           bytes. A text field, the words of the data file as buttons, and
           the switch "read as UTF-8 / Windows-1257", which reads the same
           bytes by the other table. Bytes above 7F and their characters are
           in the accent. Readout: characters, bytes. No line end.
    line   (default with `src`) one line of a file; the cells wrap to the
           width. Readout, three cells: bytes; sum of the bytes, as a number
           and as hex bytes; the last byte of the sum, as hex and as a
           number, under `checksum-label`.
    sum    as `line`, with the readout sum of the bytes, whole 256s, and the
           sum's remainder under `checksum-label`.
  The course's one rule: in `line` and `sum` the line end is a cell, the last
  one (↵ over 0A), counted in "bytes" and added to the sum.

  Props
    text            the word (mode word; without it the first word of the data file)
    src             the data file. line, sum: the line (a record with `text`
                    and its line end, as p3_line1.json), or a file of records
                    when `line` names one (p01_lines.json). word: the second
                    table and the words offered (default "p01_cp1257")
    line            the key of the record in `src`
    mode            word, line, sum
    mark            [first, last] characters lit in the accent, counted from 1
    checksum-label  the label of the last readout (else the record's
                    `readout_label`, else "checksum")
    presets         [{ label, from, to }] buttons that write `to` in place of
                    `from` (default: the record's `presets`)
    static          the cells alone: no controls, readout, instruction or state
    hex             "upper" or "lower" digits (default: as the record writes
                    its line end; upper for a word)
    instruction     the line at the foot (a default for each mode)
    syncId          a suffix for a second copy on one demo slide

  The text field holds the characters the presets change (else the marked
  ones, else the whole text). Cells that differ from the file are in --c2, and
  so is each readout that differs from the file's: after a swap none is.
  A space is drawn as an open box, the line end as a bent arrow.
  The hex bytes of a file stand in a group of class `data-verbatim`.

  Numbers checked (the data files; briefs P1 3.3, P3 3.5):
    Vilnius = 56 69 6C 6E 69 75 73, 7 characters, 7 bytes
    Šiauliai = C5 A0 69 61 75 6C 69 61 69, 8 characters, 9 bytes; Š = U+0160;
      read as Windows-1257: Å (U+00C5), a no-break space (U+00A0), iauliai: 9 characters
    °C = C2 B0 43; read as Windows-1257: Ā°C          24.7 = 32 34 2E 37
    p01_lines, 1915-07-31: 123 characters and the line end, 124 bytes, sum 5847
      = hex 16 D7, checksum D7 = 215; characters 83 to 89 are 22 20 20 32 30 34 22;
      "204 → 205": 5848 = hex 16 D8, D8 = 216; typing 240: 5847, D7 = 215
    p3_line1: 87 bytes, sum 5330, 20 whole 256s, 210; "6245 → 6246": 5331, 20, 211;
      "6245 → 6254": 5330, 20, 210
-->
<script setup>
import { computed, h, reactive } from 'vue'
import DemoFrame from './demo/DemoFrame.vue'
import DemoPlot from './demo/DemoPlot.vue'
import DemoButtons from './demo/DemoButtons.vue'
import DemoReadout from './demo/DemoReadout.vue'
import { useData } from './demo/useData.js'
import { useDemoSync } from './demo/useDemoSync.js'
import { usePlotBox } from './demo/useAxis.js'
import { fmt } from './demo/fmt.js'

const props = defineProps({
  text: { type: String, default: null },
  src: { type: String, default: '' },
  line: { type: String, default: '' },
  mode: { type: String, default: '' },
  mark: { type: Array, default: null },
  checksumLabel: { type: String, default: '' },
  presets: { type: Array, default: null },
  static: { type: Boolean, default: false },
  hex: { type: String, default: '' },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const mode = ['word', 'line', 'sum'].includes(props.mode) ? props.mode : (props.text != null || !props.src ? 'word' : 'line')
const isWord = mode === 'word'
const isStatic = props.static

// ---- the data: a line of a file, or the second table with its words ----
const data = useData(() => (isWord ? (props.static ? '' : props.src || 'p01_cp1257') : props.src))
const record = computed(() => (isWord ? null : (props.line ? data.value?.[props.line] : data.value) ?? null))
const table = computed(() => (isWord ? data.value : null))
// A word given by `text` is drawn at once; the second table and the words follow when their file is read.
const ready = computed(() => (isWord ? props.static || props.text != null || !!table.value : typeof record.value?.text === 'string'))
const orig = computed(() => (isWord ? props.text ?? table.value?.words?.[0]?.text ?? '' : record.value?.text ?? ''))
const endHex = computed(() => String(record.value?.line_end_hex ?? record.value?.line_end ?? '0A'))
const lower = computed(() => (props.hex ? props.hex === 'lower' : /[a-f]/.test(endHex.value)))
const hx = (b) => { const s = b.toString(16).padStart(2, '0'); return lower.value ? s : s.toUpperCase() }

const opening = { text: null, table: 'utf8' }
const state = props.static ? reactive(opening) : useDemoSync(`TextBytes${props.syncId}`, opening)
const cur = computed(() => state.text ?? orig.value)

// ---- what the buttons and the field change ----
const presetList = computed(() => (isWord ? [] : props.presets ?? record.value?.presets ?? []))
function presetSpan(p) {
  if (p.first_char && p.last_char) return [p.first_char - 1, p.last_char]
  const k = orig.value.lastIndexOf(p.from)
  return k < 0 ? null : [k, k + p.from.length]
}
const span = computed(() => {
  const all = [0, orig.value.length]
  if (isWord) return all
  const spans = presetList.value.map(presetSpan).filter(Boolean)
  if (spans.length) return [Math.min(...spans.map((s) => s[0])), Math.max(...spans.map((s) => s[1]))]
  if (props.mark?.length === 2) return [props.mark[0] - 1, props.mark[1]]
  return all
})
const tail = computed(() => orig.value.length - span.value[1])
const setText = (t) => { state.text = t === orig.value ? null : t }
const field = computed({
  get: () => cur.value.slice(span.value[0], cur.value.length - tail.value),
  set: (v) => setText(orig.value.slice(0, span.value[0]) + v + orig.value.slice(span.value[1])),
})
const presetText = (p) => { const s = presetSpan(p); return s ? orig.value.slice(0, s[0]) + p.to + orig.value.slice(s[1]) : orig.value }
const presetButtons = computed(() => presetList.value.map((p, i) => ({ id: `p${i}`, label: p.label ?? `${p.from} → ${p.to}` })))
const presetOn = computed(() => presetList.value.map((p, i) => (cur.value === presetText(p) ? `p${i}` : null)).filter(Boolean))
function pressPreset(id) { setText(presetText(presetList.value[Number(id.slice(1))])) }

const words = computed(() => table.value?.words ?? [])
const wordButtons = computed(() => words.value.map((w, i) => ({ id: `w${i}`, label: w.text })))
const wordOn = computed(() => words.value.map((w, i) => (cur.value === w.text ? `w${i}` : null)).filter(Boolean))
function pressWord(id) { setText(words.value[Number(id.slice(1))].text) }
const tableName = computed(() => table.value?.name ?? 'the other table')
const tableButtons = computed(() => [{ id: 'utf8', label: 'UTF-8' }, { id: 'table', label: tableName.value }])

function onKey(e) {
  e.stopPropagation()                                 // the keys are for the field, not for the deck
  if (e.key === 'Enter' || e.key === 'Escape') e.target.blur()
}

// ---- characters and their bytes ----
const encoder = new TextEncoder()
const cpName = (cp) => `U+${cp.toString(16).toUpperCase().padStart(4, '0')}`
const chars = computed(() => {
  const text = cur.value
  const [a] = span.value
  const edited = state.text != null && !isWord
  const curSpan = field.value
  const origSpan = orig.value.slice(span.value[0], span.value[1])
  const delta = curSpan.length - origSpan.length
  const m = props.mark?.length === 2 ? [props.mark[0] - 1, props.mark[1]] : null
  let list = []
  let k = 0                                           // index in UTF-16 units, as the spans count
  for (const ch of text) {
    const inSpan = k >= a && k < a + curSpan.length
    const at = inSpan ? k - a : -1
    const o = k < a ? k : k - delta                   // the same place in the file's text
    list.push({
      ch,
      cp: ch.codePointAt(0),
      bytes: Array.from(encoder.encode(ch)),
      marked: !!m && (inSpan ? (delta === 0 ? o >= m[0] && o < m[1] : m[0] < span.value[1] && m[1] > a) : o >= m[0] && o < m[1]),
      changed: edited && inSpan && (delta !== 0 || curSpan[at] !== origSpan[at]),
    })
    k += ch.length
  }
  if (isWord && state.table !== 'utf8') {             // the same bytes, one character a byte
    const upper = table.value?.upper_half ?? {}
    list = list.flatMap((c) => c.bytes).map((b) => {
      const e = b < 0x80 ? { char: String.fromCharCode(b) } : upper[b.toString(16).toUpperCase().padStart(2, '0')]
      return { ch: e ? e.char : null, cp: e ? e.char.codePointAt(0) : null, bytes: [b] }
    })
  }
  if (!isWord) list.push({ end: true, bytes: [parseInt(endHex.value, 16)] })
  return list
})
// What a cell shows for a character: itself, or a sign in --dim for one that draws nothing.
// The line end and the space are drawn (SIGN), so they look the same with every font.
const SIGN = { end: 'M4.5 -5v5h-9m3.5 -3.5l-3.5 3.5l3.5 3.5', space: 'M-4.5 1.5v4h9v-4' }
function glyph(c) {
  if (c.end) return { sign: SIGN.end }
  if (c.ch == null) return { t: '?', cls: 'tb-none' }
  if (c.cp === 0x20) return { sign: SIGN.space }
  if (c.cp === 0xa0) return { t: 'NBSP', cls: 'tb-quiet tb-name' }
  if (c.cp === 0xad) return { t: 'SHY', cls: 'tb-quiet tb-name' }
  if (c.cp < 0x20 || (c.cp >= 0x7f && c.cp < 0xa0)) return { t: '·', cls: 'tb-quiet' }
  return { t: c.ch, cls: '' }
}
const bytes = computed(() => chars.value.flatMap((c) => c.bytes))
const total = computed(() => bytes.value.reduce((s, b) => s + b, 0))

// ---- the cells: rows of equal length, as wide as the box lets them be ----
const box = usePlotBox()
const lay = computed(() => {
  const { w, h } = box
  const big = isWord
  const S = big
    ? (props.static ? { c: 40, cp: 0, b: 28, gap: 12, max: 44, good: 44 } : { c: 46, cp: 20, b: 30, gap: 18, max: 60, good: 34 })
    : { c: 26, cp: 0, b: 22, gap: 12, max: 30, good: 23.5 }
  const n = bytes.value.length
  const rowH = S.c + S.cp + S.b
  const maxRows = props.static ? 99 : Math.max(1, Math.floor((h + S.gap) / (rowH + S.gap)))
  let rows = 1
  let cols = Math.max(1, n)
  let cw = S.max
  if (w > 0 && n > 0) {
    for (;;) {
      cols = Math.ceil(n / rows)
      cw = Math.min(S.max, (w - 2) / cols)
      if (cw >= S.good || rows >= maxRows) break
      rows += 1
    }
  }
  const left = props.static ? 1 : (w - cols * cw) / 2
  const cells = []
  let row = 0
  let col = 0
  for (const c of chars.value) {
    const k = c.bytes.length
    if (col > 0 && col + k > cols) { row += 1; col = 0 }
    cells.push({ c, g: glyph(c), row, x: left + col * cw, w: k * cw, hi: big && c.bytes[0] >= 0x80 })
    col += k
    if (col >= cols) { row += 1; col = 0 }
  }
  const used = cells.length ? cells[cells.length - 1].row + 1 : 1
  const height = used * rowH + (used - 1) * S.gap
  const top = props.static ? 1 : Math.max(1, (h - height) / 2)
  for (const cell of cells) cell.y = top + cell.row * (rowH + S.gap)
  return { cells, cw, S, big, height: height + 2, showCp: S.cp > 0 }
})
const label = computed(() => `${cur.value}: ${bytes.value.map(hx).join(' ')}`)

// ---- the readout ----
function rowsFor(n, sum) {
  const last = sum % 256                              // the last byte of the sum: what is left after every whole 256
  const name = props.checksumLabel || record.value?.readout_label || 'checksum'
  if (mode === 'sum') return [
    { label: 'sum of the bytes', parts: [{ t: fmt(sum) }] },
    { label: 'whole 256s', parts: [{ t: fmt(Math.floor(sum / 256)) }] },
    { label: name, parts: [{ t: fmt(last) }] },
  ]
  let digits = sum.toString(16)
  if (digits.length % 2) digits = `0${digits}`
  const sumBytes = digits.match(/../g).map((d) => (lower.value ? d : d.toUpperCase()))
  return [
    { label: 'bytes', parts: [{ t: fmt(n) }] },
    { label: 'sum of the bytes', parts: [{ t: `${fmt(sum)} = hex` }, ...sumBytes.flatMap((d) => [{ t: ' ' }, { t: d, mono: true }])] },
    { label: name, parts: [{ t: hx(last), mono: true }, { t: ` = ${fmt(last)}` }] },
  ]
}
const readout = computed(() => {
  if (isWord) return [{ label: 'characters', parts: [{ t: fmt(chars.value.length) }] }, { label: 'bytes', parts: [{ t: fmt(bytes.value.length) }] }]
  const file = [...encoder.encode(orig.value), parseInt(endHex.value, 16)]
  const was = rowsFor(file.length, file.reduce((t, v) => t + v, 0))
  const said = (r) => r.parts.map((q) => q.t).join('')
  return rowsFor(bytes.value.length, total.value).map((r, i) => ({ ...r, changed: said(r) !== said(was[i]) }))
})
const stacked = mode === 'line'

const fieldLabel = computed(() => (isWord ? 'word' : `in place of ${orig.value.slice(span.value[0], span.value[1]).trim()}`))
const fieldMax = computed(() => (isWord ? 24 : span.value[1] - span.value[0] + 4))
const footLine = computed(() => props.instruction || {
  word: 'Type a word. Switch the table that reads its bytes.',
  line: 'Change one character of the line; watch the checksum.',
  sum: 'Change one digit, then swap two; watch the three numbers.',
}[mode])

// One template for both forms: the demo's frame, or the cells alone.
const Shell = (p, { slots }) => (p.static
  ? h('div', { class: 'tb-static', style: { height: `${p.height}px` } }, slots.plot?.())
  : h(DemoFrame, { class: 'tb', ready: p.ready, instruction: p.instruction, side: p.side }, slots))
Shell.props = ['static', 'ready', 'instruction', 'height', 'side']
</script>

<template>
  <Shell :static="isStatic" :ready="ready" :instruction="footLine" :height="lay.height" :side="stacked ? '15.5rem' : '16.5rem'">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <g :class="{ 'data-verbatim': !isWord }">
          <g v-for="(cell, i) in lay.cells" :key="i" class="tb-char" :class="{ 'tb-big': lay.big, 'tb-mark': cell.c.marked || cell.hi, 'tb-changed': cell.c.changed }">
            <rect class="tb-box" :x="cell.x + 1" :y="cell.y" :width="cell.w - 2" :height="lay.S.c" rx="3" />
            <path v-if="cell.g.sign" class="tb-sign" :d="cell.g.sign" :transform="`translate(${cell.x + cell.w / 2} ${cell.y + lay.S.c / 2}) scale(${lay.big ? 1.6 : 1})`" />
            <text v-else class="tb-glyph" :class="cell.g.cls" :x="cell.x + cell.w / 2" :y="cell.y + lay.S.c / 2" text-anchor="middle" dominant-baseline="central">{{ cell.g.t }}</text>
            <text v-if="lay.showCp && cell.c.cp != null && cell.w >= 54" class="tb-cp" :x="cell.x + cell.w / 2" :y="cell.y + lay.S.c + 14" text-anchor="middle">{{ cpName(cell.c.cp) }}</text>
            <template v-for="(b, j) in cell.c.bytes" :key="j">
              <rect class="tb-box tb-byte" :x="cell.x + j * lay.cw + 1" :y="cell.y + lay.S.c + lay.S.cp + 2" :width="lay.cw - 2" :height="lay.S.b - 2" rx="3" />
              <text class="tb-hex" :x="cell.x + (j + 0.5) * lay.cw" :y="cell.y + lay.S.c + lay.S.cp + 1 + lay.S.b / 2" text-anchor="middle" dominant-baseline="central">{{ hx(b) }}</text>
            </template>
          </g>
        </g>
      </DemoPlot>
    </template>
    <template #controls>
      <label class="tb-field">
        <span class="demo-label">{{ fieldLabel }}</span>
        <input
          v-model="field"
          class="tb-input"
          type="text"
          :maxlength="fieldMax"
          spellcheck="false"
          autocomplete="off"
          autocapitalize="off"
          @pointerdown.stop
          @keydown="onKey"
          @keyup.stop
        >
      </label>
      <template v-if="isWord">
        <DemoButtons v-if="table" label="read as" :buttons="tableButtons" :active="state.table" @press="(id) => (state.table = id)" />
        <DemoButtons :buttons="wordButtons" :active="wordOn" reset @press="pressWord" @reset="state.$reset()" />
      </template>
      <DemoButtons v-else :buttons="presetButtons" :active="presetOn" reset @press="pressPreset" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout>
        <template v-for="r in readout" :key="r.label">
          <div v-if="stacked" class="tb-cell">
            <div class="tb-cell-label">{{ r.label }}</div>
            <div class="tb-cell-value" :class="{ 'tb-differs': r.changed }"><span v-for="(p, i) in r.parts" :key="i" :class="{ 'tb-mono': p.mono }">{{ p.t }}</span></div>
          </div>
          <template v-else>
            <span class="demo-row-label">{{ r.label }}</span>
            <span class="demo-row-value" :class="{ 'tb-differs': r.changed }"><span v-for="(p, i) in r.parts" :key="i" :class="{ 'tb-mono': p.mono }">{{ p.t }}</span></span>
          </template>
        </template>
      </DemoReadout>
    </template>
  </Shell>
</template>

<style>
/* Not scoped: the static form's wrapper is made in the script. Every class starts with tb-. */
.tb-static { min-width: 0; }
.tb-static .demo-plot { height: 100%; }

.tb-char text { font-family: var(--font-mono); letter-spacing: 0; }
.tb-box { fill: var(--panel); stroke: var(--hair-strong); stroke-width: 1; }
.tb-glyph { fill: var(--fg); font-size: var(--fig-axis-label); }
.tb-big .tb-glyph { font-size: 1.5rem; }
.tb-hex { fill: var(--fg); font-size: var(--fig-tick-label); }
.tb-big .tb-hex { font-size: var(--fig-axis-label); }
.tb-cp { fill: var(--dim); font-size: var(--fig-tick-label); }
.tb-glyph.tb-quiet { fill: var(--dim); }
.tb-sign { fill: none; stroke: var(--dim); stroke-width: 1.3; stroke-linecap: round; stroke-linejoin: round; vector-effect: non-scaling-stroke; }
.tb-glyph.tb-name { font-size: var(--fig-tick-label); }
.tb-glyph.tb-none { fill: var(--warn); }
.tb-mark .tb-box { stroke: var(--c1, var(--accent)); fill: color-mix(in srgb, var(--c1, var(--accent)) 13%, transparent); }
.tb-mark .tb-glyph:not(.tb-quiet, .tb-none),
.tb-mark .tb-hex { fill: var(--c1, var(--accent)); }
.tb-changed .tb-box { stroke: var(--c2); fill: color-mix(in srgb, var(--c2) 16%, transparent); }
.tb-changed .tb-glyph:not(.tb-quiet, .tb-none),
.tb-changed .tb-hex { fill: var(--c2); }

.tb-field { display: flex; align-items: baseline; gap: 0.5rem; min-width: 0; }
.tb-input {
  flex: 1 1 0;
  min-width: 0;
  font-family: var(--font-mono);
  font-size: 0.95rem;
  line-height: 1.25;
  color: var(--fg);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.12rem 0.5rem;
  user-select: text;
  -webkit-user-select: text;
}
.tb-input:focus { outline: none; border-color: var(--accent); }
.tb-cell { display: flex; flex-direction: column; margin-bottom: 0.35rem; min-width: 0; }
.tb-cell-label { color: var(--dim); font-size: 0.85rem; line-height: 1.2; }
.tb-cell-value { color: var(--fg); white-space: nowrap; }
.tb-mono { font-family: var(--font-mono); }
.tb .tb-differs { color: var(--c2); }
</style>
