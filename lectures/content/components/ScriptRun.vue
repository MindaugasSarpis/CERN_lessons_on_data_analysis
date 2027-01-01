<!--
  ScriptRun — a shell script as a listing, run line by line: beside each line
  the exit status it ended with (`$?`), under the listing the terminal with
  what the lines printed, and at the end the script's own `$?`.

    <ScriptRun src="p3_script" class="fig-fill mt-sm" />
    <ScriptRun src="p3_script" address="Aug95" set-e :shasum="false" class="fig-fill mt-sm" />

  Props
    src      the data file (p3_script.json): lines { <id>: the line as it is in
             the file; the one of `curl` carries {url}; one with "\n" is two
             lines of the file }, order [ids]; addresses.<key> { url, label,
             what }, address_order; before (the folder before each run);
             file_before (the address key of the file it holds then);
             runs["<address>|<set -e or no set -e>|<shasum or no shasum>"]
             { steps [{ id, status, prints }], stopped (the id of the line
             where `set -e` stopped, or null), exit, file_after (the key of
             the address whose file is in the folder after the run) }
    address  the address at the opening, a key of `addresses`
    setE     true: the script has the line `set -e` at the opening
    shasum   false: the opening state leaves the `shasum` line out
    name     the script's file name, as the terminal and the listing show it
    syncId   a suffix for a second copy on one demo slide

  Every line, status, printed line and exit status is the data script's, each
  of the 12 runs recorded in bash: the component runs nothing. It picks the
  run for the address and the two switches and shows its first steps: "step"
  one more line, "run" all of them. A change of the address or of a switch
  clears the run. The listing numbers the lines of the file as they are for
  the switches chosen; the line that runs next has a band in the accent. A
  status of 0 is in --ok, any other in --warn. Where `set -e` stopped, the
  line has a band in --warn and a rule under it, and the lines below are in
  --dim with "–" for a status. The address is cut in its middle with "…" when
  the line does not fit, never in its file name (in the accent). The terminal
  shows `echo $?` and the number once the run is over. Typed and printed text
  is in the monospace as it is stored (class `data-verbatim`, the padding of
  `uniq -c` kept).

  Not in the data: the command `bash <name>` and `echo $?` of the terminal
  (the prop `name` and the component's own words).

  Numbers checked (p3_script.json; slide 54 of week 3; all 12 runs):
    Jul96, no set -e, shasum   curl 22 "curl: (22) The requested URL returned
                               error: 404", shasum 0 "data/raw/jul95.log.gz: OK",
                               "  14926 13/Jul/1995:09", $? 0, the July log
    Jul96, no set -e, no shasum   curl 22, no OK line, 14926, $? 0
    Jul96, set -e (both)       stops at curl (line 5), $? 22, the July log;
                               lines 6 to 10 (6 to 9 without shasum) do not run
    Jul95 (all four)           every status 0, 14926, $? 0, the July log;
                               with shasum the line "data/raw/jul95.log.gz: OK"
    Aug95, no shasum (both)    every status 0, "   6321 31/Aug/1995:11", $? 0,
                               the August log
    Aug95, set -e, shasum      shasum 1 "data/raw/jul95.log.gz: FAILED" and
                               "shasum: WARNING: 1 computed checksum did NOT
                               match", stops at line 6, $? 1, the August log
    Aug95, no set -e, shasum   shasum 1 FAILED and WARNING, then 6321, $? 0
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
import { monoWidth, cutEnd } from 'slidev-addon-course/lib/monoText.js'

const props = defineProps({
  src: { type: String, required: true },
  address: { type: String, default: 'Jul96' },
  setE: { type: Boolean, default: false },
  shasum: { type: Boolean, default: true },
  name: { type: String, default: 'rebuild.sh' },
  syncId: { type: String, default: '' },
})

const URL_SLOT = '{url}'
const NONE = '–'

const data = useData(() => props.src)
const ready = computed(() => !!data.value?.lines && !!data.value?.runs && !!data.value?.addresses)
// done: how many of the run's steps have run
const state = useDemoSync(`ScriptRun${props.syncId}`, { addr: props.address, sete: props.setE, sha: props.shasum, done: 0 })

const L = computed(() => data.value?.lines ?? {})
const addrNames = computed(() => (data.value?.address_order ?? Object.keys(data.value?.addresses ?? {})).filter((k) => data.value?.addresses?.[k]))
const addr = computed(() => (data.value?.addresses?.[state.addr] ? state.addr : addrNames.value[0]))
const address = computed(() => data.value?.addresses?.[addr.value] ?? null)
const shaWord = computed(() => String(L.value.shasum ?? '').split(' ')[0])
const run = computed(() => {
  const word = (on, w) => (on ? w : `no ${w}`)
  return data.value?.runs?.[`${addr.value}|${word(state.sete, L.value.set_e)}|${word(state.sha, shaWord.value)}`] ?? null
})
const steps = computed(() => run.value?.steps ?? [])
const done = computed(() => Math.max(0, Math.min(Number(state.done) || 0, steps.value.length)))
const over = computed(() => steps.value.length > 0 && done.value === steps.value.length)

function setAddr(id) { if (id !== addr.value) Object.assign(state, { addr: id, done: 0 }) }
function setE(on) { if (on !== state.sete) Object.assign(state, { sete: on, done: 0 }) }
function setSha(on) { if (on !== state.sha) Object.assign(state, { sha: on, done: 0 }) }
function go(id) { state.done = id === 'run' ? steps.value.length : Math.min(done.value + 1, steps.value.length) }
function press(act, e) {
  if (e?.detail) e.currentTarget.blur()               // a press with the pointer does not keep the keyboard
  act()
}

const addrButtons = computed(() => addrNames.value.map((id) => ({ id, label: data.value.addresses[id].label ?? id })))
const switches = [{ id: 'on', label: 'on', on: true }, { id: 'off', label: 'off', on: false }]
const runButtons = computed(() => [
  { id: 'step', label: 'step', title: 'the next line', disabled: over.value },
  { id: 'run', label: 'run', title: 'all the lines', disabled: over.value },
])

// ---- the script for the switches chosen, and what the run did to each line ----------------------
const linesOf = (id) => String(L.value[id] ?? '').split('\n')
const entries = computed(() => {
  const order = (data.value?.order ?? []).filter((id) => (id !== 'set_e' || state.sete) && (id !== 'shasum' || state.sha))
  const stopAt = over.value ? run.value.stopped : null
  let n = 0
  let below = false                                   // below the line where `set -e` stopped
  return order.map((id) => {
    const k = steps.value.findIndex((s) => s.id === id)
    const ran = k >= 0 && k < done.value
    const e = { id, texts: linesOf(id), first: n + 1, ran, status: ran ? steps.value[k].status : null, next: k === done.value, stop: ran && stopAt === id, skipped: below }
    n += e.texts.length
    e.last = n
    if (e.stop) below = true
    return e
  })
})
const lineCount = computed(() => entries.value.reduce((t, e) => t + e.texts.length, 0))

// ---- the drawing ---------------------------------------------------------------------------------
const box = usePlotBox()
const CW = monoWidth(13.75)
const NUM_X = 14                                      // the right edge of the line numbers
const ST_X = 32                                       // the middle of the column of statuses
const X0 = 50                                         // where a line of the script starts
const PAD = 5                                         // inside the terminal
const GAP = 6                                         // between the listing and the line over the terminal
const cap = computed(() => Math.max(20, Math.floor((box.w - X0 - 2) / CW)))

// a line with an address: whole when it fits; else the address cut in its middle, its file name kept
function withAddress(text, room) {
  const url = String(address.value?.url ?? '')
  const [pre, post = ''] = text.split(URL_SLOT)
  const slash = url.lastIndexOf('/')
  const dir = url.slice(0, slash + 1)
  const file = url.slice(slash + 1)
  if (pre.length + url.length + post.length <= room) return [{ t: pre + dir }, { t: file, file: true }, { t: post }]
  const left = room - pre.length - post.length - file.length - 2      // "…" and the "/" before the name
  let head = dir.slice(0, Math.max(0, left))
  const at = head.lastIndexOf('/')
  if (at >= 0 && head.length < dir.length) head = head.slice(0, at + 1)   // end the part kept at a "/"
  return [{ t: pre + head }, { t: '…', cut: true }, { t: '/' }, { t: file, file: true }, { t: post }]
}
const maxLines = computed(() => (data.value?.order ?? []).reduce((t, id) => t + linesOf(id).length, 0))
const maxPrints = computed(() => Math.max(0, ...Object.values(data.value?.runs ?? {}).map((r) => r.steps.reduce((t, s) => t + s.prints.length, 0))))

const lay = computed(() => {
  const termRows = maxPrints.value + 3                 // the command, the lines printed, `echo $?` and the number
  const slots = 1 + maxLines.value + 1 + 1 + termRows  // the heads, the lines, the stop, "before each run", the terminal
  const rowH = Math.max(14, Math.min(22, (box.h - 2 * PAD - 4 - GAP) / slots))
  const top = rowH
  const termH = termRows * rowH + 2 * PAD
  const termTop = Math.max(top + (maxLines.value + 2) * rowH + GAP, box.h - termH - 1)
  const rows = []
  const blocks = []
  let stop = null
  let i = 0
  for (const e of entries.value) {
    const y = top + i * rowH
    const h = e.texts.length * rowH
    blocks.push({ ...e, y, h, mid: y + h / 2 })
    e.texts.forEach((t, j) => {
      const parts = t.includes(URL_SLOT) ? withAddress(t, cap.value) : cutEnd(t, cap.value)
      rows.push({ key: `${e.id}-${j}`, n: fmt(e.first + j), y: y + (j + 0.5) * rowH, skipped: e.skipped, parts, len: parts.reduce((s, q) => s + q.t.length, 0) })
    })
    i += e.texts.length
    if (e.stop) {
      const from = e.last + 1
      const to = lineCount.value
      stop = { y: top + i * rowH, mid: top + (i + 0.5) * rowH, words: from >= to ? ` stops the script here: line ${fmt(to)} does not run` : ` stops the script here: lines ${fmt(from)} to ${fmt(to)} do not run` }
      i += 1
    }
  }
  return { rowH, top, termTop, termH, rows, blocks, stop }
})

// ---- the terminal ----------------------------------------------------------------------------------
const term = computed(() => {
  const room = Math.max(20, Math.floor((box.w - 2 * PAD - 150) / CW))
  const out = [{ prompt: true, parts: cutEnd(`bash ${props.name}`, room) }]
  let last = null
  for (const s of steps.value.slice(0, done.value)) {
    last = entries.value.find((e) => e.id === s.id) ?? last
    for (const p of s.prints) out.push({ parts: cutEnd(p, room), note: last ? `line ${fmt(last.first)}` : '' })
  }
  if (over.value) {
    out.push({ prompt: true, parts: cutEnd('echo $?', room) })
    out.push({ parts: [{ t: fmt(run.value.exit) }], exit: true, ok: run.value.exit === 0, note: last ? `the status of line ${fmt(last.first)}` : '' })
  }
  return out.map((l, i) => ({
    ...l,
    y: lay.value.termTop + PAD + (i + 0.5) * lay.value.rowH,
    len: l.parts.reduce((s, q) => s + q.t.length, 0) + (l.prompt ? 2 : 0),
  }))
})

// ---- the readout ---------------------------------------------------------------------------------
// the file the script writes the download to: the word after `-o` in the line with the address
const kept = computed(() => {
  const words = String(Object.values(L.value).find((t) => String(t).includes(URL_SLOT)) ?? '').split(' ')
  const path = words[words.indexOf('-o') + 1] ?? ''
  return words.includes('-o') ? path.slice(path.lastIndexOf('/') + 1) : ''
})
const readout = computed(() => {
  const r = run.value
  const printed = steps.value.slice(0, done.value).flatMap((s) => s.prints)
  // before a run the folder holds the file of an earlier run (file_before); after it, the run's file_after
  const after = data.value.addresses?.[over.value ? r.file_after : data.value.file_before] ?? null
  return {
    exit: over.value ? fmt(r.exit) : NONE,
    exitTone: !over.value ? 'dim' : r.exit === 0 ? 'ok' : 'warn',
    last: printed.length ? printed[printed.length - 1].trim() : '',
    holds: after?.what ?? '',
    // a name that does not carry the key of the address it came from: another month's file under this name
    other: !!after && !kept.value.toLowerCase().includes(String(r.file_after).toLowerCase()),
  }
})
const label = computed(() => {
  const what = `${props.name} with the address ${addr.value}, ${state.sete ? 'with' : 'without'} ${L.value.set_e}, ${state.sha ? 'with' : 'without'} the ${shaWord.value} line`
  if (!over.value) return `${what}: ${done.value} of ${steps.value.length} lines run`
  return `${what}: ${run.value.stopped ? `stopped at line ${lay.value.blocks.find((b) => b.stop)?.first}, ` : ''}exit status ${run.value.exit}`
})
</script>

<template>
  <DemoFrame class="sr" :ready="ready" side="13rem" instruction="Choose the address and the lines; predict $?, then run.">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <template v-for="b in lay.blocks" :key="'b' + b.id">
          <rect v-if="b.next || b.stop" class="sr-band" :class="{ 'sr-band-stop': b.stop }" :x="1" :y="b.y + 1" :width="Math.max(0, box.w - 2)" :height="b.h - 2" rx="3" />
          <line v-if="b.texts.length > 1" class="sr-brace" :x1="X0 - 7" :x2="X0 - 7" :y1="b.y + 4" :y2="b.y + b.h - 4" />
        </template>
        <text v-for="r in lay.rows" :key="'n' + r.key" class="sr-num" :x="NUM_X" :y="r.y" text-anchor="end" dominant-baseline="central">{{ r.n }}</text>
        <template v-for="b in lay.blocks" :key="'s' + b.id">
          <text v-if="b.ran" class="sr-status" :class="b.status === 0 ? 'sr-ok' : 'sr-fail'" :x="ST_X" :y="b.mid" text-anchor="middle" dominant-baseline="central">{{ fmt(b.status) }}</text>
          <text v-else-if="b.skipped" class="sr-status sr-none" :x="ST_X" :y="b.mid" text-anchor="middle" dominant-baseline="central">{{ NONE }}</text>
        </template>
        <g class="sr-text data-verbatim">
          <text class="sr-head" :x="ST_X" :y="lay.rowH / 2" text-anchor="middle" dominant-baseline="central">$?</text>
          <text class="sr-head" :x="X0" :y="lay.rowH / 2" :textLength="name.length * CW" dominant-baseline="central">{{ name }}</text>
          <text v-for="r in lay.rows" :key="r.key" class="sr-line" :class="{ 'sr-skipped': r.skipped }" :x="X0" :y="r.y" :textLength="r.len * CW" dominant-baseline="central"><tspan v-for="(q, j) in r.parts" :key="j" :class="{ 'sr-file': q.file, 'sr-dots': q.cut }">{{ q.t }}</tspan></text>
        </g>
        <g v-if="lay.stop">
          <line class="sr-stop-rule" :x1="1" :x2="box.w - 1" :y1="lay.stop.y" :y2="lay.stop.y" />
          <text class="sr-stop" :x="X0" :y="lay.stop.mid" dominant-baseline="central"><tspan class="sr-stop-code data-verbatim">{{ L.set_e }}</tspan>{{ lay.stop.words }}</text>
        </g>

        <text class="sr-note" :x="2" :y="lay.termTop - lay.rowH / 2" dominant-baseline="central">before each run<tspan class="sr-before" dx="10">{{ data.before }}</tspan></text>
        <rect class="sr-term" :x="1" :y="lay.termTop" :width="Math.max(0, box.w - 2)" :height="lay.termH" rx="5" />
        <g class="sr-text data-verbatim">
          <text v-for="(l, i) in term" :key="'t' + i" class="sr-out" :class="{ 'sr-ok': l.exit && l.ok, 'sr-fail': l.exit && !l.ok }" :x="1 + 2 * PAD" :y="l.y" :textLength="l.len * CW" dominant-baseline="central"><tspan v-if="l.prompt" class="sr-quiet">$ </tspan><tspan v-for="(q, j) in l.parts" :key="j" :class="{ 'sr-dots': q.cut }">{{ q.t }}</tspan></text>
        </g>
        <template v-for="(l, i) in term" :key="'tn' + i">
          <text v-if="l.note" class="sr-note" :x="box.w - 1 - 2 * PAD" :y="l.y" text-anchor="end" dominant-baseline="central">{{ l.note }}</text>
        </template>
      </DemoPlot>
    </template>

    <template #controls>
      <div class="sr-address">
        <span class="demo-label">address</span>
        <span class="sr-what">{{ address?.what }}</span>
      </div>
      <DemoButtons :buttons="addrButtons" :active="addr" @press="setAddr" />
      <!-- the kit's buttons, written out: the label is a line of the script, in the monospace -->
      <div class="demo-buttons" role="group" :aria-label="L.set_e">
        <span class="demo-label sr-code data-verbatim">{{ L.set_e }}</span>
        <button
          v-for="b in switches"
          :key="b.id"
          type="button"
          class="demo-btn"
          :class="{ on: state.sete === b.on }"
          :data-demo-button="`sete-${b.id}`"
          @mousedown.prevent
          @pointerdown.stop
          @click="press(() => setE(b.on), $event)"
        >{{ b.label }}</button>
      </div>
      <div class="demo-buttons" role="group" :aria-label="`the ${shaWord} line`">
        <span class="demo-label">the <span class="sr-code data-verbatim">{{ shaWord }}</span> line</span>
        <button
          v-for="b in switches"
          :key="b.id"
          type="button"
          class="demo-btn"
          :class="{ on: state.sha === b.on }"
          :data-demo-button="`sha-${b.id}`"
          @mousedown.prevent
          @pointerdown.stop
          @click="press(() => setSha(b.on), $event)"
        >{{ b.label }}</button>
      </div>
      <DemoButtons :buttons="runButtons" reset @press="go" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout>
        <span class="demo-row-label">the script's <code class="sr-code">$?</code></span>
        <span class="demo-row-value" :class="`demo-tone-${readout.exitTone}`">{{ readout.exit }}</span>
        <div class="sr-cell">
          <div class="sr-cell-label"><code class="sr-code data-verbatim">{{ kept }}</code> holds</div>
          <div class="sr-value" :class="{ 'sr-value-none': !readout.holds, 'sr-value-other': readout.other }">{{ readout.holds || NONE }}</div>
        </div>
        <div class="sr-cell">
          <div class="sr-cell-label">the last line printed</div>
          <div v-if="readout.last" class="sr-last data-verbatim">{{ readout.last }}</div>
          <div v-else class="sr-value sr-value-none">{{ NONE }}</div>
        </div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.sr-text text { font-family: var(--font-mono); font-size: var(--fig-tick-label); letter-spacing: 0; white-space: pre; }
.sr-head { fill: var(--dim); }
.sr-line { fill: var(--fg); }
.sr-line.sr-skipped { fill: var(--dim); }
.sr-file { fill: var(--demo-c1); }
.sr-skipped .sr-file { fill: var(--dim); }
.sr-dots { fill: var(--dim); }
.sr-num { fill: var(--dim); font-size: var(--fig-tick-label); }
.sr-status { font-family: var(--font-mono); font-size: var(--fig-tick-label); letter-spacing: 0; }
.sr-ok { fill: var(--ok); }
.sr-fail { fill: var(--warn); }
.sr-none { fill: var(--dim); }
.sr-band { fill: color-mix(in srgb, var(--demo-c1) 13%, transparent); stroke: none; }
.sr-band.sr-band-stop { fill: color-mix(in srgb, var(--warn) 13%, transparent); }
.sr-brace { stroke: var(--hair-strong); stroke-width: 1.2; }
.sr-stop-rule { stroke: var(--warn); stroke-width: 1.5; }
.sr-stop { font-family: var(--font-sans); font-size: var(--fig-tick-label); fill: var(--warn); white-space: pre; }
.sr-stop-code { font-family: var(--font-mono); letter-spacing: 0; }
.sr-note { font-family: var(--font-sans); font-size: var(--fig-tick-label); fill: var(--dim); }
.sr-before { fill: var(--fg-2); }
.sr-term { fill: var(--panel); stroke: var(--hair-strong); stroke-width: 1; }
.sr-out { fill: var(--fg); }
.sr-out.sr-ok { fill: var(--ok); }
.sr-out.sr-fail { fill: var(--warn); }
.sr-quiet { fill: var(--dim); }

.sr-address { display: flex; align-items: baseline; justify-content: space-between; gap: 0.6rem; min-width: 0; margin-bottom: -0.25rem; }
.sr-what { color: var(--fg-2); font-size: 0.85rem; white-space: nowrap; }
.sr-code { font-family: var(--font-mono); font-size: inherit; color: var(--fg-2); background: none; border: none; padding: 0; }
.sr .demo-buttons > .demo-label + .demo-btn { margin-left: auto; }
.sr-cell { display: flex; flex-direction: column; margin-top: 0.2rem; min-width: 0; }
.sr-cell-label { color: var(--dim); font-size: 0.85rem; line-height: 1.25; }
.sr-value { color: var(--fg); line-height: 1.3; }
.sr-value-none { color: var(--dim); }
.sr-value-other { color: var(--warn); }
.sr-last { font-family: var(--font-mono); font-size: 0.9rem; line-height: 1.3; color: var(--fg); overflow-wrap: anywhere; }
</style>
