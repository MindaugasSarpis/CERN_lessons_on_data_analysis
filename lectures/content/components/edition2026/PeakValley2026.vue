<!--
  PeakValley — χ²(μ, σ) of the LHCb D⁰ → K⁻π⁺ mass peak, a Gaussian on a
  straight line fitted to 45 bins of 2 MeV/c², as a surface over the peak's
  position μ and width σ that turns in 3D, with the path of gradient descent
  on it recomputed live from the step size η, the number of steps and the
  start; beside it the histogram and the curve of the current (μ, σ).

    <PeakValley class="fig-fill mt-sm" />          on a `class: fill` slide
    <PeakValley :eta="0.003" :start="1" />          another opening state

  Props: eta (0.001), steps (500; one of 0 to 500), start (0, 1 or 2: the
  presets below), syncId (two on one slide need different ids).

  The model: A·exp(−(m − μ)² / (2σ²)) + c0 + c1·(m − 1865), with A, c0 and
  c1 held at their best values (2190.9, 1414.1, −1.508); only μ and σ move.
  χ² = Σ ((n − model) / √n)², its slopes ∂χ²/∂μ and ∂χ²/∂σ analytic. σ
  enters as σ² only, so a step past σ = 0 is drawn as its mirror image |σ|:
  the same curve, the same walk.

  The height is log₁₀ χ², the axis labelled in χ² (100, 1000, 10 000): χ²
  runs from 53.36 at the bottom to 48 000 in a far corner, and on a linear
  axis everything below 1000 (the last steps of every walk that arrives)
  would be one flat floor. The box: μ 1800 to 1930 MeV/c² (the range of the
  slide "The D⁰ Mass Peak of LHCb", centred on the peak), σ 2 to 20 MeV/c²;
  a Gaussian left of 1815 or right of 1915 misses every bin: a flat plateau
  at χ² = 10 453.39, the χ² of the straight line alone. Below σ = 2 a
  Gaussian narrower than a bin ripples between the bin centres, so the box
  stops there; a walk that goes below is cut at the edge ("leaves the box").
  No colour key: the colour repeats the height (viridis over 300 to 50 000,
  the pit below 300 all dark).

  The look and the turning are those of DescentValley.vue (the engine of
  slidev-addon-explain3d: prepareScene, drawFrame, createMotion,
  createPainter, openSync): presenter ↔ audience sync, the view kept when η
  changes, a drag turns and tilts it, a double-click or double-tap goes back
  to the opening view; it turns by itself (60 s a turn) only while shown.

  Controls at the left: η from 0.0005 to 0.0065 (the track turns warn beyond
  2 / 375.63 = 0.00532, where the steps in σ stop shrinking at the bottom),
  the steps shown (0, 1, 2, 3, 10, 100, 500, or "play": 0 to 500 in 4 s on a
  logarithmic clock), three starts: (1855, 12) near the peak, (1830, 12)
  beside it, (1805, 5) off the histogram.

  Numbers (counts of figures/src/fitting.py d0_hist(); best values of
  d0_fit(), scipy's curve_fit): at the best (μ, σ) = (1864.47, 7.645) χ² =
  53.36 (40 degrees of freedom). Curvatures there: ∂²χ²/∂μ² = 224.7,
  ∂²χ²/∂σ² = 375.5. With η = 0.001: from (1855, 12) χ² 11 589.19, step 1
  8219.04, 3: 3498.03, 10: (1863.58, 7.70) 143.58, 100: (1864.47, 7.65)
  53.36; from (1830, 12) the Gaussian shrinks: σ below 2 at step 6, step 500
  (1828.24, 0.13), χ² 10 453.39, a needle between the bins (the line alone);
  from (1805, 5) the slopes are 0.65 and 2.11 (at (1855, 12), 1591 and 996):
  step 500 (1804.85, 4.48), χ² 10 453.57. With η = 0.003, (1855, 12) arrives by step 10. With η =
  0.0054 it never settles: σ hops between 6.29 and 9.14 (χ² 406 and 458).
-->
<script>
// The 45 bins: centres 1821 to 1909 MeV/c², counts (figures/src/fitting.py, d0_hist()).
const COUNTS = [1443, 1477, 1419, 1480, 1426, 1505, 1430, 1444, 1534, 1471, 1456, 1494, 1611, 1611, 1774,
  1868, 2068, 2454, 2749, 3068, 3426, 3746, 3605, 3499, 3220, 2824, 2515, 2254, 2027, 1768,
  1658, 1506, 1484, 1419, 1473, 1338, 1386, 1321, 1421, 1324, 1363, 1340, 1359, 1312, 1310]
const MASS = COUNTS.map((_, i) => 1821 + 2 * i)
// The best fit (d0_fit()): A, μ, σ, c0, c1.
const FIT = { A: 2190.9416043, mu: 1864.4723946, sigma: 7.6450419, c0: 1414.0850038, c1: -1.5082317 }
const MAX_STEPS = 500
const STEP_CHOICES = [0, 1, 2, 3, 10, 100, 500]
const ETA = { min: 0.0005, max: 0.0065, step: 0.0001 }
const ETA_TICKS = [0.001, 0.003, 0.005]
const PLAY_MS = 4000
// The box: μ, σ (MeV/c²), log₁₀ χ².
const BOX = [[1800, 1930], [2, 20], [1.6, 4.75]]
const GRID = { nx: 97, ny: 97 }
const STARTS = [
  { mu: 1855, s: 12, label: '1855, 12' },
  { mu: 1830, s: 12, label: '1830, 12' },
  { mu: 1805, s: 5, label: '1805, 5' },
]
const TICK_LEN = 6.25            // the explainers' tick length (LOOK.tickLen)

const bkg = (m) => FIT.c0 + FIT.c1 * (m - 1865)
const model = (m, mu, s) => FIT.A * Math.exp(-((m - mu) ** 2) / (2 * s * s)) + bkg(m)
function chi2(mu, s) {
  s = Math.max(Math.abs(s), 1e-6)
  let c = 0
  for (let i = 0; i < COUNTS.length; i++) c += (COUNTS[i] - model(MASS[i], mu, s)) ** 2 / COUNTS[i]
  return c
}
// ∂χ²/∂μ and ∂χ²/∂σ: −2 Σ (n − model)/n · ∂model, with ∂g/∂μ = g·d/σ², ∂g/∂σ = g·d²/σ³
function grad(mu, s) {
  s = Math.max(Math.abs(s), 1e-6)
  let gm = 0, gs = 0
  for (let i = 0; i < COUNTS.length; i++) {
    const d = MASS[i] - mu
    const g = FIT.A * Math.exp(-(d * d) / (2 * s * s))
    const w = (-2 * (COUNTS[i] - g - bkg(MASS[i]))) / COUNTS[i]
    gm += (w * g * d) / (s * s)
    gs += (w * g * d * d) / (s * s * s)
  }
  return [gm, gs]
}
const round = (v, d) => Number(v.toFixed(d))
function fmt(v, d) {
  const s = Number(v).toFixed(d)
  return (/^-0\.?0*$/.test(s) ? s.slice(1) : s).replace('-', '−')
}
const fmtEta = (v) => v.toFixed(4).replace(/0$/, '')
// χ² of the straight line alone, no peak: 10 453.39
const LINE_ONLY = COUNTS.reduce((c, k, i) => c + (k - bkg(MASS[i])) ** 2 / k, 0)

// The bottom and its curvatures: 2 / λmax is the largest η whose steps shrink there.
const BEST = (() => {
  const e = 1e-4, H = [[0, 0], [0, 0]]
  for (let a = 0; a < 2; a++) {
    const p = [FIT.mu, FIT.sigma]
    p[a] += e; const g1 = grad(...p)
    p[a] -= 2 * e; const g2 = grad(...p)
    H[a][0] = (g1[0] - g2[0]) / (2 * e); H[a][1] = (g1[1] - g2[1]) / (2 * e)
  }
  const tr = H[0][0] + H[1][1], det = H[0][0] * H[1][1] - H[0][1] * H[1][0]
  const lmax = (tr + Math.sqrt(tr * tr - 4 * det)) / 2
  return { mu: FIT.mu, s: FIT.sigma, chi2: chi2(FIT.mu, FIT.sigma), etaMax: 2 / lmax }
})()

const L10 = (v) => Math.log10(v)
const HEIGHTS = (() => {
  const z = []
  for (let j = 0; j < GRID.ny; j++) {
    const s = BOX[1][0] + ((BOX[1][1] - BOX[1][0]) * j) / (GRID.ny - 1)
    for (let i = 0; i < GRID.nx; i++) {
      const mu = BOX[0][0] + ((BOX[0][1] - BOX[0][0]) * i) / (GRID.nx - 1)
      z.push(round(L10(chi2(mu, s)), 4))
    }
  }
  return z
})()

// the height axis carries log₁₀ χ²; its ticks are labelled in χ²
const CHI_TEXT = { 2: '100', 3: '1000', 4: '10 000' }
const AXES = [
  { label: 'μ (MeV/c²)', lo: BOX[0][0], hi: BOX[0][1], len: 1.7, ticks: [1820, 1850, 1880, 1910], decimals: 0 },
  { label: 'σ (MeV/c²)', lo: BOX[1][0], hi: BOX[1][1], len: 1.25, ticks: [5, 10, 15, 20], decimals: 0 },
  { label: 'χ² (log scale)', lo: BOX[2][0], hi: BOX[2][1], len: 0.95, ticks: [2, 3, 4], decimals: 0 },
]
const BASE_SPEC = {
  explain3d: 1,
  name: 'peak-valley',
  label: 'chi-squared of the D0 mass peak as a surface over the peak position mu and width sigma, on a log scale: a narrow pit at the best fit, a flat plateau where the Gaussian misses the histogram, with the path of gradient descent; drag to turn',
  axes: AXES,
  view: { azim: -70, elev: 50, dist: 5, turn: 60 },
  views: [
    { id: 'front', label: 'front', azim: -90, elev: 6 },
    { id: 'side', label: 'side', azim: 0, elev: 6 },
    { id: 'above', label: 'above', azim: -90, elev: 90 },
  ],
  layers: [
    { type: 'surface', grid: { nx: GRID.nx, ny: GRID.ny }, z: 'data:Z', palette: 'viridis', range: [2.5, 4.7] },
    { type: 'marker', at: [round(BEST.mu, 3), round(BEST.s, 3), round(L10(BEST.chi2), 4)], label: '(1864.47, 7.65)', color: 'c2', lift: 0.1, dx: 10, dy: 14 },
  ],
}

const inBox = (p) => p.every((v, k) => Number.isFinite(v) && v >= BOX[k][0] && v <= BOX[k][1])
// From q (in the box) towards p (out of it): where the segment meets the box.
function exitPoint(q, p) {
  let t = 1
  for (let k = 0; k < 3; k++) {
    const d = p[k] - q[k]
    if (!Number.isFinite(p[k])) { t = 0; continue }
    if (p[k] > BOX[k][1]) t = Math.min(t, (BOX[k][1] - q[k]) / d)
    else if (p[k] < BOX[k][0]) t = Math.min(t, (BOX[k][0] - q[k]) / d)
  }
  return q.map((v, k) => v + (Number.isFinite(p[k]) ? (p[k] - v) * t : 0))
}

// The histogram beside the surface: its frame and ticks (the look of figures/src/style.py).
const HM = { l: 50, r: 10, t: 8, b: 38 }
const HX = [1820, 1910]
const HY = [0, 4200]
const HX_TICKS = [1830, 1860, 1890]
const HY_TICKS = [0, 1000, 2000, 3000, 4000]
</script>

<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref, shallowRef, watch } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'
import { prepareScene, drawFrame, createMotion, createPainter, openSync } from 'slidev-addon-explain3d'
import '../figure-look/figure-look.css'

const props = defineProps({
  eta: { type: Number, default: 0.001 },
  steps: { type: Number, default: MAX_STEPS },
  start: { type: Number, default: 0 },
  syncId: { type: String, default: 'peak-valley' },
})

const reduceMotion = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
const clampEta = (v) => Math.min(ETA.max, Math.max(ETA.min, Math.round(v / ETA.step) * ETA.step))

// ---- the descent -------------------------------------------------------------------------
const eta = ref(round(clampEta(props.eta), 4))
const n = ref(Math.max(0, Math.min(MAX_STEPS, Math.round(props.steps))))
const startId = ref(STARTS[props.start] ? props.start : 0)

// every step from the start: [μ, σ, χ²]; σ kept as |σ| (σ enters as σ²)
const rows = computed(() => {
  const s0 = STARTS[startId.value]
  let mu = s0.mu, s = s0.s
  const out = [[mu, s, chi2(mu, s)]]
  for (let k = 0; k < MAX_STEPS; k++) {
    const [gm, gs] = grad(mu, s)
    mu -= eta.value * gm
    s = Math.abs(s - eta.value * gs)
    out.push([mu, s, chi2(mu, s)])
  }
  return out
})
const pt = (r) => [r[0], r[1], L10(r[2])]
const outNow = computed(() => !inBox(pt(rows.value[n.value])))
// the first step out of the box, up to the step shown, or -1
const outAt = computed(() => {
  for (let k = 0; k <= n.value; k++) if (!inBox(pt(rows.value[k]))) return k
  return -1
})
const grows = computed(() => eta.value > BEST.etaMax)

const readout = computed(() => {
  const [mu, s, c] = rows.value[n.value]
  const [gm, gs] = grad(mu, s)
  return { mu: fmt(mu, 2), s: fmt(s, 2), c: fmt(c, 2), gm: fmt(gm, 1), gs: fmt(gs, 1) }
})
const status = computed(() => {
  const [, s, c] = rows.value[n.value]
  if (outNow.value && s < BOX[1][0]) {
    return s < 1 && Math.abs(c - LINE_ONLY) < 0.5
      ? { warn: true, text: 'σ → 0: a needle between the bins' }
      : { warn: true, text: `σ below 2 since step ${outAt.value}` }
  }
  if (outNow.value) return { warn: true, text: `out of the box since step ${outAt.value}` }
  if (grows.value) return { warn: true, text: 'the steps in σ do not shrink' }
  return null
})

// the path's layers: the line up to step n, cut into pieces where it leaves the box
function pathSpec() {
  const pieces = []
  let cur = null
  let prev = null
  let end = null
  for (let k = 0; k <= n.value; k++) {
    const p = pt(rows.value[k])
    const inside = inBox(p)
    if (inside) {
      if (!cur) { cur = []; pieces.push(cur); if (prev) cur.push(exitPoint(p, prev)) }
      cur.push(p)
      end = p
    } else if (cur) {
      end = exitPoint(cur[cur.length - 1], p)
      cur.push(end)
      cur = null
    }
    prev = p
  }
  const r4 = (v) => round(v, 4)
  const s0 = STARTS[startId.value]
  const layers = pieces.filter((q) => q.length > 1).map((q) => ({
    type: 'line', x: q.map((p) => r4(p[0])), y: q.map((p) => r4(p[1])), z: q.map((p) => r4(p[2])), color: 'c1', width: 2.4, lift: 0.08,
  }))
  layers.push({ type: 'marker', at: [s0.mu, s0.s, r4(L10(chi2(s0.mu, s0.s)))], label: `start (${s0.label})`, color: 'c1', lift: 0.1 })
  if (end) layers.push({ type: 'marker', at: end.map(r4), label: outNow.value ? 'leaves the box' : '', color: outNow.value ? 'warn' : 'c1', radius: 3.8, lift: 0.09, dx: 10, dy: -12 })
  return { explain3d: 1, name: 'peak-path', label: 'the path of gradient descent', axes: AXES, layers }
}

// ---- the scene -------------------------------------------------------------------------------
const failed = ref('')
let scene = null
let baseLayers = []
let motion = null
let pathDirty = true
try {
  scene = prepareScene(BASE_SPEC, { Z: HEIGHTS })
  baseLayers = scene.layers
  motion = createMotion(scene, { reduceMotion })
} catch (e) {
  failed.value = String(e?.message || e)
  console.error(`[PeakValley] ${failed.value}`)
}
const ready = ref(!!scene)
function rebuildPath() {
  pathDirty = false
  scene.layers = [...baseLayers, ...prepareScene(pathSpec(), {}).layers]
}

// ---- size ---------------------------------------------------------------------------------------
const plotRef = ref(null)
const itemsG = ref(null)
const W = ref(0)
const H = ref(0)
const histRef = ref(null)
const HW = ref(0)
const HH = ref(0)
let ro = null
let painter = null

// ---- the histogram ------------------------------------------------------------------------------
const hist = computed(() => {
  const w = HW.value, h = HH.value
  if (!w || !h) return null
  const pw = w - HM.l - HM.r, ph = h - HM.t - HM.b
  const x = (m) => HM.l + ((m - HX[0]) / (HX[1] - HX[0])) * pw
  const y = (v) => HM.t + (1 - (v - HY[0]) / (HY[1] - HY[0])) * ph
  const top = HM.t, bottom = HM.t + ph, left = HM.l, right = HM.l + pw
  let major = '', minor = ''
  for (const v of HY_TICKS) major += `M${left} ${y(v)}h${TICK_LEN}M${right} ${y(v)}h${-TICK_LEN}`
  for (const m of HX_TICKS) major += `M${x(m)} ${bottom}v${-TICK_LEN}M${x(m)} ${top}v${TICK_LEN}`
  for (let v = 500; v < HY[1]; v += 1000) minor += `M${left} ${y(v)}h3.125M${right} ${y(v)}h-3.125`
  for (let m = 1820; m <= 1910; m += 10) if (!HX_TICKS.includes(m) && m > HX[0] && m < HX[1]) minor += `M${x(m)} ${bottom}v-3.125M${x(m)} ${top}v3.125`
  let bars = ''
  const pts = []
  for (let i = 0; i < COUNTS.length; i++) {
    const cx = x(MASS[i]), e = Math.sqrt(COUNTS[i])
    bars += `M${cx.toFixed(1)} ${y(COUNTS[i] - e).toFixed(1)}V${y(COUNTS[i] + e).toFixed(1)}`
    pts.push({ x: cx, y: y(COUNTS[i]) })
  }
  return { w, h, pw, ph, x, y, major, minor, bars, pts }
})
const curve = computed(() => {
  const g = hist.value
  if (!g) return ''
  const [mu, s] = rows.value[n.value]
  const ss = Math.max(s, 1e-6)
  // every 0.25 MeV/c², and finer across the Gaussian itself, so a narrow one is drawn at its true height
  const ms = []
  for (let m = HX[0]; m <= HX[1] + 1e-9; m += 0.25) ms.push(m)
  for (let k = -24; k <= 24; k++) { const m = mu + (k / 6) * ss; if (m > HX[0] && m < HX[1]) ms.push(m) }
  ms.sort((a, b) => a - b)
  let d = ''
  for (const m of ms) d += `${d ? 'L' : 'M'}${g.x(m).toFixed(1)} ${g.y(model(m, mu, ss)).toFixed(1)}`
  return d
})

// ---- drawing and the clock ---------------------------------------------------------------------
const { $page, $renderContext } = useSlideContext()
const isActive = useIsSlideActive()
const live = computed(() => $renderContext?.value === 'slide' || $renderContext?.value === 'presenter')
const thumb = computed(() => $renderContext?.value === 'overview' || $renderContext?.value === 'previewNext')
const frame = shallowRef(null)
const tick = ref(0)
let raf = 0
let dragging = null
let slow = false
let tooSlow = false
let lastAt = 0
let gap = 0
let gapN = 0
let play = null

function draw(coarse) {
  if (!scene || !W.value || !H.value || !itemsG.value || failed.value) return
  try {
    if (pathDirty) rebuildPath()
    painter ||= createPainter(itemsG.value)
    // seen from above the box fills the width: room at the left for the name of the σ axis
    const left = Math.round(44 * Math.min(1, Math.max(0, (motion.elev - 60) / 30)))
    const f = drawFrame(scene, { azim: motion.azim, elev: motion.elev, state: motion.state }, { width: W.value, height: H.value }, { live: true, coarse: coarse || thumb.value, left })
    painter.paint(f.items)
    frame.value = f
  } catch (e) {
    failed.value = String(e?.message || e)
    console.error(`[PeakValley] ${failed.value}`)
  }
}
// play: a logarithmic clock, n = 501^(t / 4 s) − 1: step 1 at 0.45 s, 3 at 0.9 s, 10 at 1.5 s, 100 at 3 s
const stepAt = (u) => (u >= 1 ? MAX_STEPS : Math.max(0, Math.floor((MAX_STEPS + 1) ** u - 1)))
const timeOf = (k) => (Math.log(k + 1) / Math.log(MAX_STEPS + 1)) * PLAY_MS
function loop(now) {
  raf = 0
  if (!motion || failed.value) return
  const shown = isActive.value && live.value && !document.hidden
  let moving = motion.step(now, shown && !dragging) || !!dragging
  if (play) {
    if (!shown) stopPlay()
    else {
      const u = (now - play.t0) / PLAY_MS
      const k = stepAt(u)
      if (k !== n.value) { n.value = k; changed(false) }
      if (u >= 1) stopPlay(); else moving = true
    }
  }
  draw(moving && slow)
  if (moving) {
    if (lastAt) {
      const g = now - lastAt
      gap = gapN ? 0.8 * gap + 0.2 * g : g
      gapN++
      if (gapN > 8 && gap > 34 && !slow) { slow = true; gapN = 0 }
      else if (gapN > 8 && gap > 80 && slow && !tooSlow) { tooSlow = true; motion.spinning = false; tick.value++ }
    }
    lastAt = now
    kick()
  } else {
    lastAt = 0
    tick.value++
  }
}
function kick() { if (!raf && typeof requestAnimationFrame !== 'undefined') raf = requestAnimationFrame(loop) }
watch([ready, W, H], () => nextTick(() => { draw(false); kick() }))
watch([isActive, live], () => kick())
watch([eta, startId, n], () => { pathDirty = true; kick() }, { flush: 'sync' })

// ---- the controls ----------------------------------------------------------------------------
const playing = ref(false)
function stopPlay() { play = null; playing.value = false }
function togglePlay(e) {
  if (!ready.value) return
  if (play) stopPlay()
  else {
    const from = n.value >= MAX_STEPS ? 0 : n.value
    if (reduceMotion) n.value = MAX_STEPS
    else {
      n.value = from
      play = { t0: performance.now() - timeOf(from) }
      playing.value = true
    }
  }
  touchedHere = true
  blurAfterClick(e)
  changed()
}
function setSteps(k, e) { stopPlay(); n.value = k; touchedHere = true; blurAfterClick(e); changed() }
function setStart(i, e) { startId.value = i; touchedHere = true; blurAfterClick(e); changed() }
function reset(e) {
  stopPlay()
  eta.value = round(clampEta(props.eta), 4)
  startId.value = STARTS[props.start] ? props.start : 0
  n.value = Math.max(0, Math.min(MAX_STEPS, Math.round(props.steps)))
  touchedHere = true
  blurAfterClick(e)
  changed()
}
function onEta(e) {
  eta.value = round(clampEta(Number(e.target.value)), 4)
  touchedHere = true
  changed()
}
function pickEta(v) { eta.value = v; touchedHere = true; changed() }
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
function blurAfterClick(e) { if (e?.detail) e.currentTarget?.blur?.() }
const etaFrac = (v) => (v - ETA.min) / (ETA.max - ETA.min)

// ---- pointer on the picture: drag to turn and tilt, double-click or double-tap to reset ------------
let lastTap = { t: 0, x: 0, y: 0 }
function onDown(e) {
  if (!ready.value || (e.pointerType === 'mouse' && e.button !== 0)) return
  e.stopPropagation()
  e.preventDefault()
  const now = performance.now()
  if (now - lastTap.t < 380 && Math.hypot(e.clientX - lastTap.x, e.clientY - lastTap.y) < 30) {
    lastTap.t = 0
    motion.toView(null, now)
    changed()
    return
  }
  lastTap = { t: now, x: e.clientX, y: e.clientY }
  const r = plotRef.value.getBoundingClientRect()
  dragging = { id: e.pointerId, x: e.clientX, y: e.clientY, w: r.width, h: r.height, moved: false }
  e.currentTarget.setPointerCapture?.(e.pointerId)
}
function onMove(e) {
  if (!dragging || e.pointerId !== dragging.id) return
  const dx = e.clientX - dragging.x
  const dy = e.clientY - dragging.y
  if (!dragging.moved && Math.hypot(dx, dy) < 3) return
  dragging.moved = true
  dragging.x = e.clientX
  dragging.y = e.clientY
  motion.drag(dx / dragging.w, dy / dragging.h)
  changed()
}
function onUp(e) {
  if (!dragging || e.pointerId !== dragging.id) return
  dragging = null
  kick()
}
function toView(id, e) { if (!ready.value) return; motion.toView(id, performance.now()); blurAfterClick(e); changed() }
function toggleSpin(e) { if (!ready.value || tooSlow) return; motion.toggleSpin(); blurAfterClick(e); changed() }

// ---- presenter ↔ audience ---------------------------------------------------------------------
let sync = null
let pending = 0
let touchedHere = false
function changed(redraw = true) {
  tick.value++
  if (redraw) kick()
  if (!sync || pending) return
  pending = requestAnimationFrame(() => { pending = 0; sync?.post() })
}
watch(ready, (r) => {
  if (!r || sync || !live.value) return
  nextTick(() => {
    sync = openSync({
      key: `PeakValley:${$page.value}:${props.syncId}`,
      get: () => ({ ...motion.snapshot(), eta: eta.value, n: n.value, s: startId.value }),
      set: (s) => {
        stopPlay()
        motion.apply(s, performance.now())
        if (typeof s.eta === 'number') eta.value = s.eta
        if (typeof s.n === 'number') n.value = s.n
        if (typeof s.s === 'number' && STARTS[s.s]) startId.value = s.s
        touchedHere = true
        tick.value++
        kick()
      },
      hasMoved: () => motion.touched || touchedHere,
    })
  })
}, { immediate: true })

const ui = computed(() => {
  tick.value // eslint-disable-line no-unused-expressions
  if (!motion) return { spinning: false, view: null, canTurn: false }
  return { spinning: motion.spinning, view: motion.view, canTurn: motion.canTurn && !tooSlow }
})
const tickText = (ax, t) => (ax.k === 2 ? CHI_TEXT[t.text] ?? t.text : t.text)

onMounted(() => {
  ro = new ResizeObserver((entries) => {
    for (const e of entries) {
      const w = Math.round(e.contentRect.width), h = Math.round(e.contentRect.height)
      if (e.target === plotRef.value) { W.value = w; H.value = h }
      else if (e.target === histRef.value) { HW.value = w; HH.value = h }
    }
  })
  if (plotRef.value) ro.observe(plotRef.value)
  if (histRef.value) ro.observe(histRef.value)
})
onBeforeUnmount(() => {
  ro?.disconnect()
  if (raf) cancelAnimationFrame(raf)
  if (pending) cancelAnimationFrame(pending)
  stopPlay()
  sync?.close()
  sync = null
})
</script>

<template>
  <section class="pv" :data-state="failed ? 'failed' : 'live'">
    <aside class="pv-side">
      <div class="pv-group">
        <div class="pv-label">step size <i>η</i> <span class="pv-value" :class="{ 'pv-warn': grows }">{{ fmtEta(eta) }}</span></div>
        <div class="pv-slider" :style="{ '--cut': etaFrac(BEST.etaMax) }">
          <input
            class="pv-range"
            type="range"
            :min="ETA.min"
            :max="ETA.max"
            :step="ETA.step"
            :value="eta"
            aria-label="Step size eta"
            :aria-valuetext="fmtEta(eta)"
            @input="onEta"
            @pointerdown.stop="releaseOnPointerUp"
            @keydown.esc="$event.target.blur()"
          >
          <div class="pv-stops" aria-hidden="true">
            <span
              v-for="v in ETA_TICKS"
              :key="v"
              class="pv-stop"
              :class="{ on: Math.abs(v - eta) < 1e-9 }"
              :style="{ left: `calc(11px + (100% - 22px) * ${etaFrac(v)})` }"
              @pointerdown.stop.prevent="pickEta(v)"
            >{{ fmtEta(v) }}</span>
          </div>
        </div>
      </div>

      <div class="pv-group">
        <div class="pv-label pv-row">
          steps <span class="pv-value pv-n">{{ n }}</span>
          <button type="button" class="pv-btn pv-btn-main" tabindex="-1" :disabled="!ready" @mousedown.prevent @pointerdown.stop @click="togglePlay">
            <svg viewBox="0 0 20 20" aria-hidden="true">
              <g v-if="playing"><rect x="5" y="4" width="3.4" height="12" rx="0.8" /><rect x="11.6" y="4" width="3.4" height="12" rx="0.8" /></g>
              <path v-else d="M6 3.8v12.4a.8.8 0 0 0 1.2.7l10-6.2a.8.8 0 0 0 0-1.4l-10-6.2A.8.8 0 0 0 6 3.8z" />
            </svg>
            {{ playing ? 'pause' : 'play' }}
          </button>
          <button type="button" class="pv-btn" tabindex="-1" :disabled="!ready" @mousedown.prevent @pointerdown.stop @click="reset">reset</button>
        </div>
        <span class="pv-seg" role="group" aria-label="Steps shown">
          <button v-for="k in STEP_CHOICES" :key="k" type="button" tabindex="-1" :class="{ on: !playing && n === k }" @mousedown.prevent @pointerdown.stop @click="setSteps(k, $event)">{{ k }}</button>
        </span>
      </div>

      <div class="pv-group">
        <div class="pv-label">start (<i>μ</i>, <i>σ</i>)</div>
        <span class="pv-seg" role="group" aria-label="Start">
          <button v-for="(s, i) in STARTS" :key="i" type="button" tabindex="-1" :class="{ on: startId === i }" @mousedown.prevent @pointerdown.stop @click="setStart(i, $event)">{{ s.label }}</button>
        </span>
      </div>

      <div class="pv-readout" aria-live="polite">
        <div><span class="pv-k"><i>μ</i></span><b>{{ readout.mu }}</b> MeV/c²</div>
        <div><span class="pv-k"><i>σ</i></span><b>{{ readout.s }}</b> MeV/c²</div>
        <div><span class="pv-k"><i>χ</i>²</span><b>{{ readout.c }}</b></div>
        <div class="pv-dim"><span class="pv-k" />∂χ²/∂μ {{ readout.gm }} · ∂χ²/∂σ {{ readout.gs }}</div>
        <div v-if="status" class="pv-status" :class="{ 'pv-warn': status.warn }">{{ status.text }}</div>
      </div>
    </aside>

    <figure class="pv-fig">
      <nav class="pv-views">
        <button
          v-if="ui.canTurn"
          type="button"
          class="pv-turn"
          tabindex="-1"
          :aria-label="ui.spinning ? 'Stop turning' : 'Turn'"
          :class="{ on: ui.spinning }"
          @mousedown.prevent
          @pointerdown.stop
          @click="toggleSpin"
        >{{ ui.spinning ? 'stop turning' : 'turn' }}</button>
        <span class="pv-seg" role="group" aria-label="View">
          <button v-for="v in BASE_SPEC.views" :key="v.id" type="button" tabindex="-1" :class="{ on: ui.view === v.id }" @mousedown.prevent @pointerdown.stop @click="toView(v.id, $event)">{{ v.label }}</button>
        </span>
      </nav>
      <div ref="plotRef" class="pv-plot">
        <p v-if="failed" class="pv-msg">{{ failed }}</p>
        <svg
          v-show="!failed"
          class="pv-svg"
          :viewBox="`0 0 ${Math.max(W, 1)} ${Math.max(H, 1)}`"
          :width="Math.max(W, 1)"
          :height="Math.max(H, 1)"
          role="img"
          :aria-label="BASE_SPEC.label"
          @pointerdown="onDown"
          @pointermove="onMove"
          @pointerup="onUp"
          @pointercancel="onUp"
        >
          <title>Drag to turn; double-click or double-tap: back to the start</title>
          <g v-if="frame" class="pv-edges">
            <line v-for="(e, i) in frame.edges" :key="i" :x1="e.x1" :y1="e.y1" :x2="e.x2" :y2="e.y2" />
          </g>
          <g ref="itemsG" class="pv-items" />
          <template v-if="frame">
            <g v-for="ax in frame.axes" :key="'a' + ax.k" class="pv-axis">
              <g v-for="t in ax.ticks" :key="t.text">
                <line :x1="t.x" :y1="t.y" :x2="t.x2" :y2="t.y2" />
                <text :x="t.lx" :y="t.ly" :text-anchor="ax.anchor" dominant-baseline="central">{{ tickText(ax, t) }}</text>
              </g>
              <text class="pv-name" :x="ax.name.x" :y="ax.name.y" :text-anchor="ax.name.anchor" dominant-baseline="central">{{ ax.name.text }}</text>
            </g>
            <text v-for="(l, i) in frame.labels" :key="'l' + i" class="pv-label3d" :x="l.x" :y="l.y" :text-anchor="l.anchor" :fill="l.fill" dominant-baseline="central">{{ l.text }}</text>
          </template>
        </svg>
      </div>
    </figure>

    <figure class="pv-hist">
      <div ref="histRef" class="pv-hplot">
        <svg v-if="hist" class="pv-hsvg ixf" :viewBox="`0 0 ${hist.w} ${hist.h}`" :width="hist.w" :height="hist.h" role="img"
          aria-label="The 45 bins of the D0 mass histogram with their error bars, and the curve of the current mu and sigma">
          <defs>
            <clipPath :id="`pv-clip-${syncId}`"><rect :x="HM.l" :y="HM.t" :width="hist.pw" :height="hist.ph" /></clipPath>
          </defs>
          <path class="pv-bars" :d="hist.bars" />
          <circle v-for="(p, i) in hist.pts" :key="i" class="pv-pt" :cx="p.x" :cy="p.y" r="2.2" />
          <path class="pv-curve" :d="curve" :clip-path="`url(#pv-clip-${syncId})`" />
          <rect class="ixf-frame" :x="HM.l" :y="HM.t" :width="hist.pw" :height="hist.ph" />
          <path class="ixf-minor" :d="hist.minor" />
          <path class="ixf-ticks" :d="hist.major" />
          <text v-for="v in HY_TICKS" :key="'y' + v" class="ixf-tl" :x="HM.l - 6.25" :y="hist.y(v)" dy="0.33em" text-anchor="end">{{ v }}</text>
          <text v-for="m in HX_TICKS" :key="'x' + m" class="ixf-tl" :x="hist.x(m)" :y="HM.t + hist.ph + 16" text-anchor="middle">{{ m }}</text>
          <text class="ixf-label" :x="HM.l + hist.pw / 2" :y="hist.h - 3" text-anchor="middle"><tspan class="ixf-it">M</tspan> (MeV/c²)</text>
          <text class="ixf-label" :transform="`translate(13 ${HM.t + hist.ph / 2}) rotate(-90)`" text-anchor="middle">entries per 2 MeV</text>
        </svg>
      </div>
      <figcaption class="pv-cap">A, c₀, c₁ held at the best fit:<br>2190.9, 1414.1, −1.508</figcaption>
    </figure>
  </section>
</template>

<style scoped>
/* A <section> holding an <aside> and two <figure>s: the theme's rule for the
   direct <div> children of a fig-fill block leaves them alone. */
.pv {
  display: grid;
  grid-template-columns: 15.5rem minmax(0, 1fr) 14rem;
  grid-template-rows: minmax(0, 1fr);
  gap: 0.9rem;
  align-self: stretch;
  min-width: 0;
  min-height: 22rem;
  user-select: none;
  -webkit-user-select: none;
  color: var(--fg);
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
}

/* ---- the controls ---- */
.pv-side { display: flex; flex-direction: column; gap: 0.5rem; min-width: 0; min-height: 0; }
.pv-group { display: flex; flex-direction: column; gap: 0.25rem; }
.pv-label {
  display: flex;
  align-items: baseline;
  gap: 0.5rem;
  font-size: 0.875rem;
  font-weight: 500;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--dim);
}
.pv-label i { font-family: KaTeX_Math, 'Times New Roman', serif; text-transform: none; letter-spacing: 0; font-size: 1.15em; color: var(--fg); }
.pv-value { margin-left: auto; font-size: 1rem; letter-spacing: 0; text-transform: none; color: var(--accent); }
.pv-warn { color: var(--warn) !important; }

.pv-slider { position: relative; padding-bottom: 1.1rem; touch-action: none; }
.pv-range {
  -webkit-appearance: none;
  appearance: none;
  display: block;
  width: 100%;
  height: 28px;
  margin: 0;
  background: transparent;
  cursor: pointer;
  touch-action: none;
}
.pv-range:focus { outline: none; }
/* the track turns warn where η is larger than 2 / 375.63: the steps in σ stop shrinking */
.pv-range::-webkit-slider-runnable-track {
  height: 2px;
  border-radius: 1px;
  background: linear-gradient(to right,
    color-mix(in srgb, var(--dim) 60%, transparent) calc(11px + (100% - 22px) * var(--cut)),
    var(--warn) calc(11px + (100% - 22px) * var(--cut)));
}
.pv-range::-moz-range-track {
  height: 2px;
  border-radius: 1px;
  background: linear-gradient(to right,
    color-mix(in srgb, var(--dim) 60%, transparent) calc(11px + (100% - 22px) * var(--cut)),
    var(--warn) calc(11px + (100% - 22px) * var(--cut)));
}
.pv-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 22px;
  height: 22px;
  margin-top: -10px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.pv-range::-moz-range-thumb { width: 22px; height: 22px; border: none; border-radius: 50%; background: var(--accent); }
.pv-range:focus-visible::-webkit-slider-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.pv-range:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.pv-stops { position: absolute; left: 0; right: 0; bottom: 0; height: 1.1rem; }
.pv-stop {
  position: absolute;
  top: 0;
  transform: translateX(-50%);
  padding: 0 0.2rem;
  font-size: 0.875rem;
  line-height: 1.1rem;
  color: var(--dim);
  cursor: pointer;
}
.pv-stop.on { color: var(--accent); }

.pv-seg { display: flex; border: 1px solid var(--hair-strong); border-radius: 4px; overflow: hidden; }
.pv-seg button {
  flex: 1 1 auto;
  font-family: inherit;
  font-size: 0.875rem;
  font-weight: 500;
  font-variant-numeric: tabular-nums;
  color: var(--fg-2);
  background: none;
  border: none;
  padding: 0.3rem 0.2rem;
  cursor: pointer;
  white-space: nowrap;
  transition: color 0.3s, background-color 0.3s;
}
.pv-seg button + button { border-left: 1px solid var(--hair-strong); }
.pv-seg button:focus { outline: none; }
.pv-seg button:hover { color: var(--accent); }
.pv-seg button.on { color: var(--accent); background: color-mix(in srgb, var(--accent) 12%, transparent); }

.pv-row { display: flex; align-items: center; gap: 0.35rem; }
.pv-label.pv-row { align-items: center; }
.pv-n { margin-left: 0; min-width: 1.9rem; }
.pv-label .pv-btn:first-of-type { margin-left: auto; }
.pv-btn {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-family: var(--font-sans);
  font-size: 0.875rem;
  font-weight: 500;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.22rem 0.6rem;
  cursor: pointer;
  transition: color 0.3s, border-color 0.3s;
}
.pv-btn svg { width: 14px; height: 14px; fill: currentColor; }
.pv-btn:hover:not(:disabled) { color: var(--accent); border-color: var(--accent); }
.pv-btn:focus { outline: none; }
.pv-btn-main { width: 5.1rem; flex: none; gap: 0.3rem; padding-inline: 0.3rem; letter-spacing: 0.05em; justify-content: center; color: var(--accent); border-color: color-mix(in srgb, var(--accent) 55%, transparent); }
.pv-btn:disabled { opacity: 0.4; cursor: default; }

.pv-readout {
  display: flex;
  flex-direction: column;
  gap: 0.12rem;
  margin-top: auto;
  font-size: 1rem;
  line-height: 1.25;
  white-space: nowrap;
}
.pv-readout b { font-weight: 500; color: var(--accent); margin-right: 0.3rem; }
.pv-k { display: inline-block; width: 2.2rem; color: var(--dim); font-size: 0.875rem; letter-spacing: 0.06em; }
.pv-k i { font-family: KaTeX_Math, 'Times New Roman', serif; font-size: 1.15rem; letter-spacing: 0; color: var(--fg); }
.pv-dim { color: var(--dim); font-size: 0.875rem; }
.pv-status { font-weight: 600; font-size: 0.875rem; white-space: normal; }

/* ---- the 3D picture: the look of slidev-addon-explain3d ---- */
.pv-fig { margin: 0; display: flex; flex-direction: column; gap: 0.3rem; min-width: 0; min-height: 0; }
.pv-views { display: flex; justify-content: flex-end; gap: 0.5rem; }
.pv-turn {
  font-family: inherit;
  font-size: 0.875rem;
  font-weight: 500;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.32rem 0.7rem;
  cursor: pointer;
  transition: color 0.3s, background-color 0.3s;
}
.pv-turn:hover { color: var(--accent); }
.pv-turn:focus { outline: none; }
.pv-turn.on { color: var(--accent); background: color-mix(in srgb, var(--accent) 12%, transparent); }
.pv-views .pv-seg button { padding: 0.32rem 0.7rem; }
.pv-plot { position: relative; flex: 1 1 0; min-height: 0; }
.pv-svg {
  position: absolute;
  inset: 0;
  display: block;
  cursor: grab;
  touch-action: none;
  -webkit-tap-highlight-color: transparent;
  font-family: var(--x3d-font, var(--font-figure, 'Figure Serif', 'STIX Two Text', 'STIXGeneral', 'Times New Roman', serif));
  font-weight: 400;
  font-variant-numeric: normal;
  letter-spacing: 0;
}
.pv-svg:active { cursor: grabbing; }
.pv-edges line { stroke: var(--hair-strong); stroke-width: 1; }
.pv-items { stroke-linecap: round; stroke-linejoin: round; }
.pv-axis line { fill: none; stroke: var(--fg); stroke-width: 1; }
.pv-axis text { fill: var(--fg); font-size: var(--x3d-tick-size, var(--fig-tick-label, 13.75px)); }
.pv-axis .pv-name { font-size: var(--x3d-name-size, var(--fig-axis-label, 15.625px)); }
.pv-label3d {
  font-size: var(--x3d-tick-size, var(--fig-tick-label, 13.75px));
  font-weight: 700;
  paint-order: stroke;
  stroke: var(--bg);
  stroke-width: 3.5px;
  stroke-linejoin: round;
  pointer-events: none;
}
.pv-msg { position: absolute; inset: 0; display: grid; place-items: center; margin: 0; color: var(--warn); font-size: 0.875rem; }

/* ---- the histogram: the look of the static figures ---- */
.pv-hist { margin: 0; display: flex; flex-direction: column; gap: 0.3rem; min-width: 0; min-height: 0; }
.pv-hplot { position: relative; flex: 1 1 0; min-height: 0; }
.pv-hsvg { position: absolute; inset: 0; display: block; }
.pv-bars { fill: none; stroke: var(--fg); stroke-width: 1; }
.pv-pt { fill: var(--fg); }
.pv-curve { fill: none; stroke: var(--x3d-c1, var(--c1, #f8b64f)); stroke-width: 2.2; stroke-linejoin: round; }
.pv-cap { font-size: 0.875rem; line-height: 1.3; color: var(--dim); }

@media (prefers-reduced-motion: reduce) {
  .pv-seg button, .pv-btn, .pv-turn { transition: none; }
}
</style>
