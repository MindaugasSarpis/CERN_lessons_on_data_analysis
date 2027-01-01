<!--
  PaletteHeatmap (2027) — one grid of values (a row a year, a column a week)
  drawn in one of four palettes: the palette, not the data, decides where
  the eye sees an edge.

    <PaletteHeatmap palette="jet" src="p07_weekgrid" class="fig-fill mt-sm" />
    <PaletteHeatmap palette="jet" src="p07_weekgrid" question class="fig-fill mt-sm" />

  Props
    src       the data file: years [first, last], weeks (columns), cells (a
              list per year; null where there is no value), palettes (256
              colours each, as one string of hex digits), seq and div (the
              range of values the sequential palettes and the diverging one
              span)
    palette   the palette shown first: "jet", "viridis", "diverging", "greys"
    palettes  the palettes offered, in the order of their buttons
    unit      "°C"
    question  a question for the room, "what is the value of this week?": one
              week is outlined, with its colour enlarged beside it, and its
              value is hidden ("?") until "show the value" is pressed (below)
    pair      with `question`: a vote on the order of two colours (below)
    instruction, syncId

  The colour of a value is palette[floor((value − lo) ÷ (hi − lo) × 256)],
  clipped to the palette's ends, as Matplotlib does it; the colour bar is the
  same 256 colours. The diverging palette spans the same distance on both
  sides of zero. A cell without a value is hatched in grey lines on the
  background, a drawing no palette holds (in greys the coldest week is black,
  as the background is), and the key "empty" under the colour bar shows the
  same hatching. The cells are vector (one path per colour, drawn with crisp
  edges).

  Controls: the four palettes; "coldest" and "warmest" pick the week with the
  lowest and the highest value; a press or a drag on the grid picks the week
  under the pointer; "reset". The readout gives the palette's range, the
  number of weeks with a value, and the picked week: the date of its first
  day and its value.

  With `question`: while no week is picked, the week of the palette shown is
  outlined: one week for the rainbow, another for viridis, and under the
  other palettes the week of viridis stays; the outlined week's colour is
  drawn enlarged beside it (a cell is about 9 × 3 px, too small to read from
  a seat). The readout has the same rows under every palette (the range is
  followed by the value at the palette's middle for all four, not for the
  diverging palette alone), so nothing moves at a palette press. It gives
  the week's date and "?" for its value, and the colour bar carries no mark,
  until "show the value" is pressed (a switch: a second press hides again);
  then the value is printed and marked on the colour bar by a larger pointer
  and a line across the bar. The same holds for a week picked by a press or
  by "coldest" and "warmest". A palette press changes neither the picked
  week nor the switch.
  The two weeks come from the data:
    rainbow  the value around which the palette's lightness (CIE L*) changes
             least within ± 5 °C, among the values the weeks take; of the
             weeks drawn in that colour, the one of the year nearest the
             middle of the record
    viridis  the median of all weekly values; of the weeks with that value,
             the one of the year nearest the middle of the record
  Why lightness: with the colour bar beside it, a patch can be matched about
  as closely in either palette (CIEDE2000 per °C: rainbow 2.8 at its week,
  viridis 2.3 at its own). What the rainbow lacks there is an order: its
  green band has one lightness, so nothing says which green is the warmer.

  With `question pair`: that missing order is the question, "which week is
  the warmer?". While no week is picked, two weeks stand as two large patches
  of their colours, A and B, on a plate over the empty axes. The grid and
  the colour bar are hidden: the bar would give the order away, and so would
  the seasons in the grid. "show the value" brings both back, with a mark for
  each week on the bar, and the readout gives the two dates and values. A palette
  press keeps the two weeks. Picking a week leaves the vote, "reset" returns
  to it. The two weeks come from the data: 5 °C above (A) and below (B) the
  value of the question's rainbow week, each of the year nearest the middle
  of the record.

  Numbers checked (data2027/p07_weekgrid.json; p7.json weekgrid_*)
    89 years × 52 weeks = 4628 cells, 4582 with a value; the 46 empty ones
      lie in three years: 1941 (12 weeks), 1944 (30) and 2002 (the last 4)
    coldest: the week of 8 January 1987, −16.8 °C (then 5 February 1929, −16.4)
    warmest: the week of 30 July 1963, 32.0 °C (then 30 July 1994, 31.8)
    ranges: sequential −20 to 35 °C, diverging −35 to 35 °C
    question, rainbow: the week of 19 November 1963, 5.6 °C (palette colour
      119 of 0 to 255, 28 weeks drawn in it); L* changes by 2.1 within ± 5 °C,
      and stays between 89.6 and 95.9 from 0.4 to 17.0 °C
    question, viridis: the week of 14 October 1960, 10.5 °C (the median of the
      4582 values; 8 weeks have it); L* changes by 13.4 within ± 5 °C, and
      rises from 14.9 at −20 °C to 90.9 at 35 °C, 1.4 per °C
    question pair: A the week of 2 April 1966, 10.7 °C; B the week of
      29 October 1966, 0.8 °C. L* of A and B: rainbow 92.0 and 90.4,
      viridis 58.6 and 45.0, greys 59.0 and 40.7
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, TICK } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  palette: { type: String, default: 'jet' },
  palettes: { type: Array, default: () => ['jet', 'viridis', 'diverging', 'greys'] },
  unit: { type: String, default: '°C' },
  question: { type: Boolean, default: false },
  pair: { type: Boolean, default: false },
  instruction: { type: String, default: 'Press a palette. Tap a week to read its mean.' },
  syncId: { type: String, default: '' },
})

const NAMES = { jet: 'rainbow', viridis: 'viridis', diverging: 'diverging', greys: 'greys' }
const LONG = { jet: 'rainbow (jet)' }
const N = 256
const BAR = { gap: 14, w: 14 }
const TAP = 'Press a palette. Tap a week to read its mean.'          // the instruction when none is given
const ASK = 'Read the outlined week from its colour, then show the value.'
const VOTE = 'Which week is the warmer, A or B? Press another palette.'
const PLATE = { size: 84, gap: 26, pad: 18, name: 22 }               // pair: the two patches on their plate
const FLAT = 5             // question: the lightness is compared over ± this much of the value (°C)
const LENS = { size: 38, gap: 16 }                                   // question: the enlarged colour of the outlined week
const HATCH = 4            // px between the grey lines of a cell without a value
const hatchId = `phm7-hatch-${Math.random().toString(36).slice(2)}`

const data = useData(() => props.src)
const ready = computed(() => Array.isArray(data.value?.cells) && !!data.value.palettes)
const state = useDemoSync(`PaletteHeatmap${props.syncId}`, { pal: props.palette, sel: null, shown: false })
const offered = computed(() => props.palettes.filter((k) => data.value.palettes[k]))
const pal = computed(() => (offered.value.includes(state.pal) ? state.pal : offered.value[0]))

const cells = computed(() => data.value.cells)
const ny = computed(() => cells.value.length)
const nw = computed(() => data.value.weeks ?? cells.value[0].length)
const y0 = computed(() => data.value.years[0])
const range = computed(() => (pal.value === 'diverging' ? data.value.div : data.value.seq))
const coloursOf = (k) => { const hex = data.value.palettes[k]; return Array.from({ length: N }, (_, i) => `#${hex.substr(i * 6, 6)}`) }
const colours = computed(() => coloursOf(pal.value))
function indexOf(v) {
  const [lo, hi] = range.value
  const i = Math.floor(((v - lo) / (hi - lo)) * N)
  return i < 0 ? 0 : i > N - 1 ? N - 1 : i
}
// One path per colour: each run of cells of that colour in a row is a rectangle
// one cell high, in a grid of weeks × years; the first year is the bottom row.
const paths = computed(() => {
  const out = new Map()
  for (let r = 0; r < ny.value; r++) {
    const row = cells.value[r]
    const y = ny.value - 1 - r
    let w = 0
    while (w < nw.value) {
      if (row[w] == null) { w++; continue }
      const i = indexOf(row[w])
      let end = w + 1
      while (end < nw.value && row[end] != null && indexOf(row[end]) === i) end++
      out.set(i, `${out.get(i) ?? ''}M${w} ${y}h${end - w}v1h${w - end}z`)
      w = end
    }
  }
  return [...out].map(([i, d]) => ({ i, d, fill: colours.value[i] }))
})
// The cells without a value, in px (the hatching must not stretch with the grid): one rectangle a run.
const empty = computed(() => {
  const A = ax.value
  if (!A.ready) return ''
  let d = ''
  for (let r = 0; r < ny.value; r++) {
    const row = cells.value[r]
    const year = y0.value + r
    const top = A.y(year + 0.5)
    const h = A.y(year - 0.5) - top
    let w = 0
    while (w < nw.value) {
      if (row[w] != null) { w++; continue }
      let end = w + 1
      while (end < nw.value && row[end] == null) end++
      d += `M${A.x(w).toFixed(2)} ${top.toFixed(2)}h${(A.x(end) - A.x(w)).toFixed(2)}v${h.toFixed(2)}h${(A.x(w) - A.x(end)).toFixed(2)}z`
      w = end
    }
  }
  return d
})
const filled = computed(() => cells.value.reduce((s, row) => s + row.filter((v) => v != null).length, 0))
const extremes = computed(() => {
  let lo = null
  let hi = null
  cells.value.forEach((row, r) => row.forEach((v, w) => {
    if (v == null) return
    if (!lo || v < lo.v) lo = { v, r, w }
    if (!hi || v > hi.v) hi = { v, r, w }
  }))
  return { lo, hi }
})

// ---- the question: a week for the rainbow and a week for viridis, chosen from the data ----
// CIE L* (0 black to 100 white) of an sRGB colour "#rrggbb"
function lightness(hex) {
  const [r, g, b] = [1, 3, 5].map((k) => { const u = parseInt(hex.substr(k, 2), 16) / 255; return u <= 0.04045 ? u / 12.92 : ((u + 0.055) / 1.055) ** 2.4 })
  const Y = 0.2126729 * r + 0.7151522 * g + 0.072175 * b
  return Y > 0.008856 ? 116 * Math.cbrt(Y) - 16 : 903.3 * Y
}
const ask = computed(() => {
  const out = {}
  if (!props.question || !ready.value) return out
  const mid = (ny.value - 1) / 2
  // of the weeks that pass the test, the one of the year nearest the middle of the record (the earlier of two as near)
  const nearMiddle = (test) => {
    let best = null
    cells.value.forEach((row, r) => row.forEach((v, w) => {
      if (v == null || !test(v)) return
      const far = Math.abs(r - mid)
      if (!best || far < best.far) best = { far, at: [r, w] }
    }))
    return best ? best.at : null
  }
  const [lo, hi] = data.value.seq
  const at = (v) => Math.min(N - 1, Math.max(0, Math.floor(((v - lo) / (hi - lo)) * N)))
  if (data.value.palettes.jet) {
    const L = coloursOf('jet').map(lightness)
    const k = Math.round((FLAT / (hi - lo)) * N)
    const used = new Set()
    for (const row of cells.value) for (const v of row) if (v != null) used.add(at(v))
    let flattest = null
    for (const i of [...used].sort((a, b) => a - b)) {
      if (i - k < 0 || i + k > N - 1) continue
      const part = L.slice(i - k, i + k + 1)
      const change = Math.max(...part) - Math.min(...part)
      if (!flattest || change < flattest.change) flattest = { i, change }
    }
    if (flattest) {
      out.jet = nearMiddle((v) => at(v) === flattest.i)
      out.a = nearMiddle((v) => at(v) === flattest.i + k)
      out.b = nearMiddle((v) => at(v) === flattest.i - k)
    }
  }
  if (data.value.palettes.viridis) {
    const values = cells.value.flat().filter((v) => v != null).sort((a, b) => a - b)
    const median = values[Math.floor((values.length - 1) / 2)]
    out.viridis = nearMiddle((v) => v === median)
  }
  return out
})
const hidden = computed(() => props.question && !state.shown)
const voting = computed(() => props.pair && props.question && !state.sel && !!ask.value.a && !!ask.value.b)

// ---- the axes: weeks across (named by the months), years up ----
const monthName = new Intl.DateTimeFormat('en-US', { month: 'short', timeZone: 'UTC' })
const dayName = new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' })
const monthStarts = Array.from({ length: 12 }, (_, m) => ({
  at: (Date.UTC(2001, m, 1) - Date.UTC(2001, 0, 1)) / 86400000 / 7,          // weeks from 1 January, in a year of 365 days
  text: monthName.format(new Date(Date.UTC(2001, m, 1))),
}))
const box = usePlotBox()
const ax = useAxis(() => {
  const names = new Map(monthStarts.map((m) => [m.at, m.text]))
  const first = ready.value ? y0.value : 0
  const n = ready.value ? ny.value : 1
  return {
    x: { min: 0, max: ready.value ? nw.value : 1, ticks: [...names.keys()], format: (v) => names.get(v) ?? '', label: false },
    y: { min: first - 0.5, max: first + n - 0.5, step: 20, minor: 2, format: (v) => String(v), label: 'year' },
    margin: { r: BAR.gap + BAR.w + 48, t: 22, b: 28 },
  }
}, box)
const bar = computed(() => {
  const A = ax.value
  const [lo, hi] = range.value
  const x = A.box.r + BAR.gap
  const vy = (v) => A.box.b - ((v - lo) / (hi - lo)) * A.box.h
  const ticks = []
  for (let v = Math.ceil(lo / 10) * 10; v <= hi + 1e-9; v += 10) ticks.push({ y: vy(v), text: fmt(v) })
  let marks = ''
  for (const t of ticks) if (t.y > A.box.t + 1 && t.y < A.box.b - 1) marks += `M${x + BAR.w} ${t.y.toFixed(1)}h${-TICK.major}`
  return { x, vy, ticks, marks }
})
const dateOf = ([row, week]) => dayName.format(new Date(Date.UTC(y0.value + row, 0, 1 + 7 * week)))
// pair: the two patches, side by side in the middle of the plot
const plate = computed(() => {
  if (!voting.value || !ax.value.ready) return null
  const b = ax.value.box
  const w = 2 * PLATE.size + PLATE.gap + 2 * PLATE.pad
  const h = PLATE.size + PLATE.name + 2 * PLATE.pad
  const x = b.l + (b.w - w) / 2
  const y = b.t + (b.h - h) / 2
  return {
    x, y, w, h,
    items: ['a', 'b'].map((k, i) => {
      const at = ask.value[k]
      const v = cells.value[at[0]][at[1]]
      return { name: k.toUpperCase(), v, at, fill: colours.value[indexOf(v)], x: x + PLATE.pad + i * (PLATE.size + PLATE.gap), y: y + PLATE.pad + PLATE.name, by: bar.value.vy(v) }
    }),
  }
})
const sel = computed(() => {
  if (voting.value) return null
  const s = state.sel ?? ask.value[pal.value] ?? ask.value.viridis ?? ask.value.jet ?? null
  if (!s || s[0] < 0 || s[0] >= ny.value || s[1] < 0 || s[1] >= nw.value) return null
  const A = ax.value
  const v = cells.value[s[0]][s[1]]
  const year = y0.value + s[0]
  const x = A.x(s[1])
  const y = A.y(year + 0.5)
  return {
    v, year,
    date: dayName.format(new Date(Date.UTC(year, 0, 1 + 7 * s[1]))),
    x, y, w: A.x(s[1] + 1) - x, h: A.y(year - 0.5) - y,
    by: v == null ? null : bar.value.vy(Math.min(range.value[1], Math.max(range.value[0], v))),
  }
})
// question: the colour of the outlined week, enlarged beside it, inside the plot
const lens = computed(() => {
  const s = sel.value
  if (!props.question || !s || s.v == null) return null
  const b = ax.value.box
  const right = s.x + s.w + LENS.gap + LENS.size <= b.r - 4
  const above = s.y - LENS.gap - LENS.size >= b.t + 4
  const x = right ? s.x + s.w + LENS.gap : s.x - LENS.gap - LENS.size
  const y = above ? s.y - LENS.gap - LENS.size : s.y + s.h + LENS.gap
  return {
    x, y, fill: colours.value[indexOf(s.v)],
    line: `M${right ? s.x + s.w + 2.5 : s.x - 2.5} ${above ? s.y - 2.5 : s.y + s.h + 2.5}L${right ? x : x + LENS.size} ${above ? y + LENS.size : y}`,
  }
})

function pick(p) {
  const A = ax.value
  if (p.x < A.box.l || p.x >= A.box.r || p.y < A.box.t || p.y >= A.box.b) return
  const w = Math.min(nw.value - 1, Math.floor(A.xInv(p.x)))
  const r = Math.min(ny.value - 1, Math.max(0, Math.round(A.yInv(p.y) - y0.value)))
  if (!state.sel || state.sel[0] !== r || state.sel[1] !== w) state.sel = [r, w]
}
function press(id) {
  if (id === 'coldest') state.sel = [extremes.value.lo.r, extremes.value.lo.w]
  else if (id === 'warmest') state.sel = [extremes.value.hi.r, extremes.value.hi.w]
  else if (id === 'show') state.shown = !state.shown
  else state.pal = id
}
const paletteButtons = computed(() => offered.value.map((k) => ({ id: k, label: NAMES[k] ?? k })))
const picked = computed(() => {
  const s = state.sel
  const e = extremes.value
  if (!s) return null
  if (s[0] === e.lo.r && s[1] === e.lo.w) return 'coldest'
  if (s[0] === e.hi.r && s[1] === e.hi.w) return 'warmest'
  return null
})
const readout = computed(() => {
  if (!ready.value) return []
  const rows = [
    { label: 'palette', value: LONG[pal.value] ?? NAMES[pal.value] ?? pal.value },
    // question: the same rows under every palette, so the note of the diverging palette is given for all
    { label: 'its range', value: `${fmt(range.value[0])} to ${fmt(range.value[1])}`, unit: props.unit, note: props.question || pal.value === 'diverging' ? `its middle at ${fmt((range.value[0] + range.value[1]) / 2)} ${props.unit}` : '' },
    { label: 'weeks with a value', value: `${fmt(filled.value)} of ${fmt(ny.value * nw.value)}` },
  ]
  if (plate.value) {
    for (const i of plate.value.items) {
      rows.push({ wide: hidden.value ? `week ${i.name}` : `week ${i.name}, ${dateOf(i.at)}` })
      rows.push(hidden.value ? { label: 'its mean maximum', value: '?', tone: 'accent' } : { label: 'its mean maximum', value: fmt(i.v, { digits: 1 }), unit: props.unit, tone: 'accent' })
    }
  }
  if (sel.value) {
    // question: the date across both columns (beside the widest label, "19 November 1963" has no room)
    rows.push(props.question ? { wide: `week of ${sel.value.date}` } : { label: 'the week of', value: sel.value.date })
    rows.push(sel.value.v == null
      ? { label: 'its mean maximum', value: 'no value', tone: 'dim' }
      : hidden.value
      ? { label: 'its mean maximum', value: '?', tone: 'accent' }
      : { label: 'its mean maximum', value: fmt(sel.value.v, { digits: 1 }), unit: props.unit, tone: 'accent' })
  }
  return rows
})
const label = computed(() => (ready.value ? `the mean daily maximum of each week of each year from ${y0.value} to ${data.value.years[1]}, in the palette ${NAMES[pal.value] ?? pal.value}` : ''))
</script>

<template>
  <DemoFrame class="phm7" :ready="ready" :instruction="instruction !== TAP || !question ? instruction : voting ? VOTE : ASK">
    <template #plot>
      <DemoPlot :box="box" interactive :label="label" @press="pick" @drag="pick">
        <template v-if="ax.ready">
          <defs>
            <pattern :id="hatchId" patternUnits="userSpaceOnUse" :width="HATCH" :height="HATCH" patternTransform="rotate(45)">
              <path class="phm7-hatch" :d="`M${HATCH / 2} 0v${HATCH}`" />
            </pattern>
          </defs>
          <svg v-if="!(voting && hidden)" class="phm7-cells" :x="ax.box.l" :y="ax.box.t" :width="ax.box.w" :height="ax.box.h" :viewBox="`0 0 ${nw} ${ny}`" preserveAspectRatio="none">
            <path v-for="c in paths" :key="c.i" :d="c.d" :fill="c.fill" />
          </svg>
          <path v-if="empty && !(voting && hidden)" class="phm7-empty" :d="empty" :fill="`url(#${hatchId})`" />
          <svg v-if="!(voting && hidden)" class="phm7-cells" :x="bar.x" :y="ax.box.t" :width="BAR.w" :height="ax.box.h" :viewBox="`0 0 1 ${N}`" preserveAspectRatio="none">
            <path v-for="(c, i) in colours" :key="i" :d="`M0 ${N - 1 - i}h1v1h-1z`" :fill="c" />
          </svg>
          <DemoAxes :axis="ax" />
          <template v-if="!(voting && hidden)">
            <rect class="ixf-frame" :x="bar.x" :y="ax.box.t" :width="BAR.w" :height="ax.box.h" />
            <path class="ixf-ticks" :d="bar.marks" />
            <text v-for="t in bar.ticks" :key="t.text" class="ixf-tl" :x="bar.x + BAR.w + 6" :y="t.y" dy="0.33em">{{ t.text }}</text>
            <text class="ixf-tl" :x="bar.x + BAR.w / 2" :y="ax.box.t - 8" text-anchor="middle">{{ unit }}</text>
          </template>
          <template v-if="empty && !(voting && hidden)">
            <rect class="phm7-key" :x="bar.x" :y="ax.box.b + 11" :width="BAR.w" height="10" :fill="`url(#${hatchId})`" />
            <text class="ixf-tl" :x="bar.x + BAR.w + 6" :y="ax.box.b + 16" dy="0.33em">empty</text>
          </template>
          <g v-if="sel" class="phm7-sel">
            <rect class="phm7-sel-back" :x="sel.x - 2.5" :y="sel.y - 2.5" :width="sel.w + 5" :height="sel.h + 5" />
            <rect class="phm7-sel-front" :x="sel.x - 2.5" :y="sel.y - 2.5" :width="sel.w + 5" :height="sel.h + 5" />
            <template v-if="sel.by != null && !hidden">
              <path v-if="question" class="phm7-sel-back" :d="`M${bar.x} ${sel.by.toFixed(1)}h${BAR.w}`" />
              <path v-if="question" class="phm7-sel-front" :d="`M${bar.x} ${sel.by.toFixed(1)}h${BAR.w}`" />
              <path class="phm7-mark" :d="question ? `M${bar.x - 2} ${sel.by.toFixed(1)}l-10 -6.5v13z` : `M${bar.x - 2} ${sel.by.toFixed(1)}l-7 -4.5v9z`" />
            </template>
          </g>
          <g v-if="plate">
            <rect class="phm7-plate" :x="plate.x" :y="plate.y" :width="plate.w" :height="plate.h" rx="6" />
            <template v-for="i in plate.items" :key="i.name">
              <text class="phm7-name" :x="i.x + PLATE.size / 2" :y="i.y - 10" text-anchor="middle">{{ i.name }}</text>
              <rect class="phm7-lens-colour" :x="i.x" :y="i.y" :width="PLATE.size" :height="PLATE.size" :fill="i.fill" />
              <template v-if="!hidden">
                <path class="phm7-sel-back" :d="`M${bar.x} ${i.by.toFixed(1)}h${BAR.w}`" />
                <path class="phm7-sel-front" :d="`M${bar.x} ${i.by.toFixed(1)}h${BAR.w}`" />
                <text class="phm7-tag" :x="bar.x - 3" :y="i.by" dy="0.35em" text-anchor="end">{{ i.name }}</text>
              </template>
            </template>
          </g>
          <g v-if="lens" class="phm7-lens">
            <path class="phm7-sel-back" :d="lens.line" />
            <path class="phm7-sel-front" :d="lens.line" />
            <rect class="phm7-sel-back" :x="lens.x" :y="lens.y" :width="LENS.size" :height="LENS.size" />
            <rect class="phm7-lens-colour" :x="lens.x" :y="lens.y" :width="LENS.size" :height="LENS.size" :fill="lens.fill" />
          </g>
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons label="palette" :buttons="paletteButtons" :active="pal" @press="press" />
      <DemoButtons label="week" :buttons="[{ id: 'coldest', label: 'coldest' }, { id: 'warmest', label: 'warmest' }]" :active="picked" :reset="!question" @press="press" @reset="state.$reset()" />
      <DemoButtons v-if="question" :buttons="[{ id: 'show', label: 'show the value' }]" :active="state.shown ? 'show' : null" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.phm7-cells { shape-rendering: crispEdges; overflow: hidden; }
.phm7-cells path { stroke: none; }
.phm7-hatch { fill: none; stroke: var(--dim); stroke-width: 1.5; }
.phm7-empty { stroke: none; }
.phm7-key { stroke: var(--dim); stroke-width: 1; }
.phm7-sel-back { fill: none; stroke: var(--bg); stroke-width: 4; }
.phm7-sel-front { fill: none; stroke: var(--fg); stroke-width: 1.6; }
.phm7-mark { fill: var(--fg); stroke: var(--bg); stroke-width: 1; }
.phm7-plate { fill: var(--bg); stroke: var(--fg); stroke-width: 1; }
.phm7-name { fill: var(--fg); font-size: 18px; }
.phm7-tag { fill: var(--fg); stroke: var(--bg); stroke-width: 3; paint-order: stroke; font-size: 13px; }
.phm7-lens-colour { stroke: var(--fg); stroke-width: 1.6; }
</style>
