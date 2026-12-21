<!--
  PolyDegree — the least-squares polynomial of a chosen degree through the ten
  yearly means, its χ² and its forecast for 2026.

    <PolyDegree />                          the line (degree 1) shown first
    <PolyDegree :degree="0" />              the degree shown first, 0 to 9
    <PolyDegree class="fig-fill mt-sm" />   on a `class: fill` slide: takes the rest of it
    <PolyDegree sync-id="b" />              two on one slide need different ids

  Props: degree (0 to 9), src, syncId.

  The ten yearly means (2016 to 2025) with error bars ± σ = 0.70 °C; the
  polynomial of degree d (d + 1 parameters) that minimises
  χ² = Σ (yᵢ − p(xᵢ))² / σ², drawn from late 2015 to spring 2026 and cut at
  the plot's edges (3 to 12 °C); its value in 2026 as a dot with its number,
  or, off the plot, an arrow at the edge with its number (as the static
  figure viz_fitting_too_many.svg does for 307 °C); the line (degree 1)
  faint behind it. Every added parameter lowers χ²: with ten parameters the
  curve goes through all ten points (χ² = 0) and says 306.66 °C for 2026.
  The slider, or a row of the table, picks the degree; the table fills in
  the rows from degree 0 up to the chosen one.

  The fit: x = year − 2016, scaled to u = (x − 4.5)/4.5 in [−1, 1], the
  powers 1, u, …, u^d, least squares by Householder QR (stable up to degree 9,
  where the normal equations of x itself are not). Numbers (χ², 2026):
  0: 9.08, 7.16 · 1: 8.56, 6.85 · 2: 8.16, 6.43 · 3: 6.83, 5.18 ·
  4: 5.66, 3.16 · 5: 4.03, −1.42 · 6: 2.45, 8.37 · 7: 2.43, 5.56 ·
  8: 0.53, 93.25 · 9: 0.00, 306.66 (Lecture 9, "A Curve Through Every Point").

  Data: public/data/yearly_means.json (figures/src/interactive_data.py), as
  FitLine.vue loads it. In presenter mode the audience window follows the
  presenter's degree (BroadcastChannel, same browser), as FitLine.vue does.
  The plot has the look of the static figures (./figure-look/figure-look.css:
  STIX type, a closed frame, ticks pointing in on all four sides); the
  controls keep the slides' type.
-->
<script>
// Module scope (runs once per page): every PolyDegree shares one fetch of a file.
const files = new Map()
function fetchJSON(url) {
  if (!files.has(url)) {
    const p = fetch(url).then((r) => {
      if (!r.ok) throw new Error(`${url}: HTTP ${r.status}`)
      return r.json()
    })
    p.catch(() => files.delete(url))       // a failed load is retried by the next mount
    files.set(url, p)
  }
  return files.get(url)
}
// toFixed with a real minus sign and never "−0.00".
function fmt(v, d) {
  const s = Number(v).toFixed(d)
  return (/^-0\.?0*$/.test(s) ? s.slice(1) : s).replace('-', '−')
}
// Least squares by Householder QR: A (n × p, rows), y (n) → coefficients (p).
function lsq(A, y) {
  const n = A.length
  const p = A[0].length
  const R = A.map((r) => r.slice())
  const b = y.slice()
  for (let k = 0; k < p; k++) {
    let norm = 0
    for (let i = k; i < n; i++) norm += R[i][k] * R[i][k]
    norm = Math.sqrt(norm)
    if (norm === 0) continue
    const alpha = R[k][k] > 0 ? -norm : norm
    const v = new Array(n).fill(0)
    for (let i = k; i < n; i++) v[i] = R[i][k]
    v[k] -= alpha
    let vv = 0
    for (let i = k; i < n; i++) vv += v[i] * v[i]
    if (vv === 0) continue
    for (let j = k; j < p; j++) {
      let s = 0
      for (let i = k; i < n; i++) s += v[i] * R[i][j]
      s = (2 * s) / vv
      for (let i = k; i < n; i++) R[i][j] -= s * v[i]
    }
    let s = 0
    for (let i = k; i < n; i++) s += v[i] * b[i]
    s = (2 * s) / vv
    for (let i = k; i < n; i++) b[i] -= s * v[i]
  }
  const c = new Array(p).fill(0)
  for (let k = p - 1; k >= 0; k--) {
    let s = b[k]
    for (let j = k + 1; j < p; j++) s -= R[k][j] * c[j]
    c[k] = s / R[k][k]
  }
  return c
}
</script>

<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import '../figure-look/figure-look.css'

const props = defineProps({
  // The degree shown first: 0 (the mean) to 9 (ten parameters, ten points).
  degree: { type: Number, default: 1 },
  src: { type: String, default: 'data/yearly_means.json' },
  // Two PolyDegrees on one slide need different ids (presenter ↔ audience sync).
  syncId: { type: String, default: '' },
})

const D_MAX = 9
const X0 = 2016
const X_FORECAST = 10                      // 2026
const U = (x) => (x - 4.5) / 4.5           // x = year − 2016 → [−1, 1] over the ten years
const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v))
const reduceMotion = typeof window !== 'undefined'
  && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches

// ---- data and the ten fits ----------------------------------------------------------
const years = ref([])
const ys = ref([])
const sigma = ref(0.7)
const loadError = ref('')
const ready = computed(() => ys.value.length === 10 && years.value.length === 10)
const X = computed(() => years.value.map((y) => y - X0))

fetchJSON(import.meta.env.BASE_URL + props.src)
  .then((d) => {
    years.value = d.years.map(Number)
    ys.value = d.means.map(Number)
    if (d.sigma) sigma.value = Number(d.sigma)
  })
  .catch((e) => { loadError.value = String(e.message || e) })

const evalAt = (c, x) => { const u = U(x); return c.reduceRight((s, ci) => s * u + ci, 0) }
const fits = computed(() => {
  if (!ready.value) return []
  const us = X.value.map(U)
  const out = []
  for (let deg = 0; deg <= D_MAX; deg++) {
    const A = us.map((u) => Array.from({ length: deg + 1 }, (_, j) => u ** j))
    const c = lsq(A, ys.value)
    let chi2 = 0
    X.value.forEach((x, i) => { chi2 += (ys.value[i] - evalAt(c, x)) ** 2 })
    chi2 /= sigma.value ** 2
    out.push({ deg, c, chi2, f: evalAt(c, X_FORECAST) })
  }
  return out
})

// ---- the chosen degree ------------------------------------------------------------------
const d = ref(clamp(Math.round(props.degree), 0, D_MAX))
const fit = computed(() => fits.value[d.value])
const rows = computed(() => Array.from({ length: D_MAX + 1 }, (_, deg) => {
  const f = fits.value[deg]
  const shown = f && deg <= d.value
  return {
    deg,
    params: deg + 1,
    chi2: shown ? fmt(f.chi2, 2) : '',
    f: shown ? fmt(f.f, 2) : '',
    far: shown && !inY(f.f),
  }
}))

// ---- plot geometry ------------------------------------------------------------------------
const XD = [-0.4, 10.6]                    // 2015.6 to 2026.6
const YD = [3, 12]
const CURVE = [-0.25, 10.25]               // late 2015 to spring 2026
const boxRef = ref(null)
const svgRef = ref(null)
const W = ref(0)
const H = ref(0)
const M = { l: 52, r: 14, t: 12, b: 44 }
let ro = null
const inY = (v) => v >= YD[0] && v <= YD[1]

const sx = (x) => M.l + ((x - XD[0]) / (XD[1] - XD[0])) * (W.value - M.l - M.r)
const sy = (v) => H.value - M.b - ((v - YD[0]) / (YD[1] - YD[0])) * (H.value - M.t - M.b)

// The curve: 600 samples, cut at the frame by a clip path. A change of degree
// blends the old curve into the new one in 0.35 s.
const SAMPLES = 600
const sampleXs = Array.from({ length: SAMPLES + 1 }, (_, i) => CURVE[0] + ((CURVE[1] - CURVE[0]) * i) / SAMPLES)
const blend = ref({ from: null, t: 1 })
function pathOf(fy) {
  let s = ''
  sampleXs.forEach((x, i) => {
    // Far off the plot the value is held at ±200 °C: the clip path cuts it anyway.
    const v = clamp(fy(x), -200, 200)
    s += `${i ? 'L' : 'M'}${sx(x).toFixed(1)} ${sy(v).toFixed(1)}`
  })
  return s
}
const curve = computed(() => {
  if (!fit.value || !W.value) return ''
  const c = fit.value.c
  const { from, t } = blend.value
  if (!from || t >= 1) return pathOf((x) => evalAt(c, x))
  const e = 1 - (1 - t) ** 3
  return pathOf((x) => (1 - e) * evalAt(from, x) + e * evalAt(c, x))
})
const line = computed(() => {
  const f1 = fits.value[1]
  if (!f1 || !W.value) return null
  return {
    x1: sx(CURVE[0]), y1: sy(evalAt(f1.c, CURVE[0])),
    x2: sx(CURVE[1]), y2: sy(evalAt(f1.c, CURVE[1])),
  }
})

let tween = 0
function stopTween() { if (tween) cancelAnimationFrame(tween); tween = 0; blend.value = { from: null, t: 1 } }
watch(d, (now, before) => {
  const old = fits.value[before]
  stopTween()
  if (reduceMotion || !old) return
  const t0 = performance.now()
  const T = 350
  blend.value = { from: old.c, t: 0 }
  const step = (tm) => {
    const t = Math.min(1, (tm - t0) / T)
    blend.value = { from: old.c, t }
    tween = t < 1 ? requestAnimationFrame(step) : 0
  }
  tween = requestAnimationFrame(step)
})

// The forecast for 2026: a dot with its value, or an arrow at the edge.
const forecast = computed(() => {
  if (!fit.value || !W.value) return null
  const f = fit.value.f
  const x = sx(X_FORECAST)
  const text = `${fmt(f, 2)} °C`
  if (f > YD[1] || f < YD[0]) {
    // Off the plot: the number left of where the curve leaves it (so the
    // curve does not cross the text), and an arrow from it to the edge
    // above or below 2026, as the static figure draws it.
    const up = f > YD[1]
    const c = fit.value.c
    let exit = X_FORECAST
    for (let i = sampleXs.length - 1; i >= 0; i--) {
      const xs = sampleXs[i]
      if (xs > X_FORECAST) continue
      if (inY(evalAt(c, xs))) { exit = xs; break }
    }
    const tx = Math.min(sx(exit) - 12, x - 40)
    const ty = up ? M.t + 22 : H.value - M.b - 12
    const p0 = { x: tx + 5, y: ty - 5 }
    const p1 = { x, y: up ? M.t + 3 : H.value - M.b - 3 }
    const len = Math.hypot(p1.x - p0.x, p1.y - p0.y) || 1
    const ux = (p1.x - p0.x) / len
    const uy = (p1.y - p0.y) / len
    const HL = 9
    const HW = 4.5
    const bx = p1.x - ux * HL
    const by = p1.y - uy * HL
    const head = `M${p1.x} ${p1.y}L${bx - uy * HW} ${by + ux * HW}L${bx + uy * HW} ${by - ux * HW}Z`
    return { off: true, x, shaft: `M${p0.x} ${p0.y}L${bx + ux * 2} ${by + uy * 2}`, head, text, tx, ty, anchor: 'end' }
  }
  const y = sy(f)
  // The label sits centred over or under the dot, in the shaded year, on the
  // side away from where the curve comes in.
  const before = evalAt(fit.value.c, X_FORECAST - 0.4)
  const below = before > f
  let ty = below ? y + 23 : y - 12
  if (ty < M.t + 16) ty = y + 23
  if (ty > H.value - M.b - 6) ty = y - 12
  return { off: false, x, y, text, tx: x, ty, anchor: 'middle' }
})

// Ticks pointing in on all four sides: a major tick every whole degree and
// every second year (labelled), minor ticks every 0.2 °C and at the odd years.
const yTicks = computed(() => {
  const out = []
  for (let t = YD[0]; t <= YD[1]; t++) out.push(t)
  return out
})
const xTicks = [0, 2, 4, 6, 8, 10]
const TL = 6.25
const TM = 3.125
const tickPaths = computed(() => {
  if (!W.value) return { major: '', minor: '' }
  const l = M.l
  const r = W.value - M.r
  const t = M.t
  const b = H.value - M.b
  let major = ''
  let minor = ''
  for (const v of yTicks.value) {
    if (v === YD[0] || v === YD[1]) continue
    major += `M${l} ${sy(v)}h${TL}M${r} ${sy(v)}h${-TL}`
  }
  for (const v of xTicks) major += `M${sx(v)} ${b}v${-TL}M${sx(v)} ${t}v${TL}`
  for (let v = 1; v < 10; v += 2) minor += `M${sx(v)} ${b}v${-TM}M${sx(v)} ${t}v${TM}`
  for (let k = YD[0] * 5 + 1; k < YD[1] * 5; k++) {
    if (k % 5 === 0) continue
    minor += `M${l} ${sy(k / 5)}h${TM}M${r} ${sy(k / 5)}h${-TM}`
  }
  return { major, minor }
})

// ---- controls ---------------------------------------------------------------------------
function setDegree(v) { d.value = clamp(Math.round(Number(v)), 0, D_MAX) }
function onInput(e) { setDegree(e.target.value) }
function pickRow(deg, e) {
  setDegree(deg)
  if (e?.detail) e.currentTarget.blur()
}
// After a drag of the slider, arrows go back to the deck.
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

// ---- presenter ↔ audience: the same slide in another window follows ------------------------
const { $page, $renderContext } = useSlideContext()
const instance = Math.random().toString(36).slice(2)
const syncKey = () => `PolyDegree:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
let pending = 0
let touched = false
const stateJSON = () => JSON.stringify({ d: d.value })
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch(d, () => {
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
      shared = m.state
      touched = true
      d.value = JSON.parse(m.state).d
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
  nextTick(openSync)
})
onBeforeUnmount(() => {
  ro?.disconnect()
  if (tween) cancelAnimationFrame(tween)
  if (pending) cancelAnimationFrame(pending)
  chan?.close()
  chan = null
})
</script>

<template>
  <section class="pdg" :class="{ 'pdg-wait': !ready }">
    <figure ref="boxRef" class="pdg-plot">
      <svg
        v-if="W > 0 && H > 0"
        ref="svgRef"
        class="pdg-svg ixf"
        :width="W"
        :height="H"
        role="img"
        :aria-label="fit ? `The ten yearly means and the least-squares polynomial of degree ${d}: chi-square ${fmt(fit.chi2, 2)}, ${fmt(fit.f, 2)} degrees for 2026` : 'Loading'"
      >
        <defs>
          <clipPath :id="`pdg-clip-${instance}`">
            <rect :x="M.l" :y="M.t" :width="W - M.l - M.r" :height="H - M.t - M.b" />
          </clipPath>
        </defs>
        <template v-if="ready">
          <!-- the year with no data: 2026 -->
          <rect class="pdg-future" :x="sx(9.5)" :y="M.t" :width="W - M.r - sx(9.5)" :height="H - M.t - M.b" />
          <g :clip-path="`url(#pdg-clip-${instance})`">
            <line v-if="line && d !== 1" class="pdg-line" :x1="line.x1" :y1="line.y1" :x2="line.x2" :y2="line.y2" />
            <path class="pdg-curve" :d="curve" />
          </g>
          <!-- ±σ of each point, with caps as the static figures draw them -->
          <g class="pdg-err">
            <path
              v-for="(y, i) in ys"
              :key="'e' + i"
              :d="`M${sx(X[i])} ${sy(y - sigma)}V${sy(y + sigma)}M${sx(X[i]) - 3.75} ${sy(y - sigma)}h7.5M${sx(X[i]) - 3.75} ${sy(y + sigma)}h7.5`"
            />
          </g>
          <g class="pdg-pts">
            <circle v-for="(y, i) in ys" :key="'p' + i" :cx="sx(X[i])" :cy="sy(y)" r="4.5" />
          </g>
          <!-- the forecast for 2026 -->
          <g v-if="forecast" class="pdg-fc" :class="{ 'pdg-off': forecast.off }">
            <template v-if="forecast.off">
              <path class="pdg-shaft" :d="forecast.shaft" />
              <path class="pdg-head" :d="forecast.head" />
            </template>
            <circle v-else :cx="forecast.x" :cy="forecast.y" r="6" />
            <text class="ixf-text pdg-halo" :x="forecast.tx" :y="forecast.ty" :text-anchor="forecast.anchor">{{ forecast.text }}</text>
          </g>
          <!-- legend, no frame, lower left: only when the line and the curve differ -->
          <g v-if="d !== 1" class="pdg-legend">
            <line class="pdg-line" :x1="M.l + 12" :x2="M.l + 40" :y1="H - M.b - 38" :y2="H - M.b - 38" />
            <text class="ixf-text pdg-halo" :x="M.l + 48" :y="H - M.b - 38" dy="0.33em">degree 1: the line</text>
            <line class="pdg-curve" :x1="M.l + 12" :x2="M.l + 40" :y1="H - M.b - 16" :y2="H - M.b - 16" />
            <text class="ixf-text pdg-halo" :x="M.l + 48" :y="H - M.b - 16" dy="0.33em">degree {{ d }}</text>
          </g>
          <rect class="ixf-frame" :x="M.l" :y="M.t" :width="W - M.l - M.r" :height="H - M.t - M.b" />
          <path class="ixf-minor" :d="tickPaths.minor" />
          <path class="ixf-ticks" :d="tickPaths.major" />
          <g>
            <text v-for="t in yTicks" :key="'y' + t" class="ixf-tl" :x="M.l - 6.25" :y="sy(t)" text-anchor="end" dy="0.33em">{{ t }}</text>
            <text v-for="t in xTicks" :key="'x' + t" class="ixf-tl" :x="sx(t)" :y="H - M.b + 16" text-anchor="middle">{{ X0 + t }}</text>
            <text class="ixf-label" :x="(M.l + W - M.r) / 2" :y="H - 6" text-anchor="middle">year</text>
            <text class="ixf-label" :transform="`translate(15 ${(M.t + H - M.b) / 2}) rotate(-90)`" text-anchor="middle">yearly mean (°C)</text>
          </g>
        </template>
        <text v-else-if="loadError" class="pdg-msg ixf-text" :x="W / 2" :y="H / 2" text-anchor="middle">{{ loadError }}</text>
      </svg>
    </figure>

    <aside class="pdg-side">
      <div class="pdg-slider">
        <span class="pdg-sname">degree</span>
        <input
          class="pdg-range"
          type="range"
          min="0"
          :max="D_MAX"
          step="1"
          :value="d"
          aria-label="Degree of the polynomial"
          :aria-valuetext="`degree ${d}, ${d + 1} parameters`"
          @input="onInput"
          @pointerdown.stop="releaseOnPointerUp"
          @keydown.esc="$event.target.blur()"
        >
      </div>

      <div class="pdg-readout">
        <div>degree {{ d }} · {{ d + 1 }} parameter{{ d ? 's' : '' }}</div>
        <div class="pdg-nums">
          <span class="pdg-math"><i>χ</i><sup>2</sup> = <b>{{ fit ? fmt(fit.chi2, 2) : '' }}</b></span>
          <span class="pdg-sep">·</span>
          <span>2026: <b :class="{ 'pdg-far': fit && !inY(fit.f) }">{{ fit ? fmt(fit.f, 2) : '' }}</b> °C</span>
        </div>
      </div>

      <table class="pdg-table">
        <thead>
          <tr><th>degree</th><th>parameters</th><th><i>χ</i><sup>2</sup></th><th>2026 (°C)</th></tr>
        </thead>
        <tbody>
          <tr
            v-for="r in rows"
            :key="r.deg"
            :class="{ on: r.deg === d, later: r.deg > d }"
            @mousedown.prevent
            @pointerdown.stop
            @click="pickRow(r.deg, $event)"
          >
            <td>{{ r.deg }}</td><td>{{ r.params }}</td><td>{{ r.chi2 }}</td><td :class="{ far: r.far }">{{ r.f }}</td>
          </tr>
        </tbody>
      </table>
    </aside>
  </section>
</template>

<style scoped>
/* The course look (theme/styles/tokens.css). The plot's type, frame and
   ticks: ./figure-look/figure-look.css. */
.pdg {
  display: grid;
  grid-template-columns: minmax(0, 1.35fr) minmax(0, 1fr);
  grid-template-rows: minmax(0, 1fr);
  gap: 1.3rem;
  height: 21rem;               /* off a `class: fill` slide */
  min-height: 0;
  user-select: none;
  -webkit-user-select: none;
  color: var(--fg);
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
}
.pdg-plot {
  margin: 0;
  min-width: 0;
  min-height: 0;
  position: relative;
  border: 1px solid var(--hair);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.015);
  overflow: hidden;
}
.pdg-svg {
  position: absolute;
  inset: 0;
  display: block;
  -webkit-tap-highlight-color: transparent;
}

/* ---- plot ---- */
.pdg-future { fill: var(--dim); opacity: 0.1; }
.pdg-curve { fill: none; stroke: var(--accent); stroke-width: 2.2; stroke-linejoin: round; }
.pdg-line { stroke: var(--ok); stroke-width: 2; opacity: 0.45; }
.pdg-err path { fill: none; stroke: var(--fg-2); stroke-width: 1.1; opacity: 0.7; }
.pdg-pts circle { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.pdg-fc circle { fill: var(--accent); stroke: var(--fg); stroke-width: 1.5; }
.pdg-fc text { fill: var(--accent); }
.pdg-off .pdg-shaft { fill: none; stroke: var(--warn); stroke-width: 1.8; }
.pdg-off .pdg-head { fill: var(--warn); }
.pdg-off text { fill: var(--warn); }
.pdg-legend text { fill: var(--fg); }
.pdg-msg { fill: var(--warn); }
/* Text in the plot keeps a thin edge of the background where it crosses a line. */
.pdg-halo { paint-order: stroke; stroke: var(--bg); stroke-width: 4px; stroke-linejoin: round; }

/* ---- side panel ---- */
.pdg-side {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 0.45rem;
  min-width: 0;
  min-height: 0;
}
.pdg-slider {
  display: grid;
  grid-template-columns: auto minmax(0, 1fr);
  align-items: center;
  gap: 0.7rem;
}
.pdg-sname { font-size: 1rem; color: var(--fg-2); }
.pdg-range {
  -webkit-appearance: none;
  appearance: none;
  display: block;
  width: 100%;
  height: 26px;
  margin: 0;
  background: transparent;
  cursor: pointer;
  touch-action: none;
}
.pdg-range:focus { outline: none; }
.pdg-range::-webkit-slider-runnable-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.pdg-range::-moz-range-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.pdg-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 22px;
  height: 22px;
  margin-top: -10px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.pdg-range::-moz-range-thumb {
  width: 22px;
  height: 22px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.pdg-range:focus-visible::-webkit-slider-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.pdg-range:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }

.pdg-readout { display: flex; flex-direction: column; gap: 0.1rem; font-size: 1rem; color: var(--fg-2); }
.pdg-nums { display: flex; align-items: baseline; gap: 0.5rem; font-size: 1.15rem; color: var(--fg); white-space: nowrap; }
.pdg-nums b { font-weight: 600; color: var(--accent); }
.pdg-nums b.pdg-far { color: var(--warn); }
.pdg-sep { color: var(--dim); }
.pdg-math { font-family: KaTeX_Main, 'Times New Roman', serif; font-size: 1.1em; }
.pdg-math b { font-family: var(--font-sans); font-size: 0.91em; }
.pdg-math i,
.pdg-table th i {
  font-family: KaTeX_Math, 'Times New Roman', serif;
  font-style: italic;
}
.pdg-math sup,
.pdg-table sup { font-size: 0.7em; line-height: 0; }

.pdg-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.95rem;
  table-layout: fixed;
}
.pdg-table th,
.pdg-table td { line-height: 1.15; }
.pdg-table th {
  font-weight: 400;
  color: var(--dim);
  text-align: right;
  padding: 0 0.4rem 0.15rem;
  border-bottom: 1px solid var(--hair-strong);
  white-space: nowrap;
}
.pdg-table td {
  text-align: right;
  padding: 0.05rem 0.4rem;
  white-space: nowrap;
  color: var(--fg-2);
}
.pdg-table th:nth-child(-n + 2),
.pdg-table td:nth-child(-n + 2) { text-align: center; }
.pdg-table th:nth-child(2) { width: 6.2rem; }
.pdg-table tbody tr { cursor: pointer; }
.pdg-table tbody tr:hover td { color: var(--fg); }
.pdg-table tr.later td { color: var(--dim); opacity: 0.6; }
.pdg-table tr.on td { color: var(--fg); font-weight: 600; background: color-mix(in srgb, var(--accent) 10%, transparent); }
.pdg-table tr.on td:first-child { color: var(--accent); }
.pdg-table td.far { color: var(--warn); }
.pdg-table tr.on td.far { color: var(--warn); }

.pdg-wait .pdg-side { opacity: 0.35; }
</style>
