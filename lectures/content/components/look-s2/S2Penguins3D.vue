<!--
  S2Penguins3D: the 342 measured penguins as points in three measurements
  (look proposal, r27-s2), drawn by the toolkit's explain3d engine: SVG, no
  GPU. Bill length and bill depth on the floor, body mass up. Two states:
  "all birds" in one colour and "by species" in three; three views: from
  above (the flat scatter plot of bill depth against bill length), from the
  side, and the opening one. A drag turns it.

  Data: data2027/p8_penguins.json (scatter.length_depth_species and
  body_mass_g, the same 342 rows in file order).
-->
<script setup>
import { computed } from 'vue'
import { useData } from '../demo/useData.js'

const data = useData('p8_penguins')
const ORDER = ['Adelie', 'Chinstrap', 'Gentoo']
const scene = computed(() => {
  const d = data.value
  if (!d?.scatter) return null
  const pts = d.scatter.length_depth_species
  const pack = {
    x: pts.map((p) => p[0]),
    y: pts.map((p) => p[1]),
    z: d.body_mass_g.map((g) => g / 1000),
    g: pts.map((p) => ORDER.indexOf(p[2])),
  }
  const spec = {
    explain3d: 1,
    name: 'penguins-three-measurements',
    label: 'The 342 measured penguins: bill length, bill depth and body mass, in one colour or by species.',
    axes: [
      { label: 'bill length (mm)', lo: 30, hi: 62, len: 1.9, ticks: [35, 45, 55], decimals: 0 },
      { label: 'bill depth (mm)', lo: 12, hi: 22, len: 1.5, ticks: [14, 18, 22], decimals: 0 },
      { label: 'body mass (kg)', lo: 2.5, hi: 6.5, len: 1.25, ticks: [3, 4, 5, 6], decimals: 0 },
    ],
    view: { azim: -58, elev: 22, dist: 4.3, turn: 0, elevRange: [0, 90] },
    views: [
      { id: 'above', label: 'from above', azim: -90, elev: 90 },
      { id: 'side', label: 'mass against length', azim: -90, elev: 0 },
    ],
    states: [{ id: 'all', label: 'all birds' }, { id: 'species', label: 'by species' }],
    layers: [
      { type: 'points', in: ['all'], x: 'data:x', y: 'data:y', z: 'data:z', radius: 3.4, color: 'fg', bands: 5 },
      { type: 'points', in: ['species'], x: 'data:x', y: 'data:y', z: 'data:z', radius: 3.4, group: 'data:g', colors: ['c1', 'c2', 'c4'], bands: 5 },
    ],
  }
  return { spec, pack }
})
</script>

<template>
  <div class="s2-x3d">
    <Explain3D v-if="scene" :spec="scene.spec" :data="scene.pack" sync-id="s2-penguins" />
  </div>
</template>

<style scoped>
.s2-x3d { flex: 1; min-height: 0; display: flex; }
.s2-x3d > * { flex: 1; min-height: 0; }
</style>
