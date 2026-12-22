<!--
  MemoryScale — the memory hierarchy as bars on a logarithmic axis: how long
  one access to each level takes, the same times scaled so that one register
  access lasts one second, or how much each level holds.

    <MemoryScale />                            the four levels of the slide, one access each
    <MemoryScale view="human" extras />        in human time, with a hard disk and the network
    <MemoryScale class="fig-fill mt-sm" />     on a `class: fill` slide: takes the rest of it
    <MemoryScale sync-id="b" />                two on one slide need different ids

  Props: view ('time', 'human' or 'size'), extras (the two extra rows shown
  first), syncId.

  One access, order of magnitude (slide "The Memory Hierarchy";
  docs/research/2026-12-week9-hardware-facts.md: RAM about 100 ns, an SSD
  read about 100 µs): registers 0.3 ns (under 1 ns), cache 3 ns (one row for
  "a few ns": L1 about 1 ns, L3 about 10 ns), RAM 100 ns, SSD 100 µs; extra
  rows: a hard disk 10 ms (the slide's note), a network round trip
  Vilnius–CERN 46 ms. In human time every time is multiplied by
  1 s / 0.3 ns = 3.33 billion: registers 1 second, cache 10 seconds, RAM 5.6
  minutes, SSD 3.9 days, hard disk 1.1 years, network 4.9 years (a year of
  365.25 days). Sizes: registers 500 B (a few hundred bytes), cache 30 MB,
  RAM 16 GB and SSD 1 TB (the laptop of the slide "The Main Parts of a
  Computer"), hard disk 10 TB; the network holds nothing.

  Multiplying every time by one number moves every bar end the same distance
  on a log axis, so "in human time" keeps the bars and relabels the axis;
  "size" moves the bars. Bars and rows glide between the views (0.65 s).
  In presenter mode the audience window follows the presenter's view
  (BroadcastChannel, same browser), as FitLine.vue does. The plot has the
  look of the static figures (./figure-look/figure-look.css: STIX type, a
  closed frame, ticks pointing in); the controls keep the slides' type.
-->
<script>
const VIEWS = ['time', 'human', 'size']
const K = 1 / 0.3e-9                                   // register access → 1 s
const YEAR = 365.25 * 86400

// The levels: one access in seconds, the size in bytes.
const LEVELS = [
  { name: 'Registers', t: 0.3e-9, tText: '0.3 ns', b: 500, bText: '500 B' },
  { name: 'Cache', t: 3e-9, tText: '3 ns', b: 30e6, bText: '30 MB' },
  { name: 'RAM', t: 100e-9, tText: '100 ns', b: 16e9, bText: '16 GB' },
  { name: 'SSD', t: 100e-6, tText: '100 µs', b: 1e12, bText: '1 TB' },
  { name: 'Hard disk', t: 10e-3, tText: '10 ms', b: 10e12, bText: '10 TB', extra: true },
  { name: 'Network', sub: 'Vilnius–CERN', t: 46e-3, tText: '46 ms, there and back', b: null, bText: 'holds nothing: a link', extra: true },
]
const N_MAIN = LEVELS.filter((l) => !l.extra).length

// Seconds in plain units: 2 significant digits under 10, whole numbers above.
function human(s) {
  const units = [['year', YEAR], ['day', 86400], ['hour', 3600], ['minute', 60], ['second', 1]]
  const [u, d] = units.find(([, d]) => s >= d * 0.9995) ?? units[units.length - 1]
  const v = s / d
  const n = v < 9.95 ? Number(v.toFixed(1)) : Math.round(v)
  return `${n} ${u}${n === 1 ? '' : 's'}`
}

// The axes, log10 of the ends, without and with the extra rows.
const DOM = {
  time: { lo: -10, hi: [-3, 0] },                      // 0.1 ns to 1 ms / 1 s
  size: { lo: 2, hi: [13, 14] },                       // 100 B to 10 TB / 100 TB
}
const lg = Math.log10
const lerp = (a, b, t) => a + (b - a) * t
</script>

<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import '../figure-look/figure-look.css'

const props = defineProps({
  // The view shown first: 'time', 'human' (one register access = 1 s) or 'size'.
  view: { type: String, default: 'time' },
  // Show the hard disk and the network round trip from the start.
  extras: { type: Boolean, default: false },
  // Two MemoryScale on one slide need different ids (presenter ↔ audience sync).
  syncId: { type: String, default: '' },
})

const view = ref(VIEWS.includes(props.view) ? props.view : 'time')
const extras = ref(!!props.extras)
const reduceMotion = typeof window !== 'undefined'
  && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches

// ---- animated amounts: e = extra rows (0..1), s = size view, h = human view ----
const tgt = () => ({
  e: extras.value ? 1 : 0,
  s: view.value === 'size' ? 1 : 0,
  h: view.value === 'human' ? 1 : 0,
})
const A = ref(tgt())
let raf = 0
function animate() {
  const to = tgt()
  if (raf) cancelAnimationFrame(raf)
  raf = 0
  if (reduceMotion) { A.value = to; return }
  const from = { ...A.value }
  const t0 = performance.now()
  const DUR = 650
  const ease = (x) => (x < 0.5 ? 4 * x * x * x : 1 - (-2 * x + 2) ** 3 / 2)
  const tick = (now) => {
    const p = Math.min(1, (now - t0) / DUR)
    const q = ease(p)
    A.value = { e: lerp(from.e, to.e, q), s: lerp(from.s, to.s, q), h: lerp(from.h, to.h, q) }
    raf = p < 1 ? requestAnimationFrame(tick) : 0
  }
  raf = requestAnimationFrame(tick)
}
watch([view, extras], animate)

// ---- plot geometry ----------------------------------------------------------------
const boxRef = ref(null)
const W = ref(0)
const H = ref(0)
const M = { l: 118, r: 26, t: 10, b: 44 }
let ro = null
const pw = computed(() => W.value - M.l - M.r)
const ph = computed(() => H.value - M.t - M.b)

// log10 of the axis ends of a view at the current amount of extra rows.
const dom = (kind) => {
  const d = DOM[kind]
  return [d.lo, lerp(d.hi[0], d.hi[1], A.value.e)]
}
const fracOf = (kind, v) => {
  const [lo, hi] = dom(kind)
  return (lg(v) - lo) / (hi - lo)
}
const xOf = (f) => M.l + f * pw.value

// Rows: the band of row i, with 4 + 2e rows sharing the height.
const nRows = computed(() => N_MAIN + (LEVELS.length - N_MAIN) * A.value.e)
const band = computed(() => ph.value / nRows.value)
const barH = computed(() => Math.min(30, band.value * 0.56))
const CH = 7.3                                         // width of a 13.75 px figure character, px
const CHV = 8.3                                        // the same at 15.625 px (the bars' values)

const rows = computed(() => {
  if (!W.value) return []
  const { e, s } = A.value
  return LEVELS.map((l, i) => {
    const y = M.t + (i + 0.5) * band.value
    const ft = fracOf('time', l.t)
    const fs = l.b ? fracOf('size', l.b) : 0
    // The network has no size: its bar shrinks to nothing in the size view.
    const f = l.b ? lerp(ft, fs, s) : ft * (1 - s)
    const x1 = xOf(Math.max(0, f))
    const text = view.value === 'size' ? l.bText : view.value === 'human' ? human(l.t * K) : l.tText
    const w = text.length * CHV
    const inside = x1 + 7 + w > W.value - M.r - 4 && x1 - M.l > w + 14
    return {
      i, l, y, x1,
      op: l.extra ? e : 1,
      text,
      tx: inside ? x1 - 7 : (l.b || view.value !== 'size' ? x1 + 7 : M.l + 8),
      anchor: inside ? 'end' : 'start',
      inside,
      noBar: !l.b && view.value === 'size',
    }
  })
})

// The line between the slide's levels and the two extra rows.
const sepY = computed(() => M.t + N_MAIN * band.value)

// ---- the three axes: decades of seconds, plain units of human time, bytes ----------
const TL = 6.25
const TM = 3.125
function axis(kind, scale, majors, labels, minors) {
  // majors / minors: values in the view's unit; labels: [value, text]
  const b = H.value - M.b
  const t = M.t
  const [lo, hi] = dom(kind)
  const inR = (v) => {
    const f = (lg(v / scale) - lo) / (hi - lo)
    return f >= -1e-9 && f <= 1 + 1e-9 ? xOf(f) : null
  }
  let major = ''
  let minor = ''
  for (const v of majors) {
    const x = inR(v)
    if (x === null || x - M.l < 3 || W.value - M.r - x < 3) continue
    major += `M${x} ${b}v${-TL}M${x} ${t}v${TL}`
  }
  for (const v of minors) {
    const x = inR(v)
    if (x === null) continue
    minor += `M${x} ${b}v${-TM}M${x} ${t}v${TM}`
  }
  const labs = []
  for (const [v, text] of labels) {
    const x = inR(v)
    if (x === null) continue
    const half = (text.length * CH) / 2
    if (x - half < M.l - 40 || x + half > W.value - 2) continue
    labs.push({ x, text })
  }
  return { major, minor, labs }
}
const decades = (a, b) => Array.from({ length: b - a + 1 }, (_, j) => 10 ** (a + j))
const TIME_LABELS = [
  [1e-10, '0.1 ns'], [1e-9, '1 ns'], [1e-8, '10 ns'], [1e-7, '100 ns'], [1e-6, '1 µs'],
  [1e-5, '10 µs'], [1e-4, '100 µs'], [1e-3, '1 ms'], [1e-2, '10 ms'], [1e-1, '100 ms'], [1, '1 s'],
]
const HUMAN_TICKS = [
  [1, '1 s'], [60, '1 min'], [3600, '1 hour'], [86400, '1 day'], [YEAR / 12, '1 month'],
  [YEAR, '1 year'], [10 * YEAR, '10 years'], [100 * YEAR, '100 years'],
]
const SIZE_LABELS = [[1e3, '1 kB'], [1e6, '1 MB'], [1e9, '1 GB'], [1e12, '1 TB']]

const axes = computed(() => {
  if (!W.value) return []
  const { s, h } = A.value
  // The old labels fade out over the first half of a switch, the new ones in
  // over the second, so the two sets never show at once.
  const fade = (w) => Math.max(0, Math.min(1, 2 * w - 1))
  const minorsT = []
  for (let d = -10; d < 0; d++) for (let m = 2; m <= 9; m++) minorsT.push(m * 10 ** d)
  return [
    { key: 'time', op: fade((1 - s) * (1 - h)), ...axis('time', 1, decades(-10, 0), TIME_LABELS, minorsT) },
    // Human time: the time axis multiplied by K, so the same bars.
    { key: 'human', op: fade((1 - s) * h), ...axis('time', K, HUMAN_TICKS.map(([v]) => v), HUMAN_TICKS, []) },
    { key: 'size', op: fade(s), ...axis('size', 1, decades(2, 14), SIZE_LABELS, []) },
  ]
})

const xLabel = computed(() => ({
  time: 'one access (log scale: each mark ten times the one before)',
  human: 'one access, if one register access took 1 second',
  size: 'how much it holds, in bytes (log scale)',
}[view.value]))

// ---- controls ------------------------------------------------------------------------
const VIEW_BUTTONS = [['time', 'time'], ['human', 'in human time'], ['size', 'size']]
function blurAfterClick(e) { if (e?.detail) e.currentTarget.blur() }
function pickView(v, e) { view.value = v; blurAfterClick(e) }
function toggleExtras(e) { extras.value = !extras.value; blurAfterClick(e) }

// ---- presenter ↔ audience: the same slide in another window follows ----------------------
const { $page, $renderContext } = useSlideContext()
const instance = Math.random().toString(36).slice(2)
const syncKey = () => `MemoryScale:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
let touched = false
const stateJSON = () => JSON.stringify({ v: view.value, x: extras.value })
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch([view, extras], () => {
  if (!chan) return
  const s = stateJSON()
  if (s === shared) return
  shared = s
  touched = true
  post({ type: 'state', state: s })
})
function openSync() {
  const ctx = $renderContext?.value
  if (chan || typeof BroadcastChannel === 'undefined' || (ctx !== 'slide' && ctx !== 'presenter')) return
  shared = stateJSON()
  chan = new BroadcastChannel('course-interactive-figures')
  chan.onmessage = ({ data: m }) => {
    if (!m || m.key !== syncKey() || m.from === instance) return
    if (m.type === 'state') {
      shared = m.state
      touched = true
      const s = JSON.parse(m.state)
      if (VIEWS.includes(s.v)) view.value = s.v
      extras.value = !!s.x
    } else if (m.type === 'hello' && touched) {
      post({ type: 'state', state: stateJSON() })
    }
  }
  post({ type: 'hello' })
}

onMounted(() => {
  ro = new ResizeObserver(([e]) => {
    W.value = Math.round(e.contentRect.width)
    H.value = Math.round(e.contentRect.height)
  })
  if (boxRef.value) ro.observe(boxRef.value)
  openSync()
})
onBeforeUnmount(() => {
  ro?.disconnect()
  if (raf) cancelAnimationFrame(raf)
  chan?.close()
  chan = null
})
</script>

<template>
  <section class="msc">
    <div class="msc-controls">
      <div class="msc-group" role="group" aria-label="What the bars show">
        <button
          v-for="[v, label] in VIEW_BUTTONS"
          :key="v"
          type="button"
          class="msc-btn msc-seg"
          :class="{ on: view === v }"
          :aria-pressed="view === v"
          @mousedown.prevent
          @pointerdown.stop
          @click="pickView(v, $event)"
        >{{ label }}</button>
      </div>
      <button
        type="button"
        class="msc-btn msc-seg"
        :class="{ on: extras }"
        :aria-pressed="extras"
        @mousedown.prevent
        @pointerdown.stop
        @click="toggleExtras"
      >+ hard disk, network</button>
    </div>
    <figure ref="boxRef" class="msc-plot">
      <svg
        v-if="W > 0 && H > 0"
        class="msc-svg ixf"
        :width="W"
        :height="H"
        role="img"
        :aria-label="`Memory levels, ${view === 'size' ? 'size' : 'one access'}: ` + rows.filter((r) => r.op > 0.5).map((r) => `${r.l.name} ${r.text}`).join(', ')"
      >
        <defs>
          <clipPath :id="`msc-clip-${instance}`">
            <rect :x="0" :y="M.t" :width="W" :height="ph" />
          </clipPath>
        </defs>

        <g :clip-path="`url(#msc-clip-${instance})`">
          <line
            class="msc-sep"
            :style="{ opacity: A.e }"
            :x1="6" :x2="W - M.r" :y1="sepY" :y2="sepY"
          />
          <g v-for="r in rows.filter((q) => q.op > 0.001)" :key="r.i" :style="{ opacity: r.op }" :class="{ 'msc-extra': r.l.extra }">
            <rect
              v-if="r.x1 - M.l > 0.5"
              class="msc-bar"
              :x="M.l"
              :y="r.y - barH / 2"
              :width="r.x1 - M.l"
              :height="barH"
            />
            <text
              class="msc-val ixf-label"
              :class="{ inside: r.inside, none: r.noBar }"
              :x="r.tx"
              :y="r.y"
              :text-anchor="r.anchor"
              dy="0.35em"
            >{{ r.text }}</text>
            <text class="ixf-label msc-name" :x="M.l - 10" :y="r.l.sub ? r.y - 8 : r.y" text-anchor="end" dy="0.35em">{{ r.l.name }}</text>
            <text v-if="r.l.sub" class="ixf-tl msc-sub" :x="M.l - 10" :y="r.y + 10" text-anchor="end" dy="0.35em">{{ r.l.sub }}</text>
          </g>
        </g>

        <rect class="ixf-frame" :x="M.l" :y="M.t" :width="pw" :height="ph" />
        <g v-for="a in axes" :key="a.key" :style="{ opacity: a.op }" :aria-hidden="a.op < 0.5">
          <path class="ixf-minor" :d="a.minor" />
          <path class="ixf-ticks" :d="a.major" />
          <text v-for="t in a.labs" :key="t.text" class="ixf-tl" :x="t.x" :y="H - M.b + 17" text-anchor="middle">{{ t.text }}</text>
        </g>
        <text class="ixf-label" :x="M.l + pw / 2" :y="H - 7" text-anchor="middle">{{ xLabel }}</text>
      </svg>
    </figure>

  </section>
</template>

<style scoped>
/* The course look (theme/styles/tokens.css). The plot's type, frame and
   ticks: ./figure-look/figure-look.css. */
.msc {
  display: grid;
  grid-template-rows: auto minmax(0, 1fr);
  gap: 0.6rem;
  height: 21rem;               /* off a `class: fill` slide */
  min-height: 0;
  user-select: none;
  -webkit-user-select: none;
  color: var(--fg);
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
}
.msc-plot {
  margin: 0;
  min-width: 0;
  min-height: 0;
  position: relative;
  border: 1px solid var(--hair);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.015);
  overflow: hidden;
}
.msc-svg {
  position: absolute;
  inset: 0;
  display: block;
}

/* ---- plot ---- */
.msc-bar { fill: var(--accent); }
.msc-extra .msc-bar { fill: var(--dim); }
.msc-val { fill: var(--fg); }
.msc-val.inside { fill: var(--bg); }
.msc-val.none { fill: var(--dim); font-style: italic; }
.msc-name { fill: var(--fg); }
.msc-extra .msc-name { fill: var(--fg-2); }
.msc-sub { fill: var(--dim); }
.msc-sep { stroke: var(--dim); stroke-width: 1; stroke-dasharray: 4 4; }

/* ---- controls: above the plot and right-aligned, as Slidev's navigation
   sits, unseen until hovered, over the bottom-left 600 px of the slide and
   would take a click; `.msc >` outweighs the theme's `.fig-fill > div`. ---- */
.msc > .msc-controls {
  flex-direction: row;
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 1.2rem;
}
.msc-group { display: flex; gap: 0.4rem; }
.msc-btn {
  font-family: var(--font-sans);
  font-size: 1rem;
  font-weight: 500;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.2rem 0.7rem;
  cursor: pointer;
  transition: color 0.3s var(--ease), border-color 0.3s var(--ease), background-color 0.3s var(--ease);
}
.msc-btn:hover,
.msc-btn:focus-visible { color: var(--accent); border-color: var(--accent); outline: none; }
.msc-seg.on { color: var(--bg); background: var(--accent); border-color: var(--accent); }
.msc-seg.on:hover { color: var(--bg); }

@media (prefers-reduced-motion: reduce) {
  .msc-btn { transition: none; }
}
</style>
