<!--
  PathWalk — a folder tree, the working directory in it, and what `cd` does
  with a path: the absolute path it names, the folder it lands in, or the
  shell's own message.

    <PathWalk src="p3_paths" start="nasa-log" class="fig-fill mt-sm"
              :files="['nasa-log/README.md', 'nasa-log/data/raw/jul95.log', 'nasa-log/results/']" />

  Props
    src     the data file: the home folder of each shell and the shells'
            messages, each with {path} for the path as typed (p3_paths.json,
            recorded from interactive shells by the week's data script)
    files   paths below the home folder; one ending in "/" is an empty folder
    start   the working directory at the opening, below the home folder
    shell   "zsh" or "gitbash": the shell at the opening
    syncId  a suffix for a second copy on one demo slide

  Draws the tree as indented rows from the root: the working directory marked,
  the chain from the root to it in the accent, the folder or file a typed path
  names outlined in --c2. Buttons run `cd` with their path; the field runs it
  on Enter (or the button "Enter"); two buttons fill the field. `cd` is done
  as zsh and bash do it: part by part, ".." one folder up (the root stays the
  root), "~" the home folder, "-" the directory before, no path the home
  folder; a part that is missing stops it with the "no such file" message, a
  file where a folder is needed with "not a directory", and the message
  carries the path as typed (a leading ~ replaced, as the shell does).

  Numbers checked (p3_paths.json; slides 9, 14 and 15 of week 3):
    opening            pwd /Users/you/nasa-log
    data/row           names /Users/you/nasa-log/data/row; zsh "cd: no such file or
                       directory: data/row"; the marker stays
    cd data/raw        pwd /Users/you/nasa-log/data/raw
    ../../results      from data/raw: /Users/you/nasa-log/results
    cd ..  cd ~        one folder up; /Users/you
    cd nasa-log        from ~ only; elsewhere "cd: no such file or directory: nasa-log"
    README.md          "cd: not a directory: README.md"
    Git Bash           /c/Users/you/…; "bash: cd: data/row: No such file or directory"
    -                  back to the directory before; the shell prints it: zsh with
                       the home folder as ~ ("~/nasa-log/data/raw"), bash in full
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
import { monoWidth } from 'slidev-addon-course/lib/monoText.js'

const props = defineProps({
  src: { type: String, required: true },
  files: { type: Array, default: () => [] },
  start: { type: String, default: '' },
  shell: { type: String, default: 'zsh' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!data.value?.home && !!data.value?.shells)
const parts = (p) => String(p ?? '').split('/').filter(Boolean)

// where the shell is: `up` folders above the home folder, or `path` below it
const state = useDemoSync(`PathWalk${props.syncId}`, {
  shell: props.shell,
  up: 0,
  path: parts(props.start),
  prev: null,
  typed: '',
  last: null,
})

const shellNames = computed(() => (data.value?.order ?? Object.keys(data.value?.shells ?? {})).filter((k) => data.value?.shells?.[k]))
const shell = computed(() => (data.value?.shells?.[state.shell] ? state.shell : shellNames.value[0]))
const homeText = computed(() => data.value?.home?.[shell.value] ?? '/')
const home = computed(() => parts(homeText.value))

// ---- the tree --------------------------------------------------------------------------------
const tree = computed(() => {
  const root = { name: '', dir: true, kids: new Map(), segs: [] }
  const add = (segs, dir) => {
    let at = root
    segs.forEach((name, i) => {
      if (!at.kids.has(name)) at.kids.set(name, { name, dir: dir || i < segs.length - 1, kids: new Map(), segs: segs.slice(0, i + 1) })
      at = at.kids.get(name)
    })
  }
  add(home.value, true)
  for (const f of props.files) add([...home.value, ...parts(f)], String(f).endsWith('/'))
  return root
})
const find = (segs) => {
  let at = tree.value
  for (const s of segs) { at = at.kids.get(s); if (!at) return null }
  return at
}
const byName = (a, b) => (a.name < b.name ? -1 : a.name > b.name ? 1 : 0)     // as `ls` lists them
const rows = computed(() => {
  const out = []
  const walk = (node, depth) => {
    out.push({ node, depth, key: `/${node.segs.join('/')}` })
    for (const kid of [...node.kids.values()].sort(byName)) walk(kid, depth + 1)
  }
  walk(tree.value, 0)
  return out
})

// ---- cd, as the shells do it ---------------------------------------------------------------------
const absOf = (where) => (where.up > 0 ? home.value.slice(0, Math.max(0, home.value.length - where.up)) : [...home.value, ...where.path])
const cwd = computed(() => absOf(state))
const text = (segs) => `/${segs.join('/')}`
function startOf(arg, from) {
  if (arg.startsWith('/')) return { segs: [], rest: arg }
  if (arg === '~' || arg.startsWith('~/')) return { segs: [...home.value], rest: arg.slice(1) }
  return { segs: [...from], rest: arg }
}
// the absolute path the words name, whether it exists or not
function named(arg, from) {
  if (arg === '') return [...home.value]
  const { segs, rest } = startOf(arg, from)
  for (const p of rest.split('/')) {
    if (p === '' || p === '.') continue
    if (p === '..') segs.pop()
    else segs.push(p)
  }
  return segs
}
// what cd finds: the folder, or why it stops
function walkTo(arg, from) {
  if (arg === '') return { kind: 'ok', segs: [...home.value] }
  const { segs, rest } = startOf(arg, from)
  for (const p of rest.split('/')) {
    if (p === '' || p === '.') continue
    if (p === '..') { segs.pop(); continue }
    const next = find([...segs, p])
    if (!next) return { kind: 'no_such_file' }
    if (!next.dir) return { kind: 'not_a_directory' }
    segs.push(p)
  }
  return { kind: 'ok', segs }
}
const whereOf = (segs) => {
  const h = home.value
  const inside = segs.length >= h.length && h.every((s, i) => segs[i] === s)
  return inside ? { up: 0, path: segs.slice(h.length) } : { up: h.length - segs.length, path: [] }
}
function cd(arg) {
  const from = { up: state.up, path: [...state.path] }
  state.typed = ''
  if (arg === '-') {
    if (!state.prev) return
    const back = state.prev
    state.prev = from
    state.up = back.up
    state.path = [...back.path]
    state.last = { arg, kind: 'ok', from }
    return
  }
  const got = walkTo(arg, absOf(from))
  state.last = { arg, kind: got.kind, from }
  if (got.kind !== 'ok') return
  const to = whereOf(got.segs)
  state.prev = from
  state.up = to.up
  state.path = to.path
}
function press(arg, e) {
  if (e?.detail) e.currentTarget.blur()               // a press with the pointer does not keep the keyboard
  cd(arg)
}
function setShell(id) {
  state.shell = id
  const most = parts(data.value?.home?.[id]).length
  if (state.up > most) state.up = most
}

// ---- the field -----------------------------------------------------------------------------------
// a path only: no spaces, no options; "~name" is read as "~/name"
const clean = (v) => String(v ?? '').replace(/[^A-Za-z0-9._~/-]/g, '').replace(/^~(?=[^/])/, '~/').replace(/^-(?=.)/, '').slice(0, 40)
const field = computed({ get: () => state.typed, set: (v) => { state.typed = clean(v) } })
function onKey(e) {
  e.stopPropagation()                                  // the keys are for the field, not for the deck
  if (e.key === 'Enter') { cd(state.typed); e.target.blur() }
  else if (e.key === 'Escape') e.target.blur()
}
function onInput(e) {
  field.value = e.target.value
  if (e.target.value !== state.typed) e.target.value = state.typed
}
const cdButtons = [
  { id: 'data/raw', label: 'cd data/raw' },
  { id: '..', label: 'cd ..' },
  { id: '~', label: 'cd ~' },
  { id: 'nasa-log', label: 'cd nasa-log' },
]
const fillButtons = [
  { id: 'fill:data/row', label: 'data/row' },
  { id: 'fill:../../results', label: '../../results' },
]
const fillOn = computed(() => (state.typed ? `fill:${state.typed}` : null))
const shellButtons = computed(() => shellNames.value.map((id) => ({ id, label: data.value.shells[id].label })))

// ---- what is shown ----------------------------------------------------------------------------------
// the path looked at: the one in the field (not run yet), else the last one run
const look = computed(() => {
  if (state.typed) {
    const got = walkTo(state.typed, cwd.value)
    return { arg: state.typed, run: false, kind: got.kind, names: named(state.typed, cwd.value), target: got.kind === 'ok' ? got.segs : null }
  }
  const last = state.last
  if (!last) return null
  if (last.arg === '-') return { arg: '-', run: true, kind: 'ok', names: cwd.value, target: null }
  return { arg: last.arg, run: true, kind: last.kind, names: named(last.arg, absOf(last.from)), target: null }
})
// a file the typed path names is outlined too, though cd will not enter it
const target = computed(() => {
  if (!look.value || look.value.run) return null
  const node = find(look.value.names)
  return node ? `/${node.segs.join('/')}` : null
})
// `cd -` prints the folder it went back to: {dir} in full, {tilde} with the home folder as ~
const printed = computed(() => {
  const l = look.value
  if (!l || !l.run || l.arg !== '-') return ''
  const dir = `/${cwd.value.join('/')}`
  const h = home.value
  const inside = cwd.value.length >= h.length && h.every((s, i) => cwd.value[i] === s)
  const tilde = inside ? `~${cwd.value.slice(h.length).map((s) => `/${s}`).join('')}` : dir
  return String(data.value.shells[shell.value].dash ?? '').replace('{dir}', dir).replace('{tilde}', tilde)
})
// a path that names the working directory itself (`..` at the root, `~` at home) changes nothing
const stayed = computed(() => !!state.last && state.last.kind === 'ok' && text(absOf(state.last.from)) === text(cwd.value))
const message = computed(() => {
  const l = look.value
  if (!l || !l.run || l.kind === 'ok') return ''
  const shown = l.arg.startsWith('~') ? homeText.value + l.arg.slice(1) : l.arg
  return String(data.value.shells[shell.value][l.kind] ?? '').replace('{path}', shown)
})
// a path in pieces that end in "/", so a long one wraps after a slash
const pieces = (segs) => (segs.length ? ['/', ...segs.map((s, i) => (i < segs.length - 1 ? `${s}/` : s))] : ['/'])

// ---- the drawing ---------------------------------------------------------------------------------
const box = usePlotBox()
const CW = monoWidth(15.625)
const lay = computed(() => {
  const n = rows.value.length || 1
  const rowH = Math.max(16, Math.min(27, (box.h - 4) / n))
  const top = Math.max(2, (box.h - n * rowH) / 2)
  const here = text(cwd.value)
  const chain = new Set(cwd.value.map((_, i) => text(cwd.value.slice(0, i + 1))).concat('/'))
  const h = text(home.value)
  const list = rows.value.map((r, i) => {
    const x = 22 + r.depth * 20
    const y = top + (i + 0.5) * rowH
    const label = r.node.name === '' ? '/' : r.node.name + (r.node.dir ? '/' : '')
    return {
      ...r,
      x,
      y,
      label,
      w: label.length * CW,
      here: r.key === here,
      chain: chain.has(r.key),
      target: r.key === target.value,
      home: r.key === h,
      disk: shell.value === 'gitbash' && r.depth === 1 && r.node.name.length === 1 ? `the disk ${r.node.name.toUpperCase()}:` : '',
      root: r.depth === 0,
    }
  })
  const at = new Map(list.map((r) => [r.key, r]))
  for (const r of list) {
    if (r.depth === 0) continue
    const p = at.get(text(r.node.segs.slice(0, -1)))
    r.elbow = `M${p.x + 5} ${p.y + rowH * 0.34}V${r.y}H${r.x - 5}`
  }
  return { list, rowH }
})
const label = computed(() => `The folder tree; the working directory is ${text(cwd.value)}`)
</script>

<template>
  <DemoFrame class="pw" :ready="ready" side="21rem" instruction="Press or type a path; say first what pwd will print.">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <g class="pw-tree">
          <path v-for="r in lay.list.filter((q) => q.elbow && !q.chain)" :key="'e' + r.key" class="pw-elbow" :d="r.elbow" />
          <path v-for="r in lay.list.filter((q) => q.elbow && q.chain)" :key="'c' + r.key" class="pw-elbow pw-on" :d="r.elbow" />
          <g v-for="r in lay.list" :key="r.key" :class="{ 'pw-chain': r.chain, 'pw-here': r.here, 'pw-file': !r.node.dir }">
            <rect v-if="r.here" class="pw-band" :x="r.x - 18" :y="r.y - lay.rowH / 2 + 1.5" :width="Math.max(0, box.w - r.x + 16)" :height="lay.rowH - 3" rx="3" />
            <path v-if="r.here" class="pw-marker" :d="`M${r.x - 13} ${r.y - 5}l7 5l-7 5z`" />
            <rect v-if="r.target" class="pw-target" :x="r.x - 4" :y="r.y - lay.rowH / 2 + 2.5" :width="r.w + 8" :height="lay.rowH - 5" rx="3" />
            <text class="pw-name" :x="r.x" :y="r.y" :textLength="r.w" dominant-baseline="central">{{ r.label }}</text>
            <text v-if="r.here" class="pw-note pw-note-here" :x="box.w - 8" :y="r.y" text-anchor="end" dominant-baseline="central">working directory</text>
            <text v-else-if="r.target" class="pw-note pw-note-target" :x="box.w - 8" :y="r.y" text-anchor="end" dominant-baseline="central">the path in the field</text>
            <text v-if="r.home || r.root || r.disk" class="pw-note" :x="r.x + r.w + 10" :y="r.y" dominant-baseline="central">{{ r.root ? 'the root' : r.home ? '= ~, the home folder' : r.disk }}</text>
          </g>
        </g>
      </DemoPlot>
    </template>

    <template #controls>
      <!-- the kit's button, written out: a label of DemoButtons reads "~" as the hat of its symbol markup -->
      <div class="demo-buttons" role="group" aria-label="cd">
        <button
          v-for="b in cdButtons"
          :key="b.id"
          type="button"
          class="demo-btn"
          :data-demo-button="b.id"
          @mousedown.prevent
          @pointerdown.stop
          @click="press(b.id, $event)"
        >{{ b.label }}</button>
      </div>
      <div class="pw-line">
        <label class="pw-field">
          <span class="pw-prompt">cd</span>
          <input
            class="pw-input"
            type="text"
            :value="field"
            maxlength="40"
            spellcheck="false"
            autocomplete="off"
            autocapitalize="off"
            aria-label="a path for cd"
            @input="onInput"
            @pointerdown.stop
            @keydown="onKey"
            @keyup.stop
          >
        </label>
        <DemoButtons :buttons="[{ id: 'enter', label: 'Enter', disabled: !state.typed }]" @press="cd(state.typed)" />
      </div>
      <DemoButtons label="fill the field" :buttons="fillButtons" :active="fillOn" @press="(id) => (state.typed = id.slice(5))" />
      <DemoButtons :buttons="shellButtons" :active="shell" reset @press="setShell" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout>
        <div class="pw-cell">
          <div class="pw-cell-label"><code>pwd</code> prints</div>
          <div class="pw-path"><template v-for="(p, i) in pieces(cwd)" :key="i">{{ p }}<wbr></template></div>
        </div>
        <div v-if="look && look.arg !== '-'" class="pw-cell">
          <div class="pw-cell-label"><code>{{ look.arg || 'cd' }}</code> names</div>
          <div class="pw-path pw-names"><template v-for="(p, i) in pieces(look.names)" :key="i">{{ p }}<wbr></template></div>
        </div>
        <div v-if="look && look.run" class="pw-cell">
          <div class="pw-cell-label">the shell prints</div>
          <div v-if="message" class="pw-path pw-message">{{ message }}</div>
          <div v-else-if="printed" class="pw-path">{{ printed }}</div>
          <div v-else class="pw-quiet">{{ stayed ? 'nothing: the working directory is the same' : 'nothing: the working directory changed' }}</div>
        </div>
        <div v-else-if="look" class="pw-cell">
          <div class="pw-quiet">not run yet: Enter runs <code>cd</code> on it</div>
        </div>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style scoped>
.pw-tree text { letter-spacing: 0; }
.pw-name { font-family: var(--font-mono); font-size: var(--fig-axis-label); fill: var(--fg); }
.pw-file .pw-name { fill: var(--fg-2); }
.pw-chain .pw-name { fill: var(--demo-c1); }
.pw-note { font-family: var(--font-sans); font-size: var(--fig-tick-label); fill: var(--dim); }
.pw-note-here { fill: var(--demo-c1); }
.pw-note-target { fill: var(--demo-c2); }
.pw-elbow { fill: none; stroke: var(--hair-strong); stroke-width: 1.2; }
.pw-elbow.pw-on { stroke: var(--demo-c1); stroke-width: 1.8; }
.pw-band { fill: color-mix(in srgb, var(--demo-c1) 13%, transparent); stroke: none; }
.pw-marker { fill: var(--demo-c1); stroke: none; }
.pw-target { fill: none; stroke: var(--demo-c2); stroke-width: 1.5; }

.pw-line { display: flex; align-items: center; gap: 0.3rem; min-width: 0; }
.pw-field { display: flex; align-items: baseline; gap: 0.45rem; flex: 1 1 0; min-width: 0; }
.pw-prompt { font-family: var(--font-mono); font-size: 0.9rem; color: var(--dim); }
.pw-input {
  flex: 1 1 0;
  min-width: 0;
  font-family: var(--font-mono);
  font-size: 0.9rem;
  line-height: 1.25;
  color: var(--fg);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.12rem 0.5rem;
  user-select: text;
  -webkit-user-select: text;
}
.pw-input:focus { outline: none; border-color: var(--accent); }
.pw-cell { display: flex; flex-direction: column; margin-bottom: 0.3rem; min-width: 0; }
.pw-cell-label { color: var(--dim); font-size: 0.85rem; line-height: 1.25; }
.pw-cell-label code,
.pw-quiet code { font-family: var(--font-mono); font-size: inherit; color: var(--fg-2); background: none; border: none; padding: 0; }
.pw-path { font-family: var(--font-mono); font-size: 0.9rem; line-height: 1.25; color: var(--fg); overflow-wrap: anywhere; }
.pw-names { color: var(--demo-c2); }
.pw-message { color: var(--warn); }
.pw-quiet { color: var(--dim); font-size: 0.85rem; line-height: 1.25; }
</style>
