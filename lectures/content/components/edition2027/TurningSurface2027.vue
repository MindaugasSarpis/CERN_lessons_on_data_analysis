<!--
  TurningSurface (2027) — one hill, Maunga Whau (Mt Eden, Auckland), as a
  shaded surface that turns in 3D and as a contour map: the same heights.

    <TurningSurface src="p07_volcano" class="fig-fill mt-sm" />
    <TurningSurface src="p07_volcano" mode="map" />        opens as the map

  Props
    src           the data file: rows, cols, spacing (m), z (rows × cols heights,
                  z[i][j]: i south to north, j east to west), contours
                  ([{ level, lines: [{ x, y }] }], in metres on the same grid)
    mode          "surface" or "map" at the opening
    exaggeration  how many times its true scale the height is drawn (2, as
                  R's own demo of the data draws it)
    azim, elev    the opening view, degrees
    turnSeconds   seconds a turn takes while it turns by itself
    instruction, syncId

  Surface: the kit's DemoScene3D (the 3D engine of the explainers), coloured
  by height (viridis, with its key), lit from the upper left. It turns by
  itself until the first drag or button; a drag turns and tilts it.
  Map: the same surface seen from straight above, with the lines of equal
  height of the data file on it, each at its own height (heavier every
  50 m), light on the dark heights and dark on the light ones. A drag in the
  map tilts it: the lines are seen to lie on the hill.
  From above, south to north runs to the right and east to west upwards, as
  in R's own picture of the data ("Metres North", "Metres West"); the axes
  are named "north (m)" and "west (m)" (a longer name does not fit beside
  the map's upright axis; for this name the map's frame is made lower).

  Numbers checked (data2027/p07_volcano.json; p7.json volcano_*)
    87 × 61 heights on a 10 m grid: 860 m south to north, 600 m east to west
    lowest 94 m, highest 195 m
    lines of equal height every 10 m from 100 to 190 m: 10 heights
-->
<script setup>
import { computed, ref } from 'vue'
import { ramp } from 'slidev-addon-explain3d'
import DemoFrame from '../demo/DemoFrame.vue'
import DemoScene3D from '../demo/DemoScene3D.vue'
import DemoButtons from '../demo/DemoButtons.vue'
import DemoReadout from '../demo/DemoReadout.vue'
import { useData } from '../demo/useData.js'
import { useDemoSync } from '../demo/useDemoSync.js'
import { fmt } from '../demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  mode: { type: String, default: 'surface' },
  exaggeration: { type: Number, default: 2 },
  azim: { type: Number, default: -62 },
  elev: { type: Number, default: 34 },
  turnSeconds: { type: Number, default: 60 },
  instruction: { type: String, default: 'Drag to turn it. Press map: a line every 10 m.' },
  syncId: { type: String, default: '' },
})

const reduceMotion = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
const HEAVY = 50           // a heavier line at every multiple of this height, m
const X_LEN = 1.72         // the longer side of the map, in the engine's box units

const data = useData(() => props.src)
const ready = computed(() => Array.isArray(data.value?.z) && Array.isArray(data.value?.contours))

// the camera and the picture (surface or map) are one state, the engine's snapshot
const MAP_VIEW = { az: -90, el: 90, spin: false, view: 'above', state: 'map' }
const opening = props.mode === 'map' ? MAP_VIEW : { az: props.azim, el: props.elev, spin: !reduceMotion && props.turnSeconds > 0, view: null, state: 'surface' }
const state = useDemoSync(`TurningSurface${props.syncId}`, { view: opening })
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
  return { lo, hi, top, w: (d.rows - 1) * d.spacing, h: (d.cols - 1) * d.spacing }
})
const ticksOf = (lo, hi, step) => { const out = []; for (let v = Math.ceil(lo / step) * step; v <= hi + 1e-9; v += step) out.push(v + 0); return out }

const spec = computed(() => {
  if (!ready.value) return null
  const d = data.value
  const I = info.value
  const z0 = Math.floor(I.lo / 10) * 10
  const z1 = Math.ceil(I.hi / 10) * 10
  const perMetre = X_LEN / I.w
  const pal = ramp('viridis', 64)
  const light = (level) => {                      // is the surface light at this height?
    const t = Math.min(1, Math.max(0, (level - I.lo) / (I.hi - I.lo)))
    const [r, g, b] = pal[Math.round(t * 63)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b > 120
  }
  const lines = []
  for (const c of d.contours) {
    for (const l of c.lines) {
      if (l.x.length < 2) continue
      lines.push({ type: 'line', in: ['map'], x: l.x, y: l.y, z: c.level, color: light(c.level) ? 'bg' : 'fg', width: c.level % HEAVY === 0 ? 2 : 1, opacity: 0.9, lift: 0.1 })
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
    view: { azim: props.azim, elev: props.elev, dist: 6, turn: props.turnSeconds },
    views: [{ id: 'above', label: 'from above', azim: -90, elev: 90 }],
    states: [{ id: 'surface', label: 'surface' }, { id: 'map', label: 'contour map' }],
    key: { label: 'height (m)', ticks: ticksOf(I.lo, I.hi, 20), decimals: 0 },
    layers: [
      { type: 'surface', grid: { nx: d.rows, ny: d.cols }, z: 'data:H', palette: 'viridis', range: [I.lo, I.hi] },
      ...lines,
      { type: 'marker', at: [I.top[0] * d.spacing, I.top[1] * d.spacing, I.hi], label: `${fmt(I.hi)} m`, color: 'fg', radius: 3.4, lift: 0.14, dx: 9, dy: -11 },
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
    rows.push({ label: 'a line every', value: fmt(d.spacing), unit: 'm', note: `heavier at ${heavy.map((l) => fmt(l)).join(' and ')} m` })
    rows.push({ label: 'lines', value: `${fmt(levels[0])} to ${fmt(levels[levels.length - 1])}`, unit: 'm' })
  } else {
    rows.push({ label: 'height drawn', value: `${fmt(props.exaggeration)} times`, note: 'its true scale' })
  }
  return rows
})
const label = computed(() => (mode.value === 'map' ? 'Maunga Whau as a contour map, a line every 10 metres' : 'Maunga Whau as a shaded surface'))
</script>

<template>
  <DemoFrame class="tsf7" :ready="ready" :instruction="instruction">
    <template #plot>
      <DemoScene3D ref="scene" v-model:view="state.view" :class="{ 'tsf7-flat': mode === 'map' }" :spec="spec" :data="sceneData" :label="label" />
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

<style scoped>
/* From above the map is as tall as its frame, and the name of its upright axis
   has no room left of the tick labels: a lower frame draws the map a little
   smaller and frees the name. */
.tsf7-flat { aspect-ratio: 1.95; max-height: 100%; align-self: center; }
</style>
