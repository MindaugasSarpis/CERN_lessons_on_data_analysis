<!--
  QuickCheck — a question for the room on a slide of its own: the task shows
  at once, the answer on the next click.

    <QuickCheck>
    <template #task>

    Values 1, 2 and 6: the μ with the smallest S, and S there.

    </template>
    <template #answer>

    3, the mean: 4 + 1 + 9 = 14 (at 2: 1 + 0 + 16 = 17).

    </template>
    </QuickCheck>

  One card (card card-primary pad-compact): the task above a rule, the answer
  below it on one v-click, counted by Slidev, so the clicker, the presenter's
  window and the audience's agree. The slide gets the corner tag "Quick
  check" (the class quick-check on its layout element; custom-slides.css).
-->
<script setup>
import { useSlideTag } from './useSlideTag.js'

const root = useSlideTag('quick-check')
</script>

<template>
  <div ref="root" class="card card-primary pad-compact quick-check-card">
    <div class="quick-check-task"><slot name="task" /></div>
    <hr class="quick-check-rule">
    <div v-click class="quick-check-answer"><slot name="answer" /></div>
  </div>
</template>

<style scoped>
.quick-check-card { margin-top: 0.8rem; }
.quick-check-rule { border: none; border-top: 1px solid var(--hair-strong); margin: 0.7rem 0; }
.quick-check-task :deep(p:first-child), .quick-check-answer :deep(p:first-child) { margin-top: 0; }
.quick-check-task :deep(p:last-child), .quick-check-answer :deep(p:last-child) { margin-bottom: 0; }
.quick-check-answer { color: var(--accent); }
</style>
