<!--
  VersionOnDate — what one line of environment.yml installs, by the day the
  environment is made: no version, a range, a pin.

    <VersionOnDate src="p12_releases" class="fig-fill mt-sm" />

  Props
    src      the data file: releases [[version, first upload, "YYYY-MM-DD"]…],
             lines (the three ways of writing the line), states (the dates
             offered as buttons: the first is the opening date, the last the
             day the list was read), read
    lines    other lines than the file's (each "- name" or "- name=version")
    syncId   a suffix for a second copy on one slide

  The rule shown: the newest release that the line allows and that exists on
  that date; "no release yet" when there is none. "=3.10" allows 3.10 and
  every 3.10.x; "=3.10.8" that version only; no "=" allows every release. A
  real solve also weighs the other packages of the environment, so this is the
  usual outcome, not a guarantee.

  Top: a time axis, a mark with its version at each release. Under it one row
  a line: along the axis, the version that line installs on each day. The
  vertical marker is the day the environment is made (drag it, or the slider);
  at the side the three versions on that day, in the accent where they differ
  from the opening date's. The slider goes from the opening date to the day
  the list was read; the axis starts with the month of the release that is
  the newest at the opening.

  Numbers checked (data2027/p12_releases.json, its `states`; brief P12, section 4):
    releases: 3.10.8 on 13 Nov 2025, 3.10.9 on 24 Apr 2026, 3.11.0 on 16 Jun,
      3.11.1 on 20 Jul, 3.11.2 on 17 Sep 2026
    1 December 2025: 3.10.8, 3.10.8, 3.10.8
    30 April 2026: 3.10.9, 3.10.9, 3.10.8
    10 June 2026 (the middle of the slider): 3.10.9, 3.10.9, 3.10.8
    17 December 2026: 3.11.2, 3.10.9, 3.10.8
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
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { monoWidth } from 'slidev-addon-course/lib/monoText.js'

const props = defineProps({
  src: { type: String, required: true },
  lines: { type: Array, default: null },
  syncId: { type: String, default: '' },
})

// ---- days: a date "YYYY-MM-DD" as a count of days ----
const DAY = 86400000
const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
const dayOf = (iso) => { const [y, m, d] = iso.split('-').map(Number); return Math.round(Date.UTC(y, m - 1, d) / DAY) }
const dateOf = (day) => new Date(day * DAY)
const words = (day) => { const d = dateOf(day); return `${d.getUTCDate()} ${MONTHS[d.getUTCMonth()]} ${d.getUTCFullYear()}` }
const monthStart = (day, add = 0) => { const d = dateOf(day); return Math.round(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + add, 1) / DAY) }

// ---- versions ----
const parts = (v) => v.split('.').map(Number)
function newer(a, b) {                                 // is version a newer than b
  const p = parts(a)
  const q = parts(b)
  for (let i = 0; i < Math.max(p.length, q.length); i++) if ((p[i] ?? 0) !== (q[i] ?? 0)) return (p[i] ?? 0) > (q[i] ?? 0)
  return false
}
const allows = (spec, v) => !spec || v === spec || v.startsWith(`${spec}.`)
const specOf = (line) => (line.includes('=') ? line.slice(line.lastIndexOf('=') + 1).trim() : '')

const data = useData(() => props.src)
const releases = computed(() => (data.value?.releases ?? []).map(([version, date]) => ({ version, day: dayOf(date) })).sort((a, b) => a.day - b.day))
const lineList = computed(() => props.lines ?? data.value?.lines ?? [])
const stops = computed(() => Object.keys(data.value?.states ?? {}).map(dayOf).sort((a, b) => a - b))
const ready = computed(() => releases.value.length > 0 && stops.value.length > 0 && lineList.value.length > 0)
const first = computed(() => stops.value[0])
const last = computed(() => stops.value[stops.value.length - 1])

// the state is the number of days after the opening date
const state = useDemoSync(`VersionOnDate${props.syncId}`, { days: 0 })
const day = computed(() => first.value + state.days)

function installs(line, on) {
  const spec = specOf(line)
  let best = null
  for (const r of releases.value) if (r.day <= on && allows(spec, r.version) && (!best || newer(r.version, best))) best = r.version
  return best
}
const NONE = 'no release yet'
const rows = computed(() => lineList.value.map((line) => {
  const now = installs(line, day.value)
  return { line, now, text: now ?? NONE, moved: now !== installs(line, first.value) }
}))

// ---- the drawing ----
const box = usePlotBox()
const CW = monoWidth(13.75)
const t0 = computed(() => {
  // from the day of the release that is the newest on the opening date
  const before = releases.value.filter((r) => r.day <= first.value)
  return before.length ? before[before.length - 1].day : first.value
})
const t1 = computed(() => monthStart(last.value, 1))
const L = computed(() => {
  const left = 4
  const right = box.w - 4
  const x = (d) => left + ((right - left) * (d - t0.value)) / (t1.value - t0.value)
  const n = lineList.value.length
  const axisY = 58
  const trackH = 24
  const rowH = Math.max(52, Math.min(70, (box.h - axisY - 30) / Math.max(1, n)))
  return { left, right, x, axisY, trackH, rowH, top: axisY + 34 }
})
const months = computed(() => {
  const out = []
  for (let d = monthStart(t0.value, monthStart(t0.value) < t0.value ? 1 : 0); d <= t1.value; d = monthStart(d, 1)) {
    const date = dateOf(d)
    const m = date.getUTCMonth()
    const x = L.value.x(d)
    out.push({ x, text: m % 3 === 0 ? `${MONTHS[m].slice(0, 3)} ${date.getUTCFullYear()}` : '', major: m % 3 === 0, anchor: x > L.value.right - 30 ? 'end' : x < L.value.left + 30 ? 'start' : 'middle' })
  }
  return out
})
// what the marks are: the package and the channel, from the address the list was read at
const source = computed(() => {
  const m = String(data.value?.source ?? '').match(/package\/([^/]+)\/([^/]+)/)
  return m ? `releases of ${m[2]} on ${m[1]}` : 'releases'
})
// the width of a version in the diagram's type, to know whether a stretch can carry it
const widthOf = (text) => [...text].reduce((w, c) => w + (/\d/.test(c) ? 8.1 : c === '.' ? 4 : 7), 0)
const marks = computed(() => releases.value.filter((r) => r.day >= t0.value && r.day <= t1.value).map((r) => {
  const x = L.value.x(r.day)
  const edge = x < L.value.left + widthOf(r.version) / 2
  return { ...r, x, tx: edge ? L.value.left - 3 : x, anchor: edge ? 'start' : 'middle' }
}))
// one row a line: the stretches of days over which it installs the same version
const tracks = computed(() => lineList.value.map((line, k) => {
  const y = L.value.top + k * L.value.rowH
  // from the first release of the list: what a line installed before it is not in the data
  const start = Math.max(t0.value, releases.value.length ? releases.value[0].day : t0.value)
  const cuts = [start, ...marks.value.map((m) => m.day).filter((d) => d > start), t1.value]
  const mx = L.value.x(day.value)
  const parts = []
  for (let i = 0; i < cuts.length - 1; i++) {
    const v = installs(line, cuts[i])
    const prev = parts[parts.length - 1]
    if (prev && prev.v === v) prev.to = cuts[i + 1]
    else parts.push({ v, from: cuts[i], to: cuts[i + 1] })
  }
  return {
    line,
    y,
    parts: parts.map((p) => {
      const x1 = L.value.x(p.from)
      const x2 = L.value.x(p.to)
      const text = p.v ?? NONE
      const half = widthOf(text) / 2
      const on = day.value >= p.from && day.value < p.to
      // the version in the middle of its stretch; beside the date's line where the line would cross it
      let mid = (x1 + x2) / 2
      let fits = x2 - x1 > 2 * half + 10
      if (fits && on && Math.abs(mx - mid) < half + 6) {
        if (mx + 8 + 2 * half <= x2 - 5) mid = mx + 8 + half
        else if (mx - 8 - 2 * half >= x1 + 5) mid = mx - 8 - half
        else fits = false
      }
      return { ...p, x1, w: x2 - x1, mid, text: fits ? text : '', on, none: p.v == null }
    }),
  }
}))
const markerX = computed(() => L.value.x(day.value))
const markerLeft = computed(() => markerX.value > box.w * 0.55)
function drag(p) {
  const d = Math.round(t0.value + ((p.x - L.value.left) * (t1.value - t0.value)) / (L.value.right - L.value.left))
  state.days = Math.max(0, Math.min(last.value - first.value, d - first.value))
}

const days = computed({ get: () => state.days, set: (v) => { state.days = v } })
const buttons = computed(() => stops.value.map((d) => ({ id: d - first.value, label: words(d) })))
const label = computed(() => (ready.value ? `On ${words(day.value)}: ${rows.value.map((r) => `${r.line} installs ${r.text}`).join('; ')}` : ''))
</script>

<template>
  <DemoFrame class="vod" :ready="ready" side="16.5rem" instruction="Drag the date; read what each line installs.">
    <template #plot>
      <DemoPlot :box="box" plain interactive :label="label" @press="drag" @drag="drag">
        <template v-if="box.w > 0">
          <!-- the day the environment is made: a line down the rows, under their text -->
          <line class="vod-marker-thin" :x1="markerX" :x2="markerX" :y1="L.axisY" :y2="box.h - 22" />
          <!-- the axis: months, and a mark at each release -->
          <line class="vod-axis" :x1="L.left" :x2="L.right" :y1="L.axisY" :y2="L.axisY" />
          <template v-for="m in months" :key="'m' + m.x">
            <line class="vod-axis" :x1="m.x" :x2="m.x" :y1="L.axisY" :y2="L.axisY + (m.major ? 7 : 4)" />
            <text v-if="m.text" class="vod-month dm-halo" :x="m.x" :y="L.axisY + 21" :text-anchor="m.anchor">{{ m.text }}</text>
          </template>
          <g v-for="m in marks" :key="m.version">
            <line class="vod-release" :x1="m.x" :x2="m.x" :y1="L.axisY - 16" :y2="L.axisY" />
            <circle class="vod-release-dot" :cx="m.x" :cy="L.axisY - 16" r="3.2" />
            <text class="vod-version" :x="m.tx" :y="L.axisY - 26" :text-anchor="m.anchor">{{ m.version }}</text>
          </g>
          <text class="vod-caption" :x="L.left" :y="12">{{ source }}</text>
          <!-- one row a line of environment.yml -->
          <g v-for="t in tracks" :key="t.line">
            <text class="vod-code dm-halo data-verbatim" :x="L.left" :y="t.y + 12" :textLength="t.line.length * CW">{{ t.line }}</text>
            <g v-for="p in t.parts" :key="p.from" :class="{ 'vod-on': p.on, 'vod-none': p.none }">
              <rect class="vod-part" :x="p.x1 + 1" :y="t.y + 19" :width="Math.max(1, p.w - 2)" :height="L.trackH" rx="4" />
              <text v-if="p.text" class="vod-part-text" :x="p.mid" :y="t.y + 19 + L.trackH / 2" text-anchor="middle" dominant-baseline="central">{{ p.text }}</text>
            </g>
          </g>
          <line v-for="t in tracks" :key="'k' + t.line" class="vod-marker" :x1="markerX" :x2="markerX" :y1="t.y + 16" :y2="t.y + 22 + L.trackH" />
          <circle class="vod-handle dm-grab" :cx="markerX" :cy="L.axisY" r="6" />
          <text class="vod-made" :x="markerX + (markerLeft ? -10 : 10)" :y="box.h - 6" :text-anchor="markerLeft ? 'end' : 'start'">environment made on {{ words(day) }}</text>
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoSlider v-model="days" label="date" :min="0" :max="last - first" :step="1" :text="words(day)" />
      <DemoButtons :buttons="buttons" :active="state.days" reset @press="(id) => (state.days = id)" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout>
        <template v-for="r in rows" :key="r.line">
          <div class="vod-row">
            <code class="vod-row-line data-verbatim">{{ r.line }}</code>
            <span class="vod-row-value" :class="{ 'vod-moved': r.moved }">{{ r.text }}</span>
          </div>
        </template>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.vod text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; }
.vod-axis { stroke: var(--fg-2); stroke-width: 1; }
.vod-month { fill: var(--dim); font-size: var(--fig-tick-label); }
.vod-caption { fill: var(--dim); font-size: var(--fig-tick-label); }
.vod-release { stroke: var(--fg-2); stroke-width: 1.2; }
.vod-release-dot { fill: var(--fg); stroke: var(--bg); stroke-width: 1.2; }
.vod-version { fill: var(--fg); font-size: var(--fig-tick-label); }
.vod text.vod-code { font-family: var(--font-mono); font-size: var(--fig-tick-label); letter-spacing: 0; white-space: pre; fill: var(--fg); }
.vod-part { fill: var(--panel); stroke: var(--hair-strong); stroke-width: 1; }
.vod-part-text { fill: var(--dim); font-size: var(--fig-tick-label); }
.vod-on .vod-part { stroke: var(--accent); fill: color-mix(in srgb, var(--accent) 16%, transparent); }
.vod-on .vod-part-text { fill: var(--accent); }
.vod-none .vod-part { stroke-dasharray: 3 3; fill: none; }
.vod-marker { stroke: var(--accent); stroke-width: 2; stroke-linecap: round; }
.vod-marker-thin { stroke: var(--accent); stroke-width: 1; opacity: 0.55; }
.vod-handle { fill: var(--accent); stroke: var(--bg); stroke-width: 1.5; }
.vod-made { fill: var(--accent); font-size: var(--fig-tick-label); }

.vod-row { display: flex; flex-direction: column; margin-bottom: 0.35rem; min-width: 0; }
.vod-row-line { font-family: var(--font-mono); font-size: 0.85rem; line-height: 1.25; color: var(--dim); background: none; border: none; padding: 0; white-space: nowrap; }
.vod-row-value { color: var(--fg); white-space: nowrap; }
.vod-row-value.vod-moved { color: var(--accent); }
</style>
