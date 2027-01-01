<!--
  NudgeChain — one row through one neuron, w₁ → u → ŷ → loss: the rate of
  each link, their product, and beside it the slope found by raising w₁ a
  little and looking at the loss.

    <NudgeChain src="p14" row="100000" class="fig-fill mt-sm" />

  Props
    src      the week's file of numbers; the block `field` holds { row, label,
             x1, x2, w1, w2, b, u, yhat, loss, rates { u_per_w1, yhat_per_u,
             loss_per_yhat }, product, nudges [{ h, u, yhat, loss, … }] }
    field    the key of that block ("nudge_chain")
    row      the row the slide names; it must be the block's row (an error in
             the console otherwise)
    h        the nudge shown first (default: the smallest of the block)
    instruction, syncId

  u = w₁ x₁ + w₂ x₂ + b, ŷ = 1 ÷ (1 + e^−u), loss = −ln ŷ for a signal row
  (−ln (1 − ŷ) for a background row). The three rates: u per w₁ is x₁; ŷ per
  u is ŷ (1 − ŷ); the loss per ŷ is −1 ÷ ŷ (1 ÷ (1 − ŷ) for background).
  With w₁ raised by h the four numbers are computed again; under each link
  stands the change after it ÷ the change before it, and under the chain the
  change of the loss ÷ h. The smaller h, the closer the ratios are to the
  rates. Everything is computed here from x₁, x₂, the label, w₁, w₂ and b of
  the block and compared with its stored numbers (an error in the console on
  a difference).

  Colours: the neuron's own numbers --c4; what is read off after the nudge
  --c3.

  Numbers checked (data2027/p14.json, nudge_chain and update_row100000)
    row 100000 (signal), x₁ = 51.655, w₁ = −0.03, w₂ = 0, b = 0.9:
      u = −0.64965, ŷ = 0.34307, loss = 1.06983
    rates 51.655, 0.2254, −2.915; product −33.93 = −(y − ŷ) x₁
    h = 0.0001: −0.64448, 0.34423, 1.06644; ratios 51.655, 0.2256, −2.910;
      change of the loss ÷ h = −33.90
    h = 0.001: ratios 51.655, 0.2272, −2.866; −33.63
    h = 0.01: −0.13310, 0.46677, 0.76191; ratios 51.655, 0.2395, −2.489; −30.79
-->
<script setup>
import { computed, watchEffect } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, default: 'nudge_chain' },
  row: { type: [String, Number], default: '' },
  h: { type: Number, default: null },
  instruction: { type: String, default: 'Press a larger nudge: the ratios leave the rates.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const D = computed(() => data.value?.[props.field]?.value ?? null)
const ready = computed(() => !!D.value)
const state = useDemoSync(`NudgeChain${props.syncId}`, { h: props.h })
const nudges = computed(() => D.value.nudges.map((n) => n.h))
const h = computed(() => (nudges.value.includes(state.h) ? state.h : nudges.value[nudges.value.length - 1]))

// ---- the chain ------------------------------------------------------------------------------------
function chain(w1) {
  const d = D.value
  const u = w1 * d.x1 + d.w2 * d.x2 + d.b
  const yhat = 1 / (1 + Math.exp(-u))
  const loss = -Math.log(d.label ? yhat : 1 - yhat)
  return { w1, u, yhat, loss }
}
const now = computed(() => chain(D.value.w1))
const then = computed(() => chain(D.value.w1 + h.value))
const rates = computed(() => {
  const y = now.value.yhat
  return [D.value.x1, y * (1 - y), D.value.label ? -1 / y : 1 / (1 - y)]
})
const product = computed(() => rates.value.reduce((a, b) => a * b, 1))
const change = computed(() => ({
  w1: h.value,
  u: then.value.u - now.value.u,
  yhat: then.value.yhat - now.value.yhat,
  loss: then.value.loss - now.value.loss,
}))
const ratios = computed(() => [change.value.u / change.value.w1, change.value.yhat / change.value.u, change.value.loss / change.value.yhat])
const direct = computed(() => change.value.loss / h.value)

watchEffect(() => {
  if (!ready.value) return
  const d = D.value
  const off = (a, b) => Math.abs(a - b) > 5e-7 * Math.max(1, Math.abs(b))
  if (props.row !== '' && String(props.row) !== String(d.row)) console.error(`[NudgeChain] the slide names row ${props.row}; ${props.src}.json holds row ${d.row}`)
  const mine = [now.value.u, now.value.yhat, now.value.loss, ...rates.value, product.value]
  const file = [d.u, d.yhat, d.loss, d.rates.u_per_w1, d.rates.yhat_per_u, d.rates.loss_per_yhat, d.product]
  if (mine.some((v, k) => off(v, file[k]))) console.error(`[NudgeChain] ${mine.join(', ')} computed, ${file.join(', ')} in ${props.src}.json`)
  for (const n of d.nudges) {
    const c = chain(d.w1 + n.h)
    if (off(c.loss, n.loss) || off((c.loss - now.value.loss) / n.h, n.loss_per_w1)) console.error(`[NudgeChain] h = ${n.h}: loss ${c.loss} computed, ${n.loss} in ${props.src}.json`)
  }
})

// ---- how the numbers are written ------------------------------------------------------------------
const RATE = [{ digits: 3 }, { digits: 4 }, { digits: 3 }]
const wrap = (text) => (text.startsWith('\u2212') ? `(${text})` : text)
const rateText = computed(() => rates.value.map((v, k) => fmt(v, RATE[k])))
const ratioText = computed(() => ratios.value.map((v, k) => fmt(v, RATE[k])))
const five = (v) => fmt(v, { digits: 5 })
const delta = (v) => fmt(v, { sig: 5, sign: true })
const hText = computed(() => fmt(h.value))

// ---- the picture ----------------------------------------------------------------------------------
const box = usePlotBox()
const pic = computed(() => {
  const w = box.w
  const ht = box.h
  if (!w || !ht || !ready.value) return null
  const pad = 14
  const gap = Math.max(86, Math.min(118, (w - 2 * pad) * 0.17))
  const bw = (w - 2 * pad - 3 * gap) / 4
  const bh = 92
  // what the panel has beyond the picture's own height is shared between its three gaps
  const slack = Math.max(0, Math.min(90, ht - bh - 210)) / 3
  const top = 12 + slack
  const x = (k) => pad + k * (bw + gap)
  const names = ['*w*_1', '*u*', '*y~*', 'loss']
  const a = now.value
  const b = then.value
  const c = change.value
  const nodes = [
    { now: fmt(a.w1), then: fmt(b.w1, { digits: 4, trim: 2 }), d: fmt(c.w1, { sign: true }) },
    { now: five(a.u), then: five(b.u), d: delta(c.u) },
    { now: five(a.yhat), then: five(b.yhat), d: delta(c.yhat) },
    { now: five(a.loss), then: five(b.loss), d: delta(c.loss) },
  ].map((n, k) => ({ ...n, name: names[k], x: x(k), cx: x(k) + bw / 2 }))
  const rule = ['*x*_1', '*y~* (1 − *y~*)', D.value.label ? '−1 ÷ *y~*' : '1 ÷ (1 − *y~*)']
  const links = [0, 1, 2].map((k) => {
    const x0 = x(k) + bw + 6
    const x1 = x(k + 1) - 6
    return { k, x0, x1, cx: (x0 + x1) / 2, rate: `× ${wrap(rateText.value[k])}`, rule: rule[k], ratio: ratioText.value[k] }
  })
  const arrowY = top + 40
  const rowsTop = top + bh + 24 + slack
  const sumTop = rowsTop + 52 + slack
  const lines = [
    { label: 'the three rates', text: `${rateText.value[0]} × ${rateText.value[1]} × ${wrap(rateText.value[2])} = ${fmt(product.value, { digits: 2 })}`, cls: 'ngc-own' },
    { label: 'the three ratios', text: `${ratioText.value[0]} × ${ratioText.value[1]} × ${wrap(ratioText.value[2])} = ${fmt(ratios.value[0] * ratios.value[1] * ratios.value[2], { digits: 2 })}`, cls: 'ngc-read' },
    { label: 'change of the loss ÷ *h*', text: `${fmt(c.loss, { sig: 5 })} ÷ ${hText.value} = ${fmt(direct.value, { digits: 2 })}`, cls: 'ngc-read' },
  ].map((l, k) => ({ ...l, y: sumTop + 20 + k * 25 }))
  return { w, pad, bw, bh, top, nodes, links, arrowY, rowsTop, sumTop, lines, textX: pad + Math.min(190, w * 0.3) }
})

const readout = computed(() => [
  { label: '*u* per *w*_1', value: rateText.value[0] },
  { label: '*y~* per *u*', value: rateText.value[1] },
  { label: 'loss per *y~*', value: rateText.value[2] },
  { label: 'product', value: fmt(product.value, { digits: 2 }), tone: 'own' },
  { label: 'nudge of *h*', value: fmt(direct.value, { digits: 2 }), tone: 'read', note: `*h* = ${hText.value}: change of the loss ÷ *h*` },
])
const chips = computed(() => nudges.value.map((v) => ({ id: v, label: fmt(v) })))
const label = computed(() => (ready.value ? `w1 to u to y-hat to loss for row ${D.value.row}: the rates ${rateText.value.join(', ')}, their product ${fmt(product.value, { digits: 2 })}; with w1 raised by ${hText.value} the loss changes by ${fmt(direct.value, { digits: 2 })} per unit` : ''))
</script>

<template>
  <DemoFrame class="ngc" :ready="ready" side="14rem" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="box" :label="label">
        <template v-if="pic">
          <g v-for="n in pic.nodes" :key="n.name">
            <rect class="ngc-box" :x="n.x" :y="pic.top" :width="pic.bw" :height="pic.bh" rx="6" />
            <text class="ngc-name" :x="n.cx" :y="pic.top + 25" text-anchor="middle"><DemoSym svg :text="n.name" :size="15.625" /></text>
            <text class="ngc-own" :x="n.cx" :y="pic.top + 52" text-anchor="middle">{{ n.now }}</text>
            <text class="ngc-read" :x="n.cx" :y="pic.top + 77" text-anchor="middle">{{ n.then }}</text>
            <text class="ngc-read" :x="n.cx" :y="pic.rowsTop + 26" text-anchor="middle">{{ n.d }}</text>
          </g>
          <g v-for="l in pic.links" :key="l.k">
            <path class="ngc-arrow" :d="`M${l.x0} ${pic.arrowY}H${l.x1 - 2}`" />
            <path class="ngc-head" :d="`M${l.x1} ${pic.arrowY}l-9 -5v10Z`" />
            <text class="ngc-own" :x="l.cx" :y="pic.arrowY - 10" text-anchor="middle">{{ l.rate }}</text>
            <text class="ngc-dim" :x="l.cx" :y="pic.arrowY + 21" text-anchor="middle"><DemoSym svg :text="l.rule" /></text>
            <text class="ngc-fg" :x="l.cx" :y="pic.rowsTop + 26" text-anchor="middle">{{ l.ratio }}</text>
          </g>
          <text class="ngc-dim" :x="pic.pad" :y="pic.rowsTop"><DemoSym svg :text="`*w*_1 raised by *h* = ${hText}: the change of each, and each change ÷ the one before it`" /></text>
          <line class="ngc-rule" :x1="pic.pad" :x2="pic.w - pic.pad" :y1="pic.sumTop" :y2="pic.sumTop" />
          <g v-for="l in pic.lines" :key="l.label">
            <text class="ngc-dim" :x="pic.pad" :y="l.y"><DemoSym svg :text="l.label" /></text>
            <text :class="l.cls" :x="pic.textX" :y="l.y">{{ l.text }}</text>
          </g>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons label="nudge *h*" :buttons="chips" :active="ready ? h : null" reset @press="(id) => (state.h = id)" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.ngc text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; font-size: var(--fig-tick-label); }
.ngc text.ngc-name { fill: var(--fg); font-size: var(--fig-axis-label); }
.ngc-box { fill: color-mix(in srgb, var(--fg) 4%, transparent); stroke: var(--hair-strong); stroke-width: 1; }
.ngc-own { fill: var(--demo-c4); }
.ngc-read { fill: var(--demo-c3); }
.ngc-fg { fill: var(--fg); }
.ngc-dim { fill: var(--dim); }
.ngc-arrow { fill: none; stroke: var(--fg-2); stroke-width: 1.5; }
.ngc-head { fill: var(--fg-2); stroke: none; }
.ngc-rule { stroke: var(--hair-strong); stroke-width: 1; }
.ngc :deep(.demo-tone-own) { color: var(--demo-c4); }
.ngc :deep(.demo-tone-read) { color: var(--demo-c3); }
</style>
