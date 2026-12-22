<!--
  AmdahlLaw — Amdahl's law: the speed-up S of a program on N cores when a
  fraction p of its work can run in parallel and the rest, 1 − p, cannot.

    <AmdahlLaw />                          p = 95 %, N = 12
    <AmdahlLaw :p="0.9" :cores="16384" />  the fraction and the cores shown first
    <AmdahlLaw class="fig-fill mt-sm" />   on a `class: fill` slide: takes the rest of it
    <AmdahlLaw sync-id="b" />              two on one slide need different ids

  Props: p (0 to 1, in whole per cent), cores (1 to 100 000), syncId.

  S(N) = 1 / ((1 − p) + p / N); however many cores, S stays under the ceiling
  S(∞) = 1 / (1 − p). The plot draws S against N, both on logarithmic axes
  (each mark ten times the one before): the curve for the chosen p, its
  ceiling (dashed), the curves for p = 50 %, 90 % and 99 % (faint) and the
  line S = N (dotted, every part in parallel). The two marked N are the
  cores of the slides' hardware: 12 (the laptop CPU, Apple M2 Pro) and
  16 384 (the graphics card, Nvidia RTX 4090), with S written beside them.
  The slider p moves in whole per cent (buttons 50, 90, 95, 99 %); the slider
  N on a logarithmic scale (whole numbers up to 100, two significant digits
  above; buttons 12 and 16 384).

  Numbers (two decimals): p = 0.95: S(12) = 7.74, S(16 384) = 19.98, ceiling
  20; p = 0.5: S(12) = 1.85, ceiling 2; p = 0.9: S(12) = 5.71, S(16 384) =
  9.99, ceiling 10; p = 0.99: S(12) = 10.81, S(16 384) = 99.40, ceiling 100.

  In presenter mode the audience window follows the presenter's p and N
  (BroadcastChannel, same browser), as FitLine.vue does. The plot has the
  look of the static figures (./figure-look/figure-look.css: STIX type, a
  closed frame, ticks pointing in on all four sides); the controls keep the
  slides' type.
-->
<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import '../figure-look/figure-look.css'

const props = defineProps({
  // The parallel fraction shown first: 0 to 1, rounded to whole per cent.
  p: { type: Number, default: 0.95 },
  // The number of cores shown first: 1 to 100 000.
  cores: { type: Number, default: 12 },
  // Two AmdahlLaws on one slide need different ids (presenter ↔ audience sync).
  syncId: { type: String, default: '' },
})

// ---- the law ----------------------------------------------------------------------
const speedUp = (p, n) => 1 / ((1 - p) + p / n)
const N_MAX = 100000
const MARKS = [
  { n: 12, name: 'M2 Pro' },
  { n: 16384, name: 'RTX 4090' },
]
const REFS = [50, 90, 99]                // the faint curves, p in per cent
const P_PRESETS = [50, 90, 95, 99]
const N_PRESETS = [12, 16384]
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v))
const clampP = (v) => clamp(Math.round(Number(v)), 0, 100)
const clampN = (v) => clamp(Math.round(Number(v)) || 1, 1, N_MAX)

// p is kept in whole per cent, so 1 − p prints exactly (0.05, not 0.04999…).
const pc = ref(clampP(props.p * 100))
const n = ref(clampN(props.cores))
const p = computed(() => pc.value / 100)
const s = computed(() => speedUp(p.value, n.value))

const group = (v) => String(v).replace(/\B(?=(\d{3})+(?!\d))/g, ' ')
const fmtS = (v) => (v < 1000 ? v.toFixed(2) : group(Math.round(v)))
const ceilingText = (q) => {
  if (q >= 100) return ''
  const c = 100 / (100 - q)
  return Math.abs(c - Math.round(c)) < 1e-9 ? String(Math.round(c)) : c.toFixed(2)
}
const ceiling = computed(() => ceilingText(pc.value))
const restText = computed(() => String((100 - pc.value) / 100))
const pText = computed(() => String(pc.value / 100))

// ---- plot geometry ----------------------------------------------------------------
// log10 N from 0 to 5 (1 to 100 000 cores), log10 S from 0 to 3 (1 to 1 000).
const XD = [0, 5]
const YD = [0, 3]
const boxRef = ref(null)
const W = ref(0)
const H = ref(0)
const M = { l: 50, r: 26, t: 10, b: 44 }
let ro = null

const sx = (nn) => M.l + ((Math.log10(nn) - XD[0]) / (XD[1] - XD[0])) * (W.value - M.l - M.r)
const sy = (ss) => H.value - M.b - ((Math.log10(ss) - YD[0]) / (YD[1] - YD[0])) * (H.value - M.t - M.b)

function curveOf(q) {
  if (!W.value) return ''
  let d = ''
  const steps = 200
  for (let i = 0; i <= steps; i++) {
    const nn = 10 ** (XD[0] + ((XD[1] - XD[0]) * i) / steps)
    d += `${i ? 'L' : 'M'}${sx(nn).toFixed(1)} ${sy(speedUp(q, nn)).toFixed(1)}`
  }
  return d
}
const curve = computed(() => curveOf(p.value))

// The faint curves, each with its label at the right edge; a label too close
// to the chosen curve's label is left out (its curve stays).
const LABEL_X = () => W.value - M.r - 6
const labelY = (q) => sy(speedUp(q, N_MAX)) - 6
const refs = computed(() => REFS
  .filter((q) => q !== pc.value)
  .map((q) => ({
    q,
    d: curveOf(q / 100),
    y: labelY(q / 100),
    show: Math.abs(labelY(q / 100) - labelY(p.value)) > 17,
  })))

const ticks = computed(() => {
  if (!W.value) return { major: '', minor: '' }
  const l = M.l
  const r = W.value - M.r
  const t = M.t
  const b = H.value - M.b
  const TL = 6.25
  const TM = 3.125
  let major = ''
  let minor = ''
  for (let e = XD[0]; e <= XD[1]; e++) {
    if (e > XD[0] && e < XD[1]) major += `M${sx(10 ** e)} ${b}v${-TL}M${sx(10 ** e)} ${t}v${TL}`
    if (e < XD[1]) for (let k = 2; k <= 9; k++) minor += `M${sx(k * 10 ** e)} ${b}v${-TM}M${sx(k * 10 ** e)} ${t}v${TM}`
  }
  for (let e = YD[0]; e <= YD[1]; e++) {
    if (e > YD[0] && e < YD[1]) major += `M${l} ${sy(10 ** e)}h${TL}M${r} ${sy(10 ** e)}h${-TL}`
    if (e < YD[1]) for (let k = 2; k <= 9; k++) minor += `M${l} ${sy(k * 10 ** e)}h${TM}M${r} ${sy(k * 10 ** e)}h${-TM}`
  }
  return { major, minor }
})
const xTicks = [1, 10, 100, 1000, 10000, 100000]
const yTicks = [1, 10, 100, 1000]

// The two marked N on the chosen curve; a point above the plot is written at its top edge.
const marks = computed(() => MARKS.map((m, i) => {
  const v = speedUp(p.value, m.n)
  const y = sy(v)
  const above = y < M.t
  return {
    ...m,
    x: sx(m.n),
    y: above ? M.t : y,
    above,
    text: `${above ? '↑ ' : ''}${fmtS(v)}`,
    // The value under the curve (12 cores: right of the dot; 16 384: left of
    // it), above the curve where it runs along the bottom of the frame; a
    // point above the plot: under the machine's name at the top.
    lx: i === 0 ? sx(m.n) + 9 : sx(m.n) - 9,
    ly: above ? M.t + 34 : (y + 19 > H.value - M.b - 3 ? y - 9 : y + 19),
    anchor: i === 0 ? 'start' : 'end',
  }
}))
const current = computed(() => {
  const y = sy(s.value)
  return { x: sx(n.value), y, show: y >= M.t && !N_PRESETS.includes(n.value) }
})

// ---- controls ------------------------------------------------------------------------
// The N slider runs over 100 · log10 N; N is a whole number up to 100 and
// has two significant digits above (110, 4 600, 33 000).
function nOfSlider(v) {
  const x = 10 ** (Number(v) / 100)
  if (x < 100) return clampN(x)
  const unit = 10 ** (Math.floor(Math.log10(x)) - 1)
  return clampN(Math.round(x / unit) * unit)
}
const nSlider = computed(() => Math.round(Math.log10(n.value) * 100))
function blurAfterClick(e) { if (e?.detail) e.currentTarget.blur() }
function pickP(v, e) { pc.value = v; blurAfterClick(e) }
function pickN(v, e) { n.value = v; blurAfterClick(e) }
// After a drag of a slider, the arrow keys go back to the deck.
function releaseOnPointerUp(e) {
  const el = e.currentTarget
  const done = () => {
    window.removeEventListener('pointerup', done)
    window.removeEventListener('pointercancel', done)
    requestAnimationFrame(() => el.blur())
  }
  window.addEventListener('pointerup', done)
  window.addEventListener('pointercancel', done)
}

// ---- presenter ↔ audience: the same slide in another window follows ----------------------
const { $page, $renderContext } = useSlideContext()
const instance = Math.random().toString(36).slice(2) // a window's id, not shown
const syncKey = () => `AmdahlLaw:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
let pending = 0
let touched = false
const stateJSON = () => JSON.stringify({ pc: pc.value, n: n.value })
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch([pc, n], () => {
  if (!chan || pending) return
  pending = requestAnimationFrame(() => {
    pending = 0
    const st = stateJSON()
    if (st === shared) return
    shared = st
    touched = true
    post({ type: 'state', state: st })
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
      shared = m.state
      touched = true
      const st = JSON.parse(m.state)
      pc.value = clampP(st.pc)
      n.value = clampN(st.n)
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
  if (pending) cancelAnimationFrame(pending)
  chan?.close()
  chan = null
})
</script>

<template>
  <section class="amd">
    <figure ref="boxRef" class="amd-plot">
      <svg
        v-if="W > 0 && H > 0"
        class="amd-svg ixf"
        :width="W"
        :height="H"
        role="img"
        :aria-label="`Speed-up against cores, logarithmic axes. p ${pc} per cent: on 12 cores ${fmtS(speedUp(p, 12))}, on 16 384 cores ${fmtS(speedUp(p, 16384))}${ceiling ? `, never above ${ceiling}` : ''}`"
      >
        <defs>
          <clipPath :id="`amd-clip-${instance}`">
            <rect :x="M.l" :y="M.t" :width="W - M.l - M.r" :height="H - M.t - M.b" />
          </clipPath>
        </defs>
        <g :clip-path="`url(#amd-clip-${instance})`">
          <!-- every part in parallel: S = N -->
          <line class="amd-ideal" :x1="sx(1)" :y1="sy(1)" :x2="sx(1000)" :y2="sy(1000)" />
          <!-- the two machines of the slides -->
          <line v-for="m in marks" :key="'v' + m.n" class="amd-vline" :x1="m.x" :x2="m.x" :y1="M.t" :y2="H - M.b" />
          <path v-for="r in refs" :key="'r' + r.q" class="amd-ref" :d="r.d" />
          <line v-if="ceiling" class="amd-ceil" :x1="M.l" :x2="W - M.r" :y1="sy(100 / (100 - pc))" :y2="sy(100 / (100 - pc))" />
          <path class="amd-curve" :d="curve" />
        </g>

        <text class="amd-ideal-lab ixf-text" :class="{ on: pc === 100 }" :x="sx(160) - 8" :y="sy(300)" text-anchor="end"><template v-if="pc === 100"><tspan class="ixf-it">p</tspan> = 100 %: </template><tspan class="ixf-it">S</tspan> = <tspan class="ixf-it">N</tspan></text>
        <text class="amd-mlab ixf-text" :x="marks[0].x + 6" :y="M.t + 16">{{ marks[0].name }}</text>
        <text class="amd-mlab ixf-text" :x="marks[1].x - 6" :y="M.t + 16" text-anchor="end">{{ marks[1].name }}</text>
        <template v-for="r in refs" :key="'rl' + r.q">
          <text v-if="r.show" class="amd-ref-lab ixf-text" :x="LABEL_X()" :y="r.y" text-anchor="end"><tspan class="ixf-it">p</tspan> = {{ r.q }} %</text>
        </template>
        <text v-if="pc < 100" class="amd-cur-lab ixf-text" :x="LABEL_X()" :y="labelY(p)" text-anchor="end"><tspan class="ixf-it">p</tspan> = {{ pc }} %</text>
        <text v-if="ceiling" class="amd-ceil-lab ixf-text" :x="M.l + 8" :y="sy(100 / (100 - pc)) - 7">at most {{ ceiling }}</text>

        <circle v-if="current.show" class="amd-cur" :cx="current.x" :cy="current.y" r="6" />
        <g v-for="m in marks" :key="'m' + m.n">
          <circle v-if="!m.above" class="amd-dot" :class="{ on: m.n === n }" :cx="m.x" :cy="m.y" :r="m.n === n ? 6 : 4.5" />
          <text class="amd-val ixf-text" :x="m.lx" :y="m.ly" :text-anchor="m.anchor">{{ m.text }}</text>
        </g>

        <rect class="ixf-frame" :x="M.l" :y="M.t" :width="W - M.l - M.r" :height="H - M.t - M.b" />
        <path class="ixf-minor" :d="ticks.minor" />
        <path class="ixf-ticks" :d="ticks.major" />
        <g>
          <text v-for="t in yTicks" :key="'y' + t" class="ixf-tl" :x="M.l - 6.25" :y="sy(t)" text-anchor="end" dy="0.33em">{{ group(t) }}</text>
          <text v-for="t in xTicks" :key="'x' + t" class="ixf-tl" :x="sx(t)" :y="H - M.b + 16" text-anchor="middle">{{ group(t) }}</text>
          <text class="ixf-label" :x="(M.l + W - M.r) / 2" :y="H - 6" text-anchor="middle">cores <tspan class="ixf-it">N</tspan></text>
          <text class="ixf-label" :transform="`translate(14 ${(M.t + H - M.b) / 2}) rotate(-90)`" text-anchor="middle">speed-up <tspan class="ixf-it">S</tspan></text>
        </g>
      </svg>
    </figure>

    <aside class="amd-side">
      <div class="amd-ctl">
        <div class="amd-slider">
          <span class="amd-sname">p</span>
          <input
            class="amd-range"
            type="range"
            min="0"
            max="100"
            step="1"
            :value="pc"
            aria-label="Parallel fraction p, per cent"
            :aria-valuetext="`${pc} per cent`"
            @input="pc = clampP($event.target.value)"
            @pointerdown.stop="releaseOnPointerUp"
            @keydown.esc="$event.target.blur()"
          >
          <span class="amd-sval">{{ pc }} %</span>
        </div>
        <div class="amd-presets">
          <button
            v-for="v in P_PRESETS"
            :key="v"
            type="button"
            class="amd-btn"
            :class="{ on: v === pc }"
            @mousedown.prevent
            @pointerdown.stop
            @click="pickP(v, $event)"
          >{{ v }} %</button>
        </div>
      </div>

      <div class="amd-ctl">
        <div class="amd-slider">
          <span class="amd-sname">N</span>
          <input
            class="amd-range"
            type="range"
            min="0"
            max="500"
            step="1"
            :value="nSlider"
            aria-label="Number of cores N"
            :aria-valuetext="`${n} cores`"
            @input="n = nOfSlider($event.target.value)"
            @pointerdown.stop="releaseOnPointerUp"
            @keydown.esc="$event.target.blur()"
          >
          <span class="amd-sval">{{ group(n) }}</span>
        </div>
        <div class="amd-presets">
          <button
            v-for="v in N_PRESETS"
            :key="v"
            type="button"
            class="amd-btn"
            :class="{ on: v === n }"
            @mousedown.prevent
            @pointerdown.stop
            @click="pickN(v, $event)"
          >{{ group(v) }}</button>
        </div>
      </div>

      <div class="amd-math">
        <div><i>S</i> = 1 / ({{ restText }} + {{ pText }} / {{ group(n) }}) = <b>{{ fmtS(s) }}</b></div>
        <div v-if="ceiling"><i>S</i>(∞) = 1 / {{ restText }} = <b>{{ ceiling }}</b></div>
        <div v-else><i>S</i>(∞): no limit, <i>S</i> = <i>N</i></div>
      </div>

      <div class="amd-readout" aria-live="polite">
        <span class="amd-a">p = {{ pc }} %, N = {{ group(n) }}</span>: S = <span class="amd-a">{{ fmtS(s) }}</span>;
        <template v-if="ceiling">at most <span class="amd-a">{{ ceiling }}</span> however many cores</template>
        <template v-else>no serial part, no limit</template>
      </div>
    </aside>

    <p class="amd-help">
      <i>p</i>: the share of the work that runs in parallel; <i>N</i>: the cores.
      The rest, 1 − <i>p</i>, runs on one core: the dashed ceiling.
    </p>
  </section>
</template>

<style scoped>
/* The course look (theme/styles/tokens.css). The plot's type, frame and
   ticks: ./figure-look/figure-look.css. */
.amd {
  display: grid;
  grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr);
  grid-template-rows: minmax(0, 1fr) auto;
  column-gap: 1.3rem;
  row-gap: 0.4rem;
  height: 21rem;               /* off a `class: fill` slide */
  min-height: 0;
  user-select: none;
  -webkit-user-select: none;
  color: var(--fg);
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
}
.amd-plot {
  margin: 0;
  min-width: 0;
  min-height: 0;
  position: relative;
  border: 1px solid var(--hair);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.015);
  overflow: hidden;
}
.amd-svg { position: absolute; inset: 0; display: block; }

/* ---- plot ---- */
.amd-curve { fill: none; stroke: var(--accent); stroke-width: 2.4; stroke-linejoin: round; }
.amd-ceil { stroke: var(--accent); stroke-width: 1.2; stroke-dasharray: 6 4; }
.amd-ref { fill: none; stroke: var(--dim); stroke-width: 1.1; opacity: 0.75; }
.amd-ideal { stroke: var(--dim); stroke-width: 1; stroke-dasharray: 1.5 3; }
.amd-vline { stroke: var(--hair-strong); stroke-width: 1; }
.amd-ref-lab,
.amd-ideal-lab,
.amd-mlab { fill: var(--dim); }
.amd-cur-lab,
.amd-ceil-lab,
.amd-ideal-lab.on { fill: var(--accent); }
.amd-val { fill: var(--fg); }
.amd-dot { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.amd-dot.on { fill: var(--accent); stroke: var(--fg); }
.amd-cur { fill: var(--accent); stroke: var(--fg); stroke-width: 1.5; }
/* Text in the plot keeps a thin edge of the background where it crosses a line. */
.amd-svg text:not(.ixf-tl):not(.ixf-label) {
  paint-order: stroke;
  stroke: var(--bg);
  stroke-width: 4px;
  stroke-linejoin: round;
}

/* ---- side panel ---- */
.amd-side {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 0.5rem;
  min-width: 0;
  min-height: 0;
}
.amd-ctl { display: flex; flex-direction: column; gap: 0.25rem; }
.amd-slider {
  display: grid;
  grid-template-columns: 1.4rem minmax(0, 1fr) 4.2rem;
  align-items: center;
  gap: 0.7rem;
}
.amd-sname,
.amd-math i,
.amd-help i {
  font-family: KaTeX_Math, 'Times New Roman', serif;
  font-style: italic;
}
.amd-sname { font-size: 1.3em; text-align: center; }
.amd-sval { font-size: 1.05rem; color: var(--accent); text-align: right; white-space: nowrap; }
.amd-range {
  -webkit-appearance: none;
  appearance: none;
  display: block;
  width: 100%;
  height: 30px;
  margin: 0;
  background: transparent;
  cursor: pointer;
  touch-action: none;
}
.amd-range:focus { outline: none; }
.amd-range::-webkit-slider-runnable-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.amd-range::-moz-range-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.amd-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 22px;
  height: 22px;
  margin-top: -10px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.amd-range::-moz-range-thumb {
  width: 22px;
  height: 22px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.amd-range:focus-visible::-webkit-slider-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.amd-range:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }

.amd-presets { display: flex; gap: 0.4rem; padding-left: 2.1rem; }
.amd-btn {
  font-family: var(--font-sans);
  font-size: 1rem;
  font-weight: 500;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.15rem 0.5rem;
  cursor: pointer;
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
  touch-action: manipulation;
  transition: color 0.3s var(--ease), border-color 0.3s var(--ease);
}
.amd-btn:hover,
.amd-btn:focus-visible { color: var(--accent); border-color: var(--accent); outline: none; }
.amd-btn.on { color: var(--bg); background: var(--accent); border-color: var(--accent); }
.amd-btn.on:hover { color: var(--bg); }

.amd-math {
  font-family: KaTeX_Main, 'Times New Roman', serif;
  font-size: 1.2rem;
  line-height: 1.45;
  white-space: nowrap;
}
.amd-math b { font-weight: 400; color: var(--accent); }

.amd-readout { font-size: 1rem; line-height: 1.35; color: var(--fg); }
.amd-a { color: var(--accent); white-space: nowrap; }

.amd-help {
  grid-column: 1 / -1;
  margin: 0;
  font-size: 0.95rem;
  line-height: 1.35;
  color: var(--fg-2);
}

@media (prefers-reduced-motion: reduce) {
  .amd-btn { transition: none; }
}
</style>
