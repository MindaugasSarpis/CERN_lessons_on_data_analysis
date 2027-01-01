<!--
  EmptyStretches — how often a window with no D⁰ looks like a beginning
  signal: the file cut into 305 stretches of 300 rows, the z of the window
  1899–1909 MeV/c² (sidebands 1894–1899 and 1909–1914) read every 10 rows
  from row 30 to row 300 of each stretch, 28 looks. Here z is
  (n − S) ÷ √(n + S), its ± from window and sidebands together: the deck's z,
  with its ± from the sidebands alone, is too large at the first looks of a
  stretch, where the sidebands hold about 2 rows (figures/src/data2027/
  p11_moment.py; with it, 29 and 4 below would be the counts).

    ---
    class: demo
    clicks: 3
    ---
    <EmptyStretches src="p11_moment" class="fig-fill" />

  Click 0: stretch 1 (rows 1–300). Click 1: stretch 92 (rows 27 301–27 600),
  the first of the file whose z reaches 3 and falls back: 3.5 at row 70, 1.1
  at row 300. Click 2: all 305, those that reach 2 at some look in --warn.
  Click 3: the same 305 stretches read in the D⁰ window (1841–1889 MeV/c²)
  added in the accent, the readout keeping only its z ≥ 2 group (the axis then reads "z": both windows are drawn). The
  state is Slidev's click; the buttons move it. The lines z = 2 and z = 3
  are named at the right of the frame, clear of the 305 traces; the numbers
  stand at the top of the column and the buttons at its foot, as in
  SignalGrows.

  The z axis runs from −4 to 4 (the empty window's traces lie between
  −3.4 and 3.5), to 8 at click 3 (the D⁰ window's reach 6.9).

  Numbers (figures/src/data2027/p11_moment.py, `check.stretches`,
  `check.one_look_expected`, `check.toys`):
    no D⁰: z ≥ 2 at some look 34 of 305, at row 300 6; one look expects 6.9
      (Gaussian). z ≥ 3 at some look 3, at row 300 0; one look expects 0.4.
      2000 files of random rows with no signal: 34.3 and 6.8, 2.1 and 0.37.
    D⁰ window: z ≥ 3 at row 300 251 of 305
-->
<script setup>
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  instruction: { type: String, default: 'Press → for the next stretch.' },
})

const data = useData(() => props.src)
const ready = computed(() => !!data.value?.stretches)
const { $clicks, $nav, $page, $renderContext } = useSlideContext()
const LAST = 3
const PICK = 92          // the first stretch whose z reaches 3 and ends below 2
const step = computed(() => Math.max(0, Math.min(LAST, $clicks?.value ?? 0)))

const S = computed(() => data.value.stretches)
const looks = computed(() => S.value.looks)
const finite = (t) => t.filter((v) => v != null)
const maxOf = (t) => Math.max(...finite(t))
const reached = (set, cut) => set.filter((t) => maxOf(t) >= cut).length
const ended = (set, cut) => set.filter((t) => t[t.length - 1] != null && t[t.length - 1] >= cut).length

// one stretch drawn as its rows arrive (clicks 0 and 1)
const shownLooks = ref(28)
let raf = 0
function stop() { if (raf) cancelAnimationFrame(raf); raf = 0 }
const live = () => {
  const ctx = $renderContext?.value
  const reduced = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  return (ctx === 'slide' || ctx === 'presenter') && !reduced
}
watch([step, ready], ([s, ok], [old]) => {
  if (!ok) return
  stop()
  const n = looks.value.length
  if (s !== 1 || old !== 0 || !live()) { shownLooks.value = n; return }
  const t0 = performance.now()
  const tick = (t) => {
    const u = Math.min(1, (t - t0) / 2200)
    shownLooks.value = Math.max(1, Math.ceil(u * n))
    raf = u < 1 ? requestAnimationFrame(tick) : 0
  }
  shownLooks.value = 1
  raf = requestAnimationFrame(tick)
}, { immediate: true })
onBeforeUnmount(stop)

const one = computed(() => (step.value === 0 ? 1 : PICK))
const oneTrace = computed(() => S.value.empty[one.value - 1])

const box = usePlotBox()
const ax = useAxis(() => ({
  x: { min: 0, max: 300, step: 50, minor: 5, label: 'rows read in the stretch' },
  y: { min: -4, max: step.value === 3 ? 8 : 4, step: 2, minor: 2, label: step.value === 3 ? '*z*' : '*z*, window with no D^0' },
  margin: { l: 66, b: 44, r: 50 },
}), box)
function pathOf(t, upto = t.length) {
  const A = ax.value
  let d = ''
  let pen = false
  for (let i = 0; i < upto; i++) {
    const z = t[i]
    if (z == null) { pen = false; continue }
    d += `${pen ? 'L' : 'M'}${A.x(looks.value[i]).toFixed(1)},${A.y(z).toFixed(1)}`
    pen = true
  }
  return d
}
const many = computed(() => {
  if (step.value < 2) return { quiet: [], loud: [], d0: [] }
  const quiet = []
  const loud = []
  for (const t of S.value.empty) (maxOf(t) >= 2 ? loud : quiet).push(pathOf(t))
  return { quiet, loud, d0: step.value === 3 ? S.value.d0.map((t) => pathOf(t)) : [] }
})
const single = computed(() => (step.value < 2 ? pathOf(oneTrace.value, shownLooks.value) : ''))
const singleHead = computed(() => {
  if (step.value >= 2) return null
  const t = oneTrace.value
  for (let i = Math.min(shownLooks.value, t.length) - 1; i >= 0; i--) if (t[i] != null) return { x: ax.value.x(looks.value[i]), y: ax.value.y(t[i]) }
  return null
})
const refLines = computed(() => [2, 3].map((z) => ({ z, y: ax.value.y(z) })))

// ---- the numbers -------------------------------------------------------------------------------
const N = computed(() => S.value.empty.length)
const of = (k) => `${fmt(k)} of ${fmt(N.value)}`
const lines = computed(() => {
  if (step.value < 2) {
    const t = oneTrace.value
    const k = one.value
    const m = maxOf(t)
    return [
      { head: `stretch ${k}: rows ${fmt((k - 1) * 300 + 1)}–${fmt(k * 300)}` },
      { label: 'highest *z*', value: `${fmt(m, { digits: 1 })} at row ${fmt(looks.value[t.indexOf(m)])}` },
      { label: '*z* at row 300', value: fmt(t[t.length - 1], { digits: 1 }), big: true },
    ]
  }
  const E = S.value.empty
  const X = data.value.check.one_look_expected
  const ex = (v) => `${fmt(v, { digits: 1 })} of ${fmt(N.value)}`
  const out = [
    { head: `${fmt(N.value)} stretches, no D^0` },
    { label: '*z* ≥ 2 at some look', value: of(reached(E, 2)), tone: 'warn', big: true },
    { label: '*z* ≥ 2 at row 300', value: of(ended(E, 2)) },
    { label: 'one look, expected', value: ex(X.z2), dim: true },
  ]
  // click 3 keeps the z ≥ 2 group only, so the D⁰ window's line has room
  if (step.value === 2) out.push(
    { label: '*z* ≥ 3 at some look', value: of(reached(E, 3)), gap: true },
    { label: '*z* ≥ 3 at row 300', value: of(ended(E, 3)) },
    { label: 'one look, expected', value: ex(X.z3), dim: true },
  )
  if (step.value === 3) {
    const D = S.value.d0
    out.push({ head: 'the same stretches, D^0 window', accent: true })
    out.push({ label: '*z* ≥ 3 at row 300', value: of(ended(D, 3)), tone: 'accent', big: true })
  }
  return out
})

const go = (k) => $nav?.value?.go($page.value, Math.max(0, Math.min(LAST, k)))
function press(id) {
  if (id === 'next') go(step.value + 1)
  else if (id === 'all') go(2)
  else if (id === 'd0') go(3)
}
const label = computed(() => (ready.value ? `z of the window with no D0 read every 10 rows, ${step.value < 2 ? `stretch ${one.value}` : 'all 305 stretches'}` : ''))
</script>

<template>
  <DemoFrame class="est" :ready="ready" side="17rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label" plain>
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <line v-for="r in refLines" :key="r.z" class="dm-ref" :x1="ax.box.l" :x2="ax.box.r" :y1="r.y" :y2="r.y" />
            <line class="dm-ref-solid" :x1="ax.box.l" :x2="ax.box.r" :y1="ax.y(0)" :y2="ax.y(0)" />
            <path v-for="(d, i) in many.quiet" :key="'q' + i" class="est-quiet" :d="d" />
            <path v-for="(d, i) in many.d0" :key="'d' + i" class="est-d0" :d="d" />
            <path v-for="(d, i) in many.loud" :key="'l' + i" class="est-loud" :d="d" />
            <path v-if="single" class="dm-line" :d="single" />
          </g>
          <circle v-if="singleHead" class="dm-dot" :cx="singleHead.x" :cy="singleHead.y" r="5" />
          <text v-for="r in refLines" :key="'t' + r.z" class="dm-text-dim" :x="ax.box.r + 9" :y="r.y + 4.5">z = {{ r.z }}</text>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="[{ id: 'next', label: 'next', disabled: step >= LAST }, { id: 'all', label: 'all 305' }, { id: 'd0', label: 'D^0 window' }]" :active="step === 2 ? 'all' : step === 3 ? 'd0' : null" reset @press="press" @reset="go(0)" />
    </template>
    <template #readout>
      <div class="est-readout">
        <template v-for="(l, i) in lines" :key="i">
          <div v-if="l.head" class="est-head" :class="{ 'est-head-accent': l.accent }"><DemoSym :text="l.head" /></div>
          <div v-else class="est-line" :class="{ 'est-big': l.big, 'est-gap': l.gap }">
            <span class="est-label"><DemoSym :text="l.label" /></span>
            <span class="est-value" :class="[l.tone ? `demo-tone-${l.tone}` : null, { 'est-dim': l.dim }]">{{ l.value }}</span>
          </div>
        </template>
      </div>
    </template>
  </DemoFrame>
</template>

<style scoped>
.est-quiet { fill: none; stroke: var(--dim); stroke-width: 1; opacity: 0.32; }
.est-loud { fill: none; stroke: var(--warn); stroke-width: 1.4; opacity: 0.85; }
.est-d0 { fill: none; stroke: var(--demo-c1); stroke-width: 1; opacity: 0.3; }
/* The column: the numbers first; the buttons at its foot. */
.est :deep(.demo-side) { justify-content: space-between; }
.est :deep(.demo-readouts) { order: 1; flex: 0 1 auto; }
.est :deep(.demo-controls) { order: 2; }
.est-readout { display: flex; flex-direction: column; gap: 0.35rem; }
.est-head { color: var(--fg-2); font-size: 0.95rem; white-space: nowrap; }
.est-head + .est-line ~ .est-head { margin-top: 0.5rem; padding-top: 0.55rem; border-top: 1px solid var(--hair); }
.est-head-accent { color: var(--demo-c1); }
.est-line { display: flex; justify-content: space-between; align-items: baseline; gap: 0.6rem; }
.est-label { color: var(--dim); font-size: 0.95rem; white-space: nowrap; }
.est-label :deep(.dm-i) { color: var(--fg); }
.est-value { font-size: 1.2rem; color: var(--fg); white-space: nowrap; font-variant-numeric: tabular-nums; }
.est-big .est-value { font-size: 1.7rem; }
.est-gap { margin-top: 0.5rem; }
.est-value.est-dim { color: var(--dim); }
</style>
