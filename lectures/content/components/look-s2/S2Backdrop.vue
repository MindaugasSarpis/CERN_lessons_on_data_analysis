<!--
  S2Backdrop: a lecture's own data behind its cover or a section slide (look
  proposal, r27-s2). Vector, no GPU.

    <S2Backdrop kind="log" />        the first twelve lines of the NASA log, drifting up slowly
    <S2Backdrop kind="mass" />       the K⁻π⁺ masses of the LHCb file, 45 bins with their ± √n
    <S2Backdrop kind="penguins" />   the 342 measured birds: bill depth against bill length, by species

  Every mark is a value of the lecture's data file (data2027/p3_grep.json,
  p11_peak.json, p8_penguins.json); nothing is drawn for atmosphere. Under
  prefers-reduced-motion nothing moves.
-->
<script setup>
import { computed } from 'vue'
import { useData } from '../demo/useData.js'

const props = defineProps({ kind: { type: String, required: true } })
const SRC = { log: 'p3_grep', mass: 'p11_peak', penguins: 'p8_penguins' }
const data = useData(() => SRC[props.kind])

const W = 980, H = 552
const logLines = computed(() => (props.kind === 'log' && data.value?.lines ? data.value.lines.map((l) => l.text) : []))

const mass = computed(() => {
  if (props.kind !== 'mass' || !data.value?.bins) return null
  const { centres, counts } = data.value.bins
  const x0 = 56, x1 = 924, y0 = 470, y1 = 318
  const lo = centres[0] - 1, hi = centres[centres.length - 1] + 1
  const max = Math.max(...counts) * 1.08
  const X = (m) => x0 + ((m - lo) / (hi - lo)) * (x1 - x0)
  const Y = (n) => y0 - (n / max) * (y0 - y1)
  return centres.map((c, i) => ({ x: X(c), y: Y(counts[i]), e0: Y(counts[i] - Math.sqrt(counts[i])), e1: Y(counts[i] + Math.sqrt(counts[i])) }))
})

const birds = computed(() => {
  if (props.kind !== 'penguins' || !data.value?.scatter) return []
  const pts = data.value.scatter.length_depth_species
  const x0 = 660, x1 = 950, y0 = 480, y1 = 80
  const C = { Adelie: 'var(--c1)', Chinstrap: 'var(--c2)', Gentoo: 'var(--c4)' }
  return pts.map(([l, d, s]) => ({ x: x0 + ((l - 31) / (60.5 - 31)) * (x1 - x0), y: y0 - ((d - 12.6) / (22 - 12.6)) * (y0 - y1), c: C[s] }))
})
</script>

<template>
  <div class="s2-backdrop" :class="`s2-backdrop-${kind}`" aria-hidden="true">
    <div v-if="kind === 'log'" class="s2-log">
      <div class="s2-log-roll s2-anim">
        <div v-for="k in 3" :key="k"><p v-for="(l, i) in logLines" :key="i">{{ l }}</p></div>
      </div>
    </div>
    <svg v-else :viewBox="`0 0 ${W} ${H}`">
      <g v-if="mass" class="s2-mass">
        <path v-for="(p, i) in mass" :key="i" :d="`M${p.x.toFixed(1)} ${p.e0.toFixed(1)}V${p.e1.toFixed(1)}`" />
        <circle v-for="(p, i) in mass" :key="`c${i}`" :cx="p.x" :cy="p.y" r="2.8" />
      </g>
      <g v-if="birds.length" class="s2-birds">
        <circle v-for="(b, i) in birds" :key="i" :cx="b.x" :cy="b.y" r="3.4" :fill="b.c" />
      </g>
    </svg>
  </div>
</template>

<style scoped>
.s2-backdrop { position: absolute; inset: 0; z-index: 0; overflow: hidden; pointer-events: none; }
.s2-backdrop svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.s2-log {
  position: absolute;
  left: 0;
  right: 0;
  top: 52%;
  bottom: 4.2rem;
  overflow: hidden;
  font-family: var(--font-mono);
  font-size: 0.9375rem;
  line-height: 2;
  color: var(--fg-2);
  opacity: 0.55;
  -webkit-mask-image: linear-gradient(180deg, transparent 0, #000 30%, #000 70%, transparent 100%);
  mask-image: linear-gradient(180deg, transparent 0, #000 30%, #000 70%, transparent 100%);
}
.s2-log p { margin: 0 !important; white-space: pre !important; padding-left: 3.5rem; overflow: hidden; }
.s2-log-roll { animation: s2-roll 90s linear infinite; }
@keyframes s2-roll { from { transform: translateY(0); } to { transform: translateY(-33.333%); } }
.s2-mass path { stroke: var(--fg-2); stroke-width: 1.2; opacity: 0.55; }
.s2-mass circle { fill: var(--fg); opacity: 0.9; }
.s2-birds circle { opacity: 0.5; }
@media (prefers-reduced-motion: reduce) { .s2-log-roll { animation: none; } }
</style>
