<!--
  S2Cover: the cover of a lecture in the look proposal (r27-s2): the lecture's
  number, its title, the lecturer, over the lecture's own data (S2Backdrop).

    <S2Cover :lecture="3" title="The Command Line" data="log" />
-->
<script setup>
defineProps({
  lecture: { type: [Number, String], required: true },
  title: { type: String, required: true },
  data: { type: String, default: '' },
  course: { type: String, default: 'Best Research and Data Analysis Practices from CERN' },
  who: { type: String, default: 'Dr. Mindaugas Šarpis' },
  term: { type: String, default: 'Autumn 2027' },
})
</script>

<template>
  <div class="s2-cover" :class="`s2-cover-${data}`">
    <S2Backdrop v-if="data" :kind="data" />
    <div class="s2-cover-text">
      <div class="s2-cover-no">Lecture {{ lecture }}</div>
      <div class="s2-cover-title" :class="{ long: title.length > 30 }">{{ title }}</div>
    </div>
    <div class="s2-cover-foot"><span>{{ who }}</span><span>{{ course }}, {{ term }}</span></div>
  </div>
</template>

<style scoped>
.s2-cover { position: absolute; inset: 0; }
.s2-cover-text { position: absolute; left: 3.5rem; right: 3.5rem; top: 42%; transform: translateY(-58%); z-index: 1; }
.s2-cover-no { font-size: 1.5rem; font-weight: 500; color: var(--num-name); margin-bottom: 0.9rem; }
.s2-cover-title {
  font-size: 5rem;
  font-weight: 600;
  line-height: 1.02;
  letter-spacing: -0.035em;
  color: var(--fg);
  max-width: 13em;
  text-wrap: balance;
}
.s2-cover-title.long { font-size: 3.5rem; max-width: 15em; }
.s2-cover-mass .s2-cover-text, .s2-cover-log .s2-cover-text { top: 34%; }
.s2-cover-foot {
  position: absolute;
  left: 3.5rem;
  right: 3.5rem;
  bottom: 2.1rem;
  z-index: 1;
  display: flex;
  justify-content: space-between;
  font-size: 1.125rem;
  color: var(--fg-2);
}
.s2-cover-foot span:last-child { color: var(--dim); }
</style>
