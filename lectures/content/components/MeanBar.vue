<!--
  MeanBar: a letter with a bar over it, the sign of a mean, in the figures'
  italic.

    <MeanBar />                HTML, in a table head or a sentence of a demo
    <text …><MeanBar svg /></text>    tspans inside an SVG <text>

  The bar is drawn (HTML: a border; SVG: the font's own en dash, lifted over
  the letter), not the combining sign U+0304: the course's fonts have no glyph
  for it, and the browser then takes the whole letter from a system font. On a
  slide or in a note write $\bar{x}$.
-->
<script setup>
defineProps({
  letter: { type: String, default: 'x' },
  svg: { type: Boolean, default: false },
  size: { type: Number, default: 13.75 },       // px of the surrounding SVG text
})
</script>

<template>
  <tspan v-if="svg"><tspan class="ixf-it">{{ letter }}</tspan><tspan :dx="-0.47 * size" :dy="-0.33 * size">–</tspan><tspan :dy="0.33 * size">&#8203;</tspan></tspan>
  <span v-else class="mean-bar"><i class="dm-i">{{ letter }}</i></span>
</template>

<style scoped>
.mean-bar { position: relative; display: inline-block; line-height: 1; }
.mean-bar::after {
  content: '';
  position: absolute;
  left: 12%;
  right: -4%;
  top: 0.16em;
  border-top: 1px solid currentColor;
}
</style>
