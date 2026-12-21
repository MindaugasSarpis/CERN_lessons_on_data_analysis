<!--
  DemoSlider — one slider of a demo: its label, the value as fmt.js prints it,
  the track.

    <DemoSlider v-model="state.mu" label="*μ*" :min="7" :max="9.5" :step="0.005"
                :format="{ digits: 3 }" unit="°C" />
    <DemoSlider v-model="state.eta" label="step size *η*" :min="0.01" :max="0.3" :step="0.01"
                :format="{ digits: 2 }" :warn-from="0.25" :stops="[0.1, 0.2, 0.25, 0.3]" />

  Props: label (the kit's symbol markup), min, max, step, format (fmt options),
  unit, text (the value's text, when fmt cannot write it), warnFrom (from this
  value on, the value and the track's right part turn --warn), stops (values
  printed under the track; a press goes there).
  The value is always a whole number of steps from min. After a drag with the
  pointer the slider lets go of the keyboard, so the arrows turn the slides.
-->
<script setup>
import { computed } from 'vue'
import { fmt } from './fmt.js'
import DemoSym from './DemoSym.vue'
import './demo.css'

const props = defineProps({
  modelValue: { type: Number, required: true },
  label: { type: String, default: '' },
  min: { type: Number, required: true },
  max: { type: Number, required: true },
  step: { type: Number, default: 1 },
  format: { type: Object, default: () => ({}) },
  unit: { type: String, default: '' },
  text: { type: String, default: '' },
  warnFrom: { type: Number, default: null },
  stops: { type: Array, default: () => [] },
  stopFormat: { type: Object, default: null },
  disabled: { type: Boolean, default: false },
})
const emit = defineEmits(['update:modelValue'])

const snap = (v) => {
  const n = Math.round((Math.min(props.max, Math.max(props.min, v)) - props.min) / props.step)
  return Number((props.min + n * props.step).toPrecision(12))
}
const shown = computed(() => props.text || fmt(props.modelValue, { ...props.format, unit: props.unit }))
const warn = computed(() => props.warnFrom != null && props.modelValue > props.warnFrom + 1e-12)
const frac = (v) => (v - props.min) / (props.max - props.min)
const plain = computed(() => props.label.replace(/[*_^~{}[\]|]/g, ''))

function onInput(e) { emit('update:modelValue', snap(Number(e.target.value))) }
function pick(v) { if (!props.disabled) emit('update:modelValue', snap(v)) }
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
</script>

<template>
  <div class="demo-slider" :class="{ 'demo-slider-warn': warn }" :style="warnFrom != null ? { '--cut': frac(warnFrom) } : null">
    <div class="demo-slider-head">
      <span class="demo-label"><DemoSym :text="label" /></span>
      <span class="demo-value">{{ shown }}</span>
    </div>
    <input
      class="demo-range"
      :class="{ 'demo-range-cut': warnFrom != null }"
      type="range"
      :min="min"
      :max="max"
      :step="step"
      :value="modelValue"
      :disabled="disabled"
      :aria-label="plain"
      :aria-valuetext="shown"
      @input="onInput"
      @pointerdown.stop="releaseOnPointerUp"
      @keydown.esc="$event.target.blur()"
    >
    <div v-if="stops.length" class="demo-stops" aria-hidden="true">
      <span
        v-for="v in stops"
        :key="v"
        class="demo-stop"
        :class="{ on: Math.abs(v - modelValue) < step / 2 }"
        :style="{ left: `calc(11px + (100% - 22px) * ${frac(v)})` }"
        @pointerdown.stop.prevent="pick(v)"
      >{{ fmt(v, stopFormat || format) }}</span>
    </div>
  </div>
</template>
