<!--
  TriggerCut — a trigger's cut on the LHCb D⁰ → K⁻π⁺ candidates: keep a
  candidate only if its transverse momentum pT is above a threshold, and see
  what is left of the D⁰ mass peak.

    <TriggerCut class="fig-fill mt-sm" />     on a `class: fill` slide: takes the rest of it
    <TriggerCut :cut="3000" />                the cut shown first, MeV/c
    <TriggerCut sync-id="b" />                two on one slide need different ids

  Props: cut (0 to 10 000 MeV/c, in steps of 250; default 0, no cut), src (the
  data file under public/), syncId.

  Left: the pT of the 91 583 candidates (bins of 250 MeV/c, log scale), the
  cut as a vertical line that can be dragged, the kept part filled. Right: the
  mass M of the kept candidates (1820 to 1910 MeV/c², bins of 2 MeV, error bars
  √n; the bins of the slide "The D⁰ Mass Peak of LHCb"), the peak window 1846
  to 1884 (19 bins, ±2.5σ of the fitted peak) and the two grey side bands
  1820–1840 and 1890–1910. B, the random pairs under the peak: a straight line
  through the mean count per bin of the two side bands (dashed), summed over
  the 19 bins of the window (= 19/20 of the side bands' count, the window being
  centred between them); S = the count in the window − B; the measure shown is
  S/B. The slider and the buttons (no cut, 3000, 4000, 6000) set the same cut.

  Numbers (figures/src/interactive_l09_trigger_data.py prints them for every
  cut; data public/data/l09_d0_trigger.json, from
  lectures/workbook/docs/data/D0_KPi.csv, CERN Open Data Portal record 401):
    no cut  kept 91 583 (100 %)    S 20 942 (100 %)  B 26 698  S/B 0.78
    3000    kept 48 636 (53.1 %)   S 15 620 (74.6 %) B 12 462  S/B 1.25
    4000    kept 16 776 (18.3 %)   S 8453 (40.4 %)   B 3109    S/B 2.72
    6000    kept 3649 (3.98 %)     S 2347 (11.2 %)   B 474     S/B 4.95
  (the readout's own rounding; S in % of S with no cut).
  S/B stops growing near 7000 (5.31) and falls past it (8000: 4.81, 10 000: 3.13). The
  file holds almost no candidate below 2500 MeV/c (69, and one at 755): it was
  selected before it was written, so cuts up to 2500 change nothing. Mean pT:
  side bands 3232 MeV/c, the D⁰ (window minus side bands) 4165 MeV/c.

  In presenter mode the audience window follows the presenter's cut
  (BroadcastChannel, same browser), as FitLine.vue does. The plots have the
  look of the static figures (./figure-look/figure-look.css); the controls keep
  the slides' type, as PeakValley.vue and DescentSteps.vue.
-->
<script>
// Module scope (runs once per page): every TriggerCut shares one fetch of a file.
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
// Thousands with a space from five digits on (1865, 91 583), as on the slides.
function int(v) {
  const s = String(Math.round(v))
  return s.length > 4 ? s.replace(/\B(?=(\d{3})+(?!\d))/g, ' ') : s
}
function pct(v) {
  if (v >= 99.995) return '100'
  return v >= 10 ? v.toFixed(1) : v.toFixed(2)
}
const CUT_STEP = 250
const PRESETS = [0, 3000, 4000, 6000]
const LOG_TOP = 5                         // the pT axis: 1 to 10⁵ candidates per bin
const SUP = { 0: '1', 1: '10', 2: '10²', 3: '10³', 4: '10⁴', 5: '10⁵' }
const PT_TICKS = [0, 4000, 8000, 12000]
const M_TICKS = [1830, 1860, 1890]
const PM = { l: 44, r: 18, t: 8, b: 38 }    // the pT plot's margins
const MM = { l: 48, r: 8, t: 8, b: 38 }    // the mass plot's margins
const TICK = 6.25
const MINOR = 3.125
// a tick step of 1, 2 or 5 × 10ᵏ giving three to six ticks up to top
function niceStep(top) {
  const raw = top / 4
  const p = 10 ** Math.floor(Math.log10(raw))
  for (const m of [1, 2, 2.5, 5, 10]) if (m * p >= raw) return m * p
  return 10 * p
}
</script>

<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import '../figure-look/figure-look.css'

const props = defineProps({
  // The cut shown first, MeV/c: 0 to 10 000, in steps of 250.
  cut: { type: Number, default: 0 },
  src: { type: String, default: 'data/l09_d0_trigger.json' },
  // Two TriggerCut on one slide need different ids (presenter ↔ audience sync).
  syncId: { type: String, default: '' },
})

// ---- the data -----------------------------------------------------------------------------
const data = ref(null)
const loadError = ref('')
fetchJSON(import.meta.env.BASE_URL + props.src)
  .then((d) => { data.value = d })
  .catch((e) => { loadError.value = String(e.message || e) })
const ready = computed(() => !!data.value)

const maxIdx = computed(() => (data.value ? data.value.cuts.length - 1 : 40))
const toIdx = (c) => Math.max(0, Math.min(maxIdx.value, Math.round(c / CUT_STEP)))
const idx = ref(Math.max(0, Math.round(props.cut / CUT_STEP)))
watch(data, () => { idx.value = toIdx(idx.value * CUT_STEP) })
const cutValue = computed(() => (data.value ? data.value.cuts[idx.value] : idx.value * CUT_STEP))

// S and B in the peak window (see the header): B from the side bands' line, S = N − B.
function bins(d, lo, hi) {
  const m = d.mass
  return [(lo - m.lo) / m.width, (hi - m.lo) / m.width]
}
function measure(i) {
  const d = data.value
  const n = d.mass.counts[i]
  const sum = (lo, hi) => { const [a, b] = bins(d, lo, hi); let s = 0; for (let k = a; k < b; k++) s += n[k]; return s }
  const [s1, s2] = d.sides
  const nL = sum(...s1), nR = sum(...s2)
  const bL = nL / ((s1[1] - s1[0]) / d.mass.width), bR = nR / ((s2[1] - s2[0]) / d.mass.width)
  const cL = (s1[0] + s1[1]) / 2, cR = (s2[0] + s2[1]) / 2
  const line = (m) => bL + ((bR - bL) * (m - cL)) / (cR - cL)
  const [a, b] = bins(d, ...d.peak)
  let N = 0, B = 0
  for (let k = a; k < b; k++) { N += n[k]; B += line(d.mass.lo + d.mass.width * (k + 0.5)) }
  return { n, N, B, S: N - B, line }
}
const now = computed(() => (data.value ? measure(idx.value) : null))
const none = computed(() => (data.value ? measure(0) : null))
const readout = computed(() => {
  if (!now.value) return null
  const d = data.value, k = d.kept[idx.value], m = now.value
  return {
    kept: int(k),
    total: int(d.total),
    keptPct: pct((100 * k) / d.total),
    S: int(m.S),
    sPct: pct((100 * m.S) / none.value.S),
    B: int(m.B),
    SB: m.B > 0 ? (m.S / m.B).toFixed(2) : '–',
  }
})

// ---- size ---------------------------------------------------------------------------------
const ptRef = ref(null)
const mRef = ref(null)
const PW = ref(0), PH = ref(0), MW = ref(0), MH = ref(0)
let ro = null

// ---- the pT plot ----------------------------------------------------------------------------
const ptPlot = computed(() => {
  const d = data.value, w = PW.value, h = PH.value
  if (!d || !w || !h) return null
  const pt = d.pt
  const pw = w - PM.l - PM.r, ph = h - PM.t - PM.b
  const left = PM.l, right = PM.l + pw, top = PM.t, bottom = PM.t + ph
  const x = (v) => left + ((v - pt.lo) / (pt.hi - pt.lo)) * pw
  const y = (c) => bottom - (Math.log10(Math.max(c, 1)) / LOG_TOP) * ph
  // the outline of every bin, and the kept bins (lower edge ≥ the cut) as a filled shape
  const cut = cutValue.value
  let all = `M${left} ${bottom}`
  let kept = ''
  for (let i = 0; i < pt.counts.length; i++) {
    const x0 = x(pt.lo + i * pt.width), x1 = x(pt.lo + (i + 1) * pt.width), yy = y(pt.counts[i])
    all += `L${x0.toFixed(1)} ${yy.toFixed(1)}L${x1.toFixed(1)} ${yy.toFixed(1)}`
    if (pt.lo + i * pt.width >= cut && pt.counts[i] > 0) {
      kept += `M${x0.toFixed(1)} ${bottom}V${yy.toFixed(1)}H${x1.toFixed(1)}V${bottom}Z`
    }
  }
  all += `L${right} ${bottom}`
  let major = '', minor = ''
  for (const v of PT_TICKS) major += `M${x(v)} ${bottom}v${-TICK}M${x(v)} ${top}v${TICK}`
  for (let v = 1000; v < pt.hi; v += 1000) if (!PT_TICKS.includes(v)) minor += `M${x(v)} ${bottom}v${-MINOR}M${x(v)} ${top}v${MINOR}`
  const yTicks = []
  for (let e = 0; e <= LOG_TOP; e++) {
    const yy = bottom - (e / LOG_TOP) * ph
    yTicks.push({ e, y: yy })
    major += `M${left} ${yy}h${TICK}M${right} ${yy}h${-TICK}`
    if (e < LOG_TOP) for (let m = 2; m < 10; m++) {
      const ym = bottom - ((e + Math.log10(m)) / LOG_TOP) * ph
      minor += `M${left} ${ym}h${MINOR}M${right} ${ym}h${-MINOR}`
    }
  }
  const cx = x(cut)
  const labelRight = cx < left + pw * 0.62
  return { w, h, pw, ph, left, right, top, bottom, x, all, kept, major, minor, yTicks, cx, labelRight }
})

// ---- the mass plot --------------------------------------------------------------------------
const mPlot = computed(() => {
  const d = data.value, w = MW.value, h = MH.value, m = now.value
  if (!d || !w || !h || !m) return null
  const pw = w - MM.l - MM.r, ph = h - MM.t - MM.b
  const left = MM.l, right = MM.l + pw, top = MM.t, bottom = MM.t + ph
  const lo = d.mass.lo, hi = d.mass.hi, bw = d.mass.width
  let peakTop = 0
  for (const c of m.n) peakTop = Math.max(peakTop, c + Math.sqrt(c))
  const step = niceStep(peakTop * 1.12)
  const yTop = Math.max(step, Math.ceil((peakTop * 1.12) / step) * step)
  const x = (v) => left + ((v - lo) / (hi - lo)) * pw
  const y = (v) => bottom - (v / yTop) * ph
  let bars = ''
  const pts = []
  m.n.forEach((c, i) => {
    const cx = x(lo + bw * (i + 0.5)), e = Math.sqrt(c)
    bars += `M${cx.toFixed(1)} ${y(Math.max(0, c - e)).toFixed(1)}V${y(c + e).toFixed(1)}`
    pts.push({ x: cx, y: y(c) })
  })
  let major = '', minor = ''
  for (const v of M_TICKS) major += `M${x(v)} ${bottom}v${-TICK}M${x(v)} ${top}v${TICK}`
  for (let v = 1820; v <= 1910; v += 10) if (!M_TICKS.includes(v) && v > lo && v < hi) minor += `M${x(v)} ${bottom}v${-MINOR}M${x(v)} ${top}v${MINOR}`
  const yTicks = []
  for (let v = 0; v <= yTop + 1e-9; v += step) {
    yTicks.push({ v, y: y(v) })
    major += `M${left} ${y(v)}h${TICK}M${right} ${y(v)}h${-TICK}`
    const half = v + step / 2
    if (half < yTop) minor += `M${left} ${y(half)}h${MINOR}M${right} ${y(half)}h${-MINOR}`
  }
  const bline = `M${left} ${y(m.line(lo)).toFixed(1)}L${right} ${y(m.line(hi)).toFixed(1)}`
  const band = (a, b) => ({ x: x(a), w: x(b) - x(a) })
  return {
    w, h, pw, ph, left, right, top, bottom, x, y, bars, pts, major, minor, yTicks, bline,
    sides: d.sides.map((s) => band(...s)), peak: band(...d.peak),
  }
})

// ---- the controls -----------------------------------------------------------------------------
let touched = false
function setIdx(i) { idx.value = toIdx(i * CUT_STEP); touched = true }
function onRange(e) { setIdx(Number(e.target.value) / CUT_STEP) }
function pick(c, e) { setIdx(c / CUT_STEP); if (e?.detail) e.currentTarget?.blur?.() }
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
// on the pT plot: press anywhere and drag, the cut follows the pointer
let drag = null
function cutAt(e) {
  const g = ptPlot.value
  if (!g) return
  const r = e.currentTarget.getBoundingClientRect()
  const px = e.clientX - r.left
  const v = ((px - g.left) / g.pw) * (data.value.pt.hi - data.value.pt.lo) + data.value.pt.lo
  setIdx(Math.round(v / CUT_STEP))
}
function onDown(e) {
  if (!ready.value || (e.pointerType === 'mouse' && e.button !== 0)) return
  e.stopPropagation()
  e.preventDefault()
  drag = e.pointerId
  e.currentTarget.setPointerCapture?.(e.pointerId)
  cutAt(e)
}
function onMove(e) { if (drag === e.pointerId) cutAt(e) }
function onUp(e) { if (drag === e.pointerId) drag = null }

// ---- presenter ↔ audience: the same slide in another window follows ----------------------
const { $page, $renderContext } = useSlideContext()
const instance = Math.random().toString(36).slice(2)
const syncKey = () => `TriggerCut:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
let pending = 0
const stateJSON = () => JSON.stringify({ i: idx.value })
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch(idx, () => {
  if (!chan || pending) return
  pending = requestAnimationFrame(() => {
    pending = 0
    const s = stateJSON()
    if (s === shared) return
    shared = s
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
      const s = JSON.parse(m.state)
      if (typeof s.i === 'number') idx.value = toIdx(s.i * CUT_STEP)
    } else if (m.type === 'hello' && touched) {
      post({ type: 'state', state: stateJSON() })
    }
  }
  post({ type: 'hello' })
}
watch(ready, (r) => { if (r) nextTick(openSync) }, { immediate: true })

onMounted(() => {
  ro = new ResizeObserver((entries) => {
    for (const e of entries) {
      const w = Math.round(e.contentRect.width), h = Math.round(e.contentRect.height)
      if (e.target === ptRef.value) { PW.value = w; PH.value = h }
      else if (e.target === mRef.value) { MW.value = w; MH.value = h }
    }
  })
  if (ptRef.value) ro.observe(ptRef.value)
  if (mRef.value) ro.observe(mRef.value)
})
onBeforeUnmount(() => {
  ro?.disconnect()
  if (pending) cancelAnimationFrame(pending)
  chan?.close()
  chan = null
})
</script>

<template>
  <section class="tc" :class="{ 'tc-wait': !ready }">
    <figure class="tc-fig">
      <div ref="ptRef" class="tc-plot">
        <svg
          v-if="ptPlot"
          class="tc-svg tc-drag ixf"
          :viewBox="`0 0 ${ptPlot.w} ${ptPlot.h}`"
          :width="ptPlot.w"
          :height="ptPlot.h"
          role="img"
          :aria-label="`The transverse momentum of the 91 583 candidates on a log scale; the cut at ${cutValue} MeV/c, the candidates above it kept`"
          @pointerdown="onDown"
          @pointermove="onMove"
          @pointerup="onUp"
          @pointercancel="onUp"
        >
          <rect class="tc-gone" :x="ptPlot.left" :y="ptPlot.top" :width="Math.max(0, ptPlot.cx - ptPlot.left)" :height="ptPlot.ph" />
          <path class="tc-kept" :d="ptPlot.kept" />
          <path class="tc-hist" :d="ptPlot.all" />
          <line class="tc-cut" :x1="ptPlot.cx" :x2="ptPlot.cx" :y1="ptPlot.top" :y2="ptPlot.bottom" />
          <circle class="tc-knob" :cx="ptPlot.cx" :cy="ptPlot.top + 14" r="6" />
          <text
            class="tc-cutlab ixf-text"
            :x="ptPlot.cx + (ptPlot.labelRight ? 11 : -11)"
            :y="ptPlot.top + 19"
            :text-anchor="ptPlot.labelRight ? 'start' : 'end'"
          ><tspan class="ixf-it">p</tspan><tspan dy="0.3em" font-size="0.75em">T</tspan><tspan dy="-0.3em"> &gt; {{ cutValue }}</tspan></text>
          <rect class="ixf-frame" :x="ptPlot.left" :y="ptPlot.top" :width="ptPlot.pw" :height="ptPlot.ph" />
          <path class="ixf-minor" :d="ptPlot.minor" />
          <path class="ixf-ticks" :d="ptPlot.major" />
          <text v-for="t in ptPlot.yTicks" :key="'y' + t.e" class="ixf-tl" :x="ptPlot.left - 6.25" :y="t.y" dy="0.33em" text-anchor="end">{{ SUP[t.e] }}</text>
          <text v-for="v in PT_TICKS" :key="'x' + v" class="ixf-tl" :x="ptPlot.x(v)" :y="ptPlot.bottom + 16" text-anchor="middle">{{ v }}</text>
          <text class="ixf-label" :x="ptPlot.left + ptPlot.pw / 2" :y="ptPlot.h - 3" text-anchor="middle"><tspan class="ixf-it">p</tspan><tspan dy="0.3em" font-size="0.75em">T</tspan><tspan dy="-0.3em"> (MeV/c)</tspan></text>
          <text class="ixf-label" :transform="`translate(12 ${ptPlot.top + ptPlot.ph / 2}) rotate(-90)`" text-anchor="middle">candidates per 250 MeV/c</text>
        </svg>
        <p v-else-if="loadError" class="tc-msg">{{ loadError }}</p>
      </div>
      <figcaption class="tc-cap">Drag the line: a candidate is kept only if its <i>p</i><sub>T</sub> is above the cut.</figcaption>
    </figure>

    <figure class="tc-fig">
      <div ref="mRef" class="tc-plot">
        <svg
          v-if="mPlot"
          class="tc-svg ixf"
          :viewBox="`0 0 ${mPlot.w} ${mPlot.h}`"
          :width="mPlot.w"
          :height="mPlot.h"
          role="img"
          :aria-label="`The mass of the kept candidates, 1820 to 1910 MeV/c squared, the D0 peak in the window 1846 to 1884 over a straight-line background from the side bands; S over B ${readout?.SB}`"
        >
          <rect v-for="(s, i) in mPlot.sides" :key="'s' + i" class="tc-side" :x="s.x" :y="mPlot.top" :width="s.w" :height="mPlot.ph" />
          <rect class="tc-peak" :x="mPlot.peak.x" :y="mPlot.top" :width="mPlot.peak.w" :height="mPlot.ph" />
          <path class="tc-bline" :d="mPlot.bline" />
          <path class="tc-bars" :d="mPlot.bars" />
          <circle v-for="(p, i) in mPlot.pts" :key="i" class="tc-pt" :cx="p.x" :cy="p.y" r="2.2" />
          <text class="tc-wlab ixf-text" :x="mPlot.peak.x + mPlot.peak.w / 2" :y="mPlot.top + 18" text-anchor="middle">peak window</text>
          <rect class="ixf-frame" :x="mPlot.left" :y="mPlot.top" :width="mPlot.pw" :height="mPlot.ph" />
          <path class="ixf-minor" :d="mPlot.minor" />
          <path class="ixf-ticks" :d="mPlot.major" />
          <text v-for="t in mPlot.yTicks" :key="'y' + t.v" class="ixf-tl" :x="mPlot.left - 6.25" :y="t.y" dy="0.33em" text-anchor="end">{{ t.v }}</text>
          <text v-for="v in M_TICKS" :key="'x' + v" class="ixf-tl" :x="mPlot.x(v)" :y="mPlot.bottom + 16" text-anchor="middle">{{ v }}</text>
          <text class="ixf-label" :x="mPlot.left + mPlot.pw / 2" :y="mPlot.h - 3" text-anchor="middle"><tspan class="ixf-it">M</tspan> (MeV/c²)</text>
          <text class="ixf-label" :transform="`translate(12 ${mPlot.top + mPlot.ph / 2}) rotate(-90)`" text-anchor="middle">entries per 2 MeV</text>
        </svg>
      </div>
      <figcaption class="tc-cap"><i>B</i>: the dashed line through the grey side bands, under the window; <i>S</i> = the rest of the window.</figcaption>
    </figure>

    <aside class="tc-side-panel">
      <div class="tc-group">
        <div class="tc-label">cut on <i>p</i><sub>T</sub> <span class="tc-value">&gt; {{ cutValue }}</span></div>
        <input
          class="tc-range"
          type="range"
          min="0"
          :max="maxIdx * CUT_STEP"
          :step="CUT_STEP"
          :value="cutValue"
          :disabled="!ready"
          aria-label="Cut on the transverse momentum, MeV/c"
          :aria-valuetext="`${cutValue} MeV/c`"
          @input="onRange"
          @pointerdown.stop="releaseOnPointerUp"
          @keydown.esc="$event.target.blur()"
        >
        <span class="tc-seg" role="group" aria-label="Cut">
          <button
            v-for="c in PRESETS"
            :key="c"
            type="button"
            tabindex="-1"
            :class="{ on: cutValue === c }"
            :disabled="!ready"
            @mousedown.prevent
            @pointerdown.stop
            @click="pick(c, $event)"
          >{{ c === 0 ? 'none' : c }}</button>
        </span>
      </div>

      <table v-if="readout" class="tc-readout" aria-live="polite">
        <tbody>
          <tr><th>kept</th><td><b>{{ readout.kept }}</b></td></tr>
          <tr class="tc-sub"><th /><td>of {{ readout.total }} · {{ readout.keptPct }} %</td></tr>
          <tr class="tc-head"><th colspan="2">in the peak window</th></tr>
          <tr><th><i>S</i></th><td><b>{{ readout.S }}</b></td></tr>
          <tr class="tc-sub"><th /><td>{{ readout.sPct }} % of the D⁰</td></tr>
          <tr><th><i>B</i></th><td><b>{{ readout.B }}</b></td></tr>
          <tr class="tc-main"><th><i>S</i>/<i>B</i></th><td><b>{{ readout.SB }}</b></td></tr>
          <tr class="tc-sub"><th /><td>D⁰ per random pair</td></tr>
        </tbody>
      </table>
    </aside>
  </section>
</template>

<style scoped>
/* A <section> holding two <figure>s and an <aside>: the theme's rule for the
   direct <div> children of a fig-fill block leaves them alone. Colours: the
   tokens of theme/styles/tokens.css. */
.tc {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.12fr) 13rem;
  grid-template-rows: minmax(0, 1fr);
  gap: 1rem;
  align-self: stretch;
  min-width: 0;
  min-height: 20rem;
  user-select: none;
  -webkit-user-select: none;
  color: var(--fg);
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
}
.tc-wait .tc-side-panel { opacity: 0.35; }

/* ---- the plots ---- */
.tc-fig { margin: 0; display: flex; flex-direction: column; gap: 0.3rem; min-width: 0; min-height: 0; }
.tc-plot { position: relative; flex: 1 1 0; min-height: 0; }
.tc-svg { position: absolute; inset: 0; display: block; -webkit-tap-highlight-color: transparent; }
.tc-drag { cursor: ew-resize; touch-action: none; }
.tc-cap { font-size: 0.875rem; line-height: 1.3; color: var(--dim); min-height: 2.6em; }
.tc-cap i { font-family: KaTeX_Math, 'Times New Roman', serif; font-size: 1.1em; color: var(--fg-2); }
.tc-cap sub { font-size: 0.75em; }
.tc-msg { position: absolute; inset: 0; display: grid; place-items: center; margin: 0; color: var(--warn); font-size: 0.875rem; }

.tc-hist { fill: none; stroke: var(--fg-2); stroke-width: 1; stroke-linejoin: miter; }
.tc-kept { fill: color-mix(in srgb, var(--accent) 30%, transparent); stroke: none; }
.tc-gone { fill: color-mix(in srgb, var(--dim) 12%, transparent); }
.tc-cut { stroke: var(--accent); stroke-width: 2; }
.tc-knob { fill: var(--accent); stroke: var(--bg); stroke-width: 1.5; }
.tc-cutlab { fill: var(--accent); }

.tc-side { fill: color-mix(in srgb, var(--dim) 16%, transparent); }
.tc-peak { fill: color-mix(in srgb, var(--accent) 9%, transparent); }
.tc-bline { fill: none; stroke: var(--fg-2); stroke-width: 1.4; stroke-dasharray: 5 4; }
.tc-bars { fill: none; stroke: var(--fg); stroke-width: 1; }
.tc-pt { fill: var(--fg); }
.tc-wlab { fill: var(--accent); }
/* Text in the plot keeps a thin edge of the background where it crosses a line. */
.tc-cutlab,
.tc-wlab { paint-order: stroke; stroke: var(--bg); stroke-width: 4px; stroke-linejoin: round; }

/* ---- the controls ---- */
.tc-side-panel { display: flex; flex-direction: column; gap: 0.9rem; min-width: 0; min-height: 0; }
.tc-group { display: flex; flex-direction: column; gap: 0.35rem; }
.tc-label {
  display: flex;
  align-items: baseline;
  gap: 0.4rem;
  font-size: 0.875rem;
  font-weight: 500;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--dim);
}
.tc-label i { font-family: KaTeX_Math, 'Times New Roman', serif; text-transform: none; letter-spacing: 0; font-size: 1.15em; color: var(--fg); }
.tc-label sub { text-transform: none; letter-spacing: 0; color: var(--fg); margin-left: -0.3rem; }
.tc-value { margin-left: auto; font-size: 1rem; letter-spacing: 0; text-transform: none; color: var(--accent); }

.tc-range {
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
.tc-range:focus { outline: none; }
.tc-range::-webkit-slider-runnable-track { height: 2px; border-radius: 1px; background: color-mix(in srgb, var(--dim) 60%, transparent); }
.tc-range::-moz-range-track { height: 2px; border-radius: 1px; background: color-mix(in srgb, var(--dim) 60%, transparent); }
.tc-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 22px;
  height: 22px;
  margin-top: -10px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.tc-range::-moz-range-thumb { width: 22px; height: 22px; border: none; border-radius: 50%; background: var(--accent); }
.tc-range:focus-visible::-webkit-slider-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.tc-range:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }

.tc-seg { display: flex; border: 1px solid var(--hair-strong); border-radius: 4px; overflow: hidden; }
.tc-seg button {
  flex: 1 1 0;
  font-family: inherit;
  font-size: 0.875rem;
  font-weight: 500;
  font-variant-numeric: tabular-nums;
  color: var(--fg-2);
  background: none;
  border: none;
  padding: 0.3rem 0.1rem;
  cursor: pointer;
  white-space: nowrap;
  transition: color 0.3s, background-color 0.3s;
}
.tc-seg button + button { border-left: 1px solid var(--hair-strong); }
.tc-seg button:focus { outline: none; }
.tc-seg button:hover { color: var(--accent); }
.tc-seg button.on { color: var(--accent); background: color-mix(in srgb, var(--accent) 12%, transparent); }
.tc-seg button:disabled { opacity: 0.4; cursor: default; }

.tc-readout {
  margin-top: auto;
  width: 100%;
  border-collapse: collapse;
  font-size: 1rem;
  line-height: 1.3;
  white-space: nowrap;
}
.tc-readout tr,
.tc-readout th,
.tc-readout td { border: none; background: none; }
.tc-readout th {
  width: 3rem;
  padding: 0.05rem 0;
  text-align: left;
  font-weight: 400;
  font-size: 0.875rem;
  letter-spacing: 0.06em;
  color: var(--dim);
  vertical-align: baseline;
}
.tc-readout th i { font-family: KaTeX_Math, 'Times New Roman', serif; font-size: 1.2rem; letter-spacing: 0; color: var(--fg); }
.tc-readout td { padding: 0.05rem 0; text-align: left; vertical-align: baseline; }
.tc-readout b { font-weight: 500; color: var(--accent); }
.tc-sub td { font-size: 0.875rem; color: var(--dim); padding-bottom: 0.4rem; }
.tc-readout .tc-head th {
  width: auto;
  padding: 0.35rem 0 0.15rem;
  border-top: 1px solid var(--hair-strong);
  font-weight: 500;
  font-size: 0.875rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
}
.tc-main b { font-size: 1.2rem; }

@media (prefers-reduced-motion: reduce) {
  .tc-seg button { transition: none; }
}
</style>
