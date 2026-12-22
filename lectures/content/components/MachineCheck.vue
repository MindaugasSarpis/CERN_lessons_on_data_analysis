<!--
  MachineCheck — the same question answered by hand and by a machine, and
  the check that tells which to trust. Two slides, one part each.

    <MachineCheck
      asked="Is Vilnius getting warmer? Fit the yearly means."
      tool="Claude, told to answer as a chat assistant that runs Python; file given; three new sessions"
      date="21 December 2026"
      ran="yes"
      hand="+0.55 ± 0.11 °C per decade, 1991–2024 (34 years)"
      machine="+0.054 °C per decade, all years, no ±"
    />

    <MachineCheck part="check"
      verify="the same years by hand: +0.054 °C per decade again"
      validate="the start year; a ± of one standard error or two; a straight line, with 12 years in a row above it">

    | Start | By hand | The machine |
    |--|--|--|
    | … | … | … |

    </MachineCheck>

  part="answer" (default): a table of two rows, "By hand" and "The machine",
  with the column "Result"; under the machine's result a line with the prompt
  as asked, the tool, the date and whether code ran. part="check": the slot
  (a table), then two lines in the accent colour, each opened by its label
  and the label's key: "Verification, the result against its specification"
  and "Validation, the specification against the question" (the meanings of
  terms.json, week 1). `check` is the one line of the 2026 decks, without a
  label. Both parts put the corner tag "Machine check" on their slide. The tool is named as it was run
  (what it was told and given); no model version in a committed file.
-->
<script setup>
import { useSlideTag } from './useSlideTag.js'

defineProps({
  part: { type: String, default: 'answer' },
  asked: { type: String, default: '' },
  tool: { type: String, default: '' },
  date: { type: String, default: '' },
  ran: { type: String, default: '' },
  hand: { type: String, default: '' },
  machine: { type: String, default: '' },
  check: { type: String, default: '' },
  verify: { type: String, default: '' },
  validate: { type: String, default: '' },
})
const root = useSlideTag('machine-check')
</script>

<template>
  <div ref="root" class="machine-check" :class="`machine-check-${part}`">
    <template v-if="part === 'check'">
      <slot />
      <template v-if="verify || validate">
        <p v-if="verify" class="machine-check-line"><strong>Verification</strong>, <span class="machine-check-key">the result against its specification</span>: {{ verify }}</p>
        <p v-if="validate" class="machine-check-line machine-check-second"><strong>Validation</strong>, <span class="machine-check-key">the specification against the question</span>: {{ validate }}</p>
      </template>
      <p v-else-if="check" class="machine-check-line">{{ check }}</p>
    </template>
    <table v-else>
      <thead>
        <tr><th /><th>Result</th></tr>
      </thead>
      <tbody>
        <tr><th scope="row">By hand</th><td>{{ hand }}</td></tr>
        <tr>
          <th scope="row">The machine</th>
          <td>
            {{ machine }}
            <div class="machine-check-how">
              <span v-if="asked">Asked: “{{ asked }}”</span>
              <span v-if="tool">{{ tool }}</span>
              <span v-if="date">{{ date }}</span>
              <span v-if="ran">code ran: {{ ran }}</span>
            </div>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<style scoped>
.machine-check { margin-top: 0.8rem; }
.machine-check table { width: 100%; }
.machine-check tbody th { width: 9rem; white-space: nowrap; vertical-align: top; border-bottom: 1px solid var(--hair); color: var(--dim); font-weight: 600; }
.machine-check tbody tr:last-child th { border-bottom-color: var(--hair-strong); }
.machine-check td { vertical-align: top; }
.machine-check-how { display: flex; flex-wrap: wrap; column-gap: 0.4rem; margin-top: 0.3rem; color: var(--dim); font-size: 0.85em; line-height: 1.4; }
.machine-check-how span:first-child { flex-basis: 100%; }
.machine-check-how span:not(:first-child):not(:last-child)::after { content: ' ·'; }
.machine-check-line { margin: 0.8rem 0 0; color: var(--accent); }
.machine-check-second { margin-top: 0.2rem; }
.machine-check-key { color: var(--dim); }
</style>
