<!--
  CommitGraph — commits as dots, oldest at the left, each joined by a line to
  its parent. A replay of recorded histories, not a sandbox: only the button
  of the next recorded step can be pressed, so every id on screen is an id of
  the slides.

    <CommitGraph stage="together" scene="fork" src="p5_root_pr_graph" class="fig-fill mt-sm" />
    <CommitGraph stage="alone" src="p5_practice_repo" class="fig-fill mt-sm" />
    <CommitGraph stage="alone" upto="2e63716" src="p5_practice_repo" class="fig-fill mt-sm" />
    <CommitGraph stage="together" scene="shared" src="p5_practice_repo" class="fig-fill mt-sm" />

  Props
    stage   alone or together
    scene   with stage "together": fork or shared
    src     the data file. fork: { master_from, master_from_utc,
            commits_between_on_master, master_parent_of_squash, squash,
            squash_parents, branch: [{ id, parents, committer_utc }],
            upstream_repo, base_branch, fork_repo, head_branch, pull_request,
            pr_opened_utc, commits_when_opened, merged_utc }.
            alone, shared: { commits: [{ id, parents, author, time, reverts }],
            outputs: { log_final, log_graph } }
    upto    with stage "alone": the id of the last commit played (default: up
            to the first revert); "2e63716" stops before the revert is taught
    start   the number of steps already played when the slide opens (default
            0); reset goes back to it, and the instruction names only the
            steps left. fork 1: the three commits of 11 December drawn, the
            pull request next; alone 2: aad8806, f89c96f, 2e63716 drawn;
            shared 2: both commits on 2bf681e drawn, the merge next
    syncId  a suffix for a second copy on one slide

  The three histories
    alone   the first commit, then each commit of the story up to the first
            revert; the revert is a new dot with an arrow back to the commit
            it undoes. The name of the branch, main, stands on the newest dot
            and moves with it. Under the graph the lines `git log --oneline` prints
            for the commits drawn (the recorded lines, newest first).
    shared  the story's first commit with two parents: its two parents from
            their common parent, by two authors on two lanes, then the merge.
            A dashed stretch left of the common parent stands for its own
            parent, which is not drawn.
            Under the graph, once merged, the first six lines of the recorded
            `git log --oneline --graph`.
    fork    the lane of master from the commit the branch left it at, over a
            dashed stretch with its count, to the commit master ended on; the
            fork's branch below, its line drawn from its first commit on
            (no commit, no line). The branch is laid out from `parents`: a
            commit one column right of its parent, commits that share a
            column spread up and down. commit: the first `commits_when_opened`
            commits; pull request: its arrow, right of their last column;
            commit: the rest (a commit with two parents has two lines into
            it); squash merge: one new dot on master, with no line from the
            branch. The names of the two repositories and branches are the
            file's.
  A dot takes the colour of who made it: --c1 the repository's owner or
  master, --c2 a second person or the fork's branch. The newest dot is filled.
  No date with a UTC offset is drawn: days and minutes in words.

  Numbers checked (data2027/p5_root_pr_graph.json, p5_practice_repo.json; brief P5, 3.3)
    fork: e9d8214 (10 December), 53 commits, 25e9e46 (54 commits from
      e9d8214 to 25e9e46, that one included); bb5f057, a75463c, b70138c on
      11 December, 3 commits; #24588 opened 11 December, 21:22 UTC; 138c42e,
      0769ce4 and f8dd03b from 138c42e, 2e0f1ad with two parents, 14 December,
      7 commits; cc20cb7 after 25e9e46, 1 parent, 7 commits → 1 commit,
      merged 15 December, 10:12 UTC; "54 other commits entered master
      meanwhile: 53 on the dashed stretch, then 25e9e46"
    alone: aad8806 10:00, f89c96f 10:10, 2e63716 10:20, ad42fb5 10:30,
      007e2ba 10:35 reverts ad42fb5; 5 log lines at the end; main on
      the newest at every step
    shared: 2bf681e (Tomas, 11:30), 983a52e (Tomas, 11:40), 2e9914a (Smiltė,
      11:45), 027d3e9 (Smiltė, 11:55), 2 parents; six lines of the log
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
import { arrowHead, plural, utcWords } from 'slidev-addon-course/demo/gitDiagram.js'
import 'slidev-addon-course/demo/git-diagram.css'

const props = defineProps({
  stage: { type: String, default: 'alone' },
  scene: { type: String, default: '' },
  src: { type: String, required: true },
  upto: { type: String, default: '' },
  start: { type: Number, default: 0 },
  syncId: { type: String, default: '' },
})

const kind = props.stage === 'together' ? (props.scene === 'fork' ? 'fork' : 'shared') : 'alone'
const data = useData(() => props.src)
const state = useDemoSync(`CommitGraph${props.syncId}`, { k: props.start })
const LABEL = { commit: 'commit', revert: 'revert', merge: 'merge', pr: 'pull request', squash: 'squash merge' }

// ---- the recorded history: the commits drawn, and after which step each appears ----
const story = computed(() => {
  const d = data.value
  if (!d) return null
  if (kind === 'fork') {
    if (!Array.isArray(d.branch)) return null
    const n0 = d.commits_when_opened
    return { verbs: ['commit', 'pr', 'commit', 'squash'], at: d.branch.map((c, i) => (i < n0 ? 1 : 3)) }
  }
  if (!Array.isArray(d.commits)) return null
  const by = Object.fromEntries(d.commits.map((c) => [c.id, c]))
  if (kind === 'alone') {
    const end = props.upto ? d.commits.findIndex((c) => c.id === props.upto) : d.commits.findIndex((c) => c.reverts)
    if (end < 0) return null
    const list = d.commits.slice(0, end + 1)
    return { list, verbs: list.slice(1).map((c) => (c.reverts ? 'revert' : 'commit')), by }
  }
  const merge = d.commits.find((c) => c.parents.length === 2)
  const sides = merge.parents.map((p) => by[p]).sort((a, b) => a.time.localeCompare(b.time))
  const base = by[sides[0].parents[0]]
  return { list: [base, ...sides, merge], verbs: ['commit', 'commit', 'merge'], by, owner: merge.author }
})
const ready = computed(() => !!story.value)
const steps = computed(() => (story.value?.verbs ?? []).map((v, i) => ({ verb: v, id: `${v}-${i + 1}` })))
const k = computed(() => Math.min(state.k, steps.value.length))
const buttons = computed(() => {
  const seen = []
  for (const s of steps.value) if (!seen.includes(s.verb)) seen.push(s.verb)
  return seen.map((verb) => {
    const mine = steps.value.map((s, i) => ({ ...s, i })).filter((s) => s.verb === verb)
    const upcoming = mine.find((s) => s.i >= k.value) ?? mine[mine.length - 1]
    return { id: upcoming.id, label: LABEL[verb], disabled: upcoming.i !== k.value }
  })
})
function press(id) { if (steps.value[k.value]?.id === id) state.k = k.value + 1 }
const TIMES = ['', 'once', 'twice', 'three times', 'four times']
const instruction = computed(() => {
  const left = (story.value?.verbs ?? []).slice(props.start)
  if (kind !== 'alone' && props.start > 0) {          // the steps left, in order
    const names = left.map((v) => LABEL[v])
    const tail = kind === 'shared' ? ' Count the parents.' : ''
    return `Press ${names.slice(0, -1).join(', ')}${names.length > 1 ? ', then ' : ''}${names[names.length - 1]}.${tail}`
  }
  if (kind !== 'alone') return {
    fork: 'Press the lit step. Count the lines into each new dot.',
    shared: 'Press commit twice, then merge. Count the parents.',
  }[kind]
  const verbs = left
  const n = verbs.filter((v) => v === 'commit').length
  return `Press commit ${TIMES[n] ?? `${n} times`}${verbs.includes('revert') ? ', then revert' : ''}.`
})

// ---- the picture ----
const box = usePlotBox()
const R = 6.5
const BRANCH = 'main'
const pic = computed(() => {
  const d = data.value
  const s = story.value
  const { w, h } = box
  const out = { dots: [], lines: [], paths: [], texts: [] }
  if (!s || !w || !h) return out
  const dot = (x, y, id, o = {}) => out.dots.push({ x, y, id, ...o })
  const line = (a, b, cls = '') => out.lines.push({ x1: a[0], y1: a[1], x2: b[0], y2: b[1], cls })
  const text = (x, y, t, cls = '', anchor = 'middle') => out.texts.push({ x, y, t, cls, anchor })

  if (kind === 'alone') {
    const shown = s.list.slice(0, k.value + 1)
    const y = Math.round(h * 0.52)
    const dx = Math.min(128, (w - 110) / (s.list.length - 1))
    const x0 = (w - dx * (s.list.length - 1)) / 2
    const X = (i) => x0 + i * dx
    if (shown.length > 1) line([X(0), y], [X(shown.length - 1), y], 'gd-lane')
    shown.forEach((c, i) => {
      dot(X(i), y, c.id, { solid: i === shown.length - 1 })
      text(X(i), y + 26, c.id, 'gd-code')
      text(X(i), y + 44, c.time, 'gd-t2')
      if (i === shown.length - 1) text(X(i) + 8, y - 15, BRANCH, 'gd-code gd-strong gd-tc1', 'start')
      if (c.reverts) {
        const j = s.list.findIndex((p) => p.id === c.reverts)
        const [a, b] = [X(i) - 4, X(j) + 4]
        const top = y - 46
        out.paths.push({ d: `M${a} ${y - 12}Q${(a + b) / 2} ${top - 22} ${b} ${y - 12}`, cls: 'gd-arrow' })
        out.paths.push({ d: arrowHead((a + b) / 2, top - 22, b, y - 12), cls: 'gd-arrow gd-arrow-head' })
        text((a + b) / 2, top - 4, 'reverts', 'gd-t2')
      }
    })
    return out
  }

  if (kind === 'shared') {
    const [base, first, second, merge] = s.list
    const y = Math.round(h * 0.5)
    const up = 40
    const P = { [base.id]: [96, y], [first.id]: [w * 0.44, y - up], [second.id]: [w * 0.58, y + up], [merge.id]: [w - 118, y] }
    const tone = (c) => (c.author === s.owner ? '' : 'c2')
    const shown = s.list.slice(0, k.value + 1)
    const elbow = (a, b, cls) => {                       // out of a dot at a slant, then along the lane
      const mid = a[1] === y ? [a[0] + 34, b[1]] : [b[0] - 34, a[1]]
      line(a, mid, cls)
      line(mid, b, cls)
    }
    for (const c of shown.slice(1)) for (const p of c.parents) if (P[p]) elbow(P[p], P[c.id], `gd-lane ${c.parents.length > 1 ? '' : tone(c) ? 'gd-lane-c2' : 'gd-lane-c1'}`)
    shown.forEach((c, i) => {
      const [x, yy] = P[c.id]
      dot(x, yy, c.id, { solid: i === shown.length - 1, c2: !!tone(c) })
      if (yy !== y) {                                    // on a lane: the words above it, or below
        const above = yy < y
        text(x, above ? yy - 16 : yy + 26, c.id, 'gd-code')
        text(x, above ? yy - 34 : yy + 44, `${c.author}, ${c.time}`, 'gd-t2')
      } else if (x < w / 2) {                            // where the lanes part: the words above, left of the lane
        text(x + 4, yy - 16, c.id, 'gd-code', 'end')
        text(x + 4, yy - 34, `${c.author}, ${c.time}`, 'gd-t2', 'end')
        // its own parent is not one of the commits drawn: a dashed stretch stands for it
        if (c.parents.length) line([x - 44, yy], [x - R, yy], 'gd-lane gd-lane-dashed')
      } else {                                           // where the lanes meet: the words beside the dot
        text(x + 15, yy + 5, c.id, 'gd-code', 'start')
        text(x + 15, yy + 23, `${c.author}, ${c.time}`, 'gd-t2', 'start')
        if (c.parents.length > 1) text(x + 15, yy - 14, plural(c.parents.length, 'parent'), 'gd-strong', 'start')
      }
    })
    return out
  }

  // fork: master above, the fork's branch below
  const f = w / 644
  const lane = 'gd-lane gd-lane-c2'
  const ym = Math.round(h * 0.27)
  const yb = Math.round(h * 0.67)
  const xBase = 50
  const xParent = w - 150
  const xSquash = w - 58
  line([xBase - 34, ym], [xBase - 12, ym], 'gd-lane gd-lane-dashed')
  line([xBase - 12, ym], [xBase + 26, ym], 'gd-lane')
  line([xBase + 26, ym], [xParent - 26, ym], 'gd-lane gd-lane-dashed')
  line([xParent - 26, ym], [k.value >= 4 ? xSquash : xParent + 26, ym], 'gd-lane')
  dot(xBase, ym, d.master_from)
  text(xBase, ym - 16, d.master_from, 'gd-code gd-strong')
  text(xBase + 38, ym - 16, utcWords(d.master_from_utc).day, 'gd-t2', 'start')
  // the dashed stretch: the commits between the two dots of master, neither of them counted
  text((xBase + xParent) / 2 + 12, ym - 16, plural(d.commits_between_on_master - 1, 'commit'), 'gd-t2')
  dot(xParent, ym, d.master_parent_of_squash)
  text(xParent, ym - 16, d.master_parent_of_squash, 'gd-code')
  // The branch, from its parents: a commit sits one column right of its parent
  // on the branch (in column 0 when its parent is on master); commits that
  // share a column are spread up and down, in the order of the file.
  const on = Object.fromEntries(d.branch.map((c) => [c.id, c]))
  const colOf = {}
  const column = (c) => (colOf[c.id] ??= 1 + Math.max(-1, ...c.parents.filter((p) => on[p]).map((p) => column(on[p]))))
  d.branch.forEach(column)
  const cols = 1 + Math.max(0, ...Object.values(colOf))
  // the last column made before the pull request was opened: its arrow stands right of it
  const colPR = Math.max(0, ...d.branch.filter((c, i) => s.at[i] === 1).map(column))
  const x0 = 118 * f
  const gap = 8 * f
  const dx = Math.min(68 * f, (w - 40 - x0 - gap) / Math.max(1, cols - 1))
  const SPREAD = 44
  const pos = Object.fromEntries(d.branch.map((c) => {
    const n = colOf[c.id]
    const sharing = d.branch.filter((o) => colOf[o.id] === n)
    return [c.id, [x0 + n * dx + (n > colPR ? gap : 0), yb + (sharing.indexOf(c) - (sharing.length - 1) / 2) * SPREAD]]
  }))
  const low = Math.max(...Object.values(pos).map((p) => p[1]))
  out.texts.push({ x: 0, y: ym - 46, anchor: 'start', cls: 'gd-code', parts: [{ t: `${d.upstream_repo} ` }, { t: d.base_branch, cls: 'gd-tc1 gd-strong' }] })
  out.texts.push({ x: 0, y: low + 62, anchor: 'start', cls: 'gd-code', parts: [{ t: `${d.fork_repo} ` }, { t: d.head_branch, cls: 'gd-tc2 gd-strong' }] })
  const shown = d.branch.filter((c, i) => s.at[i] <= k.value)
  // the branch leaves master at the base: no commit on it yet, no line to draw
  const first = shown.filter((c) => !c.parents.some((p) => on[p]))
  if (first.length) line([xBase, ym], [xBase + 38 * f, yb], lane)
  for (const c of first) line([xBase + 38 * f, yb], pos[c.id], lane)
  for (const c of shown) for (const p of c.parents) if (pos[p]) line(pos[p], pos[c.id], lane)
  shown.forEach((c, i) => {
    const [x, y] = pos[c.id]
    dot(x, y, c.id, { c2: true, solid: i === shown.length - 1 && k.value < 4 })
    text(x, y < yb ? y - 16 : y + 26, c.id, 'gd-code gd-t2')
  })
  const groups = [d.branch.filter((c, i) => s.at[i] === 1), d.branch.filter((c, i) => s.at[i] === 3)]
  groups.forEach((g) => {
    if (!g.length || !shown.includes(g[0])) return
    const xs = g.map((c) => pos[c.id][0])
    const under = Math.max(...g.map((c) => pos[c.id][1]))
    text((Math.min(...xs) + Math.max(...xs)) / 2, under + 46, utcWords(g[0].committer_utc).day, 'gd-t2')
  })
  if (k.value >= 2) {                                  // the pull request: from the branch into master
    const x = x0 + (colPR + 0.5) * dx + gap / 2
    out.lines.push({ x1: x, y1: yb - 10, x2: x, y2: ym + 12, cls: 'gd-arrow' })
    out.paths.push({ d: arrowHead(x, yb - 10, x, ym + 12), cls: 'gd-arrow gd-arrow-head' })
    const mid = (ym + yb) / 2
    const o = utcWords(d.pr_opened_utc)
    text(x + 12, mid - 16, `#${d.pull_request}`, 'gd-strong', 'start')
    text(x + 12, mid + 2, `opened ${o.day}, ${o.time} UTC`, 'gd-t2', 'start')
  }
  if (k.value >= 4) {                                  // the squash merge: one commit, one parent
    const m = utcWords(d.merged_utc)
    dot(xSquash, ym, d.squash, { solid: true })
    text(xSquash, ym - 16, d.squash, 'gd-code gd-strong gd-tc1')
    text(xSquash, ym + 28, plural(d.squash_parents, 'parent'), 'gd-strong')
    text(w - 2, ym - 46, `merged ${m.day}, ${m.time} UTC`, 'gd-t2', 'end')
  }
  return out
})

// ---- under the graph: what git log prints for the commits drawn ----
const log = computed(() => {
  const d = data.value
  const s = story.value
  if (!s || kind === 'fork') return null
  if (kind === 'alone') {
    const shown = new Set(s.list.slice(0, k.value + 1).map((c) => c.id))
    return { command: 'git log --oneline', rows: s.list.length, lines: d.outputs.log_final.split('\n').filter((l) => shown.has(l.split(' ')[0])) }
  }
  const all = d.outputs.log_graph.split('\n')
  const base = s.list[0].id
  const upTo = all.findIndex((l) => l.includes(base)) + 1
  return { command: 'git log --oneline --graph', rows: upTo, lines: k.value >= steps.value.length ? all.slice(0, upTo) : [] }
})

// ---- the readout ----
const rows = computed(() => {
  const d = data.value
  const s = story.value
  if (!s) return []
  if (kind === 'fork') {
    const n = d.branch.filter((c, i) => s.at[i] <= k.value).length
    const out = [{ label: 'branch commits', value: fmt(n) }]
    if (k.value >= 2) out.push({ label: 'pull request', value: `#${d.pull_request}` })
    if (k.value >= 4) {
      out.push({ stacked: 'squash merge', value: `${plural(n, 'commit')} → ${plural(1, 'commit')}` })
      out.push({ label: `parents of ${d.squash}`, value: fmt(d.squash_parents) })
      // the same count as the graph: its dashed stretch, and the dot the squash merge follows
      out.push({ note: `${plural(d.commits_between_on_master, 'other commit')} entered ${d.base_branch} meanwhile: ${fmt(d.commits_between_on_master - 1)} on the dashed stretch, then ${d.master_parent_of_squash}` })
    }
    return out
  }
  const shown = s.list.slice(0, k.value + 1)
  const last = shown[shown.length - 1]
  const out = [{ label: 'commits', value: fmt(shown.length) }, { label: `parents of ${last.id}`, value: fmt(last.parents.length) }]
  if (kind === 'alone') out.push({ label: `${BRANCH} is on`, value: last.id })
  if (last.reverts) out.push({ label: 'it undoes', value: last.reverts })
  return out
})
const label = computed(() => `commit graph: ${pic.value.dots.map((p) => p.id).join(', ')}`)
</script>

<template>
  <DemoFrame class="cg" :ready="ready" :instruction="instruction" side="13rem">
    <template #plot>
      <div class="gd-stack">
        <DemoPlot :box="box" plain :label="label">
          <g class="gd">
            <line v-for="(l, i) in pic.lines" :key="`l${i}`" :class="l.cls" :x1="l.x1" :y1="l.y1" :x2="l.x2" :y2="l.y2" />
            <path v-for="(p, i) in pic.paths" :key="`p${i}`" :class="p.cls" :d="p.d" />
            <circle v-for="p in pic.dots" :key="p.id" class="gd-dot" :class="{ 'gd-dot-c2': p.c2, 'gd-dot-solid': p.solid }" :cx="p.x" :cy="p.y" :r="R" />
            <text v-for="(t, i) in pic.texts" :key="`t${i}`" :class="t.cls" :x="t.x" :y="t.y" :text-anchor="t.anchor">
              <template v-if="t.parts"><tspan v-for="(q, j) in t.parts" :key="j" :class="q.cls">{{ q.t }}</tspan></template>
              <template v-else>{{ t.t }}</template>
            </text>
          </g>
        </DemoPlot>
        <div v-if="log" class="cg-log" :class="{ 'cg-hidden': !log.lines.length }">
          <div class="gd-head gd-mono">{{ log.command }}</div>
          <div class="gd-strip data-verbatim" :style="{ '--gd-rows': log.rows }">
            <div v-for="(l, i) in log.lines" :key="i" class="gd-row"><span class="gd-row-text">{{ l }}</span></div>
          </div>
        </div>
      </div>
    </template>
    <template #controls>
      <DemoButtons :buttons="buttons" :active="steps[k]?.id ?? null" @press="press" />
      <DemoButtons reset @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout>
        <template v-for="(r, i) in rows" :key="i">
          <div v-if="r.note" class="demo-row-note cg-note">{{ r.note }}</div>
          <div v-else-if="r.stacked" class="cg-cell">
            <div class="demo-row-label">{{ r.stacked }}</div>
            <div class="demo-row-value cg-left">{{ r.value }}</div>
          </div>
          <template v-else>
            <span class="demo-row-label">{{ r.label }}</span>
            <span class="demo-row-value">{{ r.value }}</span>
          </template>
        </template>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: every class starts with cg- (the shared parts are git-diagram.css). */
.cg-log { flex: 0 0 auto; min-width: 0; }
.cg-log .gd-strip { padding-left: 0.35rem; padding-right: 0.35rem; }
.cg-hidden { visibility: hidden; }
.cg-cell { min-width: 0; }
.cg .cg-left { text-align: left; }
.cg .cg-note { margin-top: 0.2rem; }
.gd tspan.gd-tc1 { fill: var(--c1); }
.gd tspan.gd-tc2 { fill: var(--c2); }
.gd tspan.gd-strong { font-weight: 700; }
</style>
