<!--
  AcceleratorChain — a proton's way through CERN's accelerators, as a
  schematic of the complex: the hydrogen bottle and its source, Linac4 as a
  straight line, then the rings (PS Booster, PS, SPS, LHC), all on one beam
  line. A press moves a dot of light along the line into the next machine;
  two axes under the drawing show the energy (logarithmic) and the speed
  (linear, 0 to c) of the same stage, joined by a line.

    <AcceleratorChain src="p01_accelerators" class="fig-fill mt-sm" />

  Props
    src      the data file (data2027/<src>.json, written by
             figures/src/data2027/p1_01_information_and_data.py, cern_part0):
             c_m_s, stages [{ id, kind ('source', 'linear', 'ring'), name,
             short, what, particle, kinetic_eV, given ('kinetic', 'momentum'),
             energy_text, beta,
             beta_pct_text, slower_by_m_s, size_m, size_text }]
    syncId   a suffix for a second copy on one demo slide

  Controls. "next": the next machine (off at the last one). A button per
  stage (the file's short names), and a click on a machine or its label in
  the drawing: that stage. "reset": the first stage. The state is the stage's
  index (useDemoSync, { stage: 0 }).

  Draws (SVG). The machine the dot is in: the accent, with a soft edge of
  light; the ones passed: the accent, dimmer; the ones to come: --dim. Under
  each machine its short name and its energy (the energies of the machines to
  come are shown: the room guesses the speed from them). Top left: the name,
  the size and the file's line about the machine. The rings are drawn as
  size^0.36 of the largest, the linac as long as the room allows: "not to
  scale" stands in the largest ring.
  The axes: energy from 1 eV to the power of ten above the highest energy, a
  mark at every power of ten, labelled at 1 eV, 1 keV, 1 MeV, 1 GeV, 1 TeV;
  speed from 0 to c, marks at 25%, 50%, 75%. A dot on each axis for every
  stage reached, and a line between the two dots of a stage: the lines of the
  rings run together at c.
  Readout: name; energy; speed as a share of c (the file's text, without its
  space before %); "slower than light by" = slower_by_m_s to three
  significant digits, in m/s below 1000 m/s and in km/s from there; under it
  the speed of light; the particle.

  Motion. A change of stage moves the dot along the beam line (out of a ring
  by its left half, into a ring by its right half) in 0.6 to 1.3 s, and the
  dots of the axes with it. What is drawn at the end depends on the stage
  only; with "reduce motion", in a hidden window and in print there is no
  movement.

  Numbers checked (data2027/p01_accelerators.json; p1.json cern.chain.*)
    Hydrogen bottle   45 keV    0.979%          297 000 km/s   H⁻ ion
    Linac4            160 MeV   52%             144 000 km/s   H⁻ ion   86 m long
    PSB               2 GeV     94.8%           15 700 km/s    proton   157 m around
    PS                26 GeV/c  99.935%         195 km/s       proton   628 m around
    SPS               450 GeV/c 99.99978%       652 m/s        proton   nearly 7 km around
    (the PS's and the SPS's figures are momenta; the others kinetic energies)
    LHC               6.8 TeV   99.99999905%    2.85 m/s       proton   26.7 km around
    (slower_by_m_s in the file: 296 858 016, 144 041 203, 15 695 843, 195 019,
    651.66 and 2.853 m/s; size_m 86, 157, 628, 6900, 26 659)
    light: 299 792 458 m/s
    on the axes: 45 keV at 4.65 of the 13 powers of ten from 1 eV to 10 TeV,
    6.8 TeV at 12.83; 0.979% and 52% of the way to c, the four rings from
    94.8% on
-->
<script setup>
import { computed, onBeforeUnmount, shallowRef, watch } from 'vue'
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
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const stages = computed(() => data.value?.stages ?? [])
const ready = computed(() => stages.value.length > 1)
const state = useDemoSync(`AcceleratorChain${props.syncId}`, { stage: 0 })
const last = computed(() => Math.max(0, stages.value.length - 1))
const clampStage = (v) => Math.min(last.value, Math.max(0, Math.round(Number(v) || 0)))
const cur = computed(() => clampStage(state.stage))
const S = computed(() => stages.value[cur.value])

// ---- how the numbers are written ----
const pct = (s) => String(s.beta_pct_text).replace(/\s+%/, '%')          // no space before % (style guide, 5)
const slower = (v) => (v < 1000 ? fmt(v, { sig: 3, unit: 'm/s' }) : fmt(v / 1000, { sig: 3, unit: 'km/s' }))
const PREFIX = ['', 'k', 'M', 'G', 'T', 'P', 'E']                        // of eV, a step = 1000

// ---- the drawing: sizes in px of the slide canvas (layout only, no data) ----
const SHRINK = 0.36         // a ring is drawn as (its size ÷ the largest)^0.36 of the largest: not to scale
const TOP = 14              // above the largest ring: the dot's light
const UNDER = 148           // under the beam line: the labels and the two axes
const FAN = 44              // between the two axes
const PAD = 14              // right of the largest ring
const RING_GAP = 8          // between two rings
const LABEL_GAP = 58        // at least, between the feet of two rings (their labels)
const LEAD = 20             // from the linac's end to the first ring
const LINAC_MIN = 70
const LINAC_MORE = 60
const AX_L = 104            // left of the axes: their names
const AX_R = 22
const CHAR = 7.5            // the width of a character at 13.75 px, the slides' sans

const box = usePlotBox()
const geo = computed(() => {
  const { w, h } = box
  const list = stages.value
  if (!w || !h || list.length < 2) return null
  const sizes = list.filter((s) => s.kind === 'ring').map((s) => s.size_m)
  const big = sizes.length ? Math.max(...sizes) : 1
  // the machines from left to right, for a largest ring of radius R and a linac L long
  const place = (R, L) => {
    let x = 4
    let prev = null
    const items = list.map((s) => {
      let g
      if (s.kind === 'ring') {
        const r = Math.max(6, R * (s.size_m / big) ** SHRINK)
        const tx = prev?.kind === 'ring'
          ? prev.tx + Math.max(LABEL_GAP, Math.sqrt((prev.r + r + RING_GAP) ** 2 - (r - prev.r) ** 2))
          : x + LEAD
        g = { kind: 'ring', r, tx, lx: tx, right: tx + r }
        x = g.right
      } else if (s.kind === 'linear') {
        const x0 = x + 8
        g = { kind: 'linear', x0, x1: x0 + L, tx: x0 + L + 5, lx: x0 + L / 2, right: x0 + L + 5 }
        x = g.tx
      } else {
        g = { kind: 'source', bx: x + 2, sx: x + 34, tx: x + 46, lx: x + 22, right: x + 46 }
        x = g.tx
      }
      prev = g
      return g
    })
    return { items, right: Math.max(...items.map((g) => g.right)) }
  }
  let R = Math.max(20, (h - TOP - UNDER) / 2)
  for (let k = 0; k < 80 && place(R, LINAC_MIN).right + PAD > w; k++) R *= 0.97
  const spareW = Math.max(0, w - PAD - place(R, LINAC_MIN).right)
  const placed = place(R, LINAC_MIN + Math.min(LINAC_MORE, spareW))
  const dx = Math.max(0, (w - PAD - placed.right) / 2)
  const spareH = Math.max(0, h - (TOP + 2 * R + UNDER))
  const fan = FAN + Math.min(24, spareH / 2)
  const base = TOP + (spareH - (fan - FAN)) / 2 + 2 * R                  // the beam line
  const items = placed.items.map((g, i) => {
    const s = list[i]
    const m = { ...g, i, id: s.id, short: s.short, energy: s.energy_text, tx: g.tx + dx, lx: g.lx + dx, tan: { x: g.tx + dx, y: base } }
    if (g.kind === 'ring') {
      m.cx = m.tx
      m.cy = base - g.r
      m.rest = { x: m.cx, y: base - 2 * g.r }                            // the top of the ring
    } else {
      m.rest = m.tan
      if (g.kind === 'linear') {
        m.x0 = g.x0 + dx
        m.x1 = g.x1 + dx
        const n = Math.max(3, Math.floor((g.x1 - g.x0) / 14))
        const cw = (g.x1 - g.x0 - (n - 1) * 3) / n
        m.cells = Array.from({ length: n }, (_, k) => ({ x: m.x0 + k * (cw + 3), y: base - 4.5, w: cw, h: 9 }))
      } else {
        m.bx = g.bx + dx
        m.sx = g.sx + dx
        m.pipe = `M${m.bx + 8} ${base - 55}V${base - 62}H${m.sx}V${base - 6}`
      }
    }
    return m
  })
  // the two axes
  const xa0 = AX_L
  const xa1 = Math.max(xa0 + 50, w - AX_R)
  const yE = base + 78
  const yV = yE + fan
  const eVs = list.map((s) => s.kinetic_eV)
  const k0 = Math.min(0, Math.floor(Math.log10(Math.min(...eVs)) + 1e-9))
  const k1 = Math.max(k0 + 1, Math.ceil(Math.log10(Math.max(...eVs)) - 1e-9))
  const xE = (eV) => xa0 + ((Math.log10(eV) - k0) / (k1 - k0)) * (xa1 - xa0)
  const xV = (beta) => xa0 + beta * (xa1 - xa0)
  let eTicks = ''
  const eLabels = []
  for (let k = k0; k <= k1; k++) {
    const x = xE(10 ** k)
    const named = k % 3 === 0 && PREFIX[k / 3] != null
    eTicks += `M${x.toFixed(1)} ${yE}v${named ? -7 : -4}`
    if (named) eLabels.push({ x, text: `1 ${PREFIX[k / 3]}eV` })
  }
  let vTicks = ''
  const vLabels = [0, 0.25, 0.5, 0.75, 1].map((v) => {
    vTicks += `M${xV(v).toFixed(1)} ${yV}v${v === 1 ? 0 : 6}`
    return { x: xV(v), text: v === 0 ? '0' : v === 1 ? 'c' : fmt(v * 100, { unit: '%' }), end: v === 1 }
  })
  // the headline: left of the rings, as wide as they leave it at its lowest line
  const hx = 4
  const hy = TOP + 14
  const low = hy + 20 + 17 + 5
  let edge = w
  for (const m of items) {
    if (m.kind !== 'ring' || low < m.cy - m.r) continue
    const dy = Math.max(0, m.cy - low)
    edge = Math.min(edge, m.cx - Math.sqrt(m.r ** 2 - dy ** 2))
  }
  const biggest = items.filter((m) => m.kind === 'ring').sort((a, b) => b.r - a.r)[0] ?? null
  return { w, h, base, items, xa0, xa1, yE, yV, xE, xV, eTicks, eLabels, vTicks, vLabels, hx, hy, hw: edge - 14 - hx, biggest }
})

// ---- the way of the dot from one stage to another ----
const line = (a, b) => ({ x0: a.x, y0: a.y, x1: b.x, y1: b.y, len: Math.hypot(b.x - a.x, b.y - a.y) })
const arc = (m, a0, a1) => ({ cx: m.cx, cy: m.cy, r: m.r, a0, a1, len: m.r * Math.abs(a1 - a0) })
const flip = (s) => (s.r ? { ...s, a0: s.a1, a1: s.a0 } : { ...s, x0: s.x1, y0: s.y1, x1: s.x0, y1: s.y0 })
function route(items, from, to) {
  const a = items[Math.min(from, to)]
  const b = items[Math.max(from, to)]
  let segs = []
  if (a.kind === 'ring') segs.push(arc(a, -Math.PI / 2, -1.5 * Math.PI))   // from the top, down the left half
  segs.push(line(a.tan, b.tan))
  if (b.kind === 'ring') segs.push(arc(b, Math.PI / 2, -Math.PI / 2))      // from the foot, up the right half
  if (from > to) segs = segs.reverse().map(flip)
  return { segs, total: segs.reduce((t, s) => t + s.len, 0) }
}
function pointOn(s, t) {
  if (s.r) {
    const a = s.a0 + (s.a1 - s.a0) * t
    return { x: s.cx + s.r * Math.cos(a), y: s.cy + s.r * Math.sin(a) }
  }
  return { x: s.x0 + (s.x1 - s.x0) * t, y: s.y0 + (s.y1 - s.y0) * t }
}
function pointAt(segs, d) {
  let left = d
  for (let i = 0; i < segs.length; i++) {
    const s = segs[i]
    if (left <= s.len || i === segs.length - 1) return pointOn(s, s.len ? Math.min(1, Math.max(0, left / s.len)) : 0)
    left -= s.len
  }
  return { x: 0, y: 0 }
}
const n1 = (v) => v.toFixed(1)
function subPath(segs, d0, d1) {
  let d = ''
  let at = 0
  for (const s of segs) {
    const lo = Math.max(d0, at)
    const hi = Math.min(d1, at + s.len)
    if (hi > lo && s.len > 0) {
      const p = pointOn(s, (lo - at) / s.len)
      const q = pointOn(s, (hi - at) / s.len)
      if (!d) d = `M${n1(p.x)} ${n1(p.y)}`
      d += s.r ? `A${n1(s.r)} ${n1(s.r)} 0 0 ${s.a1 > s.a0 ? 1 : 0} ${n1(q.x)} ${n1(q.y)}` : `L${n1(q.x)} ${n1(q.y)}`
    }
    at += s.len
  }
  return d
}
const ease = (u) => (u < 0.5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2)
const pace = (u) => 12 * Math.min(u, 1 - u) ** 2                          // the slope of `ease`

// The movement lives in this window only: { from, to, u }, u from 0 to 1. The state holds the stage alone.
const fly = shallowRef(null)
let raf = 0
let timer = 0
function land() {
  if (raf) cancelAnimationFrame(raf)
  if (timer) clearTimeout(timer)
  raf = 0
  timer = 0
  fly.value = null
}
const still = () => typeof window === 'undefined'
  || window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  || document.visibilityState === 'hidden'
watch(() => state.stage, (now, before) => {
  land()
  const from = clampStage(before)
  const to = clampStage(now)
  if (!state.$live || !geo.value || from === to || still()) return
  const ms = Math.min(1300, Math.max(600, 450 + 1.1 * route(geo.value.items, from, to).total))
  const t0 = performance.now()
  const step = (t) => {
    const u = Math.min(1, Math.max(0, (t - t0) / ms))
    if (u >= 1) { land(); return }
    fly.value = { from, to, u }
    raf = requestAnimationFrame(step)
  }
  fly.value = { from, to, u: 0 }
  raf = requestAnimationFrame(step)
  timer = setTimeout(land, ms + 300)                                      // a window that draws no frames lands too
})
onBeforeUnmount(land)

const flight = computed(() => {
  const f = fly.value
  const g = geo.value
  if (!f || !g || !g.items[f.from] || !g.items[f.to]) return null
  const r = route(g.items, f.from, f.to)
  const e = ease(f.u)
  const d = e * r.total
  const tail = Math.min(110, 0.07 * pace(f.u) * r.total)
  return { ...f, e, dot: pointAt(r.segs, d), tail: tail > 2 ? subPath(r.segs, Math.max(0, d - tail), d) : '' }
})
const dot = computed(() => flight.value?.dot ?? geo.value?.items[cur.value]?.rest ?? { x: 0, y: 0 })
// the machine that is lit: the one left until the dot is over half its way
const lit = computed(() => (flight.value ? (flight.value.e < 0.55 ? flight.value.from : flight.value.to) : cur.value))
const tone = (i) => (i === lit.value ? 'now' : i < lit.value ? 'past' : 'later')

const machines = computed(() => (geo.value?.items ?? []).map((m) => ({ ...m, tone: tone(m.i) })))
const beam = computed(() => {
  const items = geo.value?.items ?? []
  return items.slice(0, -1).map((m, i) => ({
    k: i,
    x1: m.kind === 'source' ? m.sx + 6 : m.tan.x,
    x2: items[i + 1].tan.x,
    y: m.tan.y,
    tone: i < lit.value ? 'past' : 'later',
  }))
})

// ---- the two axes ----
const onAxes = (i) => ({ e: geo.value.xE(stages.value[i].kinetic_eV), v: geo.value.xV(stages.value[i].beta) })
const heads = computed(() => {
  if (!geo.value) return { e: 0, v: 0 }
  const f = flight.value
  if (!f) return onAxes(cur.value)
  const a = onAxes(f.from)
  const b = onAxes(f.to)
  return { e: a.e + (b.e - a.e) * f.e, v: a.v + (b.v - a.v) * f.e }
})
// the stages left behind: all before the present one; in a movement forwards, the one just left too
const reached = computed(() => {
  if (!geo.value) return []
  const f = flight.value
  const upTo = f ? (f.to > f.from ? f.from + 1 : f.to) : cur.value
  return stages.value.slice(0, upTo).map((s, i) => ({ id: s.id, ...onAxes(i) }))
})

// ---- the headline ----
const what = computed(() => {
  const g = geo.value
  if (!g || !S.value?.what) return []
  const max = Math.max(20, Math.floor(g.hw / CHAR))
  const out = []
  let row = ''
  for (const word of String(S.value.what).split(/\s+/)) {
    if (row && row.length + 1 + word.length > max) { out.push(row); row = word } else row = row ? `${row} ${word}` : word
  }
  if (row) out.push(row)
  return out
})

// ---- controls and readout ----
const stageButtons = computed(() => stages.value.map((s) => ({ id: s.id, label: s.short, title: s.name })))
function pick(id) {
  const i = stages.value.findIndex((s) => s.id === id)
  if (i >= 0) state.stage = i
}
function next() { if (cur.value < last.value) state.stage = cur.value + 1 }
function press(pt) {
  const g = geo.value
  if (!g) return
  const hit = g.items.find((m) => {
    if (Math.abs(pt.x - m.lx) <= 28 && pt.y >= g.base + 4 && pt.y <= g.base + 42) return true
    if (m.kind === 'ring') return Math.hypot(pt.x - m.cx, pt.y - m.cy) <= m.r + 6
    if (m.kind === 'linear') return pt.x >= m.x0 - 4 && pt.x <= m.x1 + 6 && Math.abs(pt.y - g.base) <= 14
    return pt.x <= m.tan.x && pt.y >= g.base - 64 && pt.y <= g.base + 8
  })
  if (hit) state.stage = hit.i
}
const rows = computed(() => {
  const s = S.value
  if (!s) return []
  return [
    { wide: s.name, tone: 'accent' },
    { label: s.given === 'momentum' ? 'momentum' : 'energy', value: s.energy_text },
    { label: 'speed, share of c', value: pct(s) },
    { label: 'slower than light by', value: slower(s.slower_by_m_s), note: `light: ${fmt(data.value.c_m_s, { unit: 'm/s' })}` },
    { label: 'particle', value: s.particle },
  ]
})
const label = computed(() => (S.value ? `${S.value.name}: ${S.value.energy_text}, ${pct(S.value)} of the speed of light` : ''))
</script>

<template>
  <DemoFrame class="ac" :ready="ready" side="17rem" instruction="Guess the speed, then press next.">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" plain interactive :label="label" @press="press">
        <template v-if="geo && S">
          <defs>
            <radialGradient :id="`${id}-glow`">
              <stop class="ac-glow-0" offset="0" />
              <stop class="ac-glow-1" offset="1" />
            </radialGradient>
          </defs>

          <!-- the headline -->
          <text class="ac-name" :x="geo.hx" :y="geo.hy">{{ S.name }}<tspan v-if="S.size_text" class="ac-size" dx="12">{{ S.size_text }}</tspan></text>
          <text v-for="(row, i) in what" :key="`w${i}`" class="ac-what" :x="geo.hx" :y="geo.hy + 20 + i * 17">{{ row }}</text>

          <!-- the beam line and the machines on it -->
          <line v-for="b in beam" :key="`b${b.k}`" class="ac-beam" :class="b.tone" :x1="b.x1" :y1="b.y" :x2="b.x2" :y2="b.y" />
          <g v-for="m in machines" :key="m.id" class="ac-m" :class="m.tone">
            <template v-if="m.kind === 'ring'">
              <template v-if="m.tone === 'now'">
                <circle class="ac-halo ac-halo-wide" :cx="m.cx" :cy="m.cy" :r="m.r" />
                <circle class="ac-halo" :cx="m.cx" :cy="m.cy" :r="m.r" />
              </template>
              <circle class="ac-ring" :cx="m.cx" :cy="m.cy" :r="m.r" />
            </template>
            <template v-else-if="m.kind === 'linear'">
              <line v-if="m.tone === 'now'" class="ac-halo ac-halo-line" :x1="m.x0" :y1="geo.base" :x2="m.x1" :y2="geo.base" />
              <rect v-for="(c, k) in m.cells" :key="k" class="ac-cell" :x="c.x" :y="c.y" :width="c.w" :height="c.h" rx="1.5" />
            </template>
            <template v-else>
              <rect v-if="m.tone === 'now'" class="ac-halo ac-halo-bottle" :x="m.bx" :y="geo.base - 47" width="16" height="46" rx="6" />
              <rect class="ac-bottle" :x="m.bx" :y="geo.base - 47" width="16" height="46" rx="6" />
              <rect class="ac-bottle" :x="m.bx + 5" :y="geo.base - 55" width="6" height="8" rx="1" />
              <path class="ac-pipe" :d="m.pipe" />
              <rect class="ac-bottle" :x="m.sx - 6" :y="geo.base - 6" width="12" height="12" rx="2" />
            </template>
            <text class="ac-short" :x="m.lx" :y="geo.base + 20" text-anchor="middle">{{ m.short }}</text>
            <text class="ac-energy" :x="m.lx" :y="geo.base + 36" text-anchor="middle">{{ m.energy }}</text>
          </g>
          <text v-if="geo.biggest" class="ac-scale" :x="geo.biggest.cx" :y="geo.biggest.cy" text-anchor="middle" dominant-baseline="central">not to scale</text>

          <!-- energy, each mark ten times the one before; speed, from 0 to c -->
          <text class="ixf-label" :x="geo.xa0 - 16" :y="geo.yE + 5" text-anchor="end">energy</text>
          <text class="ixf-tl ac-hint" :x="geo.xa0 - 16" :y="geo.yE + 21" text-anchor="end">each mark ×10</text>
          <text class="ixf-label" :x="geo.xa0 - 16" :y="geo.yV + 5" text-anchor="end">speed</text>
          <text class="ixf-tl ac-hint" :x="geo.xa0 - 16" :y="geo.yV + 21" text-anchor="end">share of c</text>
          <line class="ac-track" :x1="geo.xa0" :y1="geo.yE" :x2="geo.xa1" :y2="geo.yE" />
          <path class="ac-ticks" :d="geo.eTicks" />
          <text v-for="t in geo.eLabels" :key="`e${t.text}`" class="ixf-tl ac-tick" :x="t.x" :y="geo.yE - 12" text-anchor="middle">{{ t.text }}</text>
          <line class="ac-track" :x1="geo.xa0" :y1="geo.yV" :x2="geo.xa1" :y2="geo.yV" />
          <path class="ac-ticks" :d="geo.vTicks" />
          <line class="ac-wall" :x1="geo.xa1" :y1="geo.yV - 9" :x2="geo.xa1" :y2="geo.yV + 7" />
          <text v-for="t in geo.vLabels" :key="`v${t.text}`" class="ixf-tl ac-tick" :class="{ end: t.end }" :x="t.x" :y="geo.yV + 21" text-anchor="middle">{{ t.text }}</text>

          <line v-for="p in reached" :key="`l${p.id}`" class="ac-link" :x1="p.e" :y1="geo.yE + 5" :x2="p.v" :y2="geo.yV - 5" />
          <line class="ac-link now" :x1="heads.e" :y1="geo.yE + 6" :x2="heads.v" :y2="geo.yV - 6" />
          <line class="ac-fill-halo" :x1="geo.xa0" :y1="geo.yE" :x2="heads.e" :y2="geo.yE" />
          <line class="ac-fill" :x1="geo.xa0" :y1="geo.yE" :x2="heads.e" :y2="geo.yE" />
          <line class="ac-fill-halo" :x1="geo.xa0" :y1="geo.yV" :x2="heads.v" :y2="geo.yV" />
          <line class="ac-fill" :x1="geo.xa0" :y1="geo.yV" :x2="heads.v" :y2="geo.yV" />
          <template v-for="p in reached" :key="`p${p.id}`">
            <circle class="ac-mark" :cx="p.e" :cy="geo.yE" r="2.6" />
            <circle class="ac-mark" :cx="p.v" :cy="geo.yV" r="2.6" />
          </template>
          <circle class="ac-head" :cx="heads.e" :cy="geo.yE" r="4.6" />
          <circle class="ac-head" :cx="heads.v" :cy="geo.yV" r="4.6" />

          <!-- the particle -->
          <template v-if="flight?.tail">
            <path class="ac-tail ac-tail-wide" :d="flight.tail" />
            <path class="ac-tail" :d="flight.tail" />
          </template>
          <circle class="ac-dot-light" :cx="dot.x" :cy="dot.y" r="13" :fill="`url(#${id}-glow)`" />
          <circle class="ac-dot" :cx="dot.x" :cy="dot.y" r="4.2" />
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="[{ id: 'next', label: 'next', title: 'the next machine', disabled: cur >= last }]" @press="next" />
      <DemoButtons :buttons="stageButtons" :active="S?.id ?? null" reset @press="pick" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="rows" />
    </template>
  </DemoFrame>
</template>

<style scoped>
/* The drawing is a diagram: the slides' sans. The two axes keep the figures' face (class ixf of the plot). */
.ac-name,
.ac-what,
.ac-short,
.ac-energy,
.ac-scale { font-family: var(--font-sans); font-variant-numeric: tabular-nums; }
.ac-name { fill: var(--accent); font-size: var(--fig-axis-label); font-weight: 700; }
.ac-size { fill: var(--fg); font-size: var(--fig-tick-label); font-weight: 400; }
.ac-what { fill: var(--dim); font-size: var(--fig-tick-label); }
.ac-scale { fill: var(--dim); font-size: var(--fig-tick-label); font-style: italic; pointer-events: none; }

.ac-beam { stroke: var(--dim); stroke-width: 1.2; opacity: 0.7; stroke-linecap: round; }
.ac-beam.past { stroke: var(--accent); opacity: 0.5; }
.ac-ring,
.ac-cell,
.ac-bottle,
.ac-pipe { fill: none; stroke: var(--dim); stroke-width: 1.2; opacity: 0.8; transition: stroke 0.3s, opacity 0.3s; }
.ac-pipe { stroke-linejoin: round; }
.past .ac-ring,
.past .ac-cell,
.past .ac-bottle,
.past .ac-pipe { stroke: var(--accent); stroke-width: 1.4; opacity: 0.6; }
.now .ac-ring,
.now .ac-cell,
.now .ac-bottle,
.now .ac-pipe { stroke: var(--accent); stroke-width: 2; opacity: 1; }
/* the lit machine's edge of light: wide strokes under the line, no filter */
.ac-halo { fill: none; stroke: var(--accent); stroke-width: 6; opacity: 0.17; stroke-linecap: round; }
.ac-halo-wide { stroke-width: 13; opacity: 0.07; }
.ac-halo-line { stroke-width: 17; opacity: 0.12; }
.ac-halo-bottle { stroke-width: 7; opacity: 0.14; }
.ac-short { fill: var(--dim); font-size: var(--fig-axis-label); }
.ac-energy { fill: var(--dim); font-size: var(--fig-tick-label); }
.past .ac-short { fill: var(--fg); }
.now .ac-short { fill: var(--accent); font-weight: 700; }
.now .ac-energy { fill: var(--fg); }

.ac-hint { fill: var(--dim); }
.ac-track { stroke: var(--dim); stroke-width: 1; opacity: 0.8; }
.ac-ticks { fill: none; stroke: var(--dim); stroke-width: 1; }
.ac-tick { fill: var(--dim); }
.ac-tick.end { fill: var(--fg); }
.ac-wall { stroke: var(--fg); stroke-width: 1.4; stroke-linecap: round; }
.ac-link { stroke: var(--accent); stroke-width: 1; opacity: 0.3; }
.ac-link.now { stroke-width: 1.5; opacity: 0.9; }
.ac-fill { stroke: var(--accent); stroke-width: 3; stroke-linecap: round; }
.ac-fill-halo { stroke: var(--accent); stroke-width: 9; stroke-linecap: round; opacity: 0.14; }
.ac-mark { fill: var(--accent); opacity: 0.75; }
.ac-head { fill: var(--fg); stroke: var(--accent); stroke-width: 1.6; }

.ac-glow-0 { stop-color: var(--accent); stop-opacity: 0.6; }
.ac-glow-1 { stop-color: var(--accent); stop-opacity: 0; }
.ac-dot-light { pointer-events: none; }
.ac-dot { fill: var(--fg); stroke: var(--accent); stroke-width: 1.6; }
.ac-tail { fill: none; stroke: var(--accent); stroke-width: 2.4; stroke-linecap: round; opacity: 0.8; }
.ac-tail-wide { stroke-width: 8; opacity: 0.2; }

@media (prefers-reduced-motion: reduce) {
  .ac-ring,
  .ac-cell,
  .ac-bottle,
  .ac-pipe { transition: none; }
}
</style>
