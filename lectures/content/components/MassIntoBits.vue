<!-- MassIntoBits — stub; the component is being built (see figures/src/data2027/p2_moment.py). -->
<script setup>
import DemoFrame from './demo/DemoFrame.vue'
defineProps({ src: { type: String, required: true } })
</script>
<template>
  <DemoFrame instruction="Press → for the next digit." />
</template>
