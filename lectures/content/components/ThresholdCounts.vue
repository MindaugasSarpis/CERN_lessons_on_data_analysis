<!--
  ThresholdCounts — two classes over one axis, a cut that can be moved, and
  the four counts the cut gives.

    <ThresholdCounts src="p14_scores" set="mt" :cut="30" :costs="true" class="fig-fill mt-sm" />
    <ThresholdCounts src="p14_scores" set="neuron30" alt="neuron30_weight" :cut="0.5" class="fig-fill mt-sm" />
    <ThresholdCounts src="p14_scores" set="mt" :cut="30" :roc="true" class="fig-fill mt-sm" />

  Props
    src      the data file: one block per set (below)
    set      the set shown
    alt      a second set, shown while "add Weight" is on (altLabel names the button)
    cut      the cut shown first, in the set's unit
    costs    two sliders, "cost of a miss" and "cost of a false alarm" (1 to
             10), the cost of the cut and a mark on the axis at the cheapest cut
    roc      a second plot, efficiency against false-alarm rate, one point per
             cut, with the cut shown marked; the button "ROC" hides it
    instruction, syncId

  A set: start, step and, for every step of the cut, the number of signal
  rows and of background rows kept (signal_kept, background_kept), so every
  count is exact; signal, background, rows; direction ("signal below": kept =
  below the cut; "signal above": kept = above it); axis, unit, digits, shown
  (the part of the axis drawn, which the cut can reach), bin_steps (the
  histogram's bin in steps of the cut), drag_steps (the pointer's step on the
  plot), stops (the cuts offered as buttons), rows_name. A set may also give
  signal_collisions and background_collisions (the kept rows summed by their
  weight); then N_sig ÷ √N_bkg is printed, and "–" for a set without them.

  Draws: the two histograms as outlines, the kept side tinted, the cut as a
  line that can be dragged; under them the table of four counts with its
  margins, truth in the rows and the decision in the columns. Prints:
  efficiency and false-alarm rate (along a row), purity (down a column), the
  rows right beside the baseline "always background", and with `costs` the
  cost = signal lost × cost of a miss + false alarms × cost of a false alarm.
  While the second set is on, the rows right are in --warn.

  Colours: signal --c1, background --c2, the curve of all cuts --c4, a value
  read out (the cheapest cut, the point of the cut on the curve) --c3.

  Numbers checked (data2027/p14_scores.json; p14.json cut_table_train,
  cost_cheapest_0p1_miss*, n30_test, n31_test, kept_as_collisions,
  n30_best_ratio_cut)
    mt, 30 GeV: 49 488, 36 179 · 39 419, 124 914; 0.578, 0.240, 0.557;
      174 402 right (69.8%), baseline 164 333 (65.7%); cost 75 598
    mt, 20: 0.430, 0.168, 0.571, 69.4% · 28.4: 174 556 right, cost 75 444, the
      cheapest at costs 1 and 1 · 40: 0.695, 0.314, 0.536, 68.9% ·
      60: 0.857, 0.491, 0.476, 62.8%
    mt, a miss costs 5: the cheapest cut 66.7 GeV, cost 139 295; at 30: 220 314
    neuron30, 0.5: 18 223, 15 802 · 9140, 56 835; 0.536, 0.139, 0.666;
      75 058 right, baseline 65 975 (66.0%); 2.01
    neuron30, 0.41: 74 688 right, 2.05 · 0.3: 0.828, 0.342, 1.93 · 0.7: 70 815
    neuron30_weight, 0.5: 33 379, 646 · 4263, 61 712; 95 091 right
    ROC, mt at 30 GeV: the point (0.240, 0.578)
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  set: { type: String, required: true },
  alt: { type: String, default: '' },
  altLabel: { type: String, default: 'add Weight' },
  cut: { type: Number, default: null },
  costs: { type: Boolean, default: false },
  roc: { type: Boolean, default: false },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const state = useDemoSync(`ThresholdCounts${props.syncId}`, { cut: props.cut, miss: 1, alarm: 1, alt: false, roc: props.roc })
const S = computed(() => data.value?.[state.alt && props.alt ? props.alt : props.set] ?? null)
const ready = computed(() => !!S.value)
const below = computed(() => S.value.direction === 'signal below')

// ---- the cut, as a whole number of steps --------------------------------------------------------
const last = computed(() => S.value.signal_kept.length - 1)
const stepOf = (v) => Math.min(last.value, Math.max(0, Math.round((v - S.value.start) / S.value.step)))
const valueOf = (i) => Number((S.value.start + i * S.value.step).toPrecision(12))
const lo = computed(() => S.value.shown[0])
const hi = computed(() => S.value.shown[1])
const i = computed(() => stepOf(Math.min(hi.value, Math.max(lo.value, state.cut ?? (lo.value + hi.value) / 2))))
const cut = computed({
  get: () => (ready.value ? valueOf(i.value) : 0),
  set: (v) => { state.cut = valueOf(stepOf(Math.min(hi.value, Math.max(lo.value, v)))) },
})
const num = (v) => fmt(v, { digits: S.value.digits })
const withUnit = (v) => fmt(v, { digits: S.value.digits, unit: S.value.unit })

// ---- the four counts ----------------------------------------------------------------------------
function countsAt(k) {
  const s = S.value
  const sk = s.signal_kept[k]
  const bk = s.background_kept[k]
  return { sk, bk, lost: s.signal - sk, rejected: s.background - bk, right: sk + s.background - bk }
}
const c = computed(() => countsAt(i.value))
const share = (n, of) => (of ? fmt(n / of, { digits: 3 }) : '–')
const pct = (n, of) => fmt(Number(((100 * n) / of).toPrecision(12)), { digits: 1, unit: '%' })
const table = computed(() => {
  const s = S.value
  const k = c.value
  return [
    { name: 'signal', cls: 'thc-sig', cells: [k.sk, k.lost, s.signal] },
    { name: 'background', cls: 'thc-bkg', cells: [k.bk, k.rejected, s.background] },
    { name: 'all', cls: 'thc-all', cells: [k.sk + k.bk, k.lost + k.rejected, s.rows] },
  ]
})

// ---- the cost, and the cheapest cut ---------------------------------------------------------------
const costAt = (k) => { const n = countsAt(k); return n.lost * state.miss + n.bk * state.alarm }
const cheapest = computed(() => {
  let best = 0
  let bestCost = Infinity
  for (let k = 0; k <= last.value; k++) {
    const v = costAt(k)
    if (v < bestCost) { bestCost = v; best = k }
  }
  return { k: best, cut: valueOf(best), cost: bestCost }
})

// ---- the kept rows as collisions ------------------------------------------------------------------
const hasCollisions = computed(() => !!data.value?.[props.set]?.signal_collisions)
const ratio = computed(() => {
  const s = S.value
  if (!s.signal_collisions) return null
  const b = s.background_collisions[i.value]
  return b > 0 ? s.signal_collisions[i.value] / Math.sqrt(b) : null
})

const readout = computed(() => {
  const s = S.value
  const k = c.value
  const rows = [
    { label: 'efficiency', value: share(k.sk, s.signal) },
    { label: 'false-alarm rate', value: share(k.bk, s.background) },
    { label: 'purity', value: share(k.sk, k.sk + k.bk) },
    { label: 'right', value: `${fmt(k.right)} · ${pct(k.right, s.rows)}`, tone: state.alt && props.alt ? 'warn' : 'accent' },
  ]
  // with the two costs the column is full: the baseline is the table's "background, all"
  if (!props.costs) rows.push({ label: 'always background', value: `${fmt(s.background)} · ${pct(s.background, s.rows)}` })
  if (props.costs) {
    rows.push({ label: 'cost', value: fmt(costAt(i.value)) })
    rows.push({ label: 'cheapest cut', value: `${withUnit(cheapest.value.cut)} · ${fmt(cheapest.value.cost)}`, tone: 'read' })
  }
  if (hasCollisions.value) rows.push({ label: '*N*_{sig} ÷ √*N*_{bkg}', value: ratio.value == null ? '–' : fmt(ratio.value, { digits: 2 }) })
  return rows
})

// ---- the histograms -------------------------------------------------------------------------------
const box = usePlotBox()
const bins = computed(() => {
  const s = S.value
  const k0 = stepOf(lo.value)
  const k1 = stepOf(hi.value)
  const out = []
  for (let k = k0; k + s.bin_steps <= k1; k += s.bin_steps) {
    const d = (a) => Math.abs(a[k + s.bin_steps] - a[k])
    out.push({ x0: valueOf(k), x1: valueOf(k + s.bin_steps), sig: d(s.signal_kept), bkg: d(s.background_kept) })
  }
  return out
})
const yTop = computed(() => {
  const top = 1.08 * Math.max(...bins.value.map((b) => Math.max(b.sig, b.bkg)))
  const step = niceStep(top, 4)
  return { top: Math.ceil(top / step) * step, step }
})
const binWidth = computed(() => Number((S.value.bin_steps * S.value.step).toPrecision(12)))
const ax = useAxis(() => {
  if (!ready.value) return { x: { min: 0, max: 1 }, y: { min: 0, max: 1 } }
  const s = S.value
  const big = yTop.value.top >= 10000
  return {
    x: { min: lo.value, max: hi.value, step: niceStep(hi.value - lo.value, 5), minor: 5, label: s.axis },
    y: {
      min: 0, max: yTop.value.top, step: yTop.value.step, minor: 2,
      format: (v) => (big ? fmt(v / 1000) : fmt(v)),
      label: `${big ? 'thousand ' : ''}${s.rows_name} per ${fmt(binWidth.value)}${s.unit ? ` ${s.unit}` : ''}`,
    },
    margin: { t: 30 },
  }
}, box)
const stairs = (key) => {
  const A = ax.value
  let d = `M${A.x(bins.value[0].x0).toFixed(1)} ${A.y(0).toFixed(1)}`
  for (const b of bins.value) d += `V${A.y(b[key]).toFixed(1)}H${A.x(b.x1).toFixed(1)}`
  return `${d}V${A.y(0).toFixed(1)}`
}
const mark = computed(() => {
  const A = ax.value
  const x = A.x(cut.value)
  const keptLeft = below.value
  const x0 = keptLeft ? A.box.l : x
  const x1 = keptLeft ? x : A.box.r
  // the words stand on the kept side when it has room for them, else on the other side
  const room = x1 - x0 > 96
  const side = room ? (keptLeft ? -1 : 1) : (keptLeft ? 1 : -1)
  return { x, x0, w: Math.max(0, x1 - x0), textX: x + side * 9, anchor: side < 0 ? 'end' : 'start', text: room ? 'kept' : 'removed' }
})
const cheapMark = computed(() => {
  const A = ax.value
  const x = Math.min(A.box.r, Math.max(A.box.l, A.x(cheapest.value.cut)))
  return { x, d: `M${x} ${A.box.b - 1}l-6 -11h12Z` }
})
function dragTo(p) {
  const s = S.value
  const grid = s.drag_steps * s.step
  cut.value = Math.round(ax.value.xInv(p.x) / grid) * grid
}

// ---- efficiency against false-alarm rate ----------------------------------------------------------
const rocBox = usePlotBox()
const rocAx = useAxis(() => ({
  x: { min: 0, max: 1, step: 0.2, minor: 2, label: 'false-alarm rate' },
  y: { min: 0, max: 1, step: 0.2, minor: 2, label: 'efficiency' },
  margin: { t: 30 },
}), rocBox)
const rocPath = computed(() => {
  const s = S.value
  const A = rocAx.value
  const pieces = Math.min(600, last.value)
  let d = ''
  for (let n = 0; n <= pieces; n++) {
    const k = Math.round((n * last.value) / pieces)
    d += `${n ? 'L' : 'M'}${A.x(s.background_kept[k] / s.background).toFixed(1)} ${A.y(s.signal_kept[k] / s.signal).toFixed(1)}`
  }
  return d
})
const rocDot = computed(() => {
  const s = S.value
  const far = c.value.bk / s.background
  const eff = c.value.sk / s.signal
  const A = rocAx.value
  // right of the point below the curve; left and above it from 0.4; under the curve once the frame is too near
  const at = eff > 0.88 ? { tx: A.x(0.98), ty: A.y(eff) + 52, anchor: 'end' }
    : far > 0.4 ? { tx: A.x(far) - 10, ty: A.y(eff) - 8, anchor: 'end' }
      : { tx: A.x(far) + 10, ty: A.y(eff) + 16, anchor: 'start' }
  return { x: A.x(far), y: A.y(eff), text: `(${fmt(far, { digits: 3 })}, ${fmt(eff, { digits: 3 })})`, ...at }
})

// ---- controls -------------------------------------------------------------------------------------
const stops = computed(() => (S.value.stops ?? []).map((v) => ({ id: `cut-${v}`, label: fmt(v), v })))
const activeStop = computed(() => stops.value.find((s) => stepOf(s.v) === i.value)?.id ?? null)
const toggles = computed(() => {
  const out = []
  if (props.alt) out.push({ id: 'alt', label: props.altLabel })
  if (props.roc) out.push({ id: 'roc', label: 'ROC' })
  return out
})
const togglesOn = computed(() => [state.alt ? 'alt' : null, state.roc ? 'roc' : null].filter(Boolean))
function press(id) {
  if (id === 'alt') state.alt = !state.alt
  else if (id === 'roc') state.roc = !state.roc
  else cut.value = stops.value.find((s) => s.id === id).v
}
const line = computed(() => props.instruction
  || (props.roc ? 'Drag the cut: each cut is one point of the curve.'
    : props.costs ? 'Drag the cut. Then raise the cost of a miss.'
      : props.alt ? `Move the cut. Then press “${props.altLabel}”.` : 'Drag the cut.'))
const label = computed(() => (ready.value ? `signal and background ${S.value.rows_name} along ${S.value.axis.replace(/[*_~{}]/g, '')}; the cut at ${withUnit(cut.value)}` : ''))
</script>

<template>
  <DemoFrame class="thc" :ready="ready" :cols="state.roc ? '1.35fr 1fr' : ''" side="16.5rem" :instruction="line">
    <template #plot>
      <div class="thc-left">
        <DemoPlot v-slot="{ id }" :box="box" :label="label" interactive @press="dragTo" @drag="dragTo">
          <template v-if="ax.ready && ready">
            <rect class="thc-kept" :x="mark.x0" :y="ax.box.t" :width="mark.w" :height="ax.box.h" />
            <g :clip-path="`url(#${id})`">
              <path class="thc-line thc-bkg" :d="stairs('bkg')" />
              <path class="thc-line thc-sig" :d="stairs('sig')" />
            </g>
            <line class="thc-cut" :x1="mark.x" :x2="mark.x" :y1="ax.box.t" :y2="ax.box.b" />
            <circle class="thc-knob dm-grab" :cx="mark.x" :cy="ax.box.t + 15" r="6" />
            <text class="dm-text dm-halo" :x="mark.textX" :y="ax.box.t + 20" :text-anchor="mark.anchor">{{ mark.text }}</text>
            <g v-if="costs">
              <path class="thc-cheap" :d="cheapMark.d" />
            </g>
            <!-- the key, above the frame -->
            <path class="thc-line thc-sig" :d="`M${ax.box.r - 214} 14h20`" />
            <text class="dm-text" :x="ax.box.r - 188" y="18.5">signal</text>
            <path class="thc-line thc-bkg" :d="`M${ax.box.r - 122} 14h20`" />
            <text class="dm-text" :x="ax.box.r - 96" y="18.5">background</text>
            <template v-if="costs">
              <path class="thc-cheap" :d="`M${ax.box.l + 8} 19l-6 -11h12Z`" />
              <text class="dm-text" :x="ax.box.l + 20" y="18.5">cheapest cut</text>
            </template>
          </template>
          <DemoAxes :axis="ax" :clip="id" />
        </DemoPlot>
        <table v-if="ready" class="thc-table" :class="{ 'thc-narrow': state.roc }">
          <thead>
            <tr><th /><th>kept</th><th>removed</th><th>all</th></tr>
          </thead>
          <tbody>
            <tr v-for="r in table" :key="r.name" :class="r.cls">
              <th><span v-if="r.cls !== 'thc-all'" class="thc-swatch" />{{ r.name }}</th>
              <td v-for="(n, k) in r.cells" :key="k" :class="{ 'thc-margin': k === 2 || r.cls === 'thc-all' }">{{ fmt(n) }}</td>
            </tr>
          </tbody>
        </table>
      </div>
      <DemoPlot v-if="state.roc" v-slot="{ id }" :box="rocBox" label="efficiency against false-alarm rate, one point per cut">
        <template v-if="rocAx.ready && ready">
          <line class="dm-ref" :x1="rocAx.x(0)" :y1="rocAx.y(0)" :x2="rocAx.x(1)" :y2="rocAx.y(1)" />
          <g :clip-path="`url(#${id})`">
            <path class="thc-roc" :d="rocPath" />
          </g>
          <text class="dm-text" :x="rocAx.box.l" y="18.5">one point per cut</text>
        </template>
        <DemoAxes :axis="rocAx" :clip="id" />
        <template v-if="rocAx.ready && ready">
          <circle class="thc-dot" :cx="rocDot.x" :cy="rocDot.y" r="5.5" />
          <text class="thc-read dm-halo" :x="rocDot.tx" :y="rocDot.ty" :text-anchor="rocDot.anchor">{{ rocDot.text }}</text>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoSlider v-if="ready" v-model="cut" label="cut" :min="lo" :max="hi" :step="S.step" :text="withUnit(cut)" />
      <DemoButtons :buttons="stops" :active="activeStop" :reset="!costs && !toggles.length" @press="press" @reset="state.$reset()" />
      <template v-if="costs">
        <DemoSlider v-model="state.miss" label="cost of a miss" :min="1" :max="10" :step="1" />
        <DemoSlider v-model="state.alarm" label="cost of a false alarm" :min="1" :max="10" :step="1" />
      </template>
      <DemoButtons v-if="costs || toggles.length" :buttons="toggles" :active="togglesOn" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.thc-left {
  display: grid;
  grid-template-rows: minmax(0, 1fr) auto;
  gap: 0.35rem;
  min-width: 0;
  min-height: 0;
}
.thc-line { fill: none; stroke-width: 2; stroke-linejoin: miter; }
.thc-line.thc-sig { stroke: var(--demo-c1); }
.thc-line.thc-bkg { stroke: var(--demo-c2); }
.thc-kept { fill: color-mix(in srgb, var(--fg) 8%, transparent); stroke: none; }
.thc-cut { stroke: var(--fg); stroke-width: 1.6; }
.thc-knob { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.thc-cheap { fill: var(--demo-c3); stroke: var(--bg); stroke-width: 1; }
.thc-roc { fill: none; stroke: var(--demo-c4); stroke-width: 2.2; stroke-linejoin: round; }
.thc-dot { fill: var(--demo-c3); stroke: var(--bg); stroke-width: 1.5; }
.thc-read { fill: var(--demo-c3); font-size: var(--fig-tick-label); }
.thc :deep(.demo-tone-read) { color: var(--demo-c3); }

.thc-table {
  width: 100%;
  table-layout: fixed;
  border-collapse: collapse;
  margin: 0;
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
  font-size: 0.9rem;
  line-height: 1.3;
}
.thc-table tr { border: none; background: none; }
.thc-table th,
.thc-table td {
  border: none;
  background: none;
  padding: 0.08rem 0.6rem;
  text-align: right;
  font-weight: 400;
  color: var(--fg);
  white-space: nowrap;
}
.thc-table thead th { color: var(--dim); font-size: 0.85rem; border-bottom: 1px solid var(--hair-strong); }
.thc-table tbody th { text-align: left; color: var(--fg-2); font-size: 0.85rem; width: 8.5rem; }
.thc-table thead th:first-child { width: 8.5rem; }
.thc-narrow th,
.thc-narrow td { padding: 0.08rem 0.3rem; }
.thc-narrow tbody th,
.thc-narrow thead th:first-child { width: 6.6rem; }
.thc-table .thc-margin { color: var(--dim); }
.thc-table .thc-all th,
.thc-table .thc-all td { border-top: 1px solid var(--hair); color: var(--dim); }
.thc-swatch { display: inline-block; width: 0.6rem; height: 0.6rem; border-radius: 2px; margin-right: 0.45rem; }
.thc-sig .thc-swatch { background: var(--demo-c1); }
.thc-bkg .thc-swatch { background: var(--demo-c2); }
</style>
