<!--
  BinWidthExplorer — the name both editions use. With a `src` (the 2027 edition: the data
  by name, lectures/content/data2027/<src>.json) it is the demo built on the
  kit, edition2027/BinWidthExplorer2027.vue; without one it is the 2026 component as it
  was, edition2026/BinWidthExplorer2026.vue, with its own data file, for the 2026 decks.
  Props, numbers and controls: the header of each file. When the 2026 decks
  are archived, this file and edition2026/ go and the 2027 file takes the name.
-->
<script setup>
import { computed, useAttrs } from 'vue'
import Demo2026 from './edition2026/BinWidthExplorer2026.vue'
import Demo2027 from './edition2027/BinWidthExplorer2027.vue'

defineOptions({ inheritAttrs: false })
const attrs = useAttrs()
const is2027 = computed(() => typeof attrs.src === 'string' && attrs.src !== '')
</script>

<template>
  <Demo2027 v-if="is2027" v-bind="attrs" />
  <Demo2026 v-else v-bind="attrs" />
</template>
