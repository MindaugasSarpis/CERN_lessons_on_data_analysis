<!--
  AmdahlLaw (2027) — Amdahl's law: the speed-up of a program on a number of
  cores when a share f of its work splits and the rest, 1 − f, does not.

    <AmdahlLaw :f="0.95" :cores="12" measured-src="p13_amdahl" class="fig-fill mt-sm" />

  Props
    f            the share that splits shown first, 0 to 0.99 (whole per cent)
    cores        the number of cores shown first, 1 to 100 000
    measuredSrc  the data file (data2027/<name>.json, written by
                 figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py):
                 f (from the times on one and two processes), points
                 ({ processes, speedup_measured, speedup_curve, used_for_f })
                 and marks ({ cores, label }: the chips named on the plot).
                 `src` names the same file.
    syncId       a suffix for a second copy on one slide

  speed-up = 1 ÷ ((1 − f) + f ÷ cores); with ever more cores it stays under
  1 ÷ (1 − f). Both axes are logarithmic. Drawn: the curve of the chosen f,
  its ceiling (dashed), the curves of 50%, 90% and 99% (faint), the line
  speed-up = cores (dotted: all of the work splits), the file's marks as
  vertical lines, the chosen number of cores as a dot with its speed-up.
  "measured" sets f to the file's f and draws the timed points: the one used
  to find f hollow, the ones timed afterwards filled; the readout then lists
  each point beside the curve's value there. The curve is the law at the
  file's f as it is printed (three decimals), so every number shown is the
  number used. Moving the f slider or pressing a preset leaves "measured".

  Numbers checked (the law; data2027/p13_amdahl.json; p13.json amdahl95_*,
  amdahl99_12, amdahl50_12, law_12, law_ceiling, law_curve_*)
    f = 95%: 7.74 on 12 cores, 19.98 on 16 384, at most 20
    f = 99%: 10.81 on 12, 99.40 on 16 384, at most 100
    f = 50%: 1.85 on 12, 2.00 on 16 384, at most 2
    f = 0: 1.00 everywhere, at most 1 · cores = 1: 1.00 for every f
    measured: f = 95.7% (606 ms of 633 ms split), 8.15 on 12 cores, at most 23.3;
      points 2: 1.92 (the curve 1.92, used for f) · 4: 3.56 (3.54) · 8: 5.92 (6.15)
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  f: { type: Number, default: 0.95 },
  cores: { type: Number, default: 12 },
  measuredSrc: { type: String, default: '' },
  src: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const PC_MAX = 99                                   // at 100% the ceiling has no value to print
const N_MAX = 100000
const S_MAX = 1000
const REFS = [50, 90, 99]
const PRESETS = [50, 95, 99]
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v))
const speedUp = (f, n) => 1 / ((1 - f) + f / n)

const file = computed(() => props.measuredSrc || props.src)
const data = useData(file)
const ready = computed(() => !file.value || !!data.value)
const state = useDemoSync(`AmdahlLaw${props.syncId}`, {
  pc: clamp(Math.round(props.f * 100), 0, PC_MAX),
  cores: clamp(Math.round(props.cores) || 1, 1, N_MAX),
  measured: false,
})

const hasMeasured = computed(() => Number.isFinite(data.value?.f))
const measured = computed(() => state.measured && hasMeasured.value)
const f = computed(() => (measured.value ? data.value.f : state.pc / 100))
const s = computed(() => speedUp(f.value, state.cores))
const pcText = (v) => fmt(Number((100 * v).toPrecision(12)), { unit: '%' })
const ceilingText = computed(() => {
  const c = Number((1 / (1 - f.value)).toPrecision(12))
  if (Math.abs(c - Math.round(c)) < 1e-9) return fmt(Math.round(c))
  return fmt(c, { digits: c < 10 ? 2 : 1 })
})

// ---- the sliders ----
const pc = computed({
  get: () => (measured.value ? Math.round(100 * data.value.f) : state.pc),
  set: (v) => { state.pc = clamp(Math.round(v), 0, PC_MAX); state.measured = false },
})
// The cores slider runs over 100 · log10(cores): whole numbers up to 100, two significant digits above.
const K_MAX = Math.round(100 * Math.log10(N_MAX))
function coresOf(k) {
  const x = 10 ** (k / 100)
  if (x < 100) return clamp(Math.round(x), 1, N_MAX)
  const unit = 10 ** (Math.floor(Math.log10(x) + 1e-9) - 1)
  return clamp(Math.round(x / unit) * unit, 1, N_MAX)
}
const coreSlider = computed({
  get: () => Math.round(100 * Math.log10(state.cores)),
  set: (k) => { state.cores = coresOf(k) },
})

// ---- the plot ----
const box = usePlotBox()
const ax = useAxis(() => ({
  x: { min: 1, max: N_MAX, log: true, label: 'cores', format: (v) => fmt(v) },
  y: { min: 1, max: S_MAX, log: true, label: 'speed-up', format: (v) => fmt(v) },
  margin: { r: 30, t: 10 },
}), box)
function curveOf(share) {
  const A = ax.value
  let d = ''
  for (let i = 0; i <= 200; i++) {
    const n = 10 ** ((5 * i) / 200)
    d += `${i ? 'L' : 'M'}${A.x(n).toFixed(1)} ${A.y(speedUp(share, n)).toFixed(1)}`
  }
  return d
}
const curve = computed(() => curveOf(f.value))
const ceiling = computed(() => {
  const A = ax.value
  const c = 1 / (1 - f.value)
  const y = A.y(Math.min(c, S_MAX))
  return { y, show: c < S_MAX, text: `at most ${ceilingText.value}` }
})
const refs = computed(() => REFS
  .filter((q) => measured.value || q !== state.pc)
  .map((q) => {
    const y = ax.value.y(speedUp(q / 100, N_MAX))
    return { q, d: curveOf(q / 100), y, text: `${q}%`, show: Math.abs(y - ceiling.value.y) > 20 }
  }))
// speed-up = cores, and its words along it
const all = computed(() => {
  const A = ax.value
  const at = 200
  const deg = (-Math.atan2(A.y(1) - A.y(10), A.x(10) - A.x(1)) * 180) / Math.PI
  return { x1: A.x(1), y1: A.y(1), x2: A.x(S_MAX), y2: A.y(S_MAX), tx: A.x(at), ty: A.y(at), deg }
})
const marks = computed(() => (data.value?.marks ?? []).map((m, i) => ({
  x: ax.value.x(m.cores),
  text: `${fmt(m.cores)}, ${m.label}`,
  anchor: i === 0 ? 'start' : 'end',
  dx: i === 0 ? 6 : -6,
})))
const dot = computed(() => {
  const A = ax.value
  const x = A.x(state.cores)
  const y = A.y(s.value)
  const left = x > A.box.r - 60
  return { x, y, text: fmt(s.value, { digits: 2 }), tx: x + (left ? -9 : 9), ty: y + 18 > A.box.b - 4 ? y - 9 : y + 18, anchor: left ? 'end' : 'start' }
})
const points = computed(() => (measured.value ? data.value.points ?? [] : []).map((p) => ({
  ...p,
  x: ax.value.x(p.processes),
  y: ax.value.y(p.speedup_measured),
  curve: fmt(speedUp(data.value.f, p.processes), { digits: 2 }),
})))

// ---- controls and readout ----
const fButtons = computed(() => [
  ...PRESETS.map((q) => ({ id: `f${q}`, label: `${q}%` })),
  ...(hasMeasured.value ? [{ id: 'measured', label: 'measured' }] : []),
])
const fActive = computed(() => (measured.value ? 'measured' : PRESETS.includes(state.pc) ? `f${state.pc}` : null))
const nButtons = computed(() => (data.value?.marks ?? []).map((m) => ({ id: `n${m.cores}`, label: fmt(m.cores) })))
const nActive = computed(() => `n${state.cores}`)
function press(id) {
  if (id === 'measured') state.measured = !state.measured
  else if (id.startsWith('f')) { state.pc = Number(id.slice(1)); state.measured = false }
  else state.cores = clamp(Number(id.slice(1)), 1, N_MAX)
}
const readout = computed(() => [
  { label: 'speed-up', value: fmt(s.value, { digits: 2 }), tone: 'accent' },
  { label: 'at most 1 ÷ (1 − *f*)', value: ceilingText.value },
])
const label = computed(() => `Speed-up against the number of cores, both axes logarithmic: f = ${pcText(f.value)}, ${fmt(state.cores)} cores, speed-up ${fmt(s.value, { digits: 2 })}`)
</script>

<template>
  <DemoFrame class="aml7" :ready="ready" instruction="Set f and the cores; then press “measured”.">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <line v-for="m in marks" :key="m.text" class="dm-ref-solid" :x1="m.x" :x2="m.x" :y1="ax.box.t" :y2="ax.box.b" />
            <line class="aml7-all" :x1="all.x1" :y1="all.y1" :x2="all.x2" :y2="all.y2" />
            <path v-for="r in refs" :key="r.q" class="dm-line-thin" :d="r.d" />
            <line v-if="ceiling.show" class="dm-ref" :x1="ax.box.l" :x2="ax.box.r" :y1="ceiling.y" :y2="ceiling.y" />
            <path class="dm-line" :d="curve" />
          </g>
          <text class="dm-text-dim dm-halo" :transform="`translate(${all.tx} ${all.ty}) rotate(${all.deg})`" text-anchor="middle" dy="-7">all of the work splits</text>
          <template v-for="r in refs" :key="`t${r.q}`">
            <text v-if="r.show" class="dm-text-dim dm-halo" :x="ax.box.r - 6" :y="r.y - 6" text-anchor="end">{{ r.text }}</text>
          </template>
          <text v-for="m in marks" :key="`l${m.text}`" class="dm-text-dim dm-halo" :x="m.x + m.dx" :y="ax.box.t + 18" :text-anchor="m.anchor">{{ m.text }}</text>
          <text v-if="ceiling.show" class="dm-text-accent dm-halo" :x="ax.box.r - 6" :y="ceiling.y - 6" text-anchor="end">{{ ceiling.text }}</text>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
        <template v-if="ax.ready">
          <circle v-for="p in points" :key="p.processes" :class="p.used_for_f ? 'dm-point-hollow' : 'dm-point'" :cx="p.x" :cy="p.y" r="4.5" />
          <circle class="dm-dot" :cx="dot.x" :cy="dot.y" r="5.5" />
          <text class="dm-text-accent dm-halo" :x="dot.tx" :y="dot.ty" :text-anchor="dot.anchor">{{ dot.text }}</text>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoSlider v-model="pc" label="share that splits, *f*" :min="0" :max="PC_MAX" :step="1" :text="pcText(f)" />
      <DemoButtons :buttons="fButtons" :active="fActive" @press="press" />
      <DemoSlider v-model="coreSlider" label="cores" :min="0" :max="K_MAX" :step="1" :text="fmt(state.cores)" />
      <DemoButtons :buttons="nButtons" :active="nActive" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout">
        <table v-if="points.length" class="demo-table aml7-table">
          <thead>
            <tr><th>processes</th><th>timed</th><th>the curve</th></tr>
          </thead>
          <tbody>
            <tr v-for="p in points" :key="p.processes">
              <td>{{ p.processes }}<template v-if="p.used_for_f">, gave <DemoSym text="*f*" /></template></td>
              <td>{{ fmt(p.speedup_measured, { digits: 2 }) }}</td>
              <td>{{ p.curve }}</td>
            </tr>
          </tbody>
        </table>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with aml7-. */
.aml7-all { stroke: var(--dim); stroke-width: 1.2; stroke-dasharray: 1.5 4; stroke-linecap: round; }
.aml7 .aml7-table { margin-top: 0.5rem; }
</style>
