<!--
  ListArrayMemory — the same masses in Python as a list and as an array, in
  memory. A list is a header and a row of 8-byte addresses, each pointing to a
  24-byte float object somewhere else; an array is a header and the 8-byte
  values themselves, in one block.

    ---
    class: demo
    ---
    # A List Holds Addresses, an Array Holds the **Values**
    <ListArrayMemory src="p02_listarray" class="fig-fill mt-sm" />

  Props
    src      the data file (data2027/<src>.json, written by
             figures/src/data2027/p2_02_inside_a_computer.py; sys.getsizeof on
             64-bit CPython): stops ({ n, list_bytes, places, objects_bytes,
             list_total, array_bytes }), list_header_bytes, address_bytes,
             float_object_bytes, float_object_parts (the last one is the
             value), array_value_bytes, first_masses
    start    the number of masses it opens on (4; a stop of the file)
    syncId   a suffix for a second copy on one slide

  Controls: a slider over the stops of the file (1 … 91 583 masses), the
  buttons "list" and "array", "reset" (back to `start`, as a list).
  Readout: n; the bytes in all and a mass, as a list and as an array; the
  list's bytes as the list itself + its objects; list ÷ array.

  Draws, while every mass has a string in first_masses (n ≤ 8): the row of
  the list or of the array, schematic (the bytes are written, not drawn to
  scale).
    list    the header, then one cell a place: a filled place holds an address
            and an arrow leaves it for its float object; a spare place is
            dashed and empty. Under the row the float objects, in another
            order than the list's (each keeps its position when n changes), each
            in its parts, with the mass in the last part.
    array   the header, then one cell a mass, holding the value; under the
            row, one line: nothing of it is elsewhere in memory.
  Past that, to scale: two bars on one linear axis of bytes, "as a list"
  (header, addresses, spare places, then the float objects: the parts before
  the value, and the values) and "as an array" (header, values), and under
  the list's bar a ruler in lengths of the array. The bar of the view chosen
  is drawn in full, the other one faint, but for its values.
  The accent is the values themselves, in every view: the same fill in the
  list's bar and in the array's, whichever is chosen.

  The component holds no number of its own: sizes are the file's, and what is
  derived is written as its sum. "Bytes a mass" is the total divided by n,
  rounded here to one decimal (2 998 976 ÷ 91 583 = 32.746 → 32.7, as the
  slides write it; the file's list_per_mass is already rounded to 32.75).
  No motion.

  Numbers checked (data2027/p02_listarray.json):
    n = 1        list 56 + 4 × 8 = 88, 3 places spare; 1 object, 24;
                 112 as a list; array 80 + 8 = 88; 112.0 and 88.0 a mass; 1.27
    n = 4        list 56 + 4 × 8 = 88, no spare place; objects 4 × 24 = 96;
                 184 as a list; array 80 + 4 × 8 = 112; 46.0 and 28.0; 1.64
    n = 7        list 56 + 8 × 8 = 120, 1 place spare; objects 7 × 24 = 168;
                 288 as a list; array 80 + 56 = 136; 41.1 and 19.4; 2.12
    n = 91 583   list 56 + 100 116 × 8 = 800 984: addresses 732 664, spare
                 places 8533 × 8 = 68 264; objects 91 583 × 24 = 2 197 992
                 (reference count and type 1 465 328, value 732 664);
                 2 998 976 as a list; array 80 + 732 664 = 732 744;
                 32.7 and 8.0 a mass; 2 998 976 ÷ 732 744 = 4.09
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
import { linear, niceStep, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { THIN, fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  start: { type: Number, default: 4 },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const stops = computed(() => data.value?.stops ?? [])
const ready = computed(() => stops.value.length > 0)
const state = useDemoSync(`ListArrayMemory${props.syncId}`, { i: null, view: 'list' })

const opening = computed(() => Math.max(0, stops.value.findIndex((s) => s.n === props.start)))
const index = computed({
  get: () => Math.max(0, Math.min(stops.value.length - 1, state.i ?? opening.value)),
  set: (v) => { state.i = v },
})
const cur = computed(() => stops.value[index.value] ?? null)
const asArray = computed(() => state.view === 'array')
// every cell is drawn while each mass has its string in the file
const drawn = computed(() => !!cur.value && cur.value.n <= (data.value?.first_masses?.length ?? 0))

// ---- the bytes of each part, from the file's sizes ----
const P = computed(() => {
  const d = data.value
  const c = cur.value
  if (!d || !c) return null
  const names = d.float_object_parts
  const partBytes = d.float_object_bytes / names.length
  const values = c.n * d.array_value_bytes
  return {
    header: d.list_header_bytes,
    addresses: c.n * d.address_bytes,
    spare: (c.places - c.n) * d.address_bytes,
    sparePlaces: c.places - c.n,
    before: c.objects_bytes - c.n * partBytes,            // the parts before the value
    objectValues: c.n * partBytes,
    partBytes,
    beforeName: names.slice(0, -1).join(' and '),
    valueName: names[names.length - 1],
    arrayHeader: c.array_bytes - values,
    values,
  }
})
const many = (n, one, more) => `${fmt(n)} ${n === 1 ? one : more}`

// ---- n ≤ 8: every cell and every object ----
const box = usePlotBox()
const gcd = (a, b) => (b ? gcd(b, a % b) : a)
const cells = computed(() => {
  const d = data.value
  const c = cur.value
  const p = P.value
  if (!d || !c || !p || !box.w || !drawn.value) return null
  const L = 1
  const W = box.w - 2 * L
  const H = box.h
  const S = d.first_masses.length                          // the objects there is room for
  const widest = Math.max(...stops.value.filter((s) => s.n <= S).map((s) => s.places))
  const hw = 24
  const cw = Math.min(84, (W - hw) / widest)
  const rowTop = 44
  const rowH = 34
  const rowBot = rowTop + rowH
  const x0 = L + hw

  // the float objects: two rows, the lower row under the gaps of the upper one
  const names = d.float_object_parts
  const ph = 19
  const oh = names.length * ph
  const ow = Math.max(100, Math.min(124, W * 0.185))
  const pitch = (W - ow) / (S - 1)
  const capY = H - 7
  const bTop = capY - 22 - oh
  const aTop = bTop - oh - Math.max(8, Math.min(28, 12 + (H - 300) * 0.4))
  const kink = aTop - 16
  let step = 3
  while (gcd(step, S) !== 1) step += 1                     // every slot taken once
  const objects = []
  const arrows = []
  for (let i = 0; i < c.n; i++) {
    const s = (i * step) % S
    const low = s % 2 === 1
    const x = L + s * pitch
    const y = (low ? bTop : aTop) + (((s * 7) % 5) - 2) * 2
    objects.push({
      i, x, y,
      parts: names.map((name, j) => ({ j, y: y + j * ph, name, value: j === names.length - 1 })),
      mass: d.first_masses[i],
    })
    const cx = x0 + (i + 0.5) * cw
    const ox = x + ow / 2
    arrows.push({
      i, cx, cy: rowBot,
      d: `M${cx.toFixed(1)} ${rowBot}v5L${ox.toFixed(1)} ${kink.toFixed(1)}V${(y - 8).toFixed(1)}`,
      head: `M${ox.toFixed(1)} ${(y - 1).toFixed(1)}l-4.5 -9h9z`,
    })
  }

  const places = asArray.value ? c.n : c.places
  const row = []
  for (let i = 0; i < places; i++) {
    row.push({ i, x: x0 + i * cw, filled: i < c.n, mass: d.first_masses[i] })
  }
  const lane = asArray.value
    ? `the array: header ${fmt(p.arrayHeader)} + ${many(c.n, 'value', 'values')} × ${fmt(d.array_value_bytes)} = ${fmt(c.array_bytes)} bytes`
    : `the list: header ${fmt(p.header)} + ${many(c.places, 'place', 'places')} × ${fmt(d.address_bytes)} = ${fmt(c.list_bytes)} bytes${p.sparePlaces ? `; ${many(p.sparePlaces, 'place', 'places')} spare` : ''}`
  const caption = `${many(c.n, 'float object', 'float objects')} × ${fmt(d.float_object_bytes)} = ${fmt(c.objects_bytes)} bytes, ${c.n === 1 ? '' : 'each '}elsewhere in memory; a part is ${fmt(p.partBytes)} bytes`
  const inBlock = `${many(c.n, 'value', 'values')} in the block itself; nothing elsewhere in memory`
  return { L, W, hw, cw, rowTop, rowH, rowBot, ow, ph, oh, capY, row, objects, arrows, lane, caption, inBlock }
})

// ---- past 8: both to scale, on one axis of bytes ----
// the width of a text of the plot, a little over what the sans draws
function widthOf(text) {
  let w = 0
  for (const ch of String(text)) w += ch === ' ' ? 0.28 : ch === THIN ? 0.16 : '.,:;'.includes(ch) ? 0.3 : /\d/.test(ch) ? 0.62 : 0.58
  return w * 13.75
}
function legend(x0, lead, items, indent = 0) {
  let x = x0 + indent
  const out = { lead: lead ? { x: x0, text: lead } : null, items: [] }
  for (const it of items) {
    out.items.push({ ...it, x, tx: x + 17 })
    x += 17 + widthOf(it.text) + 16
  }
  return out
}
const scale = computed(() => {
  const d = data.value
  const c = cur.value
  const p = P.value
  if (!d || !c || !p || !box.w || drawn.value) return null
  const L = 1
  const W = box.w - 2 * L
  const u = Math.max(0.82, Math.min(1.3, box.h / 290))
  const total = Math.max(c.list_total, c.array_bytes)
  const step = niceStep(total, 6)
  const top = Math.ceil(total / step - 1e-9) * step
  const x = linear(0, top, L, L + W)
  const run = (parts) => {
    let at = 0
    return parts.map(([kind, bytes]) => {
      const seg = { kind, x: x(at), w: Math.max(0, x(at + bytes) - x(at)) }
      at += bytes
      return seg
    })
  }
  const bh = 32
  const lane1 = 16 * u
  const b1 = lane1 + 9
  const ruler = b1 + bh + 9
  const rulerText = ruler + 18
  const g1 = rulerText + 24 * u
  const g2 = g1 + 19
  const lane2 = g2 + 34 * u
  const b2 = lane2 + 9
  const g3 = b2 + bh + 20
  const axis = g3 + 26 * u
  const count = Math.round(top / step)
  const every = W / count < 1.5 * widthOf(fmt(top)) + 12 ? 2 : 1         // room for every tick's number, or every second
  const ticks = []
  for (let k = 0; k <= count; k++) {
    const v = k * step
    const text = k % every === 0 ? fmt(v) : ''
    ticks.push({ k, x: x(v), text, anchor: k === 0 ? 'start' : x(v) + widthOf(text) / 2 > L + W ? 'end' : 'middle' })
  }
  const arrays = []
  for (let k = 1; k * c.array_bytes <= c.list_total; k++) {
    const text = many(k, 'array', 'arrays')
    arrays.push({ k, x: x(k * c.array_bytes), text, anchor: x(k * c.array_bytes) + widthOf(text) / 2 > L + W ? 'end' : 'middle' })
  }
  const leads = [`the list, ${fmt(c.list_bytes)}:`, `float objects, ${fmt(c.objects_bytes)}:`]
  const indent = Math.max(...leads.map(widthOf)) + 8
  return {
    L, W, bh, lane1, b1, ruler, rulerText, lane2, b2, axis,
    list: run([['hdr', p.header], ['addr', p.addresses], ['spare', p.spare], ['before', p.before], ['val', p.objectValues]]),
    array: run([['hdr', p.arrayHeader], ['val', p.values]]),
    arrays,
    rulerEnd: arrays.length ? arrays[arrays.length - 1].x : L,
    legends: [
      { y: g1, ...legend(L, leads[0], [
        { kind: 'hdr', text: `header ${fmt(p.header)}` },
        { kind: 'addr', text: `addresses ${fmt(p.addresses)}` },
        { kind: 'spare', text: `spare places ${fmt(p.spare)}` },
      ], indent) },
      { y: g2, ...legend(L, leads[1], [
        { kind: 'before', text: `${p.beforeName} ${fmt(p.before)}` },
        { kind: 'val', text: `${p.valueName} ${fmt(p.objectValues)}` },
      ], indent) },
    ],
    arrayLegend: { y: g3, ...legend(L, '', [
      { kind: 'hdr', text: `header ${fmt(p.arrayHeader)}` },
      { kind: 'val', text: `values ${fmt(p.values)}` },
    ]) },
    ticks,
    tickText: axis + 21,
    title: axis + 39,
    laneList: `as a list: ${fmt(c.list_total)} bytes`,
    laneArray: `as an array: ${fmt(c.array_bytes)} bytes`,
  }
})

// ---- the side column ----
const buttons = [{ id: 'list', label: 'list' }, { id: 'array', label: 'array' }]
const readout = computed(() => {
  const c = cur.value
  if (!c) return null
  return {
    head: [{ wide: many(c.n, 'mass', 'masses'), tone: 'accent' }],
    table: [
      { name: 'in all', list: fmt(c.list_total), array: fmt(c.array_bytes) },
      { name: 'a mass', list: fmt(c.list_total / c.n, { digits: 1 }), array: fmt(c.array_bytes / c.n, { digits: 1 }) },
    ],
    note: `list ${fmt(c.list_bytes)} + objects ${fmt(c.objects_bytes)}`,
    ratio: fmt(c.list_total / c.array_bytes, { digits: 2 }),
  }
})
const label = computed(() => (cur.value ? `${cur.value.n} masses: ${cur.value.list_total} bytes as a list, ${cur.value.array_bytes} bytes as an array` : ''))
</script>

<template>
  <DemoFrame class="lam" :ready="ready" side="13rem" instruction="Slide the number of masses; press list or array.">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <!-- every cell: the row, and for a list its float objects -->
        <template v-if="cells">
          <text class="lam-t lam-lane" :x="cells.L" :y="16">{{ cells.lane }}</text>
          <text class="lam-t lam-dim" :x="cells.L" :y="cells.rowTop - 6">header</text>
          <rect class="lam-box lam-header" :x="cells.L" :y="cells.rowTop" :width="cells.hw" :height="cells.rowH" />

          <template v-if="!asArray">
            <g v-for="a in cells.arrows" :key="`a${a.i}`">
              <path class="lam-arrow" :d="a.d" />
              <path class="lam-head" :d="a.head" />
            </g>
            <g v-for="o in cells.objects" :key="`o${o.i}`">
              <g v-for="q in o.parts" :key="q.j" :class="{ 'lam-value': q.value }">
                <rect class="lam-box" :x="o.x + 1" :y="q.y" :width="cells.ow - 2" :height="cells.ph" />
                <text class="lam-t" :class="q.value ? 'lam-mass' : 'lam-dim'" :x="o.x + cells.ow / 2" :y="q.y + cells.ph / 2 + 0.5" text-anchor="middle" dominant-baseline="central">{{ q.value ? o.mass : q.name }}</text>
              </g>
              <rect class="lam-object" :x="o.x + 1" :y="o.y" :width="cells.ow - 2" :height="cells.oh" rx="3" />
            </g>
            <text class="lam-t lam-lane" :x="cells.L" :y="cells.capY">{{ cells.caption }}</text>
          </template>

          <g v-for="r in cells.row" :key="`r${r.i}`" :class="{ 'lam-value': asArray, 'lam-spare': !r.filled }">
            <rect class="lam-box" :x="r.x" :y="cells.rowTop" :width="cells.cw" :height="cells.rowH" />
            <text v-if="r.filled" class="lam-t" :class="asArray ? 'lam-mass' : 'lam-address'" :x="r.x + cells.cw / 2" :y="cells.rowTop + cells.rowH / 2" text-anchor="middle" dominant-baseline="central">{{ asArray ? r.mass : 'address' }}</text>
          </g>
          <template v-if="!asArray">
            <circle v-for="a in cells.arrows" :key="`d${a.i}`" class="lam-dot" :cx="a.cx" :cy="a.cy" r="3" />
          </template>
          <text v-else class="lam-t lam-lane" :x="cells.L" :y="cells.rowBot + 24">{{ cells.inBlock }}</text>
        </template>

        <!-- to scale: the list and the array on one axis of bytes -->
        <template v-else-if="scale">
          <g :class="{ 'lam-off': asArray }">
            <text class="lam-t lam-name" :x="scale.L" :y="scale.lane1">{{ scale.laneList }}</text>
            <rect v-for="s in scale.list" :key="s.kind" :class="`lam-seg lam-seg-${s.kind}`" :x="s.x" :y="scale.b1" :width="s.w" :height="scale.bh" />
            <line class="lam-rule" :x1="scale.L" :x2="scale.rulerEnd" :y1="scale.ruler" :y2="scale.ruler" />
            <line class="lam-rule" :x1="scale.L" :x2="scale.L" :y1="scale.ruler - 4" :y2="scale.ruler + 4" />
            <g v-for="a in scale.arrays" :key="a.k">
              <line class="lam-rule" :x1="a.x" :x2="a.x" :y1="scale.ruler - 4" :y2="scale.ruler + 4" />
              <text class="lam-t lam-dim" :x="a.x" :y="scale.rulerText" :text-anchor="a.anchor">{{ a.text }}</text>
            </g>
            <g v-for="g in scale.legends" :key="g.y">
              <text class="lam-t lam-dim" :x="g.lead.x" :y="g.y">{{ g.lead.text }}</text>
              <g v-for="it in g.items" :key="it.kind">
                <rect :class="`lam-seg lam-seg-${it.kind}`" :x="it.x" :y="g.y - 11" width="12" height="12" />
                <text class="lam-t lam-key" :x="it.tx" :y="g.y">{{ it.text }}</text>
              </g>
            </g>
          </g>
          <g :class="{ 'lam-off': !asArray }">
            <text class="lam-t lam-name" :x="scale.L" :y="scale.lane2">{{ scale.laneArray }}</text>
            <rect v-for="s in scale.array" :key="s.kind" :class="`lam-seg lam-seg-${s.kind}`" :x="s.x" :y="scale.b2" :width="s.w" :height="scale.bh" />
            <g v-for="it in scale.arrayLegend.items" :key="it.kind">
              <rect :class="`lam-seg lam-seg-${it.kind}`" :x="it.x" :y="scale.arrayLegend.y - 11" width="12" height="12" />
              <text class="lam-t lam-key" :x="it.tx" :y="scale.arrayLegend.y">{{ it.text }}</text>
            </g>
          </g>
          <line class="lam-axis" :x1="scale.L" :x2="scale.L + scale.W" :y1="scale.axis" :y2="scale.axis" />
          <g v-for="t in scale.ticks" :key="t.k">
            <line class="lam-axis" :x1="t.x" :x2="t.x" :y1="scale.axis" :y2="scale.axis + 6" />
            <text v-if="t.text" class="lam-t lam-dim" :x="t.x" :y="scale.tickText" :text-anchor="t.anchor">{{ t.text }}</text>
          </g>
          <text class="lam-t lam-dim" :x="scale.L + scale.W / 2" :y="scale.title" text-anchor="middle">bytes</text>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoSlider v-if="ready" v-model="index" label="masses" :min="0" :max="stops.length - 1" :step="1" :text="fmt(cur.n)" />
      <DemoButtons :buttons="buttons" :active="asArray ? 'array' : 'list'" reset @press="(id) => (state.view = id)" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="readout" :rows="readout.head">
        <table class="demo-table">
          <thead>
            <tr><th>bytes</th><th :class="{ 'lam-pick': !asArray }">list</th><th :class="{ 'lam-pick': asArray }">array</th></tr>
          </thead>
          <tbody>
            <tr v-for="r in readout.table" :key="r.name">
              <td>{{ r.name }}</td><td :class="{ 'lam-pick': !asArray }">{{ r.list }}</td><td :class="{ 'lam-pick': asArray }">{{ r.array }}</td>
            </tr>
          </tbody>
        </table>
        <div class="demo-row-note lam-note">{{ readout.note }}</div>
        <span class="demo-row-label">list ÷ array</span>
        <span class="demo-row-value">{{ readout.ratio }}</span>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
/* Every class starts with lam-; the marks carry this component's scope
   because they are written in its template (the slots of DemoPlot). */
.lam-t { font-family: var(--font-sans); font-variant-numeric: tabular-nums; font-size: var(--fig-tick-label); fill: var(--fg); }
.lam-lane { fill: var(--fg-2); }
.lam-dim { fill: var(--dim); }
.lam-address { fill: var(--fg-2); }
.lam-mass { fill: var(--fg); font-variant-numeric: normal; }
.lam-name { fill: var(--fg); font-size: var(--fig-axis-label); }
.lam-key { fill: var(--fg-2); }

.lam-box { fill: var(--bg); stroke: var(--hair-strong); stroke-width: 1.2; }
.lam-header { fill: color-mix(in srgb, var(--fg) 18%, var(--bg)); }
.lam-object { fill: none; stroke: var(--fg-2); stroke-width: 1.3; }
.lam-value .lam-box { fill: color-mix(in srgb, var(--demo-c1) 16%, var(--bg)); stroke: var(--demo-c1); }
.lam-spare .lam-box { fill: none; stroke: var(--dim); stroke-dasharray: 4 3; }
.lam-arrow { fill: none; stroke: var(--fg-2); stroke-width: 1.3; stroke-linejoin: round; }
.lam-head, .lam-dot { fill: var(--fg-2); }

.lam-seg { stroke: var(--bg); stroke-width: 1; }
.lam-seg-hdr { fill: color-mix(in srgb, var(--fg) 74%, var(--bg)); }
.lam-seg-addr { fill: color-mix(in srgb, var(--fg) 48%, var(--bg)); }
.lam-seg-before { fill: color-mix(in srgb, var(--fg) 26%, var(--bg)); }
.lam-seg-val { fill: var(--demo-c1); }
.lam-seg-spare { fill: none; stroke: var(--dim); stroke-dasharray: 3 3; }
.lam-rule { stroke: var(--dim); stroke-width: 1.2; }
.lam-axis { stroke: var(--dim); stroke-width: 1.2; }
/* the bar not chosen is faint, but for its values: they are the same bytes, in the same colour, in both bars */
.lam-off .lam-t, .lam-off .lam-rule, .lam-off .lam-seg:not(.lam-seg-val) { opacity: 0.55; }

.lam th.lam-pick, .lam td.lam-pick { color: var(--fg); }
.lam-note { margin-top: 0.15rem; }
</style>
