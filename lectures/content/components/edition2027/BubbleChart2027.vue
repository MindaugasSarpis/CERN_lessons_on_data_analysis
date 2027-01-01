<!--
  BubbleChart (2027) — Hans Rosling's Gapminder chart: five columns of a
  table in one picture. x: income per person, y: life expectancy, area:
  population, colour: continent, motion: the year.

    <BubbleChart scale="log" src="p07_gapminder" class="fig-fill mt-sm" />

  Props
    src          the data file: years, continents, name, continent (an index
                 per country), life, pop and gdp (a list per country, a value
                 per year), short (names for the long ones)
    scale        the income axis at the opening: "log" or "linear"
    year         the year shown first (default: the first of the file)
    stepSeconds  seconds from one year of the file to the next while it plays
                 (1.8: 1952 to 2007 in about 20 s)
    labels       countries always named (names as in the file)
    below        of those, the ones named under their bubble
    linearMax    the end of the linear income axis (50 000 US$)
    instruction, syncId

  Only years of the file are shown: the slider stops on them, and "play"
  goes from one to the next; between two of them the bubbles glide in a
  straight line on the axes as drawn (a CSS transition), and no number is
  read off on the way. The window where "play" was pressed keeps the clock.
  The logarithmic axis spans the lowest and the highest income of the file;
  the linear one ends at `linearMax`, and the readout counts the countries
  beyond it. Bubbles are drawn in the order of their largest population,
  the small ones on top; area ∝ population.

  A press on a bubble names it, draws its path so far and puts its numbers
  in the readout; a press on a continent's name keeps that continent and
  dims the others; a press on the empty plot undoes both.

  Numbers checked (data2027/p07_gapminder.json; p7.json gapminder_*, rwanda_1992)
    142 countries, 12 years, 1952 to 2007; continents: Africa 52, Americas 25, Asia 33, Europe 30, Oceania 2
    Rwanda 1992: 23.6 years (the lowest of the file), 737 US$, 7.3 million
    income per person: 241 (DR Congo 2002) to 113 523 US$ (Kuwait 1957): the log axis runs from 200 to 150 000
    China 2007: 1.32 billion, the largest bubble; 2007 on the linear axis: none beyond 50 000 (the highest is 49 357)
    1952 on the linear axis: 1 country beyond 50 000 (Kuwait, 108 382)
-->
<script setup>
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import { useIsSlideActive } from '@slidev/client'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  scale: { type: String, default: 'log' },
  year: { type: Number, default: null },
  stepSeconds: { type: Number, default: 1.8 },
  labels: { type: Array, default: () => ['China', 'India', 'United States', 'Rwanda', 'Korea, Rep.'] },
  below: { type: Array, default: () => ['India'] },
  linearMax: { type: Number, default: 50000 },
  instruction: { type: String, default: 'Press play. Tap a bubble or a continent.' },
  syncId: { type: String, default: '' },
})

// the continents in the series colours, in the order of the file
const SERIES = ['--demo-c1', '--demo-c3', '--demo-c2', '--demo-c6', '--demo-c4', '--demo-c5']
const colourOf = (c) => `var(${SERIES[c % SERIES.length]})`
const reduceMotion = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches

const data = useData(() => props.src)
const ready = computed(() => Array.isArray(data.value?.years) && Array.isArray(data.value?.gdp))
const state = useDemoSync(`BubbleChart${props.syncId}`, { year: props.year, playing: false, scale: props.scale === 'linear' ? 'linear' : 'log', sel: -1, hi: -1 })

const years = computed(() => data.value.years)
const k = computed(() => {                                  // the index of the year shown: the nearest year of the file
  const ys = years.value
  if (state.year == null) return 0
  let best = 0
  ys.forEach((y, i) => { if (Math.abs(y - state.year) < Math.abs(ys[best] - state.year)) best = i })
  return best
})
const year = computed({
  get: () => years.value[k.value],
  set: (v) => { stop(); state.year = v },
})
const log = computed(() => state.scale !== 'linear')
const nameOf = (i) => data.value.short?.[data.value.name[i]] ?? data.value.name[i]

// ---- the limits, from the file ----
const limits = computed(() => {
  const d = data.value
  let g0 = Infinity
  let g1 = 0
  let l0 = Infinity
  let l1 = 0
  let p1 = 0
  d.gdp.forEach((row, i) => row.forEach((g, j) => {
    if (g < g0) g0 = g
    if (g > g1) g1 = g
    if (d.life[i][j] < l0) l0 = d.life[i][j]
    if (d.life[i][j] > l1) l1 = d.life[i][j]
    if (d.pop[i][j] > p1) p1 = d.pop[i][j]
  }))
  const down = (v) => { const p = 10 ** Math.floor(Math.log10(v)); return [5, 2, 1].map((m) => m * p).find((e) => e <= v) }
  const up = (v) => { const p = 10 ** Math.floor(Math.log10(v)); return [1, 1.5, 2, 3, 5, 10].map((m) => m * p).find((e) => e >= v) }
  return { g: [down(g0), up(g1)], life: [Math.floor(l0 / 10) * 10, Math.ceil(l1 / 10) * 10], pop: p1 }
})

const box = usePlotBox()
const ax = useAxis(() => {
  if (!ready.value) return { x: { min: 0, max: 1 }, y: { min: 0, max: 1 } }
  const L = limits.value
  return {
    x: log.value
      ? { min: L.g[0], max: L.g[1], log: true, format: (v) => fmt(v), label: 'income per person (US$), logarithmic axis' }
      : { min: 0, max: props.linearMax, step: props.linearMax / 5, minor: 2, format: (v) => fmt(v), label: 'income per person (US$)' },
    y: { min: L.life[0], max: L.life[1], step: 10, minor: 5, label: 'life expectancy (years)' },
    margin: { r: 28 },
  }
}, box)
const rMax = computed(() => Math.max(12, Math.min(ax.value.box.h * 0.105, ax.value.box.w * 0.06)))
const rOf = (pop) => Math.max(1.6, rMax.value * Math.sqrt(pop / limits.value.pop))
const order = computed(() => {                               // the largest populations first, so the small bubbles stay on top
  const d = data.value
  return d.name.map((_, i) => i).sort((a, b) => Math.max(...d.pop[b]) - Math.max(...d.pop[a]) || a - b)
})
const place = (i, j) => {
  const d = data.value
  const A = ax.value
  return { cx: A.x(d.gdp[i][j]), cy: A.y(d.life[i][j]), r: rOf(d.pop[i][j]) }
}
const dimmed = (i) => (state.hi >= 0 ? data.value.continent[i] !== state.hi : state.sel >= 0 && i !== state.sel)
const bubbles = computed(() => order.value.map((i) => ({ i, c: data.value.continent[i], ...place(i, k.value), dim: dimmed(i), on: i === state.sel })))
const beyond = computed(() => (log.value ? 0 : data.value.gdp.filter((row) => row[k.value] > props.linearMax).length))

// The names: the countries of `labels` and the one picked. Each goes above its
// bubble, else below, right or left of it: the first place inside the plot
// that no name placed before it (the larger populations first) already takes.
const named = computed(() => {
  const d = data.value
  const A = ax.value
  const want = [...new Set(props.labels.map((n) => d.name.indexOf(n)).filter((i) => i >= 0))]
  if (state.sel >= 0 && !want.includes(state.sel)) want.push(state.sel)
  want.sort((p, q) => d.pop[q][k.value] - d.pop[p][k.value] || p - q)
  const CH = 6.6                                  // about a character's width at the tick-label size, px
  const LINE = 15
  const STEP = LINE + 2                           // the next free line when the places beside a bubble are taken
  const placed = []
  const out = []
  for (const i of want) {
    const b = place(i, k.value)
    if (b.cx < A.box.l || b.cx > A.box.r) continue           // beyond the linear axis
    const text = nameOf(i)
    const w = text.length * CH
    const tries = [
      { x: b.cx, y: b.cy - b.r - 7 },
      { x: b.cx, y: b.cy + b.r + 16 },
      { x: b.cx + b.r + 5 + w / 2, y: b.cy + 4 },
      { x: b.cx - b.r - 5 - w / 2, y: b.cy + 4 },
      { x: b.cx + b.r + 5 + w / 2, y: b.cy + 4 - STEP },
      { x: b.cx + b.r + 5 + w / 2, y: b.cy + 4 + STEP },
      { x: b.cx, y: b.cy - b.r - 7 - STEP },
      { x: b.cx, y: b.cy + b.r + 16 + STEP },
      { x: b.cx + b.r + 5 + w / 2, y: b.cy + 4 - 2 * STEP },
      { x: b.cx + b.r + 5 + w / 2, y: b.cy + 4 + 2 * STEP },
    ]
    if (props.below.includes(d.name[i])) tries.unshift(tries.splice(1, 1)[0])
    const inside = (t) => t.x - w / 2 >= A.box.l + 3 && t.x + w / 2 <= A.box.r - 3 && t.y - LINE >= A.box.t && t.y <= A.box.b - 3
    const clear = (t) => placed.every((q) => Math.abs(q.x - t.x) > (q.w + w) / 2 + 3 || Math.abs(q.y - t.y) > LINE)
    const t = tries.find((c) => inside(c) && clear(c)) ?? tries.find(inside) ?? tries[0]
    placed.push({ x: t.x, y: t.y, w })
    out.push({ i, x: t.x, y: t.y, text, dim: dimmed(i), on: i === state.sel })
  }
  return out
})
const trail = computed(() => {
  const i = state.sel
  if (i < 0) return null
  const pts = []
  for (let j = 0; j <= k.value; j++) pts.push(place(i, j))
  return { c: data.value.continent[i], pts, d: pts.map((p, j) => `${j ? 'L' : 'M'}${p.cx.toFixed(1)} ${p.cy.toFixed(1)}`).join('') }
})
const sizeKey = computed(() => {
  const A = ax.value
  const sizes = [1e9, 1e8].filter((p) => p <= limits.value.pop)
  const r0 = rOf(sizes[0] ?? limits.value.pop)
  return { cx: A.box.r - 118 - r0, base: A.box.b - 10, r0, items: sizes.map((p) => ({ p, r: rOf(p), text: people(p) })) }
})
const legend = computed(() => {
  const A = ax.value
  const names = data.value.continents
  return names.map((name, c) => ({ c, name, x: A.box.r - 9, y: A.box.b - 12 - (names.length - 1 - c) * 20, off: state.hi >= 0 && state.hi !== c }))
})

function people(p) {
  if (p >= 1e9) return `${fmt(p / 1e9, { digits: 2, trim: 0 })} billion`
  if (p >= 1e6) return `${fmt(p / 1e6, { digits: p >= 1e8 ? 0 : 1 })} million`
  return `${fmt(p / 1e3, { digits: 0 })} thousand`
}

// ---- a press: a bubble, or the empty plot ----
function onPress(p, e) {
  const pad = e?.pointerType && e.pointerType !== 'mouse' ? 10 : 4
  const list = bubbles.value
  let hit = -1
  for (let n = list.length - 1; n >= 0; n--) {
    const b = list[n]
    if (Math.hypot(p.x - b.cx, p.y - b.cy) <= b.r + pad) { hit = b.i; break }
  }
  if (hit < 0) { state.sel = -1; state.hi = -1 } else { state.sel = hit === state.sel ? -1 : hit; state.hi = -1 }
}
function pickContinent(c) {
  state.hi = state.hi === c ? -1 : c
  state.sel = -1
}

// ---- play: the window that pressed it keeps the clock ----
const active = useIsSlideActive()
const driving = ref(false)
let timer = 0
function stop() {
  if (timer) clearTimeout(timer)
  timer = 0
  if (driving.value) { driving.value = false; state.playing = false }
}
function tick() {
  timer = 0
  if (!driving.value) return
  if (k.value >= years.value.length - 1) { stop(); return }
  state.playing = true
  state.year = years.value[k.value + 1]
  timer = setTimeout(tick, props.stepSeconds * 1000)
}
function play() {
  if (state.playing || driving.value) { stop(); state.playing = false; return }
  const end = years.value[years.value.length - 1]
  if (reduceMotion) { state.year = end; return }
  const rewind = k.value >= years.value.length - 1
  if (rewind) state.year = years.value[0]
  driving.value = true
  timer = setTimeout(tick, rewind ? 600 : 0)
}
watch(() => state.playing, (p, was) => { if (!p && was && driving.value) stop() })
watch(active, (a) => { if (!a) stop() })
onBeforeUnmount(stop)
function press(id) {
  if (id === 'play') play()
  else state.scale = id
}
function reset() { stop(); state.$reset() }

const glide = computed(() => (reduceMotion ? '0s' : state.playing ? `${props.stepSeconds}s` : '0.35s'))
const stops = computed(() => {
  const ys = years.value
  const out = ys.filter((_, i) => i % 4 === 0)
  if (out[out.length - 1] !== ys[ys.length - 1]) out.push(ys[ys.length - 1])
  return out
})
const readout = computed(() => {
  if (!ready.value) return []
  const d = data.value
  const rows = [{ label: 'countries', value: fmt(d.name.length), note: beyond.value ? `${fmt(beyond.value)} beyond the axis` : '' }]
  if (state.hi >= 0) rows.push({ label: d.continents[state.hi], value: fmt(d.continent.filter((c) => c === state.hi).length) })
  const i = state.sel
  if (i >= 0) {
    rows.push({ label: 'country', value: nameOf(i), tone: 'accent' })
    rows.push({ label: 'life expectancy', value: fmt(d.life[i][k.value], { digits: 1 }), unit: 'years' })
    rows.push({ label: 'income per person', value: fmt(d.gdp[i][k.value], { digits: 0 }), unit: 'US$' })
    rows.push({ label: 'population', value: people(d.pop[i][k.value]) })
  }
  return rows
})
const label = computed(() => (ready.value ? `life expectancy against income per person in ${year.value}: ${data.value.name.length} countries, bubble area by population, colour by continent` : ''))
</script>

<template>
  <DemoFrame class="bub7" :ready="ready" :instruction="instruction" :style="{ '--bub7-glide': glide }">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" interactive :label="label" @press="onPress">
        <template v-if="ax.ready">
          <g :clip-path="`url(#${id})`">
            <g v-if="trail" class="bub7-trail" :style="{ stroke: colourOf(trail.c), fill: colourOf(trail.c) }">
              <path :d="trail.d" />
              <circle v-for="(p, j) in trail.pts" :key="j" :cx="p.cx" :cy="p.cy" r="2.6" />
            </g>
            <circle
              v-for="b in bubbles"
              :key="b.i"
              class="bub7-dot"
              :class="{ dim: b.dim, on: b.on }"
              :cx="b.cx"
              :cy="b.cy"
              :r="b.r"
              :style="{ fill: colourOf(b.c) }"
            />
          </g>
          <DemoAxes :axis="ax" :clip="id" />
          <text class="ixf-label bub7-year" :x="ax.box.l + 12" :y="ax.box.t + 24">{{ year }}</text>
          <g class="bub7-size">
            <template v-for="s in sizeKey.items" :key="s.p">
              <circle :cx="sizeKey.cx" :cy="sizeKey.base - s.r" :r="s.r" />
              <text class="dm-text-dim" :x="sizeKey.cx - sizeKey.r0 - 7" :y="sizeKey.base - 2 * s.r + 5" text-anchor="end">{{ s.text }}</text>
            </template>
          </g>
          <text
            v-for="l in legend"
            :key="l.name"
            class="bub7-legend"
            :class="{ off: l.off }"
            :x="l.x"
            :y="l.y"
            text-anchor="end"
            :style="{ fill: colourOf(l.c) }"
            @pointerdown.stop.prevent="pickContinent(l.c)"
          >{{ l.name }}</text>
          <g v-for="l in named" :key="`n${l.i}`" class="bub7-name" :class="{ dim: l.dim, on: l.on }" :style="{ transform: `translate(${l.x.toFixed(1)}px, ${l.y.toFixed(1)}px)` }">
            <text class="dm-halo" text-anchor="middle">{{ l.text }}</text>
          </g>
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="year" label="year" :min="years[0]" :max="years[years.length - 1]" :step="years[1] - years[0]" :format="{ digits: 0 }" :stops="stops" />
      <DemoButtons :buttons="[{ id: 'play', label: state.playing ? 'pause' : 'play' }]" :active="state.playing ? 'play' : null" @press="press" />
      <DemoButtons label="income axis" :buttons="[{ id: 'linear', label: 'linear' }, { id: 'log', label: 'log' }]" :active="log ? 'log' : 'linear'" reset @press="press" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.bub7-dot {
  stroke: var(--bg);
  stroke-width: 0.8;
  fill-opacity: 0.78;
  transition: cx var(--bub7-glide) linear, cy var(--bub7-glide) linear, r var(--bub7-glide) linear, opacity 0.3s;
}
.bub7-dot.dim { opacity: 0.14; }
.bub7-dot.on { stroke: var(--fg); stroke-width: 1.6; fill-opacity: 1; }
.bub7-trail path { fill: none; stroke-width: 1.4; opacity: 0.85; }
.bub7-trail circle { stroke: none; }
.bub7-year { font-weight: 700; }
.bub7-size circle { fill: none; stroke: var(--dim); stroke-width: 1; }
.bub7-legend { font-size: var(--fig-tick-label); cursor: pointer; }
.bub7-legend.off { opacity: 0.35; }
.bub7-name { transition: transform var(--bub7-glide) linear, opacity 0.3s; pointer-events: none; }
.bub7-name text { fill: var(--fg); font-size: var(--fig-tick-label); }
.bub7-name.on text { font-weight: 700; }
.bub7-name.dim { opacity: 0.3; }
@media (prefers-reduced-motion: reduce) {
  .bub7-dot, .bub7-name { transition: none; }
}
</style>
