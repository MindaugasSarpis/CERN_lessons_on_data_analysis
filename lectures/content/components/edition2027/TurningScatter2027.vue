<!--
  TurningScatter (2027) — four columns of each day in one picture that turns:
  three as positions in space, the fourth as colour.

    <TurningScatter src="p07_scatter4" class="fig-fill mt-sm" />

  Props
    src          the data file: columns (names), rows (one list per day) and
                 labels (column → "name (unit)")
    x, y, z      the columns on the three axes
    colour       the column of the month, 1 to 12
    azim, elev   the opening view, degrees
    turnSeconds  seconds a turn takes while it turns by itself
    instruction, syncId

  The kit's DemoScene3D (the 3D engine of the explainers): the points in
  depth layers, far ones first, smaller and dimmer. It turns by itself until
  the first drag or button; a drag turns and tilts it. Three flat views show
  two columns each: from above x against y, from the front x against z, from
  the side y against z. "months" keeps the days of one season in colour (the
  others stay as faint grey points); the readout gives the days shown and
  the range of each column among them. The month
  colours go round the year through four of the series colours (January in
  the first, April in the third, July in the sixth, October in the second),
  as in the static figure of the same days.

  Numbers checked (data2027/p07_scatter4.json; p7.json scatter4_*)
    1236 days; maximum −19.8 to 32.0 °C; minimum −31.7 to 19.6 °C
    precipitation 0 on 655 days, at most 33.2 mm
    days with 0 mm by season: Dec–Feb 124, Mar–May 176, Jun–Aug 169, Sep–Nov 186
    days per season: Dec–Feb 291, Mar–May 329, Jun–Aug 287, Sep–Nov 329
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
  x: { type: String, default: 'tmax_degC' },
  y: { type: String, default: 'tmin_degC' },
  z: { type: String, default: 'prcp_mm' },
  colour: { type: String, default: 'month' },
  azim: { type: Number, default: -55 },
  elev: { type: Number, default: 18 },
  turnSeconds: { type: Number, default: 40 },
  instruction: { type: String, default: 'Drag to turn it. Press a view, then a season.' },
  syncId: { type: String, default: '' },
})

const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
const SEASONS = [
  { id: 'all', label: 'all', months: null },
  { id: 'djf', label: 'Dec–Feb', months: [12, 1, 2] },
  { id: 'mam', label: 'Mar–May', months: [3, 4, 5] },
  { id: 'jja', label: 'Jun–Aug', months: [6, 7, 8] },
  { id: 'son', label: 'Sep–Nov', months: [9, 10, 11] },
]
// round the year through four series colours, three months from one to the next
const ANCHORS = ['--c1', '--c3', '--c6', '--c2']
const monthColour = (m) => {                       // m: 0 for January
  const a = ANCHORS[Math.floor(m / 3)]
  const b = ANCHORS[(Math.floor(m / 3) + 1) % 4]
  const f = (m % 3) / 3
  return f === 0 ? `var(${a})` : `color-mix(in srgb, var(${a}) ${Math.round((1 - f) * 100)}%, var(${b}))`
}
const COLOURS = MONTHS.map((_, m) => monthColour(m))
const reduceMotion = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches

const data = useData(() => props.src)
const ready = computed(() => Array.isArray(data.value?.rows) && Array.isArray(data.value?.columns))
const opening = { az: props.azim, el: props.elev, spin: !reduceMotion && props.turnSeconds > 0, view: null, state: null }
const state = useDemoSync(`TurningScatter${props.syncId}`, { view: opening, season: 'all' })
const spinning = computed(() => !!state.view?.spin)

const col = (name) => data.value.columns.indexOf(name)
const nameOf = (c) => String(data.value.labels?.[c] ?? c).replace(/\s*\([^)]*\)\s*$/, '')
const unitOf = (c) => /\(([^)]*)\)\s*$/.exec(String(data.value.labels?.[c] ?? ''))?.[1] ?? ''
const season = computed(() => SEASONS.find((s) => s.id === state.season) ?? SEASONS[0])
const shown = computed(() => {
  const k = col(props.colour)
  const keep = season.value.months
  return keep ? data.value.rows.filter((r) => keep.includes(r[k])) : data.value.rows
})
const rangeOf = (rows, c) => { const k = col(c); let lo = Infinity; let hi = -Infinity; for (const r of rows) { if (r[k] < lo) lo = r[k]; if (r[k] > hi) hi = r[k] } return [lo, hi] }
const ticksOf = (lo, hi, step) => { const out = []; for (let v = Math.ceil(lo / step) * step; v <= hi + 1e-9; v += step) out.push(v + 0); return out }

// the box: every day of the file inside, whatever the season shown
const axes = computed(() => {
  const all = data.value.rows
  const ax = (c, len, round, step, floor0) => {
    const [lo, hi] = rangeOf(all, c)
    const a = floor0 && lo >= 0 ? 0 : Math.floor(lo / round) * round
    const b = Math.ceil(hi / round) * round
    return { label: data.value.labels?.[c] ?? c, lo: a, hi: b, len, ticks: ticksOf(a, b, step), decimals: 0 }
  }
  return [ax(props.x, 1.5, 5, 20, false), ax(props.y, 1.5, 5, 20, false), ax(props.z, 1.0, 5, 10, true)]
})
const columnsOf = (rows) => {
  const [kx, ky, kz, km] = [props.x, props.y, props.z, props.colour].map(col)
  return { x: rows.map((r) => r[kx]), y: rows.map((r) => r[ky]), z: rows.map((r) => r[kz]), group: rows.map((r) => r[km] - 1) }
}
// the scene: every day, faint and grey; over it (an overlay, so that a new
// season does not move the camera) the days shown, in the colour of their month
const spec = computed(() => {
  if (!ready.value) return null
  const { x, y, z } = columnsOf(data.value.rows)
  return {
    explain3d: 1,
    name: 'turning-scatter',
    label: `${data.value.rows.length} days: ${nameOf(props.x)}, ${nameOf(props.y)} and ${nameOf(props.z)} as positions, the month as colour`,
    axes: axes.value,
    // a camera this far away: in a flat view the axis seen end-on is shorter than the engine's limit and is left out
    view: { azim: props.azim, elev: props.elev, dist: 8, turn: props.turnSeconds },
    views: [
      { id: 'above', label: 'from above', azim: -90, elev: 90 },
      { id: 'front', label: 'from the front', azim: -90, elev: 0 },
      { id: 'side', label: 'from the side', azim: 0, elev: 0 },
    ],
    layers: [{ type: 'points', x, y, z, color: 'dim', radius: 1.5, opacity: 0.45 }],
  }
})
const overlay = computed(() => {
  if (!ready.value) return null
  return {
    explain3d: 1,
    name: 'turning-scatter-shown',
    label: 'the days shown, coloured by month',
    axes: axes.value,
    layers: [{ type: 'points', ...columnsOf(shown.value), colors: COLOURS, radius: 2.2, lift: 0.06 }],
  }
})

const scene = ref(null)
function setView(id) { if (id === 'turn') scene.value?.toggleSpin(); else scene.value?.toView(id) }
function reset() { state.$reset() }

const span = (rows, c) => { const [lo, hi] = rangeOf(rows, c); return `${fmt(lo, { digits: 1 })} to ${fmt(hi, { digits: 1 })}` }
const readout = computed(() => {
  if (!ready.value) return []
  const rows = shown.value
  const kz = col(props.z)
  const zero = rows.filter((r) => r[kz] === 0).length
  const of = season.value.months ? ` of ${fmt(data.value.rows.length)}` : ''
  return [
    { label: season.value.months ? `days, ${season.value.label}` : 'days', value: `${fmt(rows.length)}${of}`, tone: 'accent' },
    { label: nameOf(props.x), value: span(rows, props.x), unit: unitOf(props.x) },
    { label: nameOf(props.y), value: span(rows, props.y), unit: unitOf(props.y) },
    { label: nameOf(props.z), value: `at most ${fmt(rangeOf(rows, props.z)[1], { digits: 1 })}`, unit: unitOf(props.z) },
    { label: `days with 0 ${unitOf(props.z)}`, value: fmt(zero) },
  ]
})
const key = computed(() => MONTHS.map((name, m) => ({ name, colour: COLOURS[m], off: !!season.value.months && !season.value.months.includes(m + 1) })))
const label = computed(() => (ready.value ? `${shown.value.length} days in three dimensions, coloured by month` : ''))
</script>

<template>
  <DemoFrame class="tsc7" :ready="ready" side="17rem" :instruction="instruction">
    <template #plot>
      <DemoScene3D ref="scene" v-model:view="state.view" :spec="spec" :overlay="overlay" :label="label" />
    </template>
    <template #controls>
      <DemoButtons label="view from" :buttons="[{ id: 'above', label: 'above' }, { id: 'front', label: 'front' }, { id: 'side', label: 'side' }]" :active="state.view?.view ?? null" @press="setView" />
      <DemoButtons label="months" :buttons="SEASONS.map((s) => ({ id: s.id, label: s.label }))" :active="season.id" @press="(id) => { state.season = id }" />
      <DemoButtons :buttons="[{ id: 'turn', label: spinning ? 'stop' : 'turn' }]" :active="spinning ? 'turn' : null" reset @press="setView" @reset="reset" />
      <div class="tsc7-key" role="img" aria-label="the colour of each month">
        <span v-for="k in key" :key="k.name" class="demo-label" :class="{ off: k.off }"><i :style="{ background: k.colour }" />{{ k.name }}</span>
      </div>
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.tsc7-key { display: grid; grid-template-columns: repeat(6, auto); justify-content: space-between; gap: 0.1rem 0.3rem; }
.tsc7-key span { display: inline-flex; align-items: center; gap: 0.25rem; }
.tsc7-key span.off { opacity: 0.3; }
.tsc7-key i { display: inline-block; width: 0.6rem; height: 0.6rem; border-radius: 50%; }
</style>
