<!--
  SwitchGates — two switches and a lamp wired as AND or as OR, and the adder
  of eight columns counted in transistors, one square a transistor.

    <SwitchGates src="p02_switches" mode="switches" class="fig-fill mt-sm" />
    <SwitchGates src="p02_switches" mode="count" class="fig-fill mt-sm" />

  Props
    src      the data file (data2027/<src>.json, written by
             figures/src/data2027/p2_02_inside_a_computer.py): gates (the
             transistors of NOT, AND, OR), build (the steps: { name, of, sum,
             transistors }) and chips ({ name, year, transistors, adders or
             adders_million })
    mode     "switches" (two switches and a lamp) or "count" (the build)
    syncId   a suffix for a second copy on one slide (or a second slide:
             Lecture 2's count slide uses "count")
    start    mode "count": the steps built at the opening and after
             "reset" (default 0; Lecture 2 opens on 2, XOR and the half
             adder, review 3, 31 Dec 2026)

  mode="switches". A 1 V source, the switches A and B, a lamp. "in a row"
  puts both on one wire (AND), "side by side" puts B on a second wire around
  A (OR). A click on a switch, or the button with its name, closes or opens
  it. A closed switch and the wires that carry current are in --c1, the rest
  in --dim; the lamp is lit when a closed path joins it to the source. The
  truth table of the gate is in the readout, the present row marked. Opens in
  a row, both switches open, lamp dark.

  mode="count". Opens with the three gates and the first `start` steps. "build" adds the next step of the
  file as a row of squares, two squares high, the gates apart and a bracket
  with its count under each part; the step just built is in --c1. A step that
  does not fit on one line (the eight full adders) is set as lines of whole
  parts. A term of `of` that starts with a number ("2 half adders") takes as
  many entries of `sum` and prints as "2 × 26". After the last step a chip can
  be picked: the chip's transistors as squares over as many adders as it
  holds, or, for a number of adders no drawing holds, a block with one adder
  marked, not to scale. "reset" gives the opening state back.

  Numbers checked (data2027/p02_switches.json; p2.json adders_in_the_4004,
  adders_in_the_m2_pro):
    in a row       A B lamp: 0 0 0 · 0 1 0 · 1 0 0 · 1 1 1 (AND)
    side by side   0 0 0 · 0 1 1 · 1 0 1 · 1 1 1 (OR)
    gates          NOT 2, AND 6, OR 6
    XOR            OR + AND + NOT + AND: 6 + 6 + 2 + 6 = 20
    half adder     XOR + AND: 20 + 6 = 26
    full adder     2 half adders + OR: 2 × 26 + 6 = 58 (11 gates, 29 squares wide)
    8 columns      8 full adders: 8 × 58 = 464 (16 rows of 29 squares)
    Intel 4004     2300 / 464 = 4.96, about 5; 5 × 464 = 2320
    Apple M2 Pro   40 billion / 464 = 86.2 million, about 86 million
-->
<script setup>
import { computed } from 'vue'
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
  mode: { type: String, default: 'switches' },
  syncId: { type: String, default: '' },
  // mode "count": the build steps already done when the slide opens (and after "reset")
  start: { type: Number, default: 0 },
})

const data = useData(() => props.src)
const ready = computed(() => !!data.value)
const isCount = computed(() => props.mode === 'count')

// side: B on its own wire around A; a, b: 1 = closed; step: build steps done; chip: the chip shown (−1: none)
const state = useDemoSync(`SwitchGates${props.syncId}`, { side: false, a: 0, b: 0, step: props.start, chip: -1 })

const box = usePlotBox()
const clamp = (v, lo, hi) => Math.max(lo, Math.min(hi, v))
const r1 = (v) => Math.round(v * 10) / 10
const pathOf = (pts) => pts.map(([x, y], i) => `${i ? 'L' : 'M'}${r1(x)} ${r1(y)}`).join('')

// ---- two switches and a lamp ---------------------------------------------------------------------
const gateOf = (side, a, b) => (side ? (a || b ? 1 : 0) : (a && b ? 1 : 0))
const gateName = computed(() => (state.side ? 'OR' : 'AND'))
const lamp = computed(() => gateOf(state.side, state.a, state.b))
const truth = computed(() => {
  const out = []
  for (let a = 0; a < 2; a++) for (let b = 0; b < 2; b++) out.push({ a, b, lamp: gateOf(state.side, a, b), on: a === state.a && b === state.b })
  return out
})
function flip(id) { state[id] = state[id] ? 0 : 1 }
function pressSwitches(id) {
  if (id === 'row') state.side = false
  else if (id === 'side') state.side = true
  else if (id === 'A') flip('a')
  else if (id === 'B') flip('b')
}

const sgeo = computed(() => {
  const { w, h } = box
  if (!w || !h) return null
  const { side, a, b } = state
  const lit = lamp.value
  const xl = 40                                      // the wire of the source
  const xr = w - 104                                 // the wire of the lamp; its name is at its right
  const span = xr - xl
  const yt = 54                                      // the upper wire
  const yb = h - 24                                  // the wire back
  const ym = (yt + yb) / 2
  const R = 17                                       // the lamp
  const len = clamp(span * 0.17, 54, 86)             // a switch, from contact to contact
  const sw = (id, name, v, cx, y, flows) => ({ id, name, v, flows, x0: cx - len / 2, x1: cx + len / 2, y })
  let A, B, wires
  const nodes = []
  const back = { on: lit, pts: [[xr, ym + R], [xr, yb], [xl, yb], [xl, ym + 5]] }
  if (!side) {
    A = sw('a', 'A', a, xl + span * 0.31, yt, lit)
    B = sw('b', 'B', b, xl + span * 0.67, yt, lit)
    wires = [
      { on: lit, pts: [[xl, ym - 5], [xl, yt], [A.x0, yt]] },
      { on: lit, pts: [[A.x1, yt], [B.x0, yt]] },
      { on: lit, pts: [[B.x1, yt], [xr, yt], [xr, ym - R]] },
      back,
    ]
  } else {
    const n1 = xl + span * 0.24
    const n2 = xl + span * 0.76
    const yB = yt + clamp(h * 0.3, 64, 112)
    A = sw('a', 'A', a, (n1 + n2) / 2, yt, a)
    B = sw('b', 'B', b, (n1 + n2) / 2, yB, b)
    wires = [
      { on: lit, pts: [[xl, ym - 5], [xl, yt], [n1, yt]] },
      { on: a, pts: [[n1, yt], [A.x0, yt]] },
      { on: a, pts: [[A.x1, yt], [n2, yt]] },
      { on: b, pts: [[n1, yt], [n1, yB], [B.x0, yB]] },
      { on: b, pts: [[B.x1, yB], [n2, yB], [n2, yt]] },
      { on: lit, pts: [[n2, yt], [xr, yt], [xr, ym - R]] },
      back,
    ]
    nodes.push({ x: n1, y: yt, on: lit }, { x: n2, y: yt, on: lit })
  }
  const TILT = Math.PI / 6.5                         // an open switch
  const switches = [A, B].map((s) => ({
    ...s,
    tipX: s.v ? s.x1 : s.x0 + len * Math.cos(TILT),
    tipY: s.v ? s.y : s.y - len * Math.sin(TILT),
    hit: { x: s.x0 - 12, y: s.y - len * Math.sin(TILT) - 6, w: len + 24, h: len * Math.sin(TILT) + 40 },
  }))
  const k = R * Math.SQRT1_2
  const rays = [0, 45, 135, 180, 225, 315].map((deg) => {
    const c = Math.cos(deg * Math.PI / 180)
    const s = Math.sin(deg * Math.PI / 180)
    return { x1: xr + c * (R + 5), y1: ym - s * (R + 5), x2: xr + c * (R + 12), y2: ym - s * (R + 12) }
  })
  return {
    xl, xr, ym, R, k, rays, nodes, switches,
    wires: wires.map((wr) => ({ on: !!wr.on, d: pathOf(wr.pts) })).sort((p, q) => p.on - q.on),   // the wires with current lie on top
    words: { x: (xl + xr) / 2, y: yb - 18 },
  }
})

const switchRows = computed(() => [
  { label: 'switches', value: state.side ? 'side by side' : 'in a row' },
  { label: 'A', value: String(state.a), tone: state.a ? 'accent' : null },
  { label: 'B', value: String(state.b), tone: state.b ? 'accent' : null },
  { label: 'lamp', value: String(lamp.value), tone: lamp.value ? 'accent' : null },
  { label: 'gate', value: gateName.value },
])

// ---- the adder, counted ----------------------------------------------------------------------------
const gateCounts = computed(() => data.value?.gates ?? {})
const steps = computed(() => data.value?.build ?? [])
const chips = computed(() => data.value?.chips ?? [])
const total = (list) => list.reduce((s, v) => s + v, 0)

// Each step: its parts as the file names them, and every part as the gates it is made of.
// "2 half adders + OR" with sum [26, 26, 6]: two parts of 26 (each the gates of "half adder") and one of 6.
const model = computed(() => {
  const out = []
  for (const s of steps.value) {
    const sum = s.sum ?? []
    let parts = []
    let k = 0
    for (const term of String(s.of ?? '').split(' + ')) {
      const m = term.match(/^(\d+) (.+)$/)
      const n = m ? Number(m[1]) : 1
      parts.push({ n, name: m ? m[2] : term, each: sum[k] })
      k += n
    }
    if (k !== sum.length || parts.some((p) => !Number.isFinite(p.each))) parts = sum.map((v) => ({ n: 1, name: '', each: v }))
    const units = []
    for (const p of parts) {
      let gates = gateCounts.value[p.name] != null ? [gateCounts.value[p.name]] : (out.find((o) => o.name === p.name || `${o.name}s` === p.name)?.gates ?? [p.each])
      if (total(gates) !== p.each) gates = [p.each]
      for (let j = 0; j < p.n; j++) units.push({ gates, count: p.each })
    }
    out.push({
      name: s.name,
      of: s.of,
      transistors: s.transistors,
      units,
      gates: units.flatMap((u) => u.gates),
      formula: `${parts.map((p) => (p.n > 1 ? `${p.n} × ${fmt(p.each)}` : fmt(p.each))).join(' + ')} = ${fmt(s.transistors)}`,
    })
  }
  return out
})
const adder = computed(() => model.value[model.value.length - 1] ?? null)
const built = computed(() => clamp(state.step, 0, model.value.length))
const allBuilt = computed(() => model.value.length > 0 && built.value === model.value.length)
const chip = computed(() => (allBuilt.value ? chips.value[state.chip] ?? null : null))

const big = (n) => (n >= 1e9 ? `${fmt(n / 1e9)} billion` : n >= 1e6 ? `${fmt(n / 1e6)} million` : fmt(n))
const chipLabel = (c) => String(c.name).replace(/^\S+\s+/, '')            // "Intel 4004" → "4004"
// how many adders a chip holds: the number of the file, to the whole number for "about"
const chipInfo = computed(() => {
  const c = chip.value
  const T = adder.value?.transistors
  if (!c || !T) return null
  const million = c.adders == null && c.adders_million != null
  const n = million ? c.adders_million * 1e6 : c.adders ?? c.transistors / T
  return {
    c, T, n,
    whole: Math.round(n),
    about: million ? `${fmt(c.adders_million, { digits: 0 })} million` : fmt(n, { digits: 0 }),
    exact: million ? `${fmt(c.adders_million)} million` : fmt(n, { digits: 2 }),
    drawn: Math.round(n) <= 12,
  }
})

function pressCount(id) {
  const s = String(id)
  if (s.startsWith('build')) {
    if (built.value < model.value.length) { state.chip = -1; state.step = built.value + 1 }
  } else if (s.startsWith('chip')) {
    const i = Number(s.slice(4))
    state.chip = state.chip === i ? -1 : i
  }
}
// "build" carries the number of its step, so each press is a control of its own to scripts/check-demos.mjs
const buildButton = computed(() => [{ id: `build${built.value + 1}`, label: 'build', disabled: allBuilt.value }])
const chipButtons = computed(() => chips.value.map((c, i) => ({ id: `chip${i}`, label: chipLabel(c), disabled: !allBuilt.value })))

// Squares as dashed lines: `n` squares from (x, y) in rows of `rows`, filled column by column.
function squares(x, y, n, rows, u) {
  const full = Math.floor(n / rows)
  const rest = n - full * rows
  let d = ''
  for (let r = 0; r < rows; r++) {
    const cells = full + (r < rest ? 1 : 0)
    if (cells) d += `M${r1(x)} ${r1(y + (r + 0.5) * u)}h${r1(cells * u)}`
  }
  return d
}
const GAP = 0.55                                    // between two gates, in squares
const PART = 1.7                                    // between two parts
const LINE = 0.5                                    // between two lines of parts
const TOP = 4                                       // px kept free above the rows
const FOOT = 22                                     // and under them: the instruction line is next, and CI fonts set it taller
const NAMES = 128                                   // the column of the names
const colsOf = (t) => Math.ceil(t / 2)
const unitWidth = (un) => total(un.gates.map(colsOf)) + GAP * (un.gates.length - 1)

function stackAt(u, w, h) {
  const room = w - NAMES - 8
  let fits = true
  const rows = [{ kind: 'gates', height: 2 * u }]
  for (const s of model.value) {
    const widths = s.units.map(unitWidth)
    const one = total(widths) + PART * (widths.length - 1)
    if (one * u <= room) rows.push({ kind: 'line', s, per: s.units.length, lines: 1, height: 2 * u + 21 })
    else {
      const widest = Math.max(...widths)
      if (widest * u > room) fits = false
      const per = Math.max(1, Math.floor((room / u + PART) / (widest + PART)))
      const lines = Math.ceil(s.units.length / per)
      rows.push({ kind: 'wrap', s, per, lines, widest, height: lines * 2 * u + (lines - 1) * LINE * u })
    }
  }
  const need = total(rows.map((r) => r.height))
  const gap = (h - TOP - FOOT - need) / Math.max(1, rows.length - 1)
  return { fits: fits && gap >= 9, rows, need, gap: Math.min(26, gap) }
}

const stack = computed(() => {
  const { w, h } = box
  if (!w || !h || !model.value.length) return null
  let u = 9
  let lay = stackAt(u, w, h)
  while (!lay.fits && u > 4) { u -= 0.5; lay = stackAt(u, w, h) }
  const gap = Math.max(6, lay.gap)
  const line = Math.max(1, Math.round(u * 0.2 * 2) / 2)          // the gap between two squares
  let y = TOP + Math.max(0, (h - TOP - FOOT - lay.need - gap * (lay.rows.length - 1)) / 2)
  const out = { u, line, side: u - line, gates: [], rows: [] }
  lay.rows.forEach((row, i) => {
    if (row.kind === 'gates') {
      const slot = 3 * u + 96
      Object.entries(gateCounts.value).forEach(([name, t], j) => {
        const x = NAMES + j * slot
        out.gates.push({ name, count: fmt(t), d: squares(x, y, t, 2, u), tx: x + colsOf(t) * u + 7, ty: y + u })
      })
      out.gatesY = y + u
    } else {
      const s = row.s
      const parts = []
      let d = ''
      s.units.forEach((un, k) => {
        const ln = Math.floor(k / row.per)
        const col = k % row.per
        let x = NAMES
        if (row.kind === 'wrap') x += col * (row.widest + PART) * u
        else for (let q = 0; q < k; q++) x += (unitWidth(s.units[q]) + PART) * u
        const top = y + ln * (2 + LINE) * u
        const x0 = x
        for (const t of un.gates) {
          d += squares(x, top, t, 2, u)
          x += (colsOf(t) + GAP) * u
        }
        const x1 = x - GAP * u - line
        if (row.kind === 'line') parts.push({ d: `M${r1(x0)} ${r1(top + 2 * u + 2)}v4H${r1(x1)}v-4`, tx: (x0 + x1) / 2, ty: top + 2 * u + 19, count: fmt(un.count) })
      })
      const squaresHigh = row.lines * 2 * u + (row.lines - 1) * LINE * u
      out.rows.push({ i: i - 1, name: s.name, count: fmt(s.transistors), d, parts, ty: y + squaresHigh / 2 })
    }
    y += row.height + gap
  })
  return out
})

// A chip against the adders it holds.
const chipGeo = computed(() => {
  const { w, h } = box
  const info = chipInfo.value
  const ad = adder.value
  if (!w || !h || !info || !ad) return null
  const { c, T, whole } = info
  const L = 6
  const head = `${c.name} (${c.year}): ${big(c.transistors)} transistors`
  if (!info.drawn) {
    const bh = clamp(h - 96, 70, 190)
    const top = Math.max(22, (h - bh) / 2 + 8)
    return { drawn: false, L, head, headY: top - 9, x: L, y: top, w: w - 2 * L, h: bh, cx: w / 2, cy: top + bh * 0.42, dot: { x: L + 16, y: top + bh - 24, s: 6 } }
  }
  const rows = 2 * ad.units.length
  const tileCols = Math.ceil(T / rows)
  const chipCols = Math.ceil(c.transistors / rows)
  const p = clamp(Math.floor((w - 2 * L) / Math.max(chipCols, whole * tileCols) * 2) / 2, 2, 6)
  const line = p >= 4 ? 1 : 0.5
  const barH = rows * p
  const need = 14 + 8 + barH + 36 + 8 + barH + 20
  const top = Math.max(2, (h - need) / 2)
  const y1 = top + 22
  const y2 = y1 + barH + 44
  const tiles = Array.from({ length: whole }, (_, i) => {
    const x = L + i * tileCols * p
    return { d: squares(x, y2, T, rows, p), x: x - line / 2 - 0.5, y: y2 - 0.5, w: tileCols * p, h: barH + 1 - line, tx: x + tileCols * p / 2, ty: y2 + barH + 17, text: fmt(T) }
  })
  return {
    drawn: true, L, head, headY: y1 - 9, p, line, side: p - line,
    chipD: squares(L, y1, c.transistors, rows, p),
    tiles,
    tilesHead: `${fmt(whole)} adders of ${ad.name}: ${fmt(whole)} × ${fmt(T)} = ${fmt(whole * T)} transistors`,
    tilesY: y2 - 9,
  }
})

const countRows = computed(() => {
  const info = chipInfo.value
  if (info) {
    return [
      { wide: `${info.c.name}, ${info.c.year}`, tone: 'accent' },
      { label: 'transistors', value: big(info.c.transistors) },
      { label: `adder of ${adder.value.name}`, value: fmt(info.T) },
    ]
  }
  if (!built.value) return Object.entries(gateCounts.value).map(([name, t]) => ({ label: name, value: fmt(t), unit: 'transistors' }))
  const s = model.value[built.value - 1]
  return [
    { wide: s.name, tone: 'accent' },
    { wide: s.of },
    { wide: s.formula },
    { label: 'transistors', value: fmt(s.transistors) },
  ]
})

const instruction = computed(() => (isCount.value ? 'Press build for each step, then pick a chip.' : 'Click a switch to close or open it.'))
const label = computed(() => {
  if (!isCount.value) return `Switches ${state.side ? 'side by side' : 'in a row'}: A ${state.a}, B ${state.b}, lamp ${lamp.value} (${gateName.value})`
  if (chipInfo.value) return `${chipInfo.value.c.name}: ${big(chipInfo.value.c.transistors)} transistors, about ${chipInfo.value.about} adders of ${fmt(chipInfo.value.T)}`
  return built.value ? `${model.value[built.value - 1].name}: ${model.value[built.value - 1].formula} transistors` : 'The gates and their transistors'
})
</script>

<template>
  <DemoFrame class="sg" :ready="ready" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <!-- two switches and a lamp -->
        <template v-if="!isCount && sgeo">
          <path v-for="(wr, i) in sgeo.wires" :key="`w${i}`" class="sg-wire" :class="{ on: wr.on }" :d="wr.d" />
          <circle v-for="(n, i) in sgeo.nodes" :key="`n${i}`" class="sg-node" :class="{ on: n.on }" :cx="n.x" :cy="n.y" r="3.6" />

          <!-- the source: the long plate is its + -->
          <path class="sg-plate" :d="`M${sgeo.xl - 14} ${r1(sgeo.ym - 5)}h28`" />
          <path class="sg-plate sg-plate-short" :d="`M${sgeo.xl - 7} ${r1(sgeo.ym + 5)}h14`" />
          <text class="sg-name" :x="sgeo.xl + 22" :y="sgeo.ym" dominant-baseline="central">1 V</text>

          <!-- the lamp -->
          <g class="sg-lamp" :class="{ on: lamp }">
            <template v-if="lamp">
              <line v-for="(r, i) in sgeo.rays" :key="`r${i}`" class="sg-ray" :x1="r1(r.x1)" :y1="r1(r.y1)" :x2="r1(r.x2)" :y2="r1(r.y2)" />
            </template>
            <circle class="sg-bulb" :cx="sgeo.xr" :cy="sgeo.ym" :r="sgeo.R" />
            <path class="sg-cross" :d="`M${r1(sgeo.xr - sgeo.k)} ${r1(sgeo.ym - sgeo.k)}l${r1(2 * sgeo.k)} ${r1(2 * sgeo.k)}M${r1(sgeo.xr - sgeo.k)} ${r1(sgeo.ym + sgeo.k)}l${r1(2 * sgeo.k)} ${r1(-2 * sgeo.k)}`" />
            <text class="sg-state" :x="sgeo.xr + sgeo.R + 19" :y="sgeo.ym" dominant-baseline="central">lamp = {{ lamp }}</text>
          </g>

          <!-- the switches -->
          <g
            v-for="s in sgeo.switches"
            :key="s.id"
            class="sg-switch"
            :class="{ on: s.v, flows: s.flows }"
            :data-demo-button="`switch${s.name}`"
            @pointerdown.stop
            @mousedown.prevent
            @click="flip(s.id)"
          >
            <rect class="sg-hit" :x="r1(s.hit.x)" :y="r1(s.hit.y)" :width="r1(s.hit.w)" :height="r1(s.hit.h)" />
            <path class="sg-lever" :d="`M${r1(s.x0)} ${r1(s.y)}L${r1(s.tipX)} ${r1(s.tipY)}`" />
            <circle class="sg-contact" :cx="r1(s.x0)" :cy="r1(s.y)" r="4" />
            <circle class="sg-contact" :cx="r1(s.x1)" :cy="r1(s.y)" r="4" />
            <text class="sg-state" :x="r1((s.x0 + s.x1) / 2)" :y="r1(s.y + 25)" text-anchor="middle">{{ s.name }} = {{ s.v }}</text>
          </g>

          <text class="sg-words" :x="sgeo.words.x" :y="sgeo.words.y" text-anchor="middle">
            <template v-if="state.side">side by side: the current can pass A <tspan class="sg-key">or</tspan> B</template>
            <template v-else>in a row: the current must pass A <tspan class="sg-key">and</tspan> B</template>
          </text>
        </template>

        <!-- the build, one square a transistor -->
        <template v-else-if="isCount && !chipGeo && stack">
          <text class="sg-dim" :x="NAMES - 16" :y="stack.gatesY" text-anchor="end" dominant-baseline="central">gates</text>
          <g v-for="g in stack.gates" :key="g.name">
            <path class="sg-cells" :d="g.d" :stroke-width="stack.side" :stroke-dasharray="`${stack.side} ${stack.line}`" />
            <text class="sg-name" :x="r1(g.tx)" :y="r1(g.ty)" dominant-baseline="central">{{ g.name }} <tspan class="sg-count">{{ g.count }}</tspan></text>
          </g>
          <template v-for="row in stack.rows" :key="row.name">
            <g v-if="row.i < built" class="sg-row" :class="{ new: row.i === built - 1 }">
              <text class="sg-name" :x="NAMES - 16" :y="r1(row.ty)" text-anchor="end" dominant-baseline="central">{{ row.name }} <tspan class="sg-count">{{ row.count }}</tspan></text>
              <path class="sg-cells" :d="row.d" :stroke-width="stack.side" :stroke-dasharray="`${stack.side} ${stack.line}`" />
              <g v-for="(p, k) in row.parts" :key="k">
                <path class="sg-bracket" :d="p.d" />
                <text class="sg-dim" :x="r1(p.tx)" :y="r1(p.ty)" text-anchor="middle">{{ p.count }}</text>
              </g>
            </g>
          </template>
        </template>

        <!-- a chip against the adders it holds -->
        <template v-else-if="isCount && chipGeo">
          <text class="sg-name" :x="chipGeo.L" :y="r1(chipGeo.headY)">{{ chipGeo.head }}</text>
          <template v-if="chipGeo.drawn">
            <path class="sg-cells" :d="chipGeo.chipD" :stroke-width="chipGeo.side" :stroke-dasharray="`${chipGeo.side} ${chipGeo.line}`" />
            <text class="sg-name" :x="chipGeo.L" :y="r1(chipGeo.tilesY)">{{ chipGeo.tilesHead }}</text>
            <g v-for="(t, i) in chipGeo.tiles" :key="i" class="sg-row new">
              <path class="sg-cells" :d="t.d" :stroke-width="chipGeo.side" :stroke-dasharray="`${chipGeo.side} ${chipGeo.line}`" />
              <rect class="sg-tile" :x="r1(t.x)" :y="r1(t.y)" :width="r1(t.w)" :height="r1(t.h)" />
              <text class="sg-dim" :x="r1(t.tx)" :y="r1(t.ty)" text-anchor="middle">{{ t.text }}</text>
            </g>
          </template>
          <template v-else>
            <rect class="sg-block" :x="chipGeo.x" :y="r1(chipGeo.y)" :width="chipGeo.w" :height="r1(chipGeo.h)" rx="4" />
            <text class="sg-block-text" :x="r1(chipGeo.cx)" :y="r1(chipGeo.cy)" text-anchor="middle" dominant-baseline="central">about {{ chipInfo.about }} adders of {{ adder.name }}</text>
            <rect class="sg-dot" :x="r1(chipGeo.dot.x)" :y="r1(chipGeo.dot.y)" :width="chipGeo.dot.s" :height="chipGeo.dot.s" />
            <text class="sg-dim" :x="r1(chipGeo.dot.x + chipGeo.dot.s + 9)" :y="r1(chipGeo.dot.y + chipGeo.dot.s / 2)" dominant-baseline="central">one adder, {{ fmt(chipInfo.T) }} transistors (not to scale)</text>
          </template>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <template v-if="!isCount">
        <DemoButtons :buttons="[{ id: 'row', label: 'in a row' }, { id: 'side', label: 'side by side' }]" :active="state.side ? 'side' : 'row'" @press="pressSwitches" />
        <DemoButtons label="switch" :buttons="[{ id: 'A', label: 'A' }, { id: 'B', label: 'B' }]" :active="[state.a ? 'A' : null, state.b ? 'B' : null]" reset @press="pressSwitches" @reset="state.$reset()" />
      </template>
      <template v-else>
        <DemoButtons :buttons="buildButton" @press="pressCount" />
        <DemoButtons label="chip" :buttons="chipButtons" :active="chip ? `chip${state.chip}` : null" reset @press="pressCount" @reset="state.$reset()" />
      </template>
    </template>

    <template #readout>
      <DemoReadout v-if="!isCount" :rows="switchRows">
        <table class="demo-table sg-table">
          <thead><tr><th>A</th><th>B</th><th>A {{ gateName }} B</th></tr></thead>
          <tbody>
            <tr v-for="(t, i) in truth" :key="i" :class="{ on: t.on }"><td>{{ t.a }}</td><td>{{ t.b }}</td><td>{{ t.lamp }}</td></tr>
          </tbody>
        </table>
      </DemoReadout>
      <DemoReadout v-else :rows="countRows">
        <template v-if="chipInfo">
          <div class="sg-big">≈ {{ chipInfo.about }} adders</div>
          <div class="demo-row-note">{{ big(chipInfo.c.transistors) }} / {{ fmt(chipInfo.T) }} = {{ chipInfo.exact }}</div>
        </template>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
/* The marks are drawn in DemoPlot's slot, so they carry this component's scope. Every class starts with sg-. */
.sg svg text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; }

.sg-wire { fill: none; stroke: var(--dim); stroke-width: 2; stroke-linejoin: round; stroke-linecap: round; }
.sg-wire.on { stroke: var(--demo-c1); stroke-width: 3.2; }
.sg-node { fill: var(--dim); }
.sg-node.on { fill: var(--demo-c1); }
.sg-plate { fill: none; stroke: var(--fg); stroke-width: 2; }
.sg-plate-short { stroke-width: 5; }
.sg-name { fill: var(--fg-2); font-size: var(--fig-axis-label); }
.sg-count { fill: var(--fg); font-weight: 700; }
.sg-dim { fill: var(--dim); font-size: var(--fig-tick-label); }
.sg-state { fill: var(--dim); font-size: var(--fig-axis-label); pointer-events: none; }
.sg-words { fill: var(--fg-2); font-size: var(--fig-axis-label); }
.sg-key { fill: var(--fg); font-weight: 700; }

.sg-switch { cursor: pointer; }
.sg-hit { fill: transparent; stroke: none; pointer-events: all; }
.sg-lever { fill: none; stroke: var(--fg-2); stroke-width: 3.6; stroke-linecap: round; }
.sg-contact { fill: var(--bg); stroke: var(--fg-2); stroke-width: 2; }
.sg-switch.on .sg-lever,
.sg-switch.on .sg-contact { stroke: var(--demo-c1); }
.sg-switch.on .sg-state { fill: var(--demo-c1); font-weight: 700; }

.sg-bulb { fill: var(--bg); stroke: var(--dim); stroke-width: 2; }
.sg-cross { fill: none; stroke: var(--dim); stroke-width: 1.6; stroke-linecap: round; }
.sg-ray { stroke: var(--demo-c1); stroke-width: 2; stroke-linecap: round; }
.sg-lamp.on .sg-bulb { stroke: var(--demo-c1); stroke-width: 2.6; fill: color-mix(in srgb, var(--demo-c1) 40%, var(--bg)); }
.sg-lamp.on .sg-cross { stroke: var(--demo-c1); }
.sg-lamp.on .sg-state { fill: var(--demo-c1); font-weight: 700; }

.sg-cells { fill: none; stroke: var(--dim); stroke-linecap: butt; }
.sg-row.new .sg-cells { stroke: var(--demo-c1); }
.sg-row.new .sg-count { fill: var(--demo-c1); }
.sg-bracket { fill: none; stroke: var(--dim); stroke-width: 1; }
.sg-tile { fill: none; stroke: var(--fg); stroke-width: 1; }
.sg-block { fill: color-mix(in srgb, var(--dim) 16%, var(--bg)); stroke: var(--dim); stroke-width: 1.2; }
.sg-block-text { fill: var(--fg); font-size: var(--fig-axis-label); font-weight: 700; }
.sg-dot { fill: var(--demo-c1); }

.sg-table { margin-top: 0.45rem; }
.sg-table tr.on td { background: color-mix(in srgb, var(--demo-c1) 16%, transparent); font-weight: 700; }
.sg-table th:nth-child(2),
.sg-table td:nth-child(2) { text-align: left; }
.sg-big { margin-top: 0.3rem; color: var(--accent); font-size: calc(var(--fig-axis-label) * 1.5); font-weight: 700; line-height: 1.25; white-space: nowrap; }
</style>
