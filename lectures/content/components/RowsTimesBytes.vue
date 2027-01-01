<!--
  RowsTimesBytes — the size of a table predicted as rows × bytes per row, on
  a logarithmic axis of bytes, beside the size measured on disk where a file
  of that form exists.

    <RowsTimesBytes src="p02_sizes" class="fig-fill mt-sm" />

  Props
    src      the data file (data2027/<src>.json, written by
             figures/src/data2027/p2_02_inside_a_computer.py): rows,
             bytes_per_row_text, bytes_per_row_float32, the measured sizes
             (csv_measured, root_measured, csv_gzip_measured), memory_bytes,
             storage_bytes, row_stops (the values the rows slider stops at)
             and bytes_per_row_min, bytes_per_row_max
    syncId   a suffix for a second copy on one slide

  The rows slider runs over the file's row_stops (1, 2, 5 in every power of
  ten to a billion, and the table's own 91 583); the bytes slider from 1 to
  64. "CSV text" sets 43 bytes a row, "four float32" 16; "CSV compressed"
  has no bytes per row: the predicted bar and the product are not shown and
  the bytes slider is off. The measured bar is shown only for the table's own
  number of rows. Two reference lines: this laptop's memory and its storage.

  Numbers checked (data2027/p02_sizes.json; p2.json predicted_*, billion_rows_*):
    CSV text        91 583 × 43 = 3 938 069 (3.9 MB); measured 3 926 142
    four float32    91 583 × 16 = 1 465 328 (1.5 MB); measured ROOT 1 289 541
    CSV compressed  measured 1 742 225 (1.7 MB)
    1 billion rows  × 43 = 43 000 000 000 (43 GB), more than the memory, 16 GB;
                    × 16 = 16 000 000 000 (16 GB), the memory
    sliders         1 row × 1 byte = 1 byte; 1 billion × 64 = 64 GB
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
import { usePlotBox, TICK } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!data.value?.row_stops?.length)
const stops = computed(() => data.value?.row_stops ?? [1])
const home = computed(() => Math.max(0, stops.value.indexOf(data.value?.rows)))

// rowIndex: which stop of the rows slider (null: the table's own); bytesPerRow (null: the text's); format
const state = useDemoSync(`RowsTimesBytes${props.syncId}`, { rowIndex: null, bytesPerRow: null, format: 'csv' })
const FORMATS = computed(() => {
  const d = data.value ?? {}
  return {
    csv: { label: 'CSV text', bytes: d.bytes_per_row_text, measured: d.csv_measured, file: 'the CSV file' },
    float32: { label: 'four float32', bytes: d.bytes_per_row_float32, measured: d.root_measured, file: 'the ROOT file' },
    gzip: { label: 'CSV compressed', bytes: null, measured: d.csv_gzip_measured, file: 'the compressed CSV' },
  }
})
const rowIndex = computed({
  get: () => state.rowIndex ?? home.value,
  set: (v) => { state.rowIndex = v },
})
const bytesPerRow = computed({
  get: () => state.bytesPerRow ?? FORMATS.value.csv.bytes ?? 1,
  set: (v) => {
    state.bytesPerRow = v
    state.format = Object.keys(FORMATS.value).find((k) => FORMATS.value[k].bytes === v) ?? null
  },
})
function pick(id) {
  state.format = id
  if (FORMATS.value[id].bytes != null) state.bytesPerRow = FORMATS.value[id].bytes
}

const rows = computed(() => stops.value[rowIndex.value] ?? 1)
const compressed = computed(() => state.format === 'gzip')
const predicted = computed(() => (compressed.value ? null : rows.value * bytesPerRow.value))
const format = computed(() => FORMATS.value[state.format] ?? null)
const ownRows = computed(() => rows.value === data.value?.rows)
const measured = computed(() => (ownRows.value && format.value ? format.value.measured : null))

// Bytes with a prefix, two significant digits (1 kB = 1000 bytes, as on the slide of the prefixes).
function prefixed(b) {
  if (b < 1000) return `${fmt(b)} ${b === 1 ? 'byte' : 'bytes'}`
  const units = ['kB', 'MB', 'GB', 'TB', 'PB']
  const k = Math.min(units.length, Math.floor(Math.log10(b) / 3 + 1e-9))
  return `${fmt(Number((b / 1000 ** k).toPrecision(2)))} ${units[k - 1]}`
}

// ---- the plot: two bars on a logarithmic axis of bytes ----
const box = usePlotBox()
const M = { l: 86, r: 14, t: 46, b: 44 }
const pw = computed(() => Math.max(1, box.w - M.l - M.r))
const ph = computed(() => Math.max(1, box.h - M.t - M.b))
const span = computed(() => {
  const d = data.value
  const hi = d ? Math.ceil(Math.log10(Math.max(d.storage_bytes, stops.value[stops.value.length - 1] * d.bytes_per_row_max)) + 0.3) : 13
  return [0, hi]
})
const X = (b) => M.l + ((Math.log10(Math.max(1, b)) - span.value[0]) / (span.value[1] - span.value[0])) * pw.value
const NAMED = [[1e3, '1 kB'], [1e6, '1 MB'], [1e9, '1 GB'], [1e12, '1 TB']]
const ticks = computed(() => {
  const bottom = box.h - M.b
  let major = ''
  let minor = ''
  for (let k = span.value[0] + 1; k < span.value[1]; k++) {
    const x = X(10 ** k).toFixed(1)
    if (k % 3 === 0) major += `M${x} ${bottom}v${-TICK.major}M${x} ${M.t}v${TICK.major}`
    else minor += `M${x} ${bottom}v${-TICK.minor}M${x} ${M.t}v${TICK.minor}`
  }
  return { major, minor, labels: [[1, '1 byte'], ...NAMED].map(([v, text]) => ({ x: X(v), text })) }
})
const lanes = computed(() => {
  const band = ph.value / 2
  const h = Math.min(46, band * 0.5)
  const lane = (i, name, value, cls) => {
    const y = M.t + (i + 0.5) * band
    const x1 = value == null ? null : X(value)
    const text = value == null ? '' : prefixed(value)
    const w = text.length * 8.3
    // the value sits after the bar's end, unless it would run over the frame or a reference line
    const d = data.value
    const crosses = x1 != null && d && [d.memory_bytes, d.storage_bytes].some((b) => X(b) > x1 + 3 && X(b) < x1 + 16 + w)
    const outside = x1 != null && x1 + 8 + w < box.w - M.r - 2 && !(crosses && x1 - M.l > w + 16)
    return { name, cls, y, h, x1, text, tx: x1 == null ? M.l + 10 : outside ? x1 + 8 : x1 - 8, anchor: x1 != null && !outside ? 'end' : 'start', inside: x1 != null && !outside }
  }
  return [
    lane(0, 'predicted', predicted.value, 'pred'),
    lane(1, 'measured', measured.value, 'meas'),
  ]
})
const refs = computed(() => {
  const d = data.value
  if (!d) return []
  return [
    { x: X(d.memory_bytes), text: `memory ${prefixed(d.memory_bytes)}`, y: M.t - 9 },
    { x: X(d.storage_bytes), text: `storage ${prefixed(d.storage_bytes)}`, y: M.t - 26 },
  ]
})
const why = computed(() => (compressed.value ? 'a compressed size is not rows × bytes' : ''))
const noFile = computed(() => (!ownRows.value ? `a file exists only for ${fmt(data.value?.rows ?? 0)} rows` : !format.value ? 'no file with this many bytes a row' : ''))

const readout = computed(() => {
  const d = data.value
  if (!d) return []
  const out = [
    { label: 'rows', value: fmt(rows.value) },
    { label: 'bytes per row', value: compressed.value ? 'not fixed' : fmt(bytesPerRow.value), tone: compressed.value ? 'dim' : '' },
  ]
  if (predicted.value == null) out.push({ label: 'predicted', value: 'none', tone: 'dim', note: why.value })
  else {
    const over = predicted.value > d.storage_bytes ? 'more than this laptop’s storage' : predicted.value > d.memory_bytes ? 'more than this laptop’s memory' : ''
    out.push({ label: 'predicted, bytes', value: fmt(predicted.value), tone: 'accent' })
    if (predicted.value >= 1000 || over) out.push({ label: 'about', value: prefixed(predicted.value), tone: over ? 'warn' : '', note: over })
  }
  if (measured.value != null) out.push({ label: 'measured, bytes', value: fmt(measured.value), note: format.value.file })
  else out.push({ label: 'measured', value: 'none', tone: 'dim', note: noFile.value })
  return out
})
const formatButtons = computed(() => Object.entries(FORMATS.value).map(([id, f]) => ({ id, label: f.label })))
const label = computed(() => `Size of the table: ${fmt(rows.value)} rows${predicted.value == null ? '' : ` × ${bytesPerRow.value} bytes = ${fmt(predicted.value)} bytes`}${measured.value == null ? '' : `; measured ${fmt(measured.value)} bytes`}`)
</script>

<template>
  <DemoFrame class="rtb" :ready="ready" instruction="Move the rows; pick the form the table is stored in.">
    <template #plot>
      <DemoPlot :box="box" :label="label">
        <g v-for="r in refs" :key="r.text">
          <line class="dm-ref" :x1="r.x" :x2="r.x" :y1="r.y + 4" :y2="box.h - M.b" />
          <text class="rtb-ref ixf-tl" :x="r.x - 5" :y="r.y" text-anchor="end">{{ r.text }}</text>
        </g>
        <g v-for="l in lanes" :key="l.name" :class="`rtb-${l.cls}`">
          <text class="ixf-label rtb-name" :x="M.l - 10" :y="l.y" text-anchor="end" dy="0.35em">{{ l.name }}</text>
          <template v-if="l.x1 != null">
            <rect class="rtb-bar" :x="M.l" :y="l.y - l.h / 2" :width="Math.max(0, l.x1 - M.l)" :height="l.h" />
            <line class="rtb-end" :x1="l.x1" :x2="l.x1" :y1="l.y - l.h / 2" :y2="l.y + l.h / 2" />
            <text class="ixf-label rtb-val" :class="{ inside: l.inside }" :x="l.tx" :y="l.y" :text-anchor="l.anchor" dy="0.35em">{{ l.text }}</text>
          </template>
          <text v-else class="ixf-tl rtb-none" :x="l.tx" :y="l.y" dy="0.35em">{{ l.cls === 'pred' ? why : noFile }}</text>
        </g>
        <rect class="ixf-frame" :x="M.l" :y="M.t" :width="pw" :height="ph" />
        <path class="ixf-minor" :d="ticks.minor" />
        <path class="ixf-ticks" :d="ticks.major" />
        <text v-for="t in ticks.labels" :key="t.text" class="ixf-tl" :x="t.x" :y="box.h - M.b + 17" text-anchor="middle">{{ t.text }}</text>
        <text class="ixf-label" :x="M.l + pw / 2" :y="box.h - 7" text-anchor="middle">size (each mark ten times the one before)</text>
      </DemoPlot>
    </template>

    <template #controls>
      <DemoSlider v-model="rowIndex" label="rows" :min="0" :max="stops.length - 1" :step="1" :text="fmt(rows)" />
      <DemoSlider v-model="bytesPerRow" label="bytes per row" :min="data?.bytes_per_row_min ?? 1" :max="data?.bytes_per_row_max ?? 64" :step="1" :text="compressed ? 'not fixed' : ''" :disabled="compressed" />
      <DemoButtons :buttons="formatButtons" :active="state.format" reset @press="pick" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with rtb-. */
.rtb-name { fill: var(--fg); }
.rtb-pred .rtb-bar { fill: color-mix(in srgb, var(--demo-c1) 55%, transparent); }
.rtb-pred .rtb-end { stroke: var(--demo-c1); stroke-width: 3; }
.rtb-meas .rtb-bar { fill: color-mix(in srgb, var(--demo-c2) 55%, transparent); }
.rtb-meas .rtb-end { stroke: var(--demo-c2); stroke-width: 3; }
.rtb-val { fill: var(--fg); }
.rtb-none { fill: var(--dim); }
.rtb-ref { fill: var(--dim); }
.rtb .demo-range:disabled { opacity: 0.35; cursor: default; }
</style>
