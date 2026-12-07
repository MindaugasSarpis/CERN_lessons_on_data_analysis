<!--
  Chi2Valley — χ²(a, b) of a straight line through the ten yearly means of the
  weather log, as a surface over the slope a and the intercept b that turns in
  3D: one lowest point, the best line (−0.056 °C a year, 7.41 °C, χ² = 8.56),
  and every step away from it uphill (a + 0.02: 8.80; b + 0.2: 9.38).

    <Chi2Valley class="fig-fill mt-sm" />    on a `class: fill` slide

  A deck's own scene for <Explain3D> (slidev-addon-explain3d): the same
  drawing, turning, drag, named views and presenter ↔ audience sync as the
  explainer line-fit-valley of For the Curious, without its path of gradient
  descent, with χ² = S / σ² (σ = 0.70 °C) as the height and the slope in °C a
  year, the unit of the main path up to the closed form.

  Data: the yearly means of public/data/yearly_means.json (six decimals),
  x = year − 2016. The grid is computed here: 97 × 97 values.
-->
<script setup>
import { computed } from 'vue'

const props = defineProps({
  syncId: { type: String, default: 'chi2-valley' },
})

const MEANS = [7.604542, 6.50782, 7.974509, 7.269653, 6.831409, 7.247797, 6.599669, 8.310183, 7.272871, 5.982078]
const SIGMA = 0.7
const X = MEANS.map((_, i) => i)
const GRID = { nx: 97, ny: 97, x: [-0.12, 0.05], y: [6.85, 7.75] }

const chi2 = (a, b) => {
  let s = 0
  for (let i = 0; i < X.length; i++) s += (a * X[i] + b - MEANS[i]) ** 2
  return s / SIGMA ** 2
}
const round = (v, d) => Number(v.toFixed(d))

// The best line, from the five sums.
const best = (() => {
  const n = X.length
  let sx = 0, sy = 0, sxx = 0, sxy = 0
  for (let i = 0; i < n; i++) { sx += X[i]; sy += MEANS[i]; sxx += X[i] ** 2; sxy += X[i] * MEANS[i] }
  const d = n * sxx - sx * sx
  return { a: (n * sxy - sx * sy) / d, b: (sxx * sy - sx * sxy) / d }
})()

const data = computed(() => {
  const z = []
  for (let j = 0; j < GRID.ny; j++) {
    const b = GRID.y[0] + ((GRID.y[1] - GRID.y[0]) * j) / (GRID.ny - 1)
    for (let i = 0; i < GRID.nx; i++) {
      const a = GRID.x[0] + ((GRID.x[1] - GRID.x[0]) * i) / (GRID.nx - 1)
      z.push(round(chi2(a, b), 4))
    }
  }
  return { chi2: z }
})

const spec = computed(() => ({
  explain3d: 1,
  name: 'chi2-valley',
  label: 'χ² of a straight line through the ten yearly means, as a surface over the slope and the intercept: one lowest point, the best line, χ² = 8.56; a step of 0.02 °C a year in the slope raises it to 8.80, a step of 0.2 °C in the intercept to 9.38; drag to turn',
  axes: [
    { label: 'slope a (°C a year)', lo: GRID.x[0], hi: GRID.x[1], len: 1.7, ticks: [-0.1, -0.05, 0, 0.05], decimals: 2 },
    { label: 'intercept b (°C)', lo: GRID.y[0], hi: GRID.y[1], len: 1.25, ticks: [7, 7.25, 7.5, 7.75], decimals: 2 },
    { label: 'χ²', lo: 8.2, hi: 11, len: 0.9, ticks: [9, 10, 11], decimals: 0 },
  ],
  view: { azim: 65, elev: 22, dist: 5, turn: 60 },
  views: [
    { id: 'along', label: 'along the valley', azim: 147.5, elev: 10 },
    { id: 'across', label: 'across it', azim: 57.5, elev: 10 },
    { id: 'above', label: 'from above', azim: -90, elev: 90 },
  ],
  key: { label: 'χ²', ticks: [8.6, 9.5, 10.5], decimals: 1 },
  layers: [
    { type: 'surface', grid: { nx: GRID.nx, ny: GRID.ny }, z: 'data:chi2', palette: 'viridis', range: [8.56, 11] },
    { type: 'marker', at: [round(best.a, 4), round(best.b, 4), round(chi2(best.a, best.b), 4)], label: 'best line: 8.56', color: 'c2', lift: 0.1, dx: 10, dy: 14 },
    { type: 'marker', at: [round(best.a + 0.02, 4), round(best.b, 4), round(chi2(best.a + 0.02, best.b), 4)], label: 'a + 0.02: 8.80', color: 'c1', lift: 0.1 },
    { type: 'marker', at: [round(best.a, 4), round(best.b + 0.2, 4), round(chi2(best.a, best.b + 0.2), 4)], label: 'b + 0.2: 9.38', color: 'c1', lift: 0.1 },
  ],
}))
</script>

<template>
  <Explain3D :spec="spec" :data="data" :sync-id="props.syncId" />
</template>
