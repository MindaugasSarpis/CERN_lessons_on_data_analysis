<!--
  GateAdder — a full adder drawn gate by gate, then eight of them in a chain
  that adds two bytes, with the carry moving one column a step.

    <GateAdder src="p02_adder" mode="full" class="fig-fill mt-sm" />

  Props
    src      the data file (data2027/<src>.json, written by
             figures/src/data2027/p2_02_inside_a_computer.py): width (8) and
             presets, the sums offered as buttons ({ a, b, expect })
    mode     the view shown first: "full" (one full adder) or "chain"
    signed   adds the signed reading of the sum to the chain's readout
    syncId   a suffix for a second copy on one slide

  Full adder: two half adders (XOR and AND each) and an OR, in the shapes of
  viz_p02_gate_*.svg; a wire carrying 1 is in --c1, one carrying 0 in --dim.
  Click A, B or the carry in; the row of the truth table for these three
  inputs is lit. Chain: eight blocks, the ones at the right; click a bit of A
  or B, or pick a sum. A sum is shown settled; "step" starts again from no
  carries and moves them one column a press, "run" plays the rest. While
  carries are still to move the sum row is in --dim and has no decimal. A
  carry that leaves the last block is in --warn.

  Every output is computed through the gates (p02/adder.js). Checked against
  data2027/p02_adder.json and p2.json (add_*_in_8bits, full_adder_1_1_1):
    1 + 1 + 1    sum 1, carry 1 ("11"), row 8 of the table
    7 + 1        00000111 + 00000001 = 00001000 = 8, 3 carry moves
                 (after 0, 1, 2 moves: 00000110, 00000100, 00000000)
    127 + 1      01111111 + 00000001 = 10000000 = 128, 7 moves
    255 + 1      11111111 + 00000001 = 00000000, 8 moves, carry out 1
    all 65 536 pairs of bytes give a + b through the gates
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
import { bitsOf, chain, fullAdder, movesToSettle, valueOf } from './p02/adder.js'

const props = defineProps({
  src: { type: String, required: true },
  mode: { type: String, default: 'full' },
  signed: { type: Boolean, default: false },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!data.value)
const width = computed(() => data.value?.width ?? 8)
const presets = computed(() => data.value?.presets ?? [])

// a, b, cin: the three inputs of the full adder; A, B: the two numbers of the chain; k: carry moves applied
const state = useDemoSync(`GateAdder${props.syncId}`, { mode: props.mode === 'chain' ? 'chain' : 'full', a: 0, b: 0, cin: 0, A: 0, B: 0, k: 0 })
const isChain = computed(() => state.mode === 'chain')

// ---- the full adder ----------------------------------------------------------------------------
const fa = computed(() => fullAdder(state.a, state.b, state.cin))
const tableRows = computed(() => {
  const out = []
  for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) for (let c = 0; c < 2; c++) {
    const r = fullAdder(a, b, c)
    out.push({ cells: [a, b, c, r.carry, r.sum], on: a === state.a && b === state.b && c === state.cin })
  }
  return out
})
function flip(id) { state[id] = state[id] ? 0 : 1 }

// ---- the chain ---------------------------------------------------------------------------------
const ch = computed(() => chain(state.A, state.B, width.value, state.k))
const binary = (bits) => bits.slice().reverse().join('')
function setNumbers(A, B) {
  stop()
  state.A = A
  state.B = B
  state.k = movesToSettle(A, B, width.value)          // a new sum is shown settled
}
function flipBit(which, i) {
  const v = state[which]
  const next = bitsOf(v, width.value)[i] ? v - 2 ** i : v + 2 ** i
  if (which === 'A') setNumbers(next, state.B)
  else setNumbers(state.A, next)
}
const presetButtons = computed(() => presets.value.map((p, i) => ({ id: `p${i}`, label: `${fmt(p.a)} + ${fmt(p.b)}` })))
const presetOn = computed(() => presets.value.map((p, i) => (p.a === state.A && p.b === state.B ? `p${i}` : null)).filter(Boolean))

// "run": the remaining moves, played from the window that was pressed (the other follows the state)
let timer = 0
const running = ref(false)
function stop() {
  if (timer) clearInterval(timer)
  timer = 0
  running.value = false
}
function step() {
  stop()
  const { needed, done } = ch.value
  if (needed) state.k = done >= needed ? 1 : done + 1
}
function run() {
  const { needed, done } = ch.value
  stop()
  if (!needed) return
  if (done >= needed) state.k = 0
  if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { state.k = needed; return }
  running.value = true
  timer = setInterval(() => {
    if (ch.value.settled) { stop(); return }
    state.k = ch.value.done + 1
    if (ch.value.settled) stop()
  }, Math.min(400, 3200 / needed))
}
onBeforeUnmount(stop)

function press(id) {
  if (id === 'full' || id === 'chain') { stop(); state.mode = id; return }
  if (id === 'step') { step(); return }
  if (id === 'run') { run(); return }
  const p = presets.value[Number(String(id).slice(1))]
  if (p) setNumbers(p.a, p.b)
}
function reset() { stop(); state.$reset() }

// ---- the drawing: the full adder -----------------------------------------------------------------
const box = usePlotBox()
const K = 0.5523                                    // a quarter circle as one Bézier curve
const GW = 58
const GH = 44
const PIN = 10                                      // an input above or below the gate's middle
const TABLE = { w: 196, cols: [14, 40, 80, 126, 170], heads: ['A', 'B', 'in', 'carry', 'sum'] }

// The circuit in its own units (465 × 285), then scaled to the room left of the table.
const C = {
  W: 465, H: 285,
  inA: [28, 46], inB: [28, 106], inC: [28, 236],
  x1: [130, 76], a1: [130, 186], x2: [270, 86], a2: [270, 176], or: [345, 246],
  sum: [440, 86], carry: [440, 246],
}
const fgeo = computed(() => {
  const wide = Math.max(1, box.w - TABLE.w - 14)
  const s = Math.max(0.4, Math.min(1.3, wide / C.W, (box.h - 4) / C.H))
  const ox = (wide - C.W * s) / 2
  const oy = (box.h - C.H * s) / 2
  return { s, X: (x) => ox + x * s, Y: (y) => oy + y * s, tx: box.w - TABLE.w }
})
const r1 = (v) => Math.round(v * 10) / 10

// The body of a gate with its left edge at x and its middle at y (the shapes of figures/src/p02_figures.py).
function gate(kind, [x, mid]) {
  const { s, X, Y } = fgeo.value
  const w = GW * s
  const h = GH * s
  const x0 = X(x)
  const y0 = Y(mid) - h / 2
  const m = Y(mid)
  const p = (a, b) => `${r1(a)} ${r1(b)}`
  let d
  let back = ''
  if (kind === 'AND') {
    const r = h / 2
    const xr = x0 + w - r
    d = `M${p(x0, y0)}L${p(xr, y0)}C${p(xr + K * r, y0)} ${p(x0 + w, m - K * r)} ${p(x0 + w, m)}C${p(x0 + w, m + K * r)} ${p(xr + K * r, y0 + h)} ${p(xr, y0 + h)}L${p(x0, y0 + h)}Z`
  } else {
    const c = 0.24 * w
    const off = kind === 'XOR' ? 8 * s : 0
    const xb = x0 + off
    const wb = w - off
    d = `M${p(xb, y0)}C${p(xb + 0.45 * wb, y0)} ${p(xb + 0.8 * wb, y0 + 0.14 * h)} ${p(x0 + w, m)}C${p(xb + 0.8 * wb, y0 + 0.86 * h)} ${p(xb + 0.45 * wb, y0 + h)} ${p(xb, y0 + h)}Q${p(xb + c, m)} ${p(xb, y0)}Z`
    if (kind === 'XOR') back = `M${p(x0, y0)}Q${p(x0 + c, m)} ${p(x0, y0 + h)}`
  }
  return { kind, d, back, nx: x0 + (kind === 'AND' ? 0.45 : kind === 'XOR' ? 0.57 : 0.5) * w, ny: m }
}
const gates = computed(() => [gate('XOR', C.x1), gate('AND', C.a1), gate('XOR', C.x2), gate('AND', C.a2), gate('OR', C.or)])
// A gate's name follows its gate below the scale at which "XOR" fills its body (a narrow plot, as on a stage deck).
const NAME_FITS = 0.82
const nameSize = computed(() => (fgeo.value.s < NAME_FITS ? `calc(var(--fig-tick-label) * ${r1(fgeo.value.s / NAME_FITS * 100) / 100})` : null))

// Wires: corner points in the circuit's units; `v` is the bit the wire carries.
const pinIn = (g, up, curved) => [g[0] + (curved ? 4 : 0), g[1] + (up ? -PIN : PIN)]
const pinOut = (g) => [g[0] + GW, g[1]]
const wires = computed(() => {
  const { a, b, cin } = state
  const { s1, c1, sum, c2, carry } = fa.value
  const E = 15                                       // half a switch
  const list = [
    { v: a, pts: [[C.inA[0] + E, C.inA[1]], [105, C.inA[1]], [105, C.x1[1] - PIN], pinIn(C.x1, true, true)] },
    { v: a, pts: [[80, C.inA[1]], [80, C.a1[1] + PIN], pinIn(C.a1, false)], dot: [80, C.inA[1]] },
    { v: b, pts: [[C.inB[0] + E, C.inB[1]], [112, C.inB[1]], [112, C.x1[1] + PIN], pinIn(C.x1, false, true)] },
    { v: b, pts: [[95, C.inB[1]], [95, C.a1[1] - PIN], pinIn(C.a1, true)], dot: [95, C.inB[1]] },
    { v: s1, pts: [pinOut(C.x1), pinIn(C.x2, true, true)] },
    { v: s1, pts: [[215, C.x1[1]], [215, C.a2[1] - PIN], pinIn(C.a2, true)], dot: [215, C.x1[1]] },
    { v: cin, pts: [[C.inC[0] + E, C.inC[1]], [240, C.inC[1]], [240, C.x2[1] + PIN], pinIn(C.x2, false, true)] },
    { v: cin, pts: [[240, C.a2[1] + PIN], pinIn(C.a2, false)], dot: [240, C.a2[1] + PIN] },
    { v: c1, pts: [pinOut(C.a1), [200, C.a1[1]], [200, C.or[1] + PIN], pinIn(C.or, false, true)] },
    { v: c2, pts: [pinOut(C.a2), [336, C.a2[1]], [336, C.or[1] - PIN], pinIn(C.or, true, true)] },
    { v: sum, pts: [pinOut(C.x2), [C.sum[0] - E, C.sum[1]]] },
    { v: carry, pts: [pinOut(C.or), [C.carry[0] - E, C.carry[1]]] },
  ]
  const { X, Y } = fgeo.value
  return list
    .map((w) => ({ v: w.v, d: w.pts.map(([x, y], i) => `${i ? 'L' : 'M'}${r1(X(x))} ${r1(Y(y))}`).join(''), dot: w.dot ? [X(w.dot[0]), Y(w.dot[1])] : null }))
    .sort((p, q) => p.v - q.v)                       // the wires carrying 1 lie on top
})
const SW = 30
const pads = computed(() => {
  const { s, X, Y } = fgeo.value
  const size = Math.max(22, SW * s)
  // hw: the width of the pad with its name ("carry in" is wider than the square), for the rectangle that takes the click
  const at = ([x, y], id, label, v, live) => ({ id, label, v, live, x: X(x) - size / 2, y: Y(y) - size / 2, cx: X(x), cy: Y(y), size, hw: Math.max(size, label.length * 7.5 + 2) })
  return [
    at(C.inA, 'a', 'A', state.a, true),
    at(C.inB, 'b', 'B', state.b, true),
    at(C.inC, 'cin', 'carry in', state.cin, true),
    at(C.sum, 'sum', 'sum', fa.value.sum, false),
    at(C.carry, 'carry', 'carry', fa.value.carry, false),
  ]
})
const table = computed(() => {
  const rh = Math.max(18, Math.min(30, (box.h - 12) / 9.4))
  const top = (box.h - rh * 9.4) / 2
  return { rh, top, x: fgeo.value.tx, rows: tableRows.value.map((r, i) => ({ ...r, y: top + rh * (1.4 + i) })) }
})

// ---- the drawing: the chain ------------------------------------------------------------------------
const cgeo = computed(() => {
  const n = width.value
  const L = 66
  const R = 30
  const p = Math.max(20, (box.w - L - R) / n)
  const sq = Math.max(16, Math.min(28, p * 0.42))
  const u = Math.max(0.6, Math.min(1.25, box.h / 262))   // the rows spread to the height there is
  const top = Math.max(0, (box.h - 262 * u) / 2)
  const y = (v) => top + v * u
  return {
    n, p, sq, L,
    cx: (i) => L + (n - 1 - i + 0.5) * p,
    places: y(20), a: y(46), b: y(88), blockTop: y(128), blockBot: y(128) + 44, mid: y(128) + 22, sum: y(128) + 44 + 34 * u + sq / 2,
    bw: Math.min(42, p * 0.64), off: Math.min(9, p * 0.14),
  }
})
const columns = computed(() => {
  const g = cgeo.value
  const c = ch.value
  return Array.from({ length: g.n }, (_, j) => {
    const i = g.n - 1 - j                              // from the highest place (left) to the ones
    const x = g.cx(i)
    return { i, x, place: 2 ** i, a: c.a[i], b: c.b[i], sum: c.sum[i], cin: c.carries[i], cout: c.carries[i + 1], xa: x - g.off, xb: x + g.off }
  })
})
const sumValue = computed(() => valueOf(ch.value.sum))
const signedValue = computed(() => (sumValue.value >= 2 ** (width.value - 1) ? sumValue.value - 2 ** width.value : sumValue.value))

const instruction = computed(() => (isChain.value ? 'Click a bit of A or B; step moves the carries one column.' : 'Click A, B or the carry in to switch it.'))
const label = computed(() => (isChain.value
  ? `Eight full adders: ${binary(ch.value.a)} + ${binary(ch.value.b)} = ${binary(ch.value.sum)}, carry out ${ch.value.carryOut}`
  : `A full adder: A ${state.a}, B ${state.b}, carry in ${state.cin}: sum ${fa.value.sum}, carry ${fa.value.carry}`))
</script>

<template>
  <DemoFrame class="ga" :ready="ready" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <!-- one full adder -->
        <template v-if="!isChain">
          <path v-for="(w, i) in wires" :key="`w${i}`" class="ga-wire" :class="{ on: w.v }" :d="w.d" />
          <template v-for="(w, i) in wires" :key="`d${i}`">
            <circle v-if="w.dot" class="ga-dot" :class="{ on: w.v }" :cx="w.dot[0]" :cy="w.dot[1]" r="3.2" />
          </template>
          <g v-for="(g, i) in gates" :key="`g${i}`">
            <path class="ga-gate" :d="g.d" />
            <path v-if="g.back" class="ga-gate-back" :d="g.back" />
            <text class="ga-name" :x="g.nx" :y="g.ny" :style="nameSize ? { fontSize: nameSize } : null" text-anchor="middle" dominant-baseline="central">{{ g.kind }}</text>
          </g>
          <g
            v-for="p in pads"
            :key="p.id"
            class="ga-pad"
            :class="{ on: p.v, live: p.live }"
            :data-demo-button="p.live ? p.id : null"
            @pointerdown.stop
            @mousedown.prevent
            @click="p.live && flip(p.id)"
          >
            <!-- the whole pad takes the click, its name included: the middle of "carry in" over its square lies right of a small square -->
            <rect v-if="p.live" class="ga-hit" :x="p.x - 2" :y="p.y - 18" :width="p.hw + 4" :height="p.size + 20" />
            <text class="ga-pad-label" :x="p.live ? p.x : p.x + p.size" :y="p.y - 7" :text-anchor="p.live ? 'start' : 'end'">{{ p.label }}</text>
            <rect class="ga-box" :x="p.x" :y="p.y" :width="p.size" :height="p.size" rx="4" />
            <text class="ga-digit" :x="p.cx" :y="p.cy" text-anchor="middle" dominant-baseline="central">{{ p.v }}</text>
          </g>
          <!-- the truth table -->
          <g class="ga-table">
            <text v-for="(hd, c) in TABLE.heads" :key="`h${c}`" class="ga-th" :x="table.x + TABLE.cols[c]" :y="table.top + table.rh * 0.7" text-anchor="middle">{{ hd }}</text>
            <path class="ga-rule" :d="`M${table.x - 2} ${table.top + table.rh}H${table.x + TABLE.w - 4}M${table.x + 103} ${table.top + 4}V${table.top + table.rh * 9.2}`" />
            <g v-for="(r, i) in table.rows" :key="`r${i}`" class="ga-tr" :class="{ on: r.on }">
              <rect v-if="r.on" class="ga-tr-lit" :x="table.x - 2" :y="r.y - table.rh / 2 + 1" :width="TABLE.w - 2" :height="table.rh - 2" rx="3" />
              <text v-for="(v, c) in r.cells" :key="c" class="ga-td" :x="table.x + TABLE.cols[c]" :y="r.y" text-anchor="middle" dominant-baseline="central">{{ v }}</text>
            </g>
          </g>
        </template>

        <!-- eight in a chain -->
        <template v-else>
          <text class="ga-row-label" :x="cgeo.L - 12" :y="cgeo.a" text-anchor="end" dominant-baseline="central">A</text>
          <text class="ga-row-label" :x="cgeo.L - 12" :y="cgeo.b" text-anchor="end" dominant-baseline="central">B</text>
          <text class="ga-row-label" :x="cgeo.L - 12" :y="cgeo.sum" text-anchor="end" dominant-baseline="central">sum</text>
          <g v-for="c in columns" :key="`c${c.i}`">
            <text class="ga-place" :x="c.x" :y="cgeo.places" text-anchor="middle">{{ c.place }}</text>
            <!-- the wires: A and B into the block, the sum out of it, the carry to the left -->
            <path class="ga-wire" :class="{ on: c.a }" :d="`M${r1(c.xa - cgeo.sq / 2 + 3)} ${r1(cgeo.a)}V${r1(cgeo.blockTop)}`" />
            <path class="ga-wire" :class="{ on: c.b }" :d="`M${r1(c.xb + cgeo.sq / 2 - 3)} ${r1(cgeo.b)}V${r1(cgeo.blockTop)}`" />
            <path class="ga-wire" :class="{ on: c.sum }" :d="`M${r1(c.x)} ${r1(cgeo.blockBot)}V${r1(cgeo.sum)}`" />
            <path
              class="ga-wire ga-carry"
              :class="{ on: c.cout, out: c.i === cgeo.n - 1 }"
              :d="`M${r1(c.x - cgeo.bw / 2)} ${r1(cgeo.mid)}H${r1(c.i === cgeo.n - 1 ? 30 : c.x - cgeo.p + cgeo.bw / 2)}`"
            />
            <text v-if="c.cout && c.i < cgeo.n - 1" class="ga-carry-digit" :x="c.x - cgeo.p / 2" :y="cgeo.mid - 7" text-anchor="middle">1</text>
            <rect class="ga-block" :x="c.x - cgeo.bw / 2" :y="cgeo.blockTop" :width="cgeo.bw" height="44" rx="6" />
            <text class="ga-plus" :x="c.x" :y="cgeo.mid" text-anchor="middle" dominant-baseline="central">+</text>
            <g
              v-for="row in ['A', 'B']"
              :key="row"
              class="ga-pad live"
              :class="{ on: row === 'A' ? c.a : c.b }"
              :data-demo-button="`${row}${c.i}`"
              @pointerdown.stop
              @mousedown.prevent
              @click="flipBit(row, c.i)"
            >
              <rect class="ga-box" :x="(row === 'A' ? c.xa : c.xb) - cgeo.sq / 2" :y="(row === 'A' ? cgeo.a : cgeo.b) - cgeo.sq / 2" :width="cgeo.sq" :height="cgeo.sq" rx="4" />
              <text class="ga-digit" :x="row === 'A' ? c.xa : c.xb" :y="row === 'A' ? cgeo.a : cgeo.b" text-anchor="middle" dominant-baseline="central">{{ row === 'A' ? c.a : c.b }}</text>
            </g>
            <g class="ga-pad ga-sum" :class="{ on: c.sum, moving: !ch.settled }">
              <rect class="ga-box" :x="c.x - cgeo.sq / 2" :y="cgeo.sum - cgeo.sq / 2" :width="cgeo.sq" :height="cgeo.sq" rx="4" />
              <text class="ga-digit" :x="c.x" :y="cgeo.sum" text-anchor="middle" dominant-baseline="central">{{ c.sum }}</text>
            </g>
          </g>
          <!-- the carry into the ones is always 0; the carry out of the last block has no column to go to -->
          <path class="ga-wire" :d="`M${r1(cgeo.cx(0) + cgeo.bw / 2)} ${r1(cgeo.mid)}h14`" />
          <text class="ga-place" :x="cgeo.cx(0) + cgeo.bw / 2 + 21" :y="cgeo.mid" text-anchor="middle" dominant-baseline="central">0</text>
          <g class="ga-out" :class="{ on: ch.carryOut }">
            <rect class="ga-box" x="6" :y="cgeo.mid - 12" width="24" height="24" rx="4" />
            <text class="ga-digit" x="18" :y="cgeo.mid" text-anchor="middle" dominant-baseline="central">{{ ch.carryOut }}</text>
            <text class="ga-out-label" x="6" :y="cgeo.mid + 30">carry</text>
            <text class="ga-out-label" x="6" :y="cgeo.mid + 46">out</text>
          </g>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="[{ id: 'full', label: 'full adder' }, { id: 'chain', label: 'chain' }]" :active="state.mode" @press="press" />
      <DemoButtons v-if="isChain" :buttons="presetButtons" :active="presetOn" @press="press" />
      <DemoButtons
        :buttons="isChain ? [{ id: 'step', label: 'step', disabled: !ch.needed }, { id: 'run', label: 'run', disabled: !ch.needed }] : []"
        :active="running ? 'run' : null"
        reset
        @press="press"
        @reset="reset"
      />
    </template>

    <template #readout>
      <DemoReadout v-if="!isChain">
        <span class="demo-row-label">ones among the inputs</span>
        <span class="demo-row-value">{{ state.a + state.b + state.cin }}</span>
        <span class="demo-row-label">carry, sum</span>
        <span class="demo-row-value ga-mono">{{ fa.carry }}{{ fa.sum }}</span>
        <span class="demo-row-label">sum</span>
        <span class="demo-row-value" :class="{ 'demo-tone-accent': fa.sum }">{{ fa.sum }}</span>
        <span class="demo-row-label">carry</span>
        <span class="demo-row-value" :class="{ 'demo-tone-accent': fa.carry }">{{ fa.carry }}</span>
      </DemoReadout>
      <DemoReadout v-else>
        <span class="demo-row-label">A</span>
        <span class="demo-row-value"><span class="ga-mono">{{ binary(ch.a) }}</span> = {{ fmt(state.A) }}</span>
        <span class="demo-row-label">B</span>
        <span class="demo-row-value"><span class="ga-mono">{{ binary(ch.b) }}</span> = {{ fmt(state.B) }}</span>
        <span class="demo-row-label">sum</span>
        <span class="demo-row-value" :class="{ 'demo-tone-dim': !ch.settled }"><span class="ga-mono">{{ binary(ch.sum) }}</span><template v-if="ch.settled"> = {{ fmt(sumValue) }}</template></span>
        <template v-if="signed && ch.settled">
          <span class="demo-row-label">read as signed</span>
          <span class="demo-row-value">{{ fmt(signedValue) }}</span>
        </template>
        <span class="demo-row-label">carry moves</span>
        <span class="demo-row-value">{{ ch.done }} of {{ ch.needed }}</span>
        <span class="demo-row-label">carry out</span>
        <span class="demo-row-value" :class="{ 'demo-tone-warn': ch.carryOut }">{{ ch.carryOut }}</span>
        <div v-if="ch.carryOut" class="demo-row-note demo-tone-warn">no ninth column takes it</div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with ga-. */
.ga svg text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; }
.ga-mono { font-family: var(--font-mono); letter-spacing: 0.02em; }

.ga-wire { fill: none; stroke: var(--dim); stroke-width: 1.6; stroke-linejoin: round; stroke-linecap: round; }
.ga-wire.on { stroke: var(--demo-c1); stroke-width: 2.6; }
.ga-dot { fill: var(--dim); }
.ga-dot.on { fill: var(--demo-c1); }
.ga-gate { fill: var(--bg); stroke: var(--fg); stroke-width: 1.6; stroke-linejoin: round; }
.ga-gate-back { fill: none; stroke: var(--fg); stroke-width: 1.6; stroke-linecap: round; }
.ga-name { fill: var(--fg); font-size: var(--fig-tick-label); font-weight: 600; pointer-events: none; }

.ga-box { fill: var(--bg); stroke: var(--dim); stroke-width: 1.5; }
.ga-digit { fill: var(--dim); font-size: var(--fig-axis-label); pointer-events: none; }
.ga-pad.live { cursor: pointer; }
.ga-hit { fill: transparent; stroke: none; pointer-events: all; }
.ga-pad.on .ga-box { stroke: var(--demo-c1); fill: color-mix(in srgb, var(--demo-c1) 18%, var(--bg)); }
.ga-pad.on .ga-digit { fill: var(--demo-c1); font-weight: 700; }
.ga-pad-label { fill: var(--dim); font-size: var(--fig-tick-label); }
.ga-sum.moving .ga-box { stroke: var(--dim); fill: var(--bg); stroke-dasharray: 3 3; }
.ga-sum.moving .ga-digit { fill: var(--dim); font-weight: 400; }

.ga-th { fill: var(--dim); font-size: var(--fig-tick-label); }
.ga-td { fill: var(--fg-2); font-size: var(--fig-axis-label); }
.ga-rule { fill: none; stroke: var(--hair-strong); stroke-width: 1; }
.ga-tr-lit { fill: color-mix(in srgb, var(--demo-c1) 18%, transparent); stroke: var(--demo-c1); stroke-width: 1; }
.ga-tr.on .ga-td { fill: var(--fg); font-weight: 700; }

.ga-row-label { fill: var(--dim); font-size: var(--fig-axis-label); }
.ga-place { fill: var(--dim); font-size: var(--fig-tick-label); }
.ga-block { fill: var(--bg); stroke: var(--fg); stroke-width: 1.6; }
.ga-plus { fill: var(--fg); font-size: var(--fig-axis-label); pointer-events: none; }
.ga-carry-digit { fill: var(--demo-c1); font-size: var(--fig-tick-label); font-weight: 700; }
.ga-carry.out.on { stroke: var(--warn); }
.ga-out .ga-box { stroke-dasharray: 3 3; }
.ga-out.on .ga-box { stroke: var(--warn); fill: color-mix(in srgb, var(--warn) 18%, var(--bg)); stroke-dasharray: none; }
.ga-out.on .ga-digit { fill: var(--warn); font-weight: 700; }
.ga-out-label { fill: var(--dim); font-size: var(--fig-tick-label); }
.ga-out.on .ga-out-label { fill: var(--warn); }
</style>
