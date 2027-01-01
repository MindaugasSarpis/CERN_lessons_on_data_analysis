<!--
  TriggerCut (2027) — a cut on the transverse momentum of the LHCb K⁻π⁺
  candidates: a candidate is kept only if its PT is above a chosen value, and
  the D⁰ peak is counted again in what is kept.

    <TriggerCut src="p13_d0_trigger" :cut="0" class="fig-fill mt-sm" />
    <TriggerCut src="p13_d0_trigger" :cut="4000" view="z" sync-id="z" class="fig-fill mt-sm" />

  Props
    src     the data file (data2027/<src>.json, written by
            figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py). For each
            cut in steps of 250 MeV/c: the rows kept, the rows in the signal
            window and in each sideband, N_bkg = sidebands × 48 ÷ 40 rounded,
            N_sig = window − N_bkg, z and the ± of N_sig; the mass histogram of
            the rows each cut keeps (mass_hist.by_cut); the PT histogram
            (pt_hist); the window, the sidebands and the three marks.
    cut     the cut shown first, 0 to 10 000 MeV/c in steps of 250 (0: none)
    view    "counts" (default): the PT histogram with the cut, and the
            readout kept, kept share, N_sig, N_bkg, signal to background,
            the share of the D⁰ kept. "z": z against the cut in place of the
            PT histogram, the file's marks as buttons, and the readout z, the
            ± of N_sig, purity, efficiency, kept and kept share. The count
            and its share stand on two rows: "91 583 · 100%" on one is wider
            than the column.
    syncId  a suffix for a second copy

  Draws. Left, view "counts": the candidates per 250 MeV/c of PT on a
  logarithmic axis, the cut as a line that can be dragged, the kept part
  filled. Left, view "z": z at each of the 41 cuts, the marks as open dots,
  the chosen cut as a line that can be dragged. Right: the mass of the kept
  candidates in bins of 2 MeV/c² with error bars √n, the signal window
  (1841 to 1889) and the two sidebands (1816 to 1836, 1894 to 1914) as bands,
  and the sidebands' mean count per bin as a dashed level. Under the plots the
  four counts with their margins, truth in the rows (D⁰, random pairs, seen)
  and the cut's decision in the columns (kept, removed, all). The component
  adds no bins: every count is read from the file, and every ratio is made
  from the rounded counts it prints.

  Numbers checked (data2027/p13_d0_trigger.json; p13.json cut*_…, mark_*)
    none    kept 91 583 (100%) · N_sig 21 735 · N_bkg 33 377 · 0.65 · 100% of the D⁰
    3000    48 636 (53.1%) · 16 214 · 15 443 · 1.05 · 74.6%
    4000    16 776 (18.3%) · 8746 · 3822 · 2.29 · 40.2%
    6000    3649 (3.98%) · 2423 · 574 · 4.22 · 11.1%; removed 19 312, 32 803, 52 115
    7000    2068 (2.26%) · 1395 · 314 · 4.44 · 6.42%
    10 000  506 (0.55%) · 280 · 103 · 2.72 · 1.29%
    view "z": 4000: z 95.4, ± 131 (1.50%), purity 69.6%, efficiency 40.2%
      smallest ± 3000: 88.0, 224 (1.38%) · largest z 3750: 95.7, 148 (1.44%) ·
      purest 7000: 81.6%, 53.1, 46 (3.27%) · none: 80.2, 308 (1.42%) ·
      10 000: 18.6, 23 (8.04%)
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
import { useAxis, usePlotBox, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  cut: { type: Number, default: 0 },
  view: { type: String, default: 'counts' },
  syncId: { type: String, default: '' },
})

const PRESETS = [0, 3000, 4000, 6000]               // the cuts of the slides that follow
const PT_SHOWN = 12000                              // the PT axis ends here; the cut goes to 10 000

const data = useData(() => props.src)
const ready = computed(() => (data.value?.cuts?.length ?? 0) > 0)
const zView = computed(() => props.view === 'z')
const cuts = computed(() => data.value?.cuts ?? [])
const step = computed(() => (cuts.value.length > 1 ? cuts.value[1].cut - cuts.value[0].cut : 250))
const last = computed(() => Math.max(0, cuts.value.length - 1))
const cutMax = computed(() => (ready.value ? cuts.value[last.value].cut : 10000))
const indexOf = (v) => Math.min(last.value, Math.max(0, Math.round(v / step.value)))

const state = useDemoSync(`TriggerCut${props.syncId}`, { cut: props.cut })
const i = computed(() => indexOf(state.cut))
const cut = computed({
  get: () => (ready.value ? cuts.value[i.value].cut : state.cut),
  set: (v) => { state.cut = indexOf(v) * step.value },
})
const c = computed(() => cuts.value[i.value])
const c0 = computed(() => cuts.value[0])

// ---- how the numbers are written ----
function pct(part, whole) {
  const v = Number(((100 * part) / whole).toPrecision(12))
  return fmt(v, { digits: v >= 99.95 ? 0 : v >= 10 ? 1 : 2, unit: '%' })
}
const cutText = (v) => (v === 0 ? 'none' : fmt(v, { unit: 'MeV/c' }))

// ---- the four counts ----
const table = computed(() => {
  const k = c.value
  const a = c0.value
  return [
    { name: 'D⁰ (*N*_{sig})', cls: 'tc7-sig', cells: [k.n_sig, a.n_sig - k.n_sig, a.n_sig] },
    { name: 'random pairs (*N*_{bkg})', cls: 'tc7-bkg', cells: [k.n_bkg, a.n_bkg - k.n_bkg, a.n_bkg] },
    { name: 'seen', cls: 'tc7-all', cells: [k.window, a.window - k.window, a.window] },
  ]
})
const readout = computed(() => {
  const k = c.value
  const a = c0.value
  if (zView.value) {
    return [
      { label: '*z*', value: fmt(k.z, { digits: 1 }), tone: 'accent' },
      { label: '± of *N*_{sig}', value: `${fmt(k.err_sig, { digits: 0 })} · ${fmt(k.err_sig_pct, { digits: 2, unit: '%' })}` },
      { label: 'purity', value: pct(k.n_sig, k.window) },
      { label: 'efficiency', value: pct(k.n_sig, a.n_sig) },
      { label: 'kept', value: fmt(k.kept) },
      { label: 'kept share', value: pct(k.kept, data.value.rows) },
    ]
  }
  return [
    { label: 'kept', value: fmt(k.kept) },
    { label: 'kept share', value: pct(k.kept, data.value.rows) },
    { label: '*N*_{sig}', value: fmt(k.n_sig) },
    { label: '*N*_{bkg}', value: fmt(k.n_bkg) },
    { label: 'signal to background', value: fmt(k.n_sig / k.n_bkg, { digits: 2 }), tone: 'accent' },
    { label: 'of the D⁰ kept', value: pct(k.n_sig, a.n_sig) },
  ]
})

// ---- left, view "counts": PT, a logarithmic axis ----
const ptBox = usePlotBox()
const ptBins = computed(() => {
  const h = data.value?.pt_hist
  if (!h) return []
  return h.counts.map((n, k) => ({ x0: h.edges[k], x1: h.edges[k + 1], n })).filter((b) => b.x1 <= PT_SHOWN)
})
const ptAx = useAxis(() => ({
  x: { min: 0, max: PT_SHOWN, step: 4000, minor: 4, label: '*p*_T (MeV/*c*)' },
  y: { min: 0.5, max: 1e5, log: true, label: `candidates per ${fmt(data.value?.pt_hist?.bin ?? 250)} MeV/*c*` },
  margin: { t: 30, r: 30 },
}), ptBox)
function ptStairs(from) {
  const A = ptAx.value
  const bins = ptBins.value.filter((b) => b.x0 >= from)
  if (!bins.length) return ''
  let d = `M${A.x(bins[0].x0).toFixed(1)} ${A.box.b}`
  for (const b of bins) d += `V${A.y(Math.max(0.5, b.n)).toFixed(1)}H${A.x(b.x1).toFixed(1)}`
  return `${d}V${A.box.b}`
}
function lineMark(A) {
  const x = A.x(cut.value)
  const room = A.box.r - x > 52
  return { x, w: Math.max(0, A.box.r - x), tx: x + (room ? 8 : -8), anchor: room ? 'start' : 'end', text: room ? 'kept' : 'removed' }
}
const ptMark = computed(() => lineMark(ptAx.value))

// ---- left, view "z": z at every cut ----
const zBox = usePlotBox()
const zAx = useAxis(() => {
  const top = Math.max(1, ...cuts.value.map((k) => k.z))
  const s = niceStep(top * 1.08, 4)
  return {
    x: { min: 0, max: cutMax.value, step: 2500, minor: 5, label: 'cut on *p*_T (MeV/*c*)' },
    y: { min: 0, max: Math.ceil((top * 1.08) / s) * s, step: s, minor: 2, label: '*z*' },
    margin: { t: 30, r: 22 },
  }
}, zBox)
const zPath = computed(() => cuts.value.map((k, n) => `${n ? 'L' : 'M'}${zAx.value.x(k.cut).toFixed(1)} ${zAx.value.y(k.z).toFixed(1)}`).join(''))
const zMarks = computed(() => (data.value?.marks ?? []).map((m) => {
  const k = cuts.value[indexOf(m.cut)]
  return { key: m.cut, x: zAx.value.x(k.cut), y: zAx.value.y(k.z) }
}))
const zDot = computed(() => {
  const A = zAx.value
  const x = A.x(cut.value)
  // the number sits above the dot, on the side where the curve goes down
  const next = cuts.value[indexOf(cut.value) + 1]
  const rising = !!next && next.z > c.value.z
  const edge = x > A.box.r - 54
  const left = rising || edge
  // at the right edge the curve comes down to the dot from the left and the frame's
  // ticks stand beside it: the number goes under the curve, left of the ticks
  // (above the curve when the dot is too near the bottom axis)
  const y = A.y(c.value.z)
  const lift = edge && !rising
  const under = lift && y + 17 < A.box.b - 8
  return { x, y, text: fmt(c.value.z, { digits: 1 }), tx: x + (lift ? -12 : left ? -9 : 9), ty: y + (lift ? (under ? 17 : -36) : -10), anchor: left ? 'end' : 'start' }
})
function dragTo(p) {
  const A = zView.value ? zAx.value : ptAx.value
  cut.value = A.xInv(p.x)
}

// ---- right: the mass of the kept candidates ----
const mBox = usePlotBox()
const mBins = computed(() => {
  const h = data.value?.mass_hist
  if (!h) return []
  return h.by_cut[i.value].map((n, k) => ({ x: (h.edges[k] + h.edges[k + 1]) / 2, n, e: Math.sqrt(n) }))
})
const binWidth = computed(() => { const e = data.value?.mass_hist?.edges; return e ? e[1] - e[0] : 2 })
const mTop = computed(() => {
  const top = 1.12 * Math.max(4, ...mBins.value.map((b) => b.n + b.e))
  const s = niceStep(top, 4)
  return { top: Math.ceil(top / s) * s, step: s }
})
const mAx = useAxis(() => {
  const e = data.value?.mass_hist?.edges ?? [1816, 1914]
  return {
    x: { min: e[0], max: e[e.length - 1], ticks: [1820, 1840, 1860, 1880, 1900], step: 20, minor: 4, label: '*m*(*K*^−*π*^+) (MeV/*c*^2)' },
    y: { min: 0, max: mTop.value.top, step: mTop.value.step, minor: 2, label: `candidates per ${fmt(binWidth.value)} MeV/*c*^2` },
    margin: { t: 30, r: 12, l: 58 },
  }
}, mBox)
const bands = computed(() => {
  const d = data.value
  const A = mAx.value
  const band = ([lo, hi], cls) => ({ cls, x: A.x(lo), w: A.x(hi) - A.x(lo) })
  return [band(d.window, 'tc7-window'), ...d.sidebands.map((s) => band(s, 'tc7-side'))]
})
// the sidebands' mean count per bin: the level of the random pairs under the peak
const level = computed(() => {
  const d = data.value
  const width = d.sidebands.reduce((s, [lo, hi]) => s + hi - lo, 0)
  return mAx.value.y((c.value.sidebands * binWidth.value) / width)
})

// ---- controls ----
const buttons = computed(() => (zView.value
  ? (data.value?.marks ?? []).map((m) => ({ id: `c${m.cut}`, label: m.label }))
  : PRESETS.map((v) => ({ id: `c${v}`, label: v === 0 ? 'none' : fmt(v) }))))
const active = computed(() => `c${cut.value}`)
function press(id) { cut.value = Number(id.slice(1)) }
const instruction = computed(() => (zView.value ? 'Press a mark, or drag the cut along the curve.' : 'Drag the cut or press a value, then read the four counts.'))
const leftLabel = computed(() => (ready.value
  ? (zView.value ? `z at each cut on PT; the cut at ${cutText(cut.value)}, z = ${fmt(c.value.z, { digits: 1 })}` : `candidates along PT, logarithmic; the cut at ${cutText(cut.value)}, ${fmt(c.value.kept)} kept`)
  : ''))
const massLabel = computed(() => (ready.value ? `mass of the ${fmt(c.value.kept)} kept candidates, with the signal window and the two sidebands` : ''))
</script>

<template>
  <DemoFrame class="tc7" :ready="ready" side="15rem" :instruction="instruction">
    <template #plot>
      <div class="tc7-left">
        <div class="tc7-plots">
          <DemoPlot v-if="!zView" v-slot="{ id }" :box="ptBox" :label="leftLabel" interactive @press="dragTo" @drag="dragTo">
            <template v-if="ptAx.ready && ready">
              <g :clip-path="`url(#${id})`">
                <path class="tc7-kept" :d="ptStairs(cut)" />
                <path class="tc7-stairs" :d="ptStairs(0)" />
              </g>
              <line class="tc7-cut" :x1="ptMark.x" :x2="ptMark.x" :y1="ptAx.box.t" :y2="ptAx.box.b" />
              <circle class="tc7-knob dm-grab" :cx="ptMark.x" :cy="ptAx.box.t + 15" r="6" />
              <text class="dm-text dm-halo" :x="ptMark.tx" :y="ptAx.box.t + 20" :text-anchor="ptMark.anchor">{{ ptMark.text }}</text>
              <text class="dm-text" :x="ptAx.box.l" y="18.5">all {{ fmt(data.rows) }} candidates</text>
            </template>
            <DemoAxes :axis="ptAx" :clip="id" />
          </DemoPlot>
          <DemoPlot v-else v-slot="{ id }" :box="zBox" :label="leftLabel" interactive @press="dragTo" @drag="dragTo">
            <template v-if="zAx.ready && ready">
              <g :clip-path="`url(#${id})`">
                <path class="dm-line" :d="zPath" />
              </g>
              <line class="tc7-cut" :x1="zDot.x" :x2="zDot.x" :y1="zAx.box.t" :y2="zAx.box.b" />
              <text class="dm-text" :x="zAx.box.l" y="18.5">one point per cut</text>
            </template>
            <DemoAxes :axis="zAx" :clip="id" />
            <template v-if="zAx.ready && ready">
              <circle v-for="m in zMarks" :key="m.key" class="dm-dot-open" :cx="m.x" :cy="m.y" r="5" />
              <circle class="dm-dot dm-grab" :cx="zDot.x" :cy="zDot.y" r="5.5" />
              <text class="dm-text-accent dm-halo" :x="zDot.tx" :y="zDot.ty" :text-anchor="zDot.anchor">{{ zDot.text }}</text>
            </template>
          </DemoPlot>
          <DemoPlot v-slot="{ id }" :box="mBox" :label="massLabel">
            <template v-if="mAx.ready && ready">
              <rect v-for="b in bands" :key="b.x" :class="b.cls" :x="b.x" :y="mAx.box.t" :width="b.w" :height="mAx.box.h" />
              <g :clip-path="`url(#${id})`">
                <line class="dm-ref" :x1="mAx.box.l" :x2="mAx.box.r" :y1="level" :y2="level" />
                <line v-for="b in mBins" :key="`e${b.x}`" class="dm-bar" :x1="mAx.x(b.x)" :x2="mAx.x(b.x)" :y1="mAx.y(b.n - b.e)" :y2="mAx.y(b.n + b.e)" />
                <circle v-for="b in mBins" :key="`p${b.x}`" class="tc7-pt" :cx="mAx.x(b.x)" :cy="mAx.y(b.n)" r="2" />
              </g>
              <rect class="tc7-window" :x="mAx.box.l" y="9" width="13" height="11" />
              <text class="dm-text" :x="mAx.box.l + 18" y="18.5">window</text>
              <rect class="tc7-side" :x="mAx.box.l + 78" y="9" width="13" height="11" />
              <text class="dm-text" :x="mAx.box.l + 96" y="18.5">sidebands</text>
            </template>
            <DemoAxes :axis="mAx" :clip="id" />
          </DemoPlot>
        </div>
        <table v-if="ready" class="tc7-table">
          <thead>
            <tr><th>in the window</th><th>kept</th><th>removed</th><th>all</th></tr>
          </thead>
          <tbody>
            <tr v-for="r in table" :key="r.name" :class="r.cls">
              <th><DemoSym :text="r.name" /></th>
              <td v-for="(n, k) in r.cells" :key="k" :class="{ 'tc7-margin': k === 2 || r.cls === 'tc7-all' }">{{ fmt(n) }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </template>

    <template #controls>
      <DemoSlider v-if="ready" v-model="cut" label="cut on *p*_T" :min="0" :max="cutMax" :step="step" :text="cutText(cut)" />
      <DemoButtons :buttons="buttons" :active="active" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.tc7-left {
  display: grid;
  grid-template-rows: minmax(0, 1fr) auto;
  gap: 0.35rem;
  min-width: 0;
  min-height: 0;
}
.tc7-plots {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  grid-template-rows: minmax(0, 1fr);
  gap: 0.6rem;
  min-width: 0;
  min-height: 0;
}
.tc7-stairs { fill: none; stroke: var(--fg-2); stroke-width: 1.2; stroke-linejoin: miter; }
.tc7-kept { fill: color-mix(in srgb, var(--demo-c1) 38%, transparent); stroke: var(--demo-c1); stroke-width: 2; stroke-linejoin: miter; }
.tc7-cut { stroke: var(--fg); stroke-width: 1.6; }
.tc7-knob { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.tc7-pt { fill: var(--fg); }
.tc7-window { fill: color-mix(in srgb, var(--demo-c1) 20%, transparent); stroke: none; }
.tc7-side { fill: color-mix(in srgb, var(--demo-c2) 20%, transparent); stroke: none; }

.tc7-table {
  width: 100%;
  table-layout: fixed;
  border-collapse: collapse;
  margin: 0;
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
  font-size: 0.9rem;
  line-height: 1.3;
}
.tc7-table tr { border: none; background: none; }
.tc7-table th,
.tc7-table td {
  border: none;
  background: none;
  padding: 0.06rem 0.6rem;
  text-align: right;
  font-weight: 400;
  color: var(--fg);
  white-space: nowrap;
}
.tc7-table thead th { color: var(--dim); font-size: 0.82rem; border-bottom: 1px solid var(--hair-strong); }
.tc7-table tbody th { text-align: left; color: var(--fg-2); font-size: 0.82rem; }
.tc7-table thead th:first-child { width: 11.5rem; text-align: left; }
.tc7-table .tc7-margin { color: var(--dim); }
.tc7-table .tc7-all th,
.tc7-table .tc7-all td { border-top: 1px solid var(--hair); color: var(--dim); }
</style>
