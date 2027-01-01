<!--
  DetectorLayers — a transverse slice of a general-purpose detector, as a
  wedge of bands from the collision point outwards, and what one particle
  leaves in each band. The room names the layers first, then "show" draws
  the particle's path and lights the layers that record it.

    <DetectorLayers src="p01_detector" class="fig-fill mt-sm" />

  Props
    src     the data file (data2027/<src>.json, written by
            figures/src/data2027/p1_01_information_and_data.py, cern_part0):
            layers, inside out ({ id, name, short, measures }); particles
            ({ id, name, symbol, charge, example, records: layer id → kind,
            seen_as }); kinds (kind → its words: "track", "stops", "trace")
    syncId  a suffix for a second copy on one slide

  Controls. A button per particle (its symbol) picks it and hides the
  answer: its name, its symbol at the collision point, a "?" in every layer.
  "show" draws the path and lights the layers; pressed again it hides them.
  "reset": the first particle, not shown.
  Readout: the particle (with the file's example), its charge, and, once
  shown, each layer that recorded it with the file's words for the kind
  ("recorded in: none" and the file's `seen_as` for a particle with no
  record). The key at the top left of the picture gives the same words
  beside each mark.

  What is drawn, all from the file's records
    track   a dot where the path crosses each sensor of the layer; the layer lit
    stops   the path ends in a shower; the layer lit
    trace   a ring on the path; the layer in a thin outline of the accent
    no record   the layer dim
    A charged particle's path is an arc inside the magnet (a negative charge
    bends towards the baseline, a positive one away from it) and bends the
    other way outside it; a neutral one is a straight dashed line; a
    particle with no record at all is a faint dotted arrow through every
    layer, with the first words of its `seen_as`. A path that does not stop
    ends in an arrowhead outside the last layer.
    The radii, the bend and the sensors inside a band are the drawing's, not
    measurements: the file gives the order of the layers and the records.
    The magnet is the layer with id "magnet"; the bands of iron between the
    muon stations carry no name.
  The path is drawn in 0.5 s (not with "reduce motion"); the picture at the
  end is the same without it, and a slide entered again shows it at once.

  Checked (data2027/p01_detector.json; the readout lists the same)
    electron e⁻, −1        Tracker track, ECAL stops: Tracker and ECAL lit
    photon γ, 0            ECAL stops: ECAL lit; dashed, no dots in the Tracker
    muon μ⁻, −1            Tracker track, ECAL trace, HCAL trace, Muon chambers
                           track: Tracker and Muon chambers lit, a ring in each
                           calorimeter; the bend turns at the magnet
    charged hadron π⁺, +1  Tracker track, ECAL trace, HCAL stops: Tracker and
                           HCAL lit, a ring in ECAL; bends the other way
    neutral hadron n, 0    ECAL trace, HCAL stops: HCAL lit, a ring in ECAL; dashed
    neutrino ν, 0          nothing: no layer lit; "missing momentum" on the arrow
    The magnet records none of the six.
-->
<script setup>
import { computed, ref, watch } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const layers = computed(() => data.value?.layers ?? [])
const particles = computed(() => data.value?.particles ?? [])
const kinds = computed(() => data.value?.kinds ?? {})
const ready = computed(() => layers.value.length > 0 && particles.value.length > 0)

// particle: '' = the first of the file
const state = useDemoSync(`DetectorLayers${props.syncId}`, { particle: '', shown: false })
const P = computed(() => particles.value.find((p) => p.id === state.particle) ?? particles.value[0])
const records = computed(() => P.value?.records ?? {})
const layerName = (L) => L.short ?? L.name

// The path is drawn only when "show" is pressed while the slide is open.
const anim = ref(false)
watch(() => state.shown, (v, was) => { anim.value = !!v && !was })

// "e⁻" as the kit's symbol markup: an italic letter and a raised sign.
const RAISED = { '⁺': '+', '⁻': '\u2212', '⁰': '0' }
function symText(s) {
  const m = String(s ?? '').match(/^(.*?)([⁺⁻⁰]+)$/)
  return m ? `*${m[1]}*^{${[...m[2]].map((c) => RAISED[c]).join('')}}` : `*${s ?? ''}*`
}

// ---- the drawing: how a layer of each id looks (not data: widths and sensors of the picture) ----
const LOOK = {
  tracker: { w: 2.3, look: 'tracker' },
  ecal: { w: 1.15, look: 'crystals' },
  hcal: { w: 1.8, look: 'sampling' },
  magnet: { w: 0.75, look: 'coil' },
  muon: { w: 2.8, look: 'stations' },
}
const PLAIN = { w: 1.5, look: 'plain' }
const DEG = Math.PI / 180
const CH = 9.2                                        // the width of a character of a label, px
const n1 = (v) => Math.round(v * 10) / 10

function twoLines(text) {
  const words = text.split(' ')
  let best = 1
  for (let k = 1; k < words.length; k++) {
    const len = (a) => words.slice(0, a).join(' ').length
    if (Math.abs(len(k) - text.length / 2) < Math.abs(len(best) - text.length / 2)) best = k
  }
  return [words.slice(0, best).join(' '), words.slice(best).join(' ')]
}

const box = usePlotBox()
const G = computed(() => {
  const { w, h } = box
  if (!(w > 0 && h > 0) || !ready.value) return null
  const pad = { l: 14, r: 18, t: 10, b: 46 }
  const ox = pad.l + 12
  const oy = h - pad.b
  const availW = w - ox - pad.r
  const availH = oy - pad.t
  const A = Math.asin(Math.min(0.62, Math.max(0.4, availH / availW)))     // the wedge's angle
  const R = Math.max(60, Math.min(availW, availH / Math.sin(A)))
  const xy = (r, a) => [ox + r * Math.cos(a), oy - r * Math.sin(a)]
  const pt = (r, a) => xy(r, a).map(n1).join(' ')
  const sector = (ri, ro) => `M${pt(ri, 0)}L${pt(ro, 0)}A${n1(ro)} ${n1(ro)} 0 0 0 ${pt(ro, A)}L${pt(ri, A)}A${n1(ri)} ${n1(ri)} 0 0 1 ${pt(ri, 0)}Z`
  const arc = (r) => `M${pt(r, 0)}A${n1(r)} ${n1(r)} 0 0 0 ${pt(r, A)}`
  const rays = (ri, ro, n) => Array.from({ length: n - 1 }, (_, j) => `M${pt(ri, ((j + 1) * A) / n)}L${pt(ro, ((j + 1) * A) / n)}`).join('')

  const looks = layers.value.map((L) => LOOK[L.id] ?? PLAIN)
  const r0 = 0.06 * R
  const gap = 0.018 * R
  const unit = (R - r0 - gap * (looks.length - 1)) / looks.reduce((t, l) => t + l.w, 0)
  let r = r0
  const bands = layers.value.map((L, i) => {
    const ri = r
    const ro = ri + looks[i].w * unit
    r = ro + gap
    const d = ro - ri
    const look = looks[i].look
    let bodies = [sector(ri, ro)]
    let detail = ''
    const iron = []
    const hitR = []
    if (look === 'tracker') {
      for (let k = 0; k < 7; k++) { const rr = ri + ((k + 0.5) / 7) * d; detail += arc(rr); hitR.push(rr) }
    } else if (look === 'crystals') {
      detail = rays(ri, ro, Math.max(6, Math.round(A / (1.8 * DEG))))
    } else if (look === 'sampling') {
      for (let k = 1; k < 5; k++) detail += arc(ri + (k / 5) * d)
      detail += rays(ri, ro, Math.max(3, Math.round(A / (5 * DEG))))
    } else if (look === 'coil') {
      detail = arc(ri + d / 3) + arc(ri + (2 * d) / 3)
    } else if (look === 'stations') {
      const n = 4
      const t = 0.15 * d
      const slab = (d - n * t) / (n - 1)
      bodies = []
      for (let k = 0; k < n; k++) {
        const a = ri + k * (t + slab)
        bodies.push(sector(a, a + t))
        hitR.push(a + t / 2)
        if (k < n - 1) iron.push(sector(a + t + 3, a + t + slab - 3))
      }
    } else {
      for (let k = 0; k < 4; k++) hitR.push(ri + ((k + 0.5) / 4) * d)
    }
    const mid = (ri + ro) / 2
    return {
      id: L.id, look, ri, ro, d, mid, bodies, detail, iron, hitR,
      lines: [layerName(L)],
      lx: n1(ox + mid),
      q: xy(mid, A / 2).map(n1),
    }
  })
  // two labels that would touch: the wider one-line label of the pair goes on two lines
  const wide = (b) => Math.max(...b.lines.map((t) => t.length)) * CH
  const splittable = (b) => b.lines.length === 1 && b.lines[0].includes(' ')
  for (let pass = 0; pass < bands.length; pass++) {
    let changed = false
    for (let i = 0; i + 1 < bands.length; i++) {
      const a = bands[i]
      const b = bands[i + 1]
      if (a.lx + wide(a) / 2 + 10 <= b.lx - wide(b) / 2) continue
      const pickFrom = [a, b].filter(splittable).sort((u, v) => wide(v) - wide(u))
      if (!pickFrom.length) continue
      pickFrom[0].lines = twoLines(pickFrom[0].lines[0])
      changed = true
    }
    if (!changed) break
  }
  return { w, h, pad, ox, oy, A, R, r0, bands, pipe: arc(0.72 * r0) }
})

// ---- the path of the chosen particle ----
const SPRAY = [[0, 0, 1], [9, 0.1, 0.92], [-9, 0.06, 0.88], [19, 0.16, 0.74], [-18, 0.2, 0.7], [31, 0.24, 0.5], [-30, 0.28, 0.52], [4, 0.45, 0.8], [-13, 0.5, 0.95]]
const flight = computed(() => {
  const g = G.value
  const p = P.value
  if (!g || !p) return null
  const { R, A, ox, oy, bands } = g
  const rec = records.value
  const q = Math.sign(Number(p.charge) || 0)
  const stop = bands.find((b) => rec[b.id] === 'stops')
  const magnet = bands.find((b) => b.look === 'coil')
  const rField = magnet ? magnet.mid : Infinity       // the bend turns here
  const rEnd = stop ? stop.ri + 0.2 * stop.d : R + 10
  const kIn = q ? (2 * Math.sin(0.36 * A)) / Math.min(rEnd, rField, R) : 0
  const kOut = -1.5 * kIn
  const ds = R / 500
  let x = 0
  let y = 0
  let th = 0
  let s = 0
  const pts = [{ x, y, r: 0, s, th }]
  for (let i = 0; i < 5000; i++) {
    const rr = Math.hypot(x, y)
    if (rr >= rEnd) break
    th += q * (rr < rField ? kIn : kOut) * ds
    x += Math.cos(th) * ds
    y += Math.sin(th) * ds
    s += ds
    pts.push({ x, y, r: Math.hypot(x, y), s, th })
  }
  // turned about the collision point so that the path stays in the middle of the wedge
  let lo = 0
  let hi = 0
  for (const m of pts) if (m.r > 0.05 * R) { const a = Math.atan2(m.y, m.x); lo = Math.min(lo, a); hi = Math.max(hi, a) }
  const turn = A / 2 - (lo + hi) / 2
  const c = Math.cos(turn)
  const sn = Math.sin(turn)
  const S = pts[pts.length - 1].s || 1
  const place = (m) => ({ x: ox + m.x * c - m.y * sn, y: oy - (m.x * sn + m.y * c), ang: m.th + turn, f: m.s / S })
  const at = (rr) => {
    const k = pts.findIndex((m) => m.r >= rr)
    if (k < 0) return null
    if (k === 0) return place(pts[0])
    const a = pts[k - 1]
    const b = pts[k]
    const u = (rr - a.r) / (b.r - a.r || 1)
    return place({ x: a.x + (b.x - a.x) * u, y: a.y + (b.y - a.y) * u, th: a.th + (b.th - a.th) * u, s: a.s + (b.s - a.s) * u })
  }
  const line = pts.filter((_, i) => i % 3 === 0 || i === pts.length - 1).map(place)
  const d = line.map((m, i) => `${i ? 'L' : 'M'}${n1(m.x)} ${n1(m.y)}`).join('')
  const end = place(pts[pts.length - 1])
  const dir = (a) => [Math.cos(a), -Math.sin(a)]
  const delay = (f) => `${(0.5 * f).toFixed(2)}s`

  const hits = []
  const traces = []
  for (const b of bands) {
    if (rec[b.id] === 'track') for (const rr of b.hitR) { const m = at(rr); if (m) hits.push({ x: n1(m.x), y: n1(m.y), d: delay(m.f) }) }
    if (rec[b.id] === 'trace') { const m = at(b.mid); if (m) traces.push({ x: n1(m.x), y: n1(m.y), d: delay(m.f) }) }
  }
  let burst = null
  if (stop) {
    const L = 0.62 * stop.d
    const seg = SPRAY.map(([deg, from, to]) => {
      const [ux, uy] = dir(end.ang + deg * DEG)
      return `M${n1(end.x + ux * from * L)} ${n1(end.y + uy * from * L)}L${n1(end.x + ux * to * L)} ${n1(end.y + uy * to * L)}`
    }).join('')
    const [ux, uy] = dir(end.ang)
    burst = { d: seg, cx: n1(end.x + ux * 0.5 * L), cy: n1(end.y + uy * 0.5 * L), rx: n1(0.62 * L), ry: n1(0.36 * L), rot: n1(-end.ang / DEG) }
  }
  let head = null
  if (!stop) {
    const wing = (deg) => { const [ux, uy] = dir(end.ang + deg * DEG); return `${n1(end.x - ux * 9)} ${n1(end.y - uy * 9)}` }
    head = `M${wing(26)}L${n1(end.x)} ${n1(end.y)}L${wing(-26)}`
  }
  const ghost = Object.keys(rec).length === 0
  let seen = null
  if (ghost && p.seen_as) {
    const m = at(0.5 * R)
    if (m) {
      const [px, py] = dir(m.ang + Math.PI / 2)
      seen = { text: String(p.seen_as).split(':')[0].trim(), x: n1(m.x + px * 10), y: n1(m.y + py * 10), rot: n1(-m.ang / DEG) }
    }
  }
  const lit = Object.fromEntries(bands.map((b) => [b.id, delay(at(b.ri)?.f ?? 0)]))
  return { d, kind: ghost ? 'ghost' : q ? 'solid' : 'dashed', hits, traces, burst, head, seen, lit }
})

// ---- each layer's state: not shown yet, lit, a thin outline, or dim ----
const view = computed(() => (G.value?.bands ?? []).map((b) => {
  const kind = records.value[b.id]
  return { ...b, state: !state.shown ? 'guess' : !kind ? 'off' : kind === 'trace' ? 'faint' : 'lit', delay: flight.value?.lit[b.id] ?? '0s' }
}))

// ---- the legend: the file's kinds, in the order a path meets them ----
const legend = computed(() => {
  const order = ['track', 'stops', 'trace']
  return Object.keys(kinds.value).sort((a, b) => (order.indexOf(a) + 9) % 9 - (order.indexOf(b) + 9) % 9).map((k) => ({ kind: k, text: kinds.value[k] }))
})

// ---- controls and readout ----
const buttons = computed(() => particles.value.map((p) => ({ id: p.id, label: symText(p.symbol), title: p.name })))
function pick(id) { state.shown = false; state.particle = id }
function show() { state.shown = !state.shown }
const recorded = computed(() => layers.value.filter((L) => records.value[L.id]))
const readout = computed(() => {
  const p = P.value
  const rows = [
    { label: 'particle', value: p.name, note: p.example },
    { label: 'charge', value: fmt(Number(p.charge), { sign: true }) },
  ]
  if (!state.shown) rows.push({ label: 'recorded in', value: '?' })
  else if (!recorded.value.length) {
    rows.push({ label: 'recorded in', value: 'none' })
    if (p.seen_as) {
      const [head, ...rest] = String(p.seen_as).split(':')
      rows.push({ label: 'seen as', value: head.trim(), tone: 'accent', note: rest.join(':').trim() || undefined })
    }
  } else {
    for (const L of recorded.value) {
      const kind = records.value[L.id]
      rows.push({ label: layerName(L), value: kinds.value[kind] ?? kind, tone: kind === 'trace' ? 'dim' : 'accent' })
    }
  }
  return rows
})
const label = computed(() => {
  if (!ready.value) return ''
  const said = !state.shown ? 'layers not shown' : recorded.value.length ? recorded.value.map((L) => `${layerName(L)}: ${records.value[L.id]}`).join(', ') : 'no layer'
  return `A slice of a detector, inside out: ${layers.value.map(layerName).join(', ')}. ${P.value.name}: ${said}`
})
</script>

<template>
  <DemoFrame class="dl" :ready="ready" side="18.5rem" instruction="Pick a particle. Guess its layers, then press show.">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" plain :label="label">
        <g v-if="G" class="dl-root" :class="{ 'dl-anim': anim }">
          <defs>
            <radialGradient :id="`${id}-glow`">
              <stop class="dl-stop-in" offset="0" />
              <stop class="dl-stop-out" offset="1" />
            </radialGradient>
            <mask v-if="flight" :id="`${id}-draw`" class="dl-draw" maskUnits="userSpaceOnUse" x="0" y="0" :width="G.w" :height="G.h">
              <path :key="`${P.id}-${state.shown}`" class="dl-reveal" :d="flight.d" pathLength="1" />
            </mask>
          </defs>

          <!-- the layers, inside out -->
          <g v-for="L in view" :key="L.id" class="dl-layer" :class="[`dl-${L.state}`, `dl-look-${L.look}`]" :style="{ '--d': L.delay }">
            <path v-for="(d, i) in L.iron" :key="`i${i}`" class="dl-iron" :d="d" />
            <path v-for="(d, i) in L.bodies" :key="`h${i}`" class="dl-halo dl-halo-wide" :d="d" />
            <path v-for="(d, i) in L.bodies" :key="`g${i}`" class="dl-halo" :d="d" />
            <path v-for="(d, i) in L.bodies" :key="`b${i}`" class="dl-body" :d="d" />
            <path v-if="L.detail" class="dl-detail" :d="L.detail" />
            <text v-for="(t, i) in L.lines" :key="`t${i}`" class="dl-label" :x="L.lx" :y="G.oy + 19 + 17 * i" text-anchor="middle">{{ t }}</text>
            <text v-if="!state.shown" class="dl-q dm-halo" :x="L.q[0]" :y="L.q[1]" text-anchor="middle" dominant-baseline="central">?</text>
          </g>

          <!-- the collision point -->
          <path class="dl-pipe" :d="G.pipe" />
          <circle class="dl-ip-ring" :cx="G.ox" :cy="G.oy" r="7.5" />
          <circle class="dl-ip" :cx="G.ox" :cy="G.oy" r="3.2" />
          <text class="dl-ip-sym" :x="G.ox" :y="G.oy + 27" text-anchor="middle"><DemoSym svg :text="symText(P.symbol)" :size="15.625" /></text>

          <!-- the particle, and what the marks mean -->
          <text class="dl-name" :x="G.pad.l" :y="G.pad.t + 20">{{ P.name }}<tspan class="dl-name-sym" dx="12"><DemoSym svg :text="symText(P.symbol)" :size="24" /></tspan></text>
          <g v-for="(k, i) in legend" :key="k.kind" class="dl-key" :transform="`translate(${G.pad.l + 9} ${G.pad.t + 46 + 20 * i})`">
            <template v-if="k.kind === 'track'">
              <circle class="dl-hit" cx="-6" cy="0" r="2.6" /><circle class="dl-hit" cx="1" cy="0" r="2.6" /><circle class="dl-hit" cx="8" cy="0" r="2.6" />
            </template>
            <path v-else-if="k.kind === 'stops'" class="dl-burst" d="M3.5 0L8.5 0M-1.5 0L-6.5 0M1 -2.5L1 -7.5M1 2.5L1 7.5M2.8 -1.8L5.6 -4.6M-0.8 1.8L-3.6 4.6M2.8 1.8L5.6 4.6M-0.8 -1.8L-3.6 -4.6" />
            <circle v-else-if="k.kind === 'trace'" class="dl-trace" cx="1" cy="0" r="4" />
            <text class="dl-key-text" x="20" y="0" dominant-baseline="central">{{ k.text }}</text>
          </g>

          <!-- the path and what it leaves -->
          <g v-if="state.shown && flight" :key="P.id" class="dl-flight" :class="`dl-${flight.kind}`">
            <g :mask="`url(#${id}-draw)`">
              <path class="dl-path-glow" :d="flight.d" />
              <path class="dl-path" :d="flight.d" />
              <path v-if="flight.head" class="dl-path-head" :d="flight.head" />
            </g>
            <g v-if="flight.burst" class="dl-pop" style="--d: 0.5s">
              <ellipse class="dl-burst-glow" :cx="flight.burst.cx" :cy="flight.burst.cy" :rx="flight.burst.rx" :ry="flight.burst.ry" :fill="`url(#${id}-glow)`" :transform="`rotate(${flight.burst.rot} ${flight.burst.cx} ${flight.burst.cy})`" />
              <path class="dl-burst" :d="flight.burst.d" />
            </g>
            <circle v-for="(m, i) in flight.traces" :key="`t${i}`" class="dl-trace dl-pop" :cx="m.x" :cy="m.y" r="4.6" :style="{ '--d': m.d }" />
            <circle v-for="(m, i) in flight.hits" :key="`h${i}`" class="dl-hit dl-pop" :cx="m.x" :cy="m.y" r="3.3" :style="{ '--d': m.d }" />
            <text v-if="flight.seen" class="dl-seen dm-halo dl-pop" style="--d: 0.3s" :x="flight.seen.x" :y="flight.seen.y" text-anchor="middle" :transform="`rotate(${flight.seen.rot} ${flight.seen.x} ${flight.seen.y})`">{{ flight.seen.text }}</text>
          </g>
        </g>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="buttons" :active="P?.id" @press="pick" />
      <DemoButtons :buttons="[{ id: 'show', label: 'show' }]" :active="state.shown ? 'show' : null" reset @press="show" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
/* Every class starts with dl-. Colours from the tokens only. */
.dl-root text { font-family: var(--font-sans); letter-spacing: 0; }

/* a layer: not shown yet */
.dl-body { fill: color-mix(in srgb, var(--dim) 8%, transparent); stroke: var(--dim); stroke-opacity: 1; stroke-width: 1.1; stroke-linejoin: round; }
.dl-detail { fill: none; stroke: var(--dim); stroke-width: 0.8; opacity: 0.5; }
.dl-iron { fill: color-mix(in srgb, var(--dim) 9%, transparent); }
.dl-look-coil .dl-body { fill: color-mix(in srgb, var(--dim) 26%, transparent); }
.dl-look-stations .dl-body { fill: color-mix(in srgb, var(--dim) 16%, transparent); }
.dl-halo { fill: none; stroke: var(--accent); stroke-width: 6; stroke-linejoin: round; opacity: 0; }
.dl-label { fill: var(--fg); font-size: var(--fig-axis-label); }
.dl-q { fill: var(--fg); font-size: 1.5rem; font-weight: 500; opacity: 0.85; }
.dl-body, .dl-detail, .dl-iron, .dl-halo, .dl-label { transition: fill 0.18s linear, stroke 0.18s linear, opacity 0.18s linear, stroke-opacity 0.18s linear; }
.dl-anim .dl-body, .dl-anim .dl-detail, .dl-anim .dl-iron, .dl-anim .dl-halo, .dl-anim .dl-label { transition-delay: var(--d, 0s); }

/* lit: it records the particle */
.dl-lit .dl-body { fill: color-mix(in srgb, var(--accent) 17%, transparent); stroke: var(--accent); stroke-opacity: 1; stroke-width: 1.4; }
.dl-lit .dl-detail { stroke: var(--accent); opacity: 0.6; }
.dl-lit .dl-halo { opacity: 0.2; }
.dl-lit .dl-halo-wide { stroke-width: 13; opacity: 0.09; }
.dl-lit .dl-label { fill: var(--accent); }
/* a trace: a thin outline */
.dl-faint .dl-body { fill: color-mix(in srgb, var(--accent) 5%, transparent); stroke: var(--accent); stroke-opacity: 0.55; }
.dl-faint .dl-detail { opacity: 0.3; }
/* no record */
.dl-off .dl-body { stroke-opacity: 0.5; fill: color-mix(in srgb, var(--dim) 4%, transparent); }
.dl-off .dl-detail { opacity: 0.22; }
.dl-off .dl-iron { opacity: 0.5; }
.dl-off .dl-label { fill: var(--dim); }

/* the collision point, the particle's name, the key */
.dl-pipe { fill: none; stroke: var(--dim); stroke-width: 0.75; opacity: 0.6; }
.dl-ip { fill: var(--fg); }
.dl-ip-ring { fill: none; stroke: var(--c2); stroke-width: 1.3; }
.dl-root .dl-ip-sym { fill: var(--c2); font-family: var(--font-figure); font-size: var(--fig-axis-label); }
.dl-name { fill: var(--fg); font-size: 1.5rem; font-weight: 500; }
.dl-root .dl-name-sym { fill: var(--c2); font-family: var(--font-figure); font-weight: 400; }
.dl-key-text { fill: var(--dim); font-size: var(--fig-tick-label); }

/* the path and its marks */
/* the mask reads the stroke's alpha, so its colour does not matter */
.dl-draw { mask-type: alpha; }
.dl-reveal { fill: none; stroke: var(--fg); stroke-width: 44; }
.dl-path { fill: none; stroke: var(--c2); stroke-width: 2.3; stroke-linecap: round; stroke-linejoin: round; }
.dl-path-glow { fill: none; stroke: var(--c2); stroke-width: 9; stroke-linecap: round; opacity: 0.16; }
.dl-path-head { fill: none; stroke: var(--c2); stroke-width: 2.3; stroke-linecap: round; stroke-linejoin: round; }
.dl-dashed .dl-path { stroke-dasharray: 8 6; stroke-linecap: butt; stroke-width: 2; }
.dl-dashed .dl-path-glow { opacity: 0.08; }
.dl-ghost .dl-path { stroke: var(--dim); stroke-dasharray: 2 7; stroke-width: 1.8; }
.dl-ghost .dl-path-glow { opacity: 0; }
.dl-ghost .dl-path-head { stroke: var(--dim); stroke-width: 1.8; }
.dl-hit { fill: var(--fg); stroke: var(--bg); stroke-width: 1.2; }
.dl-trace { fill: var(--bg); stroke: var(--c2); stroke-width: 1.7; }
.dl-burst { fill: none; stroke: var(--c2); stroke-width: 1.5; stroke-linecap: round; }
.dl-stop-in { stop-color: var(--c2); stop-opacity: 0.5; }
.dl-stop-out { stop-color: var(--c2); stop-opacity: 0; }
.dl-seen { fill: var(--fg); font-size: var(--fig-axis-label); }

/* drawn in 0.5 s after "show"; the end is the picture without it */
.dl-anim .dl-reveal { stroke-dasharray: 1; animation: dl-draw 0.5s linear both; }
.dl-anim .dl-pop { animation: dl-pop 0.12s ease-out both; animation-delay: var(--d, 0s); }
@keyframes dl-draw { from { stroke-dashoffset: 1; } to { stroke-dashoffset: 0; } }
@keyframes dl-pop { from { opacity: 0; } to { opacity: 1; } }
@media (prefers-reduced-motion: reduce) {
  .dl-anim .dl-reveal, .dl-anim .dl-pop { animation: none; }
  .dl-anim .dl-reveal { stroke-dasharray: none; }
  .dl-body, .dl-detail, .dl-iron, .dl-halo, .dl-label { transition: none; }
}
</style>
