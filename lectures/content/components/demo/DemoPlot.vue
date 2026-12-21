<!--
  DemoPlot — one plot of a demo: a box that takes the room it is given and an
  SVG of exactly that size, in the figures' type (class "ixf").

    const box = usePlotBox()                         (useAxis.js)
    <DemoPlot :box="box" label="what the plot shows" interactive
              @press="onPress" @drag="onDrag" @release="onRelease">
      …SVG marks…  <DemoAxes :axis="ax" />
    </DemoPlot>

  It writes its size in px into `box` (w, h), so one SVG unit is one px of the
  slide canvas, as figure-look.css assumes. With `interactive`, a press or a
  drag gives the pointer's place in the SVG: press({ x, y }, event),
  drag({ x, y }, event), release(); the press does not reach Slidev (no swipe,
  no next slide). `id` is unique per plot, for clip paths: the slot gets it.
-->
<script setup>
import { onBeforeUnmount, onMounted, ref } from 'vue'
import '../figure-look/figure-look.css'
import './demo.css'

const props = defineProps({
  box: { type: Object, required: true },
  label: { type: String, default: '' },
  interactive: { type: Boolean, default: false },
  plain: { type: Boolean, default: false },       // no border and backing (a 3D scene)
})
const emit = defineEmits(['press', 'drag', 'release'])

const el = ref(null)
const svg = ref(null)
const uid = `dp${Math.random().toString(36).slice(2, 8)}`
let ro = null
onMounted(() => {
  ro = new ResizeObserver(([e]) => {
    props.box.w = Math.round(e.contentRect.width)
    props.box.h = Math.round(e.contentRect.height)
  })
  ro.observe(el.value)
})
onBeforeUnmount(() => ro?.disconnect())

let held = null
function at(e) {
  const m = svg.value?.getScreenCTM()
  if (!m) return null
  const p = new DOMPoint(e.clientX, e.clientY).matrixTransform(m.inverse())
  return { x: p.x, y: p.y }
}
function down(e) {
  if (!props.interactive || (e.pointerType === 'mouse' && e.button !== 0)) return
  e.stopPropagation()
  const p = at(e)
  if (!p) return
  held = e.pointerId
  e.currentTarget.setPointerCapture?.(e.pointerId)
  e.preventDefault()
  emit('press', p, e)
}
function move(e) {
  if (held == null || e.pointerId !== held) return
  const p = at(e)
  if (p) emit('drag', p, e)
}
function up(e) {
  if (held == null || e.pointerId !== held) return
  held = null
  emit('release', e)
}
</script>

<template>
  <figure ref="el" class="demo-plot" :class="{ 'demo-plot-plain': plain }">
    <svg
      v-if="box.w > 0 && box.h > 0"
      ref="svg"
      class="demo-svg ixf"
      :class="{ 'demo-svg-live': interactive }"
      :width="box.w"
      :height="box.h"
      :viewBox="`0 0 ${box.w} ${box.h}`"
      role="img"
      :aria-label="label"
      @pointerdown="down"
      @pointermove="move"
      @pointerup="up"
      @pointercancel="up"
    >
      <slot :id="uid" :w="box.w" :h="box.h" />
    </svg>
  </figure>
</template>
