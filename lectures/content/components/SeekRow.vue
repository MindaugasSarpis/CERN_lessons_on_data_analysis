<!--
  SeekRow — finding the n-th mass in a text file and in a row of equal cells.
  In the text file the rows differ in length, so row n is found by passing
  every byte before it and counting line ends; in memory every mass takes 4
  bytes, so mass n starts at byte (n − 1) × 4.

    <SeekRow src="p02_seek" class="fig-fill mt-sm" />

  Props
    src      the data file (data2027/<src>.json, written by
             figures/src/data2027/p2_02_inside_a_computer.py from D0_KPi.csv):
             header_bytes, first8_row_bytes, csv_bytes, mass_bytes,
             first_masses and targets, the masses offered as buttons
             ({ n, bytes_before, line_ends, row_bytes, mass, address })
    syncId   a suffix for a second copy on one slide

  Draws. "text file": the header (named above its block, too narrow for a
  name inside) and rows 1 to 8 as blocks of their real lengths, each ending in
  its line end; past row 8, "…" and the row asked
  for. What is passed before the row is shaded. "masses in memory": four
  cells of 4 bytes with the first four masses and their byte numbers; past
  them, "…" and the cell asked for. Under both, the bytes before the row on
  a linear axis from 0 to the size of the file.

  Numbers checked (data2027/p02_seek.json; p2.json seek_*, cell_of_mass_1000):
    mass 1        16 bytes before its row, 1 line end; cell at 0 × 4 = 0
    mass 8        313 bytes, 8 line ends; 7 × 4 = 28
    mass 1000     42 858 bytes, 1000 line ends; 999 × 4 = 3996
    mass 91 583   3 926 099 bytes, 91 583 line ends (the file has 3 926 142:
                  43 bytes are left, the last row); 91 582 × 4 = 366 328
    rows 1 to 8   43, 44, 43, 42, 40, 42, 43, 43 bytes; header 16
-->
<script setup>
import { computed, onBeforeUnmount, ref, watch } from 'vue'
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
const targets = computed(() => data.value?.targets ?? [])
const ready = computed(() => targets.value.length > 0)
const state = useDemoSync(`SeekRow${props.syncId}`, { n: null })
const cur = computed(() => targets.value.find((t) => t.n === state.n) ?? targets.value[0] ?? null)
const shownRows = computed(() => data.value?.first8_row_bytes ?? [])
const cellBytes = computed(() => data.value?.mass_bytes ?? 4)

// ---- the bar glides to the bytes before the row ----
const share = computed(() => (cur.value && data.value ? cur.value.bytes_before / data.value.csv_bytes : 0))
const shownShare = ref(0)
const still = typeof window === 'undefined' || window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
let raf = 0
watch(share, (to) => {
  if (raf) cancelAnimationFrame(raf)
  raf = 0
  if (still || typeof requestAnimationFrame === 'undefined') { shownShare.value = to; return }
  const from = shownShare.value
  const t0 = performance.now()
  const tick = (now) => {
    const u = Math.min(1, (now - t0) / 500)
    shownShare.value = from + (to - from) * (1 - (1 - u) ** 3)
    raf = u < 1 ? requestAnimationFrame(tick) : 0
  }
  raf = requestAnimationFrame(tick)
}, { immediate: true })
onBeforeUnmount(() => { if (raf) cancelAnimationFrame(raf) })

// ---- the drawing ----
const box = usePlotBox()
const geo = computed(() => {
  const d = data.value
  const c = cur.value
  if (!d || !c || !box.w) return null
  const L = 6
  const W = box.w - 12
  const u = Math.max(0.7, Math.min(1.3, box.h / 300))
  const y = (v) => v * u + Math.max(0, (box.h - 300 * u) / 2)
  const far = c.n > shownRows.value.length                   // the row asked for is past the rows drawn
  const dots = 34

  // lane 1: header + rows 1–8 (+ "…" + the row asked for), 1 byte = `pb` px
  const drawn = d.header_bytes + shownRows.value.reduce((s, v) => s + v, 0)
  const longest = Math.max(...targets.value.map((t) => t.row_bytes))
  const pb = (W - dots) / (drawn + longest)
  let x = L
  const blocks = [{ kind: 'header', x, w: d.header_bytes * pb, bytes: d.header_bytes, passed: true }]
  x += d.header_bytes * pb
  shownRows.value.forEach((b, i) => {
    blocks.push({ kind: 'row', n: i + 1, x, w: b * pb, bytes: b, passed: i + 1 < c.n, asked: i + 1 === c.n })
    x += b * pb
  })
  const gap1 = far ? { x, w: dots } : null
  if (far) blocks.push({ kind: 'row', n: c.n, x: x + dots, w: c.row_bytes * pb, bytes: c.row_bytes, asked: true })

  // lane 2: four cells (+ "…" + the cell asked for)
  const cw = Math.min(96, (W - dots) / (d.first_masses.length + 1))
  const cells = d.first_masses.map((m, i) => ({ n: i + 1, x: L + i * cw, mass: m, address: i * cellBytes.value, asked: i + 1 === c.n }))
  const farCell = c.n > cells.length
  const gap2 = farCell ? { x: L + cells.length * cw, w: dots } : null
  if (farCell) cells.push({ n: c.n, x: L + cells.length * cw + dots, mass: c.mass, address: c.address, asked: true })
  const endAddress = { x: cells[cells.length - 1].x + cw, text: fmt(cells[cells.length - 1].address + cellBytes.value) }

  return {
    L, W, pb, cw, blocks, gap1, cells, gap2, endAddress,
    t1: y(16), b1: y(40), h1: 40, under1: y(40) + 40 + 16,
    t2: y(138), b2: y(146), h2: 38, under2: y(146) + 38 + 16,
    t3: y(246), b3: y(254), h3: 16,
  }
})

const readout = computed(() => {
  const c = cur.value
  const d = data.value
  if (!c || !d) return []
  const n = fmt(c.n)
  return [
    { wide: `mass ${n}`, tone: 'accent' },
    { label: `bytes before row ${n}`, value: fmt(c.bytes_before), note: `of ${fmt(d.csv_bytes)} in the file` },
    { label: 'line ends counted', value: fmt(c.line_ends) },
    { label: 'its cell starts at byte', value: fmt(c.address), note: `(${n} − 1) × ${cellBytes.value} = ${fmt(c.n - 1)} × ${cellBytes.value}` },
  ]
})
const buttons = computed(() => targets.value.map((t) => ({ id: t.n, label: fmt(t.n) })))
const label = computed(() => (cur.value ? `Mass ${cur.value.n}: ${cur.value.bytes_before} bytes before its row in the text file; its cell starts at byte ${cur.value.address}` : ''))
</script>

<template>
  <DemoFrame class="sk" :ready="ready" instruction="Pick a mass: where is it in the text file, and in the cells?">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <template v-if="geo">
          <!-- the text file -->
          <text class="sk-lane" :x="geo.L" :y="geo.t1">text file: rows of different lengths, each ending in a line end</text>
          <g v-for="b in geo.blocks" :key="`${b.kind}${b.n ?? ''}`" class="sk-block" :class="{ passed: b.passed, asked: b.asked }">
            <rect class="sk-box" :x="b.x + 1" :y="geo.b1" :width="b.w - 2" :height="geo.h1" rx="3" />
            <path class="sk-end" :d="`M${(b.x + b.w - geo.pb - 0.5).toFixed(1)} ${geo.b1 + 3}v${geo.h1 - 6}`" />
            <text v-if="b.kind === 'header'" class="sk-bytes" :x="b.x + 1" :y="geo.b1 - 6" text-anchor="start">header</text>
            <text v-if="b.kind === 'row'" class="sk-rowname" :x="b.x + (b.w - geo.pb) / 2" :y="geo.b1 + geo.h1 / 2" text-anchor="middle" dominant-baseline="central">{{ b.n > 8 ? fmt(b.n) : `row ${b.n}` }}</text>
            <text class="sk-bytes" :x="b.x + b.w / 2" :y="geo.under1" text-anchor="middle">{{ b.bytes }}</text>
          </g>
          <text v-if="geo.gap1" class="sk-dots" :x="geo.gap1.x + geo.gap1.w / 2" :y="geo.b1 + geo.h1 / 2" text-anchor="middle" dominant-baseline="central">…</text>
          <text class="sk-bytes" :x="geo.L + geo.W" :y="geo.under1 + 18" text-anchor="end">bytes in each block; the bar at its end: the line end</text>

          <!-- the masses in memory -->
          <text class="sk-lane" :x="geo.L" :y="geo.t2">masses in memory: every cell {{ cellBytes }} bytes; under each cell, the byte it starts at</text>
          <g v-for="c in geo.cells" :key="`c${c.n}`" class="sk-cell" :class="{ asked: c.asked }">
            <rect class="sk-box" :x="c.x + 1" :y="geo.b2" :width="geo.cw - 2" :height="geo.h2" rx="3" />
            <text class="sk-mass" :x="c.x + geo.cw / 2" :y="geo.b2 + geo.h2 / 2" text-anchor="middle" dominant-baseline="central">{{ c.mass }}</text>
            <text class="sk-addr" :x="c.x + 2" :y="geo.under2" text-anchor="start">{{ fmt(c.address) }}</text>
          </g>
          <text v-if="geo.gap2" class="sk-dots" :x="geo.gap2.x + geo.gap2.w / 2" :y="geo.b2 + geo.h2 / 2" text-anchor="middle" dominant-baseline="central">…</text>

          <!-- the bytes before the row, of the whole file -->
          <text class="sk-lane" :x="geo.L" :y="geo.t3">text file: bytes before row {{ fmt(cur.n) }}, of {{ fmt(data.csv_bytes) }}</text>
          <rect class="sk-track" :x="geo.L" :y="geo.b3" :width="geo.W" :height="geo.h3" rx="2" />
          <rect class="sk-fill" :x="geo.L" :y="geo.b3" :width="Math.max(0, geo.W * shownShare)" :height="geo.h3" rx="2" />
          <line class="sk-mark" :x1="geo.L + geo.W * shownShare" :x2="geo.L + geo.W * shownShare" :y1="geo.b3 - 4" :y2="geo.b3 + geo.h3 + 4" />
          <text class="sk-bytes" :x="geo.L" :y="geo.b3 + geo.h3 + 18">0</text>
          <text class="sk-bytes" :x="geo.L + geo.W" :y="geo.b3 + geo.h3 + 18" text-anchor="end">{{ fmt(data.csv_bytes) }} bytes</text>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons label="mass" :buttons="buttons" :active="cur?.n ?? null" reset @press="(id) => (state.n = id)" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with sk-. */
.sk svg text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; }
.sk-lane { fill: var(--dim); font-size: var(--fig-tick-label); }
.sk-box { fill: var(--bg); stroke: var(--hair-strong); stroke-width: 1.2; }
.sk-end { fill: none; stroke: var(--dim); stroke-width: 2; }
.sk-rowname { fill: var(--fg-2); font-size: var(--fig-tick-label); }
.sk-bytes, .sk-addr { fill: var(--dim); font-size: var(--fig-tick-label); }
.sk-dots { fill: var(--dim); font-size: var(--fig-axis-label); }
.sk-mass { fill: var(--fg); font-size: var(--fig-axis-label); }
.sk-block.passed .sk-box { fill: color-mix(in srgb, var(--demo-c2) 22%, var(--bg)); stroke: var(--demo-c2); }
.sk-block.passed .sk-end { stroke: var(--demo-c2); }
.sk-block.asked .sk-box,
.sk-cell.asked .sk-box { stroke: var(--demo-c1); stroke-width: 2; fill: color-mix(in srgb, var(--demo-c1) 16%, var(--bg)); }
.sk-block.asked .sk-rowname { fill: var(--fg); font-weight: 700; }
.sk-cell.asked .sk-addr { fill: var(--demo-c1); font-weight: 700; }
.sk-track { fill: none; stroke: var(--hair-strong); stroke-width: 1; }
.sk-fill { fill: color-mix(in srgb, var(--demo-c2) 55%, transparent); }
.sk-mark { stroke: var(--demo-c2); stroke-width: 2; }
</style>
