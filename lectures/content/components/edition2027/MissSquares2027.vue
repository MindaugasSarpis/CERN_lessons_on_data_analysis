<!--
  MissSquares (2027) — one number μ for a few values, how far it misses each
  of them, the misses squared, and their sum S as μ moves.

    <MissSquares src="p10_yearly_means" :stage="$clicks" :mu="8" class="fig-fill mt-sm" />

  Props
    src       the data file (data2027/<src>.json); series: the key in it that
              holds { years, means } (default "four")
    stage     0 the misses · 1 + their squares and the sum S · 2 + S against μ
              (a number, so `:stage="$clicks"` builds the picture on clicks;
              the names 'misses', 'squares', 'curve' are read too)
    mu        the guess shown first
    tangent   true: the tangent of S at μ and its slope (off by default: a
              deck draws no tangent before it has defined one)
    muMin, muMax, muStep   the slider (default: from the whole unit below the
              smallest value to the half unit above the largest, steps of 0.005)
    presets   the buttons before "the mean" (default: the half units on each
              side of the mean)
    xLabel, yLabel, unit   the axes' words ("year", "temperature (°C)", "°C")
    syncId    a suffix for a second copy on one slide

  Draws. Left: the values against their year, the line μ, a stick from the
  line to each point with its miss d_i = y_i − μ, signed (all in one colour, --c2,
  as the static figure of the misses), from stage 1 each miss as a square on its stick; both
  axes have the same number of px per unit, so a square is square. No error
  bars. Right: the misses and squares as a table; at stage 2 S(μ) for the
  slider's range, the point at μ, the lowest point marked with its μ.
  A press or a drag in a plot moves μ.

  Numbers checked (data2027/p10_yearly_means.json, key "four": 7.05, 7.55,
  8.46, 9.32 °C for 2021–2024; brief P10, section 1.3):
    μ = 8      misses −0.95, −0.45, +0.46, +1.32, sum +0.38;
               squares 0.90, 0.20, 0.21, 1.74, S ≈ 3.06 (3.059); slope −0.76
    μ = 8.5    misses −1.45, −0.95, −0.04, +0.82, sum −1.62; S ≈ 3.68 (3.679); slope +3.24
    the mean   8.095: misses −1.045, −0.545, +0.365, +1.225, sum 0; S ≈ 3.02 (3.0229); slope 0
    slider     7 to 9.5 in steps of 0.005; buttons "8", "8.5", "the mean"
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from '../demo/DemoFrame.vue'
import DemoPlot from '../demo/DemoPlot.vue'
import DemoAxes from '../demo/DemoAxes.vue'
import DemoSlider from '../demo/DemoSlider.vue'
import DemoButtons from '../demo/DemoButtons.vue'
import DemoReadout from '../demo/DemoReadout.vue'
import { useData } from '../demo/useData.js'
import { useDemoSync } from '../demo/useDemoSync.js'
import { useAxis, usePlotBox, pathOf, niceStep } from '../demo/useAxis.js'
import { fmt } from '../demo/fmt.js'
import { mean, sum, sumSquares } from '../demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  series: { type: String, default: 'four' },
  stage: { type: [Number, String], default: 2 },
  mu: { type: Number, default: null },
  tangent: { type: Boolean, default: false },
  muMin: { type: Number, default: null },
  muMax: { type: Number, default: null },
  muStep: { type: Number, default: 0.005 },
  presets: { type: Array, default: null },
  xLabel: { type: String, default: 'year' },
  yLabel: { type: String, default: 'temperature (°C)' },
  unit: { type: String, default: '°C' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const xs = computed(() => data.value?.[props.series]?.years ?? [])
const ys = computed(() => data.value?.[props.series]?.means ?? [])
const ready = computed(() => ys.value.length > 0)
const stage = computed(() => {
  const named = { misses: 0, squares: 1, curve: 2 }[props.stage]
  return Math.max(0, Math.min(2, named ?? Math.round(Number(props.stage) || 0)))
})

const best = computed(() => (ready.value ? Number(mean(ys.value).toPrecision(12)) : 0))
const lo = computed(() => props.muMin ?? Math.floor(Math.min(...ys.value)))
const hi = computed(() => props.muMax ?? Math.ceil(Math.max(...ys.value) * 2) / 2)
const state = useDemoSync(`MissSquares${props.syncId}`, { mu: props.mu })
// μ: the opening value until the data says otherwise; "the mean" is not on the slider's grid
const mu = computed({
  get: () => state.mu ?? Math.round(best.value * 2) / 2,
  set: (v) => { state.mu = Number(Math.min(hi.value, Math.max(lo.value, v)).toPrecision(12)) },
})
const snap = (v) => lo.value + Math.round((v - lo.value) / props.muStep) * props.muStep
const presets = computed(() => {
  const list = props.presets ?? [Math.floor(best.value * 2) / 2, Math.floor(best.value * 2) / 2 + 0.5]
  return [...list.map((v) => ({ id: v, label: fmt(v) })), { id: 'mean', label: 'the mean' }]
})
const activePreset = computed(() => (Math.abs(mu.value - best.value) < 1e-9 ? 'mean' : presets.value.find((p) => typeof p.id === 'number' && Math.abs(p.id - mu.value) < 1e-9)?.id ?? null))
function pick(id) { mu.value = id === 'mean' ? best.value : id }

// ---- the numbers ----------------------------------------------------------------------------
const clean = (v) => Number(v.toPrecision(12))
const rows = computed(() => ys.value.map((y, i) => {
  const d = clean(y - mu.value)
  const sq = clean(d * d)
  return {
    i,
    x: xs.value[i],
    y,
    d,
    sq,
    miss: fmt(d, { digits: 3, trim: 2, sign: true }),
    square: fmt(sq, { digits: 2 }),
    exact: Math.abs(sq * 100 - Math.round(sq * 100)) < 1e-7,
    side: d > 0 ? 'up' : d < 0 ? 'down' : 'zero',
  }
}))
const S = computed(() => clean(sum(rows.value.map((r) => r.sq))))
const missTotal = computed(() => clean(sum(ys.value) - ys.value.length * mu.value))
const slope = computed(() => clean(-2 * missTotal.value))
const missSum = computed(() => rows.value.map((r, j) => {
  const m = fmt(Math.abs(r.d), { digits: 3, trim: 2 })
  if (j === 0) return r.d < 0 ? `−${m}` : m
  return `${r.d < 0 ? '−' : '+'} ${m}`
}).join(' '))
const approx = computed(() => (rows.value.every((r) => r.exact) ? '=' : '≈'))
const readout = computed(() => {
  const out = [
    { wide: `Σ *d_i* = ${missSum.value} = ${fmt(missTotal.value, { digits: 3, trim: 2, sign: true })} ${props.unit}` },
  ]
  if (stage.value >= 1) out.push({ wide: `*S* = ${rows.value.map((r) => r.square).join(' + ')} ${approx.value} ${fmt(S.value, { digits: 2 })} ${props.unit}²`, tone: 'accent' })
  if (stage.value >= 2 && props.tangent) out.push({ label: 'slope of *S*, [d*S*|d*μ*]', value: fmt(slope.value, { digits: 2, sign: true }), unit: props.unit })
  return out
})

// ---- left: the values, the line μ, the misses ----------------------------------------------------
const left = usePlotBox()
const reach = computed(() => Math.max(Math.max(...ys.value) - lo.value, hi.value - Math.min(...ys.value)))   // the largest miss the slider allows
const COL = 0.8
const lgeo = computed(() => {
  // x in "columns": point k at k; one column is 0.8 of `reach` in units of y, so a square meets the
  // next stick only when its miss is above 0.8 of the largest one
  const m = { l: 56, r: 14, t: 12, b: 46 }
  const pw = Math.max(1, left.w - m.l - m.r)
  const ph = Math.max(1, left.h - m.t - m.b)
  const n = ys.value.length
  const colw = COL * reach.value                                // one column, in units of y
  const needX = (n - 1) * colw + (0.3 + 1.06) * reach.value     // a margin, the columns, the last square
  const needY = hi.value - lo.value + 0.9
  const ppu = Math.min(pw / needX, ph / needY)                 // px per unit, both axes
  const yc = (lo.value + hi.value) / 2
  const half = ph / ppu / 2
  const x0 = (-0.3 * reach.value - (pw / ppu - needX) / 2) / colw
  return { ppu, x0, y0: yc - half, y1: yc + half, xmax: x0 + pw / ppu / colw }
})
const lax = useAxis(() => ({
  x: { min: lgeo.value.x0, max: lgeo.value.xmax, ticks: xs.value.map((_, k) => k), format: (k) => String(xs.value[k] ?? ''), label: props.xLabel },
  y: { min: lgeo.value.y0, max: lgeo.value.y1, step: niceStep(lgeo.value.y1 - lgeo.value.y0, 5), minor: 5, label: props.yLabel },
}), left)
const sticks = computed(() => {
  const a = lax.value
  if (!a.ready) return []
  const yl = a.y(mu.value)
  return rows.value.map((r) => {
    const x = a.x(r.i)
    const yp = a.y(r.y)
    const s = Math.abs(r.d) * lgeo.value.ppu
    return { ...r, px: x, yl, yp, sq: { x, y: Math.min(yl, yp), s }, lab: { x: x - 3, y: r.d >= 0 ? yp - 9 : yp + 19 } }
  })
})

// ---- right: S against μ --------------------------------------------------------------------------
const right = usePlotBox()
const Sof = (m) => sumSquares(ys.value, m)
const sTop = computed(() => {
  const top = Math.max(Sof(lo.value), Sof(hi.value))
  const step = niceStep(top, 4)
  return Math.ceil(top / step) * step
})
const rax = useAxis(() => ({
  x: { min: lo.value, max: hi.value, step: niceStep(hi.value - lo.value, 4), minor: 5, label: `*μ* (${props.unit})` },
  y: { min: 0, max: sTop.value, step: niceStep(sTop.value, 4), minor: 5, label: `*S* (${props.unit}²)` },
  margin: { l: 50 },
}), right)
const curve = computed(() => (rax.value.ready ? pathOf(rax.value, Sof, lo.value, hi.value) : ''))
const tangentLine = computed(() => {
  const a = rax.value
  if (!a.ready) return null
  const x = a.x(mu.value)
  const y = a.y(Sof(mu.value))
  const dy = (a.y(1) - a.y(0)) * slope.value / (a.x(1) - a.x(0))     // px of y per px of x
  const len = Math.hypot(1, dy)
  const L = 52
  return { x1: x - L / len, y1: y - (dy * L) / len, x2: x + L / len, y2: y + (dy * L) / len }
})

function setFromLeft(p) { mu.value = snap(lax.value.yInv(p.y)) }
function setFromRight(p) { mu.value = snap(rax.value.xInv(p.x)) }
const muText = computed(() => fmt(mu.value, { digits: 3, trim: 1 }))
</script>

<template>
  <DemoFrame class="mss" :ready="ready" side="20.5rem" instruction="Move μ: the slider, or drag the line.">
    <template #plot>
      <DemoPlot
        v-slot="{ id }"
        :box="left"
        interactive
        :label="`The values and the line mu = ${muText}; misses ${rows.map((r) => r.miss).join(', ')}`"
        @press="setFromLeft"
        @drag="setFromLeft"
      >
        <g v-if="lax.ready" :clip-path="`url(#${id})`">
          <g v-if="stage >= 1">
            <rect v-for="s in sticks" :key="'q' + s.i" class="mss-square" :class="`mss-${s.side}`" :x="s.sq.x" :y="s.sq.y" :width="s.sq.s" :height="s.sq.s" />
          </g>
          <line class="dm-line" :x1="lax.box.l" :x2="lax.box.r" :y1="lax.y(mu)" :y2="lax.y(mu)" />
          <line v-for="s in sticks" :key="'s' + s.i" class="mss-stick" :class="`mss-${s.side}`" :x1="s.px" :x2="s.px" :y1="s.yl" :y2="s.yp" />
          <circle v-for="s in sticks" :key="'p' + s.i" class="dm-point" :cx="s.px" :cy="s.yp" r="4.5" />
          <text v-for="s in sticks" :key="'l' + s.i" class="mss-lab dm-halo ixf-text" :class="`mss-${s.side}`" :x="s.lab.x" :y="s.lab.y">{{ s.miss }}</text>
          <text class="dm-text-accent dm-halo" :x="lax.box.r - 8" :y="lax.y(mu) - 7" text-anchor="end"><tspan class="ixf-it">μ</tspan> = {{ muText }}</text>
        </g>
        <DemoAxes :axis="lax" :clip="id" />
      </DemoPlot>
    </template>

    <template #controls>
      <DemoSlider v-model="mu" label="the guess *μ*" :min="lo" :max="hi" :step="muStep" :text="`${muText} ${unit}`" />
      <DemoButtons :buttons="presets" :active="activePreset" reset @press="pick" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoPlot
        v-if="stage >= 2"
        v-slot="{ id }"
        class="mss-right"
        :box="right"
        interactive
        :label="`S against mu; at mu = ${muText}, S = ${fmt(S, { digits: 2 })}; lowest at ${fmt(best, { digits: 3 })}`"
        @press="setFromRight"
        @drag="setFromRight"
      >
        <template v-if="rax.ready">
          <line class="dm-ref" :x1="rax.x(best)" :x2="rax.x(best)" :y1="rax.box.t" :y2="rax.box.b" />
          <text class="dm-text-dim dm-halo" :x="rax.x(best) + 6" :y="rax.box.t + 16">{{ fmt(best, { digits: 3, trim: 1 }) }}</text>
          <g :clip-path="`url(#${id})`">
            <path class="dm-line" :d="curve" />
            <line v-if="tangent && tangentLine" class="dm-tangent" v-bind="tangentLine" />
          </g>
          <circle class="dm-dot-open" :cx="rax.x(best)" :cy="rax.y(Sof(best))" r="4" />
          <circle class="dm-dot-fg" :cx="rax.x(mu)" :cy="rax.y(Sof(mu))" r="5.5" />
        </template>
        <DemoAxes :axis="rax" :clip="id" />
      </DemoPlot>
      <table v-else class="demo-table mss-table">
        <thead>
          <tr>
            <th>{{ xLabel }}</th>
            <th><i class="dm-i">y<sub>i</sub></i></th>
            <th>miss <i class="dm-i">d<sub>i</sub></i></th>
            <th :class="{ 'mss-off': stage < 1 }"><i class="dm-i">d<sub>i</sub></i>²</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="r in rows" :key="r.i">
            <td>{{ r.x }}</td>
            <td>{{ fmt(r.y, { digits: 2 }) }}</td>
            <td :class="`mss-t-${r.side}`">{{ r.miss }}</td>
            <td :class="{ 'mss-off': stage < 1 }">{{ r.square }}</td>
          </tr>
        </tbody>
      </table>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.mss-stick { stroke-width: 2.2; }
.mss-stick.mss-up { stroke: var(--demo-c2); }
.mss-stick.mss-down { stroke: var(--demo-c2); }
.mss-square { stroke-width: 1.2; }
.mss-square.mss-up { fill: color-mix(in srgb, var(--demo-c2) 16%, transparent); stroke: var(--demo-c2); }
.mss-square.mss-down { fill: color-mix(in srgb, var(--demo-c2) 16%, transparent); stroke: var(--demo-c2); }
.mss-square.mss-zero { display: none; }
.mss-lab.mss-up { fill: var(--demo-c2); }
.mss-lab.mss-down { fill: var(--demo-c2); }
.mss-lab.mss-zero { fill: var(--fg-2); }
.mss-right { flex: 1 1 0; }
.mss-off { visibility: hidden; }
.mss-t-up { color: var(--demo-c2) !important; }
.mss-t-down { color: var(--demo-c2) !important; }
</style>
