<!--
  BumpHunt — histograms of 45 bins drawn from a background line with no peak,
  one after another, with the bin of the largest excess marked: how often
  some bin of 45 stands two or three roots above what is expected.

    <BumpHunt src="p11_bumps" class="fig-fill mt-sm" />

  Props
    src        the data file: { centres, line, seed, draws, first_draws_zmax,
               file_counts }: the line's 45 values (the expected counts), 100
               stored draws of 45 counts each, the file's own 45 counts
    instruction, syncId

  Nothing is drawn at random in the browser: the draws are those of
  figures/src/data2027/p11_11_a_signal_on_a_background.py (numpy
  default_rng(45), a Poisson count around the line in each bin), so slide,
  note and demo show the same numbers. "new data" shows the next draw; "100
  draws" runs to the last one; "the file" shows the real 45 bins against the
  same line.

  For each bin z = (count − expected) ÷ √expected; a draw's largest z is
  marked in the third series colour (the mark colour), the line in the second (the week's
  background). The expected shares are 1 − (1 − p)^45 with p the Gaussian's
  tail area beyond 2 and beyond 3 (demo/stats.js).

  Numbers checked (data2027/p11_bumps.json; p11.json bump.*, lee.*)
    the line: 1480.4 at 1821, 1347.7 at 1909
    largest z of draws 1 to 4: 1.1, 1.7, 2.1, 1.7
    100 draws: some bin above 2 in 60, above 3 in 5; expected 0.64 and 0.059
    the file: 61.9 at 1863 MeV/c²
-->
<script setup>
import { computed, onBeforeUnmount, ref } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep, pathOf } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { erfc } from 'slidev-addon-course/demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  instruction: { type: String, default: 'Draw new data and find the tallest bin.' },
  syncId: { type: String, default: '' },
})

const RUN_MS = 2500
const data = useData(() => props.src)
const ready = computed(() => !!(data.value?.line && data.value?.draws?.length))
// k: the draw shown, and how many draws have been seen so far
const state = useDemoSync(`BumpHunt${props.syncId}`, { k: 1, file: false })

const centres = computed(() => data.value.centres)
const line = computed(() => data.value.line)
const width = computed(() => centres.value[1] - centres.value[0])
const nDraws = computed(() => data.value.draws.length)
const k = computed(() => Math.min(nDraws.value, Math.max(1, state.k)))
const zOf = (counts) => counts.map((c, i) => (c - line.value[i]) / Math.sqrt(line.value[i]))
function largest(counts) {
  const z = zOf(counts)
  let top = 0
  z.forEach((v, i) => { if (v > z[top]) top = i })
  return { z: z[top], bin: top }
}
const tops = computed(() => data.value.draws.map(largest))
const counts = computed(() => (state.file ? data.value.file_counts : data.value.draws[k.value - 1]))
const top = computed(() => (state.file ? largest(counts.value) : tops.value[k.value - 1]))
const soFar = computed(() => {
  const seen = tops.value.slice(0, k.value)
  return { above2: seen.filter((t) => t.z > 2).length, above3: seen.filter((t) => t.z > 3).length }
})
// the chance that at least one of the bins is above z, each alone with the Gaussian's tail area
const someAbove = (z) => 1 - (1 - erfc(z / Math.SQRT2) / 2) ** centres.value.length

// ---- the plot -----------------------------------------------------------------------------------
const box = usePlotBox()
const ax = useAxis(() => {
  const lo = centres.value[0] - width.value / 2
  const hi = centres.value[centres.value.length - 1] + width.value / 2
  let y
  if (state.file) {
    const t = Math.max(...counts.value.map((c) => c + Math.sqrt(c)))
    const step = niceStep(t, 4)
    y = { min: 0, max: Math.ceil((t * 1.02) / step) * step, step, minor: 2 }
  } else {
    // room for five roots either side of the line, the same for every draw
    const a = Math.min(...line.value)
    const b = Math.max(...line.value)
    y = { min: Math.floor((a - 5 * Math.sqrt(a)) / 100) * 100, max: Math.ceil((b + 5 * Math.sqrt(b)) / 100) * 100, step: 100, minor: 2 }
  }
  return {
    x: { min: lo, max: hi, step: 20, minor: 2, label: '*m*(K^−π^+) (MeV/*c*^2)' },
    y: { ...y, label: `candidates per ${fmt(width.value)} MeV/*c*^2` },
    margin: { l: 62 },
  }
}, box)
const points = computed(() => centres.value.map((m, i) => {
  const c = counts.value[i]
  const r = Math.sqrt(c)
  return { i, x: ax.value.x(m), y: ax.value.y(c), lo: ax.value.y(c - r), hi: ax.value.y(c + r), top: i === top.value.bin }
}))
const linePath = computed(() => pathOf(ax.value, (m) => line.value[0] + ((line.value[line.value.length - 1] - line.value[0]) * (m - centres.value[0])) / (centres.value[centres.value.length - 1] - centres.value[0]), centres.value[0] - width.value / 2, centres.value[centres.value.length - 1] + width.value / 2, 2))
const zText = (z) => fmt(z, { digits: 1 })
const topMark = computed(() => {
  const p = points.value[top.value.bin]
  const right = p.x < ax.value.box.l + ax.value.box.w * 0.82
  return { x: p.x + (right ? 9 : -9), y: Math.max(ax.value.box.t + 12, p.hi - 6), anchor: right ? 'start' : 'end', text: `z = ${zText(top.value.z)}` }
})
const tag = computed(() => (state.file ? 'the file' : `simulated, background only: draw ${k.value} of ${nDraws.value}`))

// ---- controls -----------------------------------------------------------------------------------
const running = ref(false)
let raf = 0
let t0 = 0
let from = 1
function stop() { if (raf) cancelAnimationFrame(raf); raf = 0; running.value = false }
function frame(now) {
  const u = Math.min(1, (now - t0) / RUN_MS)
  const next = Math.round(from + (nDraws.value - from) * u)
  if (next !== state.k) state.k = next
  if (u >= 1) { stop(); return }
  raf = requestAnimationFrame(frame)
}
function act(id) {
  stop()
  if (id === 'file') { state.file = !state.file; return }
  state.file = false
  if (id === 'new') { state.k = k.value < nDraws.value ? k.value + 1 : 1; return }
  // "100 draws": from the draw shown to the last one
  if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { state.k = nDraws.value; return }
  from = k.value >= nDraws.value ? 1 : k.value
  state.k = from
  t0 = performance.now()
  running.value = true
  raf = requestAnimationFrame(frame)
}
function reset() { stop(); state.$reset() }
onBeforeUnmount(stop)

const buttons = computed(() => [
  { id: 'new', label: 'new data' },
  { id: 'run', label: `${fmt(nDraws.value)} draws` },
  { id: 'file', label: 'the file' },
])
const readout = computed(() => {
  const unit = 'MeV/*c*^2'
  const out = [
    { label: state.file ? 'the file: largest *z*' : `draw ${fmt(k.value)}: largest *z*`, value: zText(top.value.z), tone: 'accent' },
    { label: 'in the bin at', value: `${fmt(centres.value[top.value.bin])} ${unit}` },
    { label: 'draws with a bin above 2', value: `${fmt(soFar.value.above2)} of ${fmt(k.value)}` },
    { label: 'expected share', value: fmt(someAbove(2), { sig: 2 }), tone: 'dim' },
    { label: 'draws with a bin above 3', value: `${fmt(soFar.value.above3)} of ${fmt(k.value)}` },
    { label: 'expected share', value: fmt(someAbove(3), { sig: 2 }), tone: 'dim' },
    { wide: '*z* = (count − expected) ÷ √expected', tone: 'dim' },
  ]
  return out
})
const label = computed(() => (ready.value ? `${state.file ? 'the file' : `draw ${k.value}`}: 45 counts against the background line, the largest z ${zText(top.value.z)}` : ''))
</script>

<template>
  <DemoFrame class="bph" :ready="ready" side="17.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <path class="bph-line" :d="linePath" />
            <g v-for="p in points" :key="p.i" :class="p.top ? 'bph-top' : 'bph-pt'">
              <line :x1="p.x" :x2="p.x" :y1="p.lo" :y2="p.hi" />
              <circle :cx="p.x" :cy="p.y" :r="p.top ? 4 : 2.8" />
            </g>
            <text class="bph-top-text dm-halo" :x="topMark.x" :y="topMark.y" :text-anchor="topMark.anchor">{{ topMark.text }}</text>
            <text class="dm-text-dim dm-halo" :x="ax.box.l + 12" :y="ax.box.b - 12">{{ tag }}</text>
          </g>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="buttons" :active="[state.file ? 'file' : null, running ? 'run' : null].filter(Boolean)" reset @press="act" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.bph-line { fill: none; stroke: var(--demo-c2); stroke-width: 2.2; stroke-linecap: round; }
.bph-pt line { stroke: var(--fg); stroke-width: 1.2; }
.bph-pt circle { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.bph-top line { stroke: var(--demo-c3); stroke-width: 1.8; }
.bph-top circle { fill: var(--demo-c3); stroke: var(--bg); stroke-width: 1.5; }
.bph-top-text { fill: var(--demo-c3); font-size: var(--fig-tick-label); }
</style>
