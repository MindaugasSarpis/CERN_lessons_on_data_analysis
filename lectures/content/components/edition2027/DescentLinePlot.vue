<!--
  DescentLinePlot — the yearly means with the line a·x + b of one step of
  gradient descent: the left panel of LineDescent (2027), and the panel
  DescentValley (2027) draws beside its surface with `line`. One plot, no
  controls and no state of its own: the demo that holds it gives the walk
  and the step shown.

    <DescentLinePlot :sel="sel" :x0="2015" :rows="rows" :n="state.n" :fit="fit" />

  Props
    sel       the years used: { x, y }, x = year − x0 (fits.js, yearsFrom)
    x0        the year where x = 0
    rows      the walk: [a (°C per year), b, S] of every step, from step 0
    n         the step shown
    fit       the least-squares line { a, b } (fits.js, lineFit)
    best      true: the best line drawn dashed
    bars      true: ± sigma on each point
    sigma     the half-length of a bar
    warn      true: the line of the step shown in --warn (the walk flies off)
    ring      the index of a point to ring (one year per step), or −1
    xEvery    a year label every so many years (2; 4 in a narrow panel)
    tag       a text at the top left of the plot ("step 3"), or none
    bestLabel a text at the bottom right, in the dashed line's colour, that says
              what the dashed line is ("dashed: lowest *S*", the kit's symbol
              markup), or none
    label     what a screen reader gets

  It draws the line of the step shown (thick), the lines of steps 0 to 9 and
  of 20, 50, 100, 200, 500, 1000, 2000 before it (thin) and the best line
  dashed, under the points. The vertical axis runs over the whole degrees
  around the points (6 to 10 °C for 2015–2024).

  Numbers checked: the lines are those of the demo that holds it (the headers
  of LineDescent2027.vue and DescentValley2027.vue).
-->
<script setup>
import { computed } from 'vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { TICK, useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'

const props = defineProps({
  sel: { type: Object, required: true },
  x0: { type: Number, default: 2015 },
  rows: { type: Array, required: true },
  n: { type: Number, default: 0 },
  fit: { type: Object, required: true },
  best: { type: Boolean, default: true },
  bars: { type: Boolean, default: false },
  sigma: { type: Number, default: 0 },
  warn: { type: Boolean, default: false },
  ring: { type: Number, default: -1 },
  xEvery: { type: Number, default: 2 },
  tag: { type: String, default: '' },
  bestLabel: { type: String, default: '' },
  label: { type: String, default: '' },
})

const TRAIL = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 20, 50, 100, 200, 500, 1000, 2000]
const box = usePlotBox()
const cur = computed(() => props.rows[Math.min(props.n, props.rows.length - 1)] ?? [0, 0, 0])
const yRange = computed(() => {
  const pad = props.bars ? props.sigma : 0
  const lo = Math.min(...props.sel.y) - pad
  const hi = Math.max(...props.sel.y) + pad
  return [Math.floor(lo - 0.3), Math.ceil(hi + 0.3)]
})
const ax = useAxis(() => {
  const x = props.sel.x
  return {
    x: { min: x[0] - 0.6, max: x[x.length - 1] + 0.6, ticks: x.filter((v) => (v + props.x0) % props.xEvery === 0), minor: props.xEvery, step: props.xEvery, format: (v) => String(v + props.x0), label: 'year' },
    y: { min: yRange.value[0], max: yRange.value[1], step: 1, minor: 2, label: 'yearly mean (°C)' },
  }
}, box)
function lineOf(a, b) {
  const A = ax.value
  const x1 = props.sel.x[0] - 0.6
  const x2 = props.sel.x[props.sel.x.length - 1] + 0.6
  const lim = (v) => Math.max(-1e4, Math.min(1e4, v))
  return { x1: A.x(x1), y1: lim(A.y(a * x1 + b)), x2: A.x(x2), y2: lim(A.y(a * x2 + b)) }
}
const pts = computed(() => props.sel.x.map((x, i) => ({ x: ax.value.x(x), y: ax.value.y(props.sel.y[i]), lo: ax.value.y(props.sel.y[i] - props.sigma), hi: ax.value.y(props.sel.y[i] + props.sigma) })))
const trail = computed(() => TRAIL.filter((i) => i < props.n && i < props.rows.length).map((i) => ({ i, ...lineOf(props.rows[i][0], props.rows[i][1]) })))
const lineNow = computed(() => lineOf(cur.value[0], cur.value[1]))
const lineBest = computed(() => lineOf(props.fit.a, props.fit.b))
const ringed = computed(() => (props.ring >= 0 ? pts.value[props.ring] ?? null : null))
</script>

<template>
  <DemoPlot v-slot="{ id }" :box="box" :label="label">
    <g v-if="ax.ready" :clip-path="`url(#${id})`">
      <line v-for="t in trail" :key="t.i" class="dm-line-thin" :x1="t.x1" :y1="t.y1" :x2="t.x2" :y2="t.y2" />
      <line v-if="best" class="dlp-best" :x1="lineBest.x1" :y1="lineBest.y1" :x2="lineBest.x2" :y2="lineBest.y2" />
      <line class="dm-line" :class="{ 'dm-warn': warn }" :x1="lineNow.x1" :y1="lineNow.y1" :x2="lineNow.x2" :y2="lineNow.y2" />
      <template v-if="bars">
        <path v-for="(p, i) in pts" :key="'e' + i" class="dm-bar" :d="`M${p.x} ${p.lo}V${p.hi}M${p.x - 3.75} ${p.lo}h7.5M${p.x - 3.75} ${p.hi}h7.5`" />
      </template>
      <circle v-if="ringed" class="dlp-ring" :cx="ringed.x" :cy="ringed.y" r="9" />
      <circle v-for="(p, i) in pts" :key="'p' + i" class="dm-point" :cx="p.x" :cy="p.y" r="4.5" />
    </g>
    <text v-if="ax.ready && tag" class="dm-text-dim dm-halo" :x="ax.box.l + 10" :y="ax.box.t + 20">{{ tag }}</text>
    <text v-if="ax.ready && best && bestLabel" class="dlp-note dm-halo" :x="ax.box.r - 10" :y="ax.box.b - 12" text-anchor="end"><DemoSym svg :text="bestLabel" :size="TICK.label" /></text>
    <DemoAxes :axis="ax" :clip="id" />
  </DemoPlot>
</template>

<style scoped>
.dlp-best { stroke: var(--demo-c2); stroke-width: 1.5; stroke-dasharray: 6 4; fill: none; }
.dlp-ring { fill: none; stroke: var(--demo-c1); stroke-width: 1.8; }
.dlp-note { fill: var(--demo-c2); font-size: var(--fig-tick-label); }
</style>
