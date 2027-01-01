<!--
  WordLists — a next-word model with one word of context: two trained numbers
  for every word, a neuron for every possible next word; the words as points
  by their two numbers, pass by pass, and one word taken through the model to
  a drawn next word.

    <WordLists src="p14_wordlists" word="will" :pass="3000" class="fig-fill mt-sm" />
    <WordLists src="p14_wordlists" word="of" view="next" class="fig-fill mt-sm" />

  Props
    src      the data file: text (the name of the file with vocab, count and
             pairs: the place of a word in vocab is its id), passes,
             mean_loss (per pass), reference { equal_shares, counted_pairs },
             unit (0.001: every number of x and last is a whole number of
             thousandths), listed (the ids of the words drawn; the first
             `pool` are the most frequent), x { pass: [x1, x2, … per listed
             word] }, labelled (words drawn with their name), chips, near
             { chip: { pass: [words] } }, last { x, w (two per word), b }
             (the model of the last pass, all words), after { chip: [[next
             word, share, counted share] …] }, counted { chip: [[follower,
             share] …] }, draw { start, seed, words, lines [] }, range { all,
             centre: { x1, x2 } }, axis { x1, x2 }, numbers
    word     the word chosen at the opening (the first chip)
    pass     the pass shown at the opening, one of the file's (the last)
    near     how many nearest words are marked (6)
    view     "map" at the opening, or "next"
    instruction, syncId

  The model: a word holds x₁, x₂; a next word holds w₁, w₂, b; the score of
  a next word is u = w₁x₁ + w₂x₂ + b with the x₁, x₂ of the word before;
  share = e^u ÷ the total of e^u over all words (softmax). Nothing is trained
  here: the data script stores the states of its passes.

  View "map": every listed word as a point, x₁ across and x₂ up, at the pass
  shown; the axes are those of the last pass at every pass ("all"), or −3 to
  3 on both ("centre"). The chosen word in --c3, its nearest words in --c4,
  each joined to it by a thin line; the other points in --dim. Nearest: the
  smallest distance in the plane among the `pool` most frequent words (a tie
  goes to the more frequent one). Names: the chosen word and its nearest
  always (moved off the points, with a short line, where points lie close);
  the file's labelled words where a name fits beside its point without
  touching another name. A press on a point chooses its word.

  View "next word" (the last pass): the line so far; the word that is read
  in a box, with its id and its two numbers; its score for the first-choice
  next word written out; a bar for each of the six next words with the
  largest share and, beside it on the same scale, a bar in --dim for the
  share counted in the text (the most frequent follower in the text takes the
  sixth row when it is not among the six); under the bars the shares of all
  words side by side on a strip from 0 to 1. "draw" takes one number r
  between 0 and 1, marks it on that strip, and appends the word whose share
  it falls in; the next press reads that word. "again" starts the line anew
  from the same word, with the next numbers.

  The draws use the kit's generator, mulberry32(seed + n − 1) for the n-th
  line, one number a word: the next words stand by falling score (then by
  id), and the drawn word is the first whose running e^u passes r × the
  total. The data script draws the same way and stores the first three lines
  from draw.start. The nearest words of each chip at each pass, the rows of
  each chip and its counted shares are computed here and compared with the
  file's; a difference is an error in the console.

  Colours: what the model computes (shares, the mean loss, the nearest
  words) --c4; the word read out or drawn --c3; a counted share --dim.

  Numbers checked (data2027/p14_wordlists.json; p14.json wordlists,
  wordlists_seeds)
    mean loss by pass 0, 10, 100, 1000, 3000: 7.80, 6.36, 5.30, 4.94, 4.86;
      equal shares 7.80, counted pairs 3.16; 12 250 numbers
    nearest to "will": pass 0 weight, and, me, power, larger, cotton; pass
      3000 may, would, must, cannot, should, can
    "piece" (0.394, 1.629): quantity, full, nature, form, part, bulk
    "of" (0.227, −0.776): u(the) = 3.030 × 0.227 + (−1.978) × (−0.776)
      + 6.666 = 8.889; share of "the" 0.273, counted 0.285
    after "decompose": water 0.038, counted 1.000
    drawn from "because": because i must shall the same curious hot and
      search when to the; again: because to a taper you see as passing with
      the purpose and i
-->
<script>
// Advance widths of the figures' face (STIX General, the bold cut: an upper bound for the regular one),
// in em: the names on the map are placed by them, the same in every window.
const EM = {
  a: 0.5, b: 0.556, c: 0.444, d: 0.556, e: 0.444, f: 0.333, g: 0.5, h: 0.556, i: 0.278, j: 0.333, k: 0.556, l: 0.278, m: 0.833,
  n: 0.556, o: 0.5, p: 0.556, q: 0.556, r: 0.444, s: 0.389, t: 0.333, u: 0.556, v: 0.5, w: 0.722, x: 0.5, y: 0.5, z: 0.444,
  "'": 0.278, æ: 0.722,
}
const widthOf = (word, size) => [...word].reduce((sum, ch) => sum + (EM[ch] ?? 0.56), 0) * size

// The model of the last pass, per data file: the next words after a word, by falling score.
const models = new WeakMap()
function after(d, a) {
  let m = models.get(d)
  if (!m) models.set(d, (m = new Map()))
  if (m.has(a)) return m.get(a)
  const { x, w, b } = d.last
  const xa = x[2 * a]
  const xb = x[2 * a + 1]
  const n = b.length
  const u = new Float64Array(n)                // whole thousandths in, so the sums are exact
  for (let j = 0; j < n; j++) u[j] = (w[2 * j] * xa + w[2 * j + 1] * xb) / 1e6 + b[j] / 1e3
  const order = Array.from(u.keys()).sort((i, j) => u[j] - u[i] || i - j)
  const top = u[order[0]]
  const e = order.map((j) => Math.exp(u[j] - top))
  let total = 0
  for (const v of e) total += v
  const out = { u, order, e, total }
  m.set(a, out)
  return out
}
</script>

<script setup>
import { computed, watchEffect } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import DemoSym from 'slidev-addon-course/components/demo/DemoSym.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { fmt } from 'slidev-addon-course/demo/fmt.js'
import { mulberry32 } from 'slidev-addon-course/demo/rng.js'

const props = defineProps({
  src: { type: String, required: true },
  word: { type: String, default: '' },
  pass: { type: Number, default: -1 },
  near: { type: Number, default: 6 },
  view: { type: String, default: 'map' },
  instruction: { type: String, default: 'Click a word. Step the passes. Then “next word”, “draw”.' },
  syncId: { type: String, default: '' },
})

const data = useData(() => props.src)
const text = useData(() => data.value?.text ?? '')
const ready = computed(() => !!data.value?.last && !!text.value?.vocab)
// start: the word chosen; n: which line of draws; drawn: how many words of it are drawn
const state = useDemoSync(`WordLists${props.syncId}`, { start: props.word, pass: props.pass, view: props.view === 'next' ? 'next' : 'map', range: 'all', n: 1, drawn: 0 })

const D = computed(() => data.value)
const vocab = computed(() => text.value.vocab)
const idOf = computed(() => new Map(vocab.value.map((w, k) => [w, k])))
const lastPass = computed(() => D.value.passes[D.value.passes.length - 1])
const pass = computed(() => (state.view === 'next' || !D.value.passes.includes(state.pass) ? lastPass.value : state.pass))
const startId = computed(() => idOf.value.get(idOf.value.has(state.start) ? state.start : D.value.chips[0]))

// ---- the text's counts ----------------------------------------------------------------------------
function countedAfter(a) {
  const flat = text.value.pairs[a] ?? []
  const of = new Map()
  let total = 0
  for (let k = 0; k < flat.length; k += 2) { of.set(flat[k], flat[k + 1]); total += flat[k + 1] }
  return { of, total, first: flat.length ? flat[0] : null, share: (j) => (total ? (of.get(j) ?? 0) / total : 0) }
}

// ---- the rows of the next words: the six largest shares; the text's first follower among them -------
function rowsAfter(a, n = 6) {
  const s = after(D.value, a)
  const c = countedAfter(a)
  const rows = []
  for (let k = 0; k < n; k++) rows.push({ id: s.order[k], place: k })
  if (c.first != null && !rows.some((r) => r.id === c.first)) rows[n - 1] = { id: c.first, place: s.order.indexOf(c.first) }
  return rows.map((r) => ({ ...r, word: vocab.value[r.id], share: s.e[r.place] / s.total, counted: c.share(r.id) }))
}

// ---- a line of drawn words ----------------------------------------------------------------------------
function lineOf(start, n, count) {
  const next = mulberry32(D.value.draw.seed + n - 1)
  const ids = [start]
  const steps = []
  for (let k = 0; k < count; k++) {
    const from = ids[ids.length - 1]
    const s = after(D.value, from)
    const r = next()
    const x = r * s.total
    let run = 0
    let pick = s.order.length - 1
    for (let j = 0; j < s.e.length; j++) { run += s.e[j]; if (x < run) { pick = j; break } }
    steps.push({ from, r, place: pick, id: s.order[pick], share: s.e[pick] / s.total })
    ids.push(s.order[pick])
  }
  return { ids, steps }
}
const line = computed(() => lineOf(startId.value, state.n, Math.min(state.drawn, D.value.draw.words)))
const step = computed(() => (line.value.steps.length ? line.value.steps[line.value.steps.length - 1] : null))
const inputId = computed(() => (step.value ? step.value.from : startId.value))       // the word that is read
const chosenId = computed(() => line.value.ids[line.value.ids.length - 1])            // the word marked on the map
const chosen = computed(() => vocab.value[chosenId.value])

// ---- the points -----------------------------------------------------------------------------------------
const listedAt = computed(() => new Map(D.value.listed.map((id, k) => [id, k])))
function xyOf(id, p) {                      // in thousandths; null: no numbers stored for this word at this pass
  if (p === lastPass.value) return [D.value.last.x[2 * id], D.value.last.x[2 * id + 1]]
  const k = listedAt.value.get(id)
  if (k == null) return null
  return [D.value.x[p][2 * k], D.value.x[p][2 * k + 1]]
}
function nearest(id, p, n) {
  const me = xyOf(id, p)
  if (!me) return []
  const d = []
  for (let k = 0; k < D.value.pool; k++) {
    const j = D.value.listed[k]
    if (j === id) continue
    const q = xyOf(j, p)
    d.push([(q[0] - me[0]) ** 2 + (q[1] - me[1]) ** 2, k, j])
  }
  d.sort((a, b) => a[0] - b[0] || a[1] - b[1])
  return d.slice(0, n).map((t) => t[2])
}
const nearIds = computed(() => nearest(chosenId.value, pass.value, props.near))

// ---- what the file stores against what is computed here -------------------------------------------------
watchEffect(() => {
  if (!ready.value) return
  const d = D.value
  const err = (what) => console.error(`[WordLists] ${what} (${props.src}.json)`)
  if (d.unit !== 0.001) err(`the unit is ${d.unit}, not 0.001`)
  if (d.last.b.length !== vocab.value.length) err(`${d.last.b.length} words in the model, ${vocab.value.length} in ${d.text}.json`)
  d.listed.forEach((id, k) => {
    if (d.x[lastPass.value][2 * k] !== d.last.x[2 * id] || d.x[lastPass.value][2 * k + 1] !== d.last.x[2 * id + 1]) err(`the last pass of “${vocab.value[id]}” differs from the model's numbers`)
  })
  for (const w of d.chips) {
    const id = idOf.value.get(w)
    for (const p of d.passes) {
      const mine = nearest(id, p, d.near_shown).map((j) => vocab.value[j]).join(', ')
      if (mine !== d.near[w][p].join(', ')) err(`nearest to “${w}” at pass ${p}: ${mine} computed, ${d.near[w][p].join(', ')} stored`)
    }
    const rows = rowsAfter(id)
    d.after[w].forEach(([word, share, counted], k) => {
      const r = rows[k]
      if (!r || r.word !== word || Math.abs(r.share - share) > 1e-6 || Math.abs(r.counted - counted) > 1e-6) err(`after “${w}”, row ${k + 1}: ${r?.word} ${r?.share} ${r?.counted} computed, ${word} ${share} ${counted} stored`)
    })
    const c = countedAfter(id)
    d.counted[w].forEach(([word, share]) => {
      if (Math.abs(c.share(idOf.value.get(word)) - share) > 1e-6) err(`counted share of “${word}” after “${w}” differs`)
    })
  }
  d.draw.lines.forEach((stored, k) => {
    const mine = lineOf(idOf.value.get(d.draw.start), k + 1, d.draw.words).ids.map((j) => vocab.value[j]).join(' ')
    if (mine !== stored) err(`drawn line ${k + 1} from “${d.draw.start}”: “${mine}” drawn here, “${stored}” stored`)
  })
})

// ---- presses --------------------------------------------------------------------------------------------
function choose(word) {
  if (!idOf.value.has(word)) return
  Object.assign(state, { start: word, n: 1, drawn: 0 })
}
function press(id) {
  if (id === 'draw') { if (state.drawn < D.value.draw.words) state.drawn += 1 }
  else if (id === 'again') Object.assign(state, { n: state.n + 1, drawn: 0 })
  else if (id === 'map' || id === 'next') Object.assign(state, { view: id, pass: lastPass.value })
  else if (id === 'all' || id === 'centre') state.range = id
  else if (typeof id === 'string' && id.startsWith('word-')) choose(id.slice(5))
  else if (typeof id === 'string' && id.startsWith('pass-')) state.pass = Number(id.slice(5))
}
const passButtons = computed(() => (D.value?.passes ?? []).map((p) => ({ id: `pass-${p}`, label: fmt(p), disabled: state.view === 'next' })))
const chipButtons = computed(() => (D.value?.chips ?? []).map((w) => ({ id: `word-${w}`, label: w })))

// ---- how the numbers are written ------------------------------------------------------------------------
const two = (v) => fmt(v, { digits: 2 })
const three = (v) => fmt(Math.abs(v) < 5e-7 ? 0 : v, { digits: 3 })
const th = (k) => fmt(k / 1000, { digits: 3 })                   // a stored number, whole thousandths
const par = (k) => (k < 0 ? `(${th(k)})` : th(k))

// ---- the map --------------------------------------------------------------------------------------------
const box = usePlotBox()
const range = computed(() => D.value.range[state.range] ?? D.value.range.all)
const ax = useAxis(() => {
  if (!ready.value) return { x: { min: 0, max: 1 }, y: { min: 0, max: 1 } }
  const r = range.value
  return {
    x: { min: r.x1[0], max: r.x1[1], minor: 2, label: D.value.axis.x1 },
    y: { min: r.x2[0], max: r.x2[1], minor: 2, label: D.value.axis.x2 },
    margin: { t: 30 },
  }
}, box)

// Names without overlap. Marked words (the chosen one, its nearest) come first and may move away
// from their point, joined to it by a line that crosses no name, no marked point and no other such
// line; the others get a name only beside their point, and only where it covers at most one other
// point. Of the places free of other names, the one that covers the fewest points and the least of
// the lines to the nearest words, and lies nearest, wins.
function placeNames(items, frame, dots, links) {
  const taken = []
  const pad = 2
  const hits = (r) => taken.some((p) => r.x0 < p.x1 && r.x1 > p.x0 && r.y0 < p.y1 && r.y1 > p.y0)
  const inside = (r) => r.x0 >= frame.l + 3 && r.x1 <= frame.r - 3 && r.y0 >= frame.t + 3 && r.y1 <= frame.b - 3
  const under = (r, pts) => { let n = 0; for (const q of pts) if (q.x > r.x0 && q.x < r.x1 && q.y > r.y0 && q.y < r.y1) n += 1; return n }
  const along = []                                   // points along the lines to the nearest words
  for (const l of links) {
    const len = Math.hypot(l.x2 - l.x1, l.y2 - l.y1)
    for (let t = 7; t < len - 7; t += 4) along.push({ x: l.x1 + ((l.x2 - l.x1) * t) / len, y: l.y1 + ((l.y2 - l.y1) * t) / len })
  }
  const marked = items.filter((it) => it.kind !== 'other')
  for (const it of marked) taken.push({ x0: it.x - 6, x1: it.x + 6, y0: it.y - 6, y1: it.y + 6 })
  const mx = marked.reduce((s, it) => s + it.x, 0) / (marked.length || 1)
  const my = marked.reduce((s, it) => s + it.y, 0) / (marked.length || 1)
  const out = []
  items.forEach((it, n) => {
    const free = it.kind !== 'other'
    const h = it.size * 1.05
    const w = it.w
    let radii = [7]
    let angles = [0, 180, 90, 270, 45, 315, 135, 225]
    if (free) {
      radii = [9, 16, 24, 34, 46, 60, 80, 104]
      const far = Math.hypot(it.x - mx, it.y - my) > 1.5
      const away = far ? (Math.atan2(my - it.y, it.x - mx) * 180) / Math.PI : n * 51
      angles = [0, 20, -20, 40, -40, 60, -60, 80, -80, 100, -100, 120, -120, 140, -140, 160, -160, 180].map((a) => away + a)
    }
    let best = null
    for (const strict of [true, false]) {
      for (const r of radii) {
        angles.forEach((a, k) => {
          const dx = Math.cos((a * Math.PI) / 180)
          const dy = -Math.sin((a * Math.PI) / 180)
          const t = r + Math.min(Math.abs(dx) > 1e-6 ? w / 2 / Math.abs(dx) : Infinity, Math.abs(dy) > 1e-6 ? h / 2 / Math.abs(dy) : Infinity)
          const cx = it.x + dx * t
          const cy = it.y + dy * t
          const rect = { x0: cx - w / 2 - pad, x1: cx + w / 2 + pad, y0: cy - h / 2 - pad, y1: cy + h / 2 + pad }
          if (!inside(rect) || hits(rect)) return
          const covered = under(rect, dots)
          if (!free && covered > 1) return
          const lead = []
          if (r > 12) for (let s = 9; s < r - 2; s += 4) lead.push({ x0: it.x + dx * s - 2, x1: it.x + dx * s + 2, y0: it.y + dy * s - 2, y1: it.y + dy * s + 2 })
          const crossing = lead.some(hits)
          if (strict && crossing) return
          const cost = r + (free ? 3 : 9) * covered + 4 * under(rect, along) + 0.6 * k + (crossing ? 60 : 0)
          if (!best || cost < best.cost) best = { cost, rect, lead, cx, cy, dx, dy, r }
        })
      }
      if (best) break
    }
    if (!best) return
    taken.push(best.rect, ...best.lead)
    const { dx, dy, r } = best
    out.push({ ...it, tx: best.cx, ty: best.cy, lead: r > 12 ? { x1: it.x + dx * 6, y1: it.y + dy * 6, x2: it.x + dx * (r - 1), y2: it.y + dy * (r - 1) } : null })
  })
  return out
}

const map = computed(() => {
  const A = ax.value
  if (!A.ready || !ready.value || state.view !== 'map') return null
  const d = D.value
  const p = pass.value
  const r = range.value
  const at = (id) => {
    const q = xyOf(id, p)
    if (!q) return null
    const x = q[0] / 1000
    const y = q[1] / 1000
    return x >= r.x1[0] && x <= r.x1[1] && y >= r.x2[0] && y <= r.x2[1] ? { x: A.x(x), y: A.y(y) } : null
  }
  const marked = new Set([chosenId.value, ...nearIds.value])
  const dots = []
  let beyond = 0
  for (const id of d.listed) {
    if (marked.has(id)) continue
    const q = at(id)
    if (q) dots.push({ id, ...q })
    else beyond += 1
  }
  const me = at(chosenId.value)
  const near = nearIds.value.map((id) => ({ id, ...(at(id) ?? {}) })).filter((q) => q.x != null)
  beyond += nearIds.value.length - near.length + (xyOf(chosenId.value, p) && !me ? 1 : 0)
  const items = []
  if (me) items.push({ id: chosenId.value, word: chosen.value, kind: 'chosen', size: 15.625, ...me })
  for (const q of near) items.push({ ...q, word: vocab.value[q.id], kind: 'near', size: 13.75 })
  const named = new Set()
  for (const w of [...d.labelled, ...d.chips]) {
    const id = idOf.value.get(w)
    if (id == null || marked.has(id) || named.has(id)) continue
    named.add(id)
    const q = at(id)
    if (q) items.push({ id, word: w, kind: 'other', size: 13.75, ...q })
  }
  for (const it of items) it.w = widthOf(it.word, it.size) + 2
  const links = me ? near.map((q) => ({ id: q.id, x1: me.x, y1: me.y, x2: q.x, y2: q.y })) : []
  return {
    dots, me, near, beyond, links,
    names: placeNames(items, A.box, dots, links),
    pick: [...dots, ...near, ...(me ? [{ id: chosenId.value, ...me }] : [])],
  }
})
function pick(at) {
  if (!map.value) return
  let best = null
  let dist = 16 * 16
  for (const q of map.value.pick) {
    const d = (q.x - at.x) ** 2 + (q.y - at.y) ** 2
    if (d < dist) { dist = d; best = q.id }
  }
  if (best != null) choose(vocab.value[best])
}
const mapNote = computed(() => {
  if (!map.value) return ''
  if (!xyOf(chosenId.value, pass.value)) return `the numbers of “${chosen.value}” are stored for pass ${fmt(lastPass.value)} only`
  if (!map.value.me) return `“${chosen.value}” lies beyond the frame`
  return map.value.beyond ? `${fmt(D.value.listed.length)} words drawn, ${fmt(map.value.beyond)} beyond the frame` : `${fmt(D.value.listed.length)} words drawn`
})

// ---- the next word ----------------------------------------------------------------------------------------
const box2 = usePlotBox()
const nx = computed(() => {
  const w = box2.w
  const h = box2.h
  if (!w || !h || !ready.value || state.view !== 'next') return null
  const d = D.value
  const a = inputId.value
  const s = after(d, a)
  const rows = rowsAfter(a)
  const first = s.order[0]
  const x1 = d.last.x[2 * a]
  const x2 = d.last.x[2 * a + 1]
  const w1 = d.last.w[2 * first]
  const w2 = d.last.w[2 * first + 1]
  const b = d.last.b[first]
  const l = 14
  const name = 100                                   // the column of the next words' names
  const barX = l + name + 10
  const right = w - 16
  const col = (right - barX) / 2                     // two columns of bars on one scale
  const full = Math.max(30, col - 62)                // a bar, then its number
  const head = 92
  const top = head + 9
  const foot = 62                                    // the strip of one draw and its line
  const pitch = Math.max(15, Math.min(30, (h - top - foot - 6) / rows.length))
  const bh = Math.min(11, pitch - 6)
  const most = Math.max(...rows.map((r) => Math.max(r.share, r.counted)), 1e-9)
  // the shares side by side from 0 to 1: the six largest, then all the others
  const sx0 = barX
  const sw = right - 12 - sx0
  const sy = top + rows.length * pitch + 28
  const shown = Math.min(6, s.order.length)
  const segs = []
  let run = 0
  for (let k = 0; k < shown; k++) { const v = s.e[k] / s.total; segs.push({ k, x: sx0 + run * sw, w: v * sw, on: step.value?.place === k }); run += v }
  const rest = { x: sx0 + run * sw, w: (1 - run) * sw, text: `${fmt(s.order.length - shown)} more words`, tx: 0, anchor: 'start' }
  let mark = null
  if (step.value) {
    const st = step.value
    let before = 0
    for (let k = 0; k < st.place; k++) before += s.e[k] / s.total
    mark = {
      x: sx0 + st.r * sw, text: three(st.r), tx: Math.min(right - 30, Math.max(sx0 + 18, sx0 + st.r * sw)),
      seg: st.place >= shown ? { x: sx0 + before * sw, w: Math.max(2, st.share * sw) } : null,
      says: `${three(st.r)} lies on “${vocab.value[st.id]}”, share ${three(st.share)}: appended to the line`,
    }
  }
  // the name of the rest stands at its left end, or at its right end when the drawn number lies on it
  const restW = 128
  rest.show = rest.w > restW + 16
  rest.tx = rest.x + 8
  if (mark && mark.x > rest.x && mark.x < rest.x + restW + 14) { rest.tx = rest.x + rest.w - 8; rest.anchor = 'end'; rest.show = rest.show && mark.x < rest.tx - restW - 6 }
  return {
    w, l, barX, right, head, name, col, bh,
    word: `“${vocab.value[a]}”`, id: `id ${fmt(a)}`,
    x1: `*x*_1 = ${th(x1)}`, x2: `*x*_2 = ${th(x2)}`,
    first: `“${vocab.value[first]}”`,
    u: `*u* = *w*_1 *x*_1 + *w*_2 *x*_2 + *b*`,
    uNumbers: `= ${th(w1)} × ${par(x1)} + ${par(w2)} × ${par(x2)} ${b < 0 ? '−' : '+'} ${th(Math.abs(b))} =`,
    uValue: three(s.u[first]),
    rows: rows.map((r, k) => {
      const y = top + k * pitch
      return {
        ...r, mid: y + pitch / 2, by: y + pitch / 2 - bh / 2,
        bw: Math.max(1, (full * r.share) / most), cw: r.counted ? Math.max(1, (full * r.counted) / most) : 0,
        share: three(r.share), counted: r.counted ? three(r.counted) : '0', on: step.value?.id === r.id,
      }
    }),
    strip: { x: sx0, y: sy, w: sw, h: 13, segs, rest, mark, labelY: sy + 10.5, says: mark ? mark.says : '“draw” takes one number from 0 to 1; the word it lies on is appended' },
  }
})
// The line: a line longer than its box keeps its last words, after "…" (the widths are estimated
// from the letters, the same in every window).
const lineWords = computed(() => {
  const ids = line.value.ids
  const all = ids.map((id, k) => ({ k, word: vocab.value[id], read: k === ids.length - (step.value ? 2 : 1), drawn: !!step.value && k === ids.length - 1 }))
  const room = (box2.w || 520) - 110
  let used = 0
  let from = all.length
  while (from > 0) {
    const w = all[from - 1].word.length * 9.6 + 15
    if (used + w > room && from < all.length) break
    used += w
    from -= 1
  }
  return { words: all.slice(from), cut: from > 0 }
})

// ---- the readout -------------------------------------------------------------------------------------------
const readout = computed(() => {
  const d = D.value
  const p = pass.value
  const rows = [
    { label: `mean loss, pass ${fmt(p)}`, value: two(d.mean_loss[d.passes.indexOf(p)]), tone: 'own' },
    { label: 'equal shares', value: two(d.reference.equal_shares), tone: 'dim' },
    { label: 'counted pairs', value: two(d.reference.counted_pairs), tone: 'dim' },
  ]
  if (state.view === 'map') {
    const q = xyOf(chosenId.value, p)
    rows.push({ label: `“${chosen.value}”`, value: q ? `${th(q[0])}, ${th(q[1])}` : '–', tone: 'read' })
    if (nearIds.value.length) {
      rows.push({ wide: 'its nearest words', tone: 'dim' })
      const names = nearIds.value.map((id) => vocab.value[id])
      for (let k = 0; k < names.length; k += 3) rows.push({ wide: names.slice(k, k + 3).join(', '), tone: 'own' })
    }
  } else {
    const r0 = rowsAfter(inputId.value)[0]
    rows.push({ label: 'trained numbers', value: fmt(d.numbers) })
    rows.push({ label: `after “${vocab.value[inputId.value]}”`, value: `“${r0.word}” ${three(r0.share)}`, tone: 'own' })
    rows.push({ label: 'counted', value: three(r0.counted), tone: 'dim' })
    rows.push({ label: 'drawn', value: step.value ? `“${vocab.value[step.value.id]}”` : '–', tone: 'read' })
  }
  return rows
})
const label = computed(() => {
  if (!ready.value) return ''
  return state.view === 'map'
    ? `${fmt(D.value.listed.length)} words as points by their two numbers after ${fmt(pass.value)} passes; “${chosen.value}” and its nearest words marked`
    : `the next words after “${vocab.value[inputId.value]}” with their shares, and one drawn word`
})
</script>

<template>
  <DemoFrame class="wl" :ready="ready" side="18.5rem" :instruction="instruction">
    <template #plot>
      <DemoPlot v-if="state.view === 'map'" v-slot="{ id }" :box="box" :label="label" interactive @press="pick">
        <template v-if="map">
          <g :clip-path="`url(#${id})`">
            <circle v-for="q in map.dots" :key="q.id" class="wl-dot" :cx="q.x" :cy="q.y" r="2.3" />
            <line v-for="q in map.links" :key="`l${q.id}`" class="wl-link" :x1="q.x1" :y1="q.y1" :x2="q.x2" :y2="q.y2" />
            <circle v-for="q in map.near" :key="q.id" class="wl-dot wl-near" :cx="q.x" :cy="q.y" r="4" />
            <circle v-if="map.me" class="wl-dot wl-me" :cx="map.me.x" :cy="map.me.y" r="5.5" />
          </g>
          <g :key="`${pass}-${state.range}-${chosenId}`" class="wl-names">
            <template v-for="t in map.names" :key="t.id">
              <line v-if="t.lead" class="wl-lead" :class="`wl-lead-${t.kind}`" :x1="t.lead.x1" :y1="t.lead.y1" :x2="t.lead.x2" :y2="t.lead.y2" />
              <text class="wl-name dm-halo" :class="`wl-name-${t.kind}`" :x="t.tx" :y="t.ty" dy="0.33em" text-anchor="middle">{{ t.word }}</text>
            </template>
          </g>
          <circle class="wl-me" :cx="ax.box.l + 6" cy="14" r="5" />
          <text class="dm-text" :x="ax.box.l + 17" y="18.5">the chosen word</text>
          <circle class="wl-near" :cx="ax.box.l + 132" cy="14" r="4" />
          <text class="dm-text" :x="ax.box.l + 142" y="18.5">its {{ fmt(near) }} nearest</text>
          <text class="dm-text-dim" :x="ax.box.r" y="18.5" text-anchor="end">{{ mapNote }}</text>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
      </DemoPlot>

      <div v-else class="wl-next">
        <p class="wl-line demo-plot">
          <span class="wl-line-head">the line</span>
          <span class="wl-line-words"><span class="wl-line-run"><span v-if="lineWords.cut" class="wl-word wl-word-more">…</span><span v-for="t in lineWords.words" :key="t.k" class="wl-word" :class="{ 'wl-word-read': t.read, 'wl-word-drawn': t.drawn }">{{ t.word }}</span></span></span>
        </p>
        <DemoPlot :box="box2" :label="label">
          <template v-if="nx">
            <text class="wl-dim" :x="nx.l" y="21">the word read</text>
            <text class="wl-fg wl-strong" :x="nx.barX" y="21">{{ nx.word }}<tspan class="wl-dim wl-plain" dx="10">{{ nx.id }}</tspan><tspan class="wl-own wl-plain" dx="18"><DemoSym svg :text="nx.x1" /></tspan><tspan class="wl-own wl-plain" dx="14"><DemoSym svg :text="nx.x2" /></tspan></text>
            <text class="wl-dim" :x="nx.l" y="45">its score for</text>
            <text class="wl-fg" :x="nx.barX" y="45">{{ nx.first }}<tspan dx="14"><DemoSym svg :text="nx.u" /></tspan></text>
            <text class="wl-fg" :x="nx.barX" y="65">{{ nx.uNumbers }}<tspan class="wl-own" dx="5">{{ nx.uValue }}</tspan></text>
            <text class="wl-dim" :x="nx.l" :y="nx.head">next word</text>
            <text class="wl-own" :x="nx.barX" :y="nx.head">share by the two numbers</text>
            <text class="wl-dim" :x="nx.barX + nx.col" :y="nx.head">share counted in the text</text>
            <line class="wl-rule" :x1="nx.l" :x2="nx.right" :y1="nx.head + 7" :y2="nx.head + 7" />
            <g v-for="r in nx.rows" :key="r.id">
              <text class="wl-fg" :class="{ 'wl-read': r.on }" :x="nx.barX - 10" :y="r.mid" dy="0.33em" text-anchor="end">{{ r.word }}</text>
              <rect class="wl-bar" :class="{ 'wl-bar-on': r.on }" :x="nx.barX" :y="r.by" :width="r.bw" :height="nx.bh" />
              <text class="wl-own" :class="{ 'wl-read': r.on }" :x="nx.barX + r.bw + 7" :y="r.mid" dy="0.33em">{{ r.share }}</text>
              <rect v-if="r.cw" class="wl-bar-counted" :x="nx.barX + nx.col" :y="r.by" :width="r.cw" :height="nx.bh" />
              <text class="wl-dim" :x="nx.barX + nx.col + r.cw + (r.cw ? 7 : 0)" :y="r.mid" dy="0.33em">{{ r.counted }}</text>
            </g>
            <text class="wl-dim" :x="nx.l" :y="nx.strip.labelY">one draw</text>
            <text class="wl-dim" :x="nx.strip.x - 7" :y="nx.strip.labelY" text-anchor="end">0</text>
            <text class="wl-dim" :x="nx.strip.x + nx.strip.w + 6" :y="nx.strip.labelY">1</text>
            <rect v-for="g in nx.strip.segs" :key="g.k" class="wl-seg" :class="{ 'wl-seg-alt': g.k % 2, 'wl-seg-on': g.on }" :x="g.x" :y="nx.strip.y" :width="g.w" :height="nx.strip.h" />
            <rect class="wl-seg-rest" :x="nx.strip.rest.x" :y="nx.strip.y" :width="nx.strip.rest.w" :height="nx.strip.h" />
            <text v-if="nx.strip.rest.show" class="wl-dim" :x="nx.strip.rest.tx" :y="nx.strip.labelY" :text-anchor="nx.strip.rest.anchor">{{ nx.strip.rest.text }}</text>
            <template v-if="nx.strip.mark">
              <rect v-if="nx.strip.mark.seg" class="wl-seg-on" :x="nx.strip.mark.seg.x" :y="nx.strip.y" :width="nx.strip.mark.seg.w" :height="nx.strip.h" />
              <path class="wl-mark" :d="`M${nx.strip.mark.x} ${nx.strip.y - 2}l-5 -7h10z`" />
              <line class="wl-mark-line" :x1="nx.strip.mark.x" :x2="nx.strip.mark.x" :y1="nx.strip.y - 2" :y2="nx.strip.y + nx.strip.h + 3" />
              <text class="wl-read" :x="nx.strip.mark.tx" :y="nx.strip.y - 12" text-anchor="middle">{{ nx.strip.mark.text }}</text>
            </template>
            <text :class="nx.strip.mark ? 'wl-read' : 'wl-dim'" :x="nx.l" :y="nx.strip.y + nx.strip.h + 17">{{ nx.strip.says }}</text>
          </template>
        </DemoPlot>
      </div>
    </template>

    <template #controls>
      <DemoButtons label="pass" :buttons="passButtons" :active="ready ? `pass-${pass}` : null" @press="press" />
      <DemoButtons :buttons="chipButtons" :active="ready ? `word-${chosen}` : null" @press="press" />
      <DemoButtons v-if="state.view === 'map'" label="axes" :buttons="[{ id: 'all', label: 'all' }, { id: 'centre', label: 'centre' }]" :active="state.range" @press="press" />
      <DemoButtons v-else :buttons="[{ id: 'draw', label: 'draw', disabled: ready && state.drawn >= D.draw.words }, { id: 'again', label: 'again' }]" @press="press" />
      <DemoButtons :buttons="[{ id: 'map', label: 'map' }, { id: 'next', label: 'next word' }]" :active="state.view" reset @press="press" @reset="state.$reset()" />
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
/* the map: a plot, in the figures' face */
.wl-dot { fill: var(--dim); stroke: none; opacity: 0.75; transition: cx 0.4s ease, cy 0.4s ease; }
.wl-near { fill: var(--demo-c4); opacity: 1; stroke: var(--bg); stroke-width: 1; }
.wl-me { fill: var(--demo-c3); opacity: 1; stroke: var(--bg); stroke-width: 1.5; }
.wl-link { stroke: var(--demo-c4); stroke-width: 1; opacity: 0.7; }
.wl-lead { stroke-width: 1; opacity: 0.8; }
.wl-lead-near { stroke: var(--demo-c4); }
.wl-lead-chosen { stroke: var(--demo-c3); }
.wl-name { font-size: var(--fig-tick-label); fill: var(--fg-2); pointer-events: none; }
.wl-name-near { fill: var(--demo-c4); }
.wl-name-chosen { fill: var(--demo-c3); font-size: var(--fig-axis-label); font-weight: 700; }
.wl-names { animation: wl-in 0.2s 0.2s both; }
@keyframes wl-in { from { opacity: 0; } to { opacity: 1; } }

/* the next word: a diagram, in the slides' sans */
.wl-next {
  display: grid;
  grid-template-rows: auto minmax(0, 1fr);
  gap: 0.4rem;
  min-width: 0;
  min-height: 0;
}
.wl-line {
  display: flex;
  align-items: baseline;
  gap: 0.7rem;
  margin: 0;
  padding: 0.3rem 0.65rem;
  font-family: var(--font-sans);
  font-size: 1rem;
  line-height: 1.5;
  color: var(--fg-2);
  white-space: nowrap;
}
.wl-line-head { flex: none; color: var(--dim); font-size: 0.85rem; }
/* a line longer than its box keeps its last words in view */
.wl-line-words { flex: 1 1 0; min-width: 0; display: flex; justify-content: flex-end; overflow: hidden; }
.wl-line-run { flex: none; margin-right: auto; }
.wl-word { margin-right: 0.38em; padding: 0 0.22em; border: 1px solid transparent; border-radius: 3px; }
.wl-word-more { color: var(--dim); }
.wl-word-read { color: var(--fg); border-color: var(--fg-2); }
.wl-word-drawn { color: var(--bg); background: var(--demo-c3); border-color: var(--demo-c3); }
.wl-next text { font-family: var(--font-sans); font-variant-numeric: tabular-nums; font-size: var(--fig-tick-label); }
.wl-next text.wl-strong { font-size: var(--fig-axis-label); font-weight: 600; }
.wl-plain { font-size: var(--fig-tick-label); font-weight: 400; }
.wl-dim { fill: var(--dim); }
.wl-fg { fill: var(--fg); }
.wl-own { fill: var(--demo-c4); }
.wl-read { fill: var(--demo-c3); }
.wl-rule { stroke: var(--hair-strong); stroke-width: 1; }
.wl-bar { fill: var(--demo-c4); stroke: none; }
.wl-bar-counted { fill: var(--dim); stroke: none; opacity: 0.8; }
.wl-seg { fill: var(--demo-c4); stroke: var(--bg); stroke-width: 1; }
.wl-seg-alt { fill: color-mix(in srgb, var(--demo-c4) 62%, var(--bg)); }
.wl-seg-rest { fill: color-mix(in srgb, var(--dim) 30%, var(--bg)); stroke: var(--bg); stroke-width: 1; }
.wl-seg-on, .wl-bar-on { fill: var(--demo-c3); }
.wl-mark { fill: var(--demo-c3); stroke: none; }
.wl-mark-line { stroke: var(--demo-c3); stroke-width: 1.5; }
.wl :deep(.demo-tone-own) { color: var(--demo-c4); }
.wl :deep(.demo-tone-read) { color: var(--demo-c3); }
.wl :deep(.demo-row-value) { white-space: nowrap; }

@media (prefers-reduced-motion: reduce) {
  .wl-dot { transition: none; }
  .wl-names { animation: none; }
}
</style>
