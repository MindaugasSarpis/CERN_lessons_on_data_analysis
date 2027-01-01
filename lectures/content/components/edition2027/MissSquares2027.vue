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
    sizes     true: at stage 2 the buttons "squares" and "sizes" choose what is
              added up. "sizes" drops the signs and adds the misses themselves:
              the squares leave the plot, the curve is that sum against μ, with
              its flat part (between the two middle values) marked
    xLabel, yLabel, unit   the axes' words ("year", "temperature (°C)", "°C")
    syncId    a suffix for a second copy on one slide

  Week 8 (the four bill lengths), every prop below active only with `field`:
    field     the key of a plain list of values in the file; x is i = 1 … N
    min, max, step   the slider (in place of muMin, muMax, muStep)
    lineLabel, meanLabel   the words on the line: "line at 39.5 mm" off the
              mean, and on it "= 38.9 mm" after the letter meanLabel ("x")
              with a bar over it (MeanBar.vue); the slider is "line (mm)"
    valueSymbol, diffLabel   the table's heads, in the kit's symbol markup:
              "*x_i*", "*x_i* − line"; on the mean the second is x_i minus
              the barred letter, "(deviation)"
    diffSumLabel, sumLabel   the two readouts ("sum of the differences",
              "sum of the squares")
    instruction   the line at the foot
    presets   a text among them ("the mean") is the mean's button
  With `field` no μ, y, S, d or "miss" is written anywhere (the labels and
  both aria-labels use the words above): μ is week 9's, y, S and the miss
  are week 10's. Values and differences print with the data's decimals,
  squares with two. The species own --c1 to --c3 in week 8, so the line is
  --fg off the mean and --c4 on it (the mean's colour in the week's figures)
  and the sticks and squares take the line's colour. The y-range reaches
  from the smallest of (values, min) to the largest of (values, max).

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
    sizes      the sum is 3.18 °C at 7.55, 8, 8.095 and 8.46, flat between 7.55
               and 8.46; 3.26 at 8.5 (p10.json four_sizes_and_squares)

  Numbers checked, week 8 (data2027/p8_penguins.json, key "four_bills": 39.1,
  39.5, 40.3, 36.7 mm; p8.json misssquares_sum_at_*; brief P8, section 3.1):
    the mean   38.9: differences +0.2, +0.6, +1.4, −2.2, sum 0;
               squares 0.04, 0.36, 1.96, 4.84, sum 7.20 mm²
    39.5       −0.4, 0.0, +0.8, −2.8; 0.16, 0.00, 0.64, 7.84 = 8.64
    38         +1.1, +1.5, +2.3, −1.3; 1.21, 2.25, 5.29, 1.69 = 10.44
    37.5       2.56, 4.00, 7.84, 0.64 = 15.04 · 39.0: 7.24 · 40.5: 17.44
    slider     37.5 to 40.5 in steps of 0.1; buttons "39.5", "38", "the mean"
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import MeanBar from '../MeanBar.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, pathOf, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { mean, sum, sumSquares } from 'slidev-addon-course/demo/fits.js'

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
  sizes: { type: Boolean, default: false },
  xLabel: { type: String, default: 'year' },
  yLabel: { type: String, default: 'temperature (°C)' },
  unit: { type: String, default: '°C' },
  syncId: { type: String, default: '' },
  // week 8: a plain list of values and every word a prop (header)
  field: { type: String, default: '' },
  min: { type: Number, default: null },
  max: { type: Number, default: null },
  step: { type: Number, default: null },
  lineLabel: { type: String, default: 'line at' },
  meanLabel: { type: String, default: 'x' },
  valueSymbol: { type: String, default: '*x_i*' },
  diffLabel: { type: String, default: '*x_i* − line' },
  diffSumLabel: { type: String, default: 'sum of the differences' },
  sumLabel: { type: String, default: 'sum of the squares' },
  instruction: { type: String, default: '' },
})

const data = useData(() => props.src)
const byField = computed(() => props.field !== '')
const ys = computed(() => (byField.value ? data.value?.[props.field] : data.value?.[props.series]?.means) ?? [])
const xs = computed(() => (byField.value ? ys.value.map((_, k) => k + 1) : data.value?.[props.series]?.years ?? []))
const ready = computed(() => ys.value.length > 0)
const stage = computed(() => {
  const named = { misses: 0, squares: 1, curve: 2 }[props.stage]
  return Math.max(0, Math.min(2, named ?? Math.round(Number(props.stage) || 0)))
})

const best = computed(() => (ready.value ? Number(mean(ys.value).toPrecision(12)) : 0))
const lo = computed(() => (byField.value ? props.min : null) ?? props.muMin ?? Math.floor(Math.min(...ys.value)))
const hi = computed(() => (byField.value ? props.max : null) ?? props.muMax ?? Math.ceil(Math.max(...ys.value) * 2) / 2)
const step = computed(() => (byField.value ? props.step : null) ?? props.muStep)
const state = useDemoSync(`MissSquares${props.syncId}`, { mu: props.mu, how: 'squares' })
// what is added up: the squares, or (with `sizes`, once the curve is drawn) the sizes of the misses
const bySize = computed(() => props.sizes && !byField.value && stage.value >= 2 && state.how === 'sizes')
// μ: the opening value until the data says otherwise; "the mean" is not on the slider's grid
const mu = computed({
  get: () => state.mu ?? Math.round(best.value * 2) / 2,
  set: (v) => { state.mu = Number(Math.min(hi.value, Math.max(lo.value, v)).toPrecision(12)) },
})
const snap = (v) => lo.value + Math.round((v - lo.value) / step.value) * step.value
const presets = computed(() => {
  const list = props.presets ?? [Math.floor(best.value * 2) / 2, Math.floor(best.value * 2) / 2 + 0.5]
  // a text among the presets is the mean's button, with that text; otherwise "the mean" follows the numbers
  const named = list.find((v) => typeof v === 'string')
  return [...list.filter((v) => typeof v === 'number').map((v) => ({ id: v, label: fmt(v) })), { id: 'mean', label: named ?? 'the mean' }]
})
const onMean = computed(() => Math.abs(mu.value - best.value) < 1e-9)
const activePreset = computed(() => (Math.abs(mu.value - best.value) < 1e-9 ? 'mean' : presets.value.find((p) => typeof p.id === 'number' && Math.abs(p.id - mu.value) < 1e-9)?.id ?? null))
function pick(id) { mu.value = id === 'mean' ? best.value : id }

// ---- the numbers ----------------------------------------------------------------------------
const clean = (v) => Number(v.toPrecision(12))
// week 8: the decimals the data and the slider's step are written with (39.1 and 0.1: one)
const decimalsOf = (v) => (String(clean(v)).split('.')[1] ?? '').length
const dec = computed(() => Math.max(decimalsOf(step.value), ...ys.value.map(decimalsOf)))
const diffFormat = computed(() => (byField.value ? { digits: dec.value + 2, trim: dec.value } : { digits: 3, trim: 2 }))
const valueText = (y) => fmt(y, { digits: byField.value ? dec.value : 2 })
const rows = computed(() => ys.value.map((y, i) => {
  const d = clean(y - mu.value)
  const sq = clean(d * d)
  return {
    i,
    x: xs.value[i],
    y,
    d,
    sq,
    miss: fmt(d, { ...diffFormat.value, sign: true }),
    square: fmt(sq, { digits: 2 }),
    exact: Math.abs(sq * 100 - Math.round(sq * 100)) < 1e-7,
    side: d > 0 ? 'up' : d < 0 ? 'down' : 'zero',
  }
}))
const S = computed(() => clean(sum(rows.value.map((r) => r.sq))))
const missTotal = computed(() => clean(sum(ys.value) - ys.value.length * mu.value))
const sizeSum = computed(() => clean(sum(rows.value.map((r) => Math.abs(r.d)))))
const slope = computed(() => clean(-2 * missTotal.value))
const missSum = computed(() => rows.value.map((r, j) => {
  const m = fmt(Math.abs(r.d), diffFormat.value)
  if (j === 0) return r.d < 0 ? `−${m}` : m
  return `${r.d < 0 ? '−' : '+'} ${m}`
}).join(' '))
const approx = computed(() => (rows.value.every((r) => r.exact) ? '=' : '≈'))
const lineText = computed(() => `${muText.value} ${props.unit}`)
const totalText = computed(() => (missTotal.value === 0 ? '0' : fmt(missTotal.value, { ...diffFormat.value, sign: true })))
const readout = computed(() => {
  if (byField.value) {
    const out = [
      { wide: props.diffSumLabel, tone: 'dim' },
      { wide: `${missSum.value} = ${totalText.value} ${props.unit}` },
    ]
    if (stage.value >= 1) {
      out.push({ wide: props.sumLabel, tone: 'dim' })
      out.push({ wide: `${rows.value.map((r) => r.square).join(' + ')} ${approx.value} ${fmt(S.value, { digits: 2 })} ${props.unit}²`, tone: onMean.value ? 'mean' : null })
    }
    return out
  }
  const out = [
    { wide: `Σ *d_i* = ${missSum.value} = ${fmt(missTotal.value, { digits: 3, trim: 2, sign: true })} ${props.unit}` },
  ]
  if (bySize.value) out.push({ wide: `sizes: ${rows.value.map((r) => fmt(Math.abs(r.d), diffFormat.value)).join(' + ')} = ${fmt(sizeSum.value, { digits: 3, trim: 2 })} ${props.unit}`, tone: 'accent' })
  else if (stage.value >= 1) out.push({ wide: `*S* = ${rows.value.map((r) => r.square).join(' + ')} ${approx.value} ${fmt(S.value, { digits: 2 })} ${props.unit}²`, tone: 'accent' })
  if (stage.value >= 2 && props.tangent) out.push({ label: 'slope of *S*, [*dS*|*dμ*]', value: fmt(slope.value, { digits: 2, sign: true }), unit: props.unit })
  return out
})

// ---- left: the values, the line μ, the misses ----------------------------------------------------
const left = usePlotBox()
const reach = computed(() => Math.max(Math.max(...ys.value) - lo.value, hi.value - Math.min(...ys.value)))   // the largest miss the slider allows
// week 8: a value may lie outside the slider's range (36.7 under 37.5), so the y-range takes the values too
const yLo = computed(() => (byField.value ? Math.min(lo.value, ...ys.value) : lo.value))
const yHi = computed(() => (byField.value ? Math.max(hi.value, ...ys.value) : hi.value))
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
  const needY = yHi.value - yLo.value + 0.9
  const ppu = Math.min(pw / needX, ph / needY)                 // px per unit, both axes
  const yc = (yLo.value + yHi.value) / 2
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
const Sof = (m) => (bySize.value ? sum(ys.value.map((y) => Math.abs(y - m))) : sumSquares(ys.value, m))
// the sum of the sizes is smallest anywhere between the two middle values
const flat = computed(() => {
  const v = [...ys.value].sort((a, b) => a - b)
  const [a, b] = [v[Math.floor((v.length - 1) / 2)], v[Math.ceil((v.length - 1) / 2)]]
  return { a, b, y: sum(v.map((y) => Math.abs(y - a))) }
})
const sTop = computed(() => {
  const top = Math.max(Sof(lo.value), Sof(hi.value))
  const step = niceStep(top, 4)
  return Math.ceil(top / step) * step
})
const rax = useAxis(() => ({
  x: { min: lo.value, max: hi.value, step: niceStep(hi.value - lo.value, 4), minor: 5, label: `*μ* (${props.unit})` },
  y: { min: 0, max: sTop.value, step: niceStep(sTop.value, 4), minor: 5, label: bySize.value ? `sum of sizes (${props.unit})` : `*S* (${props.unit}²)` },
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
const leftLabel = computed(() => (byField.value
  ? `The values and the ${onMean.value ? `mean ${lineText.value}` : `${props.lineLabel} ${lineText.value}`}; differences ${rows.value.map((r) => r.miss).join(', ')}`
  : `The values and the line mu = ${muText.value}; misses ${rows.value.map((r) => r.miss).join(', ')}`))
</script>

<template>
  <DemoFrame class="mss" :class="{ 'mss-field': byField, 'mss-mean': byField && onMean }" :ready="ready" side="20.5rem" :instruction="instruction || 'Move μ: the slider, or drag the line.'">
    <template #plot>
      <DemoPlot
        v-slot="{ id }"
        :box="left"
        interactive
        :label="leftLabel"
        @press="setFromLeft"
        @drag="setFromLeft"
      >
        <g v-if="lax.ready" :clip-path="`url(#${id})`">
          <g v-if="stage >= 1 && !bySize">
            <rect v-for="s in sticks" :key="'q' + s.i" class="mss-square" :class="`mss-${s.side}`" :x="s.sq.x" :y="s.sq.y" :width="s.sq.s" :height="s.sq.s" />
          </g>
          <line class="dm-line" :x1="lax.box.l" :x2="lax.box.r" :y1="lax.y(mu)" :y2="lax.y(mu)" />
          <line v-for="s in sticks" :key="'s' + s.i" class="mss-stick" :class="`mss-${s.side}`" :x1="s.px" :x2="s.px" :y1="s.yl" :y2="s.yp" />
          <circle v-for="s in sticks" :key="'p' + s.i" class="dm-point" :cx="s.px" :cy="s.yp" r="4.5" />
          <text v-for="s in sticks" :key="'l' + s.i" class="mss-lab dm-halo ixf-text" :class="`mss-${s.side}`" :x="s.lab.x" :y="s.lab.y">{{ s.miss }}</text>
          <text v-if="byField" class="mss-line-text dm-halo" :x="lax.box.r - 8" :y="lax.y(mu) - 7" text-anchor="end"><template v-if="onMean"><MeanBar svg :letter="meanLabel" /> = {{ lineText }}</template><template v-else>{{ lineLabel }} {{ lineText }}</template></text>
          <text v-else class="dm-text-accent dm-halo" :x="lax.box.r - 8" :y="lax.y(mu) - 7" text-anchor="end"><tspan class="ixf-it">μ</tspan> = {{ muText }}</text>
        </g>
        <DemoAxes :axis="lax" :clip="id" />
      </DemoPlot>
    </template>

    <template #controls>
      <DemoSlider v-model="mu" :label="byField ? `line (${unit})` : 'the guess *μ*'" :min="lo" :max="hi" :step="step" :text="`${muText} ${unit}`" />
      <DemoButtons v-if="sizes && stage >= 2" label="add up the" :buttons="[{ id: 'squares', label: 'squares' }, { id: 'sizes', label: 'sizes' }]" :active="state.how" @press="(id) => (state.how = id)" />
      <DemoButtons :buttons="presets" :active="activePreset" reset @press="pick" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoPlot
        v-if="stage >= 2"
        v-slot="{ id }"
        class="mss-right"
        :box="right"
        interactive
        :label="bySize ? `the sum of the sizes against mu; at mu = ${muText}, ${fmt(sizeSum, { digits: 2 })}; the same from ${fmt(flat.a)} to ${fmt(flat.b)}` : `S against mu; at mu = ${muText}, S = ${fmt(S, { digits: 2 })}; lowest at ${fmt(best, { digits: 3 })}`"
        @press="setFromRight"
        @drag="setFromRight"
      >
        <template v-if="rax.ready">
          <template v-if="!bySize">
            <line class="dm-ref" :x1="rax.x(best)" :x2="rax.x(best)" :y1="rax.box.t" :y2="rax.box.b" />
            <text class="dm-text-dim dm-halo" :x="rax.x(best) + 6" :y="rax.box.t + 16">{{ fmt(best, { digits: 3, trim: 1 }) }}</text>
          </template>
          <template v-else>
            <line v-for="v in [flat.a, flat.b]" :key="'f' + v" class="dm-ref" :x1="rax.x(v)" :x2="rax.x(v)" :y1="rax.y(flat.y)" :y2="rax.box.b" />
            <text class="dm-text-dim dm-halo" :x="rax.x(flat.a) - 5" :y="rax.box.b - 8" text-anchor="end">{{ fmt(flat.a) }}</text>
            <text class="dm-text-dim dm-halo" :x="rax.x(flat.b) + 5" :y="rax.box.b - 8">{{ fmt(flat.b) }}</text>
          </template>
          <g :clip-path="`url(#${id})`">
            <path class="dm-line" :d="curve" />
            <line v-if="bySize" class="mss-flat" :x1="rax.x(flat.a)" :x2="rax.x(flat.b)" :y1="rax.y(flat.y)" :y2="rax.y(flat.y)" />
            <line v-if="tangent && tangentLine && !bySize" class="dm-tangent" v-bind="tangentLine" />
          </g>
          <circle v-if="!bySize" class="dm-dot-open" :cx="rax.x(best)" :cy="rax.y(Sof(best))" r="4" />
          <circle class="dm-dot-fg" :cx="rax.x(mu)" :cy="rax.y(Sof(mu))" r="5.5" />
        </template>
        <DemoAxes :axis="rax" :clip="id" />
      </DemoPlot>
      <table v-else class="demo-table mss-table">
        <thead>
          <tr v-if="byField">
            <th>{{ xLabel }}</th>
            <th><DemoSym :text="valueSymbol" /></th>
            <th v-if="onMean"><DemoSym text="*x_i* − " /><MeanBar :letter="meanLabel" /> (deviation)</th>
            <th v-else><DemoSym :text="diffLabel" /></th>
            <th :class="{ 'mss-off': stage < 1 }">squared</th>
          </tr>
          <tr v-else>
            <th>{{ xLabel }}</th>
            <th><i class="dm-i">y<sub>i</sub></i></th>
            <th>miss <i class="dm-i">d<sub>i</sub></i></th>
            <th :class="{ 'mss-off': stage < 1 }"><i class="dm-i">d<sub>i</sub></i>²</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="r in rows" :key="r.i">
            <td>{{ r.x }}</td>
            <td>{{ valueText(r.y) }}</td>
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
.mss-flat { stroke: var(--demo-c2); stroke-width: 4; stroke-linecap: round; }
.mss-right { flex: 1 1 0; }
.mss-off { visibility: hidden; }
.mss-t-up { color: var(--demo-c2) !important; }
.mss-t-down { color: var(--demo-c2) !important; }
/* week 8: the line, the sticks and the squares in one colour, --fg off the mean and --c4 on it */
.mss-field { --mss-line: var(--fg); }
.mss-field.mss-mean { --mss-line: var(--demo-c4); }
.mss-field .dm-line { stroke: var(--mss-line); }
.mss-field .mss-line-text { fill: var(--mss-line); font-size: var(--fig-tick-label); }
.mss-field .mss-stick.mss-up,
.mss-field .mss-stick.mss-down { stroke: var(--mss-line); }
.mss-field .mss-square.mss-up,
.mss-field .mss-square.mss-down { fill: color-mix(in srgb, var(--mss-line) 16%, transparent); stroke: var(--mss-line); }
.mss-field .mss-lab.mss-up,
.mss-field .mss-lab.mss-down { fill: var(--mss-line); }
.mss-field .mss-t-up,
.mss-field .mss-t-down { color: var(--fg-2) !important; }
.mss-field.mss-mean .mss-t-up,
.mss-field.mss-mean .mss-t-down { color: var(--demo-c4) !important; }
.mss-field :deep(.demo-tone-mean) { color: var(--demo-c4); }
</style>
