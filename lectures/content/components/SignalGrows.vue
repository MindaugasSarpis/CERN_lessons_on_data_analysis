<!--
  SignalGrows — Lecture 10's main moment: the rows of the LHCb file arrive,
  the K⁻π⁺ mass fills in, and the count in the window, the background
  expected from the sidebands, the yield and z grow with them. Then the same
  rows again for a window with no D⁰ in it.

    ---
    class: demo
    clicks: 10
    ---
    <SignalGrows src="p11_moment" class="fig-fill" />

  The lecturer sets the pace: every click (→, or the button "more rows")
  brings the next stop, and the rows between the two stops arrive in about
  a second. It opens on the first stop, so its numbers are never empty:
  clicks 0–9: the first 20, 50, 70, 100, 200, 500, 1500, 5000 and 20 000
  rows, then all 91 583, in the window 1841–1889 MeV/c²; click 10: the window 1899–1909 MeV/c² (sidebands
  1894–1899 and 1909–1914), all rows arriving again in about five seconds,
  the D⁰ window's z kept in grey. The state is Slidev's click, so presenter
  and audience show the same; the buttons move the click.

  Upper plot: the counts of the rows so far in bins of 4 MeV/c², each ± √n,
  the window and its sidebands as bands, named above the frame. The dashed
  line in the background's colour is the expected background as a level,
  N_bkg × 4 ÷ (the window's width) per bin (the mean count of a sideband
  bin), with the ± of N_bkg as a band inside the window: the peak is read
  above it. Lower plot: z after every row from the 10th on (every row to
  300, then 300 steps of equal ratio), against the number of rows on a
  logarithmic axis, with z = 3 and z = 5 as dashed lines and a mark at every
  stop passed; at all rows, the curve 80.2 × √(rows ÷ 91 583).

  What is read first: z (the largest number, in the accent), then the rows
  read, n and N_bkg ± its ± (N_bkg in the colour of its line, on a line of
  its own: 33 376.8 ± 200.1 is as wide as the column); the sidebands and
  the yield are smaller. The buttons stand at the foot of the column: the
  lecturer paces with →. Type: 0.95rem labels, 1.2rem, 1.75rem and 3.5rem
  numbers.

  Every number is the file's (figures/src/data2027/p11_moment.py):
    rows     n       S          N_bkg ± its ±     N_sig      z
    20       12      2 + 6      9.6 ± 3.4         2.4        0.5
    50       34      5 + 8      15.6 ± 4.3        18.4       3.1
    70       43      9 + 13     26.4 ± 5.6        16.6       2.2
    100      57      17 + 17    40.8 ± 7.0        16.2       1.7
    200      120     33 + 28    73.2 ± 9.4        46.8       3.7
    500      307     84 + 67    181.2 ± 14.7      125.8      6.3
    1500     895     260 + 197  548.4 ± 25.7      346.6      10.0
    5000     3034    785 + 706  1789.2 ± 46.3     1244.8     19.8
    20 000   12 151  3187+2853  7248.0 ± 93.3     4903.0     38.8
    91 583   55 112  14 496 + 13 318   33 376.8 ± 200.1   21 735.2   80
    no D⁰, all rows: 6725 in 1899–1909, 3343 + 3250, 6593.0 ± 81.2, 132.0, z 1.1;
      its z from row 10 on stays between −1.6 and +1.3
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
  instruction: { type: String, default: 'Press → for more rows.' },
})

const data = useData(() => props.src)
const ready = computed(() => !!data.value?.hist)
const { $clicks, $nav, $page, $renderContext } = useSlideContext()

const LAST = 11
const FROM = 10          // the lower plot starts at row 10
// the stop shown: Slidev's click + 1 (stop 0, no rows, is never shown: the demo opens on 20 rows)
const step = computed(() => Math.max(1, Math.min(LAST, ($clicks?.value ?? 0) + 1)))
const total = computed(() => data.value.rows)
const rowsAt = (s) => (s <= 0 ? 0 : s >= 10 ? total.value : data.value.stops[s - 1])
const mode = computed(() => (step.value === LAST ? 'empty' : 'd0'))
const region = computed(() => data.value[mode.value])

// ---- the rows shown: a stop, or on the way to it ------------------------------------------------
const shown = ref(0)
let raf = 0
const live = () => {
  const ctx = $renderContext?.value
  const reduced = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  return (ctx === 'slide' || ctx === 'presenter') && !reduced
}
function stop() { if (raf) cancelAnimationFrame(raf); raf = 0 }
function run(from, to, ms, even = false) {
  stop()
  const t0 = performance.now()
  const l0 = Math.log(Math.max(from, 1))
  const l1 = Math.log(to)
  const tick = (t) => {
    const u = Math.min(1, (t - t0) / ms)
    const e = even ? u : 1 - (1 - u) ** 2
    shown.value = u >= 1 ? to : from < 1 ? Math.round(to * e) : Math.round(Math.exp(l0 + (l1 - l0) * e))
    raf = u < 1 ? requestAnimationFrame(tick) : 0
  }
  raf = requestAnimationFrame(tick)
}
watch([step, ready], ([s, ok], [old]) => {
  if (!ok) return
  const to = rowsAt(s)
  if (!live() || old == null || s !== old + 1) { stop(); shown.value = to; return }
  if (s === LAST) return run(FROM, to, 5200, true)   // from row 10 on, as the lower plot's axis
  const from = rowsAt(old)
  run(from, to, Math.min(2400, 1000 + 700 * Math.log10(to / Math.max(from, 1))))
}, { immediate: true })
onBeforeUnmount(stop)

// the checkpoint at or below the rows shown
const ci = computed(() => {
  const c = data.value.checkpoints
  if (shown.value < 1) return -1
  let lo = 0, hi = c.length - 1
  while (lo < hi) { const mid = (lo + hi + 1) >> 1; if (c[mid] <= shown.value) lo = mid; else hi = mid - 1 }
  return lo
})
const rows = computed(() => (ci.value < 0 ? 0 : data.value.checkpoints[ci.value]))

function zOf([lower, n, upper], k) {
  const S = lower + upper
  const nb = k * S
  const nbErr = k * Math.sqrt(S)
  return { lower, upper, n, nb, nbErr, ns: n - nb, z: S > 0 ? (n - nb) / Math.sqrt(nb + nbErr * nbErr) : null }
}
const now = computed(() => (ci.value < 0 ? null : zOf(region.value.counts[ci.value], region.value.factor)))

// ---- the mass histogram ------------------------------------------------------------------------
const e = computed(() => data.value.edges)
const bars = computed(() => (ci.value < 0 ? [] : data.value.hist[ci.value]))
const LADDER = [5, 10, 20, 40, 60, 100, 200, 400, 600, 1000, 2000, 4000, 6000, 8000, 10000, 20000]
const yTop = computed(() => {
  const top = Math.max(0, ...bars.value.map((c) => c + Math.sqrt(c))) * 1.04
  return LADDER.find((v) => v >= top) ?? 20000
})
const box = usePlotBox()
const ax = useAxis(() => ({
  x: { min: e.value.lo, max: e.value.hi, step: 20, minor: 4, label: '*m*(K^−π^+) (MeV/*c*^2)' },
  y: { min: 0, max: yTop.value, ticks: [0, yTop.value / 2, yTop.value], minor: 5, label: 'rows per 4 MeV/*c*^2' },
  margin: { l: 66, b: 44, t: 24 },
}), box)
const points = computed(() => {
  const A = ax.value
  const w = e.value.width
  return bars.value.map((c, i) => {
    const r = Math.sqrt(c)
    return { i, c, x: A.x(e.value.lo + (i + 0.5) * w), y: A.y(c), lo: A.y(Math.max(0, c - r)), hi: A.y(c + r) }
  }).filter((p) => p.c > 0)
})
const bands = computed(() => {
  const A = ax.value
  const r = region.value.regions
  const band = (kind, [lo, hi]) => ({ kind, x: A.x(lo), w: A.x(hi) - A.x(lo), mid: A.x((lo + hi) / 2) })
  return [band('sb', r.lower), band('win', r.window), band('sb', r.upper)]
})
// the names above the frame: the window with its range, the sidebands where they are wide enough
const names = computed(() => {
  const A = ax.value
  const [lo, win, up] = bands.value
  const half = 3.4 * windowText.value.replace(/[*^_{}]/g, '').length      // about half the name's width, px
  const out = [{ kind: 'win', text: windowText.value, x: Math.min(A.box.r - half, Math.max(A.box.l + half, win.mid)) }]
  if (lo.w >= 60) out.push({ kind: 'sb', text: 'sideband', x: lo.mid }, { kind: 'sb', text: 'sideband', x: up.mid })
  return out
})
// the expected background as a level: N_bkg spread over the window's bins
const level = computed(() => {
  const c = now.value
  if (!c || c.lower + c.upper === 0) return null
  const A = ax.value
  const r = region.value.regions
  const perBin = e.value.width / (r.window[1] - r.window[0])
  return {
    x1: A.x(r.lower[0]), x2: A.x(r.upper[1]), y: A.y(c.nb * perBin),
    wx: A.x(r.window[0]), ww: A.x(r.window[1]) - A.x(r.window[0]),
    top: A.y((c.nb + c.nbErr) * perBin), h: A.y((c.nb - c.nbErr) * perBin) - A.y((c.nb + c.nbErr) * perBin),
  }
})

// ---- z against the rows ------------------------------------------------------------------------
function trace(which, upto) {
  const c = data.value.checkpoints
  const reg = data.value[which]
  const out = []
  for (let i = 0; i < c.length && c[i] <= upto; i++) {
    if (c[i] < FROM) continue
    const z = zOf(reg.counts[i], reg.factor).z
    if (z != null) out.push([c[i], z])
  }
  return out
}
const zMax = computed(() => {
  if (mode.value === 'empty') return 6
  const m = Math.max(0, ...trace('d0', rows.value).map(([, z]) => z))
  return [6, 12, 25, 50, 100].find((v) => v >= m * 1.1) ?? 100
})
const zMin = computed(() => (zMax.value <= 12 ? -2 : zMax.value <= 25 ? -5 : -10))
const box2 = usePlotBox()
const ax2 = useAxis(() => ({
  x: { min: FROM, max: 1e5, log: true, label: 'rows read' },
  y: { min: zMin.value, max: zMax.value, step: zMax.value <= 6 ? 2 : zMax.value <= 12 ? 4 : zMax.value <= 25 ? 10 : zMax.value <= 50 ? 20 : 50, minor: zMax.value <= 25 ? 2 : 5, label: '*z*' },
  margin: { l: 66, b: 44 },
}), box2)
const pathOf = (pts) => {
  const A = ax2.value
  return pts.map(([r, z], i) => `${i ? 'L' : 'M'}${A.x(r).toFixed(1)},${A.y(z).toFixed(1)}`).join('')
}
const d0Path = computed(() => pathOf(trace('d0', mode.value === 'empty' ? total.value : rows.value)))
const emptyPath = computed(() => (mode.value === 'empty' ? pathOf(trace('empty', rows.value)) : ''))
const head = computed(() => {
  const pts = trace(mode.value, rows.value)
  if (!pts.length) return null
  const [r, z] = pts[pts.length - 1]
  return { x: ax2.value.x(r), y: ax2.value.y(Math.max(zMin.value, Math.min(zMax.value, z))) }
})
const refLines = computed(() => [3, 5].filter((z) => z < zMax.value).map((z) => ({ z, y: ax2.value.y(z) })))
// their names at the right end, under each line; one name for both where they lie close
const refNames = computed(() => {
  const r = refLines.value
  // with no D⁰ the trace runs low to the right edge: the names end at 40 000 rows, clear of it and its head
  const at = { x: mode.value === 'empty' ? ax2.value.x(40000) : ax2.value.box.r - 8, anchor: 'end' }
  if (r.length === 2 && r[0].y - r[1].y < 16) return [{ text: 'z = 3 and 5', y: r[1].y - 6, ...at }]
  return r.map((l) => ({ text: `z = ${l.z}`, y: l.y + 14, ...at }))
})
// a mark on the trace at every stop passed
const passed = computed(() => {
  if (mode.value === 'empty') return []
  const c = data.value.checkpoints
  return data.value.stops.filter((r) => r <= rows.value && r >= FROM).map((r) => {
    const z = zOf(data.value.d0.counts[c.indexOf(r)], data.value.d0.factor).z
    return { r, x: ax2.value.x(r), y: ax2.value.y(z) }
  })
})
const rootCurve = computed(() => {
  if (step.value !== 10 || rows.value !== total.value) return ''
  const zAll = zOf(data.value.d0.counts[data.value.checkpoints.length - 1], data.value.d0.factor).z
  const pts = []
  for (let l = Math.log10(FROM); l <= Math.log10(total.value) + 1e-9; l += 0.02) {
    const r = Math.min(total.value, 10 ** l)
    pts.push([r, zAll * Math.sqrt(r / total.value)])
  }
  return pathOf(pts)
})

// ---- the numbers -------------------------------------------------------------------------------
const one = (v) => fmt(v, { digits: 1 })
const windowText = computed(() => {
  const [a, b] = region.value.regions.window
  return mode.value === 'empty' ? `window ${fmt(a)}–${fmt(b)} MeV/*c*^2, no D^0` : `window ${fmt(a)}–${fmt(b)} MeV/*c*^2`
})
const lines = computed(() => {
  const c = now.value
  const dash = '–'
  return [
    { label: 'rows read', value: fmt(rows.value), key: true },
    { label: 'seen in the window, *n*', value: c ? fmt(c.n) : dash, key: true },
    { label: 'expected, *N*_{bkg}', value: c ? `${one(c.nb)} ± ${one(c.nbErr)}` : dash, key: true, stack: true, tone: 'bkg', rule: true },
    { label: 'in the sidebands', value: c ? `${fmt(c.lower)} + ${fmt(c.upper)}` : dash },
    { label: 'yield, *N*_{sig}', value: c ? one(c.ns) : dash },
  ]
})
const zText = computed(() => {
  const z = now.value?.z
  return z == null ? '–' : fmt(z, { digits: Math.abs(z) < 20 ? 1 : 0 })
})

// ---- buttons: they move Slidev's click, so every window follows ---------------------------------
const go = (k) => $nav?.value?.go($page.value, Math.max(1, Math.min(LAST, k)) - 1)
function press(id) {
  if (id === 'more') go(Math.min(10, step.value + 1))
  else if (id === 'all') go(10)
  else if (id === 'empty') go(LAST)
}
const label = computed(() => (ready.value ? `the mass of the first ${rows.value} rows of the file, ${windowText.value}` : ''))
</script>

<template>
  <DemoFrame class="sgr" :ready="ready" side="17.5rem" :instruction="instruction">
    <template #plot>
      <div class="sgr-stack">
        <DemoPlot v-slot="{ id }" :box="box" :label="label" plain>
          <template v-if="ax.ready">
            <g :clip-path="`url(#${id})`">
              <rect v-for="(b, i) in bands" :key="'b' + i" :class="`sgr-${b.kind}`" :x="b.x" :y="ax.box.t" :width="b.w" :height="ax.box.h" />
              <template v-if="level">
                <rect class="sgr-level-band" :x="level.wx" :y="level.top" :width="level.ww" :height="level.h" />
                <line class="sgr-level" :x1="level.x1" :x2="level.x2" :y1="level.y" :y2="level.y" />
              </template>
              <g v-for="p in points" :key="p.i">
                <line class="dm-bar" :x1="p.x" :x2="p.x" :y1="p.lo" :y2="p.hi" />
                <circle class="dm-point" :cx="p.x" :cy="p.y" r="3.4" />
              </g>
            </g>
            <text v-for="(t, i) in names" :key="'t' + i" :class="t.kind === 'win' ? 'sgr-win-text' : 'dm-text-dim'" :x="t.x" :y="ax.box.t - 8" text-anchor="middle"><DemoSym svg :text="t.text" :size="13.75" /></text>
          </template>
          <DemoAxes :axis="ax" :clip="id" />
        </DemoPlot>
        <DemoPlot v-slot="{ id }" :box="box2" label="z against the number of rows read" plain>
          <template v-if="ax2.ready">
            <g :clip-path="`url(#${id})`">
              <line v-for="r in refLines" :key="r.z" class="dm-ref" :x1="ax2.box.l" :x2="ax2.box.r" :y1="r.y" :y2="r.y" />
              <line class="dm-ref-solid" :x1="ax2.box.l" :x2="ax2.box.r" :y1="ax2.y(0)" :y2="ax2.y(0)" />
              <path v-if="rootCurve" class="sgr-root" :d="rootCurve" />
              <path :class="mode === 'empty' ? 'sgr-trace-old' : 'dm-line'" :d="d0Path" />
              <path v-if="emptyPath" class="dm-line" :d="emptyPath" />
              <circle v-for="s in passed" :key="s.r" class="sgr-stop" :cx="s.x" :cy="s.y" r="2.8" />
              <circle v-if="head" class="dm-dot" :cx="head.x" :cy="head.y" r="5" />
            </g>
            <text v-for="r in refNames" :key="r.text" class="dm-text-dim dm-halo" :x="r.x" :y="r.y" :text-anchor="r.anchor">{{ r.text }}</text>
            <text v-if="rootCurve" class="sgr-root-text dm-halo" :x="ax2.x(9000)" :y="ax2.y(52)" text-anchor="end">80.2 × √(rows ÷ 91 583)</text>
            <text v-if="mode === 'empty'" class="dm-text-dim dm-halo" :x="ax2.x(520)" :y="ax2.y(4) + 4.5">D⁰ window</text>
          </template>
          <DemoAxes :axis="ax2" :clip="id" />
        </DemoPlot>
      </div>
    </template>
    <template #controls>
      <DemoButtons :buttons="[{ id: 'more', label: 'more rows', disabled: step >= 10 }, { id: 'all', label: 'all rows' }]" :active="step === 10 ? 'all' : null" @press="press" />
      <DemoButtons :buttons="[{ id: 'empty', label: 'window with no D^0' }]" :active="mode === 'empty' ? 'empty' : null" reset @press="press" @reset="go(0)" />
    </template>
    <template #readout>
      <div class="sgr-readout">
        <div class="sgr-z">
          <span class="sgr-z-label"><span class="dm-i">z</span></span>
          <span class="sgr-z-value">{{ zText }}</span>
        </div>
        <div v-for="(l, i) in lines" :key="i" class="sgr-line" :class="{ 'sgr-key': l.key, 'sgr-over': l.stack, 'sgr-rule': l.rule, [`sgr-${l.tone}`]: l.tone }">
          <span class="sgr-label"><DemoSym :text="l.label" /></span>
          <span class="sgr-value"><DemoSym :text="l.value" /></span>
        </div>
      </div>
    </template>
  </DemoFrame>
</template>

<style scoped>
.sgr-stack { display: grid; grid-template-rows: minmax(0, 1.6fr) minmax(0, 1fr); gap: 0.35rem; min-width: 0; min-height: 0; }
.sgr-win { fill: var(--demo-c1); opacity: 0.15; }
.sgr-sb { fill: var(--dim); opacity: 0.26; }
.sgr-win-text { fill: var(--demo-c1); font-size: var(--fig-tick-label); }
.sgr-level { stroke: var(--demo-c2); stroke-width: 1.8; stroke-dasharray: 7 4; }
.sgr-level-band { fill: var(--demo-c2); opacity: 0.22; }
.sgr-stop { fill: var(--fg); stroke: var(--bg); stroke-width: 1.2; }
.sgr-trace-old { fill: none; stroke: var(--dim); stroke-width: 1.6; opacity: 0.7; }
.sgr-root { fill: none; stroke: var(--fg-2); stroke-width: 1.3; stroke-dasharray: 5 4; }
.sgr-root-text { fill: var(--fg-2); font-size: var(--fig-tick-label); }

/* The column: the numbers first, z the largest; the buttons at its foot. */
.sgr :deep(.demo-side) { justify-content: space-between; }
.sgr :deep(.demo-readouts) { order: 1; flex: 0 1 auto; }
.sgr :deep(.demo-controls) { order: 2; gap: 0.3rem; }
.sgr-readout { display: flex; flex-direction: column; gap: 0.15rem; }
.sgr-z { display: flex; justify-content: space-between; align-items: baseline; padding-bottom: 0.4rem; margin-bottom: 0.3rem; border-bottom: 1px solid var(--hair-strong); }
.sgr-z-label { font-size: 1.75rem; color: var(--fg); }
.sgr-z-value { font-size: 3.5rem; line-height: 0.95; color: var(--demo-c1); font-variant-numeric: tabular-nums; }
.sgr-line { display: flex; justify-content: space-between; align-items: baseline; gap: 0.5rem; }
.sgr-label { color: var(--dim); font-size: 0.95rem; line-height: 1.2; white-space: nowrap; }
.sgr-label :deep(.dm-i) { color: var(--fg); }
.sgr-value { font-size: 1.2rem; line-height: 1.2; color: var(--fg); white-space: nowrap; }
.sgr-key .sgr-value { font-size: 1.75rem; line-height: 1.1; }
.sgr-over { flex-direction: column; align-items: stretch; gap: 0; margin-top: 0.1rem; }
.sgr-over .sgr-value { text-align: right; line-height: 1; }
.sgr-rule { padding-bottom: 0.45rem; margin-bottom: 0.3rem; border-bottom: 1px solid var(--hair); }
.sgr-bkg .sgr-value { color: var(--demo-c2); }
</style>
