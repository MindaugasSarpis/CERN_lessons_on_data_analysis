<!--
  CandidateCount — the K⁻π⁺ mass of the first N rows of the LHCb file, with
  the signal window and the two sidebands, and what counting gives: the count
  in the window, the background expected there from the sidebands, the yield
  and (with show-z) the significance.

    <CandidateCount src="p11_candidates" :n="100" :show-z="false" class="fig-fill mt-sm" />
    <CandidateCount src="p11_candidates" :n="100" :show-z="true" class="fig-fill mt-sm" />

  Props
    src        the data file: { edges_1mev, window, sidebands, stops, blocks100 }
               stops: for each number of rows, the counts in bins of 1 MeV/c²;
               blocks100: for every block of 100 rows its three counts (rows)
               and its counts in bars of 8 MeV/c² (bars8)
    n          the rows shown first: one of the stops (100)
    showZ      also z, and the ± of the expected background it needs
    instruction, syncId

  Draws the counts as points, each ± √n, in bars of 2 MeV/c² (8 MeV/c² below
  500 rows and for a block of 100), the window and the sidebands as bands at
  their masses. "another 100 rows" shows the next block of 100 rows of the
  file (rows 101 to 200, 201 to 300, …); "all 915 blocks" adds, under the
  plot, the histogram of the 915 blocks' yields (with showZ: of their z), the
  range that holds the middle 68% as a band, and the block shown as a line.

  What is computed here, from the counts of the file (S: the two sidebands
  together; k = window width ÷ sideband width = 48 ÷ 40 = 1.2):
    N_bkg = k S          its ± = k √S
    N_sig = n − N_bkg    its ± = √(n + (± of N_bkg)²)        (switch "±")
    z = (n − N_bkg) ÷ √(N_bkg + (± of N_bkg)²)
  The regions are sums of the bins of 1 MeV/c², so every number shown is the
  number drawn. The middle 68% runs from the 16th to the 84th percentile
  (between neighbouring values in proportion, as numpy.quantile).

  Numbers checked (data2027/p11_candidates.json; p11.json first*.*, all.*, blocks100.*)
    rows      n       S        N_bkg ± its ±       N_sig ± its ±        z
    100       57      17 + 17  40.8 ± 7.0          16.2 ± 10.3          1.7
    200       120     33 + 28  73.2 ± 9.4          46.8 ± 14.4          3.7
    500       307     151      181.2 ± 14.7        125.8 ± 22.9         6.3
    1500      895     457      548.4 ± 25.7        346.6 ± 39.4         10.0
    91 583    55 112  27 814   33 376.8 ± 200.1    21 735.2 ± 308.5     80
    blocks 2 to 6: n 63, 62, 64, 61, 59 · N_bkg 32.4, 37.2, 33.6, 37.2, 36.0 ·
      N_sig 30.6, 24.8, 30.4, 23.8, 23.0 · z 3.6, 2.7, 3.5, 2.6, 2.6
    915 blocks: N_sig from −9.4 to 58.8, mean 23.7, scatter 10.4, middle 68%
      13.8 to 33.8, 12 below zero · z: median 2.7, middle 68% 1.4 to 4.1,
      353 at 3 or more, 58 at 5 or more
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
import { sd, mean } from 'slidev-addon-course/demo/stats.js'

const props = defineProps({
  src: { type: String, required: true },
  n: { type: Number, default: 100 },
  showZ: { type: Boolean, default: false },
  instruction: { type: String, default: 'Add candidates and read the yield.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!(data.value?.stops && data.value?.blocks100?.bars8))
const state = useDemoSync(`CandidateCount${props.syncId}`, { rows: props.n, block: 0, strip: false, pm: false })

const stops = computed(() => Object.keys(data.value.stops).map(Number).sort((a, b) => a - b))
const total = computed(() => stops.value[stops.value.length - 1])
const edges = computed(() => data.value.edges_1mev)
const win = computed(() => data.value.window)
const sbs = computed(() => data.value.sidebands)
const scale = computed(() => (win.value[1] - win.value[0]) / sbs.value.reduce((s, b) => s + b[1] - b[0], 0))
const nBlocks = computed(() => data.value.blocks100.rows.length)
const rows = computed(() => (stops.value.includes(state.rows) ? state.rows : stops.value[0]))
const block = computed(() => (state.block >= 1 && state.block <= nBlocks.value ? state.block : 0))

// ---- counting ---------------------------------------------------------------------------------
const bins1 = computed(() => data.value.stops[String(rows.value)])
function inRange(counts, lo, hi) {
  const e = edges.value
  let s = 0
  for (let k = Math.round((lo - e.lo) / e.width); k < Math.round((hi - e.lo) / e.width); k++) s += counts[k]
  return s
}
function yieldOf(lower, n, upper) {
  const S = lower + upper
  const nb = scale.value * S
  const nbErr = scale.value * Math.sqrt(S)
  const ns = n - nb
  return { lower, upper, S, n, nb, nbErr, ns, nsErr: Math.sqrt(n + nbErr * nbErr), z: ns / Math.sqrt(nb + nbErr * nbErr) }
}
const now = computed(() => {
  if (block.value) return yieldOf(...data.value.blocks100.rows[block.value - 1])
  const c = bins1.value
  return yieldOf(inRange(c, ...sbs.value[0]), inRange(c, ...win.value), inRange(c, ...sbs.value[1]))
})
const all = computed(() => data.value.blocks100.rows.map((r) => yieldOf(...r)))
// the percentile between neighbouring values, in proportion
function quantile(sorted, q) {
  const pos = q * (sorted.length - 1)
  const k = Math.floor(pos)
  return k + 1 < sorted.length ? sorted[k] + (pos - k) * (sorted[k + 1] - sorted[k]) : sorted[k]
}
const strip = computed(() => {
  const values = all.value.map((b) => (props.showZ ? b.z : b.ns))
  const s = values.slice().sort((a, b) => a - b)
  return {
    values, lo: s[0], hi: s[s.length - 1], median: quantile(s, 0.5), p16: quantile(s, 0.16), p84: quantile(s, 0.84),
    mean: mean(values), scatter: sd(values),
    below0: values.filter((v) => v < 0).length, ge3: values.filter((v) => v >= 3).length, ge5: values.filter((v) => v >= 5).length,
  }
})

// ---- the histogram of the rows shown ------------------------------------------------------------
const barWidth = computed(() => (block.value || rows.value < 500 ? 8 : 2))
const bars = computed(() => {
  if (block.value) return data.value.blocks100.bars8.rows[block.value - 1]
  const per = Math.round(barWidth.value / edges.value.width)
  const out = []
  for (let k = 0; k < bins1.value.length; k += per) out.push(bins1.value.slice(k, k + per).reduce((s, v) => s + v, 0))
  return out
})
const yTop = computed(() => {
  const top = Math.max(...bars.value.map((c) => c + Math.sqrt(c)))
  const step = niceStep(top, 4)
  return { top: Math.ceil((top * 1.12) / step) * step, step }
})
const M_LABEL = '*m*(K^−π^+) (MeV/*c*^2)'
const box = usePlotBox()
const ax = useAxis(() => ({
  x: { min: edges.value.lo, max: edges.value.hi, step: 20, minor: 2, label: state.strip ? false : M_LABEL },
  y: { min: 0, max: yTop.value.top, step: yTop.value.step, minor: 2, label: `candidates per ${barWidth.value} MeV/*c*^2` },
  margin: { l: 62 },
}), box)
const points = computed(() => {
  const A = ax.value
  const w = barWidth.value
  return bars.value.map((c, i) => {
    const r = Math.sqrt(c)
    return { i, c, x: A.x(edges.value.lo + (i + 0.5) * w), y: A.y(c), lo: A.y(Math.max(0, c - r)), hi: A.y(c + r) }
  }).filter((p) => p.c > 0)
})
const bands = computed(() => {
  const A = ax.value
  const band = (kind, [lo, hi], text) => ({ kind, x: A.x(lo), w: A.x(hi) - A.x(lo), mid: A.x((lo + hi) / 2), text })
  return [band('sb', sbs.value[0], 'sideband'), band('win', win.value, 'window'), band('sb', sbs.value[1], 'sideband')]
})

// ---- the 915 blocks -----------------------------------------------------------------------------
const stripBins = computed(() => {
  const w = props.showZ ? 0.5 : 4
  const lo = Math.floor(strip.value.lo / w) * w
  const n = Math.max(1, Math.ceil((strip.value.hi - lo) / w + 1e-9))
  const counts = new Array(n).fill(0)
  for (const v of strip.value.values) counts[Math.min(n - 1, Math.floor((v - lo) / w + 1e-9))] += 1
  return { lo, w, counts, hi: lo + n * w }
})
const box2 = usePlotBox()
const ax2 = useAxis(() => {
  const b = stripBins.value
  const top = Math.max(...b.counts)
  const step = niceStep(top, 3)
  return {
    x: { min: b.lo, max: b.hi, step: props.showZ ? 1 : 10, minor: 2, label: props.showZ ? '*z* of a block of 100 rows' : '*N*_{sig} of a block of 100 rows' },
    y: { min: 0, max: Math.ceil((top * 1.08) / step) * step, step, minor: 2, label: 'blocks' },
    margin: { l: 62 },
  }
}, box2)
const stripRects = computed(() => {
  const A = ax2.value
  const b = stripBins.value
  return b.counts.map((c, i) => {
    const x = A.x(b.lo + i * b.w)
    return { i, x, w: A.x(b.lo + (i + 1) * b.w) - x, y: A.y(c), h: A.y(0) - A.y(c) }
  }).filter((r) => r.h > 0)
})
const stripBand = computed(() => ({ x: ax2.value.x(strip.value.p16), w: ax2.value.x(strip.value.p84) - ax2.value.x(strip.value.p16) }))
// the block shown, where one block of 100 rows is shown
const oneBlock = computed(() => block.value > 0 || rows.value === 100)
const stripMark = computed(() => (oneBlock.value ? ax2.value.x(props.showZ ? now.value.z : now.value.ns) : null))

// ---- controls -----------------------------------------------------------------------------------
const stopIndex = computed({
  get: () => stops.value.indexOf(rows.value),
  set: (i) => { state.rows = stops.value[i]; state.block = 0 },
})
const first = computed(() => (block.value ? (block.value - 1) * 100 + 1 : 1))
const last = computed(() => (block.value ? block.value * 100 : rows.value))
const rowsText = computed(() => (block.value ? `${fmt(first.value)} to ${fmt(last.value)}` : `first ${fmt(rows.value)}`))
const shortcuts = computed(() => [100, 200, 1500, total.value].filter((v) => stops.value.includes(v)).map((v) => ({ id: `rows${v}`, label: v === total.value ? 'all' : String(v), rows: v })))
function setRows(id) {
  state.rows = shortcuts.value.find((b) => b.id === id).rows
  state.block = 0
}
function act(id) {
  if (id === 'another') {
    // the block after the one shown; the first 100 rows are block 1
    state.block = block.value ? (block.value % nBlocks.value) + 1 : 2
    state.rows = stops.value[0]
  } else if (id === 'blocks') state.strip = !state.strip
  else if (id === 'pm') state.pm = !state.pm
}

const zText = (z) => fmt(z, { digits: Math.abs(z) < 20 ? 1 : 0 })
const readout = computed(() => {
  const c = now.value
  const out = [
    { label: 'in the two sidebands', value: `${fmt(c.lower)} + ${fmt(c.upper)}` },
    { label: 'seen in the window, *n*', value: fmt(c.n) },
    { label: 'expected, *N*_{bkg}', value: fmt(c.nb, { digits: 1 }) + (state.pm || props.showZ ? ` ± ${fmt(c.nbErr, { digits: 1 })}` : '') },
    { label: 'yield, *N*_{sig}', value: fmt(c.ns, { digits: 1 }) + (state.pm ? ` ± ${fmt(c.nsErr, { digits: 1 })}` : ''), tone: props.showZ ? null : 'accent' },
  ]
  if (props.showZ) out.push({ label: '*z*', value: zText(c.z), tone: 'accent' })
  if (state.strip) {
    const s = strip.value
    if (props.showZ) {
      out.push({ label: `${fmt(nBlocks.value)} blocks: median *z*`, value: fmt(s.median, { digits: 1 }) })
      out.push({ label: 'two in three between', value: `${fmt(s.p16, { digits: 1 })} and ${fmt(s.p84, { digits: 1 })}` })
      out.push({ label: 'at 3 or more, at 5 or more', value: `${fmt(s.ge3)}, ${fmt(s.ge5)}` })
    } else {
      out.push({ label: `${fmt(nBlocks.value)} blocks: *N*_{sig} from, to`, value: `${fmt(s.lo, { digits: 1 })}, ${fmt(s.hi, { digits: 1 })}` })
      out.push({ label: 'mean, scatter', value: `${fmt(s.mean, { digits: 1 })}, ${fmt(s.scatter, { digits: 1 })}` })
      out.push({ label: 'two in three between', value: `${fmt(s.p16, { digits: 1 })} and ${fmt(s.p84, { digits: 1 })}` })
      out.push({ label: 'below zero', value: fmt(s.below0) })
    }
  }
  return out
})
const label = computed(() => (ready.value ? `the mass of rows ${first.value} to ${last.value}: ${now.value.n} in the window, ${fmt(now.value.nb, { digits: 1 })} expected` : ''))
</script>

<template>
  <DemoFrame class="cdc" :ready="ready" side="18rem" :instruction="instruction">
    <template #plot>
      <div class="cdc-stack" :class="{ 'cdc-two': state.strip }">
        <DemoPlot v-slot="{ id }" :box="box" :label="label">
          <template v-if="ax.ready">
            <g :clip-path="`url(#${id})`">
              <rect v-for="(b, i) in bands" :key="'b' + i" :class="`cdc-${b.kind}`" :x="b.x" :y="ax.box.t" :width="b.w" :height="ax.box.h" />
              <g v-for="p in points" :key="p.i">
                <line class="dm-bar" :x1="p.x" :x2="p.x" :y1="p.lo" :y2="p.hi" />
                <circle class="dm-point" :cx="p.x" :cy="p.y" :r="barWidth === 2 ? 2.6 : 3.4" />
              </g>
            </g>
            <text v-for="(b, i) in bands" :key="'t' + i" :class="b.kind === 'win' ? 'cdc-win-text' : 'dm-text-dim'" class="dm-halo" :x="b.mid" :y="ax.box.t + 17" text-anchor="middle">{{ b.text }}</text>
          </template>
          <DemoAxes :axis="ax" :clip="id" />
        </DemoPlot>
        <DemoPlot v-if="state.strip" v-slot="{ id }" :box="box2" :label="`the ${nBlocks} blocks of 100 rows`">
          <template v-if="ax2.ready">
            <g :clip-path="`url(#${id})`">
              <rect class="cdc-sb" :x="stripBand.x" :y="ax2.box.t" :width="stripBand.w" :height="ax2.box.h" />
              <rect v-for="r in stripRects" :key="r.i" class="cdc-bar" :x="r.x" :y="r.y" :width="r.w" :height="r.h" />
              <line v-if="stripMark != null" class="cdc-mark" :x1="stripMark" :x2="stripMark" :y1="ax2.box.t" :y2="ax2.box.b" />
            </g>
          </template>
          <DemoAxes :axis="ax2" :clip="id" />
        </DemoPlot>
      </div>
    </template>
    <template #controls>
      <DemoSlider v-model="stopIndex" label="rows" :min="0" :max="stops.length - 1" :step="1" :text="rowsText" />
      <DemoButtons label="first" :buttons="shortcuts" :active="block ? null : `rows${rows}`" @press="setRows" />
      <DemoButtons :buttons="[{ id: 'another', label: 'another 100 rows' }, { id: 'blocks', label: `all ${nBlocks} blocks` }]" :active="state.strip ? 'blocks' : null" @press="act" />
      <DemoButtons :buttons="[{ id: 'pm', label: '±' }]" :active="state.pm ? 'pm' : null" reset @press="act" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.cdc-stack { display: grid; grid-template-rows: minmax(0, 1fr); gap: 0.45rem; min-width: 0; min-height: 0; }
.cdc-two { grid-template-rows: minmax(0, 1.25fr) minmax(0, 1fr); }
.cdc-win { fill: var(--demo-c1); opacity: 0.16; }
.cdc-sb { fill: var(--dim); opacity: 0.3; }
.cdc-win-text { fill: var(--demo-c1); font-size: var(--fig-tick-label); }
.cdc-bar { fill: color-mix(in srgb, var(--fg) 30%, transparent); stroke: var(--fg); stroke-width: 1; }
.cdc-mark { stroke: var(--demo-c3); stroke-width: 2.2; }
</style>
