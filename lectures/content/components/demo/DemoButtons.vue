<!--
  DemoButtons — a row of buttons of a demo.

    <DemoButtons label="steps" :buttons="[{ id: 0, label: '0' }, { id: 1, label: '1' }]"
                 :active="state.steps" @press="setSteps" />
    <DemoButtons :buttons="[{ id: 'best', label: 'best' }]" reset @press="go" @reset="state.$reset()" />

  Props: label (before the row), buttons ({ id, label, title, disabled }; a
  label takes the kit's symbol markup), active (the id, or the ids, drawn as
  chosen), reset (adds the button "reset", always the last one of the row; put
  it on the last row of a demo). Events: press(id), reset().
  A press with the pointer does not keep the keyboard: the arrows turn the
  slides, as after a click elsewhere on a slide.
-->
<script setup>
import DemoSym from './DemoSym.vue'
import './demo.css'

const props = defineProps({
  label: { type: String, default: '' },
  buttons: { type: Array, default: () => [] },
  active: { type: [String, Number, Boolean, Array], default: null },
  reset: { type: Boolean, default: false },
})
const emit = defineEmits(['press', 'reset'])

const isOn = (id) => (Array.isArray(props.active) ? props.active.includes(id) : props.active !== null && props.active === id)
function press(b, e) {
  if (e?.detail) e.currentTarget.blur()
  emit('press', b.id)
}
function onReset(e) {
  if (e?.detail) e.currentTarget.blur()
  emit('reset')
}
</script>

<template>
  <div class="demo-buttons" role="group" :aria-label="label.replace(/[*_^~{}[\]|]/g, '') || 'buttons'">
    <span v-if="label" class="demo-label"><DemoSym :text="label" /></span>
    <button
      v-for="b in buttons"
      :key="b.id"
      type="button"
      class="demo-btn"
      :class="{ on: isOn(b.id) }"
      :disabled="b.disabled"
      :title="b.title"
      :data-demo-button="b.id"
      @mousedown.prevent
      @pointerdown.stop
      @click="press(b, $event)"
    ><DemoSym :text="String(b.label ?? b.id)" /></button>
    <button
      v-if="reset"
      type="button"
      class="demo-btn demo-btn-reset"
      data-demo-button="reset"
      @mousedown.prevent
      @pointerdown.stop
      @click="onReset"
    >reset</button>
  </div>
</template>
