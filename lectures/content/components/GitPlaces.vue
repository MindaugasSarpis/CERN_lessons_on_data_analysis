<!--
  GitPlaces — where one file is after each step: the working folder, the
  staging area and the repository inside the frame "this laptop", GitHub
  beside it (the four columns of the week's static figures, same order and
  colours). A replay of the recorded steps, not a sandbox: only the button of
  the next step is lit.

    <GitPlaces stage="laptop" src="p5_practice_repo" class="fig-fill mt-sm" />
    <GitPlaces stage="github" src="p5_practice_repo" class="fig-fill mt-sm" />

  Props
    stage   laptop: add, edit, commit, restore; the GitHub column dimmed,
            "not connected yet". github: the laptop after those steps and an
            empty repository on GitHub; one step, push.
    src     the data file: places { file, versions: [{ label, lines,
            last_line }], laptop: [state], github: [state] }, a state being
            { step, command, work, staged, commits: [{ id, holds }], status,
            long, printed, remote: { name, commits } | null, lost }
    syncId  a suffix for a second copy on one slide

  Drawn: a card per place with the version it holds (v2 · 12 lines), the
  card the step wrote in the file's colour (--c3); the commits as dots with their
  ids and the version each holds, the new one filled; an edit that `git
  restore` discards crossed in --warn. Under the columns the last line of
  each version met so far; under that what Git printed: the step's own
  lines, the line of `git status --short`, the sentence of `git status`.
  Readout: how many different versions the working folder, the staging area
  and the last commit hold; who can see the newest commit.

  Numbers checked (data2027/p5_practice_repo.json; brief P5, 3.2; slides 14 to 19, 23)
    versions: v1 8 lines, v2 12 lines ("Mean of 2024: 424.60 ppm (12 months)."),
      v3 14 lines ("Checked by hand: 5095.25 ÷ 12.")
    laptop, opening: v2 | v1 | aad8806, f89c96f (v1); " M README.md",
      "Changes not staged for commit"; 2 different versions
    add: v2 | v2; "M  README.md", "Changes to be committed"; 2
    edit: v3 | v2; "MM README.md", both sentences; 3
    commit: 2e63716 holds v2; "[main 2e63716] Give the mean of 2024 in the README",
      "1 file changed, 4 insertions(+)"; " M README.md"; 2
    restore: v2 | v2; v3 crossed, "2 lines, no copy"; status prints nothing,
      "nothing to commit, working tree clean"; 1
    github, opening: the three commits on the laptop, "empty repository"
    push: aad8806, f89c96f, 2e63716 on GitHub; " * [new branch]      main -> main";
      "Your branch is up to date with 'origin/main'."; seen by everyone with the address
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
import { arrowHead, plural } from 'slidev-addon-course/demo/gitDiagram.js'
import 'slidev-addon-course/demo/git-diagram.css'

const props = defineProps({
  stage: { type: String, default: 'laptop' },
  src: { type: String, required: true },
  syncId: { type: String, default: '' },
})

const stage = props.stage === 'github' ? 'github' : 'laptop'
const data = useData(() => props.src)
const places = computed(() => data.value?.places ?? null)
const states = computed(() => places.value?.[stage] ?? [])
const ready = computed(() => states.value.length > 0)
const state = useDemoSync(`GitPlaces${props.syncId}`, { k: 0 })
const k = computed(() => Math.min(state.k, Math.max(0, states.value.length - 1)))
const cur = computed(() => states.value[k.value] ?? null)
const prev = computed(() => (k.value > 0 ? states.value[k.value - 1] : null))
const next = computed(() => states.value[k.value + 1] ?? null)
const version = computed(() => Object.fromEntries((places.value?.versions ?? []).map((v) => [v.label, v])))

// ---- the steps: only the next one can be pressed ----
const buttons = computed(() => states.value.slice(1).map((s, i) => ({ id: s.step, label: s.step, disabled: i !== k.value })))
function press(id) { if (next.value?.step === id) state.k = k.value + 1 }
const instruction = stage === 'github'
  ? 'Press push. Read which column gains the commits.'
  : 'Press the lit step. Say the status line before each.'

// ---- the picture ----
const NAMES = ['working folder', 'staging area', 'repository', 'GitHub']
// from which column to which the step moves a version, and the colour of what moves (a file, a commit)
const MOVES = { add: [0, 1, 'c3'], commit: [1, 2, 'c1'], restore: [1, 0, 'c3'], push: [2, 3, 'c1'] }
const box = usePlotBox()
const lay = computed(() => {
  const { w, h } = box
  const pad = 6
  const gap = 10
  const cw = (w - 2 - 2 * pad - 3 * gap) / 4
  const x = [0, 1, 2].map((i) => 1 + pad + i * (cw + gap))
  x.push(x[2] + cw + pad + gap)
  const top = 38                                   // under the band of the step's arrow
  const bottom = h - 21                            // above the label "this laptop"
  const body = top + 30
  const cardH = Math.max(30, Math.min(40, Math.floor((bottom - body - 9) / 2)))   // two cards must fit a column
  return { w, h, cw, x, top, bottom, body, cardH, cx: (i) => x[i] + cw / 2 }
})
const card = (v) => (v && version.value[v] ? `${v} · ${plural(version.value[v].lines, 'line')}` : '')
const fresh = computed(() => {
  const c = cur.value
  const p = prev.value
  if (!c || !p) return { work: false, staged: false, commits: [], remote: [] }
  const had = new Set(p.commits.map((x) => x.id))
  const there = new Set(p.remote?.commits ?? [])
  return {
    work: c.work !== p.work,
    staged: c.staged !== p.staged,
    commits: c.commits.filter((x) => !had.has(x.id)).map((x) => x.id),
    remote: (c.remote?.commits ?? []).filter((id) => !there.has(id)),
  }
})
const move = computed(() => {
  const c = cur.value
  if (!c?.step) return null
  const L = lay.value
  const m = MOVES[c.step]
  const label = c.command ? c.command.split(' ').slice(0, 2).join(' ') : c.step
  if (!m) return { label, x: L.cx(0), tone: 'c3' }                   // an edit: no arrow, the word over the folder
  const d = m[1] > m[0] ? 1 : -1
  const x1 = L.cx(m[0]) + 16 * d
  const x2 = L.cx(m[1]) - 16 * d
  return { label, x: (x1 + x2) / 2, x1, x2, tone: m[2], head: arrowHead(x1, 25, x2, 25) }
})
const holds = computed(() => Object.fromEntries((cur.value?.commits ?? []).map((c) => [c.id, c.holds])))
const remoteNote = computed(() => {
  const r = cur.value?.remote
  if (!r) return 'not connected yet'
  return r.commits.length ? '' : 'empty repository'
})

// ---- under the columns: the versions met so far, and what Git printed ----
function metUpTo(n) {
  const seen = new Set()
  for (const s of states.value.slice(0, n + 1)) {
    seen.add(s.work)
    seen.add(s.staged)
    for (const c of s.commits) seen.add(c.holds)
    if (s.lost) seen.add(s.lost.version)
  }
  return (places.value?.versions ?? []).filter((v) => seen.has(v.label))
}
const met = computed(() => metUpTo(k.value))
const metEver = computed(() => metUpTo(states.value.length - 1))
// the words "last line of each version" stand on the shortest line there from the start
const tagRow = computed(() => [...metUpTo(0)].sort((a, b) => a.last_line.length - b.last_line.length)[0]?.label)
const printed = computed(() => {
  const c = cur.value
  if (!c) return []
  const rows = []
  const cmd = c.command ? c.command.split(' ').slice(0, 2).join(' ') : ''
  c.printed.forEach((t, i) => rows.push({ label: i ? '' : cmd, text: t }))
  rows.push(c.status ? { label: 'git status --short', text: c.status } : { label: 'git status --short', text: 'prints nothing', quiet: true })
  c.long.forEach((t, i) => rows.push({ label: i ? '' : 'git status', text: t, second: true }))
  return rows
})
const maxRows = computed(() => Math.max(1, ...states.value.map((s) => s.printed.length + 1 + s.long.length)))

// ---- the readout ----
const readout = computed(() => {
  const c = cur.value
  if (!c) return { rows: [], seenBy: '' }
  const last = c.commits[c.commits.length - 1]
  const distinct = new Set([c.work, c.staged, last?.holds].filter(Boolean)).size
  const pushed = !!c.remote && !!last && c.remote.commits.includes(last.id)
  return {
    rows: [{ label: 'different versions', value: fmt(distinct), note: 'working folder, staging area, last commit' }],
    seenBy: pushed ? 'everyone with the address' : 'this laptop only',
  }
})
</script>

<template>
  <DemoFrame class="gp" :ready="ready" :instruction="instruction">
    <template #plot>
      <div class="gd-stack">
        <DemoPlot :box="box" plain :label="`where ${places.file} is: ${NAMES.join(', ')}`">
          <g class="gd">
            <!-- the step: its command on an arrow from one place to the next -->
            <template v-if="move">
              <template v-if="move.head">
                <line :class="`gd-arrow gd-arrow-${move.tone}`" :x1="move.x1" y1="25" :x2="move.x2" y2="25" />
                <path :class="`gd-arrow gd-arrow-${move.tone} gd-arrow-head`" :d="move.head" />
              </template>
              <text :class="`gd-code gd-strong gd-t${move.tone}`" :x="move.x" :y="move.head ? 16 : 22" text-anchor="middle">{{ move.label }}</text>
            </template>
            <!-- this laptop: the first three places -->
            <rect class="gd-box-dashed" x="1" :y="lay.top - 6" :width="lay.x[2] + lay.cw + 5" :height="lay.h - lay.top + 5" rx="3" />
            <text class="gd-tdim" x="9" :y="lay.h - 6">this laptop</text>
            <template v-for="(name, i) in NAMES" :key="name">
              <rect
                class="gd-box"
                :class="{ 'gd-box-remote': i === 3, 'gd-box-off': i === 3 && !cur.remote }"
                :x="lay.x[i]"
                :y="lay.top"
                :width="lay.cw"
                :height="lay.bottom - lay.top"
                rx="6"
              />
              <text class="gd-title" :class="{ 'gd-tc4': i === 3, 'gp-off': i === 3 && !cur.remote }" :x="lay.x[i] + 9" :y="lay.top + 20">{{ name }}</text>
            </template>
            <!-- the working folder and the staging area: the version each holds -->
            <template v-for="(v, i) in [cur.work, cur.staged]" :key="i">
              <rect class="gd-card" :class="{ 'gd-card-new': i ? fresh.staged : fresh.work }" :x="lay.x[i] + 6" :y="lay.body" :width="lay.cw - 12" :height="lay.cardH" rx="4" />
              <text class="gd-code" :x="lay.x[i] + 13" :y="lay.body + lay.cardH * 0.4">{{ places.file }}</text>
              <text class="gd-tc3 gd-strong" :x="lay.x[i] + 13" :y="lay.body + lay.cardH * 0.83">{{ card(v) }}</text>
            </template>
            <!-- an edit that git restore discarded -->
            <template v-if="cur.lost">
              <rect class="gd-card-lost" :x="lay.x[0] + 6" :y="lay.body + lay.cardH + 5" :width="lay.cw - 12" :height="lay.cardH" rx="4" />
              <text class="gd-twarn" :x="lay.x[0] + 13" :y="lay.body + lay.cardH * 1.4 + 5">{{ card(cur.lost.version) }}</text>
              <line class="gd-cross" :x1="lay.x[0] + 11" :y1="lay.body + lay.cardH * 1.4 + 0.5" :x2="lay.x[0] + lay.cw - 11" :y2="lay.body + lay.cardH * 1.4 + 0.5" />
              <text class="gd-twarn gd-strong" :x="lay.x[0] + 13" :y="lay.body + lay.cardH * 1.83 + 5">{{ plural(cur.lost.lines, 'line') }}, no copy</text>
            </template>
            <!-- the repository and GitHub: the commits, oldest first -->
            <template v-for="(list, i) in [cur.commits.map((c) => c.id), cur.remote?.commits ?? []]" :key="`r${i}`">
              <template v-for="(id, j) in list" :key="id">
                <circle
                  class="gd-dot"
                  :class="{ 'gd-dot-solid': (i ? fresh.remote : fresh.commits).includes(id) }"
                  :cx="lay.x[2 + i] + 16"
                  :cy="lay.body + 6 + j * 22"
                  r="5"
                />
                <text class="gd-code" :x="lay.x[2 + i] + 28" :y="lay.body + 11 + j * 22">{{ id }}</text>
                <text class="gd-tc3" :x="lay.x[2 + i] + lay.cw - 9" :y="lay.body + 11 + j * 22" text-anchor="end">{{ holds[id] }}</text>
              </template>
            </template>
            <text v-if="remoteNote" class="gd-tdim" :x="lay.cx(3)" :y="lay.body + 12" text-anchor="middle">{{ remoteNote }}</text>
          </g>
        </DemoPlot>
        <div class="gd-strip gp-versions" :style="{ '--gd-rows': metEver.length }">
          <div v-for="v in met" :key="v.label" class="gd-row">
            <span class="gd-row-label gd-c3">{{ v.label }}</span><span class="gd-row-text data-verbatim">{{ v.last_line }}</span>
            <span v-if="v.label === tagRow" class="gp-tag">last line of each version</span>
          </div>
        </div>
        <div class="gd-strip gp-printed" :style="{ '--gd-rows': maxRows }">
          <div v-for="(r, i) in printed" :key="i" class="gd-row">
            <span class="gd-row-label">{{ r.label }}</span>
            <span class="gd-row-text" :class="{ 'gd-quiet': r.quiet, 'gd-second': r.second, 'data-verbatim': !r.quiet }">{{ r.text }}</span>
          </div>
        </div>
      </div>
    </template>
    <template #controls>
      <DemoButtons :buttons="buttons" :active="next?.step ?? null" reset @press="press" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout.rows">
        <div class="gp-cell">
          <div class="demo-row-label">seen by</div>
          <div class="demo-row-value gp-left">{{ readout.seenBy }}</div>
        </div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: every class starts with gp- (the shared parts are git-diagram.css). */
.gp-tag { flex: 0 0 auto; margin-left: auto; color: var(--dim); font-size: 0.85rem; white-space: nowrap; }
.gp-versions .gd-row-label { min-width: 1.3rem; font-weight: 600; }
.gp-printed { --gd-gutter: 7.3rem; }
.gd text.gp-off { opacity: 0.55; }
.gp-cell { margin-top: 0.3rem; min-width: 0; }
.gp .gp-left { text-align: left; }
</style>
