<!--
  NaturalFrequencies — a test on a population, in whole people: how many are
  infected, how many of each group test positive, and who the positives are.

    <NaturalFrequencies src="p8_tables" field="rapid_test"
                        instruction="Move the share infected and watch the positives."
                        class="fig-fill mt-sm" />

  Props
    src, field    the data file and the key of { population, prevalence,
                  efficiency, false_alarm_rate, prevalence_stops,
                  efficiency_range, false_alarm_range } (the opening values,
                  the stops of the first slider and the ranges of the other two)
    labels        the words, when the test is not about an infection:
                  { yes: 'infected', no: 'not infected', positive: 'test positive',
                    negative: 'test negative', people: 'people', share: 'share infected' }
    instruction   the line at the foot
    syncId        a suffix for a second copy on one slide

  Draws, top to bottom, four bars, each with its title over it and its two
  counts under it. The population to scale, the infected part in --c2 and the
  rest in --c5 (no species on this slide). Each of the two groups at the full
  width, split by the test: positive solid, negative a tint. Then the
  positives alone, true and false to one scale.

  Counts are whole people: infected = population × share, true positives =
  infected × efficiency, false positives = not infected × false-alarm rate,
  each rounded half away from zero (fmt.js, round()); purity = P(infected |
  positive) is taken from the rounded counts, so every number shown is the
  number used.

  Numbers checked (data2027/p8_tables.json, key rapid_test; p8.json
  rapid_table_0.5pct, rapid_at_*, rapid_checker_states; brief P8, section 3.4)
    opening 0.5%, 53%, 0.4%   500 infected: 265 positive, 235 negative; 99 500 not infected:
                              398 positive, 99 102 negative; 663 positives; 265 ÷ 663 = 0.40
    share infected   0.1%: 53 and 400, 0.12 · 0.2%: 106 and 399, 0.21 · 1%: 530 and 396, 0.57 ·
                     2%: 1060 and 392, 0.73 · 5%: 2650 and 380, 0.87 · 10%: 5300 and 360, 0.94 ·
                     20%: 10 600 and 320, 0.97
    efficiency       30%: 150 ÷ 548 = 0.27 · 65%: 325 ÷ 723 = 0.45 · 100%: 500 ÷ 898 = 0.56
    false-alarm rate 0%: 265 ÷ 265 = 1 · 2.5%: 2488, 265 ÷ 2753 = 0.10 · 5%: 4975, 265 ÷ 5240 = 0.05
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
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, round } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, required: true },
  labels: { type: Object, default: () => ({}) },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})
const L = computed(() => ({
  yes: 'infected', no: 'not infected', positive: 'test positive', negative: 'test negative', people: 'people', share: 'share infected',
  ...props.labels,
}))

const data = useData(() => props.src)
const t = computed(() => data.value?.[props.field] ?? null)
const ready = computed(() => !!t.value)
const stops = computed(() => t.value?.prevalence_stops ?? [])

// null: the file's opening value
const state = useDemoSync(`NaturalFrequencies${props.syncId}`, { stop: null, eff: null, far: null })
const near = (a, b) => Math.abs(a - b) < 1e-12
const stop = computed({
  get: () => state.stop ?? Math.max(0, stops.value.findIndex((v) => near(v, t.value?.prevalence))),
  set: (v) => { state.stop = v },
})
const eff = computed({ get: () => state.eff ?? t.value?.efficiency ?? 0, set: (v) => { state.eff = v } })
const far = computed({ get: () => state.far ?? t.value?.false_alarm_rate ?? 0, set: (v) => { state.far = v } })
const prevalence = computed(() => stops.value[stop.value] ?? 0)
const pct = (v, digits) => fmt(Number((100 * v).toPrecision(12)), digits == null ? { unit: '%' } : { digits, unit: '%' })

// ---- the counts -------------------------------------------------------------------------------------
const c = computed(() => {
  const all = t.value?.population ?? 0
  const yes = round(all * prevalence.value)
  const no = all - yes
  const tp = round(yes * eff.value)
  const fp = round(no * far.value)
  const pos = tp + fp
  return { all, yes, no, tp, fn: yes - tp, fp, tn: no - fp, pos, purity: pos ? tp / pos : 0 }
})
const share = (v) => (v === 0 || v === 1 ? fmt(v) : fmt(v, { digits: 2 }))
const readout = computed(() => [
  { label: L.value.positive, value: fmt(c.value.pos) },
  { wide: `purity = P(${L.value.yes} | positive)`, tone: 'dim' },
  { wide: `= ${fmt(c.value.tp)} ÷ ${fmt(c.value.pos)} = ${share(c.value.purity)}`, tone: 'accent' },
])

// ---- the bars ---------------------------------------------------------------------------------------
const plot = usePlotBox()
const rows = computed(() => {
  const w = plot.w
  const h = plot.h
  if (!w || !h || !ready.value) return null
  const l = 16
  const r = w - 16
  const full = r - l
  const k = c.value
  // four rows: a title, a bar, the counts under it
  const top = 22
  // the last row's counts end 12 px above the foot
  const bar = Math.min(26, Math.max(14, (h - top - 12) / 4 - 46))
  const pitch = (h - top - 12 - (27 + bar)) / 3
  const row = (i) => {
    const y = top + i * pitch
    return { ty: y + 3, y: y + 11, h: bar, text: y + 11 + bar + 16 }
  }
  const cut = (n, of) => (of ? Math.max(n > 0 ? 3 : 0, Math.min(full - (n < of ? 3 : 0), (full * n) / of)) : 0)
  const a = row(0)
  const wYes = cut(k.yes, k.all)
  const b = row(1)
  const wTp = cut(k.tp, k.yes)
  const d = row(2)
  const wFp = cut(k.fp, k.no)
  const e = row(3)
  const wTrue = cut(k.tp, k.pos)
  return {
    l, r,
    people: { ...a, title: `${fmt(k.all)} ${L.value.people}`, x: l, wYes, left: `${fmt(k.yes)} ${L.value.yes}`, right: `${fmt(k.no)} ${L.value.no}` },
    yes: { ...b, title: `the ${fmt(k.yes)} ${L.value.yes}`, x: l, cut: wTp, left: `${fmt(k.tp)} ${L.value.positive}`, right: `${fmt(k.fn)} ${L.value.negative}` },
    no: { ...d, title: `the ${fmt(k.no)} ${L.value.no}`, x: l, cut: wFp, left: `${fmt(k.fp)} ${L.value.positive}`, right: `${fmt(k.tn)} ${L.value.negative}` },
    pos: { ...e, title: `the ${fmt(k.pos)} who ${L.value.positive}`, x: l, cut: wTrue, left: `${fmt(k.tp)} ${L.value.yes}`, right: `${fmt(k.fp)} ${L.value.no}` },
    full,
  }
})
const plotLabel = computed(() => `${fmt(c.value.all)} ${L.value.people}: ${fmt(c.value.yes)} ${L.value.yes}, of whom ${fmt(c.value.tp)} ${L.value.positive}; ${fmt(c.value.no)} ${L.value.no}, of whom ${fmt(c.value.fp)} ${L.value.positive}`)
</script>

<template>
  <DemoFrame class="nfq" :ready="ready" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="plot" :label="plotLabel">
        <template v-if="rows">
          <!-- the population, to scale -->
          <text class="dm-text" :x="rows.l" :y="rows.people.ty">{{ rows.people.title }}</text>
          <rect class="nfq-no nfq-solid" :x="rows.l" :y="rows.people.y" :width="rows.full" :height="rows.people.h" />
          <rect class="nfq-yes nfq-solid" :x="rows.l" :y="rows.people.y" :width="rows.people.wYes" :height="rows.people.h" />
          <text class="nfq-yes-text" :x="rows.l" :y="rows.people.text">{{ rows.people.left }}</text>
          <text class="nfq-no-text" :x="rows.r" :y="rows.people.text" text-anchor="end">{{ rows.people.right }}</text>
          <!-- each group, split by the test -->
          <template v-for="g in ['yes', 'no']" :key="g">
            <text class="dm-text" :x="rows.l" :y="rows[g].ty">{{ rows[g].title }}</text>
            <rect :class="`nfq-${g} nfq-tint`" :x="rows.l" :y="rows[g].y" :width="rows.full" :height="rows[g].h" />
            <rect :class="`nfq-${g} nfq-solid`" :x="rows.l" :y="rows[g].y" :width="rows[g].cut" :height="rows[g].h" />
            <text :class="`nfq-${g}-text`" :x="rows.l" :y="rows[g].text">{{ rows[g].left }}</text>
            <text :class="`nfq-${g}-text nfq-faint`" :x="rows.r" :y="rows[g].text" text-anchor="end">{{ rows[g].right }}</text>
          </template>
          <!-- the positives, true and false to one scale -->
          <text class="dm-text" :x="rows.l" :y="rows.pos.ty">{{ rows.pos.title }}</text>
          <rect class="nfq-no nfq-solid" :x="rows.l" :y="rows.pos.y" :width="rows.full" :height="rows.pos.h" />
          <rect class="nfq-yes nfq-solid" :x="rows.l" :y="rows.pos.y" :width="rows.pos.cut" :height="rows.pos.h" />
          <line v-if="rows.pos.cut > 0 && rows.pos.cut < rows.full" class="nfq-cut" :x1="rows.l + rows.pos.cut" :x2="rows.l + rows.pos.cut" :y1="rows.pos.y" :y2="rows.pos.y + rows.pos.h" />
          <text class="nfq-yes-text" :x="rows.l" :y="rows.pos.text">{{ rows.pos.left }}</text>
          <text class="nfq-no-text" :x="rows.r" :y="rows.pos.text" text-anchor="end">{{ rows.pos.right }}</text>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoSlider v-model="stop" :label="L.share" :min="0" :max="Math.max(1, stops.length - 1)" :step="1" :text="pct(prevalence)" />
      <DemoSlider v-if="t" v-model="eff" label="efficiency" :min="t.efficiency_range.min" :max="t.efficiency_range.max" :step="t.efficiency_range.step" :text="pct(eff, 0)" />
      <DemoSlider v-if="t" v-model="far" label="false-alarm rate" :min="t.false_alarm_range.min" :max="t.false_alarm_range.max" :step="t.false_alarm_range.step" :text="pct(far, 1)" />
      <DemoButtons reset @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.nfq-yes { --nfq: var(--demo-c2); }
.nfq-no { --nfq: var(--demo-c5); }
.nfq-solid { fill: var(--nfq); stroke: none; }
.nfq-tint { fill: color-mix(in srgb, var(--nfq) 25%, transparent); stroke: none; }
.nfq-yes-text { fill: var(--demo-c2); font-size: var(--fig-tick-label); }
.nfq-no-text { fill: var(--demo-c5); font-size: var(--fig-tick-label); }
.nfq-faint { opacity: 0.8; }
.nfq-cut { stroke: var(--bg); stroke-width: 2; }
</style>
