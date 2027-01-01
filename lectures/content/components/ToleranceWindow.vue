<!--
  ToleranceWindow — one test, `|result − expected| ≤ tolerance`, run on two
  codes of a mean: the tolerance is moved along a logarithmic axis of the size
  of the difference, and each test passes or fails as it goes.

    <ToleranceWindow src="p12_tolerance" class="fig-fill mt-sm" />

  Props
    src      the data file: expected (the answer as the test writes it, a
             text); codes [{ id, label, result (a text), miss }], the code
             with id "right" being the correct one; last_digit (the last
             digit written of `expected`); presets (tolerances offered as
             buttons; 0 is the `==` of the first test); axis [lo, hi] (log10
             of the two ends of the axis and of the slider)
    step     the slider's step in log10 of the tolerance (0.25)
    syncId   a suffix for a second copy on one slide

  The plot: one logarithmic axis from 10^lo to 10^hi, a mark every power of
  ten, and left of a break in the axis the place of 0. On it the difference
  of each code from the expected value (a dot: the right code in
  --demo-mark, the other in --demo-c2) and, quieter, the last digit written.
  The tolerance, the thing moved, is the vertical line with the round handle
  in --demo-c1: a press or a drag in the plot moves it (in whole steps of the
  slider; onto the 0 left of the break: tolerance 0). Left of it, tinted with
  --demo-c1, the differences that pass; right of it those that fail. --ok and
  --warn only for the words "passes" and "fails" and the verdict. Under the plot the two tests, a card each: its name, "passes" or
  "fails", and its line in numbers.

  What is computed here: a code's difference, |Number(result) −
  Number(expected)| (the file's `miss` is the same number); the tolerance,
  10^(the slider's value), a whole power of ten taken as written (1e-9), or 0
  after "=="; a test passes when difference ≤ tolerance. A size is printed
  with two significant digits: 2.2 × 10⁻¹⁶, 10⁻⁹, 0.35.

  State (shared with the audience's window): eq (true: tolerance 0, the
  opening state) and log (log10 of the tolerance; null at the opening).

  Numbers checked (data2027/p12_tolerance.json; figures/src/data2027/p12_*.py
  writes it; the static figure viz_p12_tolerance shows the same four sizes):
    differences: |1.0474999999999999 − 1.0475| = 2.220446049250313e-16,
      printed 2.2 × 10⁻¹⁶; |1.3966666666666665 − 1.0475| =
      0.3491666666666664, printed 0.35; last digit written 0.0001
    "==" (tolerance 0, the opening state) and the slider's minimum, 10⁻¹⁸:
      both tests fail. 1.8 × 10⁻¹⁶ (slider −15.75): both fail; 3.2 × 10⁻¹⁶
      (−15.5): sum / N passes
    10⁻⁹ (the button, and the slider's middle): sum / N passes,
      sum / (N − 1) fails
    10⁻⁴: no note (not above the last digit); 1.8 × 10⁻⁴ (−3.75): the note
      on the last digit written
    0.32 (−0.5): sum / (N − 1) still fails; 0.56 (−0.25) and 1 (the
      maximum): both pass
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { TICK, linear, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, pow10 } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  step: { type: Number, default: 0.25 },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const state = useDemoSync(`ToleranceWindow${props.syncId}`, { eq: true, log: null })

// ---- the file: the expected value, the two codes, the axis ----
const file = computed(() => {
  const d = data.value
  if (!d?.expected || !Array.isArray(d.codes) || !Array.isArray(d.axis) || d.axis.length !== 2) return null
  const expected = Number(d.expected)
  const codes = d.codes.map((c) => ({ id: c.id, label: c.label, result: c.result, miss: Math.abs(Number(c.result) - expected) }))
  if (!codes.length || codes.some((c) => !(c.miss > 0)) || !(d.last_digit > 0)) return null
  return {
    expected: d.expected,
    codes,
    right: codes.find((c) => c.id === 'right') ?? codes[0],
    last: d.last_digit,
    lastText: fmt(d.last_digit, { digits: (d.expected.split('.')[1] ?? '').length }),
    presets: Array.isArray(d.presets) ? d.presets : [],
    lo: d.axis[0],
    hi: d.axis[1],
  }
})
const ready = computed(() => !!file.value)

// a size with two significant digits: 2.2 × 10⁻¹⁶, 10⁻⁹, 0.35, 0
function sci(v) {
  if (v === 0) return '0'
  const [m, e] = v.toExponential(1).split('e').map(Number)
  if (e >= -2) return m === 1 ? fmt(Number(`1e${e}`)) : fmt(v, { sig: 2 })
  return m === 1 ? pow10(e) : `${fmt(m, { digits: 1 })} × ${pow10(e)}`
}

// ---- the state shown: the tolerance, the two tests ----
const logTol = computed(() => (state.eq || state.log == null ? file.value.lo : state.log))
const tol = computed(() => {
  if (state.eq) return 0
  const k = logTol.value
  return Number.isInteger(k) ? Number(`1e${k}`) : 10 ** k
})
const tolText = computed(() => (state.eq ? '0 (==)' : sci(tol.value)))
const tests = computed(() => file.value.codes.map((c) => {
  const pass = c.miss <= tol.value
  return {
    id: c.id,
    label: c.label,
    pass,
    name: `test(${c.label})`,
    abs: `|${c.result} − ${file.value.expected}|`,
    size: sci(c.miss),
    rel: `${pass ? '≤' : '>'} ${sci(tol.value)}`,
    log: Math.log10(c.miss),
  }
}))
const passes = computed(() => tests.value.filter((t) => t.pass).length)
const verdict = computed(() => {
  const f = file.value
  const right = tests.value.find((t) => t.id === f.right.id)
  const others = tests.value.filter((t) => t !== right)
  if (!right.pass) return { tone: 'warn', text: `The right code fails: its difference, ${right.size}, is above the tolerance.` }
  if (others.every((t) => t.pass)) return { tone: 'warn', text: 'Both pass: the test stops nothing.' }
  return {
    tone: 'ok',
    text: 'The right code passes; the wrong one is stopped.',
    note: tol.value > f.last ? `Above ${f.lastText}, the last digit written: the test lets through a miss that the number ${f.expected} would show.` : '',
  }
})

function setLog(v) {
  state.log = v
  state.eq = false
}
function setZero() {
  state.eq = true
  state.log = null
}

// ---- the plot: one axis, px of the plot's box ----
const box = usePlotBox()
const g = computed(() => {
  const f = file.value
  const { w, h } = box
  if (!f || !(w > 0 && h > 0)) return null
  const zero = 34                       // the place of 0, left of the break
  const l = zero + 36                   // 10^lo
  const r = w - 52                      // 10^hi
  const b = h - 46                      // the axis
  const X = linear(f.lo, f.hi, l, r)
  const at = (log) => Math.round(10 * Math.min(r, Math.max(l, X(log)))) / 10
  const knob = 37
  const top = Math.round(knob + 0.4 * (b - knob))          // the dots of the two codes
  const low = Math.round(top + 0.5 * (b - top))            // the last digit written
  const ticks = []
  for (let k = Math.ceil(f.lo); k <= Math.floor(f.hi); k++) ticks.push({ k, x: at(k), text: (Math.floor(f.hi) - k) % 3 === 0 ? pow10(k) : '' })
  const xT = state.eq ? zero : at(logTol.value)
  return {
    w, h, zero, l, r, b, X, knob, top, low, xT,
    ticks,
    tickPath: `M${zero} ${b}v${-TICK.major}` + ticks.map((t) => `M${t.x} ${b}v${-TICK.major}`).join(''),
    axisPath: `M${zero - 12} ${b}H${zero + 12}M${l - 12} ${b}H${r + 16}`,
    breakPath: [15, 21].map((d) => `M${zero + d - 2} ${b + 5}l4 -10`).join(''),
    tolLabelX: Math.min(w - 76, Math.max(76, xT)),
    // a label near the tolerance line moves to the side away from it
    codes: tests.value.map((t) => {
      const x = at(t.log)
      const near = Math.abs(x - xT) < 64
      return { ...t, x, tx: near ? x + (xT >= x ? -8 : 8) : x, anchor: near ? (xT >= x ? 'end' : 'start') : 'middle' }
    }),
    last: { x: at(Math.log10(f.last)), text: f.lastText },
  }
})
function pick(p) {
  const G = g.value
  if (!G) return
  if (p.x < (G.zero + G.l) / 2) { setZero(); return }
  const f = file.value
  const raw = G.X.inv(Math.min(G.r, Math.max(G.l, p.x)))
  const n = Math.round((raw - f.lo) / props.step)
  setLog(Number(Math.min(f.hi, f.lo + n * props.step).toPrecision(12)))
}

// ---- controls and readout ----
const presetId = (v) => (v === 0 ? 'eq' : String(v))
const buttons = computed(() => file.value.presets.map((v) => ({ id: presetId(v), label: v === 0 ? '==' : sci(v) })))
const active = computed(() => {
  if (state.eq) return 'eq'
  const p = file.value.presets.find((v) => v > 0 && Math.abs(Math.log10(v) - logTol.value) < 1e-9)
  return p == null ? null : presetId(p)
})
function press(id) {
  if (id === 'eq') { setZero(); return }
  const v = file.value.presets.find((x) => presetId(x) === id)
  if (v > 0) setLog(Number(Math.log10(v).toPrecision(12)))
}
const rows = computed(() => [
  { label: 'passes', value: `${fmt(passes.value)} of ${fmt(tests.value.length)}` },
])
const label = computed(() => (ready.value
  ? `The size of the difference on a logarithmic axis; tolerance ${tolText.value}: ${passes.value} of ${tests.value.length} tests pass`
  : ''))
</script>

<template>
  <DemoFrame class="tw" :ready="ready" side="15.5rem" instruction="Drag the tolerance; find where only the right code passes.">
    <template #plot>
      <div class="tw-main">
        <DemoPlot :box="box" interactive :label="label" @press="pick" @drag="pick">
          <g v-if="g">
            <rect v-if="!state.eq" class="tw-zone-pass" x="0" y="0" :width="g.xT" :height="g.b" />
            <rect class="tw-zone-fail" :x="state.eq ? 0 : g.xT" y="0" :width="state.eq ? g.w : g.w - g.xT" :height="g.b" />
            <line class="tw-tol" :x1="g.xT" :x2="g.xT" :y1="g.knob" :y2="g.b" />

            <line class="tw-stem tw-stem-quiet" :x1="g.last.x" :x2="g.last.x" :y1="g.low" :y2="g.b" />
            <circle class="dm-dot-open" :cx="g.last.x" :cy="g.low" r="4" />
            <text class="tw-text tw-quiet dm-halo" :x="g.last.x" :y="g.low - 30" text-anchor="middle">last digit written</text>
            <text class="tw-text tw-quiet dm-halo" :x="g.last.x" :y="g.low - 12" text-anchor="middle">{{ g.last.text }}</text>

            <template v-for="c in g.codes" :key="c.id">
              <line class="tw-stem" :class="c.id === file.right.id ? 'tw-right' : 'tw-other'" :x1="c.x" :x2="c.x" :y1="g.top" :y2="g.b" />
              <circle class="tw-dot" :class="c.id === file.right.id ? 'tw-right' : 'tw-other'" :cx="c.x" :cy="g.top" r="5.5" />
              <text class="tw-text dm-halo" :x="c.tx" :y="g.top - 30" :text-anchor="c.anchor">{{ c.label }}</text>
              <text class="tw-text dm-halo" :x="c.tx" :y="g.top - 12" :text-anchor="c.anchor">{{ c.size }}</text>
            </template>

            <text v-if="!state.eq" class="tw-word tw-word-pass dm-halo" :x="g.xT - 13" :y="g.knob" dy="0.34em" text-anchor="end">passes</text>
            <text class="tw-word tw-word-fail dm-halo" :x="g.xT + 13" :y="g.knob" dy="0.34em" text-anchor="start">fails</text>
            <circle class="tw-knob dm-grab" :cx="g.xT" :cy="g.knob" r="7" />
            <text class="tw-text dm-halo" :x="g.tolLabelX" :y="18" text-anchor="middle">tolerance {{ tolText }}</text>

            <path class="ixf-ticks" :d="g.axisPath" />
            <path class="ixf-ticks" :d="g.breakPath" />
            <path class="ixf-ticks" :d="g.tickPath" />
            <text class="ixf-tl" :x="g.zero" :y="g.b + TICK.pad + 11" text-anchor="middle">0</text>
            <template v-for="t in g.ticks" :key="t.k">
              <text v-if="t.text" class="ixf-tl" :x="t.x" :y="g.b + TICK.pad + 11" text-anchor="middle">{{ t.text }}</text>
            </template>
            <text class="ixf-label" :x="(g.l + g.r) / 2" :y="g.h - 7" text-anchor="middle">size of the difference (°C)</text>
          </g>
        </DemoPlot>
        <div class="tw-tests">
          <div v-for="t in tests" :key="t.id" class="tw-test">
            <div class="tw-head">
              <span class="tw-name"><i class="tw-light" :class="t.id === file.right.id ? 'tw-light-right' : 'tw-light-other'" /><code>{{ t.name }}</code></span>
              <span :class="t.pass ? 'tw-ok' : 'tw-warn'">{{ t.pass ? 'passes' : 'fails' }}</span>
            </div>
            <div class="tw-num">{{ t.abs }}</div>
            <div class="tw-num">= {{ t.size }} <span :class="t.pass ? 'tw-ok' : 'tw-warn'">{{ t.rel }}</span></div>
          </div>
        </div>
      </div>
    </template>
    <template #controls>
      <DemoSlider :model-value="logTol" label="tolerance (°C)" :min="file.lo" :max="file.hi" :step="step" :text="tolText" @update:model-value="setLog" />
      <DemoButtons :buttons="buttons" :active="active" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="rows">
        <div class="tw-says" :class="verdict.tone === 'ok' ? 'tw-ok' : 'tw-warn'">{{ verdict.text }}</div>
        <div v-if="verdict.note" class="tw-note">{{ verdict.note }}</div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.tw-main { display: grid; grid-template-rows: minmax(0, 1fr) auto; gap: 0.5rem; min-width: 0; min-height: 0; }

.tw-zone-pass { fill: color-mix(in srgb, var(--demo-c1) 12%, var(--bg)); stroke: none; }
.tw-zone-fail { fill: none; stroke: none; }
.tw-tol { stroke: var(--demo-c1); stroke-width: 2; }
.tw-knob { fill: var(--demo-c1); stroke: var(--bg); stroke-width: 1.5; }
.tw-stem { stroke-width: 1.7; }
.tw-stem.tw-right { stroke: var(--demo-mark); }
.tw-stem.tw-other { stroke: var(--demo-c2); }
.tw-stem-quiet { stroke: var(--dim); stroke-width: 1; stroke-dasharray: 4 4; }
.tw-dot { stroke: var(--bg); stroke-width: 1.5; }
.tw-dot.tw-right { fill: var(--demo-mark); }
.tw-dot.tw-other { fill: var(--demo-c2); }
.tw-text { fill: var(--fg); font-size: var(--fig-tick-label); }
.tw-quiet { fill: var(--dim); }
.tw-word { font-size: var(--fig-axis-label); }
.tw-word-pass { fill: var(--fg-2); }
.tw-word-fail { fill: var(--dim); }

.tw-tests { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0.5rem; min-width: 0; }
.tw-test {
  border: 1px solid var(--hair-strong);
  border-radius: 6px;
  background: var(--panel);
  padding: 0.3rem 0.7rem;
  font-size: 0.9rem;
  line-height: 1.35;
  white-space: nowrap;
  min-width: 0;
}
.tw-head { display: flex; align-items: baseline; justify-content: space-between; gap: 0.6rem; }
.tw-name { display: inline-flex; align-items: baseline; gap: 0.45rem; }
.tw-name code { font-family: var(--font-mono); font-size: 0.9rem; color: var(--fg); background: none; border: none; padding: 0; }
.tw-light { display: inline-block; width: 0.6rem; height: 0.6rem; border-radius: 50%; }
.tw-light-right { background: var(--demo-mark); }
.tw-light-other { background: var(--demo-c2); }
.tw-num { color: var(--fg); }
.tw-ok { color: var(--ok); }
.tw-warn { color: var(--warn); }

.tw-says { line-height: 1.25; margin-top: 0.3rem; }
.tw-note { color: var(--dim); font-size: 0.85rem; line-height: 1.25; margin-top: 0.3rem; }
</style>
