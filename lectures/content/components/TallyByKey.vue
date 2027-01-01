<!--
  TallyByKey — one pass over the rows of a file, one count per key: each row
  walks to its key and the count there rises by one. With mode="bins" the key
  is the bin a value falls into, and the tally is a histogram.

    <TallyByKey src="p6_tally" mode="key" pin="LH" class="fig-fill mt-sm" />
    <TallyByKey mode="bins" src="p07_july2025" :width="1" unit="°C" :start="1" class="fig-fill mt-sm" />

  Props
    src     the data file. mode "key": rows (how many the file has), keys,
            walk [{ line, id, name, key }] (the rows read one by one), tally
            [{ key, count, country }] (every key, the largest first), pin.
            mode "bins": rows [{ <label>, <value> | null }]
    mode    "key" (default) or "bins"
    pin     key mode: a key always shown, last (default: the file's `pin`)
    top     key mode: how many of the largest keys "all rows" lists (10)
    width   bins mode: the width of a bin (1)
    unit    bins mode: the unit of the values ("°C")
    value   bins mode: the field with the values (default: the first field
            that holds numbers)
    start   rows already read at the opening (0)
    syncId  a suffix for a second copy on one slide

  Draws. Key mode, in the slides' sans: left the rows read (line, id, name),
  the newest on top with its key in C1; right the tally in the order the keys
  were first seen (key, country, count, a bar), the pinned key last; after
  "all rows" the largest keys, the number of keys left out, the pinned key,
  and on the left one line, "all N rows read", in place of the rows read
  one by one. The readout's largest key and its share are those of the
  whole file: "–" (largest key: "after all rows") until "all rows".
  Bins mode: left the rows (an empty value is an empty cell), right an axis
  with one box per value on its bin and the count over each stack. A bin is
  floor(value ÷ width) × width, on whole tenths. The key (or the value) of the
  newest row moves from its row to its count.

  Numbers checked
    key (data2027/p6_tally.json; p6.json tally_*): six rows: line 28 399
      CAN03026487 THREE HILLS TOWN → CA 1; 121 649 FAULKTON → US 1; 20 862
      CONVENTO SANTA MARIA → BR 1; 3556 EVA VALLEY → AS 1; 84 537 → US 2;
      106 453 → US 3; 4 keys, LH 0. 30 rows: 10 keys, US 19, BR 2, MX 2, CA,
      AS, NU, MZ, AY, VQ, JA 1 each. All rows: 133 041 rows, 218 keys; US
      78 570 (59%), AS 17 088, CA 9906, BR 5989, MX 5249, IN 3807, SW 1721,
      SF 1166, RS 1123, GM 1120; 207 keys more; LH 22
    bins (data2027/p07_july2025.json; p7.json): 1 July 21.8 °C in 21–22;
      2 July 27.3 in 27–28; 3 July no value. All rows: 17–18: 1, 20–21: 1,
      21–22: 2, 22–23: 2, 23–24: 2, 24–25: 4, 25–26: 6, 26–27: 3, 27–28: 3,
      28–29: 2; 18–19 and 19–20 empty; 31 rows, 26 values placed, 5 without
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
import { useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  mode: { type: String, default: 'key' },
  pin: { type: String, default: '' },
  top: { type: Number, default: 10 },
  width: { type: Number, default: 1 },
  unit: { type: String, default: '' },
  value: { type: String, default: '' },
  start: { type: Number, default: 0 },
  syncId: { type: String, default: '' },
})

const bins = computed(() => props.mode === 'bins')
const data = useData(() => props.src)
const state = useDemoSync(`TallyByKey${props.syncId}`, { read: props.start, all: false })
const ready = computed(() => !!data.value)

// ---- the rows that walk ------------------------------------------------------------------------
const valueField = computed(() => {
  if (props.value) return props.value
  const rows = data.value.rows
  return Object.keys(rows[0]).find((k) => rows.some((r) => typeof r[k] === 'number') && rows.every((r) => r[k] == null || typeof r[k] === 'number'))
})
const labelField = computed(() => Object.keys(data.value.rows[0]).find((k) => k !== valueField.value))
const day = new Intl.DateTimeFormat('en-GB', { day: 'numeric', month: 'long', timeZone: 'UTC' })
const dateText = (s) => (/^\d{4}-\d{2}-\d{2}$/.test(s) ? day.format(new Date(`${s}T00:00:00Z`)) : String(s))
const tenths = (v) => Math.round(v * 10)
const binOf = (v) => Math.floor(tenths(v) / tenths(props.width)) * props.width

const walk = computed(() => {
  if (!bins.value) return data.value.walk.map((r, i) => ({ i, line: r.line, id: r.id, name: r.name, key: r.key }))
  return data.value.rows.map((r, i) => {
    const v = r[valueField.value]
    return { i, label: dateText(r[labelField.value]), value: v, key: v == null ? null : binOf(v) }
  })
})
const fileRows = computed(() => (bins.value ? walk.value.length : data.value.rows))
const all = computed(() => state.all || (bins.value && state.read >= walk.value.length))
const read = computed(() => (bins.value && state.all ? walk.value.length : Math.min(state.read, walk.value.length)))
const rowsRead = computed(() => (all.value ? fileRows.value : read.value))
const seen = computed(() => walk.value.slice(0, read.value))
const newest = computed(() => (read.value > 0 && !state.all ? walk.value[read.value - 1] : null))

// ---- key mode: the tally ------------------------------------------------------------------------
const pinKey = computed(() => props.pin || data.value.pin || '')
const country = computed(() => Object.fromEntries(data.value.tally.map((t) => [t.key, t.country])))
const tally = computed(() => {
  if (bins.value) return []
  if (state.all) {
    const rows = data.value.tally.slice(0, props.top).map((t) => ({ ...t }))
    const more = data.value.tally.length - rows.length - (pinKey.value && !rows.some((r) => r.key === pinKey.value) ? 1 : 0)
    if (more > 0) rows.push({ more })
    const p = data.value.tally.find((t) => t.key === pinKey.value)
    if (p && !rows.some((r) => r.key === p.key)) rows.push({ ...p, pinned: true })
    return rows
  }
  const counts = new Map()
  for (const r of seen.value) counts.set(r.key, (counts.get(r.key) ?? 0) + 1)
  const rows = [...counts].filter(([k]) => k !== pinKey.value).map(([key, count]) => ({ key, count, country: country.value[key] ?? '' }))
  if (pinKey.value) rows.push({ key: pinKey.value, count: counts.get(pinKey.value) ?? 0, country: country.value[pinKey.value] ?? '', pinned: true })
  return rows
})
const keysSoFar = computed(() => (state.all ? data.value.keys : new Set(seen.value.map((r) => r.key)).size))
const largest = computed(() => {
  const rows = tally.value.filter((r) => r.count > 0)
  return rows.length ? rows.reduce((a, b) => (b.count > a.count ? b : a)) : null
})

// ---- bins mode: the stacks ----------------------------------------------------------------------
const values = computed(() => walk.value.filter((r) => r.value != null))
const placed = computed(() => seen.value.filter((r) => r.value != null))
const range = computed(() => {
  const lo = Math.min(...values.value.map((r) => r.key))
  const hi = Math.max(...values.value.map((r) => r.key)) + props.width
  const counts = new Map()
  for (const r of values.value) counts.set(r.key, (counts.get(r.key) ?? 0) + 1)
  return { lo, hi, top: Math.max(...counts.values()) + 1 }
})

// ---- the controls ------------------------------------------------------------------------------
function press(id) {
  if (id === 'next') { if (!all.value && state.read < walk.value.length) state.read = read.value + 1 } else state.all = true
}
const buttons = computed(() => [{ id: 'next', label: 'next row', disabled: all.value || read.value >= walk.value.length }, { id: 'all', label: 'all rows' }])
const readout = computed(() => {
  if (!ready.value) return []
  if (bins.value) return [
    { label: 'rows read', value: fmt(read.value), note: `of ${fmt(fileRows.value)}` },
    { label: 'values placed', value: fmt(placed.value.length), tone: 'accent' },
    { label: 'rows without a value', value: fmt(read.value - placed.value.length) },
  ]
  const big = state.all ? largest.value : null
  return [
    { label: 'rows read', value: fmt(rowsRead.value), note: `of ${fmt(fileRows.value)}` },
    { label: 'keys so far', value: fmt(keysSoFar.value), tone: 'accent' },
    big ? { label: 'largest key', value: big.key } : { label: 'largest key', value: '–', note: 'after all rows' },
    { label: 'its share', value: big ? fmt((100 * big.count) / fileRows.value, { digits: 0, unit: '%' }) : '–' },
  ]
})

// ---- the drawing -------------------------------------------------------------------------------
const box = usePlotBox()
const ROW = 22
const lay = computed(() => {
  const { w, h } = box
  const lw = bins.value ? 150 : Math.round(w * 0.535)
  const rx = lw + (bins.value ? 0 : 22)
  return { lw, rx, rw: Math.max(1, w - rx - 4), rows: Math.max(1, Math.floor((h - 26) / ROW)) }
})
const cols = computed(() => (bins.value ? { a: 4, b: lay.value.lw - 34 } : { a: 54, b: 62, c: 158 }))
const list = computed(() => {
  if (state.all && !bins.value) return []                 // key mode after "all rows": the whole file, not the rows walked before
  const out = seen.value.slice().reverse().slice(0, lay.value.rows)
  return out.map((r, k) => ({ ...r, y: 22 + k * ROW + 16, now: !!newest.value && r.i === newest.value.i }))
})
// key mode: the tally's rows
const TROW = 24
const tallyRows = computed(() => {
  const L = lay.value
  const max = Math.max(1, ...tally.value.map((r) => r.count ?? 0))
  const barMax = L.rw - 34
  return tally.value.map((r, k) => ({
    ...r,
    y: 22 + k * TROW + 16,
    bar: r.more ? 0 : r.count > 0 ? Math.max(1.5, (barMax * r.count) / max) : 0,
    now: !!newest.value && r.key === newest.value.key,
  }))
})
// bins mode: the axis and the boxes
const ax = useAxis(() => {
  const r = bins.value && ready.value ? range.value : { lo: 0, hi: 1, top: 1 }
  return {
    x: { min: r.lo, max: r.hi, step: props.width, digits: 0, label: `${valueField.value ?? 'value'}${props.unit ? ` (${props.unit})` : ''}` },
    y: { min: 0, max: r.top, step: 1 },                    // its name is drawn here, beside the axis and not over the rows
    margin: { l: lay.value.lw + 56, r: 10, t: 14 },
  }
}, box)
const boxes = computed(() => {
  if (!bins.value || !ax.value.ready) return []
  const A = ax.value
  const level = new Map()
  return placed.value.map((r) => {
    const k = level.get(r.key) ?? 0
    level.set(r.key, k + 1)
    const x0 = A.x(r.key)
    const x1 = A.x(r.key + props.width)
    return { i: r.i, key: r.key, x: x0 + 2, w: x1 - x0 - 4, y: A.y(k + 1) + 1.5, h: A.y(k) - A.y(k + 1) - 3, now: !!newest.value && r.i === newest.value.i }
  })
})
const stacks = computed(() => {
  if (!bins.value || !ax.value.ready) return []
  const A = ax.value
  const counts = new Map()
  for (const r of placed.value) counts.set(r.key, (counts.get(r.key) ?? 0) + 1)
  return [...counts].map(([key, n]) => ({ key, n, x: (A.x(key) + A.x(key + props.width)) / 2, y: A.y(n) - 6 }))
})
// the walk of the newest row: from its key (or value) in the row to its count (or box)
const token = computed(() => {
  const r = newest.value
  // the rows already read at the opening do not walk (their copy would sit on the row's own value)
  if (!r || r.key == null || !list.value.length || state.read <= props.start) return null
  const from = { x: bins.value ? cols.value.b + 30 : cols.value.b, y: list.value[0].y }
  let to = null
  if (bins.value) {
    const b = boxes.value.find((x) => x.i === r.i)
    if (b) to = { x: b.x + b.w / 2, y: b.y + b.h / 2 + 5 }
  } else {
    const t = tallyRows.value.find((x) => x.key === r.key)
    if (t) to = { x: lay.value.rx, y: t.y }
  }
  if (!to) return null
  return { id: r.i, text: bins.value ? fmt(r.value, { digits: 1 }) : r.key, x: from.x, y: from.y, anchor: bins.value ? 'end' : 'start', dx: to.x - from.x + (bins.value ? 13 : 0), dy: to.y - from.y }
})
const label = computed(() => (ready.value ? `${fmt(rowsRead.value)} rows read${bins.value ? `, ${fmt(placed.value.length)} values in bins` : `, ${fmt(keysSoFar.value)} keys`}` : ''))
</script>

<template>
  <DemoFrame class="tk" :ready="ready" side="13rem" :instruction="bins ? 'Press next row: the value moves to its bin.' : 'Press next row: the row walks to its key.'">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" plain :label="label">
        <g v-if="box.w > 0">
          <defs><clipPath :id="`${id}-rows`"><rect x="0" y="0" :width="lay.lw" :height="box.h" /></clipPath></defs>
          <!-- the rows read, the newest on top -->
          <g class="tk-rows" :clip-path="`url(#${id}-rows)`">
            <template v-if="bins">
              <text class="tk-head" :x="cols.a" y="13">{{ labelField }}</text>
              <text class="tk-head" :x="cols.b + 30" y="13" text-anchor="end">{{ valueField }}</text>
              <g v-for="r in list" :key="r.i" class="tk-row" :class="{ now: r.now }">
                <text :x="cols.a" :y="r.y">{{ r.label }}</text>
                <text v-if="r.value != null" class="tk-key" :x="cols.b + 30" :y="r.y" text-anchor="end">{{ fmt(r.value, { digits: 1 }) }}</text>
                <rect v-else class="tk-empty" :x="cols.b - 4" :y="r.y - 14" width="36" height="18" rx="2" />
              </g>
            </template>
            <template v-else>
              <text class="tk-head" :x="cols.a" y="13" text-anchor="end">line</text>
              <text class="tk-head" :x="cols.b" y="13">id</text>
              <text class="tk-head" :x="cols.c" y="13">name</text>
              <text v-if="state.all" class="tk-head" :x="cols.b" :y="22 + 16">all {{ fmt(fileRows) }} rows read</text>
              <g v-for="r in list" :key="r.i" class="tk-row" :class="{ now: r.now }">
                <text :x="cols.a" :y="r.y" text-anchor="end">{{ fmt(r.line) }}</text>
                <text class="tk-id" :x="cols.b" :y="r.y"><tspan class="tk-key">{{ r.id.slice(0, 2) }}</tspan>{{ r.id.slice(2) }}</text>
                <text :x="cols.c" :y="r.y">{{ r.name }}</text>
              </g>
            </template>
          </g>

          <!-- key mode: the tally -->
          <template v-if="!bins">
            <text class="tk-head" :x="lay.rx" y="13">key</text>
            <text class="tk-head" :x="lay.rx + lay.rw" y="13" text-anchor="end">count</text>
            <g v-for="t in tallyRows" :key="t.more ? 'more' : t.key" class="tk-tally" :class="{ now: t.now, pinned: t.pinned }">
              <text v-if="t.more" class="tk-head" :x="lay.rx + 34" :y="t.y">… {{ fmt(t.more) }} keys more</text>
              <template v-else>
                <text class="tk-key" :x="lay.rx" :y="t.y">{{ t.key }}</text>
                <text class="tk-country" :x="lay.rx + 34" :y="t.y">{{ t.country }}</text>
                <text class="tk-count" :x="lay.rx + lay.rw" :y="t.y" text-anchor="end">{{ fmt(t.count) }}</text>
                <rect v-if="t.bar" class="tk-bar" :x="lay.rx + 34" :y="t.y + 4" :width="t.bar" height="3" />
              </template>
            </g>
          </template>

          <!-- bins mode: a box per value on its bin -->
          <template v-else-if="ax.ready">
            <rect v-for="b in boxes" :key="b.i" class="tk-box" :class="{ now: b.now }" :x="b.x" :y="b.y" :width="b.w" :height="b.h" rx="2" />
            <text v-for="s in stacks" :key="s.key" class="tk-n" :x="s.x" :y="s.y" text-anchor="middle">{{ s.n }}</text>
            <DemoAxes :axis="ax" />
            <text class="ixf-label" :transform="`translate(${ax.box.l - 34} ${ax.box.t + ax.box.h / 2}) rotate(-90)`" text-anchor="middle">values</text>
          </template>

          <text
            v-if="token"
            :key="`${token.id}-${state.all}`"
            class="tk-token"
            :x="token.x"
            :y="token.y"
            :text-anchor="token.anchor"
            :style="{ '--dx': `${token.dx}px`, '--dy': `${token.dy}px` }"
          >{{ token.text }}</text>
        </g>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="buttons" @press="press" />
      <DemoButtons reset @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.tk-rows text,
.tk-tally text,
.tk-head,
.tk-token { font-family: var(--font-sans); font-variant-numeric: tabular-nums; font-size: var(--fig-tick-label); }
.tk-head { fill: var(--dim); }
.tk-row text { fill: var(--dim); }
.tk-row.now text { fill: var(--fg); }
.tk-row text.tk-id { font-family: var(--font-mono); }
.tk-row.now .tk-key { fill: var(--demo-c1); }
.tk-empty { fill: none; stroke: var(--dim); stroke-width: 1; opacity: 0.7; }
.tk-row.now .tk-empty { stroke: var(--fg); opacity: 1; }
.tk-tally .tk-key { fill: var(--fg); font-family: var(--font-mono); }
.tk-tally .tk-country { fill: var(--dim); }
.tk-tally .tk-count { fill: var(--fg); }
.tk-tally.now .tk-key,
.tk-tally.now .tk-count { fill: var(--demo-c1); }
.tk-tally.pinned .tk-key { fill: var(--demo-c4); }
.tk-bar { fill: var(--demo-c1); opacity: 0.8; }
.tk-box { fill: var(--fg-2); opacity: 0.55; }
.tk-box.now { fill: var(--demo-c1); opacity: 1; }
.tk-n { fill: var(--fg); font-size: var(--fig-tick-label); }
.tk-token { fill: var(--demo-c1); font-family: var(--font-mono); animation: tk-walk 0.55s ease-in-out both; pointer-events: none; }
@keyframes tk-walk {
  from { transform: translate(0, 0); opacity: 1; }
  85% { opacity: 1; }
  to { transform: translate(var(--dx), var(--dy)); opacity: 0; }
}
@media (prefers-reduced-motion: reduce) {
  .tk-token { animation: none; opacity: 0; }
}
</style>
