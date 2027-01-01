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
                        counts and r; a key of the two marks with their
                        counts, bottom left
    "split by species"  each group in its colour and shape, filled or open by
                        its own two means; its mean lines as a cross through
                        its pair of means, each arm from the group's 10th to
                        its 90th percentile (two mean depths all but
                        coincide: lines as long as the points reach would
                        read as one); r of each group at its name; the key
                        with the counts added
    a group's name      (after a split) that group alone, the others faint,
                        with its two mean lines across the plot and their
                        values, the key with its counts; a second press shows
                        the three again
    "species means"     the points faint, each group's pair of means as one
                        large mark, and the step from the first group's means
                        to the last's as a dashed path with its two lengths
  A mean line's value stands at an end of the line, over or under it, where
  the points leave the most room; the two lengths of the step likewise, on a
  backing.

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
    crosses         10th to 90th percentile (stats.js, the course's rule): Adelie 35.5 to
                    42.1 and 17.0 to 20.0 mm, Chinstrap 45.2 to 52.2 and 16.7 to 19.9 mm,
                    Gentoo 43.5 to 50.8 and 13.7 to 16.3 mm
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
import { useAxis, usePlotBox, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, round } from 'slidev-addon-course/demo/fmt.js'
import { mean, sd, percentile } from 'slidev-addon-course/demo/stats.js'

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
    xc: [percentile(xs, 0.1), percentile(xs, 0.9)],
    yc: [percentile(ys, 0.1), percentile(ys, 0.9)],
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
  if (state.stage === 'species') return [{ wide: 'sides of each species’ own means', tone: 'dim' }]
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
const CLEAR = 14                                 // px: a text this far from every point is in the clear
const r1 = (v) => Math.round(v * 10) / 10
const textW = (s) => String(s).length * 6.6      // px a text of 13.75 px takes, about

// a circle, a triangle or a square at a place in px, k times the size of a point
function glyph(x, y, shape, open, k = 1) {
  if (shape === 1) {
    const h = (open ? 3.5 : 4) * k
    return { shape, open, d: `M${x} ${r1(y - h)}L${r1(x + 0.866 * h)} ${r1(y + h / 2)}H${r1(x - 0.866 * h)}Z` }
  }
  if (shape === 2) {
    const s = r1((open ? 4.2 : 5) * k)
    return { shape, open, x: r1(x - s / 2), y: r1(y - s / 2), s }
  }
  return { shape, open, x, y, r: r1((open ? R - 0.4 : R) * k) }
}
const mark = (p, shape, open, a) => ({ i: p.i, ...glyph(r1(a.x(p.x)), r1(a.y(p.y)), shape, open) })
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

// how far, in px, the nearest point is from a text's box (0 or less: a point under the text)
function clearance(x0, x1, y0, y1) {
  const a = ax.value
  let best = Infinity
  for (const p of pts.value) {
    const x = a.x(p.x)
    const y = a.y(p.y)
    best = Math.min(best, Math.hypot(Math.max(x0 - x, 0, x - x1), Math.max(y0 - y, 0, y - y1)) - R)
  }
  return best
}
// of the places a text may take, the first in the clear, else the one farthest from the points
function clearest(places) {
  let best = null
  for (const c of places) {
    const room = Math.min(CLEAR, clearance(c.x0, c.x0 + c.w, c.y - 10, c.y + 2))
    if (!best || room > best.room) best = { ...c, room }
  }
  return best
}
const anchored = (c) => ({ ...c, x: c.anchor === 'end' ? c.x0 + c.w : c.anchor === 'middle' ? c.x0 + c.w / 2 : c.x0 })
// the two mean lines across the plot, each with its value at an end of the line
function fullLines(g, colour, key) {
  const a = ax.value
  const x = r1(a.x(g.mx))
  const y = r1(a.y(g.my))
  const tx = `mean ${meanUnit(g.mx)}`
  const ty = `mean ${meanUnit(g.my)}`
  const wx = textW(tx)
  const wy = textW(ty)
  // the upright line's value: at its foot, right of it or left
  const foot = []
  if (x + 6 + wx < a.box.r - 4) foot.push({ x0: x + 6, w: wx, y: a.box.b - 8, anchor: 'start' })
  if (x - 6 - wx > a.box.l + 4) foot.push({ x0: x - 6 - wx, w: wx, y: a.box.b - 8, anchor: 'end' })
  // the level line's value: at its right end or its left, over the line or under it
  const ends = []
  for (const right of [true, false]) {
    for (const dy of [-6, 19]) {
      const x0 = right ? a.box.r - 8 - wy : a.box.l + 8
      if (x > x0 - 6 && x < x0 + wy + 6) continue
      ends.push({ x0, w: wy, y: y + dy, anchor: right ? 'end' : 'start' })
    }
  }
  const notes = []
  const vx = clearest(foot)
  const hy = clearest(ends)
  if (vx) notes.push({ key: `${key}vx`, colour, text: tx, ...anchored(vx) })
  if (hy) notes.push({ key: `${key}hy`, colour, text: ty, ...anchored(hy) })
  return {
    lines: [
      { key: `${key}v`, colour, x1: x, x2: x, y1: a.box.b, y2: a.box.t },
      { key: `${key}h`, colour, x1: a.box.l, x2: a.box.r, y1: y, y2: y },
    ],
    notes,
  }
}
// a group's own two mean lines: a cross through its pair of means, each arm over the middle of its
// points (10th to 90th percentile), so the crosses of two groups do not run into one line
function ownLines(g) {
  const a = ax.value
  const x = r1(a.x(g.mx))
  const y = r1(a.y(g.my))
  const x1 = r1(a.x(Math.min(g.xc[0], g.mx)))
  const x2 = r1(a.x(Math.max(g.xc[1], g.mx)))
  const y1 = r1(a.y(Math.min(g.yc[0], g.my)))
  const y2 = r1(a.y(Math.max(g.yc[1], g.my)))
  return [
    { key: `${g.name}v`, colour: g.colour, own: true, x1: x, x2: x, y1, y2 },
    { key: `${g.name}h`, colour: g.colour, own: true, x1, x2, y1: y, y2: y },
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
// What a filled and an open point are, with their counts (as over the plots of the slide before),
// bottom left: of all rows about their two means; after the split, of the groups about their own,
// added; of the one group shown alone, in its colour and shape.
const sideKey = computed(() => {
  const a = ax.value
  if (!a.ready || !ready.value || (state.stage !== 'sides' && state.stage !== 'species')) return null
  const one = picked.value
  const g = state.stage === 'sides' ? all.value : one ?? added.value
  const c = corner(3)
  const shape = one ? one.k % 3 : 0
  return {
    colour: one ? one.colour : 'var(--fg)',
    rows: [
      { ...glyph(c.x + 5, c.y - 4.5, shape, false, 1.4), tx: c.x + 16, ty: c.y, text: `same side: ${fmt(g.same)}` },
      { ...glyph(c.x + 5, c.y2 - 4.5, shape, true, 1.4), tx: c.x + 16, ty: c.y2, text: `opposite: ${fmt(g.opposite)}` },
    ],
  }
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
  // the upright part's words: beside it, on the side away from the corner first, as far along it as
  // the points leave room (and a little past the corner); clear of the large mark at its start
  const vText = `${t.y} ${t.yWord}`
  const vw = textW(vText)
  const down = yb >= ya ? 1 : -1
  const upright = []
  for (const side of xb >= xa ? [-1, 1] : [1, -1]) {
    for (let d = Math.abs(yb - ya) + 8; d >= 26; d -= 6) upright.push({ x0: side < 0 ? xa - 9 - vw : xa + 9, w: vw, y: r1(ya + down * d + 4), anchor: side < 0 ? 'end' : 'start' })
  }
  // the level part's words: under it or over it, the side away from the upright part first
  const hText = `${t.x} ${t.xWord}`
  const hw = textW(hText)
  const lo = Math.min(xa, xb) + 6
  const hi = Math.max(xa, xb) - 14 - hw
  const level = []
  for (const dy of yb >= ya ? [18, -8] : [-8, 18]) {
    if (hi <= lo) level.push({ x0: (xa + xb - hw) / 2, w: hw, y: yb + dy, anchor: 'middle' })
    else for (let x0 = (lo + hi) / 2, k = 0; x0 >= lo && x0 <= hi; k += 1, x0 = (lo + hi) / 2 + (k % 2 ? 1 : -1) * Math.ceil(k / 2) * 8) level.push({ x0, w: hw, y: yb + dy, anchor: 'middle' })
  }
  const words = [{ text: vText, ...anchored(clearest(upright) ?? { x0: xa - 9 - vw, w: vw, y: (ya + yb) / 2, anchor: 'end' }) }, { text: hText, ...anchored(clearest(level)) }]
  return {
    d: `M${xa} ${ya}V${yb}H${xb}`,
    words: words.map((w) => ({ ...w, x: r1(w.x), bx: r1(w.x0 - 5), by: r1(w.y - 13.5), bw: r1(w.w + 10) })),
  }
})

// ---- controls ---------------------------------------------------------------------------------------
const stages = computed(() => [{ id: 'all', label: `all ${props.counted}` }, { id: 'sides', label: 'show the sides' }])
const splits = computed(() => [{ id: 'species', label: props.splitLabel }, { id: 'means', label: props.meansLabel }])
// one group alone: after a split (before it, a press would give the answer away)
const split = computed(() => state.stage === 'species' || state.stage === 'means')
const ones = computed(() => by.value.map((g) => ({ id: `only-${g.k}`, label: g.name, title: `${g.name} alone`, disabled: !split.value })))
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
            <template v-for="l in guides.lines" :key="l.key">
              <line v-if="l.own" class="ssc-case" :x1="l.x1" :y1="l.y1" :x2="l.x2" :y2="l.y2" />
            </template>
            <line
              v-for="l in guides.lines"
              :key="l.key"
              class="ssc-line"
              :class="{ 'ssc-own': l.own }"
              :style="{ '--k': l.colour }"
              :x1="l.x1" :y1="l.y1" :x2="l.x2" :y2="l.y2"
            />
          </g>
          <text v-for="n in guides.notes" :key="n.key" class="ssc-note dm-halo" :style="{ '--k': n.colour }" :x="n.x" :y="n.y" :text-anchor="n.anchor">{{ n.text }}</text>
          <template v-if="path">
            <path class="ssc-step" :d="path.d" />
            <template v-for="w in path.words" :key="w.text">
              <rect class="ssc-back" :x="w.bx" :y="w.by" :width="w.bw" height="18" rx="3" />
              <text class="dm-text dm-halo" :x="w.x" :y="w.y" :text-anchor="w.anchor">{{ w.text }}</text>
            </template>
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
            <g v-for="k in sideKey.rows" :key="k.text" class="ssc-key" :style="{ '--k': sideKey.colour }">
              <circle v-if="k.shape === 0" :class="k.open ? 'ssc-open' : 'ssc-fill'" :cx="k.x" :cy="k.y" :r="k.r" />
              <path v-else-if="k.shape === 1" :class="k.open ? 'ssc-open' : 'ssc-fill'" :d="k.d" />
              <rect v-else :class="k.open ? 'ssc-open' : 'ssc-fill'" :x="k.x" :y="k.y" :width="k.s" :height="k.s" />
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
            <tr><td>sum</td><td>{{ fmt(added.n) }}</td><td>{{ fmt(added.same) }}</td><td>{{ fmt(added.opposite) }}</td><td /></tr>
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
.ssc-key .ssc-fill,
.ssc-key .ssc-open { opacity: 1; }
.ssc-line { fill: none; stroke: var(--k); stroke-width: 2; }
.ssc-line.ssc-own { stroke-width: 2.6; stroke-linecap: round; }
.ssc-case { fill: none; stroke: var(--bg); stroke-width: 5.6; stroke-linecap: round; opacity: 0.9; }
.ssc-back { fill: var(--bg); stroke: none; opacity: 0.86; }
.ssc-note { fill: var(--k); font-size: var(--fig-tick-label); }
.ssc-name { fill: var(--k); font-size: var(--fig-axis-label); }
.ssc-big { fill: var(--k); stroke: var(--fg); stroke-width: 2; }
.ssc-step { fill: none; stroke: var(--fg); stroke-width: 1.75; stroke-dasharray: 5 4; }
.ssc-off { opacity: 0.4; }
</style>
