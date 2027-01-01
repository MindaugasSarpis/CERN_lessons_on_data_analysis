<!--
  MemoryScale (2027) — the levels of memory and storage as bars on a
  logarithmic axis: the time of one access, the same times with one register
  access stretched to one second, or how much each level holds.

    <MemoryScale src="p02_memory" view="time" class="fig-fill mt-sm" />

  Props
    src      the data file (data2027/<src>.json, written by
             figures/src/data2027/p2_02_inside_a_computer.py): levels
             ({ name, seconds, bytes, size_text, about }), the fastest first,
             and apart, a row that is not a level (another computer: a link)
    view     the view shown first: "time", "human" or "size"
    extras   show the level after the first four and the row apart from the start
    tape     show the last level from the start
    syncId   a suffix for a second copy on one slide

  The first four levels are always shown. "+ hard disk, another computer"
  adds the fifth level and, under a rule, the row apart; "+ tape" adds the
  last level. Each press lengthens the axis, and the bars glide (0.65 s).
  "In human time" multiplies every time by 1 s ÷ the first level's time, which
  on a logarithmic axis moves nothing: the bars stay and the axis is
  relabelled, with marks at 1 s, 1 min, 1 hour, 1 day, 1 year, 100 years and
  10 000 years (not ten times apart, as the marks of the other two views are);
  where two names would touch, the last mark on the axis keeps its name. A
  value marked `about` in the file is printed with "about".

  The readout's fastest and slowest are levels: the row apart is a link, not a
  level, and the readout says so in a line of its own while that row is shown
  ("another computer" 46 ms is a longer bar than "hard disk" 10 ms). When the
  file gives the row apart a least time (at_least_seconds, at_least_how), a
  second line prints it: "at least 16 ms: light in 3290 km of glass".

  Numbers checked (data2027/p02_memory.json; p2.json human_*):
    time     Registers 0.3 ns · Cache 3 ns · RAM 100 ns · SSD 100 µs ·
             Hard disk 10 ms · Tape about 2 min · another computer about 46 ms
             (`ping cern.ch` from Vilnius, 2026: the file's `source`)
    human    × 3.33 billion: 1 second · 10 seconds · 5.6 minutes (333 s) ·
             3.9 days · 1.1 years (1.06) · about 13 000 years (12 675) ·
             another computer about 4.9 years (4.86), at least 1.7 years (1.74);
             a year of 365.25 days
    size     500 B · 30 MB · 16 GB · 1 TB · 10 TB · 1 EB (CERN archive);
             another computer: holds nothing
    slowest ÷ fastest, time: 330 000 (SSD) · 33 million (hard disk) ·
             400 billion (tape)
-->
<script setup>
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox, TICK } from 'slidev-addon-course/demo/useAxis.js'
import { fmt, pow10 } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  view: { type: String, default: 'time' },
  extras: { type: Boolean, default: false },
  tape: { type: Boolean, default: false },
  syncId: { type: String, default: '' },
})

const VIEWS = ['time', 'human', 'size']
const N_MAIN = 4                                       // the levels always shown
const YEAR = 365.25 * 86400
const lg = Math.log10
const lerp = (a, b, u) => a + (b - a) * u

const data = useData(() => props.src)
const ready = computed(() => (data.value?.levels?.length ?? 0) > 0)
const state = useDemoSync(`MemoryScale${props.syncId}`, { view: VIEWS.includes(props.view) ? props.view : 'time', extras: !!props.extras, tape: !!props.tape })

// The rows: the levels, then the row apart. `when`: what shows it.
const levels = computed(() => {
  const d = data.value
  if (!d) return []
  const list = d.levels.map((l, i) => ({ ...l, when: i < N_MAIN ? 'always' : i === d.levels.length - 1 && d.levels.length > N_MAIN + 1 ? 'tape' : 'extras' }))
  if (d.apart) list.push({ ...d.apart, apart: true, when: 'extras' })
  return list
})
const K = computed(() => 1 / (levels.value[0]?.seconds || 1))     // one access of the first level → 1 s

// ---- how a time and a ratio are written ----
const two = (v) => Number(v.toPrecision(2))
function timeText(s) {
  const [unit, k] = s >= 60 ? ['min', 1 / 60] : s >= 1 ? ['s', 1] : s >= 1e-3 ? ['ms', 1e3] : s >= 1e-6 ? ['µs', 1e6] : ['ns', 1e9]
  return `${fmt(two(s * k))} ${unit}`
}
function humanText(s) {
  const units = [['year', YEAR], ['day', 86400], ['hour', 3600], ['minute', 60], ['second', 1]]
  const [u, d] = units.find(([, d]) => s >= d * 0.9995) ?? units[units.length - 1]
  const v = two(s / d)
  return `${fmt(v)} ${u}${v === 1 ? '' : 's'}`
}
function ratioText(r) {
  if (r >= 1e15) { const k = Math.floor(lg(r) + 1e-9); return `${fmt(two(r / 10 ** k))} × ${pow10(k)}` }
  if (r >= 1e9) return `${fmt(two(r / 1e9))} billion`
  if (r >= 1e6) return `${fmt(two(r / 1e6))} million`
  return fmt(two(r))
}
const about = (l, text) => (l.about ? `about ${text}` : text)
function valueText(l, view) {
  if (view === 'size') return l.bytes ? l.size_text : l.size_text ?? 'holds nothing'
  return about(l, view === 'human' ? humanText(l.seconds * K.value) : timeText(l.seconds))
}

// ---- animated amounts: e (the extra rows), p (the tape), s (size), h (human) ----
const target = () => ({ e: state.extras ? 1 : 0, p: state.tape ? 1 : 0, s: state.view === 'size' ? 1 : 0, h: state.view === 'human' ? 1 : 0 })
const A = ref(target())
const still = typeof window === 'undefined' || window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
let raf = 0
function glide() {
  const to = target()
  if (raf) cancelAnimationFrame(raf)
  raf = 0
  if (still || typeof requestAnimationFrame === 'undefined') { A.value = to; return }
  const from = { ...A.value }
  const t0 = performance.now()
  const ease = (x) => (x < 0.5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2)
  const tick = (now) => {
    const u = Math.min(1, (now - t0) / 650)
    const q = ease(u)
    A.value = { e: lerp(from.e, to.e, q), p: lerp(from.p, to.p, q), s: lerp(from.s, to.s, q), h: lerp(from.h, to.h, q) }
    raf = u < 1 ? requestAnimationFrame(tick) : 0
  }
  raf = requestAnimationFrame(tick)
}
watch(() => [state.view, state.extras, state.tape], glide)
onBeforeUnmount(() => { if (raf) cancelAnimationFrame(raf) })
const shownAmount = (l) => (l.when === 'always' ? 1 : l.when === 'tape' ? A.value.p : A.value.e)
const isShown = (l) => l.when === 'always' || (l.when === 'tape' ? state.tape : state.extras)

// ---- the axes: log10 of the ends, for the rows shown ----
const box = usePlotBox()
const M = { l: 152, r: 16, t: 10, b: 44 }
const pw = computed(() => Math.max(1, box.w - M.l - M.r))
const ph = computed(() => Math.max(1, box.h - M.t - M.b))
function ends(kind) {
  const key = kind === 'size' ? 'bytes' : 'seconds'
  const top = (when) => Math.max(...levels.value.filter((l) => l[key] && when.includes(l.when)).map((l) => lg(l[key])))
  const lo = Math.floor(Math.min(...levels.value.filter((l) => l[key]).map((l) => lg(l[key]))) + 1e-9)
  // the next power of ten above the longest bar, and one more when the bar ends near it (room for its value)
  const hi = (when) => { const c = Math.ceil(top(when) - 1e-9); return c - top(when) < 0.5 ? c + 1 : c }
  const base = hi(['always'])
  const withE = Math.max(base, hi(['always', 'extras']))
  const withP = Math.max(base, hi(['always', 'tape']))
  const all = Math.max(withE, withP)
  const { e, p } = A.value
  // both toggles on: the larger of the two ends
  return [lo, lerp(lerp(base, withE, e), lerp(withP, all, e), p)]
}
const fracOf = (kind, v) => { const [lo, hi] = ends(kind); return (lg(v) - lo) / (hi - lo) }
const xOf = (f) => M.l + f * pw.value

const CHV = 8.3                                        // the width of a 15.625 px figure character
const rows = computed(() => {
  if (!box.w || !levels.value.length) return []
  const { s } = A.value
  const amounts = levels.value.map(shownAmount)
  const total = amounts.reduce((a, b) => a + b, 0)
  const band = ph.value / total
  const barH = Math.min(30, band * 0.56)
  let before = 0
  return levels.value.map((l, i) => {
    const y = M.t + (before + amounts[i] / 2) * band
    before += amounts[i]
    const ft = fracOf('time', l.seconds)
    const fs = l.bytes ? fracOf('size', l.bytes) : 0
    const f = l.bytes ? lerp(ft, fs, s) : ft * (1 - s)       // a row that holds nothing: no bar in the size view
    const x1 = xOf(Math.max(0, Math.min(1, f)))
    const text = valueText(l, state.view)
    const w = text.length * CHV
    const none = !l.bytes && state.view === 'size'
    const inside = !none && x1 + 7 + w > box.w - M.r - 4 && x1 - M.l > w + 14
    return {
      i, l, y, x1, barH, text, none, inside,
      op: amounts[i],
      top: M.t + (before - amounts[i]) * band,
      tx: none ? M.l + 8 : inside ? x1 - 7 : x1 + 7,
      anchor: inside ? 'end' : 'start',
    }
  })
})
const rule = computed(() => rows.value.find((r) => r.l.apart))

// ---- ticks and labels of the three axes ----
function axis(kind, scale, majors, labels, minors, lastFirst = false) {
  const b = box.h - M.b
  const [lo, hi] = ends(kind)
  const at = (v) => {
    const f = (lg(v / scale) - lo) / (hi - lo)
    return f >= -1e-9 && f <= 1 + 1e-9 ? xOf(f) : null
  }
  let major = ''
  let minor = ''
  for (const v of majors) {
    const x = at(v)
    if (x === null || x - M.l < 3 || box.w - M.r - x < 3) continue
    major += `M${x.toFixed(1)} ${b}v${-TICK.major}M${x.toFixed(1)} ${M.t}v${TICK.major}`
  }
  for (const v of minors) {
    const x = at(v)
    if (x !== null) minor += `M${x.toFixed(1)} ${b}v${-TICK.minor}M${x.toFixed(1)} ${M.t}v${TICK.minor}`
  }
  // The names that fit in the box, from the left; one that would touch a name already placed is left out.
  // lastFirst: the last mark is named before the others (the longest bar ends beside it).
  const fit = []
  for (const [v, text] of labels) {
    const x = at(v)
    if (x === null) continue
    const half = (text.length * 7.3) / 2
    if (x - half >= 2 && x + half <= box.w - 2) fit.push({ x, text, half })
  }
  const order = lastFirst && fit.length ? [fit[fit.length - 1], ...fit.slice(0, -1)] : fit
  const labs = []
  for (const c of order) if (labs.every((q) => Math.abs(q.x - c.x) >= q.half + c.half + 8)) labs.push(c)
  return { major, minor, labs }
}
const decades = (a, b) => Array.from({ length: b - a + 1 }, (_, j) => 10 ** (a + j))
const TIME_LABELS = [
  [1e-10, '0.1 ns'], [1e-9, '1 ns'], [1e-8, '10 ns'], [1e-7, '100 ns'], [1e-6, '1 µs'], [1e-5, '10 µs'], [1e-4, '100 µs'],
  [1e-3, '1 ms'], [1e-2, '10 ms'], [1e-1, '100 ms'], [1, '1 s'], [10, '10 s'], [100, '100 s'], [1000, '1000 s'],
]
// On a long axis only the marks where the unit changes are named (1 ns, 1 µs, 1 ms, 1 s, 1000 s).
const timeLabels = computed(() => (pw.value / (ends('time')[1] - ends('time')[0]) < 60 ? TIME_LABELS.filter((_, i) => i % 3 === 1) : TIME_LABELS))
const HUMAN_TICKS = [
  [1, '1 s'], [60, '1 min'], [3600, '1 hour'], [86400, '1 day'], [YEAR, '1 year'], [100 * YEAR, '100 years'], [10000 * YEAR, `${fmt(10000)} years`],
]
const SIZE_LABELS = [[1e3, '1 kB'], [1e6, '1 MB'], [1e9, '1 GB'], [1e12, '1 TB'], [1e15, '1 PB'], [1e18, '1 EB']]
const axes = computed(() => {
  if (!box.w || !levels.value.length) return []
  const { s, h } = A.value
  // the old labels fade out over the first half of a switch, the new ones in over the second
  const fade = (w) => Math.max(0, Math.min(1, 2 * w - 1))
  const minorsT = []
  for (let d = -10; d < 4; d++) for (let m = 2; m <= 9; m++) minorsT.push(m * 10 ** d)
  return [
    { key: 'time', op: fade((1 - s) * (1 - h)), ...axis('time', 1, decades(-10, 4), timeLabels.value, minorsT) },
    { key: 'human', op: fade((1 - s) * h), ...axis('time', K.value, HUMAN_TICKS.map(([v]) => v), HUMAN_TICKS, [], true) },
    { key: 'size', op: fade(s), ...axis('size', 1, decades(2, 18), SIZE_LABELS, []) },
  ]
})
const xLabel = computed(() => ({
  time: 'the time of one access',
  human: 'one access, if a register access took 1 second',
  size: 'how much it holds',
}[state.view]))

// ---- readout: the two ends of what is shown ----
const readout = computed(() => {
  const key = state.view === 'size' ? 'bytes' : 'seconds'
  const shown = levels.value.filter((l) => isShown(l) && !l.apart && l[key])
  if (!shown.length) return []
  const lo = shown.reduce((a, l) => (l[key] < a[key] ? l : a))
  const hi = shown.reduce((a, l) => (l[key] > a[key] ? l : a))
  const size = state.view === 'size'
  // a value with a remark in brackets ("1 EB (CERN archive)"): the remark goes beside the level's name
  const row = (label, l) => {
    const m = /^(.*?)\s*\((.*)\)$/.exec(valueText(l, state.view))
    return m ? { label, value: m[1], note: `${l.name} (${m[2]})` } : { label, value: valueText(l, state.view), note: l.name }
  }
  const out = [
    row(size ? 'smallest level' : 'fastest level', lo),
    row(size ? 'largest level' : 'slowest level', hi),
    // a short label: the label column is as wide as its longest label, and "about 13 000 years" needs the rest
    { label: 'ratio', value: ratioText(hi[key] / lo[key]), tone: 'accent', note: size ? 'largest ÷ smallest level' : 'slowest ÷ fastest level' },
  ]
  if (state.view === 'human') out.push({ wide: `every time × ${ratioText(K.value)}`, tone: 'dim' })
  return out
})

// The row apart is left out of the readout's ends: while its bar is drawn, a line under the readout says what it is.
const linkLine = computed(() => {
  const link = levels.value.find((l) => l.apart && isShown(l))
  return link && state.view !== 'size' ? `${link.name.replace(/^./, (c) => c.toLowerCase())}: a link, not a level` : ''
})

const leastLine = computed(() => {
  const link = levels.value.find((l) => l.apart && isShown(l))
  if (!link?.at_least_seconds || state.view === 'size') return ''
  const t = link.at_least_seconds
  return `at least ${state.view === 'human' ? humanText(t * K.value) : timeText(t)}${link.at_least_how ? `: ${link.at_least_how}` : ''}`
})

const viewButtons = [{ id: 'time', label: 'time' }, { id: 'human', label: 'in human time' }, { id: 'size', label: 'size' }]
const extraNames = computed(() => levels.value.filter((l) => l.when === 'extras').map((l) => l.name.replace(/^./, (c) => c.toLowerCase())).join(', '))
const tapeName = computed(() => levels.value.find((l) => l.when === 'tape')?.name.toLowerCase() ?? '')
const addButtons = computed(() => [
  ...(extraNames.value ? [{ id: 'extras', label: `+ ${extraNames.value}` }] : []),
  ...(tapeName.value ? [{ id: 'tape', label: `+ ${tapeName.value}` }] : []),
])
const addOn = computed(() => [state.extras ? 'extras' : null, state.tape ? 'tape' : null].filter(Boolean))
function press(id) {
  if (VIEWS.includes(id)) state.view = id
  else state[id] = !state[id]
}
const label = computed(() => `Memory levels, ${state.view === 'size' ? 'size' : 'one access'}: ${rows.value.filter((r) => r.op > 0.5).map((r) => `${r.l.name} ${r.text}`).join(', ')}`)
</script>

<template>
  <DemoFrame class="msc7" :ready="ready" instruction="Pick a view; add the slower levels one press at a time.">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <defs>
          <clipPath :id="`${id}-rows`"><rect x="0" :y="M.t" :width="box.w" :height="ph" /></clipPath>
        </defs>
        <g :clip-path="`url(#${id}-rows)`">
          <line v-if="rule" class="msc7-rule" :style="{ opacity: rule.op }" x1="6" :x2="box.w - M.r" :y1="rule.top" :y2="rule.top" />
          <g v-for="r in rows.filter((q) => q.op > 0.001)" :key="r.i" :style="{ opacity: r.op }" :class="{ 'msc7-apart': r.l.apart }">
            <rect v-if="r.x1 - M.l > 0.5" class="msc7-bar" :x="M.l" :y="r.y - r.barH / 2" :width="r.x1 - M.l" :height="r.barH" />
            <text class="msc7-val ixf-label" :class="{ inside: r.inside, none: r.none }" :x="r.tx" :y="r.y" :text-anchor="r.anchor" dy="0.35em">{{ r.text }}</text>
            <text class="ixf-label msc7-name" :x="M.l - 10" :y="r.l.sub ? r.y - 9 : r.y" text-anchor="end" dy="0.35em">{{ r.l.name }}</text>
            <text v-if="r.l.sub" class="ixf-tl msc7-sub" :x="M.l - 10" :y="r.y + 9" text-anchor="end" dy="0.35em">{{ r.l.sub }}</text>
          </g>
        </g>
        <rect class="ixf-frame" :x="M.l" :y="M.t" :width="pw" :height="ph" />
        <g v-for="a in axes" :key="a.key" :style="{ opacity: a.op }" :aria-hidden="a.op < 0.5">
          <path class="ixf-minor" :d="a.minor" />
          <path class="ixf-ticks" :d="a.major" />
          <text v-for="t in a.labs" :key="t.text" class="ixf-tl" :x="t.x" :y="box.h - M.b + 17" text-anchor="middle">{{ t.text }}</text>
        </g>
        <text class="ixf-label" :x="M.l + pw / 2" :y="box.h - 7" text-anchor="middle">{{ xLabel }}</text>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="viewButtons" :active="state.view" @press="press" />
      <DemoButtons :buttons="addButtons" :active="addOn" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout">
        <div v-if="linkLine" class="demo-row-note msc7-link">{{ linkLine }}</div>
        <div v-if="leastLine" class="demo-row-note">{{ leastLine }}</div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with msc7-. */
.msc7-bar { fill: var(--demo-c1); }
.msc7-apart .msc7-bar { fill: var(--dim); }
.msc7-val { fill: var(--fg); }
.msc7-val.inside { fill: var(--bg); }
.msc7-val.none { fill: var(--dim); }
.msc7-name { fill: var(--fg); }
.msc7-apart .msc7-name { fill: var(--fg-2); }
.msc7-sub { fill: var(--dim); }
.msc7-rule { stroke: var(--dim); stroke-width: 1; stroke-dasharray: 4 4; }
.msc7 .msc7-link { margin-top: 0.4rem; }   /* a line of its own, not the note of the row above */
</style>
