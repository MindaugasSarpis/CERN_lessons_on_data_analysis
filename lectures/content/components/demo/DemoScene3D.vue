<!--
  DemoScene3D — a surface that turns in 3D inside a demo, drawn as SVG by the
  engine of slidev-addon-explain3d (prepareScene, drawFrame, createMotion,
  createPainter): the same axes, surface and views as the 3D explainers.

    <DemoScene3D ref="scene" v-model:view="state.view" :spec="spec" :data="{ S: heights }"
                 :overlay="pathSpec" label="what the scene shows" @tap="onTap" />
    scene.toView('above')   scene.toggleSpin()   scene.ui  → { spinning, view, canTurn }
    scene.placer()  → (x, y, z) => { x, y, d }   where a point of the data is drawn now

  Props: spec (an explain3d scene: axes, view, views, key, layers; a new
  object rebuilds the scene), data (the arrays its layers name), overlay (a
  second scene on the same axes, drawn over the first and rebuilt whenever it
  changes: a path, markers), view (the camera as the engine's snapshot
  { az, el, spin, view, state }, or null for the opening view; v-model it into
  a useDemoSync state and the audience's window follows a drag), label,
  keyAt ("side", the default: the engine's colour key, upright at the right,
  92 px of the width; "foot": the same key as a bar under the picture, 38 px
  of the height, for a scene in a narrow column).
  Event tap({ x, y }): a press let go without a drag, at this place of the
  picture (px). placer() gives, for the view shown at that moment, the place
  in px of a point given in the units of the axes, and its depth d towards
  the eye (larger: nearer); a component that marks a place on a surface
  looks for the grid point drawn nearest the press (TurningSurface).

  The engine sets the name of a floor axis along its edge, beyond the tick
  labels (name.rotate, in degrees; patches/slidev-addon-explain3d@0.1.1.patch,
  until the toolkit's engine does it itself).

  A drag turns and tilts it, a double-click or double-tap goes back to the
  opening view; it turns by itself (the spec's view.turn seconds a turn) only
  while its slide is shown, and not at all in the overview or the next-slide
  preview. A window that cannot keep up (frames over 80 ms apart, even with
  the coarse surface) stops the turning and sends that out as the view, so
  the presenter's and the audience's windows stop together.
  Vector only: every surface patch is an SVG path.
-->
<script setup>
import { computed, nextTick, onBeforeUnmount, onMounted, ref, shallowRef, watch } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'
import { prepareScene, drawFrame, createMotion, createPainter, makeCamera, project, ramp, fmt as keyText } from 'slidev-addon-explain3d'
import './demo.css'

const props = defineProps({
  spec: { type: Object, default: null },
  data: { type: Object, default: () => ({}) },
  overlay: { type: Object, default: null },
  view: { type: Object, default: null },
  label: { type: String, default: '' },
  keyAt: { type: String, default: 'side' },
})
const emit = defineEmits(['update:view', 'tap'])

const TICK_LEN = 6.25
const FOOT = 38                   // px under the picture for the key as a bar
const FOOT_NAME = 62              // px of that bar's row for the key's name
const reduceMotion = typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
const { $renderContext } = useSlideContext()
const isActive = useIsSlideActive()
const live = computed(() => $renderContext?.value === 'slide' || $renderContext?.value === 'presenter')
const thumb = computed(() => $renderContext?.value === 'overview' || $renderContext?.value === 'previewNext')

const failed = ref('')
let scene = null
let footKey = null                // the key drawn as a bar under the picture: the engine then keeps no room at the right
let baseLayers = []
let motion = null
let overlayDirty = true
const ready = ref(false)
function build() {
  if (!props.spec) return
  try {
    scene = prepareScene(props.spec, props.data)
    footKey = null
    if (props.keyAt === 'foot' && scene.key) {
      const L = scene.layers.find((l) => (l.type === 'surface' && !l.flat && !l.split) || l.type === 'bars')
      const [lo, hi] = L.range || [scene.axes[2].lo, scene.axes[2].hi]
      footKey = {
        label: scene.key.label,
        lo,
        hi,
        ticks: scene.key.ticks.filter((t) => t >= lo && t <= hi).map((t) => ({ v: t, text: keyText(t, scene.key.decimals) })),
        stops: ramp(L.palette, 12).map((rgb, k) => ({ off: Math.round((k / 11) * 1000) / 1000, col: `rgb(${rgb.map(Math.round).join(',')})` })),
      }
      scene.key = null
    }
    baseLayers = scene.layers
    const keep = motion ? motion.snapshot() : props.view
    motion = createMotion(scene, { reduceMotion })
    if (keep) motion.apply(keep, performance.now())
    if (thumb.value) motion.spinning = false
    overlayDirty = true
    failed.value = ''
    ready.value = true
  } catch (e) {
    failed.value = String(e?.message || e)
    console.error(`[DemoScene3D] ${failed.value}`)
  }
}
build()

const plotRef = ref(null)
const itemsG = ref(null)
const W = ref(0)
const H = ref(0)
const frame = shallowRef(null)
const tick = ref(0)
let painter = null
let raf = 0
let dragging = null
let slow = false
let tooSlow = false
let lastAt = 0
let gap = 0
let gapN = 0

function draw(coarse) {
  if (!scene || !W.value || !H.value || !itemsG.value || failed.value) return
  try {
    if (overlayDirty) {
      overlayDirty = false
      scene.layers = props.overlay ? [...baseLayers, ...prepareScene(props.overlay, {}).layers] : baseLayers
    }
    painter ||= createPainter(itemsG.value)
    const foot = footKey ? FOOT : 0
    const f = drawFrame(scene, { azim: motion.azim, elev: motion.elev, state: motion.state }, { width: W.value, height: Math.max(1, H.value - foot) }, { live: true, coarse: coarse || thumb.value })
    if (footKey) {
      const x0 = f.plot.x + FOOT_NAME
      const x1 = Math.max(x0 + 40, f.plot.x + f.plot.w - 10)
      const top = H.value - foot + 3
      f.foot = { ...footKey, nameX: f.plot.x, x0, x1, top, ticks: footKey.ticks.map((t) => ({ text: t.text, x: Math.round((x0 + ((t.v - footKey.lo) / (footKey.hi - footKey.lo)) * (x1 - x0)) * 10) / 10 })) }
    }
    painter.paint(f.items)
    frame.value = f
  } catch (e) {
    failed.value = String(e?.message || e)
    console.error(`[DemoScene3D] ${failed.value}`)
  }
}
function loop(now) {
  raf = 0
  if (!motion || failed.value) return
  const shown = isActive.value && live.value && !document.hidden
  const moving = motion.step(now, shown && !dragging) || !!dragging
  draw(moving && slow)
  if (moving) {
    if (lastAt) {
      const g = now - lastAt
      gap = gapN ? 0.8 * gap + 0.2 * g : g
      gapN++
      // too slow even with the coarse surface: stop turning, and say so, so that the other window stops too
      if (gapN > 8 && gap > 34 && !slow) { slow = true; gapN = 0 } else if (gapN > 8 && gap > 80 && slow && !tooSlow && motion.spinning) { tooSlow = true; motion.spinning = false; changed() }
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
watch(() => props.spec, () => { build(); kick() })
watch(() => props.overlay, () => { overlayDirty = true; kick() }, { flush: 'sync' })

// the camera, shared: what this window did goes out, what another did comes in
let sent = ''
// a new "turn" or "reset" measures the frame rate afresh
function rearm() { tooSlow = false; gapN = 0; lastAt = 0 }
function changed() {
  tick.value++
  kick()
  if (!motion) return
  const s = motion.snapshot()
  sent = JSON.stringify(s)
  emit('update:view', s)
}
watch(() => props.view, (v) => {
  if (!motion) return
  if (!v) { if (sent) { sent = ''; rearm(); motion.toView(null, performance.now()); motion.spinning = motion.canTurn && !thumb.value; tick.value++; kick() } return }
  const json = JSON.stringify(v)
  if (json === sent) return
  sent = json
  if (v.spin && !motion.spinning) rearm()
  motion.apply(v, performance.now())
  tick.value++
  kick()
}, { deep: true })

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
  const tap = !dragging.moved && e.type === 'pointerup'
  dragging = null
  kick()
  if (tap) {
    const r = plotRef.value.getBoundingClientRect()
    if (r.width > 0 && r.height > 0) emit('tap', { x: ((e.clientX - r.left) / r.width) * W.value, y: ((e.clientY - r.top) / r.height) * H.value })
  }
}
// Where the view shown draws a point of the data. The engine's scale is read from the box it
// drew: the eight corners of the box, projected by the same camera, fill the same rectangle.
function placer() {
  const f = frame.value
  if (!scene || !f || !f.edges?.length) return null
  const cam = makeCamera(f.azim, f.elev, scene.view.dist)
  let x0 = Infinity, x1 = -Infinity, y1 = -Infinity
  for (const e of f.edges) { x0 = Math.min(x0, e.x1, e.x2); x1 = Math.max(x1, e.x1, e.x2); y1 = Math.max(y1, e.y1, e.y2) }
  let u0 = Infinity, u1 = -Infinity, v0 = Infinity
  for (const sx of [-0.5, 0.5]) for (const sy of [-0.5, 0.5]) for (const sz of [-0.5, 0.5]) {
    const p = project(cam, sx * scene.lens[0], sy * scene.lens[1], sz * scene.lens[2])
    u0 = Math.min(u0, p.x); u1 = Math.max(u1, p.x); v0 = Math.min(v0, p.y)
  }
  const S = (x1 - x0) / (u1 - u0)
  const cx = x0 - S * u0
  const cy = y1 + S * v0
  const [mx, my, mz] = scene.maps
  return (x, y, z) => { const p = project(cam, mx(x), my(y), mz(z)); return { x: cx + S * p.x, y: cy - S * p.y, d: p.d } }
}
function toView(id) { if (!ready.value) return; motion.toView(id, performance.now()); changed() }
function toggleSpin() { if (!ready.value) return; rearm(); motion.toggleSpin(); changed() }
const ui = computed(() => {
  tick.value // eslint-disable-line no-unused-expressions
  if (!motion) return { spinning: false, view: null, canTurn: false }
  return { spinning: motion.spinning, view: motion.view, canTurn: motion.canTurn }
})
defineExpose({ toView, toggleSpin, ui, placer })

const gid = `ds3-key-${Math.random().toString(36).slice(2)}`
const keyTicks = (k) => k.ticks.map((t) => `M${k.x + k.width} ${t.y}h-${TICK_LEN}`).join('')
let ro = null
onMounted(() => {
  ro = new ResizeObserver(([e]) => {
    W.value = Math.round(e.contentRect.width)
    H.value = Math.round(e.contentRect.height)
  })
  if (plotRef.value) ro.observe(plotRef.value)
})
onBeforeUnmount(() => {
  ro?.disconnect()
  if (raf) cancelAnimationFrame(raf)
})
</script>

<template>
  <figure ref="plotRef" class="demo-plot demo-plot-plain ds3" :data-state="failed ? 'failed' : ready ? 'live' : 'loading'">
    <p v-if="failed" class="ds3-msg">{{ failed }}</p>
    <svg
      v-show="!failed"
      class="ds3-svg"
      :viewBox="`0 0 ${Math.max(W, 1)} ${Math.max(H, 1)}`"
      :width="Math.max(W, 1)"
      :height="Math.max(H, 1)"
      role="img"
      :aria-label="label"
      @pointerdown="onDown"
      @pointermove="onMove"
      @pointerup="onUp"
      @pointercancel="onUp"
    >
      <defs v-if="frame?.key">
        <linearGradient :id="gid" x1="0" y1="1" x2="0" y2="0">
          <stop v-for="s in frame.key.stops" :key="s.off" :offset="s.off" :stop-color="s.col" />
        </linearGradient>
      </defs>
      <defs v-else-if="frame?.foot">
        <linearGradient :id="gid" x1="0" y1="0" x2="1" y2="0">
          <stop v-for="s in frame.foot.stops" :key="s.off" :offset="s.off" :stop-color="s.col" />
        </linearGradient>
      </defs>
      <g v-if="frame" class="ds3-edges">
        <line v-for="(e, i) in frame.edges" :key="i" :x1="e.x1" :y1="e.y1" :x2="e.x2" :y2="e.y2" />
      </g>
      <g ref="itemsG" class="ds3-items" />
      <template v-if="frame">
        <g v-for="ax in frame.axes" :key="'a' + ax.k" class="ds3-axis">
          <g v-for="t in ax.ticks" :key="t.text">
            <line :x1="t.x" :y1="t.y" :x2="t.x2" :y2="t.y2" />
            <text :x="t.lx" :y="t.ly" :text-anchor="ax.anchor" dominant-baseline="central">{{ t.text }}</text>
          </g>
          <text class="ds3-name" :x="ax.name.x" :y="ax.name.y" :text-anchor="ax.name.anchor" :transform="ax.name.rotate ? `rotate(${ax.name.rotate} ${ax.name.x} ${ax.name.y})` : undefined" dominant-baseline="central">{{ ax.name.text }}</text>
        </g>
        <text v-for="(l, i) in frame.labels" :key="'l' + i" class="ds3-label" :x="l.x" :y="l.y" :text-anchor="l.anchor" :fill="l.fill" dominant-baseline="central">{{ l.text }}</text>
        <g v-if="frame.key" class="ds3-key">
          <text class="ds3-name" :x="frame.key.x + frame.key.width / 2" :y="frame.key.top - 18" text-anchor="middle">{{ frame.key.label }}</text>
          <rect class="ds3-keybar" :x="frame.key.x" :y="frame.key.top" :width="frame.key.width" :height="frame.key.bottom - frame.key.top" :fill="`url(#${gid})`" />
          <path class="ds3-keyticks" :d="keyTicks(frame.key)" />
          <text v-for="t in frame.key.ticks" :key="t.text" :x="frame.key.x + frame.key.width + TICK_LEN" :y="t.y" dominant-baseline="central">{{ t.text }}</text>
        </g>
        <g v-else-if="frame.foot" class="ds3-key">
          <text class="ds3-name" :x="frame.foot.nameX" :y="frame.foot.top + 5" dominant-baseline="central">{{ frame.foot.label }}</text>
          <rect class="ds3-keybar" :x="frame.foot.x0" :y="frame.foot.top" :width="frame.foot.x1 - frame.foot.x0" height="10" :fill="`url(#${gid})`" />
          <path class="ds3-keyticks" :d="frame.foot.ticks.map((t) => `M${t.x} ${frame.foot.top + 10}v-${TICK_LEN}`).join('')" />
          <text v-for="t in frame.foot.ticks" :key="t.text" :x="t.x" :y="frame.foot.top + 23" text-anchor="middle" dominant-baseline="central">{{ t.text }}</text>
        </g>
      </template>
    </svg>
  </figure>
</template>

<style scoped>
.ds3-svg {
  position: absolute;
  inset: 0;
  display: block;
  cursor: grab;
  touch-action: none;
  -webkit-tap-highlight-color: transparent;
  font-family: var(--x3d-font, var(--font-figure));
  font-weight: 400;
  font-variant-numeric: normal;
  letter-spacing: 0;
  text-rendering: geometricPrecision;
}
.ds3-svg:active { cursor: grabbing; }
.ds3-edges line { stroke: var(--hair-strong); stroke-width: 1; }
.ds3-items { stroke-linecap: round; stroke-linejoin: round; }
.ds3-axis line, .ds3-keyticks { fill: none; stroke: var(--fg); stroke-width: 1; }
.ds3-keybar { stroke: var(--fg); stroke-width: 1; }
.ds3-axis text, .ds3-key text { fill: var(--fg); font-size: var(--x3d-tick-size, var(--fig-tick-label, 13.75px)); }
.ds3-axis .ds3-name, .ds3-key .ds3-name { font-size: var(--x3d-name-size, var(--fig-axis-label, 15.625px)); }
.ds3-label {
  font-size: var(--x3d-tick-size, var(--fig-tick-label, 13.75px));
  font-weight: 700;
  paint-order: stroke;
  stroke: var(--bg);
  stroke-width: 3.5px;
  stroke-linejoin: round;
  pointer-events: none;
}
.ds3-msg { position: absolute; inset: 0; display: grid; place-items: center; margin: 0; color: var(--warn); font-size: 0.875rem; }
</style>
