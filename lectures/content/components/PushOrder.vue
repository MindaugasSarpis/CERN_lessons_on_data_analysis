<!--
  PushOrder — two people have committed on the same commit and nobody has
  pushed: choose who pushes first and read whose push is refused. Three boxes
  as in the week's static figures: the two laptops below, GitHub above, each
  with its commits as dots. A playback of recorded states: the data script
  played both orders with `git push` in copies of the three repositories;
  nothing is computed here, and there is no pull and no merge.

    <PushOrder src="p5_push_order" class="fig-fill mt-sm" />

  Props
    src     the data file: { base, repos: [{ key, owner, commits: [{ id,
            author, time }] }], orders: [{ id, first, pushes: [{ who, from,
            commit, accepted, output: [lines] }], github: [commits] }] }
    syncId  a suffix for a second copy on one slide

  Each choice plays both pushes in that order: the first is accepted (a solid
  arrow in its author's colour, and GitHub gains the commit), the second is
  refused (a dashed arrow with a cross in --warn). Under the boxes Git's line
  for each push, as printed. A commit takes the colour of its author: --c1
  the owner of the repository, --c2 the second person.

  Numbers checked (data2027/p5_push_order.json; the data script stops unless
  "Tomas first" gives the story's own two outputs)
    opening: Smiltė 2bf681e, 2e9914a (11:45); GitHub 2bf681e; Tomas 2bf681e, 983a52e (11:40)
    Tomas first: "   2bf681e..983a52e  main -> main"; Smiltė:
      " ! [rejected]        main -> main (fetch first)"; GitHub has 2bf681e, 983a52e
    Smiltė first: "   2bf681e..2e9914a  main -> main"; Tomas: the same refused
      line; GitHub has 2bf681e, 2e9914a
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { arrowHead } from 'slidev-addon-course/demo/gitDiagram.js'
import 'slidev-addon-course/demo/git-diagram.css'

const props = defineProps({
  src: { type: String, required: true },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => Array.isArray(data.value?.orders))
const state = useDemoSync(`PushOrder${props.syncId}`, { order: null })
const order = computed(() => data.value?.orders.find((o) => o.id === state.order) ?? null)
const buttons = computed(() => (data.value?.orders ?? []).map((o) => ({ id: o.id, label: o.first })))
const laptops = computed(() => (data.value?.repos ?? []).filter((r) => r.owner))
const remote = computed(() => (data.value?.repos ?? []).find((r) => !r.owner))
const owner = computed(() => laptops.value[0]?.owner)                 // whose repository it is: --c1
const second = (author) => author !== owner.value

// ---- the picture: GitHub above, the two laptops below ----
const box = usePlotBox()
const BOX_H = 96
const pic = computed(() => {
  const { w, h } = box
  if (!ready.value || !w || !h) return null
  const lw = w * 0.44
  const places = laptops.value.map((r, i) => {
    const x = i ? w - 1 - lw : 1
    return { ...r, x, y: h - 1 - BOX_H, w: lw, title: `${r.owner}’s laptop`, xs: [x + lw * 0.3, x + lw * 0.7] }
  })
  const gx = w * 0.08
  const hub = {
    ...remote.value,
    commits: order.value ? order.value.github : remote.value.commits,
    x: gx, y: 1, w: w - 2 * gx, title: 'GitHub', remote: true, xs: [w / 2 - 55, w / 2 + 55],
  }
  const newest = order.value?.pushes.find((p) => p.accepted)?.commit
  const boxes = [hub, ...places].map((b) => {
    const y = b.y + 58
    return { ...b, lane: b.commits.length > 1 ? { x1: b.xs[0], x2: b.xs[b.commits.length - 1], y } : null,
      dots: b.commits.map((c, j) => ({ ...c, x: b.xs[j], y, c2: second(c.author), solid: j > 0 && (!b.remote || c.id === newest), tag: j > 0 })) }
  })
  const arrows = (order.value?.pushes ?? []).map((p, n) => {
    const from = places.find((b) => b.key === p.from)
    const x = from.xs[1]
    const y1 = from.y - 5
    const y2 = hub.y + BOX_H + 7
    const side = from.x < w / 2 ? 1 : -1                       // the words toward the middle
    const tone = p.accepted ? (second(p.who) ? 'c2' : 'c1') : 'warn'
    return { x, y1, y2, mid: (y1 + y2) / 2, side, tone, ok: p.accepted, head: arrowHead(x, y1, x, y2),
      words: `${n ? 'second' : 'first'}: ${p.accepted ? 'accepted' : 'refused'}` }
  })
  return { boxes, arrows }
})

// ---- under the boxes: Git's line for each push ----
const printed = computed(() => (order.value?.pushes ?? []).map((p) => ({
  label: `${p.who}: git push`,
  text: p.output.find((l) => (p.accepted ? /\.\./.test(l) : l.includes('[rejected]'))) ?? '',
  warn: !p.accepted,
})))

const rows = computed(() => {
  const ok = order.value?.pushes.find((p) => p.accepted)
  const no = order.value?.pushes.find((p) => !p.accepted)
  const hub = order.value ? order.value.github : remote.value?.commits ?? []
  return [
    { label: 'accepted', value: ok ? `${ok.who}, ${ok.commit}` : '–' },
    { label: 'refused', value: no ? no.who : '–', tone: no ? 'warn' : '' },
    { label: 'GitHub has', value: hub.map((c) => c.id).join(', ') },
  ]
})
</script>

<template>
  <DemoFrame class="po" :ready="ready" instruction="Choose who pushes first. Read whose push is refused.">
    <template #plot>
      <div class="gd-stack">
        <DemoPlot :box="box" plain label="GitHub and the two laptops, each with its commits">
          <g v-if="pic" class="gd">
            <template v-for="b in pic.boxes" :key="b.key">
              <rect class="gd-box" :class="{ 'gd-box-remote': b.remote }" :x="b.x" :y="b.y" :width="b.w" :height="BOX_H" rx="6" />
              <text class="gd-title" :class="{ 'gd-tc4': b.remote }" :x="b.x + 13" :y="b.y + 23">{{ b.title }}</text>
              <line class="gd-lane gd-lane-dashed" :x1="b.xs[0] - 40" :y1="b.y + 58" :x2="b.xs[0] - 18" :y2="b.y + 58" />
              <line class="gd-lane" :x1="b.xs[0] - 18" :y1="b.y + 58" :x2="b.lane ? b.lane.x2 : b.xs[0]" :y2="b.y + 58" />
              <template v-for="d in b.dots" :key="d.id">
                <circle class="gd-dot" :class="{ 'gd-dot-c2': d.c2, 'gd-dot-solid': d.solid }" :cx="d.x" :cy="d.y" r="6.5" />
                <text class="gd-code" :class="d.tag ? ['gd-strong', d.c2 ? 'gd-tc2' : 'gd-tc1'] : 'gd-t2'" :x="d.x" :y="d.y + 27" text-anchor="middle">{{ d.id }}</text>
                <text v-if="d.tag" :x="d.x" :y="d.y - 15" text-anchor="middle">{{ d.author }}, {{ d.time }}</text>
              </template>
            </template>
            <template v-for="(a, i) in pic.arrows" :key="`a${i}`">
              <line :class="`gd-arrow gd-arrow-${a.tone}`" :x1="a.x" :y1="a.y1" :x2="a.x" :y2="a.y2" />
              <path :class="`gd-arrow gd-arrow-${a.tone} gd-arrow-head`" :d="a.head" />
              <path v-if="!a.ok" class="gd-cross" :d="`M${a.x - 6} ${a.mid - 6}l12 12m0 -12l-12 12`" />
              <text :class="`gd-code gd-strong gd-t${a.tone}`" :x="a.x + 14 * a.side" :y="a.mid - 3" :text-anchor="a.side > 0 ? 'start' : 'end'">git push</text>
              <text :class="`gd-strong gd-t${a.tone}`" :x="a.x + 14 * a.side" :y="a.mid + 15" :text-anchor="a.side > 0 ? 'start' : 'end'">{{ a.words }}</text>
            </template>
          </g>
        </DemoPlot>
        <div class="gd-strip po-printed" :class="{ 'po-hidden': !printed.length }" :style="{ '--gd-rows': 2 }">
          <div v-for="(r, i) in printed" :key="i" class="gd-row">
            <span class="gd-row-label">{{ r.label }}</span><span class="gd-row-text data-verbatim" :class="{ 'gd-warn': r.warn }">{{ r.text }}</span>
          </div>
        </div>
      </div>
    </template>
    <template #controls>
      <DemoButtons label="first push" :buttons="buttons" :active="state.order" reset @press="(id) => (state.order = id)" @reset="state.$reset()" />
    </template>
    <template #readout>
      <DemoReadout :rows="rows" />
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: every class starts with po- (the shared parts are git-diagram.css). */
.po-printed { --gd-gutter: 6.8rem; }
.po-hidden { visibility: hidden; }
</style>
