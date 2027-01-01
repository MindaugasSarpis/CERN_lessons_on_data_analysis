<!--
  HashBuckets — a hash table by hand: an id is turned into a number (the sum
  of its character codes), the remainder after dividing by the number of
  buckets names its bucket, and a lookup compares only the ids of that bucket.

    <HashBuckets src="p6_hash" class="fig-fill mt-sm" />

  Props
    src       the data file: ids [{ id, name, sum }] in the order they are
              dropped; lookups { name: id }; absent_sum; scan { name:
              comparisons, mean }; tables { buckets: { buckets { n: [names] },
              mean_comparisons, <lookup name> | absent: [bucket, comparisons] } }
    buckets   the number of buckets shown first (default 16)
    syncId    a suffix for a second copy on one slide

  Draws, in the slides' sans: (1) the id as characters over their codes, the
  sum, the division with its remainder, the bucket; (2) the buckets as boxes,
  one square per id dropped, the bucket in use outlined; (3) the names in that
  bucket in the order dropped, each comparison of a lookup lit in turn, ending
  "=" or "not there"; (4) the ids as squares in the order of the list, lit up
  to the comparisons a scan makes. A lookup or a bucket press with ids still
  to drop drops the rest first.

  The codes, the sums, the buckets and the comparisons are computed here from
  the ids and compared with the file's tables (an error in the console on a
  difference).

  Numbers checked (data2027/p6_hash.json; p6.json hash*)
    drop next id: PALANGA 595 = 37 × 16 + 3, VEJAYCHAY 600 → 8, KLAIPEDA 602 → 10
    16 buckets: 22 ids in 11 buckets, empty 0, 1, 11, 14, 15; mean 1.8, a scan 11.5
      VILNIUS 598 = 37 × 16 + 6, 1 comparison (a scan 21); VARENA 605 =
      37 × 16 + 13, KAUNAS, LAZDIJAI, VARENA: 3 (a scan 22); not a station
      LH000026731: 599 = 37 × 16 + 7, 4 comparisons, not there (a scan 22)
    8 buckets: sizes 3, 1, 3, 1, 3, 6, 1, 4; mean 2.4; VILNIUS 598 = 74 × 8 + 6: 1;
      VARENA 605 = 75 × 8 + 5: 6; not a station, bucket 7: 4
    4 buckets: sizes 6, 7, 4, 5; mean 3.4; VILNIUS 598 = 149 × 4 + 2: 4; VARENA
      605 = 151 × 4 + 1: 7; not a station, bucket 3: 5
    32 buckets: the same 11 groups in buckets 18–26, 28, 29; 21 empty; mean 1.8;
      VILNIUS 598 = 18 × 32 + 22: 1; VARENA bucket 29: 3; not a station, bucket 23: 4
-->
<script setup>
import { computed, onBeforeUnmount, watch } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  buckets: { type: Number, default: 16 },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const state = useDemoSync(`HashBuckets${props.syncId}`, { buckets: props.buckets, dropped: 0, lookup: null, lit: 0 })
const ready = computed(() => !!data.value)

const codesOf = (id) => Array.from(id, (c) => c.charCodeAt(0))
const sumOf = (id) => codesOf(id).reduce((a, b) => a + b, 0)
const ids = computed(() => data.value.ids.map((d) => ({ ...d, codes: codesOf(d.id), mine: sumOf(d.id) })))
const count = computed(() => ids.value.length)
const sizes = computed(() => Object.keys(data.value.tables).map(Number).sort((a, b) => a - b))
const n = computed(() => state.buckets)
const dropped = computed(() => Math.min(state.dropped, count.value))
const full = computed(() => dropped.value === count.value)

// every bucket of a table of m buckets, the first k ids dropped: the places (in ids) it holds
function fill(m, k) {
  const out = Array.from({ length: m }, () => [])
  for (let i = 0; i < k; i++) out[ids.value[i].mine % m].push(i)
  return out
}
const table = computed(() => fill(n.value, dropped.value))
const inUse = computed(() => table.value.filter((b) => b.length).length)
const meanOf = (t) => t.reduce((a, b) => a + (b.length * (b.length + 1)) / 2, 0) / count.value

// what a lookup does in a table of m buckets, all ids dropped
function find(name, m) {
  const id = data.value.lookups[name]
  const sum = sumOf(id)
  const chain = fill(m, count.value)[sum % m]
  const at = chain.findIndex((i) => ids.value[i].id === id)
  return { id, sum, bucket: sum % m, comparisons: at < 0 ? chain.length : at + 1, there: at >= 0 }
}

// the file's tables against what is computed here
watch(data, (d) => {
  if (!d) return
  const bad = (what) => console.error(`[HashBuckets] ${what} differs from ${props.src}.json`)
  for (const x of ids.value) if (x.mine !== x.sum) bad(`the sum of ${x.id}`)
  for (const m of sizes.value) {
    const t = d.tables[m]
    const mine = fill(m, count.value)
    if (JSON.stringify(mine.map((b) => b.map((i) => ids.value[i].name))) !== JSON.stringify(mine.map((_, b) => t.buckets[b]))) bad(`the buckets of ${m}`)
    if (Math.abs(meanOf(mine) - t.mean_comparisons) > 0.05) bad(`the mean of ${m} buckets`)
    for (const name of Object.keys(d.lookups)) {
      const f = find(name, m)
      const want = t[name] ?? t.absent
      if (f.bucket !== want[0] || f.comparisons !== want[1]) bad(`the lookup of ${name} in ${m} buckets`)
    }
  }
  if (sumOf(d.lookups['not a station'] ?? '') !== d.absent_sum && d.absent_sum != null) bad('the sum of the id that is not a station')
}, { immediate: true })

// the id on show: the one looked up, or the last one dropped
const look = computed(() => (state.lookup && full.value ? find(state.lookup, n.value) : null))
const focus = computed(() => {
  if (look.value) {
    const x = ids.value.find((d) => d.id === look.value.id)
    return { id: look.value.id, name: x ? x.name : `an id that is ${state.lookup}`, sum: look.value.sum, codes: codesOf(look.value.id), lookup: true }
  }
  if (!dropped.value) return null
  const x = ids.value[dropped.value - 1]
  return { id: x.id, name: x.name, sum: x.mine, codes: x.codes, lookup: false }
})
const bucket = computed(() => (focus.value ? focus.value.sum % n.value : null))
const division = computed(() => (focus.value ? `${focus.value.sum} = ${Math.floor(focus.value.sum / n.value)} × ${n.value} + ${bucket.value}` : ''))
const lit = computed(() => (look.value ? Math.min(state.lit, look.value.comparisons) : 0))
const done = computed(() => !!look.value && lit.value === look.value.comparisons)

// ---- the controls ------------------------------------------------------------------------------
let timer = 0
function stop() { if (timer) { clearInterval(timer); timer = 0 } }
onBeforeUnmount(stop)
function light() {
  stop()
  if (!state.lookup) return
  const end = find(state.lookup, state.buckets).comparisons
  if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { state.lit = end; return }
  state.lit = 0
  timer = setInterval(() => {
    if (state.lit >= end) stop()
    else state.lit += 1
  }, 300)
}
function drop(id) {
  stop()
  state.lookup = null
  state.lit = 0
  state.dropped = id === 'all' ? count.value : Math.min(count.value, dropped.value + 1)
}
function lookUp(name) {
  state.dropped = count.value
  state.lookup = name
  light()
}
function setBuckets(m) {
  state.dropped = count.value
  state.buckets = m
  light()
}
function reset() { stop(); state.$reset() }

const dropButtons = computed(() => [{ id: 'next', label: 'drop next id', disabled: full.value }, { id: 'all', label: 'drop all' }])
// the lookups in the order of the list, an id that is not in it last
const lookButtons = computed(() => {
  if (!ready.value) return []
  const place = (name) => { const i = ids.value.findIndex((d) => d.id === data.value.lookups[name]); return i < 0 ? Infinity : i }
  return Object.keys(data.value.lookups).sort((a, b) => place(a) - place(b)).map((name) => ({ id: name, label: name }))
})
const sizeButtons = computed(() => sizes.value.map((m) => ({ id: m, label: String(m) })))

const NB = '\u00a0'
const readout = computed(() => {
  if (!ready.value) return []
  const f = focus.value
  const l = look.value
  return [
    { label: 'ids dropped', value: `${fmt(dropped.value)} of ${fmt(count.value)}` },
    { label: 'sum of the codes', value: f ? fmt(f.sum) : NB },
    { wide: f ? division.value : NB },
    { label: 'bucket', value: f ? fmt(bucket.value) : NB, tone: 'accent' },
    { label: 'comparisons', value: l ? fmt(lit.value) : NB, note: l && done.value && !l.there ? 'not there' : undefined },
    { label: 'a scan', value: l ? fmt(data.value.scan[state.lookup]) : NB },
    { label: `mean over the ${fmt(count.value)}`, value: full.value ? fmt(meanOf(table.value), { digits: 1 }) : NB },
    { label: 'a scan, mean', value: full.value ? fmt(data.value.scan.mean, { digits: 1 }) : NB },
    { label: 'buckets in use', value: `${fmt(inUse.value)} of ${fmt(n.value)}` },
  ]
})

// ---- the drawing -------------------------------------------------------------------------------
const box = usePlotBox()
const PAD = 6
const CHAR = 8.8
const SQ = 12
// a number under every bucket while they fit; at 32 under every second one and under the bucket in use
const numbered = (b) => b.w >= 24 || b.on || (b.b % 2 === 0 && (bucket.value == null || Math.abs(b.b - bucket.value) !== 1))
const lay = computed(() => {
  const { w, h } = box
  const need = 290
  const gap = Math.max(0, Math.min(18, (h - need) / 3))
  const top = Math.max(0, (h - need - 3 * gap) / 2)
  const y1 = top
  const y2 = y1 + 60 + gap
  const y3 = y2 + 136 + gap
  const y4 = y3 + 58 + gap
  return { x0: PAD, W: Math.max(1, w - 2 * PAD), y1, y2, y3, y4 }
})
const chars = computed(() => {
  const f = focus.value
  if (!f) return []
  return Array.from(f.id, (c, i) => ({ c, code: f.codes[i], x: lay.value.x0 + 12 + i * 25 }))
})
const boxes = computed(() => {
  const L = lay.value
  const bw = L.W / n.value
  const q = Math.min(SQ, bw - 6)
  return table.value.map((held, b) => ({
    b,
    x: L.x0 + b * bw,
    w: bw,
    on: b === bucket.value,
    squares: held.map((i, k) => ({ i, x: L.x0 + b * bw + (bw - q) / 2, y: L.y2 + 22 + 96 - 4 - (k + 1) * (SQ + 1) + 1, q })),
  }))
})
// the names in the bucket in use, a cell each; in a lookup the first `lit` are compared
const chain = computed(() => {
  if (bucket.value == null) return { cells: [], end: null }
  const L = lay.value
  let x = L.x0
  const cells = table.value[bucket.value].map((i, k) => {
    const name = ids.value[i].name
    const w = name.length * CHAR + 14
    const cell = { i, name, x, w, lit: !!look.value && k < lit.value, hit: !!look.value && k < lit.value && ids.value[i].id === look.value.id }
    x += w + 6
    return cell
  })
  const end = look.value && done.value && !look.value.there ? { x: x + 4 } : null
  return { cells, end }
})
const scanRow = computed(() => {
  const L = lay.value
  const l = look.value
  const upTo = l ? data.value.scan[state.lookup] : 0
  return ids.value.map((x, i) => ({ i, x: L.x0 + i * 19, lit: i < upTo, hit: !!l && x.id === l.id }))
})
const label = computed(() => (ready.value ? `${fmt(dropped.value)} ids in ${fmt(n.value)} buckets${focus.value ? `; ${focus.value.id} in bucket ${bucket.value}` : ''}` : ''))
</script>

<template>
  <DemoFrame class="hb" :ready="ready" side="17rem" instruction="Drop the ids, look one up, then change the buckets.">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <g v-if="box.w > 0">
          <!-- 1: the id as codes, the sum, the division -->
          <text class="hb-label" :x="lay.x0" :y="lay.y1 + 13">{{ focus ? (focus.lookup ? `look up ${focus.name}` : `drop ${focus.name}`) : 'an id, as the codes of its characters' }}</text>
          <g v-for="(c, i) in chars" :key="i">
            <text class="hb-char" :x="c.x" :y="lay.y1 + 35" text-anchor="middle">{{ c.c }}</text>
            <text class="hb-code" :x="c.x" :y="lay.y1 + 54" text-anchor="middle">{{ c.code }}</text>
          </g>
          <template v-if="focus">
            <text class="hb-text" :x="lay.x0 + 292" :y="lay.y1 + 35">sum of the codes = {{ fmt(focus.sum) }}</text>
            <text class="hb-text" :x="lay.x0 + 292" :y="lay.y1 + 54">{{ division }}<tspan class="hb-num" dx="10">bucket {{ bucket }}</tspan></text>
          </template>

          <!-- 2: the buckets -->
          <text class="hb-label" :x="lay.x0" :y="lay.y2 + 13">{{ fmt(n) }} buckets, a square for each id dropped</text>
          <g v-for="b in boxes" :key="`${n}-${b.b}`" class="hb-box" :class="{ on: b.on }">
            <rect class="hb-frame" :x="b.x + 1.5" :y="lay.y2 + 22" :width="b.w - 3" height="96" rx="2" />
            <rect v-for="s in b.squares" :key="s.i" class="hb-sq" :x="s.x" :y="s.y" :width="s.q" :height="SQ" rx="1.5" />
            <text v-if="numbered(b)" class="hb-num" :x="b.x + b.w / 2" :y="lay.y2 + 133" text-anchor="middle">{{ b.b }}</text>
          </g>

          <!-- 3: the bucket in use, name by name -->
          <text class="hb-label" :x="lay.x0" :y="lay.y3 + 13">{{ bucket == null ? 'the bucket in use' : `bucket ${bucket}, in the order dropped` }}{{ look ? ': compared one by one' : '' }}</text>
          <g v-for="c in chain.cells" :key="c.i" class="hb-name" :class="{ lit: c.lit, hit: c.hit }">
            <rect :x="c.x" :y="lay.y3 + 21" :width="c.w" height="22" rx="2" />
            <text :x="c.x + c.w / 2" :y="lay.y3 + 37" text-anchor="middle">{{ c.name }}</text>
            <text v-if="c.lit" class="hb-mark" :x="c.x + c.w / 2" :y="lay.y3 + 57" text-anchor="middle">{{ c.hit ? '=' : '≠' }}</text>
          </g>
          <text v-if="chain.end" class="hb-text" :x="chain.end.x" :y="lay.y3 + 37">not there</text>
          <text v-if="bucket != null && !chain.cells.length" class="hb-label" :x="lay.x0" :y="lay.y3 + 37">empty</text>

          <!-- 4: a scan of the list -->
          <text class="hb-label" :x="lay.x0" :y="lay.y4 + 13">a scan of the {{ fmt(count) }} ids{{ look ? `: ${fmt(data.scan[state.lookup])} comparisons` : '' }}</text>
          <rect v-for="s in scanRow" :key="s.i" class="hb-scan" :class="{ lit: s.lit, hit: s.hit }" :x="s.x" :y="lay.y4 + 21" width="14" height="14" rx="1.5" />
        </g>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="dropButtons" @press="drop" />
      <DemoButtons :buttons="lookButtons" :active="state.lookup" @press="lookUp" />
      <DemoButtons label="buckets" :buttons="sizeButtons" :active="state.buckets" reset @press="setBuckets" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.hb text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; font-size: var(--fig-tick-label); }
.hb-label { fill: var(--dim); }
.hb-text { fill: var(--fg); }
.hb text.hb-char { fill: var(--demo-c1); font-family: var(--font-mono); font-size: var(--fig-axis-label); }
.hb-code { fill: var(--fg-2); }
.hb-num { fill: var(--demo-c4); }
.hb-frame { fill: none; stroke: var(--hair-strong); stroke-width: 1; }
.hb-box.on .hb-frame { stroke: var(--demo-c1); stroke-width: 2; }
.hb-sq { fill: var(--fg-2); opacity: 0.75; }
.hb-box.on .hb-sq { fill: var(--demo-c1); opacity: 1; }
.hb-name rect { fill: none; stroke: var(--hair-strong); stroke-width: 1; }
.hb-name text { fill: var(--fg-2); }
.hb-name.lit rect { stroke: var(--demo-c1); stroke-width: 2; }
.hb-name.lit text { fill: var(--fg); }
.hb-name.hit rect { fill: color-mix(in srgb, var(--demo-c1) 22%, transparent); }
.hb-name text.hb-mark { fill: var(--demo-c1); font-size: var(--fig-axis-label); }
.hb-scan { fill: none; stroke: var(--dim); stroke-width: 1; opacity: 0.6; }
.hb-scan.lit { fill: var(--demo-c2); stroke: var(--demo-c2); opacity: 1; }
.hb-scan.hit { stroke: var(--fg); stroke-width: 2; }
</style>
