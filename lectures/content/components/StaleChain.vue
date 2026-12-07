<!--
  StaleChain — which steps of the weather chain are out of date, and what one
  command reruns: the rule a build tool such as Snakemake follows.

    <StaleChain />                           all up to date, times as on the slide
    <StaleChain class="fig-fill mt-sm" />    on a `class: fill` slide: takes the rest of it
    <StaleChain sync-id="b" />               two on one slide need different ids

  Props: syncId.

  The chain is the one of the slide "The Fit as a Chain of Files" (Lecture 9):
  weather.csv —check_hours.py→ hours_checked.csv —yearly_means.py→
  yearly_means.csv, which fit_line.py turns into fit.txt and plot_fit.py into
  fit.svg. Files are boxes; each script hangs on its arrow. Every file and
  script shows the time it was last saved, t = …: the four scripts 1,
  weather.csv 5, hours_checked.csv 6, yearly_means.csv 7, fit.txt and fit.svg
  8 (the times of the old table "A Step Out of Date"), so all is up to date.

  A step is out of date when one of its inputs, data or script, was saved after
  its output. Click weather.csv ("new file") or a script ("saved") to save it
  now: the clock goes up by 1 for each action, so the first edit is t = 9.
  An out-of-date step and its output are drawn in the warning colour; the
  steps after it, faint, say "will follow". "run" reruns one out-of-date step
  (the first in the chain's order): its output gets the next time, so the next
  step may become out of date. "run all" runs them one by one (every 0.6 s),
  "reset" goes back to the start. The line under the chain says what was
  saved, what ran and what is still out of date.

  Cases (checked): fit_line.py saved at 9 → only fit_line.py runs (fit.txt 10),
  fit.svg stays 8; plot_fit.py → only plot_fit.py; yearly_means.py →
  yearly_means.py, fit_line.py, plot_fit.py (10, 11, 12); weather.csv or
  check_hours.py → all four (10, 11, 12, 13).

  In presenter mode the audience window follows the presenter's clicks
  (BroadcastChannel, same browser), as FitLine.vue does. The type and colours
  are the slides' (theme/styles/tokens.css).
-->
<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'

const props = defineProps({
  // Two StaleChains on one slide need different ids (presenter ↔ audience sync).
  syncId: { type: String, default: '' },
})

// ---- the chain -------------------------------------------------------------------------
const FILES = {
  weather: 'weather.csv',
  hours: 'hours_checked.csv',
  means: 'yearly_means.csv',
  fit: 'fit.txt',
  svg: 'fit.svg',
}
// In the chain's order: a step runs only after the steps before it.
const STEPS = [
  { id: 'check', script: 'check_hours.py', inp: 'weather', out: 'hours' },
  { id: 'yearly', script: 'yearly_means.py', inp: 'hours', out: 'means' },
  { id: 'fit', script: 'fit_line.py', inp: 'means', out: 'fit' },
  { id: 'plot', script: 'plot_fit.py', inp: 'means', out: 'svg' },
]
// Last saved: the scripts at 1, then each file after the one it is made from.
const START = { check: 1, yearly: 1, fit: 1, plot: 1, weather: 5, hours: 6, means: 7, fit_out: 8, svg: 8 }
// A file and a script may share a name (fit); files are kept under "f:".
const startTimes = () => ({
  'f:weather': START.weather, 'f:hours': START.hours, 'f:means': START.means,
  'f:fit': START.fit_out, 'f:svg': START.svg,
  's:check': START.check, 's:yearly': START.yearly, 's:fit': START.fit, 's:plot': START.plot,
})
const START_CLOCK = 8
const RUN_EVERY = 600                                    // ms between steps of "run all"
const reduceMotion = typeof window !== 'undefined'
  && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches

const times = ref(startTimes())
const clock = ref(START_CLOCK)
const ran = ref([])                                      // scripts run since the last edit
const last = ref(null)                                   // { kind: 'new' | 'saved' | 'ran', name, t }
const fresh = ref('')                                    // the key whose time changed last

const isStale = (s, t = times.value) =>
  Math.max(t['s:' + s.id], t['f:' + s.inp]) > t['f:' + s.out]
const stale = computed(() => STEPS.filter((s) => isStale(s)).map((s) => s.id))
// Will follow: a step after an out-of-date step (its input is the output of one
// that is out of date or will follow), not out of date itself.
const follow = computed(() => {
  const hit = new Set(stale.value)
  const out = []
  for (const s of STEPS) {
    if (hit.has(s.id)) continue
    if (STEPS.some((p) => hit.has(p.id) && p.out === s.inp)) { hit.add(s.id); out.push(s.id) }
  }
  return out
})
const stateOf = (id) => (stale.value.includes(id) ? 'stale' : follow.value.includes(id) ? 'follow' : 'ok')
const fileState = (key) => {
  const s = STEPS.find((p) => p.out === key)
  return s ? stateOf(s.id) : 'ok'
}
const stepOf = (id) => STEPS.find((s) => s.id === id)

// ---- actions -------------------------------------------------------------------------------
let timer = 0
function stopRun() { if (timer) clearInterval(timer); timer = 0 }
const running = ref(false)
function blurAfterClick(e) { if (e?.detail) e.currentTarget.blur() }

function save(key, e) {
  stopRun(); running.value = false
  if (!stale.value.length) ran.value = []              // a new round
  clock.value++
  times.value = { ...times.value, [key]: clock.value }
  fresh.value = key
  const weather = key === 'f:weather'
  last.value = { kind: weather ? 'new' : 'saved', name: weather ? 'weather.csv' : stepOf(key.slice(2)).script, t: clock.value }
  blurAfterClick(e)
}
function runOne() {
  const s = STEPS.find((p) => isStale(p))
  if (!s) return false
  clock.value++
  times.value = { ...times.value, ['f:' + s.out]: clock.value }
  fresh.value = 'f:' + s.out
  ran.value = [...ran.value, s.script]
  last.value = { kind: 'ran', name: s.script, t: clock.value }
  return true
}
function run(e) {
  stopRun(); running.value = false
  runOne()
  blurAfterClick(e)
}
function runAll(e) {
  stopRun()
  blurAfterClick(e)
  if (reduceMotion) { while (runOne()); return }
  if (!runOne()) return
  if (!stale.value.length) return
  running.value = true
  timer = setInterval(() => {
    if (!runOne() || !stale.value.length) { stopRun(); running.value = false }
  }, RUN_EVERY)
}
function reset(e) {
  stopRun(); running.value = false
  times.value = startTimes()
  clock.value = START_CLOCK
  ran.value = []
  last.value = null
  fresh.value = ''
  blurAfterClick(e)
}

// ---- the readout -------------------------------------------------------------------------
const line1 = computed(() => {
  const l = last.value
  if (!l) return { lead: '', text: 'click weather.csv or a script to save it', t: null }
  if (l.kind === 'ran') return { lead: 'ran:', text: ran.value.join(', '), t: null }
  return { lead: l.kind === 'new' ? 'new file:' : 'saved:', text: l.name, t: l.t }
})
const line2 = computed(() => {
  if (stale.value.length) {
    return { warn: true, text: 'out of date: ' + stale.value.map((id) => stepOf(id).script).join(', ') }
  }
  return { warn: false, text: 'all up to date' }
})

// ---- layout (px of the slide canvas) -------------------------------------------------------
const boxRef = ref(null)
const W = ref(0)
const H = ref(0)
let ro = null

const FW = 164                                           // a file box, the first three
const FW4 = 104                                          // fit.txt, fit.svg
const FH = 58
const SH = 70                                            // a script box: name, t, state
const SW = { check: 150, yearly: 158, fit: 128, plot: 128 }
const GAP = 12                                           // script box to its arrow

const L = computed(() => {
  const w = W.value
  const h = H.value
  const g = (w - 2 - 3 * FW - FW4) / 3
  const x = [1, 1 + FW + g, 1 + 2 * (FW + g), w - 1 - FW4]
  // The main row in the middle; fit.txt and fit.svg as far from it as their
  // scripts, above and below, leave room for.
  const yM = Math.round(h / 2)
  const d = Math.max(40, Math.min(92, Math.min(yM, h - yM) - (SH + GAP + 2)))
  const yU = yM - d
  const yL = yM + d
  const xe = x[2] + FW + 16                              // where the two last arrows part
  const files = {
    weather: { x: x[0], y: yM - FH / 2, w: FW },
    hours: { x: x[1], y: yM - FH / 2, w: FW },
    means: { x: x[2], y: yM - FH / 2, w: FW },
    fit: { x: x[3], y: yU - FH / 2, w: FW4 },
    svg: { x: x[3], y: yL - FH / 2, w: FW4 },
  }
  const hook = (cx) => cx
  const mid1 = (x[0] + FW + x[1]) / 2
  const mid2 = (x[1] + FW + x[2]) / 2
  const midF = (xe + x[3]) / 2
  const right = x[3] - 10                                // the last scripts end left of fit.txt
  const steps = {
    check: { bx: mid1 - SW.check / 2, by: yM - FH / 2 - GAP - SH, cx: hook(mid1), ay: yM, top: true,
      d: `M${x[0] + FW} ${yM}H${x[1]}` },
    yearly: { bx: mid2 - SW.yearly / 2, by: yM - FH / 2 - GAP - SH, cx: hook(mid2), ay: yM, top: true,
      d: `M${x[1] + FW} ${yM}H${x[2]}` },
    fit: { bx: Math.min(midF - SW.fit / 2, right - SW.fit), by: yU - GAP - SH, cx: midF, ay: yU, top: true,
      d: `M${x[2] + FW} ${yM}H${xe}V${yU}H${x[3]}` },
    plot: { bx: Math.min(midF - SW.plot / 2, right - SW.plot), by: yL + GAP, cx: midF, ay: yL, top: false,
      d: `M${x[2] + FW} ${yM}H${xe}V${yL}H${x[3]}` },
  }
  // Arrowheads at the file each arrow ends in.
  const head = (px, py) => `M${px} ${py}l-9 -4.5v9z`
  steps.check.head = head(x[1], yM)
  steps.yearly.head = head(x[2], yM)
  steps.fit.head = head(x[3], yU)
  steps.plot.head = head(x[3], yL)
  return { files, steps }
})

// The out-of-date arrows drawn last, so they stay on top where two share a line.
const drawOrder = computed(() => {
  const rank = { follow: 0, ok: 1, stale: 2 }
  return [...STEPS].sort((a, b) => rank[stateOf(a.id)] - rank[stateOf(b.id)])
})

const ariaText = computed(() => {
  const t = times.value
  const parts = STEPS.map((s) => `${s.script} t ${t['s:' + s.id]}, ${stateOf(s.id) === 'stale' ? 'out of date' : stateOf(s.id) === 'follow' ? 'will follow' : 'up to date'}`)
  return `The chain of files; weather.csv t ${t['f:weather']}; ` + parts.join('; ')
})

function onKey(fn, e) {
  if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); fn() }
}

// ---- presenter ↔ audience: the same slide in another window follows ----------------------
const { $page, $renderContext } = useSlideContext()
const instance = Math.random().toString(36).slice(2)
const syncKey = () => `StaleChain:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
let pending = 0
let touched = false
const stateJSON = () => JSON.stringify({
  t: times.value, c: clock.value, r: ran.value, l: last.value, f: fresh.value,
})
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch([times, clock, ran, last, fresh], () => {
  if (!chan || pending) return
  pending = requestAnimationFrame(() => {
    pending = 0
    const s = stateJSON()
    if (s === shared) return
    shared = s
    touched = true
    post({ type: 'state', state: s })
  })
})
function openSync() {
  const ctx = $renderContext?.value
  if (chan || typeof BroadcastChannel === 'undefined' || (ctx !== 'slide' && ctx !== 'presenter')) return
  shared = stateJSON()
  chan = new BroadcastChannel('course-interactive-figures')
  chan.onmessage = ({ data: m }) => {
    if (!m || m.key !== syncKey() || m.from === instance) return
    if (m.type === 'state') {
      stopRun(); running.value = false
      shared = m.state
      touched = true
      const s = JSON.parse(m.state)
      times.value = s.t
      clock.value = s.c
      ran.value = s.r
      last.value = s.l
      fresh.value = s.f
    } else if (m.type === 'hello' && touched) {
      post({ type: 'state', state: stateJSON() })
    }
  }
  post({ type: 'hello' })
}

onMounted(() => {
  ro = new ResizeObserver(([e]) => {
    W.value = Math.round(e.contentRect.width)
    H.value = Math.round(e.contentRect.height)
  })
  if (boxRef.value) ro.observe(boxRef.value)
  openSync()
})
onBeforeUnmount(() => {
  ro?.disconnect()
  stopRun()
  if (pending) cancelAnimationFrame(pending)
  chan?.close()
  chan = null
})
</script>

<template>
  <section class="stc">
    <figure ref="boxRef" class="stc-chain">
      <svg
        v-if="W > 0 && H > 0"
        class="stc-svg"
        :width="W"
        :height="H"
        role="img"
        :aria-label="ariaText"
      >
        <!-- arrows, each with its script hanging on it -->
        <g v-for="s in drawOrder" :key="'a' + s.id" class="stc-step" :class="'is-' + stateOf(s.id)">
          <path class="stc-arrow" :d="L.steps[s.id].d" />
          <path class="stc-head" :d="L.steps[s.id].head" />
          <line
            class="stc-hook"
            :x1="L.steps[s.id].cx"
            :x2="L.steps[s.id].cx"
            :y1="L.steps[s.id].top ? L.steps[s.id].by + SH : L.steps[s.id].by"
            :y2="L.steps[s.id].ay"
          />
        </g>

        <!-- the scripts: click to save -->
        <g
          v-for="s in STEPS"
          :key="'s' + s.id"
          class="stc-script stc-click"
          :class="['is-' + stateOf(s.id), { fresh: fresh === 's:' + s.id }]"
          role="button"
          tabindex="0"
          :aria-label="`save ${s.script}`"
          @pointerdown.stop
          @click="save('s:' + s.id, $event)"
          @keydown="onKey(() => save('s:' + s.id), $event)"
        >
          <rect class="stc-box" :x="L.steps[s.id].bx" :y="L.steps[s.id].by" :width="SW[s.id]" :height="SH" rx="5" />
          <text class="stc-name" :x="L.steps[s.id].bx + SW[s.id] / 2" :y="L.steps[s.id].by + 23" text-anchor="middle">{{ s.script }}</text>
          <text class="stc-time" :x="L.steps[s.id].bx + SW[s.id] / 2" :y="L.steps[s.id].by + 44" text-anchor="middle"><tspan class="stc-it">t</tspan> = {{ times['s:' + s.id] }}</text>
          <text class="stc-state" :x="L.steps[s.id].bx + SW[s.id] / 2" :y="L.steps[s.id].by + 62" text-anchor="middle">{{ stateOf(s.id) === 'stale' ? 'out of date' : stateOf(s.id) === 'follow' ? 'will follow' : 'up to date' }}</text>
        </g>

        <!-- the files: weather.csv can be replaced, the rest are written by the steps -->
        <g
          v-for="(name, key) in FILES"
          :key="'f' + key"
          class="stc-file"
          :class="['is-' + fileState(key), { 'stc-click': key === 'weather', fresh: fresh === 'f:' + key }]"
          :role="key === 'weather' ? 'button' : undefined"
          :tabindex="key === 'weather' ? 0 : undefined"
          :aria-label="key === 'weather' ? 'new weather.csv' : undefined"
          @pointerdown="key === 'weather' && $event.stopPropagation()"
          @click="key === 'weather' && save('f:weather', $event)"
          @keydown="key === 'weather' && onKey(() => save('f:weather'), $event)"
        >
          <rect class="stc-box" :x="L.files[key].x" :y="L.files[key].y" :width="L.files[key].w" :height="FH" rx="3" />
          <text class="stc-name" :x="L.files[key].x + L.files[key].w / 2" :y="L.files[key].y + 24" text-anchor="middle">{{ name }}</text>
          <text class="stc-time" :x="L.files[key].x + L.files[key].w / 2" :y="L.files[key].y + 45" text-anchor="middle"><tspan class="stc-it">t</tspan> = {{ times['f:' + key] }}</text>
        </g>
      </svg>
    </figure>

    <footer class="stc-bar">
      <div class="stc-readout" aria-live="polite">
        <div class="stc-l1"><span v-if="line1.lead" class="stc-lead">{{ line1.lead }}</span> {{ line1.text }}<template v-if="line1.t !== null">, <i class="stc-it">t</i> = {{ line1.t }}</template></div>
        <div class="stc-l2" :class="{ warn: line2.warn }">{{ line2.text }}</div>
      </div>
      <div class="stc-buttons">
        <button type="button" class="stc-btn stc-btn-main" :disabled="!stale.length || running" @mousedown.prevent @pointerdown.stop @click="run">run</button>
        <button type="button" class="stc-btn" :disabled="!stale.length || running" @mousedown.prevent @pointerdown.stop @click="runAll">run all</button>
        <button type="button" class="stc-btn" @mousedown.prevent @pointerdown.stop @click="reset">reset</button>
      </div>
    </footer>
  </section>
</template>

<style scoped>
/* The course look (theme/styles/tokens.css): the slides' type and colours. */
.stc {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  height: 21rem;               /* off a `class: fill` slide */
  min-height: 0;
  user-select: none;
  -webkit-user-select: none;
  color: var(--fg);
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
}
.stc-chain {
  flex: 1 1 0;
  margin: 0;
  min-width: 0;
  min-height: 0;
  position: relative;
}
.stc-svg {
  position: absolute;
  inset: 0;
  display: block;
  overflow: visible;
  -webkit-tap-highlight-color: transparent;
}

/* ---- arrows ---- */
.stc-arrow { fill: none; stroke: var(--dim); stroke-width: 1.5; stroke-linejoin: round; }
.stc-head { fill: var(--dim); }
.stc-hook { stroke: var(--dim); stroke-width: 1; }
.stc-step.is-stale .stc-arrow,
.stc-step.is-stale .stc-hook { stroke: var(--warn); }
.stc-step.is-stale .stc-arrow { stroke-width: 2; }
.stc-step.is-stale .stc-head { fill: var(--warn); }
.stc-step.is-follow .stc-arrow { stroke-dasharray: 5 4; opacity: 0.6; }
.stc-step.is-follow .stc-hook,
.stc-step.is-follow .stc-head { opacity: 0.6; }

/* ---- boxes ---- */
.stc-box {
  fill: var(--bg);
  stroke: var(--hair-strong);
  stroke-width: 1.2;
  transition: stroke 0.3s var(--ease);
}
.stc-script .stc-box { fill: color-mix(in srgb, var(--fg) 4%, var(--bg)); }
.stc-name { fill: var(--fg); font-size: 16px; font-weight: 500; }
.stc-time { fill: var(--fg-2); font-size: 15px; transition: fill 0.3s var(--ease); }
.stc-it { font-family: KaTeX_Math, 'Times New Roman', serif; font-style: italic; font-size: 17px; }
.stc-readout .stc-it { font-size: 1.08em; }
.stc-state { fill: var(--dim); font-size: 14px; }

.stc-file.is-stale .stc-box,
.stc-script.is-stale .stc-box { stroke: var(--warn); stroke-width: 1.8; }
.stc-file.is-stale .stc-time,
.stc-script.is-stale .stc-state { fill: var(--warn); }
.stc-file.is-follow,
.stc-script.is-follow { opacity: 0.55; }
.stc-file.is-follow .stc-box,
.stc-script.is-follow .stc-box { stroke-dasharray: 5 4; }

/* What changed last: its time in the accent colour. */
.fresh .stc-time { fill: var(--accent); font-weight: 600; }

.stc-click { cursor: pointer; outline: none; }
.stc-click:hover .stc-box,
.stc-click:focus-visible .stc-box { stroke: var(--accent); }

/* ---- readout and buttons ---- */
/* A footer, not a div: `.fig-fill > div` is a column on a fill slide.
   Buttons right-aligned: Slidev's navigation sits, unseen until hovered, over
   the bottom-left 600 px of the slide and would take a click there. */
.stc-bar {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 1rem;
}
.stc-readout { min-width: 0; font-size: 1rem; line-height: 1.35; }
.stc-l1 { color: var(--fg); white-space: nowrap; }
.stc-lead { color: var(--dim); }
.stc-l2 { color: var(--dim); white-space: nowrap; }
.stc-l2.warn { color: var(--warn); }
.stc-buttons { display: flex; gap: 0.6rem; flex: none; }
.stc-btn {
  font-family: var(--font-sans);
  font-size: 1rem;
  font-weight: 500;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.2rem 0.7rem;
  cursor: pointer;
  transition: color 0.3s var(--ease), border-color 0.3s var(--ease);
}
.stc-btn:hover:not(:disabled),
.stc-btn:focus-visible { color: var(--accent); border-color: var(--accent); outline: none; }
.stc-btn:disabled { opacity: 0.4; cursor: default; }
.stc-btn-main { color: var(--accent); border-color: color-mix(in srgb, var(--accent) 55%, transparent); }

@media (prefers-reduced-motion: reduce) {
  .stc-btn,
  .stc-box,
  .stc-time { transition: none; }
}
</style>
