<!--
  S2Valley3D: χ² of the fit of the D⁰ peak as a surface over the peak's
  centre μ and width σ (look proposal, r27-s2), drawn by the toolkit's
  explain3d engine: SVG, no GPU. The start (1855, 12), the first step and the
  lowest point are marked; "from above" gives the map of the static figure.

  χ² is computed here from data2027/p11_peak.json exactly as
  figures/src/p11_figures.py (_valley) does: 45 bins of 2 MeV/c², the height
  of the peak, a and b held at their fitted values, each bin's ± = √n. The
  marked numbers are those of data2027/p11.json (valley.*): 11 589 at the
  start, 8219 after one step, 53.4 at the lowest point.
-->
<script setup>
import { computed } from 'vue'
import { useData } from '../demo/useData.js'

const peak = useData('p11_peak')
const nums = useData('p11')
const scene = computed(() => {
  const p = peak.value, v = nums.value
  if (!p?.best || !v?.['valley.chi2_start']) return null
  const { centres, counts, width } = p.bins
  const b = p.best
  const top = (b.N_sig * width) / (b.sigma * Math.sqrt(2 * Math.PI))
  const chi2 = (mu, s) => centres.reduce((t, x, i) => {
    const m = b.a * (x - p.ref) + b.b + top * Math.exp(-0.5 * ((x - mu) / s) ** 2)
    return t + (counts[i] - m) ** 2 / counts[i]
  }, 0)
  const nx = 43, ny = 37, X = [1850, 1878], Y = [4, 13]
  const z = Array.from({ length: ny }, (_, j) => Array.from({ length: nx }, (_, i) =>
    chi2(X[0] + ((X[1] - X[0]) * i) / (nx - 1), Y[0] + ((Y[1] - Y[0]) * j) / (ny - 1)) / 1000))
  const val = (k) => v[k].value
  const start = [1855, 12, val('valley.chi2_start') / 1000]
  const step1 = [val('valley.step1_mu'), val('valley.step1_sigma'), val('valley.chi2_step1') / 1000]
  const best = [b.mu, b.sigma, val('valley.best_chi2') / 1000]
  const spec = {
    explain3d: 1,
    name: 'd0-chi2-valley',
    label: 'χ² of the D⁰ fit over the centre μ and the width σ of the peak, with the start, the first step downhill and the lowest point.',
    axes: [
      { label: 'centre μ (MeV/c²)', lo: X[0], hi: X[1], len: 1.9, ticks: [1855, 1865, 1875], decimals: 0 },
      { label: 'width σ (MeV/c²)', lo: Y[0], hi: Y[1], len: 1.5, ticks: [6, 9, 12], decimals: 0 },
      { label: 'χ² (thousands)', lo: 0, hi: 22, len: 1.15, ticks: [0, 10, 20], decimals: 0 },
    ],
    view: { azim: -122, elev: 28, dist: 4.4, turn: 0, elevRange: [5, 90] },
    views: [{ id: 'above', label: 'from above', azim: -90, elev: 90 }],
    key: { label: 'χ² (thousands)', ticks: [0, 10, 20], decimals: 0 },
    layers: [
      { type: 'surface', grid: { nx, ny, x: X, y: Y }, z: 'data:z', palette: 'viridis', range: [0, 22], shade: 0.35 },
      { type: 'line', x: [start[0], step1[0]], y: [start[1], step1[1]], z: [start[2], step1[2]], color: 'fg', width: 2.2, lift: 0.06 },
      { type: 'marker', at: start, label: 'start: 11 589', color: 'fg', radius: 5, dx: 10, dy: -10 },
      { type: 'marker', at: step1, label: 'one step: 8219', color: 'c3', radius: 5, dx: 10, dy: 16 },
      { type: 'marker', at: best, label: 'lowest: 53.4', color: 'c2', radius: 5, dx: 10, dy: -8 },
    ],
  }
  return { spec, pack: { z: z.flat() } }
})
</script>

<template>
  <div class="s2-x3d">
    <Explain3D v-if="scene" :spec="scene.spec" :data="scene.pack" sync-id="s2-valley" />
  </div>
</template>

<style scoped>
.s2-x3d { flex: 1; min-height: 0; display: flex; }
.s2-x3d > * { flex: 1; min-height: 0; }
</style>
