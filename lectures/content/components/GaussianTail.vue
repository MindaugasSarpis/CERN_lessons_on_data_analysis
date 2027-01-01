<!--
  GaussianTail — the tail mode of GaussianAreas: the share of a Gaussian at z
  or beyond, on a linear or a logarithmic height axis. Use it through
  GaussianAreas:

    <GaussianAreas src="p11_tail" mode="tail" :mu="0" :sigma="9.5" :mark="16.2" class="fig-fill mt-sm" />

  Props
    src        the data file: { mu, sigma, mark, label, seen, expected }: the
               centre and the width of the Gaussian, the value marked, the
               axis label ("quantity (unit)"); seen and expected, when the
               mark is their difference, are written at the mark
    mu, sigma, mark   the same three as the slide states them. They are
               compared with the file, rounded to the slide's decimals: a
               difference is a console error and the demo does not load
    z          the z shown first (default: that of the mark, to 0.01)
    zMax       the slider of z runs from 0 to this (6)
    instruction, syncId

  Draws the curve as its height ÷ its top, e^(−z²/2), over the quantity, with
  z on the upper edge; the area from z upward; the end dashed with its value;
  the mark as a line (at the mark's own z, the opening state, the end carries
  the mark's sum, "57 − 40.8 = 16.2"). In P11 the quantity is seen − expected for a window
  with background alone: centre 0, width √(N_bkg + (± of N_bkg)²), the
  scatter of the difference n − N_bkg; the mark is the excess of the first
  100 rows. "logarithmic axis" changes the height axis only (1 down to
  10⁻⁹), so the curve stays visible to z = 6.

  The two numbers in the plot keep clear of each other and of the frame: the
  end's value stands right of its line, and left of it while the end is below
  the mark or near the right edge; the mark's text stands left of its line at
  the foot, and right of it at the top while the end is below the mark. The
  logarithmic axis runs to 30, so the curve's top stays under those numbers.

  The tail area is p = erfc(z ÷ √2) ÷ 2 (demo/stats.js), printed to two
  significant digits, with 1 ÷ p as "1 in …".

  Numbers checked (data2027/p11_tail.json: mu 0, sigma 9.4742, mark 16.2,
  seen 57, expected 40.8; p11.json first100.*, tail.*)
    the mark: z = 16.2 ÷ 9.4742 = 1.71: p = 0.044, 1 in 23
    z = 0: 0.50, 1 in 2.0 · 1: 0.16, 1 in 6.3 · 2: 0.023, 1 in 44 · 3: 0.0013, 1 in 741
    4: 3.2 × 10⁻⁵, 1 in 31 574 · 5: 2.9 × 10⁻⁷, 1 in 3.5 million · 6: 9.9 × 10⁻¹⁰, 1 in 1.0 billion
    the excess at z = 1: 9.5; at 3: 3 × 9.4742 = 28.4; at 5: 47.4; at 6: 56.8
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
import { fmt, pow10, round } from 'slidev-addon-course/demo/fmt.js'
import { erfc } from 'slidev-addon-course/demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  mu: { type: Number, default: null },
  sigma: { type: Number, default: null },
  mark: { type: Number, default: null },
  z: { type: Number, default: null },
  zMax: { type: Number, default: 6 },
  instruction: { type: String, default: 'Set z and read the tail.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
// the slide's numbers are the file's, to the decimals the slide writes
const same = (stated, value) => stated == null || round(value, (String(stated).split('.')[1] || '').length) === stated
const agrees = computed(() => {
  const d = data.value
  return !!d && same(props.mu, d.mu) && same(props.sigma, d.sigma) && same(props.mark, d.mark)
})
watchEffect(() => {
  const d = data.value
  if (d && !agrees.value) console.error(`[GaussianAreas] the slide states centre ${props.mu}, width ${props.sigma}, mark ${props.mark}; ${props.src}.json holds ${d.mu}, ${d.sigma}, ${d.mark}`)
})
const ready = computed(() => agrees.value && data.value.sigma > 0)
const mu = computed(() => data.value.mu)
const sigma = computed(() => data.value.sigma)
const mark = computed(() => data.value.mark)
const zOfMark = computed(() => round((mark.value - mu.value) / sigma.value, 2))
// a number of the file is printed with the decimals it is stored with, one at most
const decimals = (v) => (Number.isInteger(v) ? 0 : 1)

// z: null until moved, so the opening state is the mark's z from the file
const state = useDemoSync(`GaussianTail${props.syncId}`, { z: props.z, log: false })
const z = computed({ get: () => state.z ?? zOfMark.value, set: (v) => { state.z = v } })
const p = computed(() => erfc(z.value / Math.SQRT2) / 2)
const at = computed(() => mu.value + z.value * sigma.value)

const FLOOR = 1e-9
const height = (x) => Math.exp(-0.5 * ((x - mu.value) / sigma.value) ** 2)
const xMin = computed(() => Math.floor((mu.value - 3 * sigma.value) / 5) * 5)
const xMax = computed(() => Math.ceil((mu.value + (props.zMax + 0.2) * sigma.value) / 5) * 5)
const box = usePlotBox()
const ax = useAxis(() => ({
  x: { min: xMin.value, max: xMax.value, step: 10, minor: 2, label: data.value.label || 'count' },
  y: state.log
    ? { min: FLOOR, max: 30, log: true, every: 3, label: 'height of the curve (top = 1)' }
    : { min: 0, max: 1.1, step: 0.2, minor: 2, label: 'height of the curve (top = 1)' },
  margin: { t: 38, l: 62 },
}), box)
const shown = (x) => (state.log ? Math.max(FLOOR, height(x)) : height(x))
const curve = computed(() => pathOf(ax.value, shown, xMin.value, xMax.value, 280))
const area = computed(() => {
  const A = ax.value
  const a = Math.max(xMin.value, at.value)
  const b = xMax.value
  if (b <= a) return ''
  const base = A.y(state.log ? FLOOR : 0).toFixed(1)
  let d = `M${A.x(a).toFixed(1)} ${base}`
  for (let i = 0; i <= 140; i++) {
    const x = a + ((b - a) * i) / 140
    d += `L${A.x(x).toFixed(1)} ${A.y(shown(x)).toFixed(1)}`
  }
  return `${d}L${A.x(b).toFixed(1)} ${base}Z`
})
const zTicks = computed(() => {
  const out = []
  for (let k = Math.ceil((xMin.value - mu.value) / sigma.value); k <= Math.floor((xMax.value - mu.value) / sigma.value); k++) {
    out.push({ k, x: ax.value.x(mu.value + k * sigma.value), text: fmt(k) })
  }
  return out
})
const endX = computed(() => ax.value.x(at.value))
const markX = computed(() => ax.value.x(mark.value))
// the mark's number moves aside while the end stands on it
const onMark = computed(() => Math.abs(endX.value - markX.value) < 3)
// below the mark the end's value stands left of its line and the mark's text right of its own,
// both above the curve, so neither is crossed by the other line or by the filled area; near
// the right edge the end's value stands left of its line too, inside the frame
const below = computed(() => !onMark.value && endX.value < markX.value)
const endLeft = computed(() => below.value || endX.value > ax.value.box.r - 45)
const markText = computed(() => {
  const d = data.value
  const value = fmt(mark.value, { digits: decimals(mark.value) })
  return d.seen != null && d.expected != null ? `${fmt(d.seen, { digits: decimals(d.seen) })} − ${fmt(d.expected, { digits: decimals(d.expected) })} = ${value}` : value
})
// at the mark's own z (the opening state) the end's value is written as the mark's sum
const endText = computed(() => (z.value === zOfMark.value ? markText.value : fmt(at.value, { digits: 1 })))
const markY = computed(() => (below.value ? ax.value.box.t + 17 : ax.value.box.b - 10))

function pText(v) {
  if (v >= 0.001) return fmt(v, { sig: 2 })
  let k = Math.floor(Math.log10(v))
  let m = round(v / 10 ** k, 1)
  if (m >= 10) { m = 1; k += 1 }
  return `${fmt(m, { digits: 1 })} × ${pow10(k)}`
}
function oneIn(v) {
  const n = 1 / v
  if (n < 10) return fmt(n, { digits: 1 })
  if (n < 1e6) return fmt(n, { digits: 0 })
  if (n < 1e9) return `${fmt(n / 1e6, { sig: 2 })} million`
  return `${fmt(n / 1e9, { sig: 2 })} billion`
}

const zButtons = computed(() => [1, 2, 3, 5].filter((v) => v <= props.zMax).map((v) => ({ id: `z${v}`, label: String(v), z: v })))
function setZ(id) { state.z = zButtons.value.find((b) => b.id === id).z }
const readout = computed(() => [
  { label: 'centre, width', value: `${fmt(mu.value, { digits: decimals(mu.value) })}, ${fmt(sigma.value, { digits: 1 })}` },
  { label: `${data.value.seen != null ? 'excess' : 'value'} at *z*`, value: fmt(at.value, { digits: 1 }) },
  { label: 'tail area *p*', value: pText(p.value), tone: 'accent' },
  { label: '1 in', value: oneIn(p.value), tone: 'accent' },
])
const label = computed(() => (ready.value ? `a Gaussian with centre ${fmt(mu.value, { digits: 1 })} and width ${fmt(sigma.value, { digits: 1 })}: the share at z = ${fmt(z.value, { digits: 2 })} or beyond is ${pText(p.value)}` : ''))
</script>

<template>
  <DemoFrame class="gtl" :ready="ready" side="16.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <path class="gtl-area" :d="area" />
            <path class="gtl-curve" :d="curve" />
            <line class="gtl-mark" :x1="markX" :x2="markX" :y1="ax.box.t" :y2="ax.box.b" />
            <line class="gtl-end" :x1="endX" :x2="endX" :y1="ax.box.t" :y2="ax.box.b" />
            <text v-if="!onMark" class="dm-text-dim dm-halo" :x="markX + (below ? 6 : -6)" :y="markY" :text-anchor="below ? 'start' : 'end'">{{ markText }}</text>
            <text class="dm-text dm-halo" :x="endX + (endLeft ? -6 : 6)" :y="ax.box.t + 17" :text-anchor="endLeft ? 'end' : 'start'">{{ endText }}</text>
          </g>
          <g>
            <path v-for="t in zTicks" :key="'zt' + t.k" class="ixf-ticks" :d="`M${t.x.toFixed(1)} ${ax.box.t}v-5`" />
            <text v-for="t in zTicks" :key="'zl' + t.k" class="ixf-tl" :x="t.x" :y="ax.box.t - 9" text-anchor="middle">{{ t.text }}</text>
            <text class="ixf-label" :x="ax.box.l - 20" :y="ax.box.t - 9" text-anchor="end"><tspan class="ixf-it">z</tspan></text>
          </g>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="z" label="*z*" :min="0" :max="zMax" :step="0.01" :format="{ digits: 2 }" />
      <DemoButtons label="*z*" :buttons="zButtons" :active="`z${z}`" @press="setZ" />
      <DemoButtons :buttons="[{ id: 'log', label: 'logarithmic axis' }]" :active="state.log ? 'log' : null" reset @press="state.log = !state.log" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
/* what background alone does: the week's second series colour */
.gtl-curve { fill: none; stroke: var(--demo-c2); stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }
.gtl-area { fill: var(--demo-c2); opacity: 0.32; }
.gtl-end { stroke: var(--demo-c2); stroke-width: 1.2; stroke-dasharray: 5 4; }
.gtl-mark { stroke: var(--dim); stroke-width: 1; }
</style>
