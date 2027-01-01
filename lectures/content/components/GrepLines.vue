<!--
  GrepLines — a few lines of a file, as they are, and a pattern: the lines
  `grep` passes on are lit, the matched text in the accent; the command and
  the count it prints on the whole file stand above them.

    <GrepLines src="p3_grep" class="fig-fill mt-sm" />

  Props
    src     the data file: lines [{ n, text }], n the line's number in the
            file; presets [{ label, pattern, invert, command, prints, lit,
            count_twelve, count_file }] (p3_grep.json)
    preset  the label of the pattern lit at the opening (default: none)
    syncId  a suffix for a second copy on one demo slide

  Draws each line in monospace under its number in the file. A line longer
  than the row is cut inside its quoted request, after the method, with "…":
  the host, the time, the method, the status and the size stay whole. With a
  pattern chosen, the lines grep passes on keep their colour and get a band;
  the others go to --dim. The matched text is in the accent; under `-v`, the
  text that drops a line is in --c2. The lines and the command are the file's
  and the terminal's own characters (class `data-verbatim`).

  Numbers checked (p3_grep.json; slides 30, 32, 33 and 45 of week 3):
    404              lines 51 (the status) and 281 (inside the size 4045):
                     2 here, grep -c 404 prints 16045
    " 404            line 51: 1 here, 10845 in the file
    13/Jul/1995:09   lines 936 332, 936 360, 939 693: 3 here, 14926
    -v GET           lines 1079 (HEAD), 1 421 675 (no method), 1 891 715
                     (the piece alyssa.p): 3 here, 4069
    two of the eleven requests end in "-" (lines 51 and 1 421 675)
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
import { monoWidth } from 'slidev-addon-course/lib/monoText.js'

const props = defineProps({
  src: { type: String, required: true },
  preset: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const lines = computed(() => data.value?.lines ?? [])
const presets = computed(() => data.value?.presets ?? [])
const ready = computed(() => lines.value.length > 0)

const state = useDemoSync(`GrepLines${props.syncId}`, { preset: props.preset })
const chosen = computed(() => presets.value.find((p) => p.label === state.preset) ?? null)
const buttons = computed(() => presets.value.map((p, i) => ({ id: `p${i}`, label: p.label })))
const active = computed(() => { const i = presets.value.indexOf(chosen.value); return i < 0 ? null : `p${i}` })
function press(id) { state.preset = presets.value[Number(id.slice(1))].label }

// ---- one line: where the pattern stands, and what is left when it is cut ------------------------
const box = usePlotBox()
const CW = monoWidth(13.75)
const NUM = 56                                          // the column of line numbers
const X0 = NUM + 10
const cap = computed(() => Math.max(20, Math.floor((box.w - X0 - 3) / CW)))

function found(text, pattern) {
  const hit = new Array(text.length).fill(false)
  if (!pattern) return hit
  for (let k = text.indexOf(pattern); k >= 0; k = text.indexOf(pattern, k + pattern.length)) hit.fill(true, k, k + pattern.length)
  return hit
}
// the part left out: inside the request, after its first word; never more than the request holds
function cutOf(text, room) {
  if (text.length <= room) return null
  const q1 = text.indexOf('"')
  const q2 = text.lastIndexOf('"')
  const over = text.length - room + 1                   // one place goes to the "…"
  if (q1 < 0 || q2 <= q1) return [room - 1, text.length]
  const body = text.slice(q1 + 1, q2)
  const word = body.indexOf(' ')
  const keep = q1 + 1 + (word < 0 ? Math.min(4, body.length) : word + 1)
  return [Math.max(keep, q2 - over), q2]
}
function pieces(text, hit, room) {
  const cut = cutOf(text, room)
  const out = []
  const push = (t, on, dots) => {
    const last = out[out.length - 1]
    if (last && !dots && !last.cut && last.on === on) last.t += t
    else out.push({ t, on, cut: dots })
  }
  for (let k = 0; k < text.length; k++) {
    if (cut && k === cut[0]) { push('…', hit.slice(cut[0], cut[1]).some(Boolean), true); k = cut[1] - 1; continue }
    push(text[k], hit[k], false)
  }
  return out
}

const rows = computed(() => {
  const p = chosen.value
  const n = lines.value.length
  const head = 44                                        // the command and what it prints
  const rowH = Math.max(15, Math.min(23, (box.h - head - 4) / Math.max(1, n)))
  const top = head + Math.max(0, (box.h - head - n * rowH) / 2)
  return lines.value.map((l, i) => {
    const lit = !!p && p.lit.includes(l.n)
    const parts = pieces(l.text, found(l.text, p?.pattern), cap.value)
    return {
      n: l.n,
      num: fmt(l.n),
      y: top + (i + 0.5) * rowH,
      h: rowH,
      lit,
      off: !!p && !lit,
      parts,
      len: parts.reduce((s, q) => s + q.t.length, 0),
    }
  })
})
const marks = computed(() => (chosen.value?.invert ? 'gl-drop' : 'gl-hit'))
const readout = computed(() => {
  const p = chosen.value
  return [
    { label: 'lit here', value: p ? `${fmt(p.count_twelve)} of ${fmt(lines.value.length)}` : '–', tone: p ? 'accent' : 'dim' },
    { label: 'whole file', value: p ? fmt(p.count_file) : '–', tone: p ? null : 'dim' },
  ]
})
const label = computed(() => (chosen.value
  ? `${chosen.value.command}: ${chosen.value.count_twelve} of the ${lines.value.length} lines shown, ${chosen.value.count_file} in the whole file`
  : `${lines.value.length} lines of the file, no pattern chosen`))
</script>

<template>
  <DemoFrame class="gl" :ready="ready" side="9rem" instruction="Pick a pattern; count the lit lines, then read the number.">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <g class="gl-text data-verbatim">
          <text class="gl-cmd" :x="2" :y="13" :textLength="(2 + (chosen ? chosen.command.length : 0)) * CW"><tspan class="gl-quiet">$ </tspan>{{ chosen ? chosen.command : '' }}</text>
          <text v-if="chosen" class="gl-cmd gl-out" :x="2" :y="32" :textLength="chosen.prints.length * CW">{{ chosen.prints }}</text>
          <g v-for="r in rows" :key="r.n" :class="{ 'gl-lit': r.lit, 'gl-off': r.off }">
            <rect v-if="r.lit" class="gl-band" :x="1" :y="r.y - r.h / 2 + 1" :width="Math.max(0, box.w - 2)" :height="r.h - 2" rx="3" />
            <text class="gl-line" :class="marks" :x="X0" :y="r.y" :textLength="r.len * CW" dominant-baseline="central"><tspan v-for="(q, j) in r.parts" :key="j" :class="{ 'gl-on': q.on, 'gl-dots': q.cut }">{{ q.t }}</tspan></text>
          </g>
        </g>
        <text v-if="chosen" class="gl-note" :x="2 + (chosen.prints.length + 1.5) * CW" :y="32">lines in the whole file</text>
        <text v-for="r in rows" :key="'n' + r.n" class="gl-num" :class="{ 'gl-num-lit': r.lit }" :x="NUM" :y="r.y" text-anchor="end" dominant-baseline="central">{{ r.num }}</text>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="buttons" :active="active" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.gl-text text { font-family: var(--font-mono); font-size: var(--fig-tick-label); letter-spacing: 0; white-space: pre; }
.gl-cmd { fill: var(--fg); }
.gl-quiet { fill: var(--dim); }
.gl-out { fill: var(--demo-c1); }
.gl-note { font-family: var(--font-sans); font-size: var(--fig-tick-label); fill: var(--dim); }
.gl-line { fill: var(--fg); }
.gl-off .gl-line { fill: var(--dim); }
.gl-dots { fill: var(--dim); }
.gl-lit .gl-hit .gl-on { fill: var(--demo-c1); }
.gl-off .gl-drop .gl-on { fill: var(--demo-c2); }
.gl-band { fill: color-mix(in srgb, var(--demo-c1) 13%, transparent); stroke: none; }
.gl-num { fill: var(--dim); font-size: var(--fig-tick-label); }
.gl-num-lit { fill: var(--demo-c1); }
.gl :deep(.demo-btn) { white-space: pre; }
</style>
