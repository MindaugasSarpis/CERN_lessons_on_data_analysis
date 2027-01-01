<!--
  GaussianHeight — the height mode of GaussianAreas: how high a Gaussian
  stands one, two, three widths from its centre, against the histogram of a
  file's values. Use it through GaussianAreas:

    <GaussianAreas src="p9_michelson" mode="height" :mu="852.4" :sigma="79.0" :mark="1070"
                   x-label="speed − 299 000 (km/s)" class="fig-fill mt-sm" />

  Props
    src, field    the data file and the key of its values ("speed"); its `bins`
                  { start, width, counts } give the histogram
    mu, sigma     the centre (fixed) and the width shown first
    mark          the value the marker stands on first (default: the centre)
    stops         the values printed under the value slider (default: the
                  file's smallest value, the centre, the mark)
    sigmaMin, sigmaMax   the slider of σ (50 to 150)
    xMin, xMax    the axis (550 to 1150); the marker runs to half a bin
                  beyond the bins, inside the axis (575 to 1125)
    yMax          the top of the count axis (46)
    xLabel        "quantity (unit)"
    yLabel        the count axis (unset: "values per <bin width> <unit>")
    instruction, syncId

  Opens with the histogram alone, z on the upper edge and a marker on one
  value: the slider, a press or a drag in the plot moves it (the plot gives
  whole numbers). The readout has z = (x − μ) ÷ σ with its three numbers and
  the bin that holds the value, n ± √n; that bin is outlined. A bin holds
  start ≤ x < end, as demo/stats.js bins; a value in no bin says so.

    "curve"    the Gaussian in values per bin (values × bin width × height),
               a point on it at the marker, and two rows: height ÷ top =
               e^(−z²/2) and the curve per bin, both at the marker
    "widths"   points on the curve at z = 0, ±1, ±2, ±3 with height ÷ top, and
               a table: z, height ÷ top, the curve per bin, the bins holding
               μ − zσ and μ + zσ (n ± √n). The table takes the place of the
               rows (the side column has room for one of the two): its first
               row, in the accent, is the marker's, with the same four
               numbers. It switches the curve on; the curve switched off
               takes the widths with it
    "± √n"     an error bar n ± √n on every bin

  Numbers checked (data2027/p9_michelson.json; p9.json slide22.z_1070_740_850_620,
  slide24.heights, slide26.curve_per_bin, height.top_per_bin, height.mark_counts,
  height.mark_roots)
    μ = 852.4, σ = 79.0: the value 1070: z = +2.75, bin 1050–1100: 1 ± 1.0
      620: z = −2.94, bin 600–650: 1 ± 1.0 · 852.4: z = 0.00, bin 850–900: 28 ± 5.3
    height ÷ top at z = 0, 1, 2, 3: 1, 0.607, 0.135, 0.011
    the curve per bin there: 25.2, 15.3, 3.4, 0.28
    the bins: 0: 28 ± 5.3 · ±1: 12 ± 3.5 and 10 ± 3.2 · ±2: 1 ± 1.0 and 3 ± 1.7
      ±3: 1 ± 1.0 and 1 ± 1.0
    the curve's top: 39.9 per bin at σ = 50, 13.3 at σ = 150
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, pathOf } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { gaussPdf } from 'slidev-addon-course/demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, default: 'speed' },
  mu: { type: Number, required: true },
  sigma: { type: Number, required: true },
  mark: { type: Number, default: null },
  stops: { type: Array, default: null },
  sigmaMin: { type: Number, default: 50 },
  sigmaMax: { type: Number, default: 150 },
  xMin: { type: Number, default: 550 },
  xMax: { type: Number, default: 1150 },
  yMax: { type: Number, default: 46 },
  xLabel: { type: String, default: '' },
  yLabel: { type: String, default: '' },
  instruction: { type: String, default: 'Move the value; then show the curve and its widths.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const values = computed(() => data.value?.[props.field] ?? [])
const bins = computed(() => data.value?.bins ?? null)
const ready = computed(() => values.value.length > 0 && !!bins.value)
const unit = computed(() => /\(([^)]*)\)\s*$/.exec(props.xLabel)?.[1] ?? '')

const state = useDemoSync(`GaussianHeight${props.syncId}`, { x: props.mark ?? props.mu, sigma: props.sigma, curve: false, widths: false, roots: false })
const STEP = 0.1
const clean = (v) => Number(v.toPrecision(12))
const x = computed({ get: () => state.x, set: (v) => { state.x = clean(v) } })
const sigma = computed({ get: () => state.sigma, set: (v) => { state.sigma = v } })
const z = computed(() => (x.value - props.mu) / sigma.value)

// the curve: height ÷ top, and in values per bin (how many values × the bin's width × the height)
const ratio = (zv) => Math.exp(-0.5 * zv * zv)
const perBin = (v) => values.value.length * bins.value.width * gaussPdf(v, props.mu, sigma.value)

// the bin that holds a value: start ≤ v < end, as demo/stats.js bins; null outside the bins
const binsEnd = computed(() => bins.value.start + bins.value.counts.length * bins.value.width)
function binOf(v) {
  const b = bins.value
  const i = Math.floor((v - b.start) / b.width + 1e-9)
  if (i < 0 || i >= b.counts.length) return null
  return { i, lo: b.start + i * b.width, hi: b.start + (i + 1) * b.width, n: b.counts[i] }
}
const held = computed(() => binOf(x.value))
// the marker's range: half a bin beyond the bins, so its line stays clear of the frame
const xLo = computed(() => Math.max(props.xMin, bins.value.start - bins.value.width / 2))
const xHi = computed(() => Math.min(props.xMax, binsEnd.value + bins.value.width / 2))

// how the numbers are printed
const valueText = (v) => fmt(v, { digits: 1, trim: 0 })
const ratioText = (r) => (r === 1 ? '1' : fmt(r, r >= 0.1 ? { digits: 3 } : { sig: 2 }))
const perBinText = (v) => fmt(v, v >= 1 ? { digits: 1 } : { sig: 2 })
const countText = (n) => `${fmt(n)} ± ${fmt(Math.sqrt(n), { digits: 1 })}`
const zText = computed(() => fmt(z.value, { digits: 2, sign: true }))

const box = usePlotBox()
const ax = useAxis(() => ({
  x: { min: props.xMin, max: props.xMax, step: 100, minor: 2, label: props.xLabel },
  y: { min: 0, max: props.yMax, step: 10, minor: 2, label: props.yLabel || `values per ${fmt(bins.value.width)} ${unit.value}` },
  margin: { t: 54 },
}), box)
const bars = computed(() => bins.value.counts.map((c, i) => {
  const A = ax.value
  const left = A.x(bins.value.start + i * bins.value.width)
  const w = A.x(bins.value.start + (i + 1) * bins.value.width) - left
  const root = Math.sqrt(c)
  return { i, x: left, w, y: A.y(c), h: A.y(0) - A.y(c), mid: left + w / 2, top: A.y(c + root), foot: A.y(c - root) }
}))
const heldBar = computed(() => (held.value ? bars.value[held.value.i] : null))
const curve = computed(() => pathOf(ax.value, perBin, props.xMin, props.xMax, 240))
// z on the upper edge: a mark at every whole z inside the axis
const zTicks = computed(() => {
  const out = []
  const k0 = Math.ceil((props.xMin - props.mu) / sigma.value)
  const k1 = Math.floor((props.xMax - props.mu) / sigma.value)
  for (let k = k0; k <= k1; k++) out.push({ k, x: ax.value.x(props.mu + k * sigma.value), text: fmt(k, { sign: true }) })
  return out
})
// the marker: its line, the point on the curve, its z above the row of whole z
const marker = computed(() => {
  const A = ax.value
  const px = A.x(x.value)
  return { x: px, y: A.y(perBin(x.value)), tx: Math.min(A.box.r - 26, Math.max(A.box.l + 14, px)) }
})

// one, two, three widths out: the points on the curve and the rows of the table
const WIDTHS = [0, 1, 2, 3]
const points = computed(() => {
  const A = ax.value
  const out = []
  for (const k of [-3, -2, -1, 0, 1, 2, 3]) {
    const v = props.mu + k * sigma.value
    if (v <= props.xMin || v >= props.xMax) continue
    const px = A.x(v)
    const py = A.y(perBin(v))
    const text = ratioText(ratio(k))
    // the number stands outside the curve and inside the frame, and above a bin's upper edge it would lie on
    const wide = 6.6 * text.length
    let side = k < 0 ? -1 : 1
    if (side < 0 && px - wide - 10 < A.box.l) side = 1
    if (side > 0 && px + wide + 10 > A.box.r) side = -1
    const tx = px + side * 8
    const left = side < 0 ? tx - wide : tx
    let ty = k === 0 ? py - 8 : Math.min(py - 5, A.box.b - 12)
    for (let pass = 0; pass < 3; pass++) {
      const under = bars.value.filter((b) => b.x < left + wide && b.x + b.w > left && b.y > ty - 13 && b.y < ty + 4)
      if (!under.length) break
      ty = Math.min(...under.map((b) => b.y)) - 5
    }
    out.push({ k, x: px, y: py, text, tx, ty, anchor: side < 0 ? 'end' : 'start' })
  }
  return out
})
const table = computed(() => [
  { k: 'x', on: true, z: zText.value, ratio: ratioText(ratio(z.value)), perBin: perBinText(perBin(x.value)), bins: held.value ? countText(held.value.n) : 'outside' },
  ...WIDTHS.map((k) => {
    const sides = (k === 0 ? [0] : [-k, k]).map((s) => binOf(props.mu + s * sigma.value))
    return {
      k,
      z: k === 0 ? '0' : `±${fmt(k)}`,
      ratio: ratioText(ratio(k)),
      perBin: perBinText(perBin(props.mu + k * sigma.value)),
      bins: sides.every((b) => !b) ? 'outside the bins' : sides.map((b) => (b ? countText(b.n) : 'outside')).join(', '),
    }
  }),
])

const buttons = [{ id: 'curve', label: 'curve' }, { id: 'widths', label: 'widths' }, { id: 'roots', label: '± √*n*' }]
const active = computed(() => buttons.map((b) => b.id).filter((id) => state[id]))
function press(id) {
  state[id] = !state[id]
  if (id === 'widths' && state.widths) state.curve = true     // the widths are points on the curve
  if (id === 'curve' && !state.curve) state.widths = false
}
// a press or a drag in the plot puts the marker on a whole number
function move(p) {
  if (!ax.value.ready) return
  x.value = Math.min(xHi.value, Math.max(xLo.value, Math.round(ax.value.xInv(p.x))))
}

const xStops = computed(() => props.stops ?? [Math.min(...values.value), props.mu, props.mark ?? props.mu].filter((v, i, a) => a.indexOf(v) === i))
const sStops = computed(() => [props.sigmaMin, props.sigma, props.sigmaMax])
// the rows of the marker; with the widths on, the table's first row has them
const readout = computed(() => (state.widths ? [] : [
  { label: `*z* = (${valueText(x.value)} − ${fmt(props.mu, { digits: 1 })}) ÷ ${fmt(sigma.value, { digits: 1 })}`, value: zText.value, tone: 'accent' },
  held.value
    ? { label: `bin ${fmt(held.value.lo)}–${fmt(held.value.hi)}: *n* ± √*n*`, value: countText(held.value.n) }
    : { label: 'bin', value: `outside ${fmt(bins.value.start)}–${fmt(binsEnd.value)}` },
]))
const label = computed(() => (ready.value
  ? `the histogram of ${fmt(values.value.length)} values; the value ${valueText(x.value)} stands at z = ${zText.value}${state.curve ? `; the Gaussian with centre ${fmt(props.mu, { digits: 1 })} and width ${fmt(sigma.value, { digits: 1 })} is ${ratioText(ratio(z.value))} of its top there` : ''}`
  : ''))
</script>

<template>
  <DemoFrame class="ghe" :ready="ready" side="20.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label" interactive @press="move" @drag="move">
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <rect v-for="b in bars" :key="b.i" class="ghe-bin" :x="b.x" :y="b.y" :width="b.w" :height="b.h" />
            <rect v-if="heldBar" class="ghe-held" :x="heldBar.x" :y="heldBar.y" :width="heldBar.w" :height="heldBar.h" />
            <template v-if="state.roots">
              <path v-for="b in bars" :key="'r' + b.i" class="dm-bar" :d="`M${b.mid.toFixed(1)} ${b.foot.toFixed(1)}V${b.top.toFixed(1)}M${(b.mid - 4).toFixed(1)} ${b.top.toFixed(1)}h8M${(b.mid - 4).toFixed(1)} ${b.foot.toFixed(1)}h8`" />
            </template>
            <template v-if="state.widths">
              <line v-for="p in points" :key="'g' + p.k" class="dm-ref" :x1="p.x" :x2="p.x" :y1="ax.box.t" :y2="p.y" />
            </template>
            <path v-if="state.curve" class="dm-line" :d="curve" />
            <line class="ghe-mark" :x1="marker.x" :x2="marker.x" :y1="ax.box.t" :y2="ax.box.b" />
            <path class="ghe-grip" :d="`M${(marker.x - 6).toFixed(1)} ${ax.box.t}h12l-6 9Z`" />
          </g>
          <template v-if="state.widths">
            <circle v-for="p in points" :key="'p' + p.k" class="dm-dot-fg" :cx="p.x" :cy="p.y" r="4" />
            <text v-for="p in points" :key="'t' + p.k" class="dm-text dm-halo" :x="p.tx" :y="p.ty" :text-anchor="p.anchor">{{ p.text }}</text>
            <text class="dm-text dm-halo" :x="ax.box.l + 10" :y="ax.box.t + 20">on the curve: height ÷ top</text>
          </template>
          <circle v-if="state.curve" class="dm-dot" :cx="marker.x" :cy="marker.y" r="4.5" />
          <g>
            <path v-for="t in zTicks" :key="'zt' + t.k" class="ixf-ticks" :d="`M${t.x.toFixed(1)} ${ax.box.t}v-5`" />
            <text v-for="t in zTicks" :key="'zl' + t.k" class="ixf-tl" :x="t.x" :y="ax.box.t - 9" text-anchor="middle">{{ t.text }}</text>
            <text class="ixf-label" :x="ax.box.l - 20" :y="ax.box.t - 9" text-anchor="end"><tspan class="ixf-it">z</tspan></text>
            <text class="ghe-z" :x="marker.tx" :y="ax.box.t - 27" text-anchor="middle"><tspan class="ixf-it">z</tspan> = {{ zText }}</text>
          </g>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="x" label="value *x*" :min="xLo" :max="xHi" :step="STEP" :format="{ digits: 1, trim: 0 }" :unit="unit" :stops="xStops" />
      <DemoSlider v-model="sigma" label="width *σ*" :min="sigmaMin" :max="sigmaMax" :step="0.5" :format="{ digits: 1 }" :unit="unit" :stops="sStops" :stop-format="{ digits: 1, trim: 0 }" />
      <DemoButtons :buttons="buttons" :active="active" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout">
        <template v-if="state.curve && !state.widths">
          <span class="demo-row-label"><span class="dm-sym">height ÷ top = <i class="dm-i">e</i><sup>−<i class="dm-i">z</i>²/2</sup></span></span>
          <span class="demo-row-value">{{ ratioText(ratio(z)) }}</span>
          <span class="demo-row-label">curve per bin</span>
          <span class="demo-row-value">{{ perBinText(perBin(x)) }}</span>
        </template>
        <table v-if="state.widths" class="demo-table">
          <thead>
            <tr><th><DemoSym text="*z*" /></th><th>height ÷ top</th><th>per bin</th><th><DemoSym text="bins: *n* ± √*n*" /></th></tr>
          </thead>
          <tbody>
            <tr v-for="r in table" :key="r.k" :class="{ on: r.on }"><td>{{ r.z }}</td><td>{{ r.ratio }}</td><td>{{ r.perBin }}</td><td>{{ r.bins }}</td></tr>
          </tbody>
        </table>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.ghe-bin { fill: color-mix(in srgb, var(--fg) 30%, transparent); stroke: var(--fg); stroke-width: 1; }
/* the marker, its bin and its z: the accent */
.ghe-held { fill: none; stroke: var(--accent); stroke-width: 2; }
.ghe-mark { stroke: var(--accent); stroke-width: 1.6; }
.ghe-grip { fill: var(--accent); }
.ghe-z { fill: var(--accent); font-size: var(--fig-tick-label); }
</style>
