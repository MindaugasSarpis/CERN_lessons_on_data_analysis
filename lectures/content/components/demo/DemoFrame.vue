<!--
  DemoFrame — the chrome every demo of the 2027 edition shares: the plots at
  the left, the controls and the readout in a column at the right, one line
  of instruction at the foot.

    <DemoFrame instruction="Drag the first year. Click a point to leave it out.">
      <template #plot> <DemoPlot …/> <DemoPlot …/> </template>
      <template #controls> <DemoSlider …/> <DemoButtons … reset /> </template>
      <template #readout> <DemoReadout :rows="rows" /> </template>
    </DemoFrame>

  Props: instruction (one imperative line, at most 60 characters, in --dim;
  a longer one is cut with "…" and scripts/check-demos.mjs fails it), cols
  (the widths of the plots, a grid template: "1.3fr 1fr"), side (the width of
  the right column, default 15.5rem), ready (false while the data loads: the
  frame keeps its size and shows nothing).

  Size: on a `class: demo` (or `fill`) slide the frame carries `fig-fill` and
  takes the height left under the title and the caption; elsewhere it is
  21rem high. Plots in Figure Serif, the column in the slides' sans with
  tabular figures; colours from the tokens only (demo.css).
-->
<script setup>
import '../figure-look/figure-look.css'
import './demo.css'

defineProps({
  instruction: { type: String, default: '' },
  cols: { type: String, default: '' },
  side: { type: String, default: '' },
  ready: { type: Boolean, default: true },
})
</script>

<template>
  <section class="demo-frame" :data-ready="ready ? 'yes' : 'no'" :style="side ? { '--demo-side': side } : null">
    <article class="demo-body">
      <main class="demo-plots" :style="cols ? { gridTemplateColumns: cols } : null">
        <slot v-if="ready" name="plot" />
      </main>
      <aside class="demo-side">
        <template v-if="ready">
          <div class="demo-controls"><slot name="controls" /></div>
          <div class="demo-readouts"><slot name="readout" /></div>
        </template>
      </aside>
    </article>
    <footer class="demo-instruction">{{ instruction }}</footer>
  </section>
</template>
