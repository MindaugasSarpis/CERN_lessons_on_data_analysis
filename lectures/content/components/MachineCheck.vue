<!--
  MachineCheck — the same question answered by hand and by a machine, and
  the check that tells which to trust. Two slides, one part each.

    <MachineCheck
      asked="Is Vilnius getting warmer? Fit the yearly means."
      tool="a chat assistant that runs Python"
      date="21 December 2026"
      ran="yes"
      hand="+0.55 ± 0.11 °C per decade, 1991–2024 (34 years)"
      machine="+0.054 °C per decade, all years, no ±"
    />

    <MachineCheck part="check" check="The same years by hand: the same slope? Its start year: named?">

    | Start | By hand | The machine |
    |--|--|--|
    | … | … | … |

    </MachineCheck>

  part="answer" (default): a table of two rows, "By hand" and "The machine",
  with the column "Result"; under the machine's result a line with the prompt
  as asked, the tool, the date and whether code ran. part="check": the slot
  (a table), then the check line in the accent colour. Both put the corner
  tag "Machine check" on their slide. The tool is named as the room knows it
  on the day; no model version in a committed file.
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
})
const root = useSlideTag('machine-check')
</script>

<template>
  <div ref="root" class="machine-check" :class="`machine-check-${part}`">
    <template v-if="part === 'check'">
      <slot />
      <p v-if="check" class="machine-check-line">{{ check }}</p>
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
</style>
