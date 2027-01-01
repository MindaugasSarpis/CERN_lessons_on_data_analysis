<!--
  KnownAnswerTests — four tests with a known answer, run on a trend function
  in which one mistake can be planted: which tests catch which mistake.

    <KnownAnswerTests src="p12_tests" class="fig-fill mt-sm" />

  Props
    src      the data file: tolerance; tests.<name> { years, values, expected,
             words }; gistemp_1961_1990 (the real series, one value for each
             of `years`); gistemp_period; table (the data script's own run of
             the same methods, for checking)
    mistake  the method chosen at the opening: "none", "per_year",
             "no_constant", "position"
    syncId   a suffix for a second copy on one slide

  The function: trend(years, values), the slope of the least-squares line
  times 10, in °C per decade. The three planted mistakes, each one line:
    per_year     the factor 10 left out: the slope per year
    no_constant  no constant term: the line is made to pass through 0 in the
                 first year, slope = Σ(x − x₀) y ÷ Σ(x − x₀)²
    position     the position in the list, 0, 1, 2, …, used as the year
  A test passes when |returned − known answer| ≤ tolerance. The methods are
  computed here, with the arithmetic of the data script; a returned value is
  printed with two decimals, three when the third is not 0.

  Top: the function, and the planted line in --warn. Under it the four tests:
  the input as a small plot (value against year, from 0 at the foot) and in
  words, the known answer, the value returned, "pass" in --ok or "fail" in
  --warn. At the side: how many pass, and what the function returns on the
  real series.

  Numbers checked (data2027/p12_tests.json, its `table`; brief P12, section 4):
    no mistake     0.20, 0.00, 0.20, 0.20    passes 4 of 4    on GISTEMP 0.2021
    per_year       0.02, 0.00, 0.02, 0.02    1 of 4           0.0202
    no_constant    0.20, 0.135, 0.227, 0.20  2 of 4           0.1556
    position       0.20, 0.00, 0.20, 0.205   3 of 4           0.2021
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { lineFit } from 'slidev-addon-course/demo/fits.js'

const props = defineProps({
  src: { type: String, required: true },
  mistake: { type: String, default: 'none' },
  syncId: { type: String, default: '' },
})

// ---- the function and its three planted mistakes ----
const trend = (years, values) => 10 * lineFit(years, values).a
const METHODS = {
  none: {
    label: 'no mistake',
    run: trend,
    code: 'return 10 * sxy / sxx',
    words: 'the slope of the fitted line, times 10',
  },
  per_year: {
    label: 'per year, not per decade',
    run: (years, values) => trend(years, values) / 10,
    code: 'return sxy / sxx',
    words: 'the factor 10 left out: °C per year',
  },
  no_constant: {
    label: 'no constant term',
    run: (years, values) => {
      const x0 = years[0]
      let top = 0
      let bottom = 0
      years.forEach((x, i) => { top += (x - x0) * values[i]; bottom += (x - x0) ** 2 })
      return (10 * top) / bottom
    },
    code: 'x_mean, y_mean = years[0], 0',
    words: 'the line forced through 0 in the first year',
  },
  position: {
    label: 'position used as the year',
    run: (years, values) => trend(values.map((_, i) => i), values),
    code: 'years = list(range(len(values)))',
    words: 'the place in the list, not the year',
  },
}
const ids = Object.keys(METHODS)

const data = useData(() => props.src)
const ready = computed(() => !!data.value?.tests && Array.isArray(data.value.gistemp_1961_1990))
const state = useDemoSync(`KnownAnswerTests${props.syncId}`, { mistake: ids.includes(props.mistake) ? props.mistake : 'none' })
const method = computed(() => METHODS[state.mistake] ?? METHODS.none)
const planted = computed(() => state.mistake !== 'none')

// a returned value: two decimals, three when the third is not 0
const shown = (v) => fmt(v, { digits: 3, trim: 2 })
const tests = computed(() => {
  const d = data.value
  const list = Object.values(d.tests)
  const top = Math.max(...list.flatMap((t) => t.values))
  const first = Math.min(...list.flatMap((t) => t.years))
  const last = Math.max(...list.flatMap((t) => t.years))
  return list.map((t, k) => {
    const returned = method.value.run(t.years, t.values)
    // the small plot: 84 × 30, the value from 0 at the foot; a missing year breaks the line
    const px = (yr) => 2 + (80 * (yr - first)) / (last - first)
    const py = (v) => 27 - (24 * v) / top
    let path = ''
    const gaps = []
    t.years.forEach((yr, i) => {
      const jump = i > 0 && yr - t.years[i - 1] > 1
      if (jump) gaps.push({ x: px((yr + t.years[i - 1]) / 2), y: py((t.values[i] + t.values[i - 1]) / 2) })
      path += `${i === 0 || jump ? 'M' : 'L'}${px(yr).toFixed(1)} ${py(t.values[i]).toFixed(1)}`
    })
    return { k, words: t.words, expected: fmt(t.expected, { digits: 2 }), returned: shown(returned), pass: Math.abs(returned - t.expected) <= d.tolerance, path, gaps }
  })
})
const passes = computed(() => tests.value.filter((t) => t.pass).length)
const real = computed(() => method.value.run(data.value.years, data.value.gistemp_1961_1990))
const period = computed(() => (data.value.gistemp_period ?? []).join('–'))

const buttons = ids.map((id) => ({ id, label: METHODS[id].label }))
const rows = computed(() => [
  { label: 'passes', value: `${fmt(passes.value)} of ${fmt(tests.value.length)}`, tone: passes.value === tests.value.length ? 'ok' : 'warn' },
  { label: `on GISTEMP ${period.value}`, value: fmt(real.value, { digits: 4 }), note: '°C per decade: what it returns on the real table' },
])
</script>

<template>
  <DemoFrame class="kat" :ready="ready" side="15.5rem" instruction="Pick a mistake; read which tests fail.">
    <template #plot>
      <div class="kat-main">
        <div class="kat-fn" :class="{ 'kat-planted': planted }">
          <div class="kat-sig"><code>trend(years, values)</code><span class="kat-dim">returns °C per decade</span></div>
          <div class="kat-line"><code class="kat-code">{{ method.code }}</code><span class="kat-words">{{ method.words }}</span></div>
        </div>
        <table class="demo-table kat-table">
          <thead>
            <tr><th colspan="2">the input: a value for each year</th><th>known answer</th><th>returned</th><th /></tr>
          </thead>
          <tbody>
            <tr v-for="t in tests" :key="t.k" :class="t.pass ? 'kat-pass' : 'kat-fail'">
              <td class="kat-plot">
                <svg class="kat-svg" width="84" height="30" viewBox="0 0 84 30" aria-hidden="true">
                  <line class="kat-zero" x1="2" x2="82" y1="27" y2="27" />
                  <path class="kat-series" :d="t.path" />
                  <circle v-for="(g, i) in t.gaps" :key="i" class="kat-gap" :cx="g.x" :cy="g.y" r="3.2" />
                </svg>
              </td>
              <td class="kat-in">{{ t.words }}</td>
              <td>{{ t.expected }}</td>
              <td class="kat-out">{{ t.returned }}</td>
              <td class="kat-verdict">{{ t.pass ? 'pass' : 'fail' }}</td>
            </tr>
          </tbody>
        </table>
      </div>
    </template>
    <template #controls>
      <DemoButtons :buttons="buttons" :active="state.mistake" reset @press="(id) => (state.mistake = id)" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="rows" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.kat-main { display: flex; flex-direction: column; justify-content: center; gap: 0.7rem; min-width: 0; min-height: 0; }
.kat-fn { border: 1px solid var(--hair-strong); border-radius: 6px; background: var(--panel); padding: 0.4rem 0.7rem; font-size: 0.95rem; line-height: 1.4; }
.kat-sig,
.kat-line { display: flex; align-items: baseline; gap: 0.9rem; min-width: 0; white-space: nowrap; }
.kat-fn code { font-family: var(--font-mono); font-size: 0.9rem; color: var(--fg); background: none; border: none; padding: 0; }
.kat-dim,
.kat-words { color: var(--dim); font-size: 0.85rem; }
.kat-planted .kat-code,
.kat-planted .kat-words { color: var(--warn); }

.kat :deep(.kat-table) { font-size: 0.95rem; line-height: 1.3; }
.kat :deep(.kat-table) th { text-align: right; }
.kat :deep(.kat-table) th:first-child { text-align: left; }
.kat :deep(.kat-table) td { padding-top: 0.12rem; padding-bottom: 0.12rem; vertical-align: middle; color: var(--fg); }
.kat :deep(.kat-table) td.kat-plot { width: 84px; padding-right: 0.7rem; line-height: 0; }
.kat :deep(.kat-table) td.kat-in { text-align: left; color: var(--fg-2); }
.kat :deep(.kat-table) tr.kat-pass td.kat-verdict { color: var(--ok); }
.kat :deep(.kat-table) tr.kat-fail td.kat-verdict,
.kat :deep(.kat-table) tr.kat-fail td.kat-out { color: var(--warn); }
.kat-svg { display: block; }
.kat-zero { stroke: var(--dim); stroke-width: 1; }
.kat-series { fill: none; stroke: var(--demo-c1); stroke-width: 2; stroke-linecap: round; stroke-linejoin: round; }
.kat-gap { fill: var(--bg); stroke: var(--demo-c1); stroke-width: 1.4; }
</style>
