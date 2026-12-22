<!--
  SortedShare — a percentile read off a sorted list: the values in order
  along the horizontal axis, a dot a chosen share of the way along, and the
  value there. A switch puts the file's marks for "unknown" back into the
  list, so the mean and the median can be seen to move.

    <SortedShare src="p6_sorted_elev" class="fig-fill mt-sm" />

  Props
    src     the data file: values (how many real values), marks (how many
            marks), mark (the mark's value), points [[place, value]] (the
            sorted real values, thinned), percent_real and percent_all
            [{ share, value, places }] for the shares 1 to 99% (without the
            marks, and with them), mean_real, mean_all, below_mean_real and
            below_mean_all { values, percent }, y_range [low, high]
    share   the share shown first, in % (50)
    marks   the marks in the list at the opening (false)
    unit    the unit of the values ("m")
    syncId  a suffix for a second copy on one slide

  The value at a share is the data script's, by the course's rule (share × N
  places along; a whole number: halfway between that value and the next;
  otherwise the next value up), never read off the thinned curve. The rule
  has no value at 0 and at 100%, so the slider runs from 1 to 99%.

  Draws, in the figures' type: the values against their place in the sorted
  list (--fg), the same axes in both states; with the marks, the first places
  flat at the mark's value in --warn and the rest moved right; a C1 dot at
  the share with its guides and its label; the mean as a dashed line in --dim.

  Numbers checked (data2027/p6_sorted_elev.json; p6.json elev_share_real,
  elev_share_all, elev_mean_all_real, elev_below_mean_real)
    without the marks, 128 304 values: 1% 0.6 m (the 1284th); 10% 20.0 m;
      25% 106.4 m (0.25 × 128 304 = 32 076 places: halfway between the 32 076th
      and 32 077th); 50% 269.4 m (64 152nd and 64 153rd), the median; 70%
      485.9 m; 71% 503.2 m; 75% 607.0 m (96 228 places); 90% 1461.0 m
      (115 473.6 places: the 115 474th); 99% 2560.3 m; mean 496.2 m, above
      70.5% of the values
    with the 4737 marks, 133 041 values: 1% and 3% −999.9 m; 4% 0.0 m (the
      5322nd); 25% 87.2 m; 50% 258.2 m (the 66 521st); 75% 580.0 m; 90%
      1432.0 m; 99% 2548.1 m; mean 443.0 m
-->
<script setup>
import { computed, watch } from 'vue'
import DemoFrame from './demo/DemoFrame.vue'
import DemoPlot from './demo/DemoPlot.vue'
import DemoAxes from './demo/DemoAxes.vue'
import DemoSlider from './demo/DemoSlider.vue'
import DemoButtons from './demo/DemoButtons.vue'
import DemoReadout from './demo/DemoReadout.vue'
import { useData } from './demo/useData.js'
import { useDemoSync } from './demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep } from './demo/useAxis.js'
import { fmt } from './demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  share: { type: Number, default: 50 },
  marks: { type: Boolean, default: false },
  unit: { type: String, default: 'm' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const state = useDemoSync(`SortedShare${props.syncId}`, { share: props.share, marks: props.marks })
const ready = computed(() => !!data.value)

const total = computed(() => data.value.values + data.value.marks)
const count = computed(() => (state.marks ? total.value : data.value.values))
const table = computed(() => (state.marks ? data.value.percent_all : data.value.percent_real))
const at = computed(() => table.value.find((r) => r.share === state.share) ?? table.value[0])
const median = computed(() => table.value.find((r) => r.share === 50))
const mean = computed(() => (state.marks ? data.value.mean_all : data.value.mean_real))
const below = computed(() => (state.marks ? data.value.below_mean_all : data.value.below_mean_real))
const along = computed(() => (state.share * count.value) / 100)

// the file's places against share × N
watch(data, (d) => {
  if (!d) return
  for (const [rows, n] of [[d.percent_real, d.values], [d.percent_all, d.values + d.marks]]) {
    for (const r of rows) {
      const pos = (r.share * n) / 100
      const want = Number.isInteger(pos) ? [pos, pos + 1] : [Math.ceil(pos)]
      if (JSON.stringify(want) !== JSON.stringify(r.places)) console.error(`[SortedShare] ${r.share}% of ${n}: places ${want} computed, ${r.places} in ${props.src}.json`)
    }
  }
}, { immediate: true })

const nth = (k) => {
  const t = k % 100
  const s = t >= 11 && t <= 13 ? 'th' : ['th', 'st', 'nd', 'rd'][k % 10] ?? 'th'
  return `${fmt(k)}${s}`
}
const val = (v) => fmt(v, { digits: 1, unit: props.unit })
const readout = computed(() => {
  if (!ready.value) return []
  const p = at.value.places
  return [
    { label: 'values', value: fmt(count.value) },
    { wide: `${fmt(state.share / 100)} × ${fmt(count.value)} = ${fmt(along.value)} places` },
    { label: 'the value there', value: val(at.value.value), tone: 'accent', note: p.length === 2 ? `halfway between the ${nth(p[0])} and ${nth(p[1])}` : `the ${nth(p[0])} value` },
    { label: 'median', value: val(median.value.value) },
    { label: 'mean', value: val(mean.value) },
    { label: 'values below the mean', value: fmt(below.value.percent, { digits: 1, unit: '%' }) },
  ]
})

// ---- the plot ----------------------------------------------------------------------------------
const box = usePlotBox()
const ax = useAxis(() => {
  if (!ready.value) return { x: { min: 0, max: 1 }, y: { min: 0, max: 1 } }
  const [y0, y1] = data.value.y_range
  return {
    x: { min: 0, max: total.value, step: niceStep(total.value, 3), minor: 5, label: 'place in the sorted list' },
    y: { min: y0, max: y1, step: niceStep(y1 - y0, 6), minor: 2, label: `elevation (${props.unit})` },
  }
}, box)
const shift = computed(() => (state.marks ? data.value.marks : 0))
const curve = computed(() => {
  if (!ready.value || !ax.value.ready) return ''
  const A = ax.value
  let d = ''
  for (const [place, v] of data.value.points) d += `${d ? 'L' : 'M'}${A.x(place + shift.value).toFixed(1)} ${A.y(v).toFixed(1)}`
  return d
})
const flat = computed(() => {
  const A = ax.value
  return { x1: A.x(1), x2: A.x(data.value.marks), y: A.y(data.value.mark) }
})
const dot = computed(() => {
  const A = ax.value
  const p = at.value.places
  const x = A.x(p.length === 2 ? (p[0] + p[1]) / 2 : p[0])
  const y = A.y(at.value.value)
  const right = state.share <= 55
  return { x, y, tx: x + (right ? 10 : -10), ty: y - (state.marks && at.value.value === data.value.mark ? 22 : 10), anchor: right ? 'start' : 'end', text: `${fmt(state.share, { unit: '%' })}: ${val(at.value.value)}` }
})
const label = computed(() => (ready.value ? `the sorted values; ${state.share}% of the way along: ${val(at.value.value)}` : ''))
</script>

<template>
  <DemoFrame class="sh" :ready="ready" side="18.5rem" :instruction="ready ? `Move the share. Then put the ${fmt(data.marks)} marks back in.` : ''">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <g v-if="ax.ready && ready" :clip-path="`url(#${id})`">
          <line class="dm-ref" :x1="ax.box.l" :x2="ax.box.r" :y1="ax.y(mean)" :y2="ax.y(mean)" />
          <path class="sh-curve" :d="curve" />
          <line v-if="state.marks" class="sh-marks" :x1="flat.x1" :x2="flat.x2" :y1="flat.y" :y2="flat.y" />
          <path class="dm-ref" :d="`M${dot.x} ${ax.box.b}V${dot.y}H${ax.box.l}`" />
          <text class="dm-text-dim dm-halo" :x="ax.box.r - 8" :y="ax.y(mean) + 17" text-anchor="end">mean {{ val(mean) }}</text>
          <text v-if="state.marks" class="dm-text-warn dm-halo" :x="flat.x2 + 8" :y="flat.y + 4">{{ fmt(data.marks) }} marks at {{ val(data.mark) }}</text>
          <circle class="dm-dot" :cx="dot.x" :cy="dot.y" r="6" />
          <text class="dm-text-accent dm-halo" :x="dot.tx" :y="dot.ty" :text-anchor="dot.anchor">{{ dot.text }}</text>
        </g>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="state.share" label="share of the way along" :min="1" :max="99" :step="1" :format="{ digits: 0 }" unit="%" />
      <DemoButtons
        :buttons="[{ id: 'real', label: 'without the marks' }, { id: 'all', label: 'with the marks' }]"
        :active="state.marks ? 'all' : 'real'"
        reset
        @press="(id) => (state.marks = id === 'all')"
        @reset="state.$reset()"
      />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.sh-curve { fill: none; stroke: var(--fg); stroke-width: 2; stroke-linejoin: round; }
.sh-marks { stroke: var(--warn); stroke-width: 3; stroke-linecap: round; }
</style>
