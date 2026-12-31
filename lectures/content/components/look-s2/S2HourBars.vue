<!--
  S2HourBars: the 662 hours of the log as bars across the foot of the slide,
  under the number the slide states (look proposal, r27-s2). The largest hour
  is in the mark colour. Moving the pointer over the bars reads any hour:
  its day and hour, and its count.

  Data: data2027/p3_requests_per_hour.csv (key, start_local, requests), the
  file of figures/src/data2027/p3_03_the_command_line.py.
-->
<script setup>
import { computed, ref } from 'vue'
import csv from '../../data2027/p3_requests_per_hour.csv?raw'

const rows = csv.trim().split('\n').slice(1).map((l) => { const [key, start, n] = l.split(','); return { key, start, n: Number(n) } })
const max = Math.max(...rows.map((r) => r.n))
const top = rows.findIndex((r) => r.n === max)
const W = 980, H = 190, X0 = 56, X1 = 924
const bw = (X1 - X0) / rows.length
const hover = ref(-1)
const read = computed(() => rows[hover.value >= 0 ? hover.value : top])
const MONTH = { Jul: 'July' }
function label(r) {
  const [d, m, rest] = r.key.split('/'); const hh = rest.split(':')[1]
  return `${Number(d)} ${MONTH[m] ?? m}, ${hh}:00`
}
const fmt = (n) => String(n).replace(/\B(?=(\d{3})+$)/g, '\u2009')
function move(e) {
  const box = e.currentTarget.getBoundingClientRect()
  const x = ((e.clientX - box.left) / box.width) * W
  const i = Math.floor((x - X0) / bw)
  hover.value = i >= 0 && i < rows.length ? i : -1
}
</script>

<template>
  <div class="s2-backdrop s2-hours">
    <svg :viewBox="`0 0 ${W} ${H}`" preserveAspectRatio="none" @pointermove="move" @pointerleave="hover = -1">
      <rect v-for="(r, i) in rows" :key="i" :x="X0 + i * bw" :y="H - 24 - (r.n / max) * (H - 34)" :width="Math.max(0.6, bw - 0.35)" :height="(r.n / max) * (H - 34)"
        :class="{ top: i === top, hov: i === hover }" />
      <line :x1="X0" :x2="X1" :y1="H - 23.5" :y2="H - 23.5" />
    </svg>
    <div class="s2-hours-read" :style="{ left: `${((X0 + ((hover >= 0 ? hover : top) + 0.5) * bw) / W) * 100}%` }" :class="{ hov: hover >= 0 && hover !== top }">
      {{ label(read) }}<template v-if="hover >= 0 && hover !== top"> · {{ fmt(read.n) }}</template>
    </div>
    <div class="s2-hours-ends"><span>1 July 1995</span><span>28 July</span></div>
  </div>
</template>

<style scoped>
.s2-hours { position: absolute; left: 0; right: 0; bottom: 0; height: 190px; }
.s2-hours svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.s2-hours rect { fill: #3a4350; }
.s2-hours rect.top { fill: var(--mark); }
.s2-hours rect.hov { fill: var(--fg); }
.s2-hours line { stroke: var(--hair-strong); stroke-width: 1; }
.s2-hours-read {
  position: absolute;
  top: -1.5rem;
  transform: translateX(-50%);
  font-size: 1.125rem;
  color: var(--mark);
  white-space: nowrap;
  font-variant-numeric: tabular-nums;
}
.s2-hours-read.hov { color: var(--fg); }
.s2-hours-ends {
  position: absolute;
  left: 56px;
  right: 56px;
  bottom: 0.1rem;
  display: flex;
  justify-content: space-between;
  font-size: 0.8125rem;
  color: var(--dim);
}
</style>
