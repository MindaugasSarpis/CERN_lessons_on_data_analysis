<!--
  DemoAxes — the frame, the ticks and the labels of a plot, from an axis made
  by useAxis.js. Put it after the marks, so the frame lies on top of them.

    <DemoAxes :axis="ax" />

  The clip path of the plotting area is `url(#<clip>)` when `clip` is given.
-->
<script setup>
import { computed, toValue } from 'vue'
import { TICK } from './useAxis.js'
import DemoSym from './DemoSym.vue'

const props = defineProps({
  axis: { type: Object, required: true },
  clip: { type: String, default: '' },
})
const a = computed(() => toValue(props.axis))
</script>

<template>
  <g v-if="a.ready" class="demo-axes">
    <defs v-if="clip">
      <clipPath :id="clip"><rect :x="a.box.l" :y="a.box.t" :width="a.box.w" :height="a.box.h" /></clipPath>
    </defs>
    <rect class="ixf-frame" :x="a.box.l" :y="a.box.t" :width="a.box.w" :height="a.box.h" />
    <path class="ixf-minor" :d="a.minor" />
    <path class="ixf-ticks" :d="a.major" />
    <text v-for="t in a.xLabels" :key="'x' + t.text" class="ixf-tl" :x="t.p" :y="a.box.b + TICK.pad + 11" text-anchor="middle">{{ t.text }}</text>
    <text v-for="t in a.yLabels" :key="'y' + t.text" class="ixf-tl" :x="a.box.l - TICK.pad" :y="t.p" text-anchor="end" dy="0.33em">{{ t.text }}</text>
    <text v-if="a.xName" class="ixf-label" :x="a.box.l + a.box.w / 2" :y="a.h - 7" text-anchor="middle"><DemoSym svg :text="a.xName" :size="TICK.name" /></text>
    <text v-if="a.yName" class="ixf-label" :transform="`translate(16 ${a.box.t + a.box.h / 2}) rotate(-90)`" text-anchor="middle"><DemoSym svg :text="a.yName" :size="TICK.name" /></text>
  </g>
</template>
