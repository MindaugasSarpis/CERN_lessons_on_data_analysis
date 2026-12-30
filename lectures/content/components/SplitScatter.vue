<!--
  SplitScatter — one scatter plot of two columns, first as one group and then
  split by a third column: r over all rows has one sign, r inside every group
  the other (Simpson's paradox), and the sign over all rows is the step from
  one group's means to another's.

    <SplitScatter src="p8_penguins" field="length_depth_species" unit="mm"
                  x-label="bill length (mm)" y-label="bill depth (mm)"
                  instruction="Guess the sign of r, then split by species."
                  class="fig-fill mt-sm" />

  Props
    src, field    the data file and the key of its list of [x, y, group]; the
                  key is looked up in the file and then under `group`
                  ("scatter.length_depth_species" names the same list)
    group         the file's section of scatter tables (default "scatter")
    unit          the unit of both columns
    xLabel, yLabel   the axes' words; their last word ("length", "depth")
                  names the column in the readout
    counted       what a row is (default "birds")
    splitLabel, meansLabel   the words of the two buttons (defaults "split by
                  species", "species means")
    xWords, yWords   [more, less] for the step between two groups' means
                  (defaults "longer", "shorter"; "deeper", "shallower")
    stepFrom, stepTo   the two groups of that step (default: the first and
                  the last by name)
    instruction   the line at the foot
    syncId        a suffix for a second copy on one slide

  Draws, in the look of the week's static figures (figures/src/p08_figures.py:
  viz_p08_r_two, viz_p08_depth_length_*). The groups are taken by name, in
  alphabetical order: colours --c1, --c2, --c3 and shapes circle, triangle,
  square (here Adelie, Chinstrap, Gentoo). A point on the same side of both
  mean lines is filled, a point on opposite sides is open.
    "all birds"         every row in the text colour, all filled, with the two
                        mean lines of all rows (--c4); r and the counts are
                        not shown: the room predicts the sign
    "show the sides"    the same, filled or open by those two lines; the
                        counts and r
    "split by species"  each group in its colour and shape, filled or open by
                        its own two means; its mean lines dashed and only as
                        far as its points reach (the dashes of the second
                        group fall in the gaps of the first: two mean depths
                        all but coincide); r of each group at its name
    a group's name      that group alone, the others faint, with its two mean
                        lines across the plot and their values; a second
                        press shows the three again
    "species means"     the points faint, each group's pair of means as one
                        large mark, and the step from the first group's means
                        to the last's as a dashed path with its two lengths

  Numbers checked (data2027/p8_penguins.json, key scatter.length_depth_species;
  p8.json r_depth_length, sides_depth_length, r_depth_length_by_species,
  sides_depth_length_by_species, sides_within_species, depth_length_means,
  depth_length_means_by_species, gentoo_minus_adelie). r is
  Σ (x − x̄)(y − ȳ) ÷ ((N − 1) s_x s_y), s with N − 1.
    all 342 birds   means 43.92 and 17.15 mm; 107 same side, 235 opposite, 0 on a
                    line; r = −0.24 (−0.2351)
    Adelie          151 birds, means 38.79 and 18.35 mm; 93 and 58; r = +0.39 (0.3915)
    Chinstrap       68 birds, means 48.83 and 18.42 mm; 55 and 13; r = +0.65 (0.6535)
    Gentoo          123 birds, means 47.50 and 14.98 mm; 96 and 27; r = +0.64 (0.6434)
    added           244 same side, 98 opposite
    Adelie to Gentoo   8.7 mm longer (8.713), 3.4 mm shallower (−3.364)
    axes            32.1 to 59.6 mm and 13.1 to 21.5 mm, drawn 30 to 62 and 11.6 to 23.6
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from './demo/DemoFrame.vue'
import DemoPlot from './demo/DemoPlot.vue'
import DemoAxes from './demo/DemoAxes.vue'
import DemoButtons from './demo/DemoButtons.vue'
import DemoReadout from './demo/DemoReadout.vue'
import { useData } from './demo/useData.js'
import { useDemoSync } from './demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep } from './demo/useAxis.js'
import { fmt, round } from './demo/fmt.js'
import { mean, sd } from './demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, required: true },
  group: { type: String, default: 'scatter' },
  unit: { type: String, default: '' },
  xLabel: { type: String, default: '' },
  yLabel: { type: String, default: '' },
  counted: { type: String, default: 'birds' },
  splitLabel: { type: String, default: 'split by species' },
  meansLabel: { type: String, default: 'species means' },
  xWords: { type: Array, default: () => ['longer', 'shorter'] },
  yWords: { type: Array, default: () => ['deeper', 'shallower'] },
  stepFrom: { type: String, default: '' },
  stepTo: { type: String, default: '' },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const at = (o, path) => String(path).split('.').reduce((q, k) => q?.[k], o)
const table = computed(() => {
  const d = data.value
  if (!d) return []
  const t = at(d, props.field) ?? at(d[props.group], props.field)
  return Array.isArray(t) ? t : []
})
const ready = computed(() => table.value.length > 1)

// stage: 'all' | 'sides' | 'species' | 'means' · pick: the index of the one group shown alone, or null
const state = useDemoSync(`SplitScatter${props.syncId}`, { stage: 'all', pick: null })

// ---- the numbers ----------------------------------------------------------------------------------
const pts = computed(() => table.value.map(([x, y, g], i) => ({ i, x, y, g })))
const names = computed(() => [...new Set(pts.value.map((p) => p.g))].sort())
const colourOf = (k) => `var(--demo-c${(k % 6) + 1})`

// One group of rows: its two means, r with N − 1, and for each row the side of the two means it
// lies on (+1 the same side of both, −1 opposite sides, 0 on a mean line).
function describe(list) {
  const xs = list.map((p) => p.x)
  const ys = list.map((p) => p.y)
  const n = list.length
  const mx = mean(xs)
  const my = mean(ys)
  const side = new Map()
  let sxy = 0
  let same = 0
  let opposite = 0
  let on = 0
  for (const p of list) {
    const q = (p.x - mx) * (p.y - my)
    sxy += q
    side.set(p.i, Math.sign(q))
    if (q > 0) same += 1
    else if (q < 0) opposite += 1
    else on += 1
  }
  return {
    n, mx, my, same, opposite, on, side,
    r: sxy / (n - 1) / (sd(xs) * sd(ys)),
    xr: [Math.min(...xs), Math.max(...xs)],
    yr: [Math.min(...ys), Math.max(...ys)],
  }
}
const all = computed(() => describe(pts.value))
const by = computed(() => names.value.map((name, k) => ({ name, k, colour: colourOf(k), ...describe(pts.value.filter((p) => p.g === name)) })))
const added = computed(() => ({
  n: by.value.reduce((s, g) => s + g.n, 0),
  same: by.value.reduce((s, g) => s + g.same, 0),
  opposite: by.value.reduce((s, g) => s + g.opposite, 0),
}))
const step = computed(() => {
  const g = by.value
  if (g.length < 2) return null
  const a = g.find((s) => s.name === props.stepFrom) ?? g[0]
  const b = g.find((s) => s.name === props.stepTo) ?? g[g.length - 1]
  return { a, b, dx: b.mx - a.mx, dy: b.my - a.my }
})

// the data's decimals; a mean is printed with one more
const dec = computed(() => {
  let d = 0
  for (const p of pts.value) for (const v of [p.x, p.y]) d = Math.max(d, (String(v).split('.')[1] ?? '').length)
  return Math.min(d, 3)
})
const meanText = (v) => fmt(v, { digits: dec.value + 1 })
const meanUnit = (v) => fmt(v, { digits: dec.value + 1, unit: props.unit })
const rText = (r) => fmt(r, { digits: 2, sign: true })
const short = (label) => String(label).replace(/\s*\([^)]*\)\s*$/, '').trim().split(/\s+/).pop() || ''
const xName = computed(() => short(props.xLabel) || 'x')
const yName = computed(() => short(props.yLabel) || 'y')
const stepText = computed(() => {
  const s = step.value
  if (!s) return null
  const len = (v) => fmt(Math.abs(v), { digits: dec.value, unit: props.unit })
  return {
    x: len(s.dx), xWord: s.dx >= 0 ? props.xWords[0] : props.xWords[1],
    y: len(s.dy), yWord: s.dy >= 0 ? props.yWords[0] : props.yWords[1],
  }
})

const readout = computed(() => {
  if (!ready.value) return []
  const a = all.value
  if (state.stage === 'species') return [{ wide: 'each about its own two means', tone: 'dim' }]
  if (state.stage === 'means') return []
  const shown = state.stage === 'sides'
  const out = [
    { label: props.counted, value: fmt(a.n) },
    { label: `mean ${xName.value}`, value: meanText(a.mx), unit: props.unit },
    { label: `mean ${yName.value}`, value: meanText(a.my), unit: props.unit },
  ]
  if (shown) {
    out.push({ label: 'same side', value: fmt(a.same) }, { label: 'opposite', value: fmt(a.opposite) })
    if (a.on) out.push({ label: 'on a mean line', value: fmt(a.on) })
  }
  out.push({ label: '*r*', value: shown ? rText(a.r) : '?', tone: shown ? 'accent' : 'dim' })
  return out
})

// ---- the axes ---------------------------------------------------------------------------------------
// Room around the points for the names: over them and under them (the static figures' 11.6 to 23.6 mm).
const range = computed(() => {
  if (!ready.value) return { x: [0, 1], y: [0, 1] }
  const a = all.value
  const xs = a.xr[1] - a.xr[0]
  const ys = a.yr[1] - a.yr[0]
  return {
    x: [Math.floor(a.xr[0] - 0.07 * xs), Math.ceil(a.xr[1] + 0.07 * xs)],
    y: [round(a.yr[0] - 0.18 * ys, dec.value), round(a.yr[1] + 0.25 * ys, dec.value)],
  }
})
const parts = (span) => {
  const st = niceStep(span)
  return Math.round(st / 10 ** Math.floor(Math.log10(st) + 1e-9)) === 2 ? 4 : 5
}
const plot = usePlotBox()
const ax = useAxis(() => ({
  x: { min: range.value.x[0], max: range.value.x[1], minor: parts(range.value.x[1] - range.value.x[0]), label: props.xLabel || false },
  y: { min: range.value.y[0], max: range.value.y[1], minor: parts(range.value.y[1] - range.value.y[0]), label: props.yLabel || false },
}), plot)

// ---- the marks --------------------------------------------------------------------------------------
const R = 2.7                                    // px: a point's radius (the figures' 4.2 pt across)
const DASH = 8                                   // px: a dash and a gap of a group's own mean lines
const r1 = (v) => Math.round(v * 10) / 10
const textW = (s) => String(s).length * 6.6      // px a text of 13.75 px takes, about

function mark(p, shape, open, a) {
  const x = r1(a.x(p.x))
  const y = r1(a.y(p.y))
  if (shape === 1) {
    const h = open ? 3.5 : 4
    return { i: p.i, shape, open, d: `M${x} ${r1(y - h)}L${r1(x + 0.866 * h)} ${r1(y + h / 2)}H${r1(x - 0.866 * h)}Z` }
  }
  if (shape === 2) {
    const s = open ? 4.2 : 5
    return { i: p.i, shape, open, x: r1(x - s / 2), y: r1(y - s / 2), s }
  }
  return { i: p.i, shape, open, x, y, r: open ? R - 0.4 : R }
}
const groups = computed(() => {
  const a = ax.value
  if (!a.ready || !ready.value) return []
  if (state.stage === 'all' || state.stage === 'sides') {
    const side = all.value.side
    return [{ key: 'all', colour: 'var(--fg)', dim: false, marks: pts.value.map((p) => mark(p, 0, state.stage === 'sides' && side.get(p.i) < 0, a)) }]
  }
  const out = by.value.map((g) => {
    const dim = state.stage === 'means' || (state.pick != null && state.pick !== g.k)
    return { key: g.name, colour: g.colour, dim, marks: pts.value.filter((p) => p.g === g.name).map((p) => mark(p, g.k % 3, !dim && g.side.get(p.i) < 0, a)) }
  })
  return out.sort((p, q) => Number(q.dim) - Number(p.dim))       // the group shown alone on top
})

// how many points a text would lie on
function hits(x0, x1, y0, y1) {
  const a = ax.value
  let n = 0
  for (const p of pts.value) {
    const x = a.x(p.x)
    const y = a.y(p.y)
    if (x > x0 - R && x < x1 + R && y > y0 - R && y < y1 + R) n += 1
  }
  return n
}
// where along a level line its value is written: over the line, else under it, as far right as the
// fewest points allow, and not across the upright line
function along(y, w, upright) {
  const a = ax.value
  let best = null
  for (const dy of [-6, 16]) {
    for (let x1 = a.box.r - 8; x1 - w >= a.box.l + 8; x1 -= 12) {
      if (upright > x1 - w - 5 && upright < x1 + 5) continue
      const n = hits(x1 - w, x1, y + dy - 11, y + dy + 3)
      if (!best || n < best.n) best = { n, x: x1, y: y + dy }
    }
  }
  return best ?? { x: a.box.r - 8, y: y - 6 }
}
// the two mean lines across the plot, with their values where the fewest points are
function fullLines(g, colour, key) {
  const a = ax.value
  const x = r1(a.x(g.mx))
  const y = r1(a.y(g.my))
  const tx = `mean ${meanUnit(g.mx)}`
  const ty = `mean ${meanUnit(g.my)}`
  const wx = textW(tx)
  const wy = textW(ty)
  const beside = hits(x + 6, x + 6 + wx, a.box.b - 22, a.box.b - 4) <= hits(x - 6 - wx, x - 6, a.box.b - 22, a.box.b - 4) && x + 6 + wx < a.box.r
  const level = along(y, wy, x)
  return {
    lines: [
      { key: `${key}v`, colour, x1: x, x2: x, y1: a.box.b, y2: a.box.t },
      { key: `${key}h`, colour, x1: a.box.l, x2: a.box.r, y1: y, y2: y },
    ],
    notes: [
      { key: `${key}vx`, colour, text: tx, x: beside ? x + 6 : x - 6, y: a.box.b - 8, anchor: beside ? 'start' : 'end' },
      { key: `${key}hy`, colour, text: ty, x: level.x, y: level.y, anchor: 'end' },
    ],
  }
}
// a group's own two mean lines, as far as its points reach, dashed on one grid for every line
function ownLines(g) {
  const a = ax.value
  const padX = 0.025 * (range.value.x[1] - range.value.x[0])
  const padY = 0.033 * (range.value.y[1] - range.value.y[0])
  const x = r1(a.x(g.mx))
  const y = r1(a.y(g.my))
  const x1 = r1(a.x(g.xr[0] - padX))
  const x2 = r1(a.x(g.xr[1] + padX))
  const y1 = r1(a.y(g.yr[0] - padY))
  const y2 = r1(a.y(g.yr[1] + padY))
  const shift = (g.k % 2) * DASH
  const phase = (v) => r1((((v - shift) % (2 * DASH)) + 2 * DASH) % (2 * DASH))
  return [
    { key: `${g.name}v`, colour: g.colour, own: true, x1: x, x2: x, y1, y2, offset: phase(a.box.b - y1) },
    { key: `${g.name}h`, colour: g.colour, own: true, x1, x2, y1: y, y2: y, offset: phase(x1 - a.box.l) },
  ]
}
const picked = computed(() => (state.stage === 'species' && state.pick != null ? by.value[state.pick] ?? null : null))
const guides = computed(() => {
  const a = ax.value
  if (!a.ready || !ready.value) return { lines: [], notes: [] }
  if (state.stage === 'all' || state.stage === 'sides') return fullLines(all.value, 'var(--demo-c4)', 'all')
  if (state.stage === 'means') return { lines: [], notes: [] }
  if (picked.value) return fullLines(picked.value, picked.value.colour, picked.value.name)
  return { lines: by.value.flatMap(ownLines), notes: [] }
})

// The names, at the corners the points leave free: top left, top right, bottom right, bottom left.
const corner = (k) => {
  const a = ax.value
  const left = k % 4 === 0 || k % 4 === 3
  const top = k % 4 < 2
  return { x: left ? a.box.l + 10 : a.box.r - 10, anchor: left ? 'start' : 'end', y: top ? a.box.t + 21 : a.box.b - 30, y2: top ? a.box.t + 39 : a.box.b - 12 }
}
const labels = computed(() => {
  const a = ax.value
  if (!a.ready || !ready.value) return []
  if (state.stage === 'all' || state.stage === 'sides') {
    const c = corner(1)
    return [{ key: 'all', colour: 'var(--fg)', head: `all ${fmt(all.value.n)} ${props.counted}`, r: state.stage === 'sides' ? rText(all.value.r) : null, x: c.x, y: c.y, anchor: c.anchor }]
  }
  return by.value.map((g) => {
    const c = corner(g.k)
    const means = state.stage === 'means'
    return {
      key: g.name, colour: g.colour, head: g.name, x: c.x, y: c.y, anchor: c.anchor,
      r: means ? null : rText(g.r),
      tail: means ? 'means' : null,
      second: means ? `${meanText(g.mx)} and ${meanUnit(g.my)}` : null,
      y2: c.y2,
      off: state.pick != null && !means && state.pick !== g.k,
    }
  })
})
// what a filled and an open point are, with their counts (as over the plots of the slide before)
const sideKey = computed(() => {
  const a = ax.value
  if (!a.ready || !ready.value || state.stage !== 'sides') return null
  const c = corner(0)
  return [
    { open: false, x: c.x + 5, y: c.y - 4.5, tx: c.x + 15, ty: c.y, text: `same side: ${fmt(all.value.same)}` },
    { open: true, x: c.x + 5, y: c.y2 - 4.5, tx: c.x + 15, ty: c.y2, text: `opposite: ${fmt(all.value.opposite)}` },
  ]
})

// the pairs of means as large marks, and the step from one group's to another's
const big = computed(() => {
  const a = ax.value
  if (!a.ready || state.stage !== 'means') return []
  return by.value.map((g) => {
    const x = r1(a.x(g.mx))
    const y = r1(a.y(g.my))
    const shape = g.k % 3
    if (shape === 1) return { key: g.name, colour: g.colour, shape, d: `M${x} ${y - 10.5}L${r1(x + 9.1)} ${r1(y + 5.25)}H${r1(x - 9.1)}Z` }
    if (shape === 2) return { key: g.name, colour: g.colour, shape, x: x - 7, y: y - 7, s: 14 }
    return { key: g.name, colour: g.colour, shape, x, y, r: 8 }
  })
})
const path = computed(() => {
  const a = ax.value
  const s = step.value
  const t = stepText.value
  if (!a.ready || state.stage !== 'means' || !s) return null
  const xa = r1(a.x(s.a.mx))
  const ya = r1(a.y(s.a.my))
  const xb = r1(a.x(s.b.mx))
  const yb = r1(a.y(s.b.my))
  const away = xb >= xa ? -1 : 1                 // the vertical part's words: on the side away from the corner
  const under = yb >= ya
  return {
    d: `M${xa} ${ya}V${yb}H${xb}`,
    v: { x: xa + away * 8, y: (ya + yb) / 2, anchor: away < 0 ? 'end' : 'start', lines: [t.y, t.yWord] },
    h: { x: (xa + xb) / 2, y: under ? yb + 17 : yb - 8, text: `${t.x} ${t.xWord}` },
  }
})

// ---- controls ---------------------------------------------------------------------------------------
const stages = computed(() => [{ id: 'all', label: `all ${props.counted}` }, { id: 'sides', label: 'show the sides' }])
const splits = computed(() => [{ id: 'species', label: props.splitLabel }, { id: 'means', label: props.meansLabel }])
const ones = computed(() => by.value.map((g) => ({ id: `only-${g.k}`, label: g.name, title: `${g.name} alone` })))
function go(stage) {
  state.stage = stage
  state.pick = null
}
function only(id) {
  const k = Number(String(id).replace('only-', ''))
  const again = state.stage === 'species' && state.pick === k
  state.stage = 'species'
  state.pick = again ? null : k
}
const plotLabel = computed(() => {
  if (!ready.value) return ''
  const a = all.value
  const axes = `${props.yLabel || 'y'} against ${props.xLabel || 'x'}, ${fmt(a.n)} ${props.counted}`
  if (state.stage === 'all') return `${axes}, with the two mean lines`
  if (state.stage === 'sides') return `${axes}: ${fmt(a.same)} on the same side of both means, ${fmt(a.opposite)} on opposite sides, r = ${rText(a.r)}`
  if (state.stage === 'means') return `${axes}: the means of ${by.value.map((g) => `${g.name} ${meanText(g.mx)} and ${meanUnit(g.my)}`).join('; ')}`
  return `${axes}, by group: ${by.value.map((g) => `${g.name} r = ${rText(g.r)}`).join(', ')}`
})
</script>

<template>
  <DemoFrame class="ssc" :ready="ready" side="18.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="plot" :label="plotLabel">
        <template v-if="ax.ready && ready">
          <g :clip-path="`url(#${id})`">
            <g v-for="g in groups" :key="g.key" :class="{ 'ssc-dim': g.dim }" :style="{ '--k': g.colour }">
              <template v-for="m in g.marks" :key="m.i">
                <circle v-if="m.shape === 0" :class="m.open ? 'ssc-open' : 'ssc-fill'" :cx="m.x" :cy="m.y" :r="m.r" />
                <path v-else-if="m.shape === 1" :class="m.open ? 'ssc-open' : 'ssc-fill'" :d="m.d" />
                <rect v-else :class="m.open ? 'ssc-open' : 'ssc-fill'" :x="m.x" :y="m.y" :width="m.s" :height="m.s" />
              </template>
            </g>
            <line
              v-for="l in guides.lines"
              :key="l.key"
              class="ssc-line"
              :class="{ 'ssc-own': l.own }"
              :style="{ '--k': l.colour }"
              :stroke-dasharray="l.own ? `${DASH} ${DASH}` : null"
              :stroke-dashoffset="l.own ? l.offset : null"
              :x1="l.x1" :y1="l.y1" :x2="l.x2" :y2="l.y2"
            />
          </g>
          <text v-for="n in guides.notes" :key="n.key" class="ssc-note dm-halo" :style="{ '--k': n.colour }" :x="n.x" :y="n.y" :text-anchor="n.anchor">{{ n.text }}</text>
          <template v-if="path">
            <path class="ssc-step" :d="path.d" />
            <text class="dm-text dm-halo" :x="path.v.x" :y="path.v.y - 3" :text-anchor="path.v.anchor">{{ path.v.lines[0] }}</text>
            <text class="dm-text dm-halo" :x="path.v.x" :y="path.v.y + 14" :text-anchor="path.v.anchor">{{ path.v.lines[1] }}</text>
            <text class="dm-text dm-halo" :x="path.h.x" :y="path.h.y" text-anchor="middle">{{ path.h.text }}</text>
          </template>
          <template v-for="b in big" :key="b.key">
            <circle v-if="b.shape === 0" class="ssc-big" :style="{ '--k': b.colour }" :cx="b.x" :cy="b.y" :r="b.r" />
            <path v-else-if="b.shape === 1" class="ssc-big" :style="{ '--k': b.colour }" :d="b.d" />
            <rect v-else class="ssc-big" :style="{ '--k': b.colour }" :x="b.x" :y="b.y" :width="b.s" :height="b.s" />
          </template>
          <template v-for="l in labels" :key="l.key">
            <text class="ssc-name dm-halo" :class="{ 'ssc-off': l.off }" :style="{ '--k': l.colour }" :x="l.x" :y="l.y" :text-anchor="l.anchor">{{ l.head }}<template v-if="l.r">: <tspan class="ixf-it">r</tspan> = {{ l.r }}</template><template v-else-if="l.tail">: {{ l.tail }}</template></text>
            <text v-if="l.second" class="dm-text dm-halo" :x="l.x" :y="l.y2" :text-anchor="l.anchor">{{ l.second }}</text>
          </template>
          <template v-if="sideKey">
            <g v-for="k in sideKey" :key="k.text">
              <circle :class="k.open ? 'ssc-open ssc-key' : 'ssc-fill ssc-key'" :cx="k.x" :cy="k.y" :r="k.open ? 3.4 : 3.9" />
              <text class="dm-text dm-halo" :x="k.tx" :y="k.ty">{{ k.text }}</text>
            </g>
          </template>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="stages" :active="state.stage" @press="go" />
      <DemoButtons :buttons="splits" :active="state.stage" @press="go" />
      <DemoButtons :buttons="ones" :active="picked ? `only-${picked.k}` : null" reset @press="only" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout">
        <table v-if="state.stage === 'species'" class="demo-table">
          <thead>
            <tr><th /><th>{{ counted }}</th><th>same</th><th>opposite</th><th><i class="dm-i">r</i></th></tr>
          </thead>
          <tbody>
            <tr v-for="g in by" :key="g.name" :class="{ 'ssc-off': picked && picked.k !== g.k }">
              <td :style="{ color: g.colour }">{{ g.name }}</td><td>{{ fmt(g.n) }}</td><td>{{ fmt(g.same) }}</td><td>{{ fmt(g.opposite) }}</td><td>{{ rText(g.r) }}</td>
            </tr>
            <tr><td>added</td><td>{{ fmt(added.n) }}</td><td>{{ fmt(added.same) }}</td><td>{{ fmt(added.opposite) }}</td><td /></tr>
            <tr><td>all {{ counted }}</td><td>{{ fmt(all.n) }}</td><td>{{ fmt(all.same) }}</td><td>{{ fmt(all.opposite) }}</td><td>{{ rText(all.r) }}</td></tr>
          </tbody>
        </table>
        <template v-else-if="state.stage === 'means'">
          <table class="demo-table">
            <thead>
              <tr><th>mean</th><th>{{ xName }}{{ unit ? ` (${unit})` : '' }}</th><th>{{ yName }}{{ unit ? ` (${unit})` : '' }}</th></tr>
            </thead>
            <tbody>
              <tr v-for="g in by" :key="g.name">
                <td :style="{ color: g.colour }">{{ g.name }}</td><td>{{ meanText(g.mx) }}</td><td>{{ meanText(g.my) }}</td>
              </tr>
              <tr><td>all {{ counted }}</td><td>{{ meanText(all.mx) }}</td><td>{{ meanText(all.my) }}</td></tr>
            </tbody>
          </table>
          <template v-if="step && stepText">
            <div class="demo-row-wide demo-tone-dim">{{ step.a.name }} to {{ step.b.name }}</div>
            <div class="demo-row-wide">{{ stepText.x }} {{ stepText.xWord }}, {{ stepText.y }} {{ stepText.yWord }}</div>
          </template>
          <span class="demo-row-label"><i class="dm-i">r</i>, all {{ counted }}</span>
          <span class="demo-row-value">{{ rText(all.r) }}</span>
        </template>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.ssc-fill { fill: var(--k); stroke: none; opacity: 0.82; }
.ssc-open { fill: none; stroke: var(--k); stroke-width: 1.1; opacity: 0.85; }
.ssc-dim .ssc-fill { opacity: 0.26; }
.ssc-key { --k: var(--fg); opacity: 1; }
.ssc-line { fill: none; stroke: var(--k); stroke-width: 2; }
.ssc-line.ssc-own { stroke-width: 2.4; }
.ssc-note { fill: var(--k); font-size: var(--fig-tick-label); }
.ssc-name { fill: var(--k); font-size: var(--fig-axis-label); }
.ssc-big { fill: var(--k); stroke: var(--fg); stroke-width: 2; }
.ssc-step { fill: none; stroke: var(--fg); stroke-width: 1.75; stroke-dasharray: 5 4; }
.ssc-off { opacity: 0.4; }
</style>
