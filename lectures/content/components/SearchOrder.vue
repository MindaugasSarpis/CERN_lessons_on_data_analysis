<!--
  SearchOrder — a name is looked up in places, in order, and the first place
  that holds it answers: Python looks for a module on three shelves, the shell
  looks for `python` in the folders of PATH. A name found nowhere is an error.

    <SearchOrder src="p4_search" class="fig-fill mt-sm" />
    <SearchOrder src="p4_search" mode="python" class="fig-fill mt-sm" />

  Props
    src      the data file
    mode     "import" (default): the three shelves of `import`, numbered in
             the order of the search, and a button an import
             "python": two rows. Row 1, the folders of PATH in order and the
             first one that holds a python; row 2, that python's three shelves
    envs     the environments the switch offers, ids of the file's `envs`,
             the first one chosen at the start (default "analysis,installed";
             in mode "python" "base,analysis,installed")
    name     mode "python": the module of the second button (default: the
             last of the file's `imports`)
    place    the word for one place of `import` in the result line and the
             readout: "found in shelf 2" (default "shelf")
    labels   names shown for the environments instead of the file's labels,
             "id:name" pairs (e.g. "analysis:new environment"); default none
    syncId   a suffix for a second copy on one slide

  A press sends a marker with the name along the row, a place every 0.36 s
  (at once with "reduce motion"). The place that holds the name is lit, its
  chip too, and the places after it are dimmed: they are not searched. A name
  on no shelf: the marker passes the last one and the file's `error` shows in
  --warn. The switch changes what the third shelf holds (and, in mode
  "python", the first folder of PATH) and runs the last press again.

  Every name, folder, count and message comes from the file; the component
  holds none. What it works out:
    the shelf of a name   the first shelf whose `names` hold it; the shelf
                          without `names` takes `envs.<id>.packages`
    the PATH of an env    `path.<key>` whose `python` ends with
                          "<envs.<id>.prefix>/bin/python"
    the folder of python  the folder f of `folders` with `python` ending " f/python"
    a folder's programs   the key of the file named as the folder's last
                          part (`condabin`)
  Texts go to the readout through the kit's symbol markup: a name with "_"
  or "*" in it would be read as a subscript or an italic there.

  Numbers checked (data2027/p4_search.json; p4.json search.sys_path,
  search.stdlib_names, search.no_site_numpy, conda.python_only_env,
  conda.machine_imports_adds, conda.miniforge_base, conda.path_base,
  conda.path_analysis, conda.type_python, py.module_not_found_numpy):
    shelves: 1 the script's folder (co2.py, rise.py, sdev_mean.py), 2 the
      standard library, …/lib/python3.14 (math, csv, os; 297 module names),
      3 the environment's packages, …/lib/python3.14/site-packages
    import co2: shelf 1; import math: shelf 2
    import numpy: analysis (pip; 23 conda packages) and base (conda, mamba,
      pip; 114) end with ModuleNotFoundError: No module named 'numpy';
      analysis + install (numpy, pandas, matplotlib, pip; 138): shelf 3
    PATH of base: …/bin, …/condabin, /usr/local/bin: python is …/bin/python
    PATH of analysis: …/envs/analysis/bin, …/condabin, /usr/local/bin:
      python is …/envs/analysis/bin/python; …/condabin holds conda and mamba
-->
<script setup>
import { computed, onBeforeUnmount, ref, watch } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  mode: { type: String, default: 'import' },
  envs: { type: String, default: '' },
  name: { type: String, default: '' },
  place: { type: String, default: 'shelf' },
  labels: { type: String, default: '' },
  syncId: { type: String, default: '' },
})

const py = props.mode === 'python'
const asked = (props.envs || (py ? 'base,analysis,installed' : 'analysis,installed')).split(',').map((s) => s.trim()).filter(Boolean)

const data = useData(() => props.src)
const ready = computed(() => Boolean(data.value?.shelves?.length && asked.some((id) => data.value.envs?.[id])))
const envIds = computed(() => asked.filter((id) => data.value?.envs?.[id]))

// last: the button pressed last (a module's name; in mode "python" also 'python'); n counts the presses
const state = useDemoSync(`SearchOrder${props.syncId}`, { env: asked[0] ?? '', last: null, n: 0 })
const envId = computed(() => (envIds.value.includes(state.env) ? state.env : envIds.value[0]))
const relabel = Object.fromEntries(props.labels.split(',').map((p) => p.split(':').map((x) => x.trim())).filter((p) => p.length === 2 && p[0]))
const envLabel = (id) => relabel[id] ?? data.value?.envs?.[id]?.label ?? ''
const env = computed(() => data.value?.envs?.[envId.value] ?? null)

// ---- the places ----
const shelves = computed(() => (data.value?.shelves ?? []).map((s) => {
  const names = s.names ?? env.value?.packages ?? []
  return { ...s, names, shown: s.files ?? names, own: Boolean(s.names), more: Boolean(s.names && s.count > s.names.length) }
}))
const shelfOf = (name) => shelves.value.findIndex((s) => s.names.includes(name))
const path = computed(() => {
  const all = data.value?.path ?? {}
  const prefix = env.value?.prefix
  return Object.values(all).find((p) => p.python.endsWith(` ${prefix}/bin/python`)) ?? all[envId.value] ?? null
})
const folders = computed(() => path.value?.folders ?? [])
const pythonAt = computed(() => folders.value.findIndex((f) => path.value.python.endsWith(` ${f}/python`)))
const program = computed(() => (path.value?.python ?? '').split('/').pop() || 'python')
const modName = computed(() => props.name || (data.value?.imports ?? []).slice(-1)[0] || '')
const imported = computed(() => (py ? (state.last && state.last !== program.value ? state.last : null) : state.last))

// ---- the search: one leg a row, n stops each (the place that answers, or one past the last) ----
const STEP = 360          // ms a place
const MOVE = 240          // of them on the way
const stops = (at, places) => (at >= 0 ? at + 1 : places + 1)
const legs = computed(() => {
  if (!state.last || !ready.value) return []
  const imp = () => ({ row: 'import', n: stops(shelfOf(imported.value), shelves.value.length) })
  if (!py) return [imp()]
  const first = { row: 'path', n: stops(pythonAt.value, folders.value.length) }
  return imported.value && pythonAt.value >= 0 ? [first, imp()] : [first]
})
const clock = ref(Infinity)                        // ms since the press; Infinity: at rest, the search done
const ease = (u) => 1 - (1 - u) ** 3
const timeline = computed(() => {
  const out = {}
  let t0 = 0
  for (const leg of legs.value) {
    const t = clock.value - t0
    const n = leg.n
    if (t === Infinity) out[leg.row] = { n, pos: n, reached: n }
    else if (t <= 0) out[leg.row] = { n, pos: 0, reached: 0 }
    else {
      const k = Math.min(n, Math.floor(t / STEP))
      out[leg.row] = { n, pos: k >= n ? n : k + ease(Math.min(1, (t - k * STEP) / MOVE)), reached: Math.min(n, Math.floor((t + STEP - MOVE) / STEP)) }
    }
    t0 += n * STEP
  }
  return out
})
const done = (row) => { const t = timeline.value[row]; return Boolean(t && t.reached === t.n) }

let raf = 0
let endTimer = 0
function rest() {
  if (raf) cancelAnimationFrame(raf)
  if (endTimer) clearTimeout(endTimer)
  raf = 0
  endTimer = 0
  clock.value = Infinity
}
function play() {
  rest()
  if (!state.$live || !legs.value.length) return
  if (typeof window === 'undefined' || window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) return
  const total = legs.value.reduce((s, l) => s + l.n, 0) * STEP - (STEP - MOVE)
  const t0 = performance.now()
  clock.value = 0
  const frame = (now) => {
    const t = now - t0
    if (t >= total) { rest(); return }
    clock.value = Math.max(0, t)
    raf = requestAnimationFrame(frame)
  }
  raf = requestAnimationFrame(frame)
  endTimer = setTimeout(rest, total + 400)         // a window whose frames are held back still ends
}
watch(() => [state.last, state.env, state.n], play)
onBeforeUnmount(rest)

function press(id) {
  state.last = id
  state.n += 1
}
function choose(id) {
  state.env = id
  state.n += 1
}
function reset() { rest(); state.$reset() }

// ---- the drawing ----
// The sizes of the style below, in px, for placing the text: the theme's --font-size-lg of the card
// text, the figures' axis label and tick label; a letter's width in the mono and in the sans face.
const SIZE = { big: 18.88, mid: 15.625, small: 13.75 }
const ADV = { mono: 0.612, sans: 0.53 }
const wide = (text, size, face = 'sans') => String(text).length * SIZE[size] * ADV[face]
const fit = (text, room, sizes, face) => sizes.find((s) => wide(text, s, face) <= room) ?? sizes[sizes.length - 1]
// Lines of at most `room` px: broken at a space, or after a "/" in a path.
function wrap(text, room, size, face) {
  const s = String(text ?? '')
  const max = Math.max(4, Math.floor(room / (SIZE[size] * ADV[face])))
  if (s.length <= max) return [s]
  const parts = s.includes(' ') ? s.match(/[^ ]+ ?/g) : s.match(/[^/]*\/?/g).filter(Boolean)
  const lines = ['']
  for (const p of parts) {
    const k = lines.length - 1
    if (lines[k] && (lines[k] + p).trimEnd().length > max) lines.push(p)
    else lines[k] += p
  }
  return lines.map((l) => l.trimEnd())
}
const GAP = 10
const maxChips = computed(() => Math.max(1, ...shelves.value.filter((s) => s.own).map((s) => s.shown.length + (s.more ? 1 : 0)), ...envIds.value.map((id) => data.value.envs[id].packages.length)))
const footOf = (s) => {
  if (s.own) return s.count ? [`${fmt(s.count)} module names`] : []
  return env.value ? [envLabel(envId.value), `${fmt(env.value.count)} conda packages`] : []
}

// a shelf of `import`, tall: its name, its folder, a chip a name, the count at the foot
function tallShelf(s, lit) {
  return (x, y, w, h) => {
    const pad = 12
    const room = w - 2 * pad
    const texts = []
    const chips = []
    let yy = y + pad
    wrap(s.name, room, 'mid', 'sans').slice(0, 2).forEach((t, k) => texts.push({ cls: 'so-name so-mid', x: x + pad, y: yy + 10 + 20 * k, t }))
    yy += 46
    wrap(s.folder, room, 'small', 'mono').slice(0, 2).forEach((t, k) => texts.push({ cls: 'so-folder so-small', x: x + pad, y: yy + 9 + 18 * k, t }))
    yy += 44
    const foot = footOf(s)
    const footTop = y + h - pad - 2 * 18 - 4
    foot.forEach((t, k) => texts.push({ cls: k === foot.length - 1 ? 'so-foot so-small' : 'so-foot so-foot-name so-small', x: x + pad, y: y + h - pad - 9 - 18 * (foot.length - 1 - k), t }))
    const pitch = Math.max(20, Math.min(36, (footTop - yy) / maxChips.value))
    const size = pitch >= 29 ? 'big' : pitch >= 25 ? 'mid' : 'small'
    s.shown.forEach((t, k) => chips.push({ x: x + pad, y: yy + k * pitch, w: Math.min(room, wide(t, size, 'mono') + 20), h: pitch - 5, t, size, on: lit === s.names[k] }))
    if (s.more) texts.push({ cls: `so-more so-${size}`, x: x + pad + 10, y: yy + s.shown.length * pitch + (pitch - 5) / 2 - 3, t: '…' })
    return { texts, chips }
  }
}
// the same shelf in the second row of mode "python": its name, the chips in lines, the count
function lowShelf(s, lit) {
  return (x, y, w, h) => {
    const pad = 9
    const room = w - 2 * pad
    const texts = []
    const chips = []
    wrap(s.name, room, 'mid', 'sans').slice(0, 2).forEach((t, k) => texts.push({ cls: 'so-name so-mid', x: x + pad, y: y + pad + 9 + 19 * k, t }))
    const foot = footOf(s).slice(-1)
    const tight = h < 136
    if (!tight) foot.forEach((t) => texts.push({ cls: 'so-foot so-small', x: x + pad, y: y + h - pad - 7, t }))
    let cx = x + pad
    let cy = y + pad + 44
    const put = (t, on, more) => {
      const cw = more ? 16 : wide(t, 'mid', 'mono') + 16
      if (cx > x + pad && cx + cw > x + pad + room) { cx = x + pad; cy += 29 }
      if (more) texts.push({ cls: 'so-more so-mid', x: cx + 2, y: cy + 9, t })
      else chips.push({ x: cx, y: cy, w: cw, h: 24, t, size: 'mid', on })
      cx += cw + 6
    }
    s.shown.forEach((t, k) => put(t, lit === s.names[k], false))
    if (s.more) put('…', false, true)
    return { texts, chips }
  }
}
// a folder of PATH: its path and the programs known to be in it
function folderBox(f, k, lit) {
  return (x, y, w) => {
    const pad = 9
    const room = w - 2 * pad
    const size = fit(f, room, ['mid', 'small'], 'mono')
    const texts = [{ cls: `so-path so-${size}`, x: x + pad, y: y + pad + 9, t: f }]
    const last = f.split('/').pop()
    const names = [...(k === pythonAt.value ? [program.value] : []), ...(Array.isArray(data.value?.[last]) ? data.value[last] : [])]
    let cx = x + pad
    const chips = names.map((t) => {
      const c = { x: cx, y: y + pad + 23, w: wide(t, 'mid', 'mono') + 16, h: 24, t, size: 'mid', on: lit && k === pythonAt.value && t === program.value }
      cx += c.w + 6
      return c
    })
    return { texts, chips }
  }
}

const box = usePlotBox()
const geo = computed(() => {
  const { w: W, h: H } = box
  if (!ready.value || W < 320 || H < 220) return null
  const tl = timeline.value
  function row({ id, y, boxH, items, at, pill, result, wait, resultH }) {
    const n = items.length
    const bw = (W - (n - 1) * GAP) / n
    const by = y + 14
    const top = y + 30
    const t = tl[id]
    const reached = t ? t.reached : 0
    const boxes = items.map((draw, i) => {
      const x = i * (bw + GAP)
      const st = reached > i ? (i === at ? 'found' : 'passed') : t && at >= 0 && reached === at + 1 ? 'later' : 'idle'
      return { i, x, y: top, w: bw, h: boxH, sx: x + 13, state: st, ...draw(x, top, bw, boxH) }
    })
    let mark = null
    if (t && t.pos > 0) {
      const pw = wide(pill, 'mid', 'mono') + 18
      const docks = [-pw - 4, ...boxes.map((b) => b.x + 30), W - pw - 18]
      const k = Math.min(docks.length - 1, Math.floor(t.pos))
      const x = k >= docks.length - 1 ? docks[k] : docks[k] + (docks[k + 1] - docks[k]) * (t.pos - k)
      mark = { x, y: by - 12, w: pw, t: pill, warn: at < 0 && reached === n + 1 }
    }
    const res = result && t && reached === t.n ? { ...result, x: 0.5, y: top + boxH + 6, w: W - 1, h: resultH } : null
    return { id, by, boxes, mark, res, wait, rail: `M0 ${by}H${W - 7}`, arrow: `M${W - 13} ${by - 5}L${W - 5} ${by}L${W - 13} ${by + 5}` }
  }
  const at = imported.value ? shelfOf(imported.value) : -1
  const lit = done('import') ? imported.value : null
  const found = (size) => {
    if (!imported.value) return null
    if (at < 0) return { tone: 'warn', mono: true, t: data.value.error, size: fit(data.value.error, W - 30, [size, 'mid', 'small'], 'mono') }
    const s = shelves.value[at]
    const t = `found in ${props.place} ${at + 1}, ${s.name}: ${s.shown[s.names.indexOf(imported.value)]}`
    return { tone: 'accent', t, size: fit(t, W - 30, [size, 'mid', 'small'], 'sans') }
  }
  if (!py) {
    const resultH = 40
    return { rows: [row({ id: 'import', y: 0, boxH: H - 30 - 6 - resultH - 1, resultH, items: shelves.value.map((s) => tallShelf(s, lit)), at, pill: imported.value ?? '', result: found('big') })] }
  }
  const folderH = 62
  const r1 = 26
  const r2 = 32
  const y2 = 30 + folderH + 6 + r1 + 8
  const answered = done('path') && pythonAt.value >= 0
  return {
    rows: [
      row({ id: 'path', y: 0, boxH: folderH, resultH: r1, items: folders.value.map((f, k) => folderBox(f, k, done('path'))), at: pythonAt.value, pill: program.value,
        result: pythonAt.value >= 0 ? { tone: 'accent', mono: true, t: path.value.python, size: fit(path.value.python, W - 30, ['mid', 'small'], 'mono') } : null }),
      row({ id: 'import', y: y2, boxH: H - y2 - 30 - 6 - r2 - 1, resultH: r2, items: shelves.value.map((s) => lowShelf(s, lit)), at, pill: imported.value ?? '', result: found('mid'), wait: !answered }),
    ],
  }
})

// ---- the controls and the readout ----
const runButtons = computed(() => (py
  ? [{ id: program.value, label: program.value }, { id: modName.value, label: `import ${modName.value}` }]
  : (data.value?.imports ?? []).map((name) => ({ id: name, label: `import ${name}` }))))
const envButtons = computed(() => envIds.value.map((id) => ({ id, label: envLabel(id) })))
const envRow = computed(() => {
  const e = env.value
  if (!e) return []
  const count = `${fmt(e.count)} conda packages`
  return [{ label: 'environment', value: envLabel(envId.value), note: e.command ? `after ${e.command}: ${count}` : count }]
})
const importRow = (label) => {
  const name = imported.value
  if (!name) return { label, value: '–', tone: 'dim' }
  if (!done('import')) return { label, value: '…', tone: 'dim' }
  const at = shelfOf(name)
  if (at < 0) return { label, value: `no ${props.place}`, tone: 'warn', note: data.value.error }
  return { label, value: `${props.place} ${at + 1}`, tone: 'accent', note: shelves.value[at].folder }
}
const readout = computed(() => {
  if (!ready.value) return []
  if (!py) return [{ label: 'statement', value: imported.value ? `import ${imported.value}` : '–', tone: imported.value ? undefined : 'dim' }, importRow('found in'), ...envRow.value]
  const ran = Boolean(state.last)
  const first = !ran ? { label: program.value, value: '–', tone: 'dim' }
    : !done('path') ? { label: program.value, value: '…', tone: 'dim' }
      : pythonAt.value < 0 ? { label: program.value, value: 'no folder', tone: 'warn' }
        : { label: program.value, value: `folder ${pythonAt.value + 1} of PATH`, tone: 'accent', note: path.value.python }
  return [first, importRow(`import ${modName.value}`), ...envRow.value]
})
const label = computed(() => {
  if (!ready.value) return ''
  const places = `${shelves.value.length} places searched in order for a module, environment ${envLabel(envId.value)}`
  if (!imported.value) return py && state.last ? `${path.value?.python}; ${places}` : places
  const at = shelfOf(imported.value)
  return `${places}: import ${imported.value}, ${at < 0 ? data.value.error : `found in place ${at + 1}, ${shelves.value[at].name}`}`
})
const instruction = py ? 'Press python, then the import, in each environment.' : 'Press an import, then switch the environment.'
</script>

<template>
  <DemoFrame class="so" :ready="ready" side="17rem" :instruction="instruction">
    <template #plot>
      <DemoPlot :box="box" plain :label="label">
        <g v-if="geo" class="so-draw">
          <g v-for="r in geo.rows" :key="r.id" class="so-row" :class="{ 'so-wait': r.wait }">
            <path class="so-rail" :d="r.rail" />
            <path class="so-rail" :d="r.arrow" />
            <g v-for="b in r.boxes" :key="b.i" class="so-box" :class="`so-${b.state}`">
              <circle class="so-stop" :cx="b.sx" :cy="r.by" r="12" />
              <text class="so-num so-mid" :x="b.sx" :y="r.by" text-anchor="middle" dominant-baseline="central">{{ b.i + 1 }}</text>
              <rect class="so-shelf" :x="b.x + 1" :y="b.y" :width="b.w - 2" :height="b.h" rx="6" />
              <text v-for="(t, k) in b.texts" :key="`t${k}`" :class="t.cls" :x="t.x" :y="t.y" dominant-baseline="central">{{ t.t }}</text>
              <g v-for="c in b.chips" :key="c.t" class="so-chip" :class="{ 'so-chip-on': c.on }">
                <rect :x="c.x" :y="c.y" :width="c.w" :height="c.h" rx="4" />
                <text :class="`so-${c.size}`" :x="c.x + c.w / 2" :y="c.y + c.h / 2" text-anchor="middle" dominant-baseline="central">{{ c.t }}</text>
              </g>
            </g>
            <g v-if="r.mark" class="so-mark" :class="{ 'so-mark-warn': r.mark.warn }">
              <rect :x="r.mark.x" :y="r.mark.y" :width="r.mark.w" height="24" rx="12" />
              <text class="so-mid" :x="r.mark.x + r.mark.w / 2" :y="r.mark.y + 12" text-anchor="middle" dominant-baseline="central">{{ r.mark.t }}</text>
            </g>
            <g v-if="r.res" class="so-res" :class="[`so-res-${r.res.tone}`, { 'so-res-mono': r.res.mono }]">
              <rect v-if="r.res.tone === 'warn'" :x="r.res.x" :y="r.res.y" :width="r.res.w" :height="r.res.h" rx="5" />
              <text :class="`so-${r.res.size}`" :x="r.res.tone === 'warn' ? 14 : 2" :y="r.res.y + r.res.h / 2" dominant-baseline="central">{{ r.res.t }}</text>
            </g>
          </g>
        </g>
      </DemoPlot>
    </template>
    <template #controls>
      <DemoButtons class="so-run" :buttons="runButtons" :active="state.last" @press="press" />
      <DemoButtons :buttons="envButtons" :active="envId" reset @press="choose" @reset="reset" />
    </template>
    <template #readout>
      <DemoReadout :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
/* the error under a warn value is Python's line: in mono, as the sans face draws ' (U+0027) slanted */
.so :deep(.demo-tone-warn + .demo-row-note) { font-family: var(--font-mono); }
.so-draw text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; letter-spacing: 0; }
.so-draw .so-big { font-size: calc(var(--card-text) * 1.18); }        /* the theme's --font-size-lg, of 1rem */
.so-draw .so-mid { font-size: var(--fig-axis-label); }
.so-draw .so-small { font-size: var(--fig-tick-label); }
.so-rail { fill: none; stroke: var(--hair-strong); stroke-width: 1.5; stroke-linecap: round; stroke-linejoin: round; }
.so-stop { fill: var(--bg); stroke: var(--dim); stroke-width: 1.5; }
.so-num { fill: var(--fg-2); font-weight: 600; }
.so-shelf { fill: var(--panel); stroke: var(--hair-strong); stroke-width: 1; }
.so-name { fill: var(--fg); font-weight: 600; }
.so-draw .so-folder, .so-draw .so-path { font-family: var(--font-mono); }
.so-folder { fill: var(--dim); }
.so-path { fill: var(--fg); }
.so-foot, .so-more { fill: var(--dim); }
.so-foot.so-foot-name { fill: var(--fg-2); }
.so-chip rect { fill: none; stroke: var(--hair-strong); stroke-width: 1; }
.so-draw .so-chip text { font-family: var(--font-mono); fill: var(--fg); }
.so-chip.so-chip-on rect { fill: var(--demo-c1); stroke: var(--demo-c1); }
.so-chip.so-chip-on text { fill: var(--bg); font-weight: 700; }
/* the place that answers; the ones passed without the name; the ones after it, not searched */
.so-found .so-shelf { stroke: var(--demo-c1); stroke-width: 2; fill: color-mix(in srgb, var(--demo-c1) 13%, transparent); }
.so-found .so-stop { fill: var(--demo-c1); stroke: var(--demo-c1); }
.so-found .so-num { fill: var(--bg); }
.so-passed > :not(.so-stop, .so-num) { opacity: 0.62; }
.so-later { opacity: 0.38; }
.so-wait { opacity: 0.38; }
.so-mark rect { fill: var(--demo-c1); }
.so-draw .so-mark text { font-family: var(--font-mono); font-weight: 700; fill: var(--bg); }
.so-mark.so-mark-warn rect { fill: var(--warn); }
.so-res-accent text { fill: var(--demo-c1); }
.so-res-warn rect { fill: color-mix(in srgb, var(--warn) 12%, transparent); stroke: var(--warn); stroke-width: 1.5; }
.so-res-warn text { fill: var(--warn); }
.so-draw .so-res-mono text { font-family: var(--font-mono); }
/* the buttons of the statements: one under the other, the width of the column */
.so-run { flex-direction: column; align-items: stretch; }
.so-run :deep(.demo-btn) { text-align: left; font-size: var(--card-text); padding: 0.22rem 0.6rem; }
</style>
