<!--
  SimpsonSplit — a value compared between groups, and the same value after
  the table is split by a second column: each group's overall value is the
  weighted mean of its parts, Σ (count × value) ÷ Σ count. A rate is the mean
  of a column of 0 and 1, so one rule covers a mean and a rate.

    <SimpsonSplit src="p8_penguins" field="mass_by_island_species" unit="g"
                  split-label="split by species" color-by="stratum"
                  instruction="Split the islands by species; watch the widths."
                  class="fig-fill mt-sm" />

  Props
    src, field    the data file and the key of { groups, strata, cells, digits,
                  ylabel, counted, summary, … }; a cell is { group, stratum, n,
                  mean } or { group, stratum, n, cases } (then the value is
                  cases ÷ n × `per`, with the file's `per`: 100 for %)
    unit          the unit of the value ("g", "%", "per 100 000")
    splitLabel    the split's button ("split by species")
    colorBy       'group' (default: a colour per group, --c1, --c2 …) or
                  'stratum' (the overall bars in --fg, the parts in the
                  colours of the strata: the species of week 8 are --c1 to --c3)
    instruction   the line at the foot
    syncId        a suffix for a second copy on one slide

  Draws. Bars from 0. Left, always: one bar per group, its overall value.
  Right, after the split: the parts, grouped by stratum, one bar per group
  that has rows there. A bar's width is its count, on one scale of px per
  count for every bar (at least 3 px), so the parts of a group are together
  as wide as its overall bar. Above a bar its value, under it its count; with
  a colour per stratum the group's name is written in each part, with a
  colour per group the two values of a stratum stand in two lines over it.

  Controls. The split's button, "merge", "reset"; a press on a bar marks it.
  A part: its value and count. An overall bar, after the split: its weighted
  mean written with the numbers shown, (44 × 3710 + 123 × 5076) ÷ 167 =
  4716 g, or for a rate the cases added up. After the split one line read
  from the data (the file's `summary`): the range of one stratum over the
  groups, or in how many strata one group has the higher (or lower) value.

  Numbers checked (data2027/p8_penguins.json, key mass_by_island_species;
  p8_tables.json, keys berkeley and israel; p8.json mass_by_island*,
  readout_*_weighted, ucb_*, israel_*; brief P8, section 3.6)
    islands     Biscoe 4716 g (167 birds), Dream 3713 g (124), Torgersen 3706 g (51);
                Adelie 3710 g (44, Biscoe), 3688 g (56, Dream), 3706 g (51, Torgersen);
                Chinstrap 3733 g (68, Dream); Gentoo 5076 g (123, Biscoe);
                (44 × 3710 + 123 × 5076) ÷ 167 = 4716 g; (56 × 3688 + 68 × 3733) ÷ 124 = 3713 g;
                Adelie 3688 to 3710 g
    admissions  men 1198 of 2691 = 44.5%, women 557 of 1835 = 30.4%; A–F men 62.1, 63.0,
                36.9, 33.1, 27.7, 5.9%; women 82.4, 68.0, 34.1, 34.9, 23.9, 7.0%; women higher in 4 of 6
    Israel      vaccinated 301 of 5 634 634 = 5.3 per 100 000, not vaccinated 214 of
                1 302 912 = 16.4; under 50: 0.3 and 3.9; 50 and over: 13.6 and 91.9; lower in 2 of 2
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox, niceStep } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, round } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  field: { type: String, required: true },
  unit: { type: String, default: '' },
  splitLabel: { type: String, default: 'split' },
  colorBy: { type: String, default: 'group' },
  instruction: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const t = computed(() => data.value?.[props.field] ?? null)
const ready = computed(() => !!t.value)
const state = useDemoSync(`SimpsonSplit${props.syncId}`, { split: false, pick: null })

const digits = computed(() => t.value?.digits ?? 0)
const isRate = computed(() => !!t.value?.cells?.some((c) => c.cases != null))
const val = (v) => fmt(v, { digits: digits.value })
const shortUnit = computed(() => (props.unit.length <= 2 ? props.unit : ''))
const valUnit = (v) => fmt(v, { digits: digits.value, unit: shortUnit.value })
const valueOf = (c) => (c.cases != null ? (c.cases / c.n) * (t.value.per ?? 1) : c.mean)

// ---- the numbers ----------------------------------------------------------------------------------
const cells = computed(() => (t.value?.cells ?? []).map((c) => ({ ...c, value: valueOf(c), id: `c-${c.group}-${c.stratum}` })))
const overall = computed(() => (t.value?.groups ?? []).map((g) => {
  const mine = cells.value.filter((c) => c.group === g)
  const n = mine.reduce((s, c) => s + c.n, 0)
  if (isRate.value) {
    const cases = mine.reduce((s, c) => s + c.cases, 0)
    return { id: `o-${g}`, group: g, n, cases, value: (cases / n) * (t.value.per ?? 1), parts: mine }
  }
  return { id: `o-${g}`, group: g, n, value: mine.reduce((s, c) => s + c.n * c.mean, 0) / n, parts: mine }
}))
const counted = computed(() => t.value?.counted ?? '')
const countNote = (b) => (b.cases != null ? `${fmt(b.cases)} of ${fmt(b.n)} ${counted.value}` : `${fmt(b.n)} ${counted.value}`)

const summary = computed(() => {
  const s = t.value?.summary
  if (!s) return []
  if (s.kind === 'range') {
    const v = cells.value.filter((c) => c.stratum === s.stratum).map((c) => round(c.value, digits.value))
    return [{ wide: s.text, tone: 'dim' }, { wide: `${val(Math.min(...v))} to ${val(Math.max(...v))} ${props.unit}` }]
  }
  const strata = t.value.strata.filter((name) => cells.value.filter((c) => c.stratum === name).length > 1)
  const wins = strata.filter((name) => {
    const here = cells.value.filter((c) => c.stratum === name)
    const mine = here.find((c) => c.group === s.group)
    return mine && here.every((c) => c === mine || (s.kind === 'higher' ? mine.value > c.value : mine.value < c.value))
  })
  return [{ wide: s.text, tone: 'dim' }, { wide: `${fmt(wins.length)} of ${fmt(strata.length)} ${s.of ?? ''}`.trim() }]
})
const picked = computed(() => [...overall.value, ...cells.value].find((b) => b.id === state.pick) ?? null)
const readout = computed(() => {
  if (!t.value) return []
  const out = [{ wide: t.value.ylabel ?? props.unit, tone: 'dim' }]
  for (const o of overall.value) out.push({ label: o.group, value: val(o.value), unit: shortUnit.value, note: countNote(o), tone: state.pick === o.id ? 'accent' : null })
  if (state.split) out.push(...summary.value)
  const b = picked.value
  if (b && b.stratum) out.push({ label: `${b.stratum}, ${b.group}`, value: val(b.value), unit: shortUnit.value, note: countNote(b), tone: 'accent' })
  else if (b && state.split) {
    if (isRate.value) {
      out.push({ wide: b.parts.map((c) => fmt(c.cases)).join(' + ') })
      out.push({ wide: `= ${fmt(b.cases)} ${t.value.cases ?? ''} of ${fmt(b.n)}`.replace(/\s+/g, ' '), tone: 'accent' })
    } else {
      // the weighted mean from the numbers as they are shown
      const shown = b.parts.map((c) => round(c.value, digits.value))
      const result = b.parts.reduce((s, c, i) => s + c.n * shown[i], 0) / b.n
      out.push({ wide: `(${b.parts.map((c, i) => `${fmt(c.n)} × ${val(shown[i])}`).join(' + ')})` })
      out.push({ wide: `÷ ${fmt(b.n)} = ${valUnit(result)}`, tone: 'accent' })
    }
  }
  return out
})

// ---- the bars ---------------------------------------------------------------------------------------
const plot = usePlotBox()
const byStratum = computed(() => props.colorBy === 'stratum')
const LINE = 15                                  // px between two lines of labels
// room above the tallest bar for its value (for a pair of bars: one line per group)
const top = computed(() => {
  const m = Math.max(1e-9, ...overall.value.map((o) => o.value), ...cells.value.map((c) => c.value))
  const lines = byStratum.value ? 1 : (t.value?.groups.length ?? 1)
  const room = Math.min(0.4, (lines * LINE + 12) / Math.max(120, plot.h - 70))
  const st = niceStep(m / (1 - room), 5)
  return { max: Math.ceil(m / (1 - room) / st - 1e-9) * st, step: st }
})
const ax = useAxis(() => ({
  x: { min: 0, max: 1, ticks: [], label: false },
  y: { min: 0, max: top.value.max, step: top.value.step, minor: 2, label: t.value?.ylabel ?? props.unit },
  margin: { b: 58 },
}), plot)

const textW = (s) => String(s).length * 6.9 + 8  // px a label takes (13.75 px, Figure Serif), with its gap
const colour = (b) => {
  if (!t.value) return 'var(--fg)'
  if (byStratum.value) return b.stratum ? `var(--demo-c${t.value.strata.indexOf(b.stratum) + 1})` : 'var(--fg)'
  return `var(--demo-c${t.value.groups.indexOf(b.group) + 1})`
}
const layout = computed(() => {
  const a = ax.value
  if (!a.ready || !t.value) return null
  const PAD = 10
  const GAP_O = 8, GAP_IN = 4, GAP_S = 14, SEP = 30, MIN = 3
  const W = a.box.w - 2 * PAD
  const strata = t.value.strata.map((name) => ({ name, bars: cells.value.filter((c) => c.stratum === name) })).filter((st) => st.bars.length)
  const numbers = (b) => Math.max(textW(fmt(b.n)), textW(val(b.value)))
  const slotO = (b, s) => Math.max(numbers(b), textW(b.group), Math.max(MIN, b.n * s))
  const barsW = (st, s) => st.bars.reduce((w, b) => w + Math.max(MIN, b.n * s), 0) + GAP_IN * (st.bars.length - 1)
  // the labels of a stratum: side by side (a colour per stratum) or stacked, a line per group (a colour per group)
  const labelsW = (st) => (byStratum.value ? st.bars.reduce((w, b) => w + numbers(b), 0) : Math.max(...st.bars.map(numbers)))
  const slotS = (st, s) => Math.max(barsW(st, s), labelsW(st), textW(st.name))
  const width = (s) => overall.value.reduce((sum, b) => sum + slotO(b, s), 0) + GAP_O * (overall.value.length - 1)
    + SEP + strata.reduce((sum, st) => sum + slotS(st, s), 0) + GAP_S * (strata.length - 1)
  // the largest px per count that fits (the width grows with it)
  let lo = 0
  let hi = W / Math.max(1, overall.value.reduce((sum, b) => sum + b.n, 0))
  for (let k = 0; k < 40; k++) { const mid = (lo + hi) / 2; if (width(mid) <= W) lo = mid; else hi = mid }
  const s = lo
  const bar = (b, x, w) => {
    const y = a.y(b.value)
    return { ...b, x, w, y, h: a.box.b - y, fill: colour(b), nText: fmt(b.n), vText: val(b.value), vy: y - 6, ny: a.box.b + 17 }
  }
  let x = a.box.l + PAD + Math.max(0, (W - width(s)) / 2)
  const left = []
  for (const b of overall.value) {
    const w = Math.max(MIN, b.n * s)
    const slot = slotO(b, s)
    left.push({ ...bar(b, x + (slot - w) / 2, w), lx: x + slot / 2, under: b.group })
    x += slot + GAP_O
  }
  x += SEP - GAP_O
  const sepX = x - SEP / 2
  const right = []
  const names = []
  for (const st of strata) {
    const slot = slotS(st, s)
    let bx = x + (slot - barsW(st, s)) / 2
    const here = st.bars.map((b) => {
      const w = Math.max(MIN, b.n * s)
      const out = bar(b, bx, w)
      bx += w + GAP_IN
      return out
    })
    if (byStratum.value) {
      // a label under and over its own bar, moved apart where two would touch
      const c = here.map((b) => b.x + b.w / 2)
      const need = here.map(numbers)
      const lx = []
      c.forEach((v, i) => lx.push(i ? Math.max(v, lx[i - 1] + (need[i - 1] + need[i]) / 2) : v))
      const shift = (lx.reduce((q, v) => q + v, 0) - c.reduce((q, v) => q + v, 0)) / lx.length
      here.forEach((b, i) => { b.lx = lx[i] - shift; b.inside = b.w >= 16 ? b.group : '' })
    } else {
      // one line per group, over the taller bar and under the pair
      const yTop = Math.min(...here.map((b) => b.y))
      here.forEach((b, i) => {
        b.lx = x + slot / 2
        b.vy = yTop - 6 - (here.length - 1 - i) * LINE
        b.ny = a.box.b + 17 + i * LINE
        b.tinted = true
      })
    }
    right.push(...here)
    const lines = byStratum.value ? 1 : Math.max(...strata.map((q) => q.bars.length))
    names.push({ name: st.name, x: x + slot / 2, y: a.box.b + 17 + lines * LINE + 1 })
    x += slot + GAP_S
  }
  return { left, right, names, sepX, nameY: a.box.b + 17 + LINE + 1 }
})
const shownBars = computed(() => (layout.value ? [...layout.value.left, ...(state.split ? layout.value.right : [])] : []))

function pick(id) { state.pick = state.pick === id ? null : id }
function press(id) {
  if (id === 'split') state.split = true
  else {
    state.split = false
    if (state.pick && state.pick.startsWith('c-')) state.pick = null
  }
}
const plotLabel = computed(() => `${overall.value.map((o) => `${o.group} ${valUnit(o.value)}`).join(', ')}${state.split ? `; split: ${cells.value.map((c) => `${c.stratum} ${c.group} ${val(c.value)}`).join(', ')}` : ''}`)
</script>

<template>
  <DemoFrame class="sps" :ready="ready" side="17rem" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="plot" :label="plotLabel">
        <template v-if="layout">
          <line v-if="state.split" class="dm-ref" :x1="layout.sepX" :x2="layout.sepX" :y1="ax.box.t" :y2="ax.box.b" />
          <g v-for="b in shownBars" :key="b.id">
            <rect class="sps-bar" :class="{ 'sps-picked': state.pick === b.id }" :style="{ '--bar': b.fill }" :x="b.x" :y="b.y" :width="b.w" :height="b.h" />
            <text class="sps-value dm-halo" :style="{ '--bar': b.fill }" :x="b.lx" :y="b.vy" text-anchor="middle">{{ b.vText }}</text>
            <text :class="b.tinted ? 'sps-value' : 'dm-text-dim'" :style="{ '--bar': b.fill }" :x="b.lx" :y="b.ny" text-anchor="middle">{{ b.nText }}</text>
            <text v-if="b.under" class="dm-text" :x="b.lx" :y="layout.nameY" text-anchor="middle">{{ b.under }}</text>
            <text v-if="b.inside" class="sps-inside" :transform="`translate(${b.x + b.w / 2 + 4.5} ${ax.box.b - 8}) rotate(-90)`">{{ b.inside }}</text>
          </g>
          <template v-if="state.split">
            <text v-for="s in layout.names" :key="'s' + s.name" class="dm-text" :x="s.x" :y="s.y" text-anchor="middle">{{ s.name }}</text>
          </template>
        </template>
        <DemoAxes :axis="ax" />
        <!-- over the frame: what a press reaches (a narrow bar is 3 px wide) -->
        <rect
          v-for="b in shownBars"
          :key="'h' + b.id"
          class="sps-hit"
          :x="b.x - Math.max(0, (10 - b.w) / 2)"
          :y="Math.min(b.y, ax.box.b - 24)"
          :width="Math.max(10, b.w)"
          :height="ax.box.b - Math.min(b.y, ax.box.b - 24)"
          :data-demo-button="`bar-${b.id}`"
          @pointerdown.stop
          @click="pick(b.id)"
        />
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="[{ id: 'split', label: splitLabel }, { id: 'merge', label: 'merge' }]" :active="state.split ? 'split' : null" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.sps-bar { fill: color-mix(in srgb, var(--bar) 78%, transparent); stroke: var(--bar); stroke-width: 1; }
.sps-bar.sps-picked { fill: var(--bar); stroke: var(--fg); stroke-width: 2; }
.sps-value { fill: var(--bar); font-size: var(--fig-tick-label); }
.sps-inside { fill: var(--bg); font-size: var(--fig-tick-label); pointer-events: none; }
.sps-hit { fill: transparent; stroke: none; cursor: pointer; }
</style>
