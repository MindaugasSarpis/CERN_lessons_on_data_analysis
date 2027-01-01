<!--
  StaleChain (2027) — which steps of a chain of files are out of date after an
  edit, and what one command runs again: the rule a build tool such as
  Snakemake or Make follows.

    <StaleChain src="p12_chain" rules class="fig-fill mt-sm" />

  Props
    src      the data file: files (paths), raw (the files no step writes),
             steps [{ script, inputs, output }] in the chain's order, start
             (the opening save times: one for all scripts under "scripts",
             one a file), layout { path: [column, row] } for every file and
             script: column 0 left, 1 right, 0.5 between them; rows from the top
    rules    a panel that writes the clicked step as a rule: input, output, script
    every    ms between the steps of "run all" (600)
    syncId   a suffix for a second copy on one slide

  Files are boxes, scripts are pills in --c3 (the colour of a script on the
  lecture's static figures); every one shows when it was last saved, in words:
  "saved at 9". An arrow leads from each input to its script and from the
  script to its output.

  A step is out of date when its script or one of its inputs was saved after
  its output. Click a script (an edit) or a raw file (a new download) to save
  it now: each action takes the next time, so the first is 10. An out-of-date
  step, its arrows and its output are in --warn; the steps after it, which
  will become out of date once it has run, are dashed and faint. "run" runs
  the first out-of-date step in the chain's order: its output gets the next
  time. "run all" runs them one by one; "reset" gives the opening times back.
  With "reduce motion" set, "run all" runs them at once.

  Layout: a file box is as wide as the longest path needs; an arrow runs
  straight down where the two boxes overlap, else slanted; an arrow to a
  higher row leaves by the side and goes up between the two columns.

  Cases checked (data2027/p12_chain.json; brief P12, section 4):
    opening: scripts at 1, the raw files at 5, the yearly tables at 6,
      anomalies.csv at 7, trends.txt at 8, two_teams.svg at 9; nothing out of date
    plot.py saved at 10 → out of date: plot.py; "run" runs plot.py alone
      (two_teams.svg at 11)
    trend.py → trend.py out of date, plot.py will follow; "run all": trend.py,
      plot.py (11, 12)
    baseline.py → baseline.py, trend.py, plot.py (11, 12, 13)
    yearly_hadcrut.py or data/raw/hadcrut5.csv → yearly_hadcrut.py,
      baseline.py, trend.py, plot.py (11 to 14); yearly_gistemp.py does not run
    data/raw/gistemp.csv → yearly_gistemp.py, baseline.py, trend.py, plot.py;
      yearly_hadcrut.py does not run
-->
<script setup>
import { computed, onBeforeUnmount, ref } from 'vue'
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
  rules: { type: Boolean, default: false },
  every: { type: Number, default: 600 },
  syncId: { type: String, default: '' },
})

// ---- the chain ----
const data = useData(() => props.src)
const baseName = (path) => path.slice(path.lastIndexOf('/') + 1)
const chain = computed(() => {
  const d = data.value
  if (!Array.isArray(d?.steps) || !d.layout || !d.start || !Array.isArray(d.files)) return null
  const steps = d.steps.map((s) => ({ ...s, name: baseName(s.script), rule: baseName(s.script).replace(/\.[^.]+$/, '') }))
  return { files: d.files, raw: d.raw ?? [], steps, start: d.start, layout: d.layout, clock: Math.max(...Object.values(d.start)) }
})
const ready = computed(() => !!chain.value)

// saved: the times changed since the opening; n: the actions so far (the clock)
const state = useDemoSync(`StaleChain${props.syncId}`, { saved: {}, n: 0, edit: null, ran: [], fresh: '', sel: '' })
const time = (key) => state.saved[key] ?? chain.value.start[key] ?? chain.value.start.scripts
const stepOf = (script) => chain.value.steps.find((s) => s.script === script)

const isStale = (s) => Math.max(time(s.script), ...s.inputs.map(time)) > time(s.output)
const stale = computed(() => chain.value.steps.filter(isStale).map((s) => s.script))
// will follow: a step that reads the output of one that is out of date or will follow
const follow = computed(() => {
  const hit = new Set(stale.value)
  const out = []
  for (let grew = true; grew;) {
    grew = false
    for (const s of chain.value.steps) {
      if (hit.has(s.script)) continue
      if (chain.value.steps.some((p) => hit.has(p.script) && s.inputs.includes(p.output))) { hit.add(s.script); out.push(s.script); grew = true }
    }
  }
  return chain.value.steps.map((s) => s.script).filter((k) => out.includes(k))
})
const stepState = (script) => (stale.value.includes(script) ? 'stale' : follow.value.includes(script) ? 'follow' : 'ok')
const fileState = (file) => {
  const s = chain.value.steps.find((p) => p.output === file)
  return s ? stepState(s.script) : 'ok'
}

// ---- actions ----
let timer = 0
const running = ref(false)
function stopRun() {
  if (timer) clearInterval(timer)
  timer = 0
  running.value = false
}
function tick(key) {
  state.n += 1
  state.saved = { ...state.saved, [key]: chain.value.clock + state.n }
  state.fresh = key
}
function save(key) {
  stopRun()
  const raw = chain.value.raw.includes(key)
  if (!stale.value.length) state.ran = []               // a new round
  tick(key)
  state.edit = { key, raw, t: time(key) }
  state.sel = raw ? chain.value.steps.find((s) => s.inputs.includes(key))?.script ?? '' : key
}
function runOne() {
  const s = chain.value.steps.find(isStale)
  if (!s) return false
  tick(s.output)
  state.ran = [...state.ran, s.script]
  return true
}
function runAll() {
  stopRun()
  const still = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
  if (still) { while (runOne()); return }
  if (!runOne() || !stale.value.length) return
  running.value = true
  timer = setInterval(() => { if (!runOne() || !stale.value.length) stopRun() }, props.every)
}
function press(id) {
  if (id === 'run') { stopRun(); runOne() } else runAll()
}
function reset() {
  stopRun()
  state.$reset()
}
onBeforeUnmount(stopRun)

// ---- layout (px of the slide canvas) ----
const box = usePlotBox()
const CW = monoWidth(13.75)
const FILE_H = 30
const PILL_H = 28
const TIME_W = 80                                        // room for "saved at 10"
const GAP = 16                                           // between the two columns
const INSET = 16
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v))
const lay = computed(() => {
  const c = chain.value
  const { w, h } = box
  const colW = (w - 2 - GAP) / 2
  const fileW = Math.min(colW, Math.max(...c.files.map((f) => f.length)) * CW + TIME_W + 30)
  const rows = Math.max(...Object.values(c.layout).map((p) => p[1])) + 1
  const pitch = rows > 1 ? (h - 2 - FILE_H) / (rows - 1) : 0
  const boxes = {}
  const place = (key, text, width, height, kind) => {
    const [col, row] = c.layout[key]
    const cx = 1 + colW / 2 + col * (w - 2 - colW)
    const cy = 1 + FILE_H / 2 + row * pitch
    boxes[key] = { key, text, kind, cx, cy, l: cx - width / 2, r: cx + width / 2, t: cy - height / 2, b: cy + height / 2, w: width, h: height, textW: text.length * CW }
  }
  for (const f of c.files) place(f, f, fileW, FILE_H, 'file')
  for (const s of c.steps) place(s.script, s.name, s.name.length * CW + TIME_W + 40, PILL_H, 'script')

  const head = (x, y, dx, dy) => {
    const n = Math.hypot(dx, dy) || 1
    const ux = dx / n
    const uy = dy / n
    return `M${x} ${y}L${x - 9 * ux + 4.5 * uy} ${y - 9 * uy - 4.5 * ux}L${x - 9 * ux - 4.5 * uy} ${y - 9 * uy + 4.5 * ux}Z`
  }
  const route = (a, b) => {
    if (b.cy > a.cy + 1) {                               // down: straight where the boxes overlap, else slanted
      const lo = Math.max(a.l, b.l) + INSET
      const hi = Math.min(a.r, b.r) - INSET
      const x1 = lo <= hi ? (lo + hi) / 2 : clamp(b.cx, a.l + INSET, a.r - INSET)
      const x2 = lo <= hi ? x1 : clamp(a.cx, b.l + INSET, b.r - INSET)
      return { d: `M${x1} ${a.b + 2}L${x2} ${b.t - 3}`, head: head(x2, b.t - 3, x2 - x1, b.t - 3 - (a.b + 2)) }
    }
    const right = b.cx >= a.cx                           // level or up: by the side, up between the columns
    const xa = right ? a.r + 2 : a.l - 2
    const xb = right ? b.l - 3 : b.r + 3
    const mid = clamp(w / 2, Math.min(xa, xb) + 6, Math.max(xa, xb) - 6)
    return { d: `M${xa} ${a.cy}H${mid}V${b.cy}H${xb}`, head: head(xb, b.cy, right ? 1 : -1, 0) }
  }
  const arrows = []
  for (const s of c.steps) {
    for (const f of s.inputs) arrows.push({ key: `${f}>${s.script}`, step: s.script, ...route(boxes[f], boxes[s.script]) })
    arrows.push({ key: `${s.script}>${s.output}`, step: s.script, ...route(boxes[s.script], boxes[s.output]) })
  }
  return { boxes, arrows }
})
// the out-of-date arrows last, so they lie on top
const arrows = computed(() => {
  const rank = { follow: 0, ok: 1, stale: 2 }
  return [...lay.value.arrows].sort((a, b) => rank[stepState(a.step)] - rank[stepState(b.step)])
})
const files = computed(() => chain.value.files.map((f) => ({ ...lay.value.boxes[f], raw: chain.value.raw.includes(f), state: fileState(f) })))
const scripts = computed(() => chain.value.steps.map((s) => ({ ...lay.value.boxes[s.script], state: stepState(s.script) })))
const saved = (key) => `saved at ${fmt(time(key))}`

// ---- the readout ----
const names = (list) => list.map(baseName).join(', ')
const rule = computed(() => {
  const s = state.sel ? stepOf(state.sel) : null
  if (!s) return ''
  const quoted = (list) => list.map((f, i) => `    "${f}"${i < list.length - 1 ? ',' : ''}`).join('\n')
  return `rule ${s.rule}:\n  input:\n${quoted(s.inputs)}\n  output:\n${quoted([s.output])}\n  script:\n${quoted([s.script])}`
})
// the rule's lines, drawn at a known width: each character takes CW, as the names in the chain
const RULE_PITCH = 17
const ruleLines = computed(() => rule.value.split('\n').filter(Boolean).map((line, i) => {
  const text = line.trimStart()
  return { text, x: (line.length - text.length) * CW, y: 13 + i * RULE_PITCH, w: text.length * CW }
}))
const ruleBox = computed(() => ({ w: Math.ceil(Math.max(0, ...ruleLines.value.map((l) => l.x + l.w))), h: ruleLines.value.length * RULE_PITCH + 4 }))
const buttons = computed(() => {
  const off = !stale.value.length || running.value
  return [{ id: 'run', label: 'run', disabled: off }, { id: 'run-all', label: 'run all', disabled: off }]
})
const label = computed(() => (ready.value
  ? `The chain of files. Out of date: ${names(stale.value) || 'nothing'}.${follow.value.length ? ` Will follow: ${names(follow.value)}.` : ''}`
  : ''))
</script>

<template>
  <DemoFrame class="sc" :ready="ready" side="16.5rem" instruction="Click a script or a raw file to save it, then run.">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <template v-if="box.w > 0 && box.h > 0">
          <g v-for="a in arrows" :key="a.key" class="sc-arrow" :class="`is-${stepState(a.step)}`">
            <path class="sc-arrow-line" :d="a.d" />
            <path class="sc-arrow-head" :d="a.head" />
          </g>
          <g
            v-for="f in files"
            :key="f.key"
            class="sc-file"
            :class="[`is-${f.state}`, { 'sc-click': f.raw, 'sc-fresh': state.fresh === f.key }]"
            :data-demo-button="f.raw ? f.key : null"
            @pointerdown="f.raw && $event.stopPropagation()"
            @click="f.raw && save(f.key)"
          >
            <rect class="sc-box" :x="f.l" :y="f.t" :width="f.w" :height="f.h" rx="5" />
            <text class="sc-name data-verbatim" :x="f.l + 10" :y="f.cy" :textLength="f.textW" dominant-baseline="central">{{ f.text }}</text>
            <text class="sc-time" :x="f.r - 10" :y="f.cy" text-anchor="end" dominant-baseline="central">{{ saved(f.key) }}</text>
          </g>
          <g
            v-for="s in scripts"
            :key="s.key"
            class="sc-script sc-click"
            :class="[`is-${s.state}`, { 'sc-fresh': state.fresh === s.key, 'sc-sel': rules && state.sel === s.key }]"
            :data-demo-button="s.key"
            @pointerdown.stop
            @click="save(s.key)"
          >
            <rect class="sc-box" :x="s.l" :y="s.t" :width="s.w" :height="s.h" :rx="s.h / 2" />
            <text class="sc-name data-verbatim" :x="s.l + 16" :y="s.cy" :textLength="s.textW" dominant-baseline="central">{{ s.text }}</text>
            <text class="sc-time" :x="s.r - 16" :y="s.cy" text-anchor="end" dominant-baseline="central">{{ saved(s.key) }}</text>
          </g>
        </template>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons :buttons="buttons" reset @press="press" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout>
        <div v-if="state.edit" class="sc-said"><span class="sc-k">{{ state.edit.raw ? 'new file' : 'saved' }}</span> <code class="data-verbatim">{{ state.edit.raw ? state.edit.key : baseName(state.edit.key) }}</code> <span class="sc-k">at</span> {{ fmt(state.edit.t) }}</div>
        <div class="sc-said" :class="{ 'sc-warn': stale.length }"><span class="sc-k">out of date</span> <code v-if="stale.length" class="data-verbatim">{{ names(stale) }}</code><template v-else>nothing</template></div>
        <div v-if="follow.length" class="sc-said"><span class="sc-k">will follow</span> <code class="data-verbatim">{{ names(follow) }}</code></div>
        <div v-if="state.ran.length" class="sc-said"><span class="sc-k">ran</span> <code class="data-verbatim">{{ names(state.ran) }}</code></div>
        <div v-if="rules && rule" class="sc-rule">
          <svg :width="ruleBox.w" :height="ruleBox.h" :viewBox="`0 0 ${ruleBox.w} ${ruleBox.h}`" role="img" :aria-label="rule">
            <text v-for="l in ruleLines" :key="l.y" class="sc-name data-verbatim" :x="l.x" :y="l.y" :textLength="l.w">{{ l.text }}</text>
          </svg>
        </div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.sc text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; font-size: var(--fig-tick-label); }
.sc text.sc-name { font-family: var(--font-mono); letter-spacing: 0; white-space: pre; fill: var(--fg); }
.sc-time { fill: var(--fg-2); }

.sc-arrow-line { fill: none; stroke: var(--dim); stroke-width: 1.4; stroke-linejoin: round; }
.sc-arrow-head { fill: var(--dim); stroke: none; }
.sc-arrow.is-stale .sc-arrow-line { stroke: var(--warn); stroke-width: 2; }
.sc-arrow.is-stale .sc-arrow-head { fill: var(--warn); }
.sc-arrow.is-follow { opacity: 0.6; }
.sc-arrow.is-follow .sc-arrow-line { stroke-dasharray: 5 4; }

.sc-box { fill: var(--panel); stroke: var(--hair-strong); stroke-width: 1.2; }
.sc-script .sc-box { stroke: var(--demo-c3); fill: color-mix(in srgb, var(--demo-c3) 14%, transparent); }
.sc-file.is-stale .sc-box,
.sc-script.is-stale .sc-box { stroke: var(--warn); stroke-width: 2; }
.sc-script.is-stale .sc-box { fill: color-mix(in srgb, var(--warn) 12%, transparent); }
.sc-file.is-stale .sc-time { fill: var(--warn); }
.sc-file.is-follow,
.sc-script.is-follow { opacity: 0.6; }
.sc-file.is-follow .sc-box,
.sc-script.is-follow .sc-box { stroke-dasharray: 5 4; }
/* what was saved last: its time in the accent */
.sc .sc-fresh .sc-time { fill: var(--accent); font-weight: 600; }
.sc-script.sc-sel .sc-name { font-weight: 700; }
.sc-click { cursor: pointer; }
.sc-click:hover .sc-box { stroke: var(--accent); }

.sc-said { color: var(--fg); line-height: 1.3; min-width: 0; overflow-wrap: anywhere; }
.sc-said code { font-family: var(--font-mono); font-size: 0.85rem; color: inherit; background: none; border: none; padding: 0; }
.sc-k { color: var(--dim); font-size: 0.85rem; }
.sc-warn,
.sc-warn .sc-k { color: var(--warn); }
.sc-rule { margin: 0.45rem 0 0; padding: 0.4rem 0 0; border-top: 1px solid var(--hair); }
.sc-rule svg { display: block; max-width: 100%; height: auto; }
</style>
