<!--
  TurningSurface (2027) — one hill, Maunga Whau (Mt Eden, Auckland), as a
  shaded surface that turns in 3D and as a contour map: the same heights.

    <TurningSurface src="p07_volcano" class="fig-fill mt-sm" />
    <TurningSurface src="p07_volcano" mode="map" />        opens as the map
    <TurningSurface src="p07_volcano" question />          "where is the top?" before the map

  Props
    src           the data file: rows, cols, spacing (m), z (rows × cols heights,
                  z[i][j]: i south to north, j east to west), contours
                  ([{ level, lines: [{ x, y }] }], in metres on the same grid)
    mode          "surface" or "map" at the opening
    exaggeration  how many times its true scale the height is drawn (2, as
                  R's own demo of the data draws it)
    azim, elev    the opening view, degrees
    turnSeconds   seconds a turn takes while it turns by itself
    question      a question for the room before "map", "where is the top?":
                  a press on the hill leaves a mark; the map then says where
                  the mark lies (below)
    instruction, syncId

  Surface: the kit's DemoScene3D (the 3D engine of the explainers), coloured
  by height (viridis, with its key), lit from the upper left. It turns by
  itself until the first drag or button; a drag turns and tilts it.
  Map: the same surface seen from straight above, with the lines of equal
  height of the data file on it, each at its own height. Every line is drawn
  the same way, light with a dark edge, so it shows on the dark heights and
  on the light ones; the lines at every 50 m are heavier. A drag in the map
  tilts it: the lines are seen to lie on the hill.
  The map is drawn without perspective (the eye 1000 box lengths away, where
  the surface has it at 6): with perspective the low ground, further from the
  eye than the top of the box that carries the marks of the axes, was drawn
  about 7% smaller than those marks say (the grid's 0 to 860 m from about 30
  to 830 m).
  Without it every height lies on the scale of the axes, the grid's edge is
  the frame, and the name of the upright axis has room beside its numbers,
  so the map fills the same frame as the surface. The surface keeps its
  perspective; the two pictures change over at the press of the button.
  From above, south to north runs to the right and east to west upwards, as
  in R's own picture of the data ("Metres North", "Metres West"); the axes
  are named "north (m)" and "west (m)" (a longer name does not fit beside
  the map's upright axis).

  With `question`: the point at the highest cell and its "195 m" are left
  off the surface and drawn on the map only; the line under the picture asks
  for the press, and on the map names the heavier line. A press on the hill
  that is let go without a drag (a drag still turns it) leaves a mark at the
  grid point drawn nearest the press, on the part of the surface in front
  there; a second press moves it; the audience's window shows the same mark. The
  readout of the surface says only that a mark is placed. On the map only
  the highest line (190 m) is heavier than the rest (no heavier line every
  50 m: two weights, and one row of the readout names the heavier one), the
  mark carries its height, a dashed line joins it to the highest cell, and
  the readout says whether the mark lies inside the 190 m line, on it or
  outside it (tested against the line as it is drawn), its height, and its
  distance on the ground from the highest cell. "reset" takes the mark away.
  A press on the map marks too.
  The press is found on the turned surface itself: DemoScene3D gives the
  place on the screen of every grid point in the view shown (placer()); of
  the grid cells whose drawn outline holds the press, the one nearest the
  eye is the one seen, and its corner nearest the press takes the mark.
  Checked in the built deck at six views, three presses each: the 15 that
  fell on the hill each left the mark within 3 px of the press, the 3 beside
  the hill left the mark where it was.

  Numbers checked (data2027/p07_volcano.json; p7.json volcano_*)
    87 × 61 heights on a 10 m grid: 860 m south to north, 600 m east to west
    lowest 94 m, highest 195 m
    lines of equal height every 10 m from 100 to 190 m: 10 heights
    question: the highest cell, 195 m, is 190 m north and 300 m west of the
      grid's corner; the 190 m line is one closed line, 45 m by 130 m; the
      28 cells above 190 m lie inside it; of the 23 cells of exactly 190 m,
      14 lie on it and 9 outside it (a level step beside the top); a mark on
      the rim across the crater, 280 m north and 440 m west (180 m):
      outside, 166 m from the highest cell
-->
<script setup>
import { computed, ref } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoScene3D from 'slidev-addon-course/components/demo/DemoScene3D.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  mode: { type: String, default: 'surface' },
  exaggeration: { type: Number, default: 2 },
  azim: { type: Number, default: -62 },
  elev: { type: Number, default: 34 },
  turnSeconds: { type: Number, default: 60 },
  question: { type: Boolean, default: false },
  instruction: { type: String, default: 'Drag to turn it. Press map: a line every 10 m.' },
  syncId: { type: String, default: '' },
})

const reduceMotion = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
const HEAVY = 50           // a heavier line at every multiple of this height, m
const NEAR = 6             // the eye's distance from the surface, in box lengths
const FAR = 1000           // … and from the map: no perspective, every height on the scale of the axes
const LINE = { thin: 1, heavy: 2, top: 2.8, edge: 1.6 }               // px: the lines of equal height, and their dark edge
const X_LEN = 1.72         // the longer side of the map, in the engine's box units
const TURN = 'Drag to turn it. Press map: a line every 10 m.'        // the instruction when none is given
const ASK = 'Press the hill where its top is. Then press map.'
const ASK_MAP = 'The heavier line is at 190 m. Drag the map to tilt it.'
const MARK = 'var(--c2)'                                    // the room's mark: the second series colour

const data = useData(() => props.src)
const ready = computed(() => Array.isArray(data.value?.z) && Array.isArray(data.value?.contours))

// the camera and the picture (surface or map) are one state, the engine's snapshot
const MAP_VIEW = { az: -90, el: 90, spin: false, view: 'above', state: 'map' }
const opening = props.mode === 'map' ? MAP_VIEW : { az: props.azim, el: props.elev, spin: !reduceMotion && props.turnSeconds > 0, view: null, state: 'surface' }
const state = useDemoSync(`TurningSurface${props.syncId}`, { view: opening, mark: null })
const mode = computed(() => (state.view?.state === 'map' ? 'map' : 'surface'))
const spinning = computed(() => !!state.view?.spin)

const info = computed(() => {
  const d = data.value
  let lo = Infinity
  let hi = -Infinity
  let top = [0, 0]
  d.z.forEach((row, i) => row.forEach((h, j) => {
    if (h < lo) lo = h
    if (h > hi) { hi = h; top = [i, j] }
  }))
  return { lo, hi, top, w: (d.rows - 1) * d.spacing, h: (d.cols - 1) * d.spacing, line: Math.max(...d.contours.map((c) => c.level)) }
})
// question: the room's mark, a grid point [i, j]
const mark = computed(() => {
  const m = state.mark
  const d = data.value
  if (!props.question || !ready.value || !Array.isArray(m) || !(m[0] >= 0 && m[0] < d.rows && m[1] >= 0 && m[1] < d.cols)) return null
  const I = info.value
  const height = d.z[m[0]][m[1]]
  const x = m[0] * d.spacing
  const y = m[1] * d.spacing
  // against the highest line as it is drawn: on it (within half a metre), inside it, or outside it
  let where = 'outside'
  for (const l of d.contours.find((c) => c.level === I.line)?.lines ?? []) {
    let inside = false
    let on = false
    for (let a = 0, b = l.x.length - 1; a < l.x.length; b = a++) {
      const [x1, y1, x2, y2] = [l.x[a], l.y[a], l.x[b], l.y[b]]
      const len2 = (x2 - x1) ** 2 + (y2 - y1) ** 2
      const t = len2 ? Math.min(1, Math.max(0, ((x - x1) * (x2 - x1) + (y - y1) * (y2 - y1)) / len2)) : 0
      if (Math.hypot(x - x1 - t * (x2 - x1), y - y1 - t * (y2 - y1)) < 0.5) on = true
      if ((y1 > y) !== (y2 > y) && x < ((x2 - x1) * (y - y1)) / (y2 - y1) + x1) inside = !inside
    }
    if (on) { where = 'on'; break }
    if (inside) where = 'inside'
  }
  return { i: m[0], j: m[1], x, y, height, where, far: d.spacing * Math.hypot(m[0] - I.top[0], m[1] - I.top[1]) }
})
const ticksOf = (lo, hi, step) => { const out = []; for (let v = Math.ceil(lo / step) * step; v <= hi + 1e-9; v += step) out.push(v + 0); return out }

const spec = computed(() => {
  if (!ready.value) return null
  const d = data.value
  const I = info.value
  const z0 = Math.floor(I.lo / 10) * 10
  const z1 = Math.ceil(I.hi / 10) * 10
  const perMetre = X_LEN / I.w
  // every line the same: light, on a dark edge drawn under it
  const lines = []
  for (const c of d.contours) {
    const width = props.question ? (c.level === I.line ? LINE.top : LINE.thin) : c.level % HEAVY === 0 ? LINE.heavy : LINE.thin
    for (const l of c.lines) {
      if (l.x.length < 2) continue
      lines.push({ type: 'line', in: ['map'], x: l.x, y: l.y, z: c.level, color: 'bg', width: width + LINE.edge, opacity: 0.8, lift: 0.1 })
      lines.push({ type: 'line', in: ['map'], x: l.x, y: l.y, z: c.level, color: 'fg', width, lift: 0.11 })
    }
  }
  return {
    explain3d: 1,
    name: 'turning-surface',
    label: `Maunga Whau: ${d.rows} × ${d.cols} heights from ${I.lo} to ${I.hi} m as a surface and as a contour map`,
    axes: [
      { label: 'north (m)', lo: 0, hi: I.w, len: X_LEN, ticks: ticksOf(0, I.w, 200), decimals: 0 },
      { label: 'west (m)', lo: 0, hi: I.h, len: I.h * perMetre, ticks: ticksOf(0, I.h, 200), decimals: 0 },
      { label: 'height (m)', lo: z0, hi: z1, len: (z1 - z0) * perMetre * props.exaggeration, ticks: ticksOf(z0, z1, 50), decimals: 0 },
    ],
    view: { azim: props.azim, elev: props.elev, dist: mode.value === 'map' ? FAR : NEAR, turn: props.turnSeconds },
    views: [{ id: 'above', label: 'from above', azim: -90, elev: 90 }],
    states: [{ id: 'surface', label: 'surface' }, { id: 'map', label: 'contour map' }],
    key: { label: 'height (m)', ticks: ticksOf(I.lo, I.hi, 20), decimals: 0 },
    layers: [
      { type: 'surface', grid: { nx: d.rows, ny: d.cols }, z: 'data:H', palette: 'viridis', range: [I.lo, I.hi] },
      ...lines,
      { type: 'marker', ...(props.question ? { in: ['map'] } : {}), at: [I.top[0] * d.spacing, I.top[1] * d.spacing, I.hi], label: `${fmt(I.hi)} m`, color: 'fg', radius: 3.4, lift: 0.14, dx: 9, dy: -11 },
    ],
  }
})
// question: the mark, on the surface and on the map; on the map with its height and a line to the highest cell
const overlay = computed(() => {
  const m = mark.value
  if (!m || !spec.value) return null
  const d = data.value
  const I = info.value
  const top = [I.top[0] * d.spacing, I.top[1] * d.spacing]
  const dot = { type: 'marker', at: [m.x, m.y, m.height], color: MARK, radius: 6.5, lift: 0.16 }
  return {
    explain3d: 1,
    name: 'turning-surface-mark',
    label: 'the mark the room placed',
    axes: spec.value.axes,
    states: spec.value.states,
    layers: [
      { type: 'line', in: ['map'], x: [m.x, top[0]], y: [m.y, top[1]], z: I.hi, color: MARK, width: 2, dash: '5 4', lift: 0.12 },
      { ...dot, in: ['surface'] },
      { ...dot, in: ['map'], label: `${fmt(m.height)} m`, anchor: 'end', dx: -10, dy: 13 },
    ],
  }
})
const sceneData = computed(() => {
  if (!ready.value) return {}
  const d = data.value
  const H = []
  for (let j = 0; j < d.cols; j++) for (let i = 0; i < d.rows; i++) H.push(d.z[i][j])
  return { H }
})

const scene = ref(null)
function press(id) {
  if (id === 'turn') { scene.value?.toggleSpin(); return }
  if (id === 'map') state.view = { ...MAP_VIEW }
  else state.view = { az: props.azim, el: props.elev, spin: false, view: '@home', state: 'surface' }
}
function reset() { state.$reset() }

// question: a press on the hill. Of the grid cells whose drawn outline holds the press, the one
// nearest the eye is the one seen; its corner drawn nearest the press takes the mark.
function onTap(p) {
  if (!props.question || !ready.value) return
  const at = scene.value?.placer?.()
  if (!at) return
  const d = data.value
  const n = d.rows
  const m = d.cols
  const X = new Float64Array(n * m)
  const Y = new Float64Array(n * m)
  const D = new Float64Array(n * m)
  for (let i = 0; i < n; i++) {
    for (let j = 0; j < m; j++) {
      const q = at(i * d.spacing, j * d.spacing, d.z[i][j])
      X[i * m + j] = q.x; Y[i * m + j] = q.y; D[i * m + j] = q.d
    }
  }
  let seen = null
  for (let i = 0; i < n - 1; i++) {
    for (let j = 0; j < m - 1; j++) {
      const c = [i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1]
      if (c.every((k) => X[k] < p.x) || c.every((k) => X[k] > p.x) || c.every((k) => Y[k] < p.y) || c.every((k) => Y[k] > p.y)) continue
      let inside = false
      for (let a = 0, b = 3; a < 4; b = a++) {
        if ((Y[c[a]] > p.y) !== (Y[c[b]] > p.y) && p.x < ((X[c[b]] - X[c[a]]) * (p.y - Y[c[a]])) / (Y[c[b]] - Y[c[a]]) + X[c[a]]) inside = !inside
      }
      if (!inside) continue
      const depth = (D[c[0]] + D[c[1]] + D[c[2]] + D[c[3]]) / 4
      if (!seen || depth > seen.depth) seen = { depth, c }
    }
  }
  if (!seen) return
  const k = seen.c.reduce((a, b) => (Math.hypot(X[b] - p.x, Y[b] - p.y) < Math.hypot(X[a] - p.x, Y[a] - p.y) ? b : a))
  state.mark = [Math.floor(k / m), k % m]
}

const readout = computed(() => {
  if (!ready.value) return []
  const d = data.value
  const I = info.value
  const rows = [
    { label: 'shown as', value: mode.value === 'map' ? 'contour map' : 'surface', tone: 'accent' },
    { label: 'heights', value: `${fmt(d.rows)} × ${fmt(d.cols)}`, note: `one every ${fmt(d.spacing)} m` },
    { label: 'lowest', value: fmt(I.lo), unit: 'm' },
    { label: 'highest', value: fmt(I.hi), unit: 'm' },
  ]
  if (mode.value === 'map') {
    const levels = d.contours.map((c) => c.level)
    const heavy = levels.filter((l) => l % HEAVY === 0)
    rows.push({ label: 'a line every', value: fmt(d.spacing), unit: 'm', note: props.question ? `heavier at ${fmt(I.line)} m` : `heavier at ${heavy.map((l) => fmt(l)).join(' and ')} m` })
    rows.push({ label: 'lines', value: `${fmt(levels[0])} to ${fmt(levels[levels.length - 1])}`, unit: 'm' })
    if (props.question) {
      const m = mark.value
      if (m) {
        rows.push({ label: 'the mark', value: m.where, tone: m.where === 'outside' ? 'warn' : 'ok', note: `the ${fmt(I.line)} m line` })
        rows.push({ label: 'its height', value: fmt(m.height), unit: 'm' })
        rows.push({ label: `to the ${fmt(I.hi)} m cell`, value: fmt(m.far, { digits: 0 }), unit: 'm' })
      } else rows.push({ label: 'the mark', value: 'none', tone: 'dim' })
    }
  } else {
    rows.push({ label: 'height drawn', value: `${fmt(props.exaggeration)} times`, note: 'its true scale' })
    if (props.question) rows.push(mark.value ? { label: 'the mark', value: 'placed', tone: 'accent' } : { label: 'the mark', value: 'none yet', tone: 'dim' })
  }
  return rows
})
const label = computed(() => (mode.value === 'map' ? 'Maunga Whau as a contour map, a line every 10 metres' : 'Maunga Whau as a shaded surface'))
</script>

<template>
  <DemoFrame class="tsf7" :ready="ready" :instruction="question && instruction === TURN ? (mode === 'map' ? ASK_MAP : ASK) : instruction">
    <template #plot>
      <DemoScene3D ref="scene" v-model:view="state.view" :spec="spec" :data="sceneData" :overlay="overlay" :label="label" @tap="onTap" />
    </template>
    <template #controls>
      <DemoButtons label="shown as" :buttons="[{ id: 'surface', label: 'surface' }, { id: 'map', label: 'map' }]" :active="mode" @press="press" />
      <DemoButtons :buttons="[{ id: 'turn', label: spinning ? 'stop' : 'turn', disabled: mode === 'map' }]" :active="spinning ? 'turn' : null" reset @press="press" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>
