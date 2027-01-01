<!--
  FetchExecute — a toy processor that adds eight numbers: 17 numbered memory
  cells (eight numbers, eight ADD instructions, one STOP), a program counter,
  the instruction being read and one register. One press of "step" is one
  phase of the cycle: fetch, decode, execute.

    <FetchExecute src="p02_row" :register-bits="16" class="fig-fill mt-sm" />

  Props
    src            the data file (data2027/<src>.json, written by
                   figures/src/data2027/p2_02_inside_a_computer.py): values,
                   the eight numbers of cells 0–7 (the lengths in bytes of the
                   file's first eight rows)
    registerBits   the width of the register shown first: 16 (default) or 8
    syncId         a suffix for a second copy on one slide

  State: t, the ticks done (0 to 3 a number of instructions); clock, which of
  the four clock rates; bits, the register's width. Everything drawn follows
  from these, so the register can be switched to 8 bits at any tick: it then
  shows the running sum minus 256 once the sum passes 255, the carry out of
  its last bit lost (--warn). An instruction is one byte: 0001 and the cell's
  number for ADD, 0000 0000 for STOP, which costs no tick. The clock buttons
  change only the time printed. "run" plays the ticks that remain, in at most
  4 s, from the window that was pressed.

  Numbers checked (data2027/p02_row.json, p2.json first8_*, toy_cpu_*):
    cells 0–7       43, 44, 43, 42, 40, 42, 43, 43
    register        43, 87, 130, 172, 212, 254, 297, 340 after instructions 1 to 8
    8-bit register  43, 87, 130, 172, 212, 254, 41 (297 − 256), 84 (340 − 256)
    24 ticks        24 s at 1 tick a second, 24 ms at 1000, 24 µs at 1 million,
                    8 ns at 3 billion
    after 3 ticks   program counter 9, register 43; the first fetch reads cell 8,
                    0001 0000, "add the number in cell 0"
-->
<script setup>
import { computed, onBeforeUnmount, ref } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  registerBits: { type: Number, default: 16 },
  syncId: { type: String, default: '' },
})

const CLOCKS = [
  { id: 'c0', hz: 1, label: '1' },
  { id: 'c1', hz: 1e3, label: '1000' },
  { id: 'c2', hz: 1e6, label: '1 million' },
  { id: 'c3', hz: 3e9, label: '3 billion' },
]
const PHASES = ['fetch', 'decode', 'execute']

const data = useData(() => props.src)
const values = computed(() => data.value?.values ?? [])
const ready = computed(() => values.value.length > 0)
const n = computed(() => values.value.length)               // instructions that add
const lastTick = computed(() => 3 * n.value)

const state = useDemoSync(`FetchExecute${props.syncId}`, { t: 0, clock: 'c0', bits: props.registerBits === 8 ? 8 : 16 })
const t = computed(() => Math.max(0, Math.min(lastTick.value, state.t)))

// ---- where the machine is after t ticks ----
const done = computed(() => Math.floor(t.value / 3))        // instructions finished
const phase = computed(() => t.value % 3)                   // 0: between instructions, 1: fetched, 2: decoded
const stopped = computed(() => t.value >= lastTick.value)
const pc = computed(() => n.value + done.value)             // the cell the program counter names
const sumTrue = computed(() => values.value.slice(0, done.value).reduce((s, v) => s + v, 0))
const register = computed(() => sumTrue.value % 2 ** state.bits)
const lost = computed(() => sumTrue.value >= 2 ** state.bits)
const nibbles = (cell) => (cell < n.value + n.value ? ['0001', (cell - n.value).toString(2).padStart(4, '0')] : ['0000', '0000'])
const words = (cell) => (cell < 2 * n.value ? `add the number in cell ${cell - n.value}` : 'stop')
// the instruction in the box: the one being worked on, or the one just executed; STOP is read at no cost
const fetched = computed(() => (stopped.value || phase.value > 0 ? pc.value : done.value > 0 ? pc.value - 1 : null))
const decoded = computed(() => fetched.value != null && (phase.value !== 1 || stopped.value))
// the cell of numbers the instruction names, once it is decoded
const operand = computed(() => (stopped.value || !decoded.value ? null : fetched.value - n.value))
const phaseName = computed(() => (stopped.value ? 'stopped' : t.value === 0 ? 'ready' : PHASES[(phase.value + 2) % 3]))

// ---- controls ----
let timer = 0
const running = ref(false)
function stop() {
  if (timer) clearInterval(timer)
  timer = 0
  running.value = false
}
function step() {
  stop()
  if (!stopped.value) state.t = t.value + 1
}
function run() {
  if (running.value) { stop(); return }
  stop()
  if (stopped.value) state.t = 0
  if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { state.t = lastTick.value; return }
  running.value = true
  timer = setInterval(() => {
    if (stopped.value) { stop(); return }
    state.t = t.value + 1
    if (stopped.value) stop()
  }, Math.min(240, 3800 / Math.max(1, lastTick.value - t.value)))
}
onBeforeUnmount(stop)
function press(id) {
  if (id === 'step') step()
  else if (id === 'run') run()
  else if (id === 8 || id === 16) state.bits = id
  else state.clock = id
}
function reset() { stop(); state.$reset() }

// ---- the time at the chosen clock ----
const clock = computed(() => CLOCKS.find((c) => c.id === state.clock) ?? CLOCKS[0])
function timeText(seconds) {
  if (seconds === 0) return '0 s'
  const [unit, k] = seconds >= 1 ? ['s', 1] : seconds >= 1e-3 ? ['ms', 1e3] : seconds >= 1e-6 ? ['µs', 1e6] : ['ns', 1e9]
  return `${fmt(Number((seconds * k).toPrecision(2)))} ${unit}`
}

// ---- the drawing ----
const box = usePlotBox()
const geo = computed(() => {
  const k = n.value
  const cw = Math.max(30, Math.min(62, (box.w - 8) / (k + 1)))      // the program row has k + 1 cells
  const u = Math.max(0.7, Math.min(1.2, box.h / 318))
  const y = (v) => v * u + Math.max(0, (box.h - 318 * u) / 2)
  const left = Math.max(2, (box.w - (k + 1) * cw) / 2)
  return {
    cw, left,
    num1: y(16), row1: y(22), h1: 30,
    num2: y(78), row2: y(84), h2: 64,
    cpuTop: y(176),
    line1: y(204), line2: y(250), boxH: 34,
    regY: y(268),
  }
})
const dataCells = computed(() => values.value.map((v, i) => ({ i, v, x: geo.value.left + i * geo.value.cw, lit: operand.value === i })))
const progCells = computed(() => Array.from({ length: n.value + 1 }, (_, j) => {
  const cell = n.value + j
  return { cell, x: geo.value.left + j * geo.value.cw, text: j < n.value ? `ADD ${j}` : 'STOP', nib: nibbles(cell), lit: fetched.value === cell, next: pc.value === cell }
}))
const regBits = computed(() => {
  const k = state.bits
  const s = Math.min(20, (box.w - 190) / 16.6)
  const x0 = 96
  return {
    s,
    cells: Array.from({ length: k }, (_, j) => {
      const i = k - 1 - j
      const shift = 16 - k                              // an 8-bit register sits under the low byte
      return { i, bit: Math.floor(register.value / 2 ** i) % 2, x: x0 + (j + shift) * s + (j + shift >= 8 ? 8 : 0) }
    }),
    carryX: x0 + (16 - k) * s - s - 6,
    end: x0 + 16 * s + 8,
  }
})

const rows = computed(() => {
  const out = [
    { label: 'phase', value: phaseName.value },
    { wide: decoded.value ? words(fetched.value) : fetched.value != null ? 'a byte, not decoded yet' : 'no instruction read yet', tone: decoded.value ? '' : 'dim' },
    { label: 'register', value: fmt(register.value), tone: lost.value ? 'warn' : 'accent' },
  ]
  if (lost.value) out.push({ wide: `${fmt(sumTrue.value)} − ${fmt(2 ** state.bits)} = ${fmt(register.value)}: the carry is lost`, tone: 'warn' })
  out.push({ label: 'instructions done', value: `${done.value} of ${n.value}` })
  out.push({ label: 'ticks', value: fmt(t.value) })
  out.push({ label: 'time at this clock', value: timeText(t.value / clock.value.hz) })
  return out
})
const label = computed(() => `A toy processor after ${t.value} ticks: program counter ${pc.value}, register ${register.value}`)
</script>

<template>
  <DemoFrame class="fx" :ready="ready" instruction="Press step: one phase of the cycle a press.">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <!-- memory: cells 0–7 the numbers, cells 8–16 the program -->
        <g v-for="c in dataCells" :key="`d${c.i}`" class="fx-cell" :class="{ lit: c.lit }">
          <text class="fx-num" :x="c.x + geo.cw / 2" :y="geo.num1" text-anchor="middle">{{ c.i }}</text>
          <rect class="fx-box" :x="c.x + 1.5" :y="geo.row1" :width="geo.cw - 3" :height="geo.h1" rx="3" />
          <text class="fx-val" :x="c.x + geo.cw / 2" :y="geo.row1 + geo.h1 / 2" text-anchor="middle" dominant-baseline="central">{{ c.v }}</text>
        </g>
        <g v-for="c in progCells" :key="`p${c.cell}`" class="fx-cell" :class="{ lit: c.lit, next: c.next && !c.lit }">
          <text class="fx-num" :x="c.x + geo.cw / 2" :y="geo.num2" text-anchor="middle">{{ c.cell }}</text>
          <rect class="fx-box" :x="c.x + 1.5" :y="geo.row2" :width="geo.cw - 3" :height="geo.h2" rx="3" />
          <text class="fx-ins" :x="c.x + geo.cw / 2" :y="geo.row2 + 16" text-anchor="middle">{{ c.text }}</text>
          <text class="fx-nib" :x="c.x + geo.cw / 2" :y="geo.row2 + 37" text-anchor="middle">{{ c.nib[0] }}</text>
          <text class="fx-nib" :x="c.x + geo.cw / 2" :y="geo.row2 + 54" text-anchor="middle">{{ c.nib[1] }}</text>
        </g>

        <!-- the processor -->
        <path class="fx-rule" :d="`M2 ${geo.cpuTop}H${box.w - 2}`" />
        <text class="fx-name" x="4" :y="geo.line1 - 9">program counter</text>
        <rect class="fx-box fx-reg" x="4" :y="geo.line1" width="52" :height="geo.boxH" rx="3" />
        <text class="fx-val" x="30" :y="geo.line1 + geo.boxH / 2" text-anchor="middle" dominant-baseline="central">{{ pc }}</text>

        <text class="fx-name" x="136" :y="geo.line1 - 9">instruction</text>
        <rect class="fx-box fx-reg" x="136" :y="geo.line1" width="104" :height="geo.boxH" rx="3" />
        <text v-if="fetched != null" class="fx-nib" x="188" :y="geo.line1 + geo.boxH / 2" text-anchor="middle" dominant-baseline="central">{{ nibbles(fetched).join(' ') }}</text>
        <text v-if="decoded" class="fx-words" x="250" :y="geo.line1 + geo.boxH / 2" dominant-baseline="central">{{ words(fetched) }}</text>

        <g class="fx-phases">
          <text
            v-for="(name, i) in PHASES"
            :key="name"
            class="fx-phase"
            :class="{ on: !stopped && t > 0 && (phase + 2) % 3 === i }"
            :x="box.w - 4 - (2 - i) * 62"
            :y="geo.line1 - 9"
            text-anchor="end"
          >{{ name }}</text>
        </g>

        <text class="fx-name" x="4" :y="geo.regY + regBits.s / 2" dominant-baseline="central">register</text>
        <g v-for="b in regBits.cells" :key="`${state.bits}-${b.i}`" class="fx-bit" :class="{ on: b.bit }">
          <rect class="fx-bitbox" :x="b.x + 1" :y="geo.regY" :width="regBits.s - 2" :height="regBits.s" rx="2.5" />
          <text class="fx-bitdigit" :x="b.x + regBits.s / 2" :y="geo.regY + regBits.s / 2" text-anchor="middle" dominant-baseline="central">{{ b.bit }}</text>
        </g>
        <g v-if="lost" class="fx-lost">
          <rect class="fx-bitbox" :x="regBits.carryX + 1" :y="geo.regY" :width="regBits.s - 2" :height="regBits.s" rx="2.5" />
          <text class="fx-bitdigit" :x="regBits.carryX + regBits.s / 2" :y="geo.regY + regBits.s / 2" text-anchor="middle" dominant-baseline="central">1</text>
        </g>
        <text class="fx-regval" :class="{ lost }" :x="regBits.end + 6" :y="geo.regY + regBits.s / 2" dominant-baseline="central">= {{ fmt(register) }}</text>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="[{ id: 'step', label: 'step', disabled: stopped }, { id: 'run', label: 'run' }]" :active="running ? 'run' : null" @press="press" />
      <DemoButtons label="ticks a second" :buttons="CLOCKS" :active="state.clock" @press="press" />
      <DemoButtons label="register" :buttons="[{ id: 16, label: '16 bits' }, { id: 8, label: '8 bits' }]" :active="state.bits" reset @press="press" @reset="reset" />
    </template>

    <template #readout>
      <DemoReadout :rows="rows" />
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with fx-. */
.fx svg text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; }
.fx-num { fill: var(--dim); font-size: var(--fig-tick-label); }
.fx-box { fill: var(--bg); stroke: var(--hair-strong); stroke-width: 1.2; }
.fx-val { fill: var(--fg); font-size: var(--fig-axis-label); }
.fx-ins { fill: var(--fg); font-size: var(--fig-tick-label); }
.fx-nib { fill: var(--fg-2); font-size: var(--fig-tick-label); font-family: var(--font-mono) !important; }
.fx-name { fill: var(--dim); font-size: var(--fig-tick-label); }
.fx-cell.lit .fx-box { stroke: var(--demo-c1); stroke-width: 2; fill: color-mix(in srgb, var(--demo-c1) 16%, var(--bg)); }
.fx-cell.next .fx-box { stroke: var(--fg); }
.fx-rule { fill: none; stroke: var(--hair-strong); stroke-width: 1; }
.fx-reg { stroke: var(--fg); }
.fx-words { fill: var(--fg); font-size: var(--fig-axis-label); }
.fx-phase { fill: var(--dim); font-size: var(--fig-tick-label); }
.fx-phase.on { fill: var(--demo-c1); font-weight: 700; }
.fx-bitbox { fill: var(--bg); stroke: var(--dim); stroke-width: 1.2; }
.fx-bitdigit { fill: var(--dim); font-size: var(--fig-tick-label); font-family: var(--font-mono) !important; }
.fx-bit.on .fx-bitbox { fill: var(--fg); stroke: var(--fg); }
.fx-bit.on .fx-bitdigit { fill: var(--bg); font-weight: 700; }
.fx-lost .fx-bitbox { fill: none; stroke: var(--warn); stroke-dasharray: 3 3; }
.fx-lost .fx-bitdigit { fill: var(--warn); font-weight: 700; }
.fx-regval { fill: var(--fg); font-size: var(--fig-axis-label); }
.fx-regval.lost { fill: var(--warn); }
</style>
