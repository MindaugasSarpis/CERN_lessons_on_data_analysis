<!--
  LeaveOneOut — how much the slope depends on single years: leave years out
  and fit the line again to the rest.

    <LeaveOneOut />                          starts with all ten years
    <LeaveOneOut :out="[2025]" />            starts with these years left out
    <LeaveOneOut class="fig-fill mt-sm" />   on a `class: fill` slide: takes the rest of it
    <LeaveOneOut sync-id="b" />              two on one slide need different ids

  Props: out (years left out at the start), src, sigma, x0, syncId.

  Left: the ten yearly means with ± σ error bars. Click a year (anywhere in
  its column) to leave it out or take it back: it is drawn hollow and grey,
  and the least-squares line of the remaining years is drawn (it glides to
  its new place); the line of all ten stays dashed for reference. Several
  years may be out at once; at least three stay in. Right: the ten "leave one
  out" slopes, one row per year: the slope of the line fitted without that
  year, ± the σ of that nine-point fit, σa = σ / √Σ(xᵢ − x̄)² over the nine;
  the slope of all ten as a grey line with its ± σa band, no trend (a = 0)
  dashed, the years left out highlighted, and the slope of the current fit
  (the years in) as a line in the accent colour. Click a row to leave out that year alone
  (again: all ten). Buttons: all ten, without 2025 (the coldest year),
  without 2023 (the warmest). The readout: years used, a ± σa, b, and how
  many σa zero lies from a.

  Numbers (x = year − 2016, σ = 0.70 for each year; a in °C per decade = 10 ×
  per year; b = the line in 2016): all ten a = −0.555 ± 0.771 (−0.56 ± 0.77
  on the slides), b = 7.41 °C, zero 0.72 σ away. Without one year:
    2016 −0.39 ± 0.90   2017 −1.03 ± 0.84   2018 −0.31 ± 0.81
    2019 −0.55 ± 0.78   2020 −0.58 ± 0.77   2021 −0.56 ± 0.77
    2022 −0.46 ± 0.78   2023 −1.03 ± 0.81   2024 −0.73 ± 0.84
    2025 +0.22 ± 0.90 (b = 7.20 °C, zero 0.24 σ away: the largest move, +0.77,
  one σ of the slope). Without 2023: b = 7.47 °C, zero 1.28 σ away. The end
  years move it most (they have the longest lever arm), and their nine-point
  fits are the least sure (Σ(xᵢ − x̄)² = 60.0 instead of 82.5).

  Data: public/data/yearly_means.json (figures/src/interactive_data.py), as
  FitLine.vue loads it. In presenter mode the audience window follows the
  presenter's choice (BroadcastChannel, same browser), as FitLine.vue does.
  The plots have the look of the static figures (./figure-look/figure-look.css:
  STIX type, a closed frame, ticks pointing in on all four sides); the
  controls keep the slides' type.
-->
<script>
// Module scope (runs once per page): one fetch of a file for every component.
const files = new Map()
function fetchJSON(url) {
  if (!files.has(url)) {
    files.set(url, fetch(url).then((r) => {
      if (!r.ok) throw new Error(`${url}: HTTP ${r.status}`)
      return r.json()
    }))
  }
  return files.get(url)
}
// toFixed with a real minus sign and never "−0.00".
function fmt(v, d) {
  const s = Number(v).toFixed(d)
  return (/^-0\.?0*$/.test(s) ? s.slice(1) : s).replace('-', '−')
}
</script>

<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import './figure-look/figure-look.css'

const props = defineProps({
  // Years left out at the start.
  out: { type: Array, default: () => [] },
  src: { type: String, default: 'data/yearly_means.json' },
  // σ of every yearly mean, °C.
  sigma: { type: Number, default: 0.7 },
  // x = year − x0, so b is the line in the year x0.
  x0: { type: Number, default: 2016 },
  // Two LeaveOneOut on one slide need different ids (presenter ↔ audience sync).
  syncId: { type: String, default: '' },
})

const MIN_IN = 3                        // at least three years stay in the fit
const reduceMotion = typeof window !== 'undefined'
  && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches

// ---- data and the fits -------------------------------------------------------------
const years = ref([])
const ys = ref([])
const loadError = ref('')
const ready = computed(() => ys.value.length > 2 && years.value.length === ys.value.length)
const X = computed(() => years.value.map((y) => y - props.x0))

// Least squares through the points whose index passes `keep`; a and σa in °C per decade.
function fitOf(keep) {
  const x = [], y = []
  for (let i = 0; i < ys.value.length; i++) if (keep(i)) { x.push(X.value[i]); y.push(ys.value[i]) }
  const n = x.length
  if (n < 2) return null
  const xb = x.reduce((s, v) => s + v, 0) / n
  const yb = y.reduce((s, v) => s + v, 0) / n
  let Sxx = 0, Sxy = 0
  for (let i = 0; i < n; i++) { Sxx += (x[i] - xb) ** 2; Sxy += (x[i] - xb) * (y[i] - yb) }
  const aYear = Sxy / Sxx
  const sa = (props.sigma / Math.sqrt(Sxx)) * 10
  return { n, a: aYear * 10, b: yb - aYear * xb, sa, z: Math.abs(aYear * 10) / sa }
}
const all = computed(() => (ready.value ? fitOf(() => true) : null))
const loo = computed(() => (ready.value ? ys.value.map((_, k) => fitOf((i) => i !== k)) : []))

// ---- the years left out (sorted list of indices) --------------------------------------
const outIdx = ref([])
let touched = false
const isOut = (i) => outIdx.value.includes(i)
const current = computed(() => (ready.value ? fitOf((i) => !isOut(i)) : null))
const blocked = ref(false)
let blockedTimer = 0
function setOut(list) {
  outIdx.value = [...new Set(list)].filter((i) => i >= 0 && i < ys.value.length).sort((p, q) => p - q)
  touched = true
}
function toggle(i) {
  if (isOut(i)) { setOut(outIdx.value.filter((k) => k !== i)); return }
  if (ys.value.length - outIdx.value.length - 1 < MIN_IN) {
    blocked.value = true
    clearTimeout(blockedTimer)
    blockedTimer = setTimeout(() => { blocked.value = false }, 1800)
    return
  }
  setOut([...outIdx.value, i])
}
const sameAs = (list) => list.length === outIdx.value.length && list.every((v, k) => v === outIdx.value[k])

function useData(yrs, means) {
  ys.value = means.map(Number)
  years.value = yrs ? yrs.map(Number) : means.map((_, i) => props.x0 + i)
  if (!touched) {
    outIdx.value = props.out.map((yr) => years.value.indexOf(Number(yr))).filter((i) => i >= 0).sort((p, q) => p - q)
    if (ys.value.length - outIdx.value.length < MIN_IN) outIdx.value = []
  }
}
fetchJSON(import.meta.env.BASE_URL + props.src)
  .then((d) => useData(d.years, d.means))
  .catch((e) => { loadError.value = String(e.message || e) })

// ---- the drawn line glides from one fit to the next -----------------------------------
const shown = ref({ a: 0, b: 0 })
let tween = 0
function stopTween() { if (tween) cancelAnimationFrame(tween); tween = 0 }
watch(current, (f, old) => {
  if (!f) return
  stopTween()
  if (!old || reduceMotion) { shown.value = { a: f.a, b: f.b }; return }
  const s0 = { ...shown.value }, t0 = performance.now(), T = 550
  const step = (now) => {
    const u = Math.min(1, (now - t0) / T)
    const k = 1 - (1 - u) ** 4
    shown.value = { a: s0.a + (f.a - s0.a) * k, b: s0.b + (f.b - s0.b) * k }
    tween = u < 1 ? requestAnimationFrame(step) : 0
  }
  tween = requestAnimationFrame(step)
})

const read = computed(() => {
  const f = current.value
  if (!f) return null
  const names = outIdx.value.map((i) => years.value[i])
  return {
    n: f.n,
    total: ys.value.length,
    without: names.length === 0 ? ''
      : names.length <= 3 ? `without ${names.join(', ')}`
      : f.n <= 3 ? `only ${years.value.filter((_, i) => !isOut(i)).join(', ')}`
      : `without ${names.length} years`,
    a: fmt(f.a, 2),
    sa: fmt(f.sa, 2),
    b: fmt(f.b, 2),
    z: fmt(f.z, 2),
  }
})

// ---- plot geometry (two plots, one height) ----------------------------------------------
const dataBox = ref(null)
const looBox = ref(null)
const dataSvg = ref(null)
const looSvg = ref(null)
const DW = ref(0)
const LW = ref(0)
const H = ref(0)
const M = { l: 44, r: 14, t: 26, b: 44 }
let ro = null
onMounted(() => {
  ro = new ResizeObserver((entries) => {
    for (const e of entries) {
      const w = Math.round(e.contentRect.width)
      if (e.target === dataBox.value) DW.value = w
      else LW.value = w
      H.value = Math.round(e.contentRect.height)
    }
  })
  if (dataBox.value) ro.observe(dataBox.value)
  if (looBox.value) ro.observe(looBox.value)
})
const TL = 6.25
const TM = 3.125
const bottom = computed(() => H.value - M.b)

// Left: the yearly means.
const DXD = computed(() => [X.value[0] - 0.6, X.value[X.value.length - 1] + 0.6])
const DYD = [5, 9.5]
const dx = (x) => M.l + ((x - DXD.value[0]) / (DXD.value[1] - DXD.value[0])) * (DW.value - M.l - M.r)
const dxInv = (px) => DXD.value[0] + ((px - M.l) / (DW.value - M.l - M.r)) * (DXD.value[1] - DXD.value[0])
const dy = (v) => bottom.value - ((v - DYD[0]) / (DYD[1] - DYD[0])) * (H.value - M.t - M.b)
const dyTicks = [5, 6, 7, 8, 9]
const yearEvery = computed(() => {
  const step = (DW.value - M.l - M.r) / (DXD.value[1] - DXD.value[0])
  return step >= 33 ? 1 : 2
})
const dTicks = computed(() => {
  if (!ready.value || !DW.value) return { major: '', minor: '' }
  const l = M.l, r = DW.value - M.r, t = M.t, b = bottom.value
  let major = ''
  let minor = ''
  for (const v of dyTicks) major += `M${l} ${dy(v)}h${TL}M${r} ${dy(v)}h${-TL}`
  for (const x of X.value) major += `M${dx(x)} ${b}v${-TL}M${dx(x)} ${t}v${TL}`
  for (let k = DYD[0] * 5 + 1; k < DYD[1] * 5; k++) {
    if (k % 5 === 0) continue
    minor += `M${l} ${dy(k / 5)}h${TM}M${r} ${dy(k / 5)}h${-TM}`
  }
  return { major, minor }
})
const lineD = (aDec, b) => {
  const x1 = DXD.value[0] + 0.2
  const x2 = DXD.value[1] - 0.2
  return `M${dx(x1)} ${dy(b + (aDec / 10) * x1)}L${dx(x2)} ${dy(b + (aDec / 10) * x2)}`
}
const errD = (i) => {
  const x = dx(X.value[i]), y = ys.value[i], s = props.sigma
  return `M${x} ${dy(y - s)}V${dy(y + s)}M${x - 3.75} ${dy(y - s)}h7.5M${x - 3.75} ${dy(y + s)}h7.5`
}

// Right: the ten leave-one-out slopes, one row per year, the first year on top.
const LXD = [-2.5, 1.5]
const lx = (v) => M.l + ((v - LXD[0]) / (LXD[1] - LXD[0])) * (LW.value - M.l - M.r)
const rowH = computed(() => (H.value - M.t - M.b) / Math.max(1, ys.value.length))
const ly = (k) => M.t + (k + 0.5) * rowH.value
const lxStep = computed(() => ((LW.value - M.l - M.r) / 8 >= 40 ? 0.5 : 1))
const lxTicks = computed(() => {
  const out = []
  for (let k = Math.round(LXD[0] / lxStep.value); k * lxStep.value <= LXD[1] + 1e-9; k++) out.push(k * lxStep.value)
  return out
})
const lTicks = computed(() => {
  if (!ready.value || !LW.value) return { major: '', minor: '' }
  const l = M.l, r = LW.value - M.r, t = M.t, b = bottom.value
  let major = ''
  let minor = ''
  for (let k = 0; k < ys.value.length; k++) major += `M${l} ${ly(k)}h${TL}M${r} ${ly(k)}h${-TL}`
  for (let k = -25; k <= 15; k++) {
    const v = k / 10
    const onMajor = Math.abs(v / lxStep.value - Math.round(v / lxStep.value)) < 1e-9
    if (v <= LXD[0] + 1e-9 || v >= LXD[1] - 1e-9) continue
    if (onMajor) major += `M${lx(v)} ${b}v${-TL}M${lx(v)} ${t}v${TL}`
    else if (k % 5 !== 0 || lxStep.value === 1) minor += `M${lx(v)} ${b}v${-TM}M${lx(v)} ${t}v${TM}`
  }
  return { major, minor }
})
const looErrD = (k) => {
  const f = loo.value[k]
  const y = ly(k), x1 = lx(f.a - f.sa), x2 = lx(f.a + f.sa)
  return `M${x1} ${y}H${x2}M${x1} ${y - 3.75}v7.5M${x2} ${y - 3.75}v7.5`
}
// The current fit: a line across the rows at its slope.
const markX = computed(() => lx(Math.min(LXD[1], Math.max(LXD[0], shown.value.a))))
// The key above the frame, laid out from the right edge.
const lKey = computed(() => {
  const r = LW.value - M.r
  return { zero: r - 54, inn: r - 132, all: r - 228 }
})

// ---- pointer: a click on a year ---------------------------------------------------------
function toSvg(svg, e) {
  const m = svg?.getScreenCTM()
  if (!m) return null
  return new DOMPoint(e.clientX, e.clientY).matrixTransform(m.inverse())
}
// Left: the year whose column is under the pointer.
function onDataDown(e) {
  if (!ready.value || (e.pointerType === 'mouse' && e.button !== 0)) return
  e.stopPropagation()                       // no Slidev swipe
  e.preventDefault()
  const p = toSvg(dataSvg.value, e)
  if (!p || p.y < M.t - 4 || p.y > bottom.value + 22) return
  const x = Math.round(dxInv(p.x))
  const i = X.value.indexOf(x)
  if (i >= 0) toggle(i)
}
// Right: the row under the pointer; that year alone out, or all ten again.
function onLooDown(e) {
  if (!ready.value || (e.pointerType === 'mouse' && e.button !== 0)) return
  e.stopPropagation()
  e.preventDefault()
  const p = toSvg(looSvg.value, e)
  if (!p || p.y < M.t || p.y > bottom.value || p.x < 0 || p.x > LW.value - M.r) return
  const k = Math.floor((p.y - M.t) / rowH.value)
  if (k < 0 || k >= ys.value.length) return
  setOut(sameAs([k]) ? [] : [k])
}

// ---- buttons ----------------------------------------------------------------------------
const buttons = computed(() => {
  if (!ready.value) return []
  const idx = (yr) => years.value.indexOf(yr)
  const list = [{ key: 'all', text: 'all ten', out: [], main: true }]
  for (const yr of [2025, 2023]) if (idx(yr) >= 0) list.push({ key: 'w' + yr, text: `without ${yr}`, out: [idx(yr)] })
  return list
})
function press(btn, e) {
  setOut(btn.out)
  if (e?.detail) e.currentTarget.blur()
}

// ---- presenter ↔ audience: the same slide in another window follows ------------------------
const { $page, $renderContext } = useSlideContext()
const instance = Math.random().toString(36).slice(2)
const syncKey = () => `LeaveOneOut:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
const stateJSON = () => JSON.stringify({ out: outIdx.value })
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch(outIdx, () => {
  if (!chan) return
  const s = stateJSON()
  if (s === shared) return
  shared = s
  post({ type: 'state', state: s })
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
      outIdx.value = JSON.parse(m.state).out
    } else if (m.type === 'hello' && touched) {
      post({ type: 'state', state: stateJSON() })
    }
  }
  post({ type: 'hello' })
}
watch(ready, (r) => { if (r) nextTick(openSync) }, { immediate: true })

onBeforeUnmount(() => {
  ro?.disconnect()
  stopTween()
  clearTimeout(blockedTimer)
  chan?.close()
  chan = null
})
</script>

<template>
  <section class="loo" :class="{ 'loo-wait': !ready }">
    <!-- left: the ten yearly means, the fit to the years in, the fit to all ten -->
    <figure ref="dataBox" class="loo-plot">
      <svg
        v-if="DW > 0 && H > 0"
        ref="dataSvg"
        class="loo-svg ixf"
        :width="DW"
        :height="H"
        role="img"
        :aria-label="read ? `The ten yearly means, ${read.without}; the line fitted to ${read.n} years has slope ${read.a} degrees per decade` : 'Loading'"
        @pointerdown="onDataDown"
      >
        <template v-if="ready">
          <path class="loo-allline" :d="lineD(all.a, all.b)" />
          <path class="loo-line" :d="lineD(shown.a, shown.b)" />
          <g v-for="(y, i) in ys" :key="'p' + i" :class="isOut(i) ? 'loo-out' : 'loo-in'">
            <path class="loo-err" :d="errD(i)" />
            <circle class="loo-pt" :cx="dx(X[i])" :cy="dy(y)" r="4.5" />
          </g>
          <rect class="ixf-frame" :x="M.l" :y="M.t" :width="DW - M.l - M.r" :height="H - M.t - M.b" />
          <path class="ixf-minor" :d="dTicks.minor" />
          <path class="ixf-ticks" :d="dTicks.major" />
          <text v-for="t in dyTicks" :key="'y' + t" class="ixf-tl" :x="M.l - 6.25" :y="dy(t)" text-anchor="end" dy="0.33em">{{ t }}</text>
          <text class="ixf-tl" :x="M.l - 6.25" :y="M.t - 12" text-anchor="end" dy="0.33em">°C</text>
          <template v-for="(yr, i) in years" :key="'x' + yr">
            <text
              v-if="i % yearEvery === 0 || isOut(i)"
              class="ixf-tl"
              :class="{ 'loo-tl-out': isOut(i) }"
              :x="dx(X[i])"
              :y="bottom + 16"
              text-anchor="middle"
            >{{ yr }}</text>
          </template>
          <text class="ixf-label" :x="(M.l + DW - M.r) / 2" :y="H - 6" text-anchor="middle">year</text>
          <!-- key, above the frame on the right -->
          <path class="loo-allline" :d="`M${DW - M.r - 206} ${M.t - 12}h20`" />
          <text class="loo-key ixf-text" :x="DW - M.r - 180" :y="M.t - 12" dy="0.33em">all ten</text>
          <path class="loo-line" :d="`M${DW - M.r - 118} ${M.t - 12}h20`" />
          <text class="loo-key ixf-text" :x="DW - M.r - 92" :y="M.t - 12" dy="0.33em">years in</text>
        </template>
        <text v-else-if="loadError" class="loo-msg ixf-text" :x="DW / 2" :y="H / 2" text-anchor="middle">{{ loadError }}</text>
      </svg>
    </figure>

    <!-- right: the slope without each year -->
    <figure ref="looBox" class="loo-plot">
      <svg
        v-if="LW > 0 && H > 0"
        ref="looSvg"
        class="loo-svg ixf"
        :width="LW"
        :height="H"
        role="img"
        :aria-label="ready ? `The slope fitted without each year; all ten: ${fmt(all.a, 2)} plus or minus ${fmt(all.sa, 2)} degrees per decade` : 'Loading'"
        @pointerdown="onLooDown"
      >
        <template v-if="ready">
          <!-- the years left out -->
          <template v-for="(f, k) in loo" :key="'h' + k">
            <rect v-if="isOut(k)" class="loo-row-on" :x="M.l" :y="ly(k) - rowH / 2" :width="LW - M.l - M.r" :height="rowH" />
          </template>
          <!-- all ten: the slope and its ± σ band -->
          <rect class="loo-band" :x="lx(all.a - all.sa)" :y="M.t" :width="lx(all.a + all.sa) - lx(all.a - all.sa)" :height="H - M.t - M.b" />
          <line class="loo-allslope" :x1="lx(all.a)" :x2="lx(all.a)" :y1="M.t" :y2="bottom" />
          <line class="loo-zero" :x1="lx(0)" :x2="lx(0)" :y1="M.t" :y2="bottom" />
          <line class="loo-mark" :x1="markX" :x2="markX" :y1="M.t" :y2="bottom" />
          <g v-for="(f, k) in loo" :key="'r' + k" :class="isOut(k) ? 'loo-r-on' : 'loo-r'">
            <path class="loo-rerr" :d="looErrD(k)" />
            <circle class="loo-rpt" :cx="lx(f.a)" :cy="ly(k)" r="4.5" />
          </g>
          <rect class="ixf-frame" :x="M.l" :y="M.t" :width="LW - M.l - M.r" :height="H - M.t - M.b" />
          <path class="ixf-minor" :d="lTicks.minor" />
          <path class="ixf-ticks" :d="lTicks.major" />
          <text
            v-for="(yr, k) in years"
            :key="'y' + yr"
            class="ixf-tl"
            :class="{ 'loo-tl-on': isOut(k) }"
            :x="M.l - 6.25"
            :y="ly(k)"
            text-anchor="end"
            dy="0.33em"
          >{{ yr }}</text>
          <text v-for="t in lxTicks" :key="'x' + t" class="ixf-tl" :x="lx(t)" :y="bottom + 16" text-anchor="middle">{{ fmt(t, 1) }}</text>
          <text class="ixf-label" :x="(M.l + LW - M.r) / 2" :y="H - 6" text-anchor="middle">slope <tspan class="ixf-it">a</tspan> without that year (°C per decade)</text>
          <!-- above the frame: the rows' name on the left, the key on the right -->
          <text class="loo-key ixf-text" :x="4" :y="M.t - 12" dy="0.33em">year left out</text>
          <rect class="loo-band" :x="lKey.all" :y="M.t - 19" width="14" height="14" />
          <path class="loo-allslope" :d="`M${lKey.all + 7} ${M.t - 19}v14`" />
          <text class="loo-key ixf-text" :x="lKey.all + 19" :y="M.t - 12" dy="0.33em">all ten ± σ</text>
          <path class="loo-mark" :d="`M${lKey.inn + 4} ${M.t - 19}v14`" />
          <text class="loo-key ixf-text" :x="lKey.inn + 11" :y="M.t - 12" dy="0.33em">years in</text>
          <path class="loo-zero" :d="`M${lKey.zero + 4} ${M.t - 19}v14`" />
          <text class="loo-key ixf-text" :x="lKey.zero + 11" :y="M.t - 12" dy="0.33em">no trend</text>
        </template>
      </svg>
    </figure>

    <!-- bottom left: the readout -->
    <div class="loo-read" aria-live="polite">
      <template v-if="read">
        <div class="loo-row">
          <span><b>{{ read.n }}</b> of {{ read.total }} years <span class="loo-unit">{{ read.without }}</span></span>
          <span><i>b</i> = <b>{{ read.b }}</b> <span class="loo-unit">°C</span></span>
        </div>
        <div class="loo-row">
          <span><i>a</i> = <b class="loo-k">{{ read.a }} ± {{ read.sa }}</b> <span class="loo-unit">°C per decade</span></span>
          <span class="loo-sig">zero <b>{{ read.z }} σ</b> away</span>
        </div>
      </template>
    </div>

    <!-- bottom right: what to do, and the buttons -->
    <div class="loo-controls">
      <div class="loo-help" :class="{ 'loo-help-warn': blocked }">
        {{ blocked ? 'At least three years stay in the fit.' : 'Click a year to leave it out; the line is fitted to the rest.' }}
      </div>
      <div class="loo-buttons">
        <button
          v-for="btn in buttons"
          :key="btn.key"
          type="button"
          class="loo-btn"
          :class="{ 'loo-btn-main': btn.main, on: sameAs(btn.out) }"
          @mousedown.prevent
          @pointerdown.stop
          @click="press(btn, $event)"
        >{{ btn.text }}</button>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* The course look (theme/styles/tokens.css). The plots' type, frame and
   ticks: ./figure-look/figure-look.css. */
.loo {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  grid-template-rows: minmax(0, 1fr) auto;
  column-gap: 1.3rem;
  row-gap: 0.55rem;
  height: 21rem;               /* off a `class: fill` slide */
  min-height: 0;
  user-select: none;
  -webkit-user-select: none;
  color: var(--fg);
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
}
.loo-plot {
  margin: 0;
  min-width: 0;
  min-height: 0;
  position: relative;
  border: 1px solid var(--hair);
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.015);
  overflow: hidden;
}
.loo-svg {
  position: absolute;
  inset: 0;
  display: block;
  cursor: pointer;
  touch-action: none;
  -webkit-tap-highlight-color: transparent;
}

/* ---- left plot ---- */
.loo-in .loo-err { fill: none; stroke: var(--dim); stroke-width: 1.2; opacity: 0.6; }
.loo-in .loo-pt { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.loo-out .loo-err { fill: none; stroke: var(--dim); stroke-width: 1; opacity: 0.3; }
.loo-out .loo-pt { fill: var(--bg); stroke: var(--dim); stroke-width: 1.5; }
.loo-line { fill: none; stroke: var(--accent); stroke-width: 2.6; stroke-linecap: round; }
.loo-allline { fill: none; stroke: var(--fg-2); stroke-width: 1.4; stroke-dasharray: 5 4; opacity: 0.6; }
.loo-key { fill: var(--fg-2); }
.loo-tl-out { fill: var(--dim); text-decoration: line-through; }
.loo-msg { fill: var(--warn); }

/* ---- right plot ---- */
.loo-row-on { fill: var(--accent); opacity: 0.12; }
.loo-band { fill: var(--fg-2); opacity: 0.12; }
.loo-allslope { fill: none; stroke: var(--fg-2); stroke-width: 1.4; opacity: 0.8; }
.loo-zero { stroke: var(--dim); stroke-width: 1; stroke-dasharray: 4 4; }

.loo-tl-on { fill: var(--accent); }
.loo-r .loo-rerr { fill: none; stroke: var(--fg-2); stroke-width: 1.2; opacity: 0.7; }
.loo-r .loo-rpt { fill: var(--fg); stroke: var(--bg); stroke-width: 1.5; }
.loo-r-on .loo-rerr { fill: none; stroke: var(--accent); stroke-width: 1.6; }
.loo-r-on .loo-rpt { fill: var(--accent); stroke: var(--fg); stroke-width: 1.5; }
.loo-mark { fill: none; stroke: var(--accent); stroke-width: 1.6; }

/* ---- readout ---- */
.loo-read {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 0.2rem;
  min-width: 0;
  font-size: 1rem;
  line-height: 1.35;
  white-space: nowrap;
}
.loo-row { display: flex; gap: 1.1rem; align-items: baseline; }
.loo-read i {
  font-family: KaTeX_Math, 'Times New Roman', serif;
  font-style: italic;
  font-size: 1.12em;
}
.loo-read b { font-weight: 600; }
.loo-k { color: var(--accent); }
.loo-unit { color: var(--dim); font-size: 0.9rem; }
.loo-sig b { color: var(--accent); }

/* ---- controls (right-aligned: Slidev's navigation sits, unseen until
   hovered, over the bottom-left of the slide and would take a click there) ---- */
.loo-controls { display: flex; flex-direction: column; justify-content: center; gap: 0.3rem; min-width: 0; }
.loo-help {
  font-size: 0.9rem;
  line-height: 1.3;
  color: var(--fg-2);
  text-align: right;
  white-space: nowrap;
}
.loo-help-warn { color: var(--warn); }
.loo-buttons { display: flex; justify-content: flex-end; gap: 0.5rem; }
.loo-btn {
  font-family: var(--font-sans);
  font-size: 1rem;
  font-weight: 500;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.15rem 0.7rem;
  cursor: pointer;
  font-variant-numeric: tabular-nums;
  transition: color 0.3s var(--ease), border-color 0.3s var(--ease);
}
.loo-btn:hover,
.loo-btn:focus-visible { color: var(--accent); border-color: var(--accent); outline: none; }
.loo-btn-main { color: var(--accent); border-color: color-mix(in srgb, var(--accent) 55%, transparent); }
.loo-btn.on { color: var(--bg); background: var(--accent); border-color: var(--accent); }
.loo-btn.on:hover { color: var(--bg); }

.loo-wait .loo-read,
.loo-wait .loo-controls { opacity: 0.35; }

@media (prefers-reduced-motion: reduce) {
  .loo-btn { transition: none; }
}
</style>
