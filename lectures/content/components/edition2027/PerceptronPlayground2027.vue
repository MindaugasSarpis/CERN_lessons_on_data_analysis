<!--
  PerceptronPlayground (2027) — one neuron on two columns, weights by hand:
  the line where its score is zero, the rows right on each side of it, and
  one row pushed through the score.

    <PerceptronPlayground src="p14_points" :w1="-0.03" :w2="0" :b="0.9" row="100000" class="fig-fill mt-sm" />

  Props
    src      the data file: rows, signal, background, classes; x1, x2 { axis,
             unit, shown [from, to] }; range { w1, w2, b: [min, max, the
             slider's step] }; presets [{ id, label, w1, w2, b, right }];
             drawn { EventId, x1_MeV, x2_MeV, signal } (the rows drawn); all
             { x1_gaps_leb128, x2_u24le, signal_bits } (every row, packed)
    w1, w2, b   the neuron shown first
    row      the EventId of the row pushed through the score at the opening
             (one of the drawn rows)
    instruction, syncId

  u = w₁ x₁ + w₂ x₂ + b, x in the file's unit; the neuron says the second
  class ("signal") when u > 0, so its boundary is the line u = 0 and the
  tinted side is "signal". The rows right are counted over every row of the
  file, not over the drawn ones, and in whole numbers: w₁ and w₂ in units of
  0.0001, b in units of 0.001, x in thousandths of its unit (MeV), so the
  count is exact and a row at u = 0 is "background". The sliders move in the
  file's steps; a preset may hold finer numbers. A press on a drawn row
  pushes it through the score.

  Every row: sorted by x₁, then x₂; x₁ as the gap to the row before (LEB128:
  seven bits a byte, low bits first, the eighth bit says "more"), x₂ as three
  bytes (low first), the labels as bits (low first), each in base64. They
  are unpacked once per file. At each preset the count made here is compared
  with the file's (an error in the console on a difference).

  Colours: signal --c1, background --c2, the neuron's line --c4, the row read
  out --c3.

  Numbers checked (data2027/p14_points.json; p14.json playground_presets,
  playground_row100000_u, row100000_by_rule)
    cut at 30 GeV (−0.03, 0, 0.9): 174 402 right, 69.8%; row 100000:
      −1.550 + 0.000 + 0.900 = −0.650
    by hand (−0.03, 0.04, −0.9): 180 403, 72.2%; row 100000: −1.550 + 1.306
      − 0.900 = −1.144
    doubled (−0.06, 0.08, −1.8): 180 403, the same line; u = −2.288
    trained (−0.0257, 0.0201, −0.316): 178 914, 71.6%; u = −0.988
    always background (0, 0, −1): 164 333, 65.7%; u = −1.000
    row 100000: x₁ = 51.655, x₂ = 32.638 GeV, signal; every preset says
      background for it
-->
<script>
// Module scope: a file is unpacked once, whatever number of windows and slides show it.
const unpacked = new WeakMap()
function bytesOf(b64) {
  const s = atob(b64)
  const out = new Uint8Array(s.length)
  for (let k = 0; k < s.length; k++) out[k] = s.charCodeAt(k)
  return out
}
function unpack(d) {
  if (unpacked.has(d)) return unpacked.get(d)
  const n = d.rows
  const x1 = new Float64Array(n)
  const x2 = new Float64Array(n)
  const y = new Uint8Array(n)
  const gaps = bytesOf(d.all.x1_gaps_leb128)
  const b2 = bytesOf(d.all.x2_u24le)
  const bits = bytesOf(d.all.signal_bits)
  let at = 0
  let x = 0
  for (let k = 0; k < n; k++) {
    let gap = 0
    let shift = 1
    for (;;) {
      const byte = gaps[at++]
      gap += (byte & 0x7f) * shift
      if (byte < 0x80) break
      shift *= 128
    }
    x += gap
    x1[k] = x
    x2[k] = b2[3 * k] + 256 * b2[3 * k + 1] + 65536 * b2[3 * k + 2]
    y[k] = (bits[k >> 3] >> (k & 7)) & 1
  }
  const all = { n, x1, x2, y }
  unpacked.set(d, all)
  return all
}
</script>

<script setup>
import { computed, watchEffect } from 'vue'
import DemoFrame from '../demo/DemoFrame.vue'
import DemoPlot from '../demo/DemoPlot.vue'
import DemoAxes from '../demo/DemoAxes.vue'
import DemoSlider from '../demo/DemoSlider.vue'
import DemoButtons from '../demo/DemoButtons.vue'
import DemoReadout from '../demo/DemoReadout.vue'
import { useData } from '../demo/useData.js'
import { useDemoSync } from '../demo/useDemoSync.js'
import { useAxis, usePlotBox } from '../demo/useAxis.js'
import { fmt } from '../demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  w1: { type: Number, default: 0 },
  w2: { type: Number, default: 0 },
  b: { type: Number, default: 0 },
  row: { type: [String, Number], default: '' },
  instruction: { type: String, default: 'Move a weight or press a preset. Click a row.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!data.value?.all)
const state = useDemoSync(`PerceptronPlayground${props.syncId}`, { w1: props.w1, w2: props.w2, b: props.b, row: Number(props.row) || 0 })
const all = computed(() => unpack(data.value))

// ---- the neuron in whole numbers: w in units of 0.0001, b in units of 0.001, x in thousandths -------
const W = computed(() => ({ a: Math.round(state.w1 * 1e4), b: Math.round(state.w2 * 1e4), c: Math.round(state.b * 1e3) }))
function rowsRight(a, b, c) {
  const { n, x1, x2, y } = all.value
  const c4 = c * 1e4
  let right = 0
  for (let k = 0; k < n; k++) if ((a * x1[k] + b * x2[k] + c4 > 0) === (y[k] === 1)) right++
  return right
}
const right = computed(() => rowsRight(W.value.a, W.value.b, W.value.c))
watchEffect(() => {
  if (!ready.value) return
  for (const p of data.value.presets) {
    const mine = rowsRight(Math.round(p.w1 * 1e4), Math.round(p.w2 * 1e4), Math.round(p.b * 1e3))
    if (mine !== p.right) console.error(`[PerceptronPlayground] preset ${p.id}: ${mine} rows right counted, ${p.right} in ${props.src}.json`)
  }
})
const pct = (n, of) => fmt(Number(((100 * n) / of).toPrecision(12)), { digits: 1, unit: '%' })

// ---- the drawn rows -------------------------------------------------------------------------------
const box = usePlotBox()
const ax = useAxis(() => {
  if (!ready.value) return { x: { min: 0, max: 1 }, y: { min: 0, max: 1 } }
  const d = data.value
  return {
    x: { min: d.x1.shown[0], max: d.x1.shown[1], step: 50, minor: 5, label: d.x1.axis },
    y: { min: d.x2.shown[0], max: d.x2.shown[1], step: 20, minor: 2, label: d.x2.axis },
    margin: { t: 30 },
  }
}, box)
const inFrame = (x, y) => {
  const d = data.value
  return x >= d.x1.shown[0] && x <= d.x1.shown[1] && y >= d.x2.shown[0] && y <= d.x2.shown[1]
}
const dots = computed(() => {
  const A = ax.value
  if (!A.ready || !ready.value) return null
  const d = data.value.drawn
  const paths = ['', '']
  let beyond = 0
  const r = 2.1
  for (let k = 0; k < d.EventId.length; k++) {
    const x = d.x1_MeV[k] / 1000
    const y = d.x2_MeV[k] / 1000
    if (!inFrame(x, y)) { beyond++; continue }
    paths[d.signal[k]] += `M${(A.x(x) - r).toFixed(1)} ${A.y(y).toFixed(1)}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0`
  }
  return { paths, beyond, drawn: d.EventId.length }
})

// the side u > 0 of the frame, and the line u = 0 inside it
const uAt = (x, y) => state.w1 * x + state.w2 * y + state.b
const corners = computed(() => {
  const d = data.value
  const [x0, x1] = d.x1.shown
  const [y0, y1] = d.x2.shown
  return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
})
const side = computed(() => {
  const A = ax.value
  const out = []
  const cut = []
  const c = corners.value
  for (let k = 0; k < 4; k++) {
    const P = c[k]
    const Q = c[(k + 1) % 4]
    const up = uAt(...P)
    const uq = uAt(...Q)
    if (up > 0) out.push(P)
    if ((up > 0) !== (uq > 0)) {
      const t = up / (up - uq)
      const X = [P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])]
      out.push(X)
      cut.push(X)
    }
  }
  const px = ([x, y]) => `${A.x(x).toFixed(1)} ${A.y(y).toFixed(1)}`
  return {
    region: out.length >= 3 ? `M${out.map(px).join('L')}Z` : '',
    line: cut.length === 2 ? `M${px(cut[0])}L${px(cut[1])}` : '',
  }
})

// ---- the row pushed through -------------------------------------------------------------------------
const chosen = computed(() => {
  const d = data.value.drawn
  const k = d.EventId.indexOf(state.row)
  if (k < 0) return null
  const x1 = d.x1_MeV[k]
  const x2 = d.x2_MeV[k]
  const { a, b, c } = W.value
  const u = (a * x1 + b * x2 + c * 1e4) / 1e7
  return {
    id: d.EventId[k], x1: x1 / 1000, x2: x2 / 1000, label: d.signal[k],
    p1: (a * x1) / 1e7, p2: (b * x2) / 1e7, u, says: u > 0 ? 1 : 0,
    shown: inFrame(x1 / 1000, x2 / 1000),
  }
})
const ring = computed(() => (chosen.value?.shown ? { x: ax.value.x(chosen.value.x1), y: ax.value.y(chosen.value.x2) } : null))
function pick(p) {
  const A = ax.value
  const d = data.value.drawn
  let best = -1
  let near = 18 * 18
  for (let k = 0; k < d.EventId.length; k++) {
    const dx = A.x(d.x1_MeV[k] / 1000) - p.x
    const dy = A.y(d.x2_MeV[k] / 1000) - p.y
    const dist = dx * dx + dy * dy
    if (dist < near) { near = dist; best = k }
  }
  if (best >= 0) state.row = d.EventId[best]
}

// ---- controls and readout ---------------------------------------------------------------------------
const three = (v) => fmt(Math.abs(v) < 5e-7 ? 0 : v, { digits: 3 })
const signed = (v) => (v < 0 ? `− ${three(-v)}` : `+ ${three(v)}`)
const presets = computed(() => (data.value?.presets ?? []).map((p) => ({ id: p.id, label: p.label })))
const near = (a, b) => Math.abs(a - b) < 1e-9
const activePreset = computed(() => data.value?.presets.find((p) => near(p.w1, state.w1) && near(p.w2, state.w2) && near(p.b, state.b))?.id ?? null)
function press(id) {
  const p = data.value.presets.find((q) => q.id === id)
  if (p) Object.assign(state, { w1: p.w1, w2: p.w2, b: p.b })
}
const readout = computed(() => {
  const d = data.value
  const rows = [
    { label: 'rows right', value: `${fmt(right.value)} · ${pct(right.value, d.rows)}`, tone: 'accent' },
  ]
  const r = chosen.value
  if (r) {
    rows.push({ wide: `row ${r.id}, ${d.classes[r.label]}: ${three(r.x1)}, ${three(r.x2)}`, tone: 'dim' })
    rows.push({ wide: `*w*_1 *x*_1 = ${fmt(state.w1)} × ${three(r.x1)} = ${three(r.p1)}` })
    rows.push({ wide: `*w*_2 *x*_2 = ${fmt(state.w2)} × ${three(r.x2)} = ${three(r.p2)}` })
    rows.push({ wide: `*u* = ${three(r.p1)} ${signed(r.p2)} ${signed(state.b)} = ${three(r.u)}`, tone: 'read' })
    rows.push({ wide: `${r.u > 0 ? '*u* > 0' : '*u* ≤ 0'}: the neuron says ${d.classes[r.says]}`, tone: 'dim' })
  }
  return rows
})
const label = computed(() => (ready.value ? `${fmt(data.value.drawn.EventId.length)} rows by the two columns, coloured by label; the line where the score is zero; ${fmt(right.value)} of ${fmt(data.value.rows)} rows right` : ''))
</script>

<template>
  <DemoFrame class="ppg" :ready="ready" side="19rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label" interactive @press="pick">
        <template v-if="ax.ready && ready && dots">
          <g :clip-path="`url(#${id})`">
            <path v-if="side.region" class="ppg-side" :d="side.region" />
            <path class="ppg-dots ppg-bkg" :d="dots.paths[0]" />
            <path class="ppg-dots ppg-sig" :d="dots.paths[1]" />
            <path v-if="side.line" class="ppg-line" :d="side.line" />
          </g>
          <!-- the key, above the frame -->
          <circle class="ppg-sig" :cx="ax.box.l + 6" cy="14" r="4.5" />
          <text class="dm-text" :x="ax.box.l + 16" y="18.5">{{ data.classes[1] }}</text>
          <circle class="ppg-bkg" :cx="ax.box.l + 72" cy="14" r="4.5" />
          <text class="dm-text" :x="ax.box.l + 82" y="18.5">{{ data.classes[0] }}</text>
          <rect class="ppg-side ppg-side-key" :x="ax.box.l + 172" y="7" width="20" height="14" />
          <text class="dm-text" :x="ax.box.l + 199" y="18.5"><tspan font-style="italic">u</tspan> &gt; 0</text>
          <text class="dm-text-dim" :x="ax.box.r" y="18.5" text-anchor="end">{{ fmt(dots.drawn) }} rows drawn, {{ fmt(dots.beyond) }} beyond the frame</text>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
        <g v-if="ax.ready && ring" class="ppg-ring">
          <line :x1="ring.x" :x2="ring.x" :y1="ring.y + 9" :y2="ax.box.b" />
          <line :x1="ax.box.l" :x2="ring.x - 9" :y1="ring.y" :y2="ring.y" />
          <circle :cx="ring.x" :cy="ring.y" r="8" />
        </g>
      </DemoPlot>
    </template>

    <template #controls>
      <template v-if="ready">
        <DemoSlider v-model="state.w1" label="*w*_1" :min="data.range.w1[0]" :max="data.range.w1[1]" :step="data.range.w1[2]" />
        <DemoSlider v-model="state.w2" label="*w*_2" :min="data.range.w2[0]" :max="data.range.w2[1]" :step="data.range.w2[2]" />
        <DemoSlider v-model="state.b" label="*b*" :min="data.range.b[0]" :max="data.range.b[1]" :step="data.range.b[2]" />
      </template>
      <DemoButtons :buttons="presets" :active="activePreset" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.ppg-dots { stroke: none; opacity: 0.8; }
.ppg-sig { fill: var(--demo-c1); }
.ppg-bkg { fill: var(--demo-c2); }
.ppg-side { fill: color-mix(in srgb, var(--fg) 9%, transparent); stroke: none; }
.ppg-side-key { stroke: var(--hair-strong); stroke-width: 1; }
.ppg-line { fill: none; stroke: var(--demo-c4); stroke-width: 2.6; stroke-linecap: round; }
.ppg-ring circle { fill: none; stroke: var(--demo-c3); stroke-width: 2; }
.ppg-ring line { stroke: var(--demo-c3); stroke-width: 1; stroke-dasharray: 3 3; }
.ppg :deep(.demo-tone-read) { color: var(--demo-c3); }
.ppg :deep(.demo-controls) { gap: 0.3rem; }
</style>
