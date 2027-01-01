<!--
  BitBulbs — one byte as eight bulbs, each worth its place value; a click
  switches a bulb and the number follows; "+1" counts on by one, so the bulbs
  that are on go out and the next place opens (7 = 0111, 8 = 1000). It is off
  when every bulb is on. With 16 or 32 bits the row grows by
  whole bytes; a bracket from each byte to the right end of the row carries
  the bits it spans and the count of their patterns.

    <BitBulbs readouts="binary,decimal" class="fig-fill mt-sm" />                  a demo slide
    <BitBulbs static :start="97" :accent="32" readouts="binary,decimal,hex,character" />
                                                                                   a picture, no controls

  Props
    readouts   which rows the readout has, in this order: binary, decimal, hex,
               character, patterns (a list or "a,b"). A demo always ends with
               "patterns"; binary, hex and character are rows of one byte only.
    start      the number shown first, 0 to 255 (default 0)
    bits       the bulbs shown first: 8, 16 or 32 (default 8)
    static     no controls, no instruction line, no state: the bulbs and the
               readout side by side, 5.6rem high (a recall or a comparison).
               First in a `grid-side` it takes the wide column, as a figure does
    accent     the place value (or values) of the bulb drawn in the accent
               colour: 32 on the slide where `a` is `A` with one more bulb
    src        the file with the names of the ASCII codes that draw nothing
               (default "p01_ascii", written by figures/src/data2027/p1_*.py);
               read only when the character row meets such a code
    syncId     a suffix for a second copy on one demo slide

  Draws (SVG): a lit bulb in --fg with its digit 1, an unlit one outlined in
  --dim with 0; under one byte the place values 128 … 1 and the sum of the lit
  ones ("64 + 1 = 65"); under 16 or 32 bulbs one bracket a byte, each a row
  lower and a byte longer than the one before, from that byte to the right
  end: under it, at its middle, the bits it spans and their patterns. The
  character row: codes 33 to 126 as the character, 0 to 32 and 127 by name in
  --dim, 128 to 255 "not ASCII".

  Numbers checked (brief P1, 3.2; data2027/p1.json bits.*, text.A, text.a):
    5 = 00000101      65 = 01000001 = hex 41 = A (64 + 1)
    97 = 01100001 = hex 61 = a (64 + 32 + 1)       50 = 00110010 = hex 32 = 2
    7 + 1 = 8 = 00001000      31 = 00011111 (16 + 8 + 4 + 2 + 1), + 1 = 32 = 00100000
    49 = 00110001 (32 + 16 + 1)    215 = 11010111 = hex D7    255 = 11111111 = hex FF
    0 = NUL, 10 = LF, 32 = SP, 127 = DEL (p01_ascii.json)
    patterns: 2⁸ = 256, 2¹⁶ = 65 536, 2²⁴ = 16 777 216, 2³² = 4 294 967 296
-->
<script setup>
import { computed, h, reactive } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  readouts: { type: [String, Array], default: 'binary,decimal' },
  start: { type: Number, default: 0 },
  bits: { type: Number, default: 8 },
  static: { type: Boolean, default: false },
  accent: { type: [Number, Array], default: null },
  src: { type: String, default: 'p01_ascii' },
  syncId: { type: String, default: '' },
})

const opening = { bits: [8, 16, 32].includes(props.bits) ? props.bits : 8, value: Math.min(255, Math.max(0, Math.round(props.start))) }
const state = props.static ? reactive(opening) : useDemoSync(`BitBulbs${props.syncId}`, opening)

const isStatic = props.static
const n = computed(() => state.bits)
const isOn = (i) => Math.floor(state.value / 2 ** i) % 2 === 1
function toggle(i) { state.value += isOn(i) ? -(2 ** i) : 2 ** i }
function addOne() { if (state.value < 2 ** state.bits - 1) state.value += 1 }
function setBits(k) {
  state.bits = k
  state.value %= 2 ** k                              // the bulbs that leave are switched off
}

const wanted = computed(() => (Array.isArray(props.readouts) ? props.readouts : String(props.readouts).split(',')).map((s) => String(s).trim()).filter(Boolean))
const accents = computed(() => (props.accent == null ? [] : [].concat(props.accent)))

// The names of the codes that draw nothing: asked for only when one is shown.
const nameless = computed(() => state.bits === 8 && wanted.value.includes('character') && (state.value <= 32 || state.value === 127))
const names = useData(() => (nameless.value ? props.src : ''))

const SUP = ['⁰', '¹', '²', '³', '⁴', '⁵', '⁶', '⁷', '⁸', '⁹']
const power = (k) => `2${String(k).split('').map((c) => SUP[c]).join('')}`

const rows = computed(() => {
  const v = state.value
  const byte = state.bits === 8
  const out = []
  for (const id of wanted.value) {
    if (id === 'binary' && byte) out.push({ id, label: 'binary', value: v.toString(2).padStart(8, '0'), mono: true })
    else if (id === 'decimal') out.push({ id, label: 'decimal', value: fmt(v) })
    else if (id === 'hex' && byte) out.push({ id, label: 'hex', value: v.toString(16).toUpperCase().padStart(2, '0'), mono: true })
    else if (id === 'character' && byte) {
      if (v > 127) out.push({ id, label: 'character', value: 'not ASCII', dim: true })
      else if (v <= 32 || v === 127) out.push({ id, label: 'character', value: names.value?.names?.[v] ?? '', dim: true })
      else out.push({ id, label: 'character', value: String.fromCharCode(v), mono: true })
    }
  }
  if (!props.static || wanted.value.includes('patterns')) out.push({ id: 'patterns', label: 'patterns', value: `${power(state.bits)} = ${fmt(2 ** state.bits)}` })
  return out
})

// ---- the drawing: bulbs from the highest place (left) to 1 (right), a gap between bytes ----
const box = usePlotBox()
const GAP = 14
const LEVEL = 34                                      // a bracket and its line of text, px
const geo = computed(() => {
  const { w, h } = box
  const k = n.value
  const groups = k / 8
  const under = k === 8 ? (props.static ? 24 : 54) : groups * LEVEL   // place values (+ the sum line), or a bracket a byte
  const p = Math.min(76, (w - 8 - (groups - 1) * GAP) / k)
  const r = Math.max(3, Math.min(0.36 * p, 28, (h - under - 6) / 2.8))
  const left = (w - (k * p + (groups - 1) * GAP)) / 2
  const top = Math.max(0, (h - (2.8 * r + under)) / 2)
  const cy = top + 1.3 * r
  const foot = cy + 1.5 * r                           // under the bulb's base
  const x = (i) => { const j = k - 1 - i; return left + j * p + Math.floor(j / 8) * GAP + p / 2 }
  return { p, r, cy, foot, x }
})
const bulbs = computed(() => {
  const g = geo.value
  return Array.from({ length: n.value }, (_, j) => {
    const i = n.value - 1 - j
    return { i, x: g.x(i), on: isOn(i), accent: accents.value.includes(2 ** i), place: 2 ** i }
  })
})
const byteGroups = computed(() => {
  const g = geo.value
  const x1 = g.x(0) + g.p * 0.42                      // every bracket ends at the place 1
  return Array.from({ length: n.value / 8 }, (_, b) => {
    const x0 = g.x(8 * b + 7) - g.p * 0.42
    return { b, x0, x1, y: g.foot + 4 + b * LEVEL, mid: (x0 + x1) / 2, bits: 8 * (b + 1), patterns: fmt(2 ** (8 * (b + 1))) }
  })
})
const sumLine = computed(() => {
  const lit = bulbs.value.filter((b) => b.on).map((b) => b.place)
  return lit.length > 1 ? `${lit.join(' + ')} = ${fmt(state.value)}` : ''   // one bulb or none: the readout says it
})
const label = computed(() => `${n.value} bulbs, the number ${fmt(state.value)}`)

function press(pt) {
  if (props.static) return
  const g = geo.value
  if (Math.abs(pt.y - g.cy) > g.r * 1.7) return
  let best = null
  for (const b of bulbs.value) if (best == null || Math.abs(pt.x - b.x) < Math.abs(pt.x - best.x)) best = b
  if (best && Math.abs(pt.x - best.x) <= g.p / 2) toggle(best.i)
}

// One template for both forms: the demo's frame, or the bulbs and the readout side by side.
const Shell = (p, { slots }) => (p.static
  ? h('div', { class: 'bb-static' }, [slots.plot?.(), slots.readout?.()])
  : h(DemoFrame, { class: 'bb', instruction: 'Click a bulb to switch it; +1 counts on by one.' }, slots))
Shell.props = ['static']
</script>

<template>
  <Shell :static="isStatic">
    <template #plot>
      <DemoPlot :box="box" plain :interactive="!isStatic" :label="label" @press="press">
        <g v-for="b in bulbs" :key="`${n}-${b.i}`" class="bb-bulb" :class="{ on: b.on, accent: b.accent && b.on }">
          <circle v-if="b.on" class="bb-halo" :cx="b.x" :cy="geo.cy" :r="geo.r * 1.3" />
          <rect class="bb-base" :x="b.x - geo.r * 0.36" :y="geo.cy + geo.r * 0.9" :width="geo.r * 0.72" :height="geo.r * 0.5" :rx="geo.r * 0.1" />
          <circle class="bb-glass" :cx="b.x" :cy="geo.cy" :r="geo.r" />
          <text v-if="geo.r >= 12" class="bb-digit" :x="b.x" :y="geo.cy" text-anchor="middle" dominant-baseline="central">{{ b.on ? 1 : 0 }}</text>
          <text v-if="n === 8 && geo.p >= 30" class="bb-place" :x="b.x" :y="geo.foot + 17" text-anchor="middle">{{ b.place }}</text>
        </g>
        <text v-if="n === 8 && !isStatic && sumLine" class="bb-sum" :x="box.w / 2" :y="geo.foot + 47" text-anchor="middle">{{ sumLine }}</text>
        <template v-if="n > 8">
          <g v-for="g in byteGroups" :key="`g${g.b}`">
            <path class="bb-bracket" :d="`M${g.x0} ${g.y}v5H${g.x1}v-5`" />
            <text class="bb-count-label" :x="g.mid" :y="g.y + 22" text-anchor="middle">{{ g.bits }} bits<tspan class="bb-count" dx="8">{{ g.patterns }}</tspan></text>
          </g>
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons
        :buttons="[{ id: 8, label: '8 bits' }, { id: 16, label: '16 bits' }, { id: 32, label: '32 bits' }]"
        :active="state.bits"
        @press="setBits"
      />
      <DemoButtons
        :buttons="[{ id: 'plus1', label: '+1', title: 'the next number', disabled: state.value >= 2 ** state.bits - 1 }]"
        reset
        @press="addOne"
        @reset="state.$reset()"
      />
    </template>
    <template #readout>
      <DemoReadout>
        <template v-for="r in rows" :key="r.id">
          <span class="demo-row-label">{{ r.label }}</span>
          <span class="demo-row-value" :class="{ 'bb-mono': r.mono, 'demo-tone-dim': r.dim }">{{ r.value }}</span>
        </template>
      </DemoReadout>
    </template>
  </Shell>
</template>

<style>
/* Not scoped: the static form's wrapper is made in the script. Every class starts with bb-. */
.bb-static {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(9.5rem, auto);
  align-items: center;
  gap: 1.5rem;
  height: 5.6rem;
  min-width: 0;
  color: var(--fg);
  font-family: var(--font-sans);
  font-size: 0.95rem;
  line-height: 1.3;
  font-variant-numeric: tabular-nums;
}
.bb-static .demo-plot { align-self: stretch; }
/* First in a `grid-side`, the bulbs take the wide column, as a figure does. */
.grid-side:has(> .bb-static:first-child) { grid-template-columns: minmax(0, 2.1fr) minmax(0, 1fr); }
.bb-static .demo-readout { border-top: none; padding-top: 0; }
.bb-mono { font-family: var(--font-mono); letter-spacing: 0.02em; }

.bb-bulb text,
.bb-sum,
.bb-count,
.bb-count-label { font-family: var(--font-sans); font-variant-numeric: tabular-nums; }
.bb-glass { fill: var(--bg); stroke: var(--dim); stroke-width: 1.5; }
.bb-base { fill: var(--dim); }
.bb-halo { fill: var(--fg); opacity: 0.14; }
.bb-digit { fill: var(--dim); font-size: var(--fig-axis-label); pointer-events: none; }
.bb-place { fill: var(--dim); font-size: var(--fig-axis-label); }
.bb-bulb.on .bb-glass { fill: var(--fg); stroke: var(--fg); }
.bb-bulb.on .bb-digit { fill: var(--bg); font-weight: 700; }
.bb-bulb.on .bb-place { fill: var(--fg); }
.bb-bulb.accent .bb-glass { fill: var(--accent); stroke: var(--accent); }
.bb-bulb.accent .bb-halo { fill: var(--accent); opacity: 0.2; }
.bb-bulb.accent .bb-place { fill: var(--accent); }
.bb-sum { fill: var(--fg-2); font-size: var(--fig-axis-label); }
.bb-bracket { fill: none; stroke: var(--dim); stroke-width: 1; }
.bb-count-label { fill: var(--dim); font-size: var(--fig-tick-label); }
.bb-count { fill: var(--fg); font-size: var(--fig-tick-label); }
</style>
