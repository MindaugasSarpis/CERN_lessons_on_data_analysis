<!--
  MarinerKey — Mariner 4's first picture of Mars (15 July 1965) as a square
  grid of its numbers, and the picture a key makes of them. It opens with the
  numbers alone; a key gives each number a colour, and another key gives the
  same numbers another picture.

    <MarinerKey src="p01_mariner4" class="fig-fill mt-sm" />

  Props
    src      the data file (data2027/<src>.json, written by mariner4() of
             figures/src/data2027/p1_01_information_and_data.py): grids (n × n
             numbers 0 to 63, dark high, read from NASA's scan PIA14032),
             range_25 (least and greatest of the 25 × 25 grid), key_1965
             (the six crayon colours of the hand-drawn key, dark first),
             camera (lines, samples, bits, levels)
    syncId   a suffix for a second copy on one demo slide

  Controls
    1965 key     six bands of numbers, one crayon each: the darkest crayon for
                 the highest numbers. A second press takes the key off again.
    wrong key    the same bands, the crayons in the reverse order.
    grey         one grey for each of the 64 values: 63 black, 0 white (no
                 bands, so the slider rests).
    numbers      the numbers in the cells, on or off (the coarsest grid only:
                 a cell of a finer grid is too small for two digits).
    25 × 25, 50 × 50   the grids of the file.
    band width   how many numbers one crayon takes, 1 to 11. Moved with no key
                 on, it puts the 1965 key on.
    reset        the opening state: 25 × 25, numbers only, no key.
    A press on a cell marks it: its row, column, number and band in the
    readout, its band lit in the key, a pointer at its number on the strip.
    A second press on it, or a change of grid, lets it go.

  Readout: numbers (n × n and their count), of the camera's (lines × samples
  and their count), one number (bits, values), key, coloured (the cells the
  key gives a colour, of all); with a cell marked, a line with its row,
  column, number and band ("no crayon" below the last band).

  How a key is cut. The bands start at the greatest number of the picture
  (range_25) and go down, each `band width` numbers wide. The opening width
  is the least whole number with which six bands cover the picture's range:
  ceil((63 − 14 + 1) ÷ 6) = 9. The slider ends at ceil(64 ÷ 6) = 11, where
  six bands cover all 64 values. A number below the last band has no crayon:
  its cell stays as it is drawn with no key. Nothing is clamped.

  Draws (SVG: rects, lines, text and one pointer): the cells; beside them,
  with a key on, a strip of the 64 values (63 at the top) in the colours the
  key gives them, and a row for each band, its crayon and its range, joined
  to its place on the strip; a last row in --dim for the numbers left with no
  crayon. The crayon colours are content of the scan and come from the file;
  every other colour is a token. The numbers in the cells are set to the cell
  (0.66 of its side), below the figures' tick size: 625 of them share a
  square the height of the plot.

  Numbers checked (data2027/p01_mariner4.json; p1.json mariner4.*)
    25 × 25 = 625 numbers, least 14, greatest 63; 50 × 50 = 2500, 14 to 63
    the camera: 200 × 200 = 40 000 numbers, 6 bits, 64 values
    crayons, dark first: #9d5f4d #cf6450 #eea163 #f8eed2 #f4dba3 #f9e45b
    width 9 (opening): 63–55, 54–46, 45–37, 36–28, 27–19, 18–10;
      cells 250, 39, 60, 131, 100, 45 = 625 of 625 (50 × 50: 2500 of 2500)
    width 1: 63, 62, 61, 60, 59, 58; 241 of 625 coloured
    width 6: 63–58 … 33–28; 480 of 625 (50 × 50: 1898 of 2500)
    width 11: 63–53 … 19–9, 8–0; 625 of 625, no cell in the last band
    row 1, column 1 = 53; row 12, column 24 = 63; row 15, column 5 = 14 (the
      least): band 18–10 at width 9, no crayon at width 6 (27–0 are left)
    50 × 50: row 30, column 10 = 15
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
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, default: 'p01_mariner4' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const sizes = computed(() => Object.keys(data.value?.grids ?? {}).map(Number).filter((n) => n > 0).sort((a, b) => a - b))
const ready = computed(() => sizes.value.length > 0
  && (data.value?.key_1965?.bands?.length ?? 0) > 0
  && data.value?.range_25?.length === 2
  && data.value?.camera?.levels > 1)

// key: none, k1965, wrong, grey. width, grid: null = the opening one, read from the file.
const state = useDemoSync(`MarinerKey${props.syncId}`, { key: 'none', width: null, grid: null, numbers: true, pick: null })

// ---- the numbers ----
const n = computed(() => (sizes.value.includes(state.grid) ? state.grid : sizes.value[0]))
const cells = computed(() => {
  const g = data.value.grids[String(n.value)]
  const out = []
  for (let r = 0; r < n.value; r++) for (let c = 0; c < n.value; c++) out.push({ i: r * n.value + c, r, c, v: g[r][c] })
  return out
})
const levels = computed(() => data.value.camera.levels)
const top = computed(() => levels.value - 1)

// ---- the key ----
const crayons = computed(() => {
  const k = data.value.key_1965
  const list = k.bands.map((b) => b.hex)
  return k.dark_first === false ? list.reverse() : list            // dark first
})
const ownWidth = computed(() => {
  const [lo, hi] = data.value.range_25
  return Math.ceil((hi - lo + 1) / crayons.value.length)
})
const maxWidth = computed(() => Math.ceil(levels.value / crayons.value.length))
const width = computed({
  get: () => Math.min(maxWidth.value, Math.max(1, Math.round(state.width ?? ownWidth.value))),
  set: (v) => {
    state.width = v
    if (state.key === 'none') state.key = 'k1965'
  },
})
const banded = computed(() => state.key === 'k1965' || state.key === 'wrong')
const bands = computed(() => {
  if (!banded.value) return []
  const hi = data.value.range_25[1]
  const cols = state.key === 'wrong' ? [...crayons.value].reverse() : crayons.value
  return cols.map((hex, k) => {
    const from = hi - k * width.value
    const to = Math.max(0, from - width.value + 1)
    return { k, from, to, hex, text: from === to ? `${from}` : `${from}\u2013${to}` }
  }).filter((b) => b.from >= 0)
})
const bandOf = (v) => bands.value.find((b) => v <= b.from && v >= b.to) ?? null

// The ink on a colour: the token of the background on a light one, of the text on a dark one.
// 0.179 is the luminance on which black and white ink have the same contrast.
const EVEN = Math.sqrt(1.05 * 0.05) - 0.05
const lin = (c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4)
const luminance = (r, g, b) => 0.2126 * lin(r / 255) + 0.7152 * lin(g / 255) + 0.0722 * lin(b / 255)
const hexLuminance = (hex) => luminance(...[1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16)))

// value → { fill, ink }; fill null = no colour in this key
const lut = computed(() => {
  const out = []
  for (let v = 0; v <= top.value; v++) {
    if (state.key === 'grey') {
      const g = Math.round((255 * (top.value - v)) / top.value)
      out.push({ fill: `rgb(${g},${g},${g})`, ink: luminance(g, g, g) > EVEN ? 'dk' : 'lt' })
    } else {
      const b = bandOf(v)
      out.push(b ? { fill: b.hex, ink: hexLuminance(b.hex) > EVEN ? 'dk' : 'lt' } : { fill: null, ink: '' })
    }
  }
  return out
})
const coloured = computed(() => cells.value.reduce((s, c) => s + (lut.value[c.v]?.fill ? 1 : 0), 0))

// ---- the drawing ----
const box = usePlotBox()
const GAP = 20                                        // the grid to the strip, px
const STRIP = 18
const LEAD = 24                                       // the strip to a band's row
const LEGEND = 92                                     // a crayon and its range
const ROW = 32
const geo = computed(() => {
  const { w, h } = box
  const side = GAP + STRIP + LEAD + LEGEND
  const S = Math.max(0, Math.floor(Math.min(h - 2, w - side)))
  const x0 = Math.round(Math.max(0, (w - S - side) / 2))
  const y0 = Math.round((h - S) / 2)
  const sx = x0 + S + GAP
  const row = Math.min(ROW, S / (crayons.value.length + 2))
  return { S, x0, y0, cell: S / n.value, u: S / levels.value, sx, lx: sx + STRIP + LEAD, row }
})
// The rows of the key: one a band, at the height of its place on the strip where
// there is room, else the nearest free place; then the numbers with no crayon.
const legend = computed(() => {
  if (!banded.value || !bands.value.length) return []
  const g = geo.value
  const mid = (from, to) => g.y0 + (top.value - (from + to) / 2 + 0.5) * g.u
  const range = (from, to) => (from === to ? `${from}` : `${from}\u2013${to}`)
  const rows = bands.value.map((b) => ({ ...b, id: `b${b.k}`, cy: mid(b.from, b.to) }))
  const first = bands.value[0]
  const last = bands.value[bands.value.length - 1]
  if (first.from < top.value) rows.unshift({ id: 'above', from: top.value, to: first.from + 1, hex: null, text: range(top.value, first.from + 1), cy: mid(top.value, first.from + 1) })
  if (last.to > 0) rows.push({ id: 'below', from: last.to - 1, to: 0, hex: null, text: range(last.to - 1, 0), cy: mid(last.to - 1, 0) })
  let edge = g.y0 - g.row / 2
  for (const r of rows) { r.y = Math.max(r.cy, edge + g.row); edge = r.y }
  edge = g.y0 + g.S + g.row / 2
  for (let i = rows.length - 1; i >= 0; i--) { rows[i].y = Math.min(rows[i].y, edge - g.row); edge = rows[i].y }
  return rows
})
// Two digits need a cell of about 11 px: the coarsest grid has it, a finer one has not.
const canNumber = computed(() => geo.value.cell >= 11)
const showNumbers = computed(() => state.numbers && canNumber.value)
const strip = computed(() => lut.value.map((l, v) => ({ v, fill: l.fill })))
const picked = computed(() => (state.pick != null && state.pick >= 0 && state.pick < cells.value.length ? cells.value[state.pick] : null))
const pickedRow = computed(() => (picked.value ? legend.value.find((r) => picked.value.v <= r.from && picked.value.v >= r.to) ?? null : null))

function press(pt) {
  const g = geo.value
  if (!(g.cell > 0)) return
  const c = Math.floor((pt.x - g.x0) / g.cell)
  const r = Math.floor((pt.y - g.y0) / g.cell)
  if (c < 0 || r < 0 || c >= n.value || r >= n.value) return
  const i = r * n.value + c
  state.pick = state.pick === i ? null : i
}

// ---- controls and readout ----
const keyButtons = [
  { id: 'k1965', label: '1965 key', title: 'six bands, the darkest crayon for the highest numbers' },
  { id: 'wrong', label: 'wrong key', title: 'the same crayons in the reverse order' },
  { id: 'grey', label: 'grey', title: 'one grey for each value' },
]
function setKey(id) { state.key = state.key === id ? 'none' : id }
const viewButtons = computed(() => [
  { id: 'numbers', label: 'numbers', title: 'the numbers in the cells', disabled: !canNumber.value },
  ...sizes.value.map((s) => ({ id: `g${s}`, label: `${s} × ${s}` })),
])
const viewActive = computed(() => [...(showNumbers.value ? ['numbers'] : []), `g${n.value}`])
function setView(id) {
  if (id === 'numbers') { state.numbers = !state.numbers; return }
  const s = Number(String(id).slice(1))
  if (s === n.value) return
  state.grid = s
  state.pick = null
}

const keyName = computed(() => ({
  none: 'none: numbers only',
  k1965: 'the 1965 key',
  wrong: '1965 key, reversed',
  grey: `${levels.value} greys`,
}[state.key] ?? ''))
const readout = computed(() => {
  const cam = data.value.camera
  const total = n.value * n.value
  const out = [
    { label: 'numbers', value: `${n.value} × ${n.value} = ${fmt(total)}` },
    { label: 'of the camera\u2019s', value: `${cam.lines} × ${cam.samples} = ${fmt(cam.lines * cam.samples)}` },
    { label: 'one number', value: `${cam.bits} bits, ${fmt(cam.levels)} values` },
    { label: 'key', value: keyName.value, tone: state.key === 'none' ? 'dim' : 'accent' },
    { label: 'coloured', value: `${fmt(coloured.value)} of ${fmt(total)}` },
  ]
  const p = picked.value
  if (p) {
    const r = pickedRow.value
    const band = !r ? '' : r.hex ? `, band ${r.text}` : ', no crayon'
    out.push({ wide: `row ${p.r + 1}, column ${p.c + 1}: ${p.v}${band}`, tone: 'accent' })
  }
  return out
})
const label = computed(() => (ready.value
  ? `Mariner 4's first picture of Mars as ${n.value} × ${n.value} numbers; key: ${keyName.value}`
  : ''))
</script>

<template>
  <DemoFrame class="mk" side="17.5rem" :ready="ready" instruction="Press a key, drag the band width, click a cell.">
    <template #plot>
      <DemoPlot :box="box" plain interactive :label="label" @press="press">
        <template v-if="ready && geo.S > 0">
          <g class="mk-grid" :class="{ 'mk-lined': showNumbers }">
            <rect
              v-for="c in cells"
              :key="`${n}-${c.i}`"
              class="mk-cell"
              :class="{ 'mk-off': !lut[c.v].fill }"
              :x="geo.x0 + c.c * geo.cell"
              :y="geo.y0 + c.r * geo.cell"
              :width="geo.cell"
              :height="geo.cell"
              :style="lut[c.v].fill ? { fill: lut[c.v].fill } : null"
            />
          </g>
          <g v-if="showNumbers" class="mk-nums" :style="{ fontSize: `${(geo.cell * 0.66).toFixed(2)}px` }">
            <text
              v-for="c in cells"
              :key="`t${n}-${c.i}`"
              class="mk-num"
              :class="lut[c.v].ink"
              :x="geo.x0 + (c.c + 0.5) * geo.cell"
              :y="geo.y0 + (c.r + 0.5) * geo.cell"
              text-anchor="middle"
              dy="0.36em"
            >{{ c.v }}</text>
          </g>
          <rect
            v-if="picked"
            class="mk-pick"
            :x="geo.x0 + picked.c * geo.cell"
            :y="geo.y0 + picked.r * geo.cell"
            :width="geo.cell"
            :height="geo.cell"
          />

          <g v-if="state.key !== 'none'" class="mk-key">
            <g class="mk-strip">
              <rect
                v-for="s in strip"
                :key="`s${s.v}`"
                class="mk-cell"
                :class="{ 'mk-off': !s.fill }"
                :x="geo.sx"
                :y="geo.y0 + (top - s.v) * geo.u"
                :width="STRIP"
                :height="geo.u"
                :style="s.fill ? { fill: s.fill } : null"
              />
            </g>
            <rect class="mk-strip-frame" :x="geo.sx" :y="geo.y0" :width="STRIP" :height="geo.S" />
            <template v-if="state.key === 'grey'">
              <text class="mk-end" :x="geo.sx + STRIP + 10" :y="geo.y0 + 14">{{ top }} black</text>
              <text class="mk-end" :x="geo.sx + STRIP + 10" :y="geo.y0 + geo.S - 5">0 white</text>
            </template>
            <path
              v-if="picked"
              class="mk-pointer"
              :d="`M${geo.sx - 3} ${geo.y0 + (top - picked.v + 0.5) * geo.u}l-9 -5.5v11z`"
            />
            <g v-for="b in legend" :key="b.id" class="mk-band" :class="{ on: pickedRow && pickedRow.id === b.id, 'mk-none': !b.hex }">
              <line class="mk-lead" :x1="geo.sx + STRIP + 3" :y1="b.cy" :x2="geo.lx - 5" :y2="b.y" />
              <rect
                class="mk-swatch"
                :class="{ 'mk-off': !b.hex }"
                :x="geo.lx"
                :y="b.y - geo.row / 2 + 4"
                :width="geo.row - 8"
                :height="geo.row - 8"
                :style="b.hex ? { fill: b.hex } : null"
              />
              <text class="mk-range" :x="geo.lx + geo.row + 2" :y="b.y" dy="0.36em">{{ b.text }}</text>
            </g>
          </g>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="keyButtons" :active="state.key" @press="setKey" />
      <DemoButtons :buttons="viewButtons" :active="viewActive" @press="setView" />
      <DemoSlider
        v-if="ready"
        v-model="width"
        label="band width"
        :min="1"
        :max="maxWidth"
        :step="1"
        :text="width === 1 ? '1 number' : `${width} numbers`"
        :stops="[1, ownWidth, maxWidth]"
        :disabled="state.key === 'grey'"
      />
      <DemoButtons reset @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
/* Every class starts with mk-. The crayon colours are set inline, from the file. */
.mk-grid,
.mk-strip { shape-rendering: crispEdges; }
.mk-cell { stroke: none; }
.mk-off { fill: var(--hair); }
.mk-lined { shape-rendering: auto; }
.mk-lined .mk-cell { stroke: var(--bg); stroke-width: 1px; }
.mk-nums {
  font-family: var(--font-mono);
  font-variant-numeric: tabular-nums;
  letter-spacing: 0;
  pointer-events: none;
}
.mk-num { fill: var(--fg); }
.mk-num.dk { fill: var(--bg); }
.mk-num.lt { fill: var(--fg); }
.mk-pick { fill: none; stroke: var(--accent); stroke-width: 2px; pointer-events: none; }
.mk-strip-frame { fill: none; stroke: var(--hair-strong); stroke-width: 1px; }
.mk-pointer { fill: var(--accent); }
.mk-end,
.mk-range { font-family: var(--font-mono); letter-spacing: 0; }
.mk-end { fill: var(--dim); font-size: var(--fig-tick-label); }
.mk-range { fill: var(--fg); font-size: var(--fig-axis-label); }
.mk-none .mk-range { fill: var(--dim); }
.mk-band.on .mk-range { fill: var(--accent); }
.mk-swatch { stroke: var(--hair-strong); stroke-width: 1px; }
.mk-lead { stroke: var(--dim); stroke-width: 1px; }
/* The slider rests under the grey key: it has no bands to widen. */
.mk :deep(.demo-slider:has(.demo-range:disabled)) { opacity: 0.4; }
</style>
