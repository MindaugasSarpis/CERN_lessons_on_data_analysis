<!--
  SigmoidShares — one neuron on one column against what the rows say: the
  share of signal in each 10 GeV of x₁ as dots, and over them either the cut
  as a step or the sigmoid of w₁ x₁ + b, with one row read off it.

    <SigmoidShares src="p14_shares" :w1="-0.03" :b="0.9" view="step" row="100000" class="fig-fill mt-sm" />

  Props
    src      the data file: rows, signal; x { axis, unit, shown [from, to] };
             bins [{ from, to, rows, signal, share, pm, yhat_cut_mid }] (the
             closed bins that are drawn); beyond { from, rows, signal } (the
             open last bin, not drawn); row { EventId, x1, label, bin };
             step { cut, label }; range { w1, b: [min, max, the slider's
             step] }; presets [{ id, label, w1, b }]
    w1, b    the neuron shown first
    view     'step' or 'sigmoid': what is drawn first
    row      the EventId of the ringed row (the file's row); none: no ring
    instruction, syncId

  u = w₁ x₁ + b, x₁ in the file's unit; ŷ = 1 ÷ (1 + e^−u). The step is the
  file's cut, not the sliders': ŷ = 1 below step.cut, 0 from it on. The y axis
  runs from −0.05 to 1.05, so the step and the flat ends of the sigmoid lie
  inside the frame, not on it.

  Views and controls: "step" and "sigmoid" choose what is drawn. The sliders
  are live in both views; moving one shows the sigmoid, since the step does
  not depend on them. A preset sets w₁ and b and shows the sigmoid; it is
  marked only while the sigmoid with its numbers is drawn. The sliders move
  in the file's steps; a preset may hold finer numbers. A press (or a drag)
  on the plot picks the bin under the pointer; at the opening and after
  "reset" it is the row's bin.

  Draws: per bin a bar over its width at its share, a dot at its middle and
  its ± as a vertical bar (in most bins shorter than the dot); the picked bin
  on a tinted band, with a thin line from its dot to the curve at its middle
  (the share counted against the ŷ read out); where ŷ = 0.5
  (x₁ = −b ÷ w₁) a dashed mark down to the axis, when it lies in the frame;
  the row as a ring on the curve (or on the step) with a dashed drop line
  and its label at the first of eight places around the ring that meets
  neither the curve, nor a share's bar, nor the picked bin's line (the
  number alone where "row 100000" fits nowhere).
  When the file loads, each bin's share is compared with signal ÷ rows and
  its yhat_cut_mid with the sigmoid of the preset "cut" made here (an error
  in the console on a difference over 0.000001: the file holds eight
  significant digits).

  Colours: the shares --fg, the picked bin --c1 (the accent), the curve, the
  step and their numbers --c4, the row read out --c3.

  Numbers checked (data2027/p14_shares.json; p14.json x1_share_signal_per_bin,
  row100000_by_rule, x1only_row100000_yhat, x1only_half_at)
    15 bins, 0 to 150 GeV, 247 899 rows and 85 082 signal; with the 2101 rows
      (585 signal) from 150 GeV on: 250 000 and 85 667
    shares 0.59, 0.55, 0.52, 0.45, 0.37, 0.28, 0.18, 0.11, 0.09, 0.09, 0.10,
      0.12, 0.15, 0.17, 0.20; bin 50–60 GeV: 6100 of 21 929, 0.2782 → 0.28
    row 100000: x₁ = 51.655 GeV, signal, bin 50–60
    step (the cut at 30 GeV): row 100000 gets ŷ = 0, "background"; ŷ at
      55 GeV: 0; at 25 GeV: 1
    cut at 30 GeV (−0.03, 0.9): u = −0.03 × 51.655 + 0.9 = −0.650,
      ŷ = 1 ÷ (1 + e^0.650) = 0.343; ŷ = 0.5 at 30.0 GeV; ŷ at 55 GeV: 0.321
      (the file's yhat_cut_mid, all 15 bins agree)
    trained on x₁ (−0.0276, 0.559): u = −0.867, ŷ = 0.296; ŷ = 0.5 at
      20.3 GeV; ŷ at 55 GeV: 0.277. p14.json, weights not rounded
      (−0.027587, 0.559428): x1only_row100000_yhat 0.29618, x1only_half_at
      20.279: the same at the digits printed
    w₁ = −0.06, b = 0.9: ŷ = 0.5 at 15.0 GeV; w₁ = 0, b = 0.9: ŷ = 0.711 at
      every x₁
-->
<script setup>
import { computed, watchEffect } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, pathOf } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  w1: { type: Number, default: 0 },
  b: { type: Number, default: 0 },
  view: { type: String, default: 'sigmoid' },
  row: { type: [String, Number], default: '' },
  instruction: { type: String, default: 'Press step or sigmoid. Move a weight. Click a bin.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!data.value?.bins)
// bin: −1 = the row's bin (the file is not read yet when the state is made)
const state = useDemoSync(`SigmoidShares${props.syncId}`, { w1: props.w1, b: props.b, view: props.view === 'step' ? 'step' : 'sigmoid', bin: -1 })

const sigmoid = (u) => 1 / (1 + Math.exp(-u))
const isStep = computed(() => state.view === 'step')
const cut = computed(() => data.value.step.cut)
// ŷ at x₁, as the view draws it
const yhat = (x) => (isStep.value ? (x < cut.value ? 1 : 0) : sigmoid(state.w1 * x + state.b))

watchEffect(() => {
  if (!ready.value) return
  const d = data.value
  const p = d.presets.find((q) => q.id === 'cut')
  for (const k of d.bins) {
    if (Math.abs(k.share - k.signal / k.rows) > 1e-6) console.error(`[SigmoidShares] bin ${k.from}–${k.to}: share ${k.share} is not ${k.signal} ÷ ${k.rows} in ${props.src}.json`)
    if (!p || k.yhat_cut_mid == null) continue
    const mine = sigmoid(p.w1 * ((k.from + k.to) / 2) + p.b)
    if (Math.abs(mine - k.yhat_cut_mid) > 1e-6) console.error(`[SigmoidShares] bin ${k.from}–${k.to}: ŷ at its middle ${mine} made here, ${k.yhat_cut_mid} in ${props.src}.json`)
  }
})

// ---- the plot -------------------------------------------------------------------------------------
const box = usePlotBox()
const ax = useAxis(() => {
  if (!ready.value) return { x: { min: 0, max: 1 }, y: { min: 0, max: 1 } }
  const d = data.value
  return {
    x: { min: d.x.shown[0], max: d.x.shown[1], step: 30, minor: 3, label: d.x.axis },
    y: { min: -0.05, max: 1.05, step: 0.2, minor: 2, digits: 1, label: 'share of signal, *y~*' },
    margin: { t: 30 },
  }
}, box)
const inX = (x) => x >= data.value.x.shown[0] && x <= data.value.x.shown[1]

const picked = computed(() => {
  const d = data.value
  return state.bin >= 0 && state.bin < d.bins.length ? state.bin : d.row.bin
})
const marks = computed(() => {
  const A = ax.value
  const d = data.value
  const px = (v) => v.toFixed(1)
  let bars = ''
  const dots = []
  let on = null
  d.bins.forEach((k, i) => {
    const mid = (k.from + k.to) / 2
    const m = { x: A.x(mid), y: A.y(k.share), x0: A.x(k.from) + 1.5, x1: A.x(k.to) - 1.5, lo: A.y(k.share - k.pm), hi: A.y(k.share + k.pm), mid }
    if (i === picked.value) { on = { ...m, left: A.x(k.from), width: A.x(k.to) - A.x(k.from), cy: A.y(yhat(mid)) }; return }
    bars += `M${px(m.x0)} ${px(m.y)}H${px(m.x1)}M${px(m.x)} ${px(m.lo)}V${px(m.hi)}`
    dots.push(m)
  })
  return { bars, dots, on }
})
const curve = computed(() => {
  const A = ax.value
  const [x0, x1] = data.value.x.shown
  if (isStep.value) return `M${A.x(x0).toFixed(1)} ${A.y(1).toFixed(1)}H${A.x(cut.value).toFixed(1)}V${A.y(0).toFixed(1)}H${A.x(x1).toFixed(1)}`
  return pathOf(A, (x) => sigmoid(state.w1 * x + state.b), x0, x1, 150)
})
// where ŷ = 0.5: u = 0
const half = computed(() => {
  if (state.w1 === 0) return { flat: sigmoid(state.b) }
  const x = -state.b / state.w1
  return { x, shown: inX(x) }
})

// ---- the row ----------------------------------------------------------------------------------------
const chosen = computed(() => {
  const r = data.value.row
  if (props.row === '' || Number(props.row) !== r.EventId) return null
  const u = state.w1 * r.x1 + state.b
  return { ...r, u, yhat: yhat(r.x1), below: r.x1 < cut.value }
})
const ring = computed(() => {
  const r = chosen.value
  if (!r || !inX(r.x1)) return null
  const A = ax.value
  const x = A.x(r.x1)
  const y = A.y(r.yhat)
  // the label beside the ring: the first of eight places (right or left of the ring, above or below it,
  // near or farther) whose box (an estimate: 72 × 15, the label's size at the figure's tick font) meets
  // neither the curve, nor a share's bar, nor the picked bin's line to the curve, and stays in the frame
  const H = 15
  const M = marks.value
  const segs = M.dots.map((m) => [m.x0, m.x1, m.y]).concat(M.on ? [[M.on.x0, M.on.x1, M.on.y]] : [])
  const inFrame = (l, t, W) => l >= A.box.l + 2 && l + W <= A.box.r - 2 && t >= A.box.t + 2 && t + H <= A.box.b - 2
  const free = (l, t, W) => {
    const rr = l + W
    const bb = t + H
    if (!inFrame(l, t, W)) return false
    for (let k = 0; k <= 12; k++) {
      const px = l + (k * W) / 12
      const py = A.y(yhat(A.xInv(px)))
      if (py >= t - 4 && py <= bb + 4) return false
    }
    if (isStep.value) {
      const cx = A.x(cut.value)
      if (cx >= l - 4 && cx <= rr + 4) return false
    }
    for (const [s0, s1, sy] of segs) if (s1 >= l - 3 && s0 <= rr + 3 && sy >= t - 5 && sy <= bb + 5) return false
    if (M.on) {
      const lo = Math.min(M.on.y, M.on.cy)
      const hi = Math.max(M.on.y, M.on.cy)
      if (M.on.x >= l - 10 && M.on.x <= rr + 10 && hi >= t - 3 && lo <= bb + 3) return false
    }
    return true
  }
  const placesOf = (W) => {
    const out = []
    for (const dy of [12, 34, 58]) {
      out.push({ anchor: 'start', l: x + 11, t: y - dy - H }, { anchor: 'end', l: x - 11 - W, t: y + dy - 4 },
        { anchor: 'end', l: x - 11 - W, t: y - dy - H }, { anchor: 'start', l: x + 11, t: y + dy - 4 })
    }
    return out.map((q) => ({ ...q, W }))
  }
  // "row 100000" (about 72 px at the figure's tick font) where it is free; else the number alone (about 46 px)
  const full = placesOf(72).map((q) => ({ ...q, text: `row ${r.EventId}` }))
  const short = placesOf(46).map((q) => ({ ...q, text: String(r.EventId) }))
  const p = full.find((q) => free(q.l, q.t, q.W)) ?? short.find((q) => free(q.l, q.t, q.W))
    ?? full.find((q) => inFrame(q.l, q.t, q.W)) ?? full[0]
  return { x, y, tx: p.anchor === 'start' ? p.l : p.l + p.W, anchor: p.anchor, ty: p.t + H - 3, text: p.text }
})

function pick(p) {
  const A = ax.value
  if (!A.ready || p.x < A.box.l || p.x > A.box.r || p.y < A.box.t || p.y > A.box.b) return
  const bins = data.value.bins
  const x = A.xInv(p.x)
  let k = bins.findIndex((q) => x >= q.from && x < q.to)
  if (k < 0 && x === bins[bins.length - 1].to) k = bins.length - 1
  if (k >= 0 && k !== picked.value) state.bin = k
}

// ---- controls and readout ---------------------------------------------------------------------------
const three = (v) => fmt(v, { digits: 3 })
const signed = (v) => (v < 0 ? `− ${fmt(-v)}` : `+ ${fmt(v)}`)
const views = [{ id: 'step', label: 'step' }, { id: 'sigmoid', label: 'sigmoid' }]
const presets = computed(() => (data.value?.presets ?? []).map((p) => ({ id: p.id, label: p.label })))
const near = (a, b) => Math.abs(a - b) < 1e-9
const activePreset = computed(() => (isStep.value ? null : data.value?.presets.find((p) => near(p.w1, state.w1) && near(p.b, state.b))?.id ?? null))
function show(id) { state.view = id === 'step' ? 'step' : 'sigmoid' }
function press(id) {
  const p = data.value.presets.find((q) => q.id === id)
  if (p) Object.assign(state, { w1: p.w1, b: p.b, view: 'sigmoid' })
}
const setW1 = (v) => Object.assign(state, { w1: v, view: 'sigmoid' })
const setB = (v) => Object.assign(state, { b: v, view: 'sigmoid' })

const unit = computed(() => data.value.x.unit)
const readout = computed(() => {
  const d = data.value
  const rows = []
  const r = chosen.value
  if (r) {
    rows.push({ wide: `row ${r.EventId}, ${r.label}: *x*_1 = ${fmt(r.x1)} ${unit.value}`, tone: 'dim' })
    if (isStep.value) {
      rows.push({ wide: `${fmt(r.x1)} ${r.below ? '<' : '≥'} ${fmt(cut.value)}: the cut says ${r.below ? 'signal' : 'background'}`, tone: 'read' })
      rows.push({ wide: `*y~* = ${fmt(r.yhat)}`, tone: 'read' })
    } else {
      rows.push({ wide: `*u* = ${fmt(state.w1)} × ${fmt(r.x1)} ${signed(state.b)} = ${three(r.u)}`, tone: 'read' })
      rows.push({ wide: `*y~* = 1 ÷ (1 + *e*^{${three(-r.u)}}) = ${three(r.yhat)}`, tone: 'read' })
    }
  }
  const at = fmt(cut.value, { unit: unit.value })
  if (isStep.value) rows.push({ wide: `*y~* = 1 below ${at}, 0 from ${at} on`, tone: 'curve' })
  else if (half.value.flat != null) rows.push({ wide: `*y~* = ${three(half.value.flat)} at every *x*_1`, tone: 'curve' })
  else if (half.value.shown) rows.push({ wide: `*y~* = 0.5 at *x*_1 = ${fmt(half.value.x, { digits: 1, unit: unit.value })}`, tone: 'curve' })
  else rows.push({ wide: `*y~* = 0.5 off the plot, at ${fmt(half.value.x, { digits: 1, unit: unit.value })}`, tone: 'dim' })
  const k = d.bins[picked.value]
  const mid = (k.from + k.to) / 2
  rows.push({ wide: `${fmt(k.from)}–${fmt(k.to)} ${unit.value}: ${fmt(k.signal)} of ${fmt(k.rows)} signal`, tone: 'accent' })
  rows.push({ label: 'share', value: fmt(k.share, { digits: 2 }), tone: 'accent' })
  rows.push({ label: `*y~* at ${fmt(mid)} ${unit.value}`, value: isStep.value ? fmt(yhat(mid)) : three(yhat(mid)), tone: 'curve' })
  return rows
})
const label = computed(() => {
  if (!ready.value) return ''
  const d = data.value
  const k = d.bins[picked.value]
  const what = isStep.value
    ? `${d.step.label} as a step from 1 to 0`
    : `the sigmoid of ${fmt(state.w1)} x₁ ${signed(state.b)}`
  return `The share of signal in each of ${fmt(d.bins.length)} bins of ${fmt(d.x.shown[0])} to ${fmt(d.x.shown[1])} ${d.x.unit}, ${fmt(d.rows)} rows; ${what}; the bin ${fmt(k.from)} to ${fmt(k.to)} ${d.x.unit} holds ${fmt(k.share, { digits: 2 })}`
})
</script>

<template>
  <DemoFrame class="sgs" :ready="ready" side="19rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label" interactive @press="pick" @drag="pick">
        <template v-if="ax.ready && ready">
          <rect v-if="marks.on" class="sgs-band" :x="marks.on.left" :y="ax.box.t" :width="marks.on.width" :height="ax.box.h" />
          <g :clip-path="`url(#${id})`">
            <path class="sgs-bars" :d="marks.bars" />
            <circle v-for="m in marks.dots" :key="m.mid" class="sgs-dot" :cx="m.x" :cy="m.y" r="3.4" />
            <template v-if="marks.on">
              <line class="sgs-gap" :x1="marks.on.x" :x2="marks.on.x" :y1="marks.on.y" :y2="marks.on.cy" />
              <line class="sgs-bar-on" :x1="marks.on.x0" :x2="marks.on.x1" :y1="marks.on.y" :y2="marks.on.y" />
              <line class="sgs-bar-on" :x1="marks.on.x" :x2="marks.on.x" :y1="marks.on.lo" :y2="marks.on.hi" />
              <circle class="sgs-dot-on" :cx="marks.on.x" :cy="marks.on.y" r="5" />
            </template>
            <line v-if="!isStep && half.shown" class="sgs-half" :x1="ax.x(half.x)" :x2="ax.x(half.x)" :y1="ax.y(0.5)" :y2="ax.box.b" />
            <path class="sgs-curve" :d="curve" />
          </g>
          <!-- the key, above the frame -->
          <circle class="sgs-dot" :cx="ax.box.l + 6" cy="14" r="3.4" />
          <text class="dm-text" :x="ax.box.l + 16" y="18.5">share of signal</text>
          <line class="sgs-curve" :x1="ax.box.l + 122" :x2="ax.box.l + 144" y1="14" y2="14" />
          <text class="dm-text" :x="ax.box.l + 151" y="18.5"><template v-if="isStep">{{ data.step.label }}</template><template v-else><tspan font-style="italic">ŷ</tspan> of the neuron</template></text>
          <text class="dm-text-dim" :x="ax.box.r" y="18.5" text-anchor="end">≥ {{ fmt(data.beyond.from) }} {{ data.x.unit }}: {{ fmt(data.beyond.rows) }} rows, not drawn</text>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
        <g v-if="ax.ready && ready && ring" class="sgs-ring">
          <line v-if="ax.box.b - ring.y > 9" :x1="ring.x" :x2="ring.x" :y1="ring.y + 9" :y2="ax.box.b" />
          <circle :cx="ring.x" :cy="ring.y" r="8" />
          <text class="dm-halo" :x="ring.tx" :y="ring.ty" :text-anchor="ring.anchor">{{ ring.text }}</text>
        </g>
      </DemoPlot>
    </template>

    <template #controls>
      <template v-if="ready">
        <DemoSlider :model-value="state.w1" label="*w*_1" :min="data.range.w1[0]" :max="data.range.w1[1]" :step="data.range.w1[2]" @update:model-value="setW1" />
        <DemoSlider :model-value="state.b" label="*b*" :min="data.range.b[0]" :max="data.range.b[1]" :step="data.range.b[2]" @update:model-value="setB" />
      </template>
      <DemoButtons label="*y~* as a" :buttons="views" :active="state.view" @press="show" />
      <DemoButtons :buttons="presets" :active="activePreset" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.sgs-band { fill: color-mix(in srgb, var(--fg) 8%, transparent); stroke: none; }
.sgs-bars { fill: none; stroke: var(--fg); stroke-width: 1.4; }
.sgs-dot { fill: var(--fg); stroke: var(--bg); stroke-width: 1.2; }
.sgs-bar-on { stroke: var(--demo-c1); stroke-width: 2; }
.sgs-dot-on { fill: var(--demo-c1); stroke: var(--bg); stroke-width: 1.5; }
.sgs-curve { fill: none; stroke: var(--demo-c4); stroke-width: 2.6; stroke-linecap: round; stroke-linejoin: round; }
.sgs-gap { stroke: var(--demo-c1); stroke-width: 1.2; }
.sgs-half { stroke: var(--demo-c4); stroke-width: 1.2; stroke-dasharray: 4 4; }
.sgs-ring circle { fill: none; stroke: var(--demo-c3); stroke-width: 2; }
.sgs-ring line { stroke: var(--demo-c3); stroke-width: 1; stroke-dasharray: 3 3; }
.sgs-ring text { fill: var(--demo-c3); font-size: var(--fig-tick-label); }
.sgs :deep(.demo-tone-read) { color: var(--demo-c3); }
.sgs :deep(.demo-tone-curve) { color: var(--demo-c4); }
.sgs :deep(.demo-controls) { gap: 0.3rem; }
</style>
