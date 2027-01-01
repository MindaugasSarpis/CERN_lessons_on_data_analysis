<!--
  RateFunnel — the crossings a second at each stage of a trigger, as bars on a
  logarithmic axis: the bunch crossings, what goes on after the first level,
  what is stored.

    <RateFunnel src="p13_trigger_rates" class="fig-fill mt-sm" />
    <RateFunnel src="p13_trigger_rates" experiment="lhcb" bytes class="fig-fill mt-sm" />

  Props
    src         the data file (data2027/<src>.json, written by
                figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py; each
                number there with its source and the quoted line): experiments
                ({ id, name, in_hz, first_level_hz, keep_first,
                first_level_time_us, first_level_time_text, stored_hz; for
                experiment with bytes: bytes_in_per_s, bytes_in_label,
                bytes_stored_per_s, bytes_stored_source, disk_bytes }),
                slider_stops, axis_hz
    experiment  the experiment shown first (its id); unset: the first in the
                file, LHCb since 31 Dec 2026 (it was ATLAS; experiment="atlas"
                still opens on ATLAS). The buttons follow the file's order:
                LHCb, ATLAS, CMS.
    bytes       (added 31 Dec 2026, off by default) the bytes a second for
                every experiment the file gives them for: under each bar, and
                in the readout in place of "the next level keeps" and
                "stored". Off: bytes only for an experiment without a stored
                rate in crossings (LHCb), as before.
    syncId      a suffix for a second copy on one slide

  Controls. A button per experiment sets the slider to that experiment's own
  first level. The slider "the first level keeps 1 in …" runs over the file's
  stops (10 to 10 000). "reset": the first experiment at its own value.

  What is computed. go on = crossings ÷ the slider's number (at an
  experiment's own stop: its published rate). With a published stored rate:
  the next level keeps 1 in (go on ÷ stored), so that the same rate is stored,
  and overall 1 in (crossings ÷ stored). An experiment whose stored rate in
  crossings a second is not published (LHCb) gets no third bar; its file
  gives bytes: read out, go on = read out ÷ the slider's number, the seconds
  that fill the file's disk, and the bytes stored a second with their source.
  With `bytes`, ATLAS and CMS get the same bytes: all crossings at the
  published event size, go on = that ÷ the slider's number, the disk, and
  the bytes stored. No chip is named here.

  Numbers checked (data2027/p13_trigger_rates.json; p13.json atlas_*, cms_*,
  lhcb_*)
    ATLAS   40 MHz · 100 kHz, 1 in 400 · 3 kHz, 1 in 33 · overall 1 in 13 333;
            each decision: below 2.5 µs
            at 1 in 40: 1 MHz go on, the next level 1 in 333
            at 1 in 10: 4 MHz, 1 in 1333 · at 1 in 10 000: 4 kHz, 1 in 1.3
    CMS     40 MHz · 110 kHz, 1 in 364 · 5 kHz, 1 in 22 · overall 1 in 8000;
            about 4 µs; at 1 in 10 000: 4 kHz go on, fewer than the 5 kHz
            stored today, so all of them are stored
    LHCb    30 MHz · 1 MHz, 1 in 30; 5 TB a second read out, 167 GB go on,
            a 1 TB disk full after 6 s; about 10 GB a second stored
            at 1 in 60: 500 kHz, 83 GB, 12 s · at 1 in 10: 3 MHz, 500 GB, 2 s ·
            at 1 in 10 000: 3 kHz, 500 MB, 33 min
    bytes   ATLAS 120 TB a second (40 MHz × 3.0 MB), 300 GB go on, 1 TB disk
            in 3.3 s, about 6 GB a second stored (ATLAS Run 3, Figure 1) ·
            CMS 64 TB (40 MHz × 1.6 MB), 176 GB go on, 5.7 s, about 5.6 GB
            stored (5 kHz × 1.6 MB × 0.70, its compression)
-->
<script setup>
import { computed } from 'vue'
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
  experiment: { type: String, default: '' },
  bytes: { type: Boolean, default: false },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => (data.value?.experiments?.length ?? 0) > 0 && (data.value?.slider_stops?.length ?? 0) > 1)
const stops = computed(() => data.value?.slider_stops ?? [])
// keep: the slider's number; null = the experiment's own first level
const state = useDemoSync(`RateFunnel${props.syncId}`, { exp: props.experiment, keep: null })
const E = computed(() => data.value.experiments.find((e) => e.id === state.exp) ?? data.value.experiments[0])
const nearestStop = (v) => stops.value.reduce((a, s) => (Math.abs(Math.log(s / v)) < Math.abs(Math.log(a / v)) ? s : a), stops.value[0])
const own = computed(() => nearestStop(E.value.keep_first))
const keep = computed(() => (state.keep == null ? own.value : nearestStop(state.keep)))
const k = computed({
  get: () => Math.max(0, stops.value.indexOf(keep.value)),
  set: (v) => { state.keep = stops.value[Math.min(stops.value.length - 1, Math.max(0, Math.round(v)))] },
})

// ---- the stages ----
const S = computed(() => {
  const e = E.value
  const after = keep.value === own.value ? e.first_level_hz : e.in_hz / keep.value
  const out = { in: e.in_hz, after, first: keep.value === own.value ? e.keep_first : keep.value }
  if (e.stored_hz != null) {
    out.all = after <= e.stored_hz                    // fewer go on than are stored today: all are stored
    out.stored = out.all ? after : e.stored_hz
    out.second = after / out.stored
    out.overall = e.in_hz / out.stored
  }
  if (e.bytes_in_per_s != null && (props.bytes || e.stored_hz == null)) {
    out.bytesIn = e.bytes_in_per_s
    out.bytesOn = e.bytes_in_per_s / keep.value
    out.fill = e.disk_bytes / out.bytesOn
  }
  return out
})

// ---- how the numbers are written ----
const sig = (v, n) => Number(v.toPrecision(n))
const rate = (hz) => (hz >= 1e6 ? fmt(sig(hz / 1e6, 3), { unit: 'MHz' }) : hz >= 1e3 ? fmt(sig(hz / 1e3, 3), { unit: 'kHz' }) : fmt(sig(hz, 3), { unit: 'Hz' }))
const oneIn = (x) => `1 in ${x >= 10 ? fmt(Math.round(x)) : fmt(x, { digits: 1 })}`
const bytes = (b) => (b >= 1e12 ? fmt(sig(b / 1e12, 3), { unit: 'TB' }) : b >= 1e9 ? fmt(sig(b / 1e9, 3), { unit: 'GB' }) : fmt(sig(b / 1e6, 3), { unit: 'MB' }))
const seconds = (s) => (s < 100 ? fmt(sig(s, 2), { unit: 's' }) : fmt(Math.round(s / 60), { unit: 'min' }))

// ---- the bars ----
const box = usePlotBox()
const ax = useAxis(() => {
  const [lo, hi] = data.value?.axis_hz ?? [1, 1e8]
  return {
    x: { min: lo, max: hi, log: true, label: 'crossings a second' },
    y: { min: 0, max: 1, ticks: [], label: false },
    margin: { l: 200, r: 16, t: 10 },
  }
}, box)
const CHW = 8.3                                       // the width of a character at 15.625 px, Figure Serif
const rows = computed(() => {
  const A = ax.value
  const e = E.value
  const s = S.value
  const list = [
    { name: 'bunch crossings', hz: s.in, text: rate(s.in), sub: s.bytesIn ? `${bytes(s.bytesIn)} a second` : '' },
    {
      name: 'after the first level', hz: s.after, text: `${rate(s.after)} · ${oneIn(s.first)}`,
      sub: s.bytesOn ? `${bytes(s.bytesOn)} a second` : e.first_level_time_us != null ? `each decision: ${e.first_level_time_text}` : '',
    },
    s.stored != null
      ? { name: 'stored', hz: s.stored, text: `${rate(s.stored)} · ${s.all ? 'all of them' : oneIn(s.second)}`, sub: s.bytesIn != null && e.bytes_stored_per_s ? `about ${bytes(e.bytes_stored_per_s)} a second` : '' }
      : { name: 'stored', hz: null, text: e.bytes_stored_per_s ? `about ${bytes(e.bytes_stored_per_s)} a second` : '', sub: '' },
  ]
  const band = A.box.h / list.length
  const barH = Math.min(34, band * 0.42)
  return list.map((r, n) => {
    const y = A.box.t + (n + 0.5) * band
    const x1 = r.hz ? A.x(r.hz) : A.box.l
    const w = r.text.length * CHW
    const inside = r.hz != null && x1 + 8 + w > A.box.r - 4
    return { ...r, y, x1, barH, inside, tx: inside ? x1 - 8 : x1 + 8, anchor: inside ? 'end' : 'start' }
  })
})

// ---- controls and readout ----
const buttons = computed(() => (data.value?.experiments ?? []).map((e) => ({ id: e.id, label: e.name })))
function press(id) { state.exp = id; state.keep = null }
const readout = computed(() => {
  const e = E.value
  const s = S.value
  const out = [{ label: 'crossings that go on', value: rate(s.after) }]
  if (s.stored != null && s.bytesIn == null) {
    out.push({ label: 'the next level keeps', value: s.all ? 'all of them' : oneIn(s.second) })
    out.push({ label: 'stored', value: rate(s.stored) })
  }
  if (s.stored != null) out.push({ label: 'kept overall', value: oneIn(s.overall), tone: 'accent' })
  if (s.bytesIn != null) {
    out.push({ label: e.bytes_in_label ?? 'read out a second', value: bytes(s.bytesIn) })
    out.push({ label: 'go on a second', value: bytes(s.bytesOn), tone: 'accent' })
    out.push({ label: `a ${bytes(e.disk_bytes)} disk is full in`, value: seconds(s.fill) })
    if (e.bytes_stored_per_s) out.push({ label: 'stored a second', value: `about ${bytes(e.bytes_stored_per_s)}`, note: e.bytes_stored_source })
  }
  return out
})
const label = computed(() => (ready.value ? `${E.value.name}: ${rows.value.map((r) => `${r.name} ${r.text}`).join('; ')}` : ''))
</script>

<template>
  <DemoFrame class="rfn" :ready="ready" instruction="Press an experiment, then loosen or tighten its first level.">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label">
        <template v-if="ax.ready && ready">
          <g v-for="r in rows" :key="r.name">
            <rect v-if="r.hz != null && r.x1 - ax.box.l > 0.5" class="rfn-bar" :x="ax.box.l" :y="r.y - r.barH / 2" :width="r.x1 - ax.box.l" :height="r.barH" />
            <text class="ixf-label rfn-val" :class="{ inside: r.inside, none: r.hz == null }" :x="r.tx" :y="r.y" :text-anchor="r.anchor" dy="0.35em">{{ r.text }}</text>
            <text class="ixf-label rfn-name" :x="ax.box.l - 10" :y="r.sub ? r.y - 9 : r.y" text-anchor="end" dy="0.35em">{{ r.name }}</text>
            <text v-if="r.sub" class="ixf-tl rfn-sub" :x="ax.box.l - 10" :y="r.y + 9" text-anchor="end" dy="0.35em">{{ r.sub }}</text>
          </g>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>
    </template>

    <template #controls>
      <DemoButtons :buttons="buttons" :active="state.exp" @press="press" />
      <DemoSlider v-if="ready" v-model="k" label="the first level keeps" :min="0" :max="stops.length - 1" :step="1" :text="`1 in ${fmt(keep)}`" />
      <DemoButtons reset @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: the marks are drawn inside DemoPlot. Every class starts with rfn-. */
.rfn-bar { fill: var(--demo-c1); }
.rfn-val { fill: var(--fg); }
.rfn-val.inside { fill: var(--bg); }
.rfn-val.none { fill: var(--fg-2); }
.rfn-name { fill: var(--fg); }
.rfn-sub { fill: var(--dim); }
</style>
