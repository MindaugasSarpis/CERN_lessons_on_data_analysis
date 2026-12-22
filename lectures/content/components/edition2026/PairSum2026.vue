<!--
  PairSum — a sum on many cores: n numbers added in rounds of pairs.

    <PairSum />                         eight numbers, 3 1 4 1 5 9 2 6
    <PairSum :n="16" />                 the number of numbers shown first (2 to 32)
    <PairSum class="fig-fill mt-sm" />  on a `class: fill` slide: takes the rest of it
    <PairSum sync-id="b" />             two PairSums on one slide need different ids

  The top row holds the numbers: 3, 1, 4, 1, 5, 9, 2, 6, then the next digits
  of π up to the 32nd (3 1 4 1 5 9 2 6 5 3 5 8 9 7 9 3 2 3 8 4 6 2 6 4 3 3 8 3
  2 7 9 5). Each round adds neighbours in pairs, all at once (one core a
  pair); an odd one out passes down unchanged (dashed). "next round" shows
  one round per click, "all rounds" the whole tree, "reset" the numbers
  only; moving the slider also goes back to the numbers only.

  Numbers: rounds = ceil(log2 n), additions one after another = n − 1.
  n = 8: 4 5 14 8, then 9 22, then 31 (3 rounds, 7 additions); the first 16
  digits add up to 80 (4 rounds), all 32 to 155 (5 rounds). A million
  numbers: 20 rounds, since 2^20 = 1 048 576 is the first power of two
  above a million, and 999 999 additions in a row.

  In presenter mode the audience window follows the presenter's n and
  rounds (BroadcastChannel, same browser), as FitLine.vue does. The tree is
  SVG in the figures' face (./figure-look/figure-look.css); the controls keep
  the slides' type.
-->
<script setup>
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import '../figure-look/figure-look.css'

const props = defineProps({
  // How many numbers are shown first: 2 to 32.
  n: { type: Number, default: 8 },
  // Two PairSums on one slide need different ids (presenter ↔ audience sync).
  syncId: { type: String, default: '' },
})

// 3, 1, 4, 1, 5, 9, 2, 6 and on: the first 32 digits of π.
const DIGITS = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5, 8, 9, 7, 9, 3, 2, 3, 8, 4, 6, 2, 6, 4, 3, 3, 8, 3, 2, 7, 9, 5]
const N_MIN = 2
const N_MAX = DIGITS.length
const clampN = (v) => Math.min(N_MAX, Math.max(N_MIN, Math.round(Number(v) || 8)))

const n = ref(clampN(props.n))
const shown = ref(0) // rounds revealed: 0 = the numbers only

// ---- the rounds -----------------------------------------------------------------
// levels[0] = the numbers; levels[k] = after round k. Each node: its value,
// its position in leaf units, its children (indices one level up) and
// whether it passed down unchanged.
const levels = computed(() => {
  const first = DIGITS.slice(0, n.value).map((v, i) => ({ v, u: i, kids: [], pass: false }))
  const out = [first]
  let cur = first
  while (cur.length > 1) {
    const next = []
    for (let i = 0; i < cur.length; i += 2) {
      if (i + 1 < cur.length) {
        next.push({ v: cur[i].v + cur[i + 1].v, u: (cur[i].u + cur[i + 1].u) / 2, kids: [i, i + 1], pass: false })
      } else {
        next.push({ v: cur[i].v, u: cur[i].u, kids: [i], pass: true })
      }
    }
    out.push(next)
    cur = next
  }
  return out
})
const rounds = computed(() => levels.value.length - 1)
const total = computed(() => levels.value[levels.value.length - 1][0].v)
const additionsIn = (k) => levels.value[k].filter((d) => !d.pass).length
const done = computed(() => shown.value >= rounds.value)

// ---- geometry -------------------------------------------------------------------
const boxRef = ref(null)
const W = ref(0)
const H = ref(0)
let ro = null
onMounted(() => {
  ro = new ResizeObserver(([e]) => {
    W.value = Math.round(e.contentRect.width)
    H.value = Math.round(e.contentRect.height)
  })
  if (boxRef.value) ro.observe(boxRef.value)
})

const LABEL_W = 86 // the round labels on the left
const PAD_R = 6
const geo = computed(() => {
  const w = W.value
  const h = H.value
  if (w < 200 || h < 120) return null
  const cnt = n.value
  const avail = w - LABEL_W - PAD_R
  const s = Math.min(92, avail / cnt) // one leaf's slot
  const x0 = LABEL_W + (avail - cnt * s) / 2 + s / 2
  const rows = rounds.value + 1
  const rowH = Math.min(74, (h - 4) / rows)
  const y0 = (h - rows * rowH) / 2 + rowH / 2
  const bh = Math.min(34, Math.max(22, rowH * 0.56))
  const lv = levels.value.map((nodes, k) => {
    const xs = nodes.map((d) => x0 + d.u * s)
    let gap = Infinity
    for (let i = 1; i < xs.length; i++) gap = Math.min(gap, xs[i] - xs[i - 1])
    const bw = Math.min(56, gap === Infinity ? 56 : gap * 0.86)
    return { y: y0 + k * rowH, xs, bw }
  })
  return { lv, bh, rowH }
})

// The lines from a node's children (one level up) to the node.
function linksOf(k) {
  const g = geo.value
  const up = g.lv[k - 1]
  const me = g.lv[k]
  const y1 = up.y + g.bh / 2
  const y2 = me.y - g.bh / 2
  return levels.value[k].map((d, i) => ({
    key: i,
    pass: d.pass,
    d: d.kids.map((c) => `M${up.xs[c].toFixed(1)} ${y1.toFixed(1)}L${me.xs[i].toFixed(1)} ${y2.toFixed(1)}`).join(''),
  }))
}

// ---- controls ---------------------------------------------------------------------
const stops = [2, 4, 8, 16, 32]
const fracOf = (v) => (v - N_MIN) / (N_MAX - N_MIN)
function setN(v) {
  const m = clampN(v)
  if (m === n.value) return
  n.value = m
  shown.value = 0
}
function next(e) {
  if (!done.value) shown.value += 1
  if (e?.detail) e.currentTarget.blur()
}
function all(e) {
  shown.value = rounds.value
  if (e?.detail) e.currentTarget.blur()
}
function reset(e) {
  shown.value = 0
  if (e?.detail) e.currentTarget.blur()
}
// A native range input: after a drag the focus goes back to the deck, so the
// arrow keys move the slides again (see edition2026/SmoothingWindow2026.vue).
function releaseOnPointerUp(e) {
  const el = e.currentTarget
  const fin = () => {
    window.removeEventListener('pointerup', fin)
    window.removeEventListener('pointercancel', fin)
    requestAnimationFrame(() => el.blur())
  }
  window.addEventListener('pointerup', fin)
  window.addEventListener('pointercancel', fin)
}

const group = (v) => String(v).replace(/\B(?=(\d{3})+(?!\d))/g, ' ')

// ---- presenter ↔ audience: the same slide in another window follows ----------------
const { $page, $renderContext } = useSlideContext()
const instance = Math.random().toString(36).slice(2) // a window's id, not shown
const syncKey = () => `PairSum:${$page.value}:${props.syncId}`
let chan = null
let shared = ''
let pending = 0
let touched = false
const stateJSON = () => JSON.stringify({ n: n.value, shown: shown.value })
function post(msg) { chan?.postMessage({ key: syncKey(), from: instance, ...msg }) }
watch([n, shown], () => {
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
onMounted(() => {
  const ctx = $renderContext?.value
  if (typeof BroadcastChannel === 'undefined' || (ctx !== 'slide' && ctx !== 'presenter')) return
  shared = stateJSON()
  chan = new BroadcastChannel('course-interactive-figures')
  chan.onmessage = ({ data: m }) => {
    if (!m || m.key !== syncKey() || m.from === instance) return
    if (m.type === 'state') {
      shared = m.state
      touched = true
      const s = JSON.parse(m.state)
      n.value = clampN(s.n)
      shown.value = Math.max(0, Math.min(s.shown, rounds.value))
    } else if (m.type === 'hello' && touched) {
      post({ type: 'state', state: stateJSON() })
    }
  }
  post({ type: 'hello' })
})
onBeforeUnmount(() => {
  ro?.disconnect()
  if (pending) cancelAnimationFrame(pending)
  chan?.close()
  chan = null
})
</script>

<template>
  <section class="ps">
    <div class="ps-row">
      <div class="ps-control">
        <div class="ps-label">numbers <span class="ps-value">{{ n }}</span></div>
        <div class="ps-slider">
          <input
            class="ps-range"
            type="range"
            :min="N_MIN"
            :max="N_MAX"
            step="1"
            :value="n"
            aria-label="How many numbers"
            :aria-valuetext="`${n} numbers`"
            @input="setN($event.target.value)"
            @pointerdown.stop="releaseOnPointerUp"
            @keydown.esc="$event.target.blur()"
          >
          <div class="ps-stops" aria-hidden="true">
            <span
              v-for="v in stops"
              :key="v"
              class="ps-stop"
              :class="{ on: v === n }"
              :style="{ left: `calc(11px + (100% - 22px) * ${fracOf(v)})` }"
              @pointerdown.stop.prevent="setN(v)"
            >{{ v }}</span>
          </div>
        </div>
      </div>
      <div class="ps-buttons">
        <button type="button" class="ps-btn ps-btn-main" :disabled="done" @mousedown.prevent @pointerdown.stop @click="next">next round</button>
        <button type="button" class="ps-btn" :disabled="done" @mousedown.prevent @pointerdown.stop @click="all">all rounds</button>
        <button type="button" class="ps-btn" :disabled="shown === 0" @mousedown.prevent @pointerdown.stop @click="reset">reset</button>
        <span class="ps-status" aria-live="polite">round <b>{{ shown }}</b> of {{ rounds }}</span>
      </div>
    </div>

    <figure ref="boxRef" class="ps-plot">
      <svg
        v-if="geo"
        class="ps-svg ixf"
        :width="W"
        :height="H"
        role="img"
        :aria-label="`${n} numbers added in pairs: ${shown} of ${rounds} rounds shown${done ? `, total ${total}` : ''}`"
      >
        <!-- the rounds shown, each with the lines from its pairs -->
        <g v-for="k in shown" :key="`r${n}-${k}`" class="ps-round" :class="{ 'ps-new': k === shown }">
          <path
            v-for="l in linksOf(k)"
            :key="l.key"
            class="ps-link"
            :class="{ 'ps-pass': l.pass }"
            :d="l.d"
          />
        </g>
        <g v-for="(nodes, k) in levels" :key="`l${n}-${k}`">
          <template v-if="k <= shown">
            <text class="ps-rl" :x="0" :y="geo.lv[k].y" :dy="k ? '-0.25em' : '0.35em'">{{ k ? `round ${k}` : 'numbers' }}</text>
            <text v-if="k" class="ps-rl ps-rl-2" :x="0" :y="geo.lv[k].y" dy="1em">{{ additionsIn(k) }} at once</text>
            <g class="ps-level" :class="{ 'ps-new': k === shown && k > 0, 'ps-top': k === 0 }">
              <g v-for="(d, i) in nodes" :key="i" :class="{ 'ps-pass': d.pass, 'ps-last': k === rounds }">
                <rect
                  class="ps-box"
                  :x="geo.lv[k].xs[i] - geo.lv[k].bw / 2"
                  :y="geo.lv[k].y - geo.bh / 2"
                  :width="geo.lv[k].bw"
                  :height="geo.bh"
                  rx="3"
                />
                <text class="ps-num" :x="geo.lv[k].xs[i]" :y="geo.lv[k].y" dy="0.35em">{{ d.v }}</text>
              </g>
            </g>
          </template>
        </g>
      </svg>
    </figure>

    <div class="ps-readout">
      <div><span class="ps-num-a">{{ n }}</span> numbers: <span class="ps-num-a">{{ rounds }}</span> {{ rounds === 1 ? 'round' : 'rounds' }} in pairs, <span class="ps-num-a">{{ n - 1 }}</span> {{ n === 2 ? 'addition' : 'additions' }} one after another</div>
      <div class="ps-dim">A million numbers: 20 rounds in pairs, {{ group(999999) }} additions one after another.</div>
    </div>
  </section>
</template>

<style scoped>
/* The course look (theme/styles/tokens.css). The root takes `fig-fill` on a
   `class: fill` slide (flex: 1 1 0 there); off one it is 21rem high. */
.ps {
  display: flex;
  flex-direction: column;
  gap: 0.45rem;
  height: 21rem;
  min-height: 0;
  user-select: none;
  -webkit-user-select: none;
  color: var(--fg);
  font-family: var(--font-sans);
  font-variant-numeric: tabular-nums;
}
.ps-row,
.ps > .ps-row {
  /* `.ps >` outranks the theme's `.fig-fill > div { flex-direction: column }` */
  display: flex;
  flex-direction: row;
  flex: none;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1.5rem;
}
.ps > .ps-readout { flex: none; }
.ps-control { flex: 0 1 20rem; min-width: 0; }
.ps-label {
  display: flex;
  align-items: baseline;
  gap: 0.6rem;
  font-size: 0.875rem;
  font-weight: 500;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--dim);
}
.ps-value {
  font-size: 1rem;
  letter-spacing: 0;
  text-transform: none;
  color: var(--accent);
}
.ps-slider { position: relative; padding-bottom: 1.25rem; touch-action: none; }
.ps-range {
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
.ps-range:focus { outline: none; }
.ps-range::-webkit-slider-runnable-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.ps-range::-moz-range-track {
  height: 2px;
  background: color-mix(in srgb, var(--dim) 60%, transparent);
  border-radius: 1px;
}
.ps-range::-webkit-slider-thumb {
  -webkit-appearance: none;
  appearance: none;
  width: 22px;
  height: 22px;
  margin-top: -10px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.ps-range::-moz-range-thumb {
  width: 22px;
  height: 22px;
  border: none;
  border-radius: 50%;
  background: var(--accent);
}
.ps-range:focus-visible::-webkit-slider-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.ps-range:focus-visible::-moz-range-thumb { box-shadow: 0 0 0 4px var(--bg), 0 0 0 5px var(--fg); }
.ps-stops { position: absolute; left: 0; right: 0; bottom: 0; height: 1.2rem; }
.ps-stop {
  position: absolute;
  top: 0;
  transform: translateX(-50%);
  padding: 0 0.25rem;
  font-size: 0.875rem;
  color: var(--dim);
  cursor: pointer;
}
.ps-stop.on { color: var(--accent); }

.ps-buttons { display: flex; align-items: center; gap: 0.6rem; padding-top: 0.9rem; }
.ps-btn {
  font-family: var(--font-sans);
  font-size: 0.875rem;
  font-weight: 500;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--fg-2);
  background: none;
  border: 1px solid var(--hair-strong);
  border-radius: 4px;
  padding: 0.38rem 0.85rem;
  cursor: pointer;
  white-space: nowrap;
  touch-action: manipulation;
  transition: color 0.3s var(--ease), border-color 0.3s var(--ease);
}
.ps-btn:hover:not(:disabled),
.ps-btn:focus-visible { color: var(--accent); border-color: var(--accent); outline: none; }
.ps-btn-main { color: var(--accent); border-color: color-mix(in srgb, var(--accent) 55%, transparent); }
.ps-btn:disabled { opacity: 0.4; cursor: default; }
.ps-status { margin-left: 0.4rem; font-size: 1rem; color: var(--dim); white-space: nowrap; }
.ps-status b { color: var(--accent); font-weight: 500; }

.ps-plot {
  margin: 0;
  position: relative;
  flex: 1 1 0;
  min-height: 0;
}
.ps-svg { position: absolute; inset: 0; display: block; overflow: visible; }

/* ---- the tree ---- */
.ps-rl { fill: var(--dim); font-size: 15px; }
.ps-rl-2 { font-size: 14px; }
.ps-box { fill: var(--panel); stroke: var(--fg-2); stroke-width: 1.2; }
.ps-num { fill: var(--fg); font-size: 17px; text-anchor: middle; }
.ps-top .ps-box { stroke: var(--dim); }
.ps-pass .ps-box { stroke-dasharray: 3 3; stroke: var(--dim); }
.ps-pass .ps-num { fill: var(--fg-2); }
.ps-link { fill: none; stroke: var(--dim); stroke-width: 1.2; }
.ps-link.ps-pass { stroke-dasharray: 3 3; }
/* the round just added, in the accent */
.ps-new .ps-box { stroke: var(--accent); stroke-width: 1.6; }
.ps-new .ps-num { fill: var(--accent); }
.ps-new .ps-link { stroke: var(--accent); }
.ps-new .ps-pass .ps-box { stroke: var(--accent); stroke-width: 1.2; }
.ps-new .ps-last .ps-box { stroke-width: 2.2; }
.ps-new .ps-last .ps-num { font-weight: 700; }
.ps-new { animation: ps-in 0.45s var(--ease) both; }
@keyframes ps-in { from { opacity: 0; } to { opacity: 1; } }

.ps-readout {
  display: flex;
  flex-direction: column;
  gap: 0.15rem;
  font-size: 1rem;
  line-height: 1.3;
  white-space: nowrap;
}
.ps-num-a { color: var(--accent); }
.ps-dim { color: var(--dim); }

@media (prefers-reduced-motion: reduce) {
  .ps-new { animation: none; }
  .ps-btn { transition: none; }
}
</style>
