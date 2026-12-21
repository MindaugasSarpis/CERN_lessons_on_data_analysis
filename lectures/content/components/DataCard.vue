<!--
  DataCard — the card that introduces a deck's data set: five rows, then one
  row of the file as it stands, then how to read it.

    <DataCard id="ghcn-vilnius" deck="p10" />

  Reads lectures/content/datasets.json (the registry; kit contract, section 2):
    <id>.common   maker, address, licence, size, mark: the same in every deck
    <id>.decks.<deck>   what, columns_used, row_verbatim, row_reading

  Rows, in this order: What · Who made it · Address and licence · Columns and
  size · How it marks what it does not know. The address prints as a link
  (an address with a placeholder in it, as text). The verbatim row stands in
  a code line that scrolls sideways inside its box; its reading follows in
  --dim. Text between backticks prints as code. A missing entry prints its
  name in --warn, so the slide says what to add to the registry.

  The card is made for the full width of a slide. Beside something else, put
  it first in a `grid-side`: it then takes the wide column, as a figure does,
  and in a column narrower than 38rem each label stands above its value.
-->
<script setup>
import { computed, h } from 'vue'
import registry from '../datasets.json'

const props = defineProps({
  id: { type: String, required: true },
  deck: { type: String, required: true },
})

const entry = computed(() => registry[props.id] || null)
const common = computed(() => entry.value?.common || {})
const own = computed(() => entry.value?.decks?.[props.deck] || null)
const address = computed(() => {
  const a = common.value.address || ''
  const m = a.match(/^(https?:\/\/[^\s<>]+)(.*)$/s)
  return m && !a.includes('<') ? { href: m[1], rest: m[2] } : { href: '', rest: a }
})

// `code` between backticks; everything else as it stands.
const Rich = (p) => String(p.text ?? '').split('`').map((part, i) => (i % 2 ? h('code', part) : part))
Rich.props = ['text']
</script>

<template>
  <div class="data-card">
    <p v-if="!entry || !own" class="data-card-missing">
      DataCard: datasets.json has no {{ entry ? `decks.${deck} for "${id}"` : `entry "${id}"` }}
    </p>
    <template v-else>
      <div class="table-compact">
        <table>
          <tbody>
            <tr><th scope="row">What</th><td><Rich :text="own.what" /></td></tr>
            <tr><th scope="row">Who made it</th><td><Rich :text="common.maker" /></td></tr>
            <tr>
              <th scope="row">Address and licence</th>
              <td>
                <a v-if="address.href" :href="address.href" target="_blank" rel="noopener">{{ address.href }}</a><Rich :text="address.rest" /><template v-if="common.licence"><br><Rich :text="common.licence" /></template>
              </td>
            </tr>
            <tr>
              <th scope="row">Columns and size</th>
              <td><Rich :text="own.columns_used" /><template v-if="own.columns_used && common.size"><br></template><Rich :text="common.size" /></td>
            </tr>
            <tr><th scope="row">How it marks what it does not know</th><td><Rich :text="common.mark" /></td></tr>
          </tbody>
        </table>
      </div>
      <pre v-if="own.row_verbatim" class="data-card-row"><code>{{ own.row_verbatim }}</code></pre>
      <p v-if="own.row_reading" class="data-card-reading"><Rich :text="own.row_reading" /></p>
    </template>
  </div>
</template>

<style scoped>
.data-card { display: flex; flex-direction: column; gap: 0.45rem; margin-top: 0.6rem; min-width: 0; container-type: inline-size; }
.data-card table { table-layout: fixed; }
.data-card th {
  width: 10.5rem;
  white-space: normal;
  vertical-align: top;
  font-weight: 600;
  color: var(--dim);
  border-bottom: 1px solid var(--hair);
}
.data-card tr:last-child th { border-bottom-color: var(--hair-strong); }
.data-card td { vertical-align: top; color: var(--fg); overflow-wrap: anywhere; }
.data-card a { color: var(--accent); text-decoration: none; border-bottom: 1px solid color-mix(in srgb, var(--accent) 45%, transparent); }
.data-card-row {
  margin: 0;
  padding: 0.35rem 0.6rem;
  border: 1px solid var(--hair);
  border-radius: 4px;
  background: var(--panel);
  overflow-x: auto;
  overflow-y: hidden;
  white-space: pre;
  font-family: var(--font-mono);
  font-size: calc(var(--card-text) * 0.875);
  line-height: 1.4;
  color: var(--fg);
}
.data-card-row code { font: inherit; background: none; padding: 0; white-space: pre; }
.data-card-reading { margin: 0; color: var(--dim); font-size: calc(var(--card-text) * 0.94); line-height: 1.35; }
.data-card-missing { color: var(--warn); }

/* in a column: the label above its value */
@container (max-width: 38rem) {
  .data-card table, .data-card tbody, .data-card tr, .data-card th, .data-card td { display: block; width: auto; }
  .data-card th { border-bottom: 0; padding-bottom: 0; }
  .data-card td { padding-top: 0; }
}
</style>

<style>
/* first in a `grid-side`, the card takes the wide column, as a figure does */
.grid-side:has(> .data-card:first-child) { grid-template-columns: minmax(0, 2.1fr) minmax(0, 1fr); }
.grid-side > .data-card { margin-top: 0; }
</style>
