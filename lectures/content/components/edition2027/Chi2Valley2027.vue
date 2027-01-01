<!--
  Chi2Valley (2027) — χ²(a, b) of a straight line through the ten yearly
  means, as a surface over the slope a and the constant term b that turns in
  3D: one lowest point, the best line, and every step away from it uphill.

    <Chi2Valley src="p10_yearly_means" class="fig-fill mt-sm" />

  Props
    src       the data file: { years, means }; from (2015), x0 (2015)
    sigmaI    σ_i in °C. Unset: the scatter of the ten years about their line
    aSpan, bSpan   how far the box reaches from the best line: ± 0.085 °C per
              year and ± 0.45 °C
    rise      the top of the box above χ²_min (2.5)
    stepA, stepB   the two marked steps away from the best line (0.02 °C per
              year, 0.2 °C)
    syncId    a suffix for a second copy on one slide

  Views: along the valley, across it, from above; a drag turns it; "turn"
  starts and stops the slow turn. The readout prints the best line, χ²_min,
  χ² at the two marked steps and σ_i.

  Numbers checked (data2027/p10_yearly_means.json, 2015–2024, x = year − 2015,
  σ_i = 0.72362; brief P10, 1.3): best line a = 0.105 °C per year, b = 7.56 °C,
  χ²_min = 8.00; a + 0.02: χ² = 8.22 (0.02² × Σx² ÷ σ_i² = 0.0004 × 285 ÷ 0.5236);
  b + 0.2: χ² = 8.76 (0.2² × 10 ÷ 0.5236).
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
import { lineFit, lineS, yearsFrom } from 'slidev-addon-course/demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  from: { type: Number, default: 2015 },
  x0: { type: Number, default: 2015 },
  sigmaI: { type: Number, default: null },
  aSpan: { type: Number, default: 0.085 },
  bSpan: { type: Number, default: 0.45 },
  rise: { type: Number, default: 2.5 },
  stepA: { type: Number, default: 0.02 },
  stepB: { type: Number, default: 0.2 },
  syncId: { type: String, default: '' },
})

const GRID = 97
const data = useData(() => props.src)
const sel = computed(() => yearsFrom(data.value, props.from, props.x0))
const ready = computed(() => !!sel.value)
const fit = computed(() => (sel.value ? lineFit(sel.value.x, sel.value.y) : null))
const sigma = computed(() => props.sigmaI ?? fit.value?.sigmaI ?? 1)
const chi = (a, b) => lineS(sel.value.x, sel.value.y, a, b) / sigma.value ** 2
const round = (v, d) => Number(v.toFixed(d))
const state = useDemoSync(`Chi2Valley${props.syncId}`, { view: null })

const marks = computed(() => {
  if (!fit.value) return null
  const { a, b } = fit.value
  return { min: chi(a, b), a: chi(a + props.stepA, b), b: chi(a, b + props.stepB) }
})
const box = computed(() => {
  const f = fit.value
  const a0 = round(f.a - props.aSpan, 3)
  const b0 = round(f.b - props.bSpan, 2)
  return { a: [a0, round(a0 + 2 * props.aSpan, 3)], b: [b0, round(b0 + 2 * props.bSpan, 2)], z: [Math.floor(marks.value.min * 2 - 0.5) / 2, Math.ceil((marks.value.min + props.rise) * 2) / 2] }
})
const ticksOf = (lo, hi, step) => { const out = []; for (let i = Math.ceil(lo / step - 1e-9); i * step <= hi + 1e-9; i++) out.push(round(i * step, 6)); return out }
const heights = computed(() => {
  if (!fit.value) return null
  const { a, b } = box.value
  const z = []
  for (let j = 0; j < GRID; j++) {
    const bb = b[0] + ((b[1] - b[0]) * j) / (GRID - 1)
    for (let i = 0; i < GRID; i++) z.push(round(chi(a[0] + ((a[1] - a[0]) * i) / (GRID - 1), bb), 4))
  }
  return z
})
const spec = computed(() => {
  if (!fit.value) return null
  const f = fit.value
  const { a, b, z } = box.value
  const m = marks.value
  const two = (v) => fmt(v, { digits: 2 })
  return {
    explain3d: 1,
    name: 'chi2-valley',
    label: 'chi-square of a straight line through the ten yearly means, as a surface over the slope and the constant term: one lowest point',
    axes: [
      { label: 'a (°C per year)', lo: a[0], hi: a[1], len: 1.7, ticks: ticksOf(a[0], a[1], 0.05), decimals: 2 },
      { label: 'b (°C)', lo: b[0], hi: b[1], len: 1.25, ticks: ticksOf(b[0], b[1], 0.25), decimals: 2 },
      { label: 'χ²', lo: z[0], hi: z[1], len: 0.9, ticks: ticksOf(z[0], z[1], 1), decimals: 0 },
    ],
    view: { azim: 65, elev: 22, dist: 5, turn: 60 },
    views: [
      { id: 'along', label: 'along the valley', azim: 147.5, elev: 10 },
      { id: 'across', label: 'across it', azim: 57.5, elev: 10 },
      { id: 'above', label: 'from above', azim: -90, elev: 90 },
    ],
    key: { label: 'χ²', ticks: ticksOf(Math.ceil(m.min * 2) / 2, z[1], 1), decimals: 1 },
    layers: [
      { type: 'surface', grid: { nx: GRID, ny: GRID }, z: 'data:chi2', palette: 'viridis', range: [round(m.min, 2), z[1]] },
      { type: 'marker', at: [round(f.a, 4), round(f.b, 4), round(m.min, 4)], label: `best line: ${two(m.min)}`, color: 'c2', lift: 0.1, dx: 10, dy: 17 },
      { type: 'marker', at: [round(f.a + props.stepA, 4), round(f.b, 4), round(m.a, 4)], label: `a + ${fmt(props.stepA)}: ${two(m.a)}`, color: 'c1', lift: 0.1, dx: 10, dy: -13 },
      { type: 'marker', at: [round(f.a, 4), round(f.b + props.stepB, 4), round(m.b, 4)], label: `b + ${fmt(props.stepB)}: ${two(m.b)}`, color: 'c1', lift: 0.1, anchor: 'end', dx: -10, dy: 13 },
    ],
  }
})
const sceneData = computed(() => ({ chi2: heights.value }))

const scene = ref(null)
const viewButtons = computed(() => {
  const ui = scene.value?.ui
  return [
    { id: 'along', label: 'along' }, { id: 'across', label: 'across' }, { id: 'above', label: 'above' },
    ...(ui?.canTurn ? [{ id: 'turn', label: ui.spinning ? 'stop' : 'turn' }] : []),
  ]
})
function setView(id) { if (id === 'turn') scene.value?.toggleSpin(); else scene.value?.toView(id) }
const readout = computed(() => {
  if (!fit.value) return []
  const f = fit.value
  const m = marks.value
  return [
    { label: 'best slope *a*~ (°C per year)', value: fmt(f.a, { digits: 3, sign: true }), tone: 'accent' },
    { label: 'best constant term *b*~ (°C)', value: fmt(f.b, { digits: 2 }), tone: 'accent' },
    { label: '*χ*²_{min}', value: fmt(m.min, { digits: 2 }) },
    { label: `*χ*² at *a* + ${fmt(props.stepA)}`, value: fmt(m.a, { digits: 2 }) },
    { label: `*χ*² at *b* + ${fmt(props.stepB)}`, value: fmt(m.b, { digits: 2 }) },
    { wide: `*σ*_i = ${fmt(sigma.value, { digits: 3 })} °C`, tone: 'dim' },
  ]
})
</script>

<template>
  <DemoFrame class="c2v" :ready="ready" side="21.5rem" instruction="Drag the surface to turn it. Press a view.">
    <template #plot>
      <DemoScene3D ref="scene" v-model:view="state.view" :spec="spec" :data="sceneData" label="chi-square over the slope and the constant term: one lowest point, the best line" />
    </template>
    <template #controls>
      <DemoButtons label="view" :buttons="viewButtons" :active="scene?.ui.spinning ? 'turn' : scene?.ui.view" reset @press="setView" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>
