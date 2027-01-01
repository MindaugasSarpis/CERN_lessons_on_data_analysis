<!--
  MeanMedianDrag — one column of values as bricks on an axis, with its mean,
  its median and its s, recomputed as one value is added or changed: the mean
  and s follow one wrong value, the median does not.

    <MeanMedianDrag src="p8_penguins" field="body_mass_g" unit="g" x-label="body mass (g)"
                    :typo-from="6300" :typo-to="63000" :add-value="-999"
                    instruction="Drag a value, or press a button, and read the three numbers."
                    class="fig-fill mt-sm" />

  Props
    src, field   the data file and the key of its list of values
    unit, xLabel the unit of the values; the axis' words
    addValue     the value the first button adds ("add a −999")
    typoFrom, typoTo   the second button writes typoTo in place of the first
                 value equal to typoFrom ("63 000 for 6300")
    instruction  the line at the foot
    syncId       a suffix for a second copy on one slide
    mode         the opening mode: "mean" (default) or "quart"
    modeButtons  false hides the two mode buttons (default true): the outlier
                 slide shows mean and s only, the percentile slide opens on
                 quartiles and whiskers
    holdAxis     true keeps the axis at the data's own range in every state
                 (default false: the axis grows to hold a planted value). A
                 value outside is then always the marker at the frame's edge
                 with its number, and "zoom to the birds" is not offered: a
                 box that must be seen not to move needs an axis that does not
    keepBox      true draws the box and whiskers, dimmed, in the mode "mean
                 and s" too (default false), so the band and the box are seen
                 together after a mistake

  Draws. Each value is a brick standing on a beam at its place on the axis
  (the values are multiples of 25 g, so equal values stack). Mode "mean and
  s": a triangle under the beam at the mean (--c4, the mean's colour in the
  week's figures), a band from mean − s to mean + s, a line at the median
  (--c1, as the box plot of the next slide draws it). Mode "quartiles and
  whiskers": the box from the 25th to the 75th percentile, the median in it,
  whiskers to the last values within 1.5 box lengths, the values beyond as
  open points. A value that was added or changed is --warn. The heaviest
  value carries its number in the mode "mean and s" (in the other mode the
  whisker names it); a number stands over every stack it covers, with a
  leader down to its own.

  Controls. Press near a brick and drag it: the value follows in steps of the
  data's grid (25 g); the axis holds still during the drag and rescales once
  on release. Each mistake button starts from the opening state. "zoom to the
  birds" appears once a value lies outside the data's own range (2500 to
  6500 g): it returns to that range and draws the value outside as a marker
  at the frame's edge, which can be dragged back in. One value at a time is
  changed: taking another brick puts the first back.

  Numbers checked (data2027/p8_penguins.json, key body_mass_g; p8.json
  mass_*, mass_bands_one_s, mass_box_*; brief P8, section 3.2)
    opening            N 342, mean 4202 g, median 4050 g, s 802 g, band 3400–5004 g;
                       quartiles 3550, 4050, 4750 g, whiskers 2700 and 6300 g, none beyond
    "add a −999"       343, 4187 g, 4050 g, 849 g, band 3338–5035 g; axis −2000 to 7000 g;
                       quartiles unchanged, whiskers 2700 and 6300 g, 1 value beyond
    "63 000 for 6300"  342, 4368 g (4367.54), 4050 g, 3277 g, band 1090–7645 g; axis 0 to
                       70 000 g; whiskers 2700 and 6050 g, 1 value beyond
    with hold-axis     the axis 2500 to 6500 g in all three states; −999 g an arrow at the
                       left edge, 63 000 g one at the right edge; the numbers as above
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
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { mean, sd, median, box as boxOf, gridOf } from 'slidev-addon-course/demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, required: true },
  unit: { type: String, default: '' },
  xLabel: { type: String, default: '' },
  addValue: { type: Number, default: null },
  typoFrom: { type: Number, default: null },
  typoTo: { type: Number, default: null },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
  mode: { type: String, default: 'mean' },
  modeButtons: { type: Boolean, default: true },
  holdAxis: { type: Boolean, default: false },
  keepBox: { type: Boolean, default: false },
})

const data = useData(() => props.src)
const base = computed(() => data.value?.[props.field] ?? [])
const ready = computed(() => base.value.length > 0)
const N = computed(() => base.value.length)

// extra: the added value, or null · moved: { i, v }, one value of the list changed · zoom: the data's own
// range although a value lies outside it · mode: 'mean' | 'quart' · hold: the axis' range during a drag
const state = useDemoSync(`MeanMedianDrag${props.syncId}`, { extra: null, moved: null, zoom: false, mode: props.mode === 'quart' ? 'quart' : 'mean', hold: null })

const values = computed(() => {
  const v = base.value.slice()
  if (state.moved && state.moved.i < v.length) v[state.moved.i] = state.moved.v
  if (state.extra != null) v.push(state.extra)
  return v
})
const grid = computed(() => gridOf(base.value))
const num = (v) => fmt(v, { digits: 0 })
const withUnit = (v) => fmt(v, { digits: 0, unit: props.unit })

// ---- the numbers ----------------------------------------------------------------------------------
const stats = computed(() => {
  const v = values.value
  const m = mean(v)
  const s = sd(v)
  return { n: v.length, mean: m, s, median: median(v), band: [m - s, m + s], box: boxOf(v) }
})
const span = (a, b) => (a < 0 ? `${num(a)} to ${withUnit(b)}` : `${num(a)}–${withUnit(b)}`)
const readout = computed(() => {
  const t = stats.value
  if (state.mode === 'quart') {
    return [
      { label: 'N', value: num(t.n) },
      { label: 'quartiles', value: `${num(t.box.q1)}, ${num(t.box.median)}, ${num(t.box.q3)}`, unit: props.unit },
      { label: 'whiskers', value: `${num(t.box.whiskers[0])} and ${num(t.box.whiskers[1])}`, unit: props.unit },
      { label: 'beyond them', value: t.box.beyond.length ? `${t.box.beyond.length} value${t.box.beyond.length > 1 ? 's' : ''}` : 'none', tone: t.box.beyond.length ? 'warn' : null },
    ]
  }
  return [
    { label: 'N', value: num(t.n) },
    { label: 'mean', value: num(t.mean), unit: props.unit },
    { label: 'median', value: num(t.median), unit: props.unit },
    { label: '*s*', value: num(t.s), unit: props.unit },
    { wide: 'from mean − *s* to mean + *s*', tone: 'dim' },
    { wide: span(t.band[0], t.band[1]) },
  ]
})

// ---- the axis ---------------------------------------------------------------------------------------
const home = computed(() => {
  if (!ready.value) return [0, 1]
  const lo = Math.min(...base.value)
  const hi = Math.max(...base.value)
  const st = niceStep(hi - lo, 8)
  return [Math.floor(lo / st) * st, Math.ceil(hi / st) * st]
})
const outside = computed(() => values.value.map((v, i) => ({ v, i })).filter((d) => d.v < home.value[0] || d.v > home.value[1]))
const range = computed(() => {
  if (state.hold) return state.hold
  if (props.holdAxis || state.zoom || !outside.value.length) return home.value
  const lo = Math.min(home.value[0], ...values.value)
  const hi = Math.max(home.value[1], ...values.value)
  const st = niceStep(hi - lo, 8)
  // a value at the very end of the range would be cut by the frame: one step more on that side
  let a = Math.floor(lo / st) * st
  let b = Math.ceil(hi / st) * st
  if (lo - a < 0.03 * (b - a)) a -= st
  if (b - hi < 0.03 * (b - a)) b += st
  return [a, b]
})
const plot = usePlotBox()
const ax = useAxis(() => ({
  x: { min: range.value[0], max: range.value[1], minor: 2, label: props.xLabel || (props.unit ? `(${props.unit})` : false) },
  y: { min: 0, max: 1, ticks: [], label: false },
  margin: { l: 20, r: 26, t: 12, b: 46 },
}), plot)

// ---- the bricks ---------------------------------------------------------------------------------------
const BRICK = { h: 8, gap: 1.5, w: 3.5 }
const beam = computed(() => ax.value.box.b - 44)
const heavy = computed(() => (ready.value ? base.value.indexOf(Math.max(...base.value)) : -1))
// the values that carry a label: the heaviest (marked from the start), the one moved, the one added
const marked = computed(() => {
  const out = []
  const v = values.value
  if (state.moved && state.moved.i !== heavy.value) out.push({ i: state.moved.i, v: v[state.moved.i], wrong: true })
  if (heavy.value >= 0) out.push({ i: heavy.value, v: v[heavy.value], wrong: state.moved?.i === heavy.value })
  if (state.extra != null) out.push({ i: N.value, v: state.extra, wrong: true })
  return out
})
const inFrame = (v) => v >= range.value[0] && v <= range.value[1]
const bricks = computed(() => {
  const a = ax.value
  if (!a.ready) return []
  const perGrid = Math.abs(a.x(grid.value) - a.x(0))
  const w = Math.max(2, Math.min(BRICK.w, perGrid - 0.4))
  const count = new Map()
  for (const v of values.value) count.set(v, (count.get(v) || 0) + 1)
  const wrong = new Map()
  for (const m of marked.value) if (m.wrong) wrong.set(m.v, (wrong.get(m.v) || 0) + 1)
  const out = []
  for (const [v, n] of count) {
    if (!inFrame(v)) continue
    const x = a.x(v) - w / 2
    const nWrong = wrong.get(v) || 0
    for (let j = 0; j < n; j++) out.push({ key: `${v}:${j}`, x, y: beam.value - (j + 1) * (BRICK.h + BRICK.gap), w, wrong: j >= n - nWrong })
  }
  return out
})
const stacks = computed(() => {
  const count = new Map()
  for (const v of values.value) count.set(v, (count.get(v) || 0) + 1)
  return count
})
// the tallest stack of the data as it came: the box stands clear of it, and does not move when a value is planted
const tallest = computed(() => {
  const count = new Map()
  let most = 0
  for (const v of base.value) { count.set(v, (count.get(v) || 0) + 1); most = Math.max(most, count.get(v)) }
  return most
})
const stackTop = (v) => beam.value - (stacks.value.get(v) || 0) * (BRICK.h + BRICK.gap)
// A value's number: over every stack its text covers; a leader joins it to its own stack when that lifts it.
// In the mode "quartiles and whiskers" the heaviest value has none (the whisker's number is the same one).
const CHAR = 7.2                                         // px a character of a number takes, about
const labels = computed(() => {
  const a = ax.value
  if (!a.ready) return []
  return marked.value.filter((m) => inFrame(m.v) && (m.wrong || state.mode !== 'quart')).map((m) => {
    const x = a.x(m.v)
    const text = withUnit(m.v)
    const w = text.length * CHAR + 6
    const right = x > a.box.r - 70
    const left = x < a.box.l + 70
    const tx = x + (right ? -4 : left ? 4 : 0)
    const [x0, x1] = right ? [tx - w, tx] : left ? [tx, tx + w] : [tx - w / 2, tx + w / 2]
    const own = stackTop(m.v)
    let top = own
    for (const v of stacks.value.keys()) {
      const p = a.x(v)
      if (p > x0 - 3 && p < x1 + 3) top = Math.min(top, stackTop(v))
    }
    return {
      key: m.i, x: tx, y: top - 7, anchor: right ? 'end' : left ? 'start' : 'middle', text, wrong: m.wrong,
      leader: own - top > 6 ? { x, y1: own - 2, y2: right || left ? top - 12 : top - 3 } : null,
    }
  })
})
// a value outside the frame: a marker at the frame's edge, at the height of the first brick
const edges = computed(() => {
  const a = ax.value
  if (!a.ready) return []
  return marked.value.filter((m) => !inFrame(m.v)).map((m) => {
    const left = m.v < range.value[0]
    const x = left ? a.box.l + 8 : a.box.r - 8
    const y = beam.value - 62
    return {
      i: m.i, x, y, left,
      text: withUnit(m.v),
      arrow: left ? `M${x} ${y}l10 -6v12z` : `M${x} ${y}l-10 -6v12z`,
      tx: left ? x + 16 : x - 16,
    }
  })
})

// ---- mean, median, band, box ------------------------------------------------------------------------
// the band's label, over its middle; beside the median's line when the line would cross it
const BAND_TEXT = 136
function bandLabel(x1, x2, xmed) {
  const mid = (x1 + x2) / 2
  if (Math.abs(xmed - mid) > BAND_TEXT / 2 + 6) return { x: mid, anchor: 'middle' }
  return xmed < mid ? { x: xmed + 8, anchor: 'start' } : { x: xmed - 8, anchor: 'end' }
}
const marks = computed(() => {
  const a = ax.value
  if (!a.ready) return null
  const t = stats.value
  const side = (x, room) => (x > a.box.r - room ? { x: x - 9, anchor: 'end' } : { x: x + 9, anchor: 'start' })
  const xm = a.x(t.mean)
  const xmed = a.x(t.median)
  const top = beam.value - 124
  // the box (26 px high): 28 px over the data's tallest stack, and with keepBox over the band's words too; the same place in both modes
  const by = beam.value - Math.max(158, tallest.value * (BRICK.h + BRICK.gap) + 54, props.keepBox ? 180 : 0)
  const b = t.box
  const far = (p, q) => Math.abs(a.x(p) - a.x(q)) > 46
  return {
    mean: { x: xm, tri: `M${xm} ${beam.value + 3}l8 13h-16z`, label: { ...side(xm + 4, 110), y: beam.value + 30 } },
    median: { x: xmed, y1: state.mode === 'quart' ? by + 26 : a.box.t + 36, label: { ...side(xmed - 3, 120), y: a.box.t + 22 } },
    band: { x: a.x(t.band[0]), w: a.x(t.band[1]) - a.x(t.band[0]), y: top, h: beam.value - top, label: bandLabel(a.x(t.band[0]), a.x(t.band[1]), xmed) },
    box: {
      x: a.x(b.q1), w: a.x(b.q3) - a.x(b.q1), y: by, h: 26, mid: by + 13,
      lo: a.x(b.whiskers[0]), hi: a.x(b.whiskers[1]),
      beyond: b.beyond.filter(inFrame).map((v) => a.x(v)),
      texts: [
        far(b.q1, b.q3) ? { x: a.x(b.q1), text: num(b.q1) } : null,
        far(b.q1, b.q3) ? { x: a.x(b.q3), text: num(b.q3) } : null,
        far(b.whiskers[0], b.q1) ? { x: a.x(b.whiskers[0]), text: num(b.whiskers[0]) } : null,
        far(b.whiskers[1], b.q3) ? { x: a.x(b.whiskers[1]), text: num(b.whiskers[1]) } : null,
      ].filter(Boolean),
    },
  }
})

// ---- controls ---------------------------------------------------------------------------------------
const mistakes = computed(() => {
  const out = []
  if (props.addValue != null) out.push({ id: 'add', label: `add a ${fmt(props.addValue)}` })
  if (props.typoFrom != null && props.typoTo != null) out.push({ id: 'typo', label: `${fmt(props.typoTo)} for ${fmt(props.typoFrom)}` })
  return out
})
const activeMistake = computed(() => {
  if (state.extra === props.addValue && state.extra != null && !state.moved) return 'add'
  if (state.extra == null && state.moved && state.moved.v === props.typoTo && base.value[state.moved.i] === props.typoFrom) return 'typo'
  return null
})
function plant(id) {
  state.hold = null
  state.zoom = false
  if (id === 'add') { state.moved = null; state.extra = props.addValue }
  else {
    const i = base.value.indexOf(props.typoFrom)
    state.extra = null
    state.moved = { i: i < 0 ? heavy.value : i, v: props.typoTo }
  }
}
const modes = [{ id: 'mean', label: 'mean and *s*' }, { id: 'quart', label: 'quartiles and whiskers' }]
const zoomButtons = computed(() => (outside.value.length && !props.holdAxis ? [{ id: 'zoom', label: 'zoom to the birds' }] : []))

// ---- dragging -----------------------------------------------------------------------------------------
let grabbed = null
function press(p) {
  const a = ax.value
  if (!a.ready) return
  grabbed = null
  for (const e of edges.value) if (Math.abs(p.x - e.x) < 70 && Math.abs(p.y - e.y) < 34) grabbed = e.i
  if (grabbed == null) {
    // the nearest value; among equals, one that is already marked
    let best = 16
    const order = [...marked.value.map((m) => m.i), ...values.value.map((_, i) => i)]
    for (const i of order) {
      const v = values.value[i]
      if (!inFrame(v)) continue
      const d = Math.abs(a.x(v) - p.x)
      if (d < best - 1e-6) { best = d; grabbed = i }
    }
  }
  if (grabbed == null) return
  if (grabbed < N.value && state.moved && state.moved.i !== grabbed) state.moved = null
  state.hold = [range.value[0], range.value[1]]
}
function drag(p) {
  if (grabbed == null || !state.hold) return
  const [lo, hi] = state.hold
  const raw = Math.min(hi, Math.max(lo, ax.value.xInv(p.x)))
  const v = Math.round(raw / grid.value) * grid.value
  if (grabbed === N.value) state.extra = v
  else if (!state.moved || state.moved.i !== grabbed || state.moved.v !== v) state.moved = { i: grabbed, v }
}
function release() {
  if (grabbed != null && grabbed < N.value && state.moved && state.moved.v === base.value[state.moved.i]) state.moved = null
  grabbed = null
  state.hold = null
  if (!outside.value.length) state.zoom = false
}
const plotLabel = computed(() => {
  const t = stats.value
  return `${t.n} values on an axis; mean ${withUnit(t.mean)}, median ${withUnit(t.median)}, s ${withUnit(t.s)}`
})
</script>

<template>
  <DemoFrame class="mmd" :ready="ready" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="plot" interactive :label="plotLabel" @press="press" @drag="drag" @release="release">
        <template v-if="ax.ready && marks">
          <g :clip-path="`url(#${id})`">
            <rect v-if="state.mode === 'mean'" class="mmd-band" :x="marks.band.x" :y="marks.band.y" :width="Math.max(0, marks.band.w)" :height="marks.band.h" />
            <g v-if="state.mode === 'quart' || keepBox" :class="{ 'mmd-dimmed': state.mode !== 'quart' }">
              <line class="mmd-whisker" :x1="marks.box.lo" :x2="marks.box.x" :y1="marks.box.mid" :y2="marks.box.mid" />
              <line class="mmd-whisker" :x1="marks.box.x + marks.box.w" :x2="marks.box.hi" :y1="marks.box.mid" :y2="marks.box.mid" />
              <line class="mmd-whisker" :x1="marks.box.lo" :x2="marks.box.lo" :y1="marks.box.mid - 7" :y2="marks.box.mid + 7" />
              <line class="mmd-whisker" :x1="marks.box.hi" :x2="marks.box.hi" :y1="marks.box.mid - 7" :y2="marks.box.mid + 7" />
              <rect class="mmd-box" :x="marks.box.x" :y="marks.box.y" :width="Math.max(0, marks.box.w)" :height="marks.box.h" />
              <line class="mmd-median mmd-median-box" :x1="marks.median.x" :x2="marks.median.x" :y1="marks.box.y" :y2="marks.box.y + marks.box.h" />
              <circle v-for="(x, k) in marks.box.beyond" :key="'o' + k" class="dm-point-hollow" :cx="x" :cy="marks.box.mid" r="4" />
            </g>
            <rect v-for="b in bricks" :key="b.key" class="mmd-brick" :class="{ 'mmd-wrong': b.wrong }" :x="b.x" :y="b.y" :width="b.w" :height="8" />
            <line class="mmd-median" :x1="marks.median.x" :x2="marks.median.x" :y1="marks.median.y1" :y2="beam" />
          </g>
          <line class="mmd-beam" :x1="ax.box.l" :x2="ax.box.r" :y1="beam" :y2="beam" />
          <template v-if="state.mode === 'mean'">
            <path class="mmd-mean" :d="marks.mean.tri" />
            <text class="mmd-mean-text dm-halo" :x="marks.mean.label.x" :y="marks.mean.label.y" :text-anchor="marks.mean.label.anchor">mean {{ withUnit(stats.mean) }}</text>
            <text v-if="marks.band.w > 150" class="mmd-mean-text dm-halo" :x="marks.band.label.x" :y="marks.band.y - 7" :text-anchor="marks.band.label.anchor">mean − <tspan class="ixf-it">s</tspan> to mean + <tspan class="ixf-it">s</tspan></text>
          </template>
          <template v-else>
            <text v-for="(t, k) in marks.box.texts" :key="'q' + k" class="dm-text dm-halo" :x="t.x" :y="marks.box.y - 8" text-anchor="middle">{{ t.text }}</text>
          </template>
          <text class="mmd-median-text dm-halo" :x="marks.median.label.x" :y="marks.median.label.y" :text-anchor="marks.median.label.anchor">median {{ withUnit(stats.median) }}</text>
          <template v-for="l in labels" :key="'l' + l.key">
            <line v-if="l.leader" class="mmd-leader" :class="{ 'mmd-leader-wrong': l.wrong }" :x1="l.leader.x" :x2="l.leader.x" :y1="l.leader.y1" :y2="l.leader.y2" />
            <text class="dm-halo" :class="l.wrong ? 'dm-text-warn' : 'dm-text-dim'" :x="l.x" :y="l.y" :text-anchor="l.anchor">{{ l.text }}</text>
          </template>
          <g v-for="e in edges" :key="'e' + e.i" class="dm-grab">
            <path class="mmd-edge" :d="e.arrow" />
            <text class="dm-text-warn dm-halo" :x="e.tx" :y="e.y + 5" :text-anchor="e.left ? 'start' : 'end'">{{ e.text }}</text>
          </g>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="mistakes" :active="activeMistake" @press="plant" />
      <DemoButtons v-if="modeButtons" :buttons="modes" :active="state.mode" @press="(m) => (state.mode = m)" />
      <DemoButtons :buttons="zoomButtons" :active="state.zoom ? 'zoom' : null" reset @press="state.zoom = !state.zoom" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.mmd-brick { fill: var(--fg); opacity: 0.82; }
.mmd-brick.mmd-wrong { fill: var(--warn); opacity: 1; }
.mmd-beam { stroke: var(--fg-2); stroke-width: 1.2; }
.mmd-band { fill: color-mix(in srgb, var(--demo-c4) 15%, transparent); stroke: none; }
.mmd-mean { fill: var(--demo-c4); stroke: var(--bg); stroke-width: 1; }
.mmd-mean-text { fill: var(--demo-c4); font-size: var(--fig-tick-label); }
.mmd-median { stroke: var(--demo-c1); stroke-width: 2; }
.mmd-median-box { stroke-width: 2.6; }
.mmd-median-text { fill: var(--demo-c1); font-size: var(--fig-tick-label); }
.mmd-box { fill: color-mix(in srgb, var(--demo-c1) 16%, transparent); stroke: var(--demo-c1); stroke-width: 1.5; }
.mmd-whisker { stroke: var(--demo-c1); stroke-width: 1.5; }
.mmd-edge { fill: var(--warn); stroke: none; }
.mmd-dimmed { opacity: 0.4; }
.mmd-leader { stroke: var(--dim); stroke-width: 1; }
.mmd-leader.mmd-leader-wrong { stroke: var(--warn); }
</style>
