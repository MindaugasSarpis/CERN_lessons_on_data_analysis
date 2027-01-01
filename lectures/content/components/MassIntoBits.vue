<!--
  MassIntoBits — Lecture 2's main moment: the first mass of the file,
  1880.649, written into a float32 one binary digit a click, and read back.
  The squares, the group names, the byte brackets, the hexadecimal and the
  number line are those of FloatBits.vue, the demo on the slide after it.

    ---
    class: demo
    clicks: 27
    ---
    # The First Mass, 1880.649, Written into a **float32**
    <MassIntoBits src="p02_moment" class="fig-fill mt-sm" />

  Props
    src          the data file (data2027/<src>.json, written by
                 figures/src/data2027/p2_moment.py): one entry of `steps` a click
    instruction  the line at the foot
    start        the step shown at click 0 (default 0); the slide then has
                 `clicks:` 27 − start. Lecture 2 opens on 2: 1024 and 512
                 taken, so the room sees the rule at work (review 3, 31 Dec
                 2026). "reset" goes back to it.

  The lecturer sets the pace: the state is Slidev's click (→, or the buttons,
  which move the click), so the presenter's and the audience's windows agree.
  Top to bottom: the rule of the next click, the row of squares, the two
  steps before (dim), the step of this click (large), and what the next
  click asks ("next: does 512 fit into 856?"), so the room can call the
  digit first.
  What a click sets is in the accent until the next click; the square the
  next click fills has a solid outline.

  The steps (step = click + start):

    step 0        24 empty squares, the binary point after the 11th, the
                  places 1024 … 1 over the whole part
    steps 1–9     the whole part 1880, the largest place first: a place that
                  fits is taken off (1), one that does not is skipped (0);
                  step 9 sets the last three (4, 2, 1) at once
    steps 10–22   after the point, 0.649: doubled; the digit before the point
                  is the next digit. After step 22 the 24 squares are full
    step 23       one more doubling: the 25th digit, in a dashed square
                  outside the 24
    step 24       the rounding: the last digit goes up, the 25th square goes
    step 25       the point moves 10 places left, the leading 1 leaves its
                  square, and the row becomes the 32 bits: sign, power of
                  two (8 bits), digits (23 bits)
    step 26       the four bytes, bracketed, in hexadecimal
    step 27       the 24 digits read back as one whole number, the stored
                  value, and the number line with the two floats beside it

  Motion: only on step 25, when it is reached from step 24 in the slide or
  the presenter view: the point slides under the squares (0.6 s), then the
  leading 1 leaves its square and the row re-forms (0.5 s). None under
  prefers-reduced-motion; in print, export and the overview every click
  shows its state at once.

  The component holds no number of its own: every digit and number drawn is
  the file's (the 2 of "× 2" and of "2¹⁰" is the base, not data; 127 is the
  file's stored power less its power).

  Opacity is set by style, never by the attribute: UnoCSS reads the
  attribute opacity="1" as its utility (0.01).

  Numbers checked (data2027/p02_moment.json; the script compares them with
  struct.pack('>f', 1880.649)):
    whole part    1880 − 1024 = 856 → 1 · 856 − 512 = 344 → 1 ·
                  344 − 256 = 88 → 1 · 88 < 128 → 0 · 88 − 64 = 24 → 1 ·
                  24 < 32 → 0 · 24 − 16 = 8 → 1 · 8 − 8 = 0 → 1 · 4, 2, 1 → 0 0 0
                  = 11101011000
    after point   0.649 → 1.298 (1) · 0.596 (0) · 1.192 (1) · 0.384 (0) ·
                  0.768 (0) · 1.536 (1) · 1.072 (1) · 0.144 (0) · 0.288 (0) ·
                  0.576 (0) · 1.152 (1) · 0.304 (0) · 0.608 (0) = 1010011000100
    25th digit    0.608 × 2 = 1.216 → 1, 0.216 left: round up, …100 → …101
    24 digits     111010110001010011000101
    packed        sign 0 · power 10 + 127 = 137 = 10001001 ·
                  digits 11010110001010011000101
    bytes         44 EB 14 C5
    back          15 406 277 ÷ 8192 = 1880.6490478515625, 0.0000478515625
                  above 1880.649 · floats beside it 1880.64892578125 and
                  1880.649169921875 (step 0.0001220703125)
-->
<script setup>
import { computed, h, onBeforeUnmount, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { MINUS, THIN, fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  instruction: { type: String, default: 'Press → for the next digit.' },
  // the step the slide opens on (click 0); the slide's `clicks:` is the last step minus it
  start: { type: Number, default: 0 },
})

const data = useData(() => props.src)
const ready = computed(() => Array.isArray(data.value?.steps))
const { $clicks, $nav, $page, $renderContext } = useSlideContext()

// ---- the file's steps, by the click that shows them -------------------------------------------
const M = computed(() => {
  const d = data.value
  const steps = d.steps
  const at = (kind) => steps.findIndex((s) => s.kind === kind) + 1
  const setAt = []                     // the click that sets each kept digit
  const first = []                     // the digit as that click writes it
  steps.forEach((s, k) => {
    if (s.kind === 'take' || s.kind === 'skip' || s.kind === 'double') { setAt.push(k + 1); first.push(s.digit) }
    else if (s.kind === 'zeros') s.digits.forEach((b) => { setAt.push(k + 1); first.push(b) })
  })
  const iDecide = at('decide')
  const iRound = at('round')
  const iPack = at('pack')
  const iBytes = at('bytes')
  const iBack = at('back')
  return {
    steps, setAt, first,
    last: steps.length,
    iWhole: at('double') - 1,          // the whole part is done
    iFull: iDecide - 1,                // the kept squares are full
    iDecide, iRound, iPack, iBytes, iBack,
    decide: steps[iDecide - 1], round: steps[iRound - 1], pack: steps[iPack - 1], bytes: steps[iBytes - 1], back: steps[iBack - 1],
  }
})
const step = computed(() => (ready.value ? Math.max(0, Math.min(M.value.last, ($clicks?.value ?? 0) + props.start)) : 0))

// ---- motion: the point slides (t1), then the leading 1 leaves its square and the row re-forms (t2)
const t1 = ref(0)
const t2 = ref(0)
let raf = 0
const live = () => {
  const ctx = $renderContext?.value
  const reduced = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  return (ctx === 'slide' || ctx === 'presenter') && !reduced
}
function stop() { if (raf) cancelAnimationFrame(raf); raf = 0 }
const SLIDE_MS = 600
const PAUSE_MS = 80
const FORM_MS = 500
function run() {
  const t0 = performance.now()
  t1.value = 0
  t2.value = 0
  const tick = (t) => {
    const el = t - t0
    t1.value = Math.min(1, el / SLIDE_MS)
    t2.value = Math.max(0, Math.min(1, (el - SLIDE_MS - PAUSE_MS) / FORM_MS))
    raf = t2.value < 1 ? requestAnimationFrame(tick) : 0
  }
  raf = requestAnimationFrame(tick)
}
watch([step, ready], ([s, ok], [old]) => {
  if (!ok) return
  stop()
  const packed = s >= M.value.iPack
  if (packed && s === M.value.iPack && old === s - 1 && live()) return run()
  t1.value = t2.value = packed ? 1 : 0
}, { immediate: true })
onBeforeUnmount(stop)
const inOut = (u) => (u < 0.5 ? 4 * u ** 3 : 1 - (-2 * u + 2) ** 3 / 2)
const out = (u) => 1 - (1 - u) ** 3
const lerp = (a, b, u) => a + (b - a) * u
const clamp01 = (v) => Math.max(0, Math.min(1, v))

// ---- where everything stands ------------------------------------------------------------------
const box = usePlotBox()
const MONO = 0.612                     // the width of a character of Space Mono, in em
// in px of the plot: the names of FloatBits (figure-look.css), the place values,
// the caption, the steps before, the step of this click
const FS = { name: 13.75, place: 15.625, text: 17, hist: 18, big: 30 }
const G = computed(() => {
  const d = data.value
  const m = M.value
  const N = d.digits
  const nBits = m.pack.bits.length
  const nHead = m.pack.sign.length + m.pack.power_bits.length          // squares before the digits
  const W = box.w
  const H = box.h
  const pad = 1.5
  const gapPt = 10                     // the binary point, between two squares
  const gapExtra = 5                   // before the digit that is not kept
  const gapSign = W < 660 ? 26 : 16    // FloatBits: between the sign and the power (wider in a narrow plot, for the names)
  const gapLead = 30                   // FloatBits: between the power and the digits, the leading "1."
  const cwA = Math.max(8, Math.min(32, (W - 2 * pad - gapPt - gapExtra) / (N + 1)))
  const cwB = Math.max(6, Math.min(cwA, (W - 2 * pad - gapSign - gapLead) / nBits))
  const ch = Math.min(34, cwA * 1.75)
  // top to bottom: the rule, the names, the squares (with the bytes under them); then the lines
  const yb = 74
  const under = yb + ch + 34           // under the brackets and the hexadecimal
  const block = 115                    // two lines, the step, what comes next
  const base = under + Math.max(12, (H - under - block) * 0.42)
  const yBack = under + 38             // the last click: the step, the result, the number line
  const yResult = yBack + 30
  const xB = (j) => pad + j * cwB + (j >= m.pack.sign.length ? gapSign : 0) + (j >= nHead ? gapLead : 0)
  return {
    N, nBits, nHead, W, H, pad, gapPt, gapExtra, cwA, cwB, ch, xB,
    yRule: 20, yHi: yb - 27, yNames: yb - 9, yb,
    yBytes: yb + ch + 6,
    yH1: base + 14, yH2: base + 39, yBig: base + 81, yNext: base + 110,
    yBack, yResult,
    yLine: Math.max(yResult + 50, Math.min(H - 30, yResult + 50 + (H - 30 - yResult - 50) * 0.6)),
    x0: pad, x1: pad + nBits * cwB + gapSign + gapLead,
    left: pad + 1,
  }
})

// the squares of the kept digits, on their way from the row of 24 to the row of 32
const row = computed(() => {
  const g = G.value
  const m = M.value
  const d = data.value
  const s = step.value
  const e1 = inOut(t1.value)
  const e2 = out(t2.value)
  const p = d.n_whole - m.pack.power * e1                       // squares left of the point
  const xA = (i) => g.pad + i * g.cwA + g.gapPt * clamp01(i - p + 1)
  const fs = lerp(19, FS.place, e2)
  const inset = lerp(0.75, 1, e2)
  const rounded = s >= m.iRound
  const cells = []
  for (let i = 0; i < g.N; i++) {
    const set = s >= m.setAt[i]
    const bit = !set ? null : rounded ? Number(m.round.rounded[i]) : m.first[i]
    const fresh = s === m.setAt[i] || (s === m.iRound && m.round.changed.includes(i))
    const lead = i === 0
    const xb = lead ? g.xB(g.nHead) - 4 - 2 * MONO * FS.place : g.xB(i - 1 + g.nHead)
    const w = lerp(g.cwA, lead ? MONO * FS.place : g.cwB, e2)
    const x = lerp(xA(i), xb, e2)
    cells.push({ i, bit, fresh, lead, next: s + 1 === m.setAt[i], x, w, mid: x + w / 2 })
  }
  const packed = t2.value > 0
  const head = packed
    ? (m.pack.sign + m.pack.power_bits).split('').map((c, j) => ({ j, bit: Number(c), x: g.xB(j), fresh: s === m.iPack }))
    : []
  const extra = s === m.iDecide ? { x: xA(g.N - 1) + g.cwA + g.gapExtra, bit: m.decide.digit } : null
  const dotA = g.pad + p * g.cwA + g.gapPt / 2
  const dotB = g.xB(g.nHead) - 4 - 0.5 * MONO * FS.place
  const yMid = g.yb + g.ch / 2
  const dot = {
    x: lerp(dotA, dotB, e2),
    y: yMid + 0.3 * fs + (g.ch / 2 - 0.3 * fs + 7) * Math.sin(Math.PI * t1.value),     // under the squares while it moves
    r: lerp(3, 1.7, e2),
    moving: t1.value > 0 && t2.value < 1,
  }
  const span = (a, b) => (xA(a) + xA(b) + g.cwA) / 2
  return {
    cells, head, extra, dot, fs, inset, e2, packed, yMid,
    leadOut: e2,                                                 // the leading 1 leaves its square
    aNames: clamp01(1 - t2.value / 0.35),                        // the names of the row of 24 go first,
    bNames: clamp01((t2.value - 0.5) / 0.5),                     // sign and power come once the digits have moved
    wholeMid: span(0, d.n_whole - 1), afterMid: span(d.n_whole, g.N - 1),
  }
})

// the names over the squares: the places of two, then the two parts, then the three groups
const names = computed(() => {
  const g = G.value
  const m = M.value
  const d = data.value
  const s = step.value
  const r = row.value
  const outA = []
  if (r.aNames > 0) {
    if (s <= m.iWhole) {
      d.places_whole.forEach((v, i) => {
        const next = m.steps[s]?.place === v || m.steps[s]?.places?.includes(v)
        outA.push({ id: `p${i}`, text: fmt(v), x: i === 0 ? g.pad : r.cells[i].mid, anchor: i === 0 ? 'start' : 'middle', y: i % 2 ? g.yNames : g.yHi, cls: next ? 'mib-place mib-place-next' : 'mib-place' })
      })
      outA.push({ id: 'after', text: 'after the point', x: r.afterMid, anchor: 'middle', y: g.yNames, cls: '' })
    } else {
      outA.push({ id: 'whole', text: `whole part: ${fmt(d.whole)}`, x: r.wholeMid, anchor: 'middle', y: g.yNames, cls: '' })
      outA.push({ id: 'after', text: `after the point: ${d.after_point}`, x: r.afterMid, anchor: 'middle', y: g.yNames, cls: '' })
    }
  }
  const mid = (a, b) => (g.xB(a) + g.xB(b) + g.cwB) / 2
  const nS = m.pack.sign.length
  const nP = m.pack.power_bits.length
  const outB = r.bNames > 0
    ? [
        { id: 'sign', text: 'sign', x: g.xB(0), anchor: 'start', y: g.yNames },
        // FloatBits: over eight narrow squares the name starts with them, clear of "sign"
        g.cwB * nP < 150
          ? { id: 'power', text: `power of two, ${nP} bits`, x: g.xB(nS), anchor: 'start', y: g.yNames }
          : { id: 'power', text: `power of two, ${nP} bits`, x: mid(nS, g.nHead - 1), anchor: 'middle', y: g.yNames },
        { id: 'digits', text: `digits, ${m.pack.fraction_bits.length} bits`, x: mid(g.nHead, g.nBits - 1), anchor: 'middle', y: g.yNames },
      ]
    : []
  return { a: outA, b: outB }
})

const byteGroups = computed(() => {
  const g = G.value
  const m = M.value
  if (step.value < m.iBytes) return []
  return m.bytes.hex.map((hex, b) => {
    const n = m.bytes.bytes[b].length
    const x0 = g.xB(n * b) + 2
    const x1 = g.xB(n * b + n - 1) + g.cwB - 2
    return { b, x0, x1, mid: (x0 + x1) / 2, hex }
  })
})

// the number line: the stored float, the two beside it at their true distances, the number typed
const line = computed(() => {
  const g = G.value
  const m = M.value
  if (step.value < m.iBack) return null
  const b = m.back
  const mid = (g.x0 + g.x1) / 2
  const wide = (g.x1 - g.x0) * 0.34
  return {
    y: g.yLine,
    ticks: [
      { id: 'below', x: mid - wide, text: b.below },
      { id: 'here', x: mid, text: `stored ${b.stored}`, here: true },
      { id: 'above', x: mid + wide, text: b.above },
    ],
    typed: mid - (Number(b.difference) / Number(b.step)) * wide,
    typedText: `typed ${b.typed}`,
  }
})

// ---- the lines of arithmetic: pieces { t, c: classes of 'acc' 'dim' 'lab' 'mono', sup } --------
const ARROW = ' → '
const ord = (n) => {
  const v = n % 100
  return `${n}${v > 10 && v < 14 ? 'th' : (['th', 'st', 'nd', 'rd'][n % 10] ?? 'th')}`
}
// the arithmetic of click k; `now`: what it sets in the accent
function stepSegs(k, now) {
  const s = M.value.steps[k - 1]
  const dig = (t, c = '') => ({ t: String(t), c: `${now ? 'acc' : ''} ${c}`.trim() })
  if (s.kind === 'take') return [{ t: `${fmt(s.rest_before)} ${MINUS} ${fmt(s.place)} = ${fmt(s.rest)}${ARROW}` }, dig(s.digit)]
  if (s.kind === 'skip') return [{ t: `${fmt(s.rest_before)} < ${fmt(s.place)}${ARROW}` }, dig(s.digit)]
  if (s.kind === 'zeros') return [{ t: `nothing left: ${s.places.map((p) => fmt(p)).join(', ')}${ARROW}` }, dig(s.digits.join(' '))]
  if (s.kind === 'double' || s.kind === 'decide') return [{ t: `${s.before} × 2 = ${s.doubled}${ARROW}` }, dig(s.digit), { t: s.digit ? `, keep ${s.keep}` : '' }]
  if (s.kind === 'round') {
    const n = Math.max(3, s.cut.length - Math.min(...s.changed, s.cut.length - 1))
    return [{ t: `…${s.cut.slice(-n)}`, c: 'mono' }, { t: ARROW }, dig(`…${s.rounded.slice(-n)}`, 'mono')]
  }
  return []
}
// the width of a line at size 1, a little over what the sans draws (its digits are 0.6 em wide)
function widthOf(segs) {
  let w = 0
  for (const s of segs) {
    const t = String(s?.t ?? '')
    const c = s?.c ?? ''
    const k = c.includes('lab') ? 0.56 : 1
    for (const ch of t) w += k * (c.includes('mono') ? MONO : ch === ' ' ? 0.28 : ch === THIN ? 0.16 : '.,:;'.includes(ch) ? 0.3 : 0.64)
  }
  return w
}

const view = computed(() => {
  const m = M.value
  const d = data.value
  const s = step.value
  const N = d.digits
  const nx = m.steps[s]                                   // what the next click does
  const v = { rule: [], notes: [], hist: [], big: [], next: [], last: [] }

  // the rule of the next click (from the rounding on: what this click does)
  if (s < m.iWhole) v.rule = [{ t: `${fmt(d.whole)}, the largest place first: if it fits, take it off, 1; if not, 0` }]
  else if (s < m.iFull) v.rule = [{ t: `${d.after_point}: double it; the digit before the point is the next digit` }]
  else if (s === m.iFull) v.rule = [{ t: `the ${N} squares are full; one more doubling gives the ${ord(N + 1)} digit` }]
  else if (s === m.iDecide) v.rule = [{ t: `${ord(N + 1)} digit 0: the ${N} digits stay; 1 with more left: the last digit goes up` }]
  else if (s === m.iRound) v.rule = [{ t: `${ord(N + 1)} digit ${m.decide.digit} and ${m.round.rest_after_25th} left: ${m.round.direction === 'up' ? 'more than half a place, round up' : 'not more than half a place, round down'}` }]
  else if (s === m.iPack) v.rule = [{ t: `the point moves ${m.pack.power} places left: × 2` }, { t: String(m.pack.power), sup: true }]
  else if (s === m.iBytes) v.rule = [{ t: `${m.pack.bits.length} bits = ${m.bytes.hex.length} bytes` }]
  else if (s === m.iBack) v.rule = [{ t: `the ${N} digits as one whole number; ${d.n_after} places after the point: ÷ ${fmt(m.back.per)}` }]

  if (s >= 1 && s <= m.iRound) for (const k of [s - 2, s - 1]) if (k >= 1) v.hist.push(stepSegs(k, false))

  if (s === 0) v.big = [{ t: `${d.typed} = ${fmt(d.whole)} + ${d.after_point}` }]
  else if (s <= m.iRound) v.big = stepSegs(s, true)
  else if (s === m.iPack) {
    const p = m.pack
    v.notes = [
      [{ t: `the leading ${p.lead} is always ${p.lead}: not stored` }],
      [{ t: `sign ${p.sign}: the number is ${p.sign === '0' ? 'positive' : 'negative'}` }],
    ]
    v.big = [{ t: 'power ', c: 'lab' }, { t: `${p.power} + ${p.stored_power - p.power} = ${p.stored_power} = ` }, { t: p.power_bits, c: 'acc mono' }]
  } else if (s === m.iBytes) {
    v.notes = [[{ t: `as text, ${d.typed} takes ${d.typed.length} bytes` }]]
    v.big = [{ t: m.bytes.hex.join(' '), c: 'acc mono' }]
  } else if (s === m.iBack) {
    const b = m.back
    v.big = [{ t: `${fmt(b.whole_number)} ÷ ${fmt(b.per)} = ${b.stored}` }]
    v.last = [{ t: `typed ${b.typed}: the stored number is ${b.difference} ${Number(b.stored) >= Number(b.typed) ? 'above' : 'below'}` }]
  }

  const q = (t) => [{ t: 'next: ', c: 'dim' }, { t }]
  if (nx?.kind === 'take' || nx?.kind === 'skip') v.next = q(`does ${fmt(nx.place)} fit into ${fmt(nx.rest_before)}?`)
  else if (nx?.kind === 'zeros') v.next = q(`does ${fmt(nx.places[0])} fit into ${fmt(nx.rest)}?`)
  else if (nx?.kind === 'double' || nx?.kind === 'decide') v.next = q(`${nx.before} × 2 = ?`)
  else if (nx?.kind === 'round') v.next = q('round up or down?')
  else if (nx?.kind === 'pack') v.next = q(`sign, power of two and digits in ${nx.bits.length} bits`)
  else if (nx?.kind === 'bytes') v.next = q(`the ${m.pack.bits.length} bits as ${nx.hex.length} bytes`)
  else if (nx?.kind === 'back') v.next = q(`read it back: above or below ${nx.typed}?`)
  return v
})

// one size for the step line of every click; a line too long for the plot is drawn smaller
const bigSize = computed(() => Math.min(FS.big, (G.value.W - 2 * G.value.left) / widthOf(view.value.big)))
// the lines under the squares: the last click has the step and its result, and the number line under them
const slots = computed(() => {
  const g = G.value
  const back = step.value === M.value.iBack
  return back
    ? { notes: [], big: g.yBack, next: g.yResult }
    : { notes: [g.yH1, g.yH2].slice(2 - view.value.notes.length), hist: [g.yH1, g.yH2].slice(2 - view.value.hist.length), big: g.yBig, next: g.yNext }
})

function MibLine(p) {
  const kids = []
  let back = 0
  for (const s of p.segs) {
    if (s?.t == null || s.t === '') continue
    const a = {}
    if (s.c) a.class = s.c.split(' ').map((c) => `mib-${c}`).join(' ')
    if (s.sup) {
      const shift = -0.42 * p.size
      a['font-size'] = 0.72 * p.size
      a.dy = shift + back
      back = -shift
    } else if (back) {
      a.dy = back
      back = 0
    }
    kids.push(h('tspan', a, s.t))
  }
  if (back) kids.push(h('tspan', { dy: back }, '\u200b'))
  return kids
}
MibLine.props = ['segs', 'size']

// ---- the side column ---------------------------------------------------------------------------
const go = (k) => $nav?.value?.go($page.value, Math.max(0, Math.min(M.value.last, k) - props.start))
const buttons = computed(() => {
  const m = M.value
  const s = step.value
  return [
    { id: 'next', label: s < m.iDecide ? 'next digit' : 'next step', disabled: s >= m.last },
    { id: 'full', label: `to ${data.value.digits} digits` },
    { id: 'bytes', label: 'to the bytes' },
  ]
})
const active = computed(() => (step.value === M.value.iFull ? 'full' : step.value === M.value.iBytes ? 'bytes' : null))
function press(id) {
  if (id === 'next') go(step.value + 1)
  else if (id === 'full') go(M.value.iFull)
  else if (id === 'bytes') go(M.value.iBytes)
}
const rows = computed(() => {
  const m = M.value
  const s = step.value
  const n = m.setAt.filter((k) => k <= s).length
  const list = [{ label: 'digits set', value: `${n} of ${data.value.digits}` }]
  if (s >= m.iBytes) list.push({ label: 'bytes', value: m.bytes.hex.join(' ') })
  return list
})
const label = computed(() => {
  if (!ready.value) return ''
  const m = M.value
  const s = step.value
  const digits = row.value.cells.map((c) => (c.bit == null ? '' : c.bit)).join('')
  if (s >= m.iBytes) return `${data.value.typed} as a float32: bytes ${m.bytes.hex.join(' ')}`
  if (s >= m.iPack) return `${data.value.typed} as the ${m.pack.bits.length} bits of a float32: ${m.pack.bits}`
  return `${data.value.typed} in binary, ${digits.length} of ${data.value.digits} digits: ${digits}`
})
</script>

<template>
  <DemoFrame class="mib" :ready="ready" side="7.25rem" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <!-- the rule of the next click -->
        <text v-if="view.rule.length" class="mib-line mib-rule" :x="G.left" :y="G.yRule"><MibLine :segs="view.rule" :size="FS.text" /></text>

        <!-- the names over the squares -->
        <g v-if="names.a.length" :style="{ opacity: row.aNames }">
          <text v-for="n in names.a" :key="n.id" class="mib-name" :class="n.cls" :x="n.x" :y="n.y" :text-anchor="n.anchor">{{ n.text }}</text>
        </g>
        <g v-if="names.b.length" :style="{ opacity: row.bNames }">
          <text v-for="n in names.b" :key="n.id" class="mib-name" :x="n.x" :y="n.y" :text-anchor="n.anchor">{{ n.text }}</text>
        </g>

        <!-- sign and power of two: they come once the digits have moved -->
        <g v-for="b in row.head" :key="`s${b.j}`" class="mib-bit" :class="{ on: b.bit === 1, fresh: b.fresh }" :style="{ opacity: row.bNames }">
          <rect class="mib-box" :x="b.x + 1" :y="G.yb" :width="G.cwB - 2" :height="G.ch" rx="3" />
          <text class="mib-digit" :x="b.x + G.cwB / 2" :y="row.yMid" :font-size="FS.place" text-anchor="middle" dominant-baseline="central">{{ b.bit }}</text>
        </g>

        <!-- the digits kept -->
        <g v-for="c in row.cells" :key="c.i" class="mib-bit" :class="{ on: c.bit === 1, fresh: c.fresh, none: c.bit == null, next: c.next }">
          <template v-if="c.lead && row.packed">
            <!-- the leading digit is not stored: it stands outside the squares -->
            <g v-if="row.leadOut < 1" :style="{ opacity: 1 - row.leadOut }">
              <rect class="mib-box" :x="c.x + row.inset" :y="G.yb" :width="Math.max(1, c.w - 2 * row.inset)" :height="G.ch" rx="3" />
              <text class="mib-digit" :x="c.mid" :y="row.yMid" :font-size="row.fs" text-anchor="middle" dominant-baseline="central">{{ c.bit }}</text>
            </g>
            <text class="mib-lead" :class="{ fresh: step === M.iPack }" :style="{ opacity: row.leadOut }" :x="c.mid" :y="row.yMid" :font-size="row.fs" text-anchor="middle" dominant-baseline="central">{{ c.bit }}</text>
          </template>
          <template v-else>
            <rect class="mib-box" :x="c.x + row.inset" :y="G.yb" :width="c.w - 2 * row.inset" :height="G.ch" rx="3" />
            <text v-if="c.bit != null" class="mib-digit" :x="c.mid" :y="row.yMid" :font-size="row.fs" text-anchor="middle" dominant-baseline="central">{{ c.bit }}</text>
          </template>
        </g>
        <circle class="mib-point" :class="{ moving: row.dot.moving, quiet: row.e2 === 1 }" :cx="row.dot.x" :cy="row.dot.y" :r="row.dot.r" />

        <!-- one digit more than is kept -->
        <g v-if="row.extra" class="mib-bit mib-extra fresh" :class="{ on: row.extra.bit === 1 }">
          <rect class="mib-box" :x="row.extra.x + row.inset" :y="G.yb" :width="G.cwA - 2 * row.inset" :height="G.ch" rx="3" />
          <text class="mib-digit" :x="row.extra.x + G.cwA / 2" :y="row.yMid" :font-size="row.fs" text-anchor="middle" dominant-baseline="central">{{ row.extra.bit }}</text>
          <text class="mib-name" :x="row.extra.x + G.cwA - 1" :y="G.yb + G.ch + 19" text-anchor="end">the {{ ord(G.N + 1) }} digit, not kept</text>
        </g>

        <!-- the four bytes -->
        <g v-for="b in byteGroups" :key="`y${b.b}`">
          <path class="mib-bracket" :d="`M${b.x0} ${G.yBytes}v5H${b.x1}v-5`" />
          <text class="mib-hex" :class="{ fresh: step === M.iBytes }" :x="b.mid" :y="G.yBytes + 24" text-anchor="middle">{{ b.hex }}</text>
        </g>

        <!-- the steps before, the step of this click, what the next click asks -->
        <text v-for="(n, i) in view.notes" :key="`n${i}`" class="mib-line mib-rule" :x="G.left" :y="slots.notes[i]"><MibLine :segs="n" :size="FS.text" /></text>
        <text v-for="(n, i) in view.hist" :key="`h${i}`" class="mib-line mib-hist" :x="G.left" :y="slots.hist[i]"><MibLine :segs="n" :size="FS.hist" /></text>
        <text class="mib-line mib-big" :x="G.left" :y="slots.big" :font-size="bigSize"><MibLine :segs="view.big" :size="bigSize" /></text>
        <text v-if="view.next.length" class="mib-line mib-next" :x="G.left" :y="slots.next"><MibLine :segs="view.next" :size="FS.text" /></text>
        <text v-if="view.last.length" class="mib-line mib-next" :x="G.left" :y="slots.next"><MibLine :segs="view.last" :size="FS.text" /></text>

        <!-- back: the stored float between the two beside it -->
        <g v-if="line">
          <line class="mib-axis" :x1="G.x0" :x2="G.x1" :y1="line.y" :y2="line.y" />
          <g v-for="t in line.ticks" :key="t.id" :class="{ 'mib-here': t.here }">
            <line class="mib-tick" :x1="t.x" :x2="t.x" :y1="line.y - 6" :y2="line.y + 6" />
            <text class="mib-tick-text" :x="t.x" :y="line.y + 22" text-anchor="middle">{{ t.text }}</text>
          </g>
          <path class="mib-typed" :d="`M${line.typed} ${line.y - 2}l-5 -10h10z`" />
          <text class="mib-typed-text" :x="line.typed" :y="line.y - 17" text-anchor="middle">{{ line.typedText }}</text>
        </g>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="buttons" :active="active" reset @press="press" @reset="go(props.start)" />
    </template>

    <template #readout>
      <DemoReadout>
        <div v-for="r in rows" :key="r.label" class="mib-cell">
          <div class="demo-row-label">{{ r.label }}</div>
          <div class="mib-cell-value">{{ r.value }}</div>
        </div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with mib-.
   The squares, names, brackets, hexadecimal and number line are FloatBits.vue's. */
.mib svg text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; }
.mib-line { white-space: pre; }
.mib-rule { fill: var(--fg-2); font-size: 17px; }
.mib-hist { fill: var(--dim); font-size: 18px; }
.mib-big { fill: var(--fg); font-weight: 500; }
.mib-next { fill: var(--fg); font-size: 17px; }
.mib-acc { fill: var(--demo-c1); }
.mib-dim { fill: var(--dim); }
.mib-lab { fill: var(--dim); font-size: 0.56em; font-weight: 400; }
.mib-mono { font-family: var(--font-mono); }

.mib-name { fill: var(--dim); font-size: var(--fig-tick-label); }
.mib-place { font-size: var(--fig-axis-label); }
.mib-place-next { fill: var(--fg); font-weight: 600; }
.mib-box { fill: var(--bg); stroke: var(--dim); stroke-width: 1.2; }
.mib-digit { fill: var(--dim); font-family: var(--font-mono) !important; }
.mib-bit.on .mib-box { fill: var(--fg); stroke: var(--fg); }
.mib-bit.on .mib-digit { fill: var(--bg); font-weight: 700; }
.mib-bit.none .mib-box { stroke-dasharray: 3 3; }
.mib-bit.next .mib-box { stroke: var(--fg); stroke-dasharray: none; }
.mib-bit.fresh .mib-box { stroke: var(--demo-c1); stroke-width: 2.2; }
.mib-bit.fresh.on .mib-box { fill: var(--demo-c1); }
.mib-bit.fresh:not(.on) .mib-digit { fill: var(--demo-c1); }
.mib-extra .mib-box { fill: var(--bg) !important; stroke-width: 1.6 !important; stroke-dasharray: 4 3; }
.mib-extra .mib-digit { fill: var(--demo-c1) !important; }
.mib-lead { fill: var(--dim); font-family: var(--font-mono) !important; }
.mib-lead.fresh { fill: var(--demo-c1); }
.mib-point { fill: var(--fg); }
.mib-point.moving { fill: var(--demo-c1); }
.mib-point.quiet { fill: var(--dim); }
.mib-bracket { fill: none; stroke: var(--dim); stroke-width: 1; }
.mib-hex { fill: var(--fg); font-size: var(--fig-axis-label); font-family: var(--font-mono) !important; }
.mib-hex.fresh { fill: var(--demo-c1); }
.mib-axis, .mib-tick { stroke: var(--dim); stroke-width: 1.4; }
.mib-tick-text { fill: var(--dim); font-size: var(--fig-tick-label); }
.mib-here .mib-tick { stroke: var(--fg); stroke-width: 2.4; }
.mib-here .mib-tick-text { fill: var(--fg); }
.mib-typed { fill: var(--c1); }
.mib-typed-text { fill: var(--c1); font-size: var(--fig-tick-label); }

.mib-cell { display: flex; flex-direction: column; min-width: 0; }
.mib-cell-value { color: var(--fg); white-space: nowrap; }
</style>
