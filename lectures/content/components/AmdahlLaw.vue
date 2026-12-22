<!--
  AmdahlLaw — the name both editions use. With `f` or a `measured-src` (the 2027
  edition: the share that splits is f, the measured times come by name from
  lectures/content/data2027/<measured-src>.json) it is the demo built on the
  kit, edition2027/AmdahlLaw2027.vue; with neither (the 2026 decks pass `p`) it is the 2026 component as it
  was, edition2026/AmdahlLaw2026.vue, with its own constants, for the 2026 decks.
  Props, numbers and controls: the header of each file. When the 2026 decks
  are archived, this file and edition2026/ go and the 2027 file takes the name.
-->
<script setup>
import { computed, useAttrs } from 'vue'
import Demo2026 from './edition2026/AmdahlLaw2026.vue'
import Demo2027 from './edition2027/AmdahlLaw2027.vue'

defineOptions({ inheritAttrs: false })
const attrs = useAttrs()
const named = (k) => typeof attrs[k] === 'string' && attrs[k] !== ''
const is2027 = computed(() => named('measured-src') || named('measuredSrc') || named('src') || attrs.f != null)
</script>

<template>
  <Demo2027 v-if="is2027" v-bind="attrs" />
  <Demo2026 v-else v-bind="attrs" />
</template>
