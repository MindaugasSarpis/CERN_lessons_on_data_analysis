<!--
  PipeStages — a pipeline as a row of stages over a file: under each stage the
  number of lines that leave it, and for the stage chosen its first lines in
  and its first lines out.

    <PipeStages src="p3_pipe" keyname="hour_of_day" stage="uniq -c" class="fig-fill mt-sm" />
    <PipeStages src="p3_pipe" keyname="day_hour" stage="sort -n" zone-switch class="fig-fill mt-sm" />

  Props
    src         the data file (p3_pipe.json): file { requests, lines_read,
                piece, piece_bytes }; keys.<key> { command, piece_key,
                with_sort, without_sort }, each { stages, rows,
                last_after_sort_n }; utc.<key> { stages, rows,
                last_after_sort_n }; a stage is { stage, lines_in, lines_out,
                first_in, first_out }
    keyname     the key counted by at the opening: "hour_of_day", "day_hour", "day"
    stage       the stage chosen at the opening, by its name in the data
    sort        false: the opening state leaves `sort` out
    zoneSwitch  the switch "as written / UTC" in place of the switch for `sort`
    zone        "written" or "utc" at the opening
    zoneStage   the stage chosen when "UTC" is pressed (as "+4 h"); unset: the
                stage chosen stays
    syncId      a suffix for a second copy on one demo slide

  Every line and every count is the data script's: the component cuts nothing
  and counts nothing. Without `sort` the box of `sort` is drawn in --dim and
  passed by. In UTC the data has one stage more, "+4 h": a program between
  the two cuts that adds 4 hours to each time and passes on no line without
  one; it is drawn dashed. Lines are the file's own characters (class
  `data-verbatim`, the padding of `uniq -c` kept); a whole log line that does
  not fit is cut after its field 4 with "…". The row the piece of a line
  becomes is in --warn.

  Numbers checked (p3_pipe.json; slides 37 to 42 of week 3):
    hour of the day   1 891 715 lines out of the file, of each cut and of sort;
                      25 out of uniq -c and sort -n; 1 out of tail -n 1:
                      "122479 14". uniq -c gives "62450 00", "53066 01", "45297 02";
                      sort -n gives "1 alyssa.p", then "31919 05"
      without sort    663 rows, the first "3565 00", the last after sort -n "14926 09"
    day and hour      663 rows; sort -n gives "1 lyssa.p", "316 18/Jul/1995:04";
                      the last "14926 13/Jul/1995:09"
      UTC             1 891 714 lines out of "+4 h"; 662 rows; "316 18/Jul/1995:08";
                      the last "14926 13/Jul/1995:13"
    day               29 rows, "134203 13"; UTC 28 rows, "137071 13"
    hour of the day, UTC   24 rows, "122479 18"
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { monoWidth, cutEnd, cutField } from 'slidev-addon-course/lib/monoText.js'

const props = defineProps({
  src: { type: String, required: true },
  keyname: { type: String, default: 'hour_of_day' },
  stage: { type: String, default: 'uniq -c' },
  sort: { type: Boolean, default: true },
  zoneSwitch: { type: Boolean, default: false },
  zone: { type: String, default: 'written' },
  zoneStage: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const KEY_WORDS = { hour_of_day: 'hour of the day', day_hour: 'day and hour', day: 'day' }
const KEY_STAGE = '$key'                              // the stage that cuts the key: its name changes with the key

const data = useData(() => props.src)
const ready = computed(() => !!data.value?.keys?.[props.keyname])
const state = useDemoSync(`PipeStages${props.syncId}`, {
  key: props.keyname,
  stage: props.stage,
  sort: props.sort,
  zone: props.zone === 'utc' ? 'utc' : 'written',
})

const entry = computed(() => data.value?.keys?.[state.key] ?? null)
const utc = computed(() => props.zoneSwitch && state.zone === 'utc')
const sorted = computed(() => props.zoneSwitch || state.sort)
const run = computed(() => {
  if (!entry.value) return null
  if (utc.value) return data.value.utc?.[state.key] ?? null
  return sorted.value ? entry.value.with_sort : entry.value.without_sort
})
// the boxes drawn: the stages of the run, and `sort` passed by when it is left out
const boxes = computed(() => {
  const list = (run.value?.stages ?? []).map((s, i) => ({ ...s, id: `stage-${i}`, name: s.stage === entry.value.command ? KEY_STAGE : s.stage }))
  if (!sorted.value) {
    const at = list.findIndex((s) => s.stage === 'uniq -c')
    list.splice(at < 0 ? list.length : at, 0, { stage: 'sort', name: 'sort', skipped: true })
  }
  return list
})
const chosen = computed(() => {
  const live = boxes.value.filter((b) => !b.skipped)
  return live.find((b) => b.name === state.stage || b.stage === state.stage) ?? live.find((b) => b.stage === 'uniq -c') ?? live[0] ?? null
})
function pick(b) { state.stage = b.name }
function setKey(id) {
  if (chosen.value?.name === KEY_STAGE) state.stage = KEY_STAGE
  state.key = id
}
function setSort(on) {
  if (!on && chosen.value?.stage === 'sort') state.stage = 'uniq -c'
  state.sort = on
}
function setZone(z) {
  if (z !== 'utc' && chosen.value?.program) state.stage = "cut -d' ' -f4"
  if (z === 'utc' && props.zoneStage) state.stage = props.zoneStage
  state.zone = z
}

const keyButtons = computed(() => Object.keys(data.value?.keys ?? {})
  .sort((a, b) => Object.keys(KEY_WORDS).indexOf(a) - Object.keys(KEY_WORDS).indexOf(b))
  .map((id) => ({ id, label: KEY_WORDS[id] ?? id })))
const sortButtons = [{ id: 'on', label: 'with sort' }, { id: 'off', label: 'without sort' }]
const zoneButtons = [{ id: 'written', label: 'as written' }, { id: 'utc', label: 'UTC' }]

// ---- the drawing ---------------------------------------------------------------------------------
const box = usePlotBox()
const CW = monoWidth(13.75)
const BOX_H = 26
const row = computed(() => {
  const list = boxes.value
  const n = list.length || 1
  const chars = list.reduce((t, b) => t + b.stage.length, 0)
  const gap = Math.max(5, Math.min(14, (box.w - 2 - chars * CW - n * 8) / Math.max(1, n - 1)))
  const pad = Math.max(2.5, Math.min(9, (box.w - 2 - chars * CW - (n - 1) * gap) / (2 * n)))
  let x = 1
  return list.map((b) => {
    const w = b.stage.length * CW + 2 * pad
    const out = { ...b, x, w, mid: x + w / 2, on: !b.skipped && b.id === chosen.value?.id }
    x += w + gap
    return out
  })
})
const links = computed(() => row.value.slice(1).map((b, i) => {
  const a = row.value[i]
  return { key: i, x1: a.x + a.w + 1, x2: b.x - 1, skipped: b.skipped || a.skipped }
}))

const piece = computed(() => data.value?.file?.piece ?? '')
const pieceKey = computed(() => entry.value?.piece_key ?? '')
const isPiece = (line) => {
  const t = String(line).trim()
  return t === piece.value || t === pieceKey.value || t === `1 ${pieceKey.value}`
}
const isLogLine = (line) => String(line).split(' ').length > 4
const cols = computed(() => {
  const s = chosen.value
  if (!s) return []
  const W = box.w - 2
  const GAP = 22
  const len = (list) => Math.max(1, ...list.map((l) => l.length))
  const make = (title, list, x, room) => {
    const places = Math.max(8, Math.floor(room / CW))
    return {
      title,
      x,
      lines: list.map((l) => {
        const parts = isLogLine(l) && l.length > places && places < 60 ? cutField(l, places, 4) : cutEnd(l, places)
        return { parts, len: parts.reduce((t, q) => t + q.t.length, 0), warn: isPiece(l) }
      }),
    }
  }
  const some = (list, all, way) => (list.length < all ? `first ${fmt(list.length)} of ${fmt(all)} lines ${way}` : `the ${fmt(all)} lines ${way}`)
  const outTitle = s.lines_out === 1 ? 'the line out' : some(s.first_out, s.lines_out, 'out')
  const some0 = `first ${fmt(s.first_out.length)} of ${fmt(s.lines_out)} lines of the file`
  if (!s.first_in) return [make(some0, s.first_out, 1, W)]
  const inTitle = some(s.first_in, s.lines_in, 'in')
  const needIn = len(s.first_in) * CW
  const needOut = len(s.first_out) * CW
  const half = (W - GAP) / 2
  let wOut = Math.max(Math.min(needOut, half), outTitle.length * 6.9)   // never narrower than its own title
  let wIn = W - GAP - wOut
  if (needIn <= half) { wIn = half; wOut = half }             // both fit a half: two equal columns
  return [make(inTitle, s.first_in, 1, wIn), make(outTitle, s.first_out, 1 + wIn + GAP, wOut)]
})
const lay = computed(() => {
  const top = BOX_H + 26                                // the boxes and the counts under them
  const head = 20
  const lines = Math.max(1, ...cols.value.map((c) => c.lines.length))
  const rowH = Math.max(14, Math.min(27, (box.h - top - head - 14) / 8))
  const y0 = top + Math.max(10, Math.min(26, (box.h - top - head - 8 * rowH) / 2))
  return { top, y0, head, rowH, lines }
})

const readout = computed(() => {
  const f = data.value?.file
  const r = run.value
  if (!f || !r) return { rows: [], last: '', note: '' }
  const last = r.last_after_sort_n
  const out = [
    { label: 'requests in the file', value: fmt(f.requests) },
    { label: 'and a broken last line', value: fmt(f.piece_bytes), unit: 'bytes' },
    { label: 'rows of the tally', value: fmt(r.rows), tone: 'accent' },
  ]
  const note = !sorted.value ? 'uniq -c counts runs of equal neighbours' : utc.value ? data.value.utc?.caption ?? '' : ''
  return { rows: out, last: `${last[0]} ${last[1]}`, note }
})
const label = computed(() => (chosen.value
  ? `The pipeline counted by ${KEY_WORDS[state.key] ?? state.key}; ${chosen.value.stage}: ${chosen.value.lines_out} lines out`
  : 'The pipeline'))
</script>

<template>
  <DemoFrame class="pstage" :ready="ready" side="13rem" instruction="Click a stage: its first lines in, its first lines out.">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <line v-for="l in links" :key="'l' + l.key" class="pstage-link" :class="{ 'pstage-skipped': l.skipped }" :x1="l.x1" :x2="l.x2" :y1="1 + BOX_H / 2" :y2="1 + BOX_H / 2" />
        <g class="data-verbatim">
          <g
            v-for="b in row"
            :key="b.stage"
            class="pstage-stage"
            :class="{ 'pstage-on': b.on, 'pstage-skipped': b.skipped, 'pstage-program': b.program }"
            :data-demo-button="b.skipped ? null : b.id"
            @pointerdown.stop
            @click="b.skipped ? null : pick(b)"
          >
            <rect class="pstage-box" :x="b.x" :y="1" :width="b.w" :height="BOX_H" rx="4" />
            <text class="pstage-cmd" :x="b.mid" :y="1 + BOX_H / 2" :textLength="b.stage.length * CW" text-anchor="middle" dominant-baseline="central">{{ b.stage }}</text>
          </g>
        </g>
        <template v-for="b in row" :key="'n' + b.stage">
          <text v-if="!b.skipped" class="pstage-count" :class="{ 'pstage-count-on': b.on }" :x="b.mid" :y="BOX_H + 18" text-anchor="middle">{{ fmt(b.lines_out) }}</text>
        </template>
        <g v-for="(c, k) in cols" :key="k">
          <text class="pstage-title" :x="c.x" :y="lay.y0 + 4">{{ c.title }}</text>
          <g class="data-verbatim">
            <text v-for="(l, i) in c.lines" :key="i" class="pstage-line" :class="{ 'pstage-warn': l.warn }" :textLength="l.len * CW" :x="c.x" :y="lay.y0 + lay.head + (i + 0.5) * lay.rowH" dominant-baseline="central"><tspan v-for="(q, j) in l.parts" :key="j" :class="{ 'pstage-dots': q.cut }">{{ q.t }}</tspan></text>
          </g>
        </g>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons label="count by" :buttons="keyButtons" :active="state.key" @press="setKey" />
      <DemoButtons v-if="zoneSwitch" label="the clock" :buttons="zoneButtons" :active="utc ? 'utc' : 'written'" reset @press="setZone" @reset="state.$reset()" />
      <DemoButtons v-else :buttons="sortButtons" :active="state.sort ? 'on' : 'off'" reset @press="(id) => setSort(id === 'on')" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout.rows">
        <div class="pstage-cell">
          <div class="pstage-cell-label">the last row after <code>sort -n</code></div>
          <div class="pstage-last data-verbatim">{{ readout.last }}</div>
        </div>
        <div v-if="readout.note" class="pstage-note">{{ readout.note }}</div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.pstage-stage { cursor: pointer; }
.pstage-stage.pstage-skipped { cursor: default; }
.pstage-box { fill: var(--panel); stroke: var(--hair-strong); stroke-width: 1.2; }
.pstage-cmd { font-family: var(--font-mono); font-size: var(--fig-tick-label); letter-spacing: 0; white-space: pre; fill: var(--fg); }
.pstage-stage:hover .pstage-box { stroke: var(--demo-c1); }
.pstage-on .pstage-box { stroke: var(--demo-c1); fill: color-mix(in srgb, var(--demo-c1) 16%, transparent); }
.pstage-on .pstage-cmd { fill: var(--demo-c1); }
.pstage-program .pstage-box { stroke-dasharray: 4 3; }
.pstage-skipped .pstage-box { stroke: var(--hair); stroke-dasharray: 3 3; fill: none; }
.pstage-skipped .pstage-cmd { fill: var(--dim); }
.pstage-link { stroke: var(--dim); stroke-width: 1.2; }
.pstage-link.pstage-skipped { stroke-dasharray: 2 2; }
.pstage-count { fill: var(--fg); font-size: var(--fig-tick-label); }
.pstage-count-on { fill: var(--demo-c1); }
.pstage-title { font-family: var(--font-sans); font-size: var(--fig-tick-label); fill: var(--dim); }
.pstage-line { font-family: var(--font-mono); font-size: var(--fig-tick-label); letter-spacing: 0; white-space: pre; fill: var(--fg); }
.pstage-line.pstage-warn { fill: var(--warn); }
.pstage-dots { fill: var(--dim); }
.pstage-cell { display: flex; flex-direction: column; margin-top: 0.2rem; min-width: 0; }
.pstage-cell-label { color: var(--dim); font-size: 0.85rem; line-height: 1.25; }
.pstage-cell-label code { font-family: var(--font-mono); font-size: inherit; color: var(--fg-2); background: none; border: none; padding: 0; }
.pstage-note { color: var(--dim); font-size: 0.85rem; line-height: 1.25; margin-top: 0.25rem; }
.pstage-last { font-family: var(--font-mono); font-size: 0.9rem; line-height: 1.3; color: var(--fg); white-space: nowrap; }
</style>
