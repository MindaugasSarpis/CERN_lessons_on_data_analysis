<!--
  CommitId — what a commit keeps, and its id as a checksum of all of it: the
  four rows of one commit (the snapshot, the parent, who and when,
  why) over the 40 digits of its id. Change one row and read the id again.

    <CommitId src="p5_commit_id" class="fig-fill mt-sm" />

  Props
    src     the data file: { commit, id, parent, snapshot: { files, lines,
            as_in_parent: [files the parent holds unchanged], file, line }, june: [{ value, row, blob, bytes, prints }],
            who_when: [{ name, time }], why: [text], ids: { "j-w-m": id },
            next: { commit, id, name, time, message, ids: { "j-w-m": id } } },
            every id made by Git for that combination of the three rows;
            `next` is the commit after it, made again on each (left out: not drawn)
    syncId  a suffix for a second copy on one slide

  Controls: the value of June in the table (the first is the committed one),
  the switches "who, when" and "why" (the second person and minute, the
  second message), reset. The id shown is looked up, never computed here; the
  component only counts the digits that differ, place by place, from the
  committed id. Digits that differ are in --c1, the others in --dim.

  Numbers checked (data2027/p5_commit_id.json; the data script makes each id
  with git commit-tree and compares it with SHA-1 of the commit's text)
    as committed: file 6c0d1c06…, commit f89c96fc03393f93ef43b5db772f60b3b0c27ae4,
      0 of 40, the script prints "12 424.6", 194 bytes
    June 426,90: file 55d0bb81…, commit d5e09d096e…, 36 of 40, "12 424.6", 194 bytes
    June 429,61: file 28bc8988…, commit 6c27d4f3af…, 38 of 40, "12 424.83", 194 bytes
    who, when (Tomas, 10:11): 64fb60e3…, 38 of 40; with why ("update"): 3c2b5f11…, 37
    why alone: 5bc6eec2…, 36 of 40; June 429,61 with both: a66149b1…, 38 of 40
    the next commit, 2e63716 as committed: June 426,90: e4026101…, 36 of 40; who, when:
      4e9b11bf…, 34; why: 8e02ccf0…, 36 (the data script makes 2e63716 itself on f89c96f)
-->
<script setup>
import { computed } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { plural } from 'slidev-addon-course/demo/gitDiagram.js'
import 'slidev-addon-course/demo/git-diagram.css'

const props = defineProps({
  src: { type: String, required: true },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const ready = computed(() => !!data.value?.ids)
const state = useDemoSync(`CommitId${props.syncId}`, { june: 0, who: 0, why: 0 })

const june = computed(() => data.value.june[state.june] ?? data.value.june[0])
const who = computed(() => data.value.who_when[state.who] ?? data.value.who_when[0])
const why = computed(() => data.value.why[state.why] ?? data.value.why[0])
const id = computed(() => data.value.ids[`${state.june}-${state.who}-${state.why}`] ?? '')
const against = (hex, was) => [...hex].map((ch, i) => ({ ch, differs: ch !== was[i] }))
const count = (ds) => ds.filter((d) => d.differs).length
const digits = computed(() => against(id.value, data.value.id))
const differing = computed(() => count(digits.value))
// the commit after it: its text names this commit's id as the parent
const next = computed(() => data.value.next ?? null)
const nextDigits = computed(() => (next.value ? against(next.value.ids[`${state.june}-${state.who}-${state.why}`] ?? '', next.value.id) : []))
const short = (hex) => `${hex.slice(0, 8)}…`

const juneButtons = computed(() => data.value.june.map((j) => ({ id: j.value, label: j.value })))
function setJune(value) { state.june = Math.max(0, data.value.june.findIndex((j) => j.value === value)) }
const toggles = [{ id: 'who', label: 'who, when' }, { id: 'why', label: 'why' }]
const toggled = computed(() => toggles.map((t) => t.id).filter((t) => state[t] === 1))
function toggle(t) { state[t] = state[t] ? 0 : 1 }

const rows = computed(() => [
  { label: 'digits that differ', value: `${fmt(differing.value)} of ${fmt(id.value.length)}`, tone: differing.value ? 'gd-c1' : '' },
  ...(next.value ? [{ label: 'in the next commit’s id', value: `${fmt(count(nextDigits.value))} of ${fmt(nextDigits.value.length)}`, tone: count(nextDigits.value) ? 'gd-c1' : '' }] : []),
  { label: 'the script prints', value: june.value.prints, mono: true },
  { label: 'the table', value: plural(june.value.bytes, 'byte') },
])
</script>

<template>
  <DemoFrame class="ci" :ready="ready" instruction="Change June, then who or why. Read the commit id.">
    <template #plot>
      <div class="gd-stack">
        <div class="gd-pane gd-fit ci-pane">
          <div class="gd-head">commit <span class="gd-mono">{{ data.commit }}</span> keeps</div>
          <div class="ci-rows">
            <div class="ci-label">Snapshot</div>
            <div class="ci-value" :class="{ 'ci-changed': state.june !== 0 }">
              <div>every file as staged: {{ plural(data.snapshot.files.length, 'file') }}, {{ plural(data.snapshot.lines, 'line') }}</div>
              <div v-if="data.snapshot.as_in_parent?.length" class="ci-file"><span class="gd-mono">{{ data.snapshot.as_in_parent.join(', ') }}</span><span class="ci-dim">as in {{ data.parent }}: the same checksum, stored once</span></div>
              <div class="ci-file">
                <span class="gd-mono">{{ data.snapshot.file }}</span>
                <span class="ci-dim">line {{ fmt(data.snapshot.line) }}</span>
                <span class="gd-mono ci-june data-verbatim">{{ june.row }}</span>
              </div>
              <div class="ci-file"><span class="ci-dim">the file’s checksum</span><span class="gd-mono">{{ short(june.blob) }}</span></div>
            </div>
            <div class="ci-label">Parent</div>
            <div class="ci-value ci-file"><span class="gd-mono">{{ data.parent }}</span><span class="ci-dim">the commit before it</span></div>
            <div class="ci-label">Who, when</div>
            <div class="ci-value" :class="{ 'ci-changed': state.who !== 0 }">{{ who.name }}, {{ who.time }}</div>
            <div class="ci-label">Why</div>
            <div class="ci-value" :class="{ 'ci-changed': state.why !== 0 }">“{{ why }}”</div>
          </div>
          <div class="ci-ids">
            <div class="ci-label">commit id, as committed</div>
            <div class="gd-mono ci-id ci-id-was">{{ data.id }}</div>
            <div class="ci-label">commit id of these four rows</div>
            <div class="gd-mono ci-id"><span v-for="(d, i) in digits" :key="i" :class="d.differs ? 'ci-differs' : 'ci-same'">{{ d.ch }}</span></div>
            <template v-if="next">
              <div class="ci-label">parent in the next commit</div>
              <div class="gd-mono ci-id"><span v-for="(d, i) in digits.slice(0, 7)" :key="i" :class="d.differs ? 'ci-differs' : 'ci-same'">{{ d.ch }}</span></div>
              <div class="ci-label">id of the next commit, {{ next.time }}</div>
              <div class="gd-mono ci-id"><span v-for="(d, i) in nextDigits" :key="i" :class="d.differs ? 'ci-differs' : 'ci-same'">{{ d.ch }}</span></div>
            </template>
          </div>
        </div>
      </div>
    </template>
    <template #controls>
      <div class="ci-control">
        <span class="demo-label">June, line {{ fmt(data.snapshot.line) }} of the table</span>
        <DemoButtons :buttons="juneButtons" :active="june.value" @press="setJune" />
      </div>
      <div class="ci-control">
        <span class="demo-label">also change</span>
        <DemoButtons :buttons="toggles" :active="toggled" reset @press="toggle" @reset="state.$reset()" />
      </div>
    </template>
    <template #readout>
      <DemoReadout>
        <template v-for="r in rows" :key="r.label">
          <span class="demo-row-label">{{ r.label }}</span>
          <span class="demo-row-value" :class="[r.tone, { 'gd-mono': r.mono }]">{{ r.value }}</span>
        </template>
      </DemoReadout>
    </template>
  </DemoFrame>
</template>

<style>
/* Not scoped: every class starts with ci- (the shared parts are git-diagram.css). */
.ci-control { display: flex; flex-direction: column; gap: 0.2rem; min-width: 0; }
.ci-pane { display: flex; flex-direction: column; gap: 0.35rem; font-size: 0.95rem; line-height: 1.3; }
.ci-rows {
  display: grid;
  grid-template-columns: auto minmax(0, 1fr);
  column-gap: 1rem;
  border-top: 1px solid var(--hair-strong);
}
.ci-rows > * { padding: 0.4rem 0; border-bottom: 1px solid var(--hair); min-width: 0; }
.ci-label { color: var(--dim); font-size: 0.85rem; white-space: nowrap; }
.ci-value { color: var(--fg); padding-left: 0.5rem; border-left: 2px solid transparent; }
.ci-rows > .ci-value { padding-left: 0.5rem; }
.ci-value.ci-changed { border-left-color: var(--c1); }
.ci-file { display: flex; align-items: baseline; gap: 0.6rem; min-width: 0; white-space: nowrap; }
.ci-dim { color: var(--dim); font-size: 0.85rem; }
.ci-june { color: var(--c3); background: color-mix(in srgb, var(--c3) 13%, transparent); border-radius: 3px; padding: 0 0.35rem; }
.ci-ids { display: grid; grid-template-columns: auto minmax(0, 1fr); column-gap: 1rem; row-gap: 0.3rem; align-items: baseline; margin-top: 0.6rem; }
.ci-id { white-space: nowrap; }
.ci-id-was { color: var(--fg-2); }
.ci-same { color: var(--dim); }
.ci-differs { color: var(--c1); }
</style>
