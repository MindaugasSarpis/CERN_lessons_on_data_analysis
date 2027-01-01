<!--
  FloatBits — the 32 bits of a float32 and the value they store: one square a
  bit, in three groups (sign, power of two, digits), the four bytes in
  hexadecimal under them, and the neighbouring floats one press away. Under the
  bits a piece of the number line: the float shown with its two neighbours, at
  their true distances, and the number asked for where it lies between them.

    <FloatBits src="p02_floats" :value="1880.649" class="fig-fill mt-sm" />

  Props
    src      the data file (data2027/<src>.json, written by
             figures/src/data2027/p2_02_inside_a_computer.py): presets, the
             numbers offered as buttons, as the file writes them ("-100.0")
    value    the number shown first (default: the file's first preset)
    syncId   a suffix for a second copy on one slide

  The pattern is the browser's own float32 (DataView); the stored value is
  written out exactly by whole-number arithmetic (p02/float32.js): in full up
  to 17 significant digits, else 15. "next float down / up" go to the
  neighbour in value (for a negative number "up" is the pattern minus one); the
  squares that differ from the nearest float are in --c2. The field takes any
  number: a hyphen is read as a minus; a number beyond the largest float32
  prints "too large for a float32"; a text that is no number leaves the
  squares as they are and marks the field. The number line leaves the mark
  "asked" out once the float shown is so far from it that it leaves the line.

  Numbers checked (data2027/p02_floats.json "expect", p2.json mass0_*, f32_*):
    1880.649     44 EB 14 C5 · 0 10001001 11010110001010011000101 ·
                 1.8365713 × 2¹⁰ · stored 1880.6490478515625 · step 0.00012
                 (0.0001220703125) · 1 in 15 million (15 406 277) ·
                 down 1880.64892578125 · up 1880.649169921875 · asked
                 0.39 of a step below the stored value
    0.1          3D CC CC CD · 1.6 × 2⁻⁴ (÷ 16) · stored 0.100000001490116 ·
                 step 0.0000000075 · 1 in 13 million (13 421 773) ·
                 down 3D CC CC CC = 0.0999999940395355 · up 0.100000008940697
    −100.0       C2 C8 00 00 · −1.5625 × 2⁶ · stored −100 · step 0.0000076
    16 777 217   4B 80 00 00 · 1 × 2²⁴ · stored 16 777 216 · step 2 ·
                 1 in 8.4 million (8 388 608) · down 16 777 215 · up 16 777 218
-->
<script setup>
import { computed, ref } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { MINUS } from 'slidev-addon-course/demo/fmt.js'
import { LARGEST, askedText, digitsOnly, digitsText, floatsApart, neighbour, parseAsked, parts, patternOf, shareText, stepText, storedText, sup, valueOf } from './p02/float32.js'

const props = defineProps({
  src: { type: String, required: true },
  value: { type: [Number, String], default: null },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const presets = computed(() => data.value?.presets ?? [])
const ready = computed(() => presets.value.length > 0)

// text: the number asked for, as typed; pattern: the 32 bits shown, when they are not its nearest float
const state = useDemoSync(`FloatBits${props.syncId}`, { text: props.value == null ? null : String(props.value), pattern: null })
const text = computed(() => state.text ?? presets.value[0] ?? '0')
const asked = computed(() => parseAsked(text.value) ?? { text: '0', x: 0, tooLarge: false })
const tooLarge = computed(() => asked.value.tooLarge)
const nearest = computed(() => (tooLarge.value ? null : patternOf(asked.value.x)))
const pattern = computed(() => (tooLarge.value ? null : state.pattern ?? nearest.value))
const apart = computed(() => (pattern.value == null ? 0 : floatsApart(pattern.value, nearest.value)))

function ask(t) {
  state.text = t
  state.pattern = null
}
function move(dir) {
  if (pattern.value == null) return
  const next = neighbour(pattern.value, dir)
  state.pattern = next === nearest.value ? null : next
}
const presetButtons = computed(() => presets.value.map((t, i) => ({ id: `p${i}`, label: askedText(t) })))
const presetOn = computed(() => presets.value.map((t, i) => (t === text.value && state.pattern == null ? `p${i}` : null)).filter(Boolean))
const moveButtons = computed(() => [
  { id: 'down', label: 'down', disabled: pattern.value == null || floatsApart(pattern.value, 0) <= -LARGEST },
  { id: 'up', label: 'up', disabled: pattern.value == null || floatsApart(pattern.value, 0) >= LARGEST },
])
function press(id) {
  if (id === 'down') move(-1)
  else if (id === 'up') move(1)
  else ask(presets.value[Number(String(id).slice(1))])
}

// ---- the field: it keeps what is being typed; the state takes it once it is a number ----
const draft = ref(null)
const fieldBad = computed(() => draft.value != null && draft.value.trim() !== '' && !parseAsked(draft.value))
const field = computed({
  get: () => draft.value ?? text.value,
  set: (v) => {
    draft.value = v
    const a = parseAsked(v)
    if (a) ask(a.text)
  },
})
function onKey(e) {
  e.stopPropagation()                                 // the keys are for the field, not for the deck
  if (e.key === 'Enter' || e.key === 'Escape') e.target.blur()
}

// ---- the squares ----
const box = usePlotBox()
const bitList = computed(() => {
  const p = pattern.value
  const near = nearest.value
  return Array.from({ length: 32 }, (_, j) => {
    const i = 31 - j
    const bit = p == null ? null : Math.floor(p / 2 ** i) % 2
    return { j, bit, changed: p != null && bit !== Math.floor(near / 2 ** i) % 2 }
  })
})
const geo = computed(() => {
  const gapSign = box.w < 660 ? 26 : 16               // between the sign and the power; wider in a narrow plot, for the names
  const gapLead = 30                                  // between the power and the digits: the leading "1."
  const cw = Math.max(8, Math.min(22, (box.w - 4 - gapSign - gapLead) / 32))
  const total = 32 * cw + gapSign + gapLead
  const left = (box.w - total) / 2
  const ch = Math.min(34, cw * 1.75)
  const block = 22 + ch + 44 + 40 + 92                 // names, squares, bytes, readings, the number line
  const top = Math.max(0, (box.h - block) / 2)
  const x = (j) => left + j * cw + (j >= 1 ? gapSign : 0) + (j >= 9 ? gapLead : 0)
  const yb = top + 22
  return { cw, ch, x, yb, names: top + 12, bytes: yb + ch + 6, read: yb + ch + 44 + 26, leadX: x(9) - 4, line: yb + ch + 44 + 40 + 52, x0: left, x1: left + total }
})
const P = computed(() => (pattern.value == null ? null : parts(pattern.value)))
const groups = computed(() => {
  const g = geo.value
  const span = (a, b) => ({ x0: g.x(a), x1: g.x(b) + g.cw, mid: (g.x(a) + g.x(b) + g.cw) / 2 })
  return [
    { id: 'sign', name: 'sign', ...span(0, 0), anchor: 'start' },
    // in a narrow plot the name is wider than its eight squares: it starts with them, clear of "sign"
    { id: 'power', name: 'power of two, 8 bits', ...span(1, 8), anchor: g.cw * 8 < 150 ? 'start' : 'middle' },
    { id: 'digits', name: 'digits, 23 bits', ...span(9, 31), anchor: 'middle' },
  ]
})
const byteGroups = computed(() => {
  const g = geo.value
  const p = pattern.value
  return [0, 1, 2, 3].map((b) => {
    const x0 = g.x(8 * b) + 2
    const x1 = g.x(8 * b + 7) + g.cw - 2
    return { b, x0, x1, mid: (x0 + x1) / 2, hex: p == null ? '' : (Math.floor(p / 2 ** (24 - 8 * b)) % 256).toString(16).toUpperCase().padStart(2, '0') }
  })
})
const hexText = computed(() => byteGroups.value.map((b) => b.hex).join(' '))
const readings = computed(() => {
  const p = P.value
  if (!p) return null
  return {
    sign: p.sign ? MINUS : '+',
    power: p.lead ? `${p.field} ${MINUS} 127 = ${String(p.power).replace('-', MINUS)}` : `${String(p.power).replace('-', MINUS)}`,
    digits: `with the ${p.lead} in front: ${digitsOnly(pattern.value)}`,
  }
})

// ---- the number line: the float shown in the middle, its neighbours, the number asked for ----
const line = computed(() => {
  const p = pattern.value
  if (p == null) return null
  const g = geo.value
  const mid = (g.x0 + g.x1) / 2
  const here = valueOf(p)
  const near = [-1, 1].map((dir) => ({ dir, q: neighbour(p, dir) })).filter((t) => t.q !== p)
  const wide = Math.max(...near.map((t) => Math.abs(valueOf(t.q) - here)))      // at a power of two the two steps differ
  const at = (v) => mid + ((v - here) / wide) * (g.x1 - g.x0) * 0.34
  const ticks = [{ id: 'here', x: mid, text: storedText(p), here: true }, ...near.map((t) => ({ id: t.dir < 0 ? 'down' : 'up', x: at(valueOf(t.q)), text: storedText(t.q) }))]
  // a value beside one half a step away goes on a second line, so the two never touch
  const crowded = ticks.some((t) => !t.here && Math.abs(t.x - mid) < (t.text.length + ticks[0].text.length) * 4 + 8)
  const xa = at(asked.value.x)
  const shown = xa > g.x0 + 4 && xa < g.x1 - 4
  return { y: g.line, ticks: ticks.map((t) => ({ ...t, y: g.line + (t.here && crowded ? 38 : 22) })), asked: shown ? xa : null }
})

const rows = computed(() => {
  const out = [{ label: 'asked', value: askedText(asked.value.text) }]
  const p = pattern.value
  if (p == null) {
    out.push({ label: 'stored', value: 'too large for a float32', tone: 'warn', stack: true })
    out.push({ label: 'the largest float32', value: storedText(LARGEST), stack: true })
    return out
  }
  const n = Math.abs(apart.value)
  out.push({ label: 'shown', value: n === 0 ? 'the nearest float' : `${n} float${n === 1 ? '' : 's'} ${apart.value < 0 ? 'below' : 'above'} it`, tone: n ? 'changed' : '' })
  out.push({ label: 'digits × a power of two', value: digitsText(p), stack: true })
  out.push({ label: 'stored', value: storedText(p), stack: true, tone: n ? 'changed' : '' })
  out.push({ label: 'step to the next float', value: stepText(p), stack: true })
  if (shareText(p)) out.push({ label: 'step as a share', value: shareText(p) })
  return out
})
const label = computed(() => (pattern.value == null ? `${askedText(asked.value.text)}: too large for a float32` : `The 32 bits of ${askedText(asked.value.text)}: bytes ${hexText.value}, stored ${storedText(pattern.value)}`))
</script>

<template>
  <DemoFrame class="fb" :ready="ready" instruction="Pick a number or type one; step to the float next to it.">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <text v-for="g in groups" :key="g.id" class="fb-name" :x="g.anchor === 'start' ? g.x0 : g.mid" :y="geo.names" :text-anchor="g.anchor">{{ g.name }}</text>
        <g v-for="b in bitList" :key="b.j" class="fb-bit" :class="{ on: b.bit === 1, changed: b.changed, none: b.bit == null }">
          <rect class="fb-box" :x="geo.x(b.j) + 1" :y="geo.yb" :width="geo.cw - 2" :height="geo.ch" rx="3" />
          <text v-if="b.bit != null" class="fb-digit" :x="geo.x(b.j) + geo.cw / 2" :y="geo.yb + geo.ch / 2" text-anchor="middle" dominant-baseline="central">{{ b.bit }}</text>
        </g>
        <!-- the leading digit is not stored: it stands outside the squares -->
        <text v-if="P" class="fb-lead" :x="geo.leadX" :y="geo.yb + geo.ch / 2" text-anchor="end" dominant-baseline="central">{{ P.lead }}.</text>
        <g v-for="b in byteGroups" :key="`y${b.b}`">
          <path class="fb-bracket" :d="`M${b.x0} ${geo.bytes}v5H${b.x1}v-5`" />
          <text class="fb-hex" :x="b.mid" :y="geo.bytes + 24" text-anchor="middle">{{ b.hex }}</text>
        </g>
        <template v-if="readings">
          <text class="fb-read" :x="groups[0].x0" :y="geo.read" text-anchor="start">{{ readings.sign }}</text>
          <text class="fb-read" :x="groups[1].mid" :y="geo.read" text-anchor="middle">{{ readings.power }}</text>
          <text class="fb-read" :x="groups[2].mid" :y="geo.read" text-anchor="middle">{{ readings.digits }}</text>
        </template>
        <g v-if="line">
          <line class="fb-line" :x1="geo.x0" :x2="geo.x1" :y1="line.y" :y2="line.y" />
          <g v-for="t in line.ticks" :key="t.id" :class="{ 'fb-here': t.here }">
            <line class="fb-tick" :x1="t.x" :x2="t.x" :y1="line.y - 6" :y2="line.y + 6" />
            <text class="fb-tick-text" :x="t.x" :y="t.y" text-anchor="middle">{{ t.text }}</text>
          </g>
          <template v-if="line.asked != null">
            <path class="fb-asked" :d="`M${line.asked} ${line.y - 2}l-5 -10h10z`" />
            <text class="fb-asked-text" :x="line.asked" :y="line.y - 17" text-anchor="middle">asked</text>
          </template>
        </g>
      </DemoPlot>
    </template>

    <template #controls>
      <label class="fb-field" :class="{ bad: fieldBad }">
        <span class="demo-label">number</span>
        <input
          v-model="field"
          class="fb-input"
          type="text"
          maxlength="24"
          inputmode="decimal"
          spellcheck="false"
          autocomplete="off"
          autocapitalize="off"
          @pointerdown.stop
          @keydown="onKey"
          @keyup.stop
          @blur="draft = null"
        >
      </label>
      <DemoButtons :buttons="presetButtons" :active="presetOn" @press="press" />
      <DemoButtons label="next float" :buttons="moveButtons" reset @press="press" @reset="draft = null; state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout>
        <template v-for="r in rows" :key="r.label">
          <div v-if="r.stack" class="fb-cell">
            <div class="demo-row-label fb-cell-label">{{ r.label }}</div>
            <div class="fb-cell-value" :class="r.tone ? `fb-tone-${r.tone}` : null">{{ r.value }}</div>
          </div>
          <template v-else>
            <span class="demo-row-label">{{ r.label }}</span>
            <span class="demo-row-value" :class="r.tone ? `fb-tone-${r.tone}` : null">{{ r.value }}</span>
          </template>
        </template>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with fb-. */
.fb svg text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; }
.fb-name { fill: var(--dim); font-size: var(--fig-tick-label); }
.fb-box { fill: var(--bg); stroke: var(--dim); stroke-width: 1.2; }
.fb-digit { fill: var(--dim); font-size: var(--fig-axis-label); font-family: var(--font-mono) !important; }
.fb-bit.on .fb-box { fill: var(--fg); stroke: var(--fg); }
.fb-bit.on .fb-digit { fill: var(--bg); font-weight: 700; }
.fb-bit.changed .fb-box { stroke: var(--c2); stroke-width: 2.2; }
.fb-bit.changed.on .fb-box { fill: var(--c2); }
.fb-bit.changed:not(.on) .fb-digit { fill: var(--c2); }
.fb-bit.none .fb-box { stroke-dasharray: 3 3; }
.fb-lead { fill: var(--dim); font-size: var(--fig-axis-label); font-family: var(--font-mono) !important; }
.fb-bracket { fill: none; stroke: var(--dim); stroke-width: 1; }
.fb-hex { fill: var(--fg); font-size: var(--fig-axis-label); font-family: var(--font-mono) !important; }
.fb-read { fill: var(--fg-2); font-size: var(--fig-tick-label); }
.fb-line, .fb-tick { stroke: var(--dim); stroke-width: 1.4; }
.fb-tick-text { fill: var(--dim); font-size: var(--fig-tick-label); }
.fb-here .fb-tick { stroke: var(--fg); stroke-width: 2.4; }
.fb-here .fb-tick-text { fill: var(--fg); }
.fb-asked { fill: var(--c1); }
.fb-asked-text { fill: var(--c1); font-size: var(--fig-tick-label); }

.fb-field { display: flex; align-items: baseline; gap: 0.5rem; min-width: 0; }
.fb-input {
  flex: 1 1 0;
  min-width: 0;
  font-family: var(--font-mono);
  font-size: inherit;                  /* the size of .demo-side */
  line-height: 1.25;
  color: var(--fg);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.12rem 0.5rem;
  user-select: text;
  -webkit-user-select: text;
}
.fb-input:focus { outline: none; border-color: var(--accent); }
.fb-field.bad .fb-input { border-color: var(--warn); color: var(--warn); }
.fb-cell { display: flex; flex-direction: column; min-width: 0; }
.fb-cell-label { line-height: 1.2; }   /* colour and size: the kit's demo-row-label */
.fb-cell-value { color: var(--fg); white-space: nowrap; }
.fb .fb-tone-warn { color: var(--warn); }
.fb .fb-tone-changed { color: var(--c2); }
</style>
