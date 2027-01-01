<!--
  PerceptronPlayground (2027) — one neuron on two columns, weights by hand:
  the line where its score is zero, the rows right on each side of it, and
  one row pushed through the score. With mode="train": the weights of a
  recorded training, pass by pass, and its mean loss against the pass.

    <PerceptronPlayground src="p14_points" :w1="-0.03" :w2="0" :b="0.9" row="100000" class="fig-fill mt-sm" />
    <PerceptronPlayground src="p14_points" mode="train" run="rescaled" :pass="0" row="100000" class="fig-fill mt-sm" />

  Props
    src      the data file: rows, signal, background, classes; x1, x2 { axis,
             unit, shown [from, to] }; range { w1, w2, b: [min, max, the
             slider's step] }; presets [{ id, label, w1, w2, b, right }];
             drawn { EventId, x1_MeV, x2_MeV, signal } (the rows drawn); all
             { x1_gaps_leb128, x2_u24le, signal_bits } (every row, packed)
    w1, w2, b   the neuron shown first
    row      the EventId of the row pushed through the score at the opening
             (one of the drawn rows)
    mode     'hand' (the default: the weights by hand, all the above) or
             'train' (the weights from the file's recorded trainings; w1, w2
             and b are not read). A prop, not a part of the state.
    run      train: the id of the run shown first (the file's first run when
             left out)
    pass     train: the pass shown first (the nearest recorded one)
    instruction, syncId

  The data file in train mode: training { runs [{ id, label, eta, passes,
  states [{ pass, w1, w2, b, loss, right }] }] }: the states of a training at
  chosen passes, w1 and w2 per GeV and b as the sliders have them, loss the
  mean loss and right the rows right over every training row.

  u = w₁ x₁ + w₂ x₂ + b, x in the file's unit; the neuron says the second
  class ("signal") when u > 0, so its boundary is the line u = 0 and the
  tinted side is "signal". The rows right are counted over every row of the
  file, not over the drawn ones, and in whole numbers: w₁ and w₂ in units of
  0.0001, b in units of 0.001, x in thousandths of its unit (MeV), so the
  count is exact and a row at u = 0 is "background". The sliders move in the
  file's steps; a preset may hold finer numbers. A press on a drawn row
  pushes it through the score.

  Every row: sorted by x₁, then x₂; x₁ as the gap to the row before (LEB128:
  seven bits a byte, low bits first, the eighth bit says "more"), x₂ as three
  bytes (low first), the labels as bits (low first), each in base64. They
  are unpacked once per file. At each preset the count made here is compared
  with the file's (an error in the console on a difference).

  Train mode shows, at the left, the same rows, tinted side and line, drawn
  from the weights of the recorded state as stored (floating point); at the
  right, the mean loss against the pass for every run of the file, the run
  shown strong in --c4, the other dashed in --c6, the state shown as a point. The pass is
  on a logarithmic axis; pass 0 has no logarithm and stands half a decade
  left of pass 1, past a break in the axis. Controls: the runs as buttons (a
  run opens at its pass 0), a slider over the recorded states (its line
  prints the run's step size and "k of N", the pass and the run's last
  one), "play" (usePlay.js: the passes on a logarithmic clock, so the point
  moves evenly along the axis; the state shown is the last recorded one not
  after the count), reset. A press or a drag on the right plot goes to the
  nearest recorded pass. The three weight sliders and the presets are not
  shown. Readout: w₁ and w₂ (four significant digits), b (three decimals),
  the mean loss (four decimals), the rows right as the file holds them (not
  counted here: the whole-number count would round the weights), "no line"
  when u = 0 does not cross the frame, and the chosen row's u with these
  weights (without its three terms: rounded one by one they would not add
  up to the rounded u at most passes). The side column is 17rem wide, its
  labels short: the values' column must hold "−0.03015, −0.00001732". The
  state is { run, pass, row }.

  Colours: signal --c1, background --c2, the neuron's line and its loss --c4,
  the row read out and the state on the loss --c3.

  Numbers checked (data2027/p14_points.json; p14.json playground_presets,
  playground_row100000_u, row100000_by_rule)
    cut at 30 GeV (−0.03, 0, 0.9): 174 402 right, 69.8%; row 100000:
      −1.550 + 0.000 + 0.900 = −0.650
    by hand (−0.03, 0.04, −0.9): 180 403, 72.2%; row 100000: −1.550 + 1.306
      − 0.900 = −1.144
    doubled (−0.06, 0.08, −1.8): 180 403, the same line; u = −2.288
    trained (−0.0257, 0.0201, −0.316): 178 914, 71.6%; u = −0.988
    always background (0, 0, −1): 164 333, 65.7%; u = −1.000
    row 100000: x₁ = 51.655, x₂ = 32.638 GeV, signal; every preset says
      background for it

  Numbers checked, train mode (data2027/p14_points.json training; p14.json
  train2_loss_by_pass, train_gev_loss, train2_weights_per_gev_3000,
  playground_training_ends, _rescaled_pass1, _rescaled_pass100,
  _gev_pass100): w₁, w₂; b; mean loss; rows right; u of row 100000
    rescaled (η = 0.5), pass 0 of 3000: 0, 0; 0; 0.6931; 164 333, 65.7%;
      no line; u = 0 (b and u print 0 as the weights do)
    pass 1: −0.002359, 0.002491; −0.059; 0.6628; 179 629, 71.9%; u = −0.099
    pass 100: −0.02558, 0.02016; −0.319; 0.5527; 178 946, 71.6%; u = −0.982
    pass 3000: −0.02566, 0.02014; −0.316; 0.5527; 178 924, 71.6%; u = −0.984
      (the preset "trained" holds these weights rounded: 178 914, u = −0.988;
      shown at the last pass: "rows right, unrounded" 178 924 and "as printed" 178 914)
    in GeV (η = 0.0001), pass 0 of 20 000: −0.03000, 0; 0.900; 0.5759;
      174 402, 69.8%; u = −0.650
    pass 1: −0.03015, −0.00001732; 0.900; 0.5757; 174 442, 69.8%; u = −0.658
    pass 100: −0.03456, 0.002398; 0.900; 0.5721; 175 175, 70.1%; u = −0.807
    pass 20 000: −0.03516, 0.004400; 0.838; 0.5701; 175 582, 70.2%;
      u = −0.834
    the loss axis: 0.54 to 0.70 (the losses lie between 0.5527 and 0.6931)
-->
<script>
// Module scope: a file is unpacked once, whatever number of windows and slides show it.
const unpacked = new WeakMap()
function bytesOf(b64) {
  const s = atob(b64)
  const out = new Uint8Array(s.length)
  for (let k = 0; k < s.length; k++) out[k] = s.charCodeAt(k)
  return out
}
function unpack(d) {
  if (unpacked.has(d)) return unpacked.get(d)
  const n = d.rows
  const x1 = new Float64Array(n)
  const x2 = new Float64Array(n)
  const y = new Uint8Array(n)
  const gaps = bytesOf(d.all.x1_gaps_leb128)
  const b2 = bytesOf(d.all.x2_u24le)
  const bits = bytesOf(d.all.signal_bits)
  let at = 0
  let x = 0
  for (let k = 0; k < n; k++) {
    let gap = 0
    let shift = 1
    for (;;) {
      const byte = gaps[at++]
      gap += (byte & 0x7f) * shift
      if (byte < 0x80) break
      shift *= 128
    }
    x += gap
    x1[k] = x
    x2[k] = b2[3 * k] + 256 * b2[3 * k + 1] + 65536 * b2[3 * k + 2]
    y[k] = (bits[k >> 3] >> (k & 7)) & 1
  }
  const all = { n, x1, x2, y }
  unpacked.set(d, all)
  return all
}
</script>

<script setup>
import { computed, watchEffect } from 'vue'
import DemoFrame from 'slidev-addon-course/components/demo/DemoFrame.vue'
import DemoPlot from 'slidev-addon-course/components/demo/DemoPlot.vue'
import DemoAxes from 'slidev-addon-course/components/demo/DemoAxes.vue'
import DemoSlider from 'slidev-addon-course/components/demo/DemoSlider.vue'
import DemoButtons from 'slidev-addon-course/components/demo/DemoButtons.vue'
import DemoReadout from 'slidev-addon-course/components/demo/DemoReadout.vue'
import { useData } from 'slidev-addon-course/demo/useData.js'
import { useDemoSync } from 'slidev-addon-course/demo/useDemoSync.js'
import { TICK, useAxis, usePlotBox } from 'slidev-addon-course/demo/useAxis.js'
import { usePlay } from 'slidev-addon-course/demo/usePlay.js'
import { fmt, pow10 } from 'slidev-addon-course/demo/fmt.js'

const props = defineProps({
  src: { type: String, required: true },
  w1: { type: Number, default: 0 },
  w2: { type: Number, default: 0 },
  b: { type: Number, default: 0 },
  row: { type: [String, Number], default: '' },
  mode: { type: String, default: 'hand' },            // 'hand' | 'train'
  run: { type: String, default: '' },                 // train: the run shown first (the file's first run when left out)
  pass: { type: Number, default: 0 },                 // train: the pass shown first (the nearest recorded one)
  instruction: {
    type: String,
    default: (p) => (p.mode === 'train' ? 'Press play, then in GeV and play again. Click a row.' : 'Move a weight or press a preset. Click a row.'),
  },
  syncId: { type: String, default: '' },
})
const train = props.mode === 'train'

const data = useData(() => props.src)
const ready = computed(() => (train ? !!(data.value?.drawn && data.value?.training?.runs?.length) : !!data.value?.all))
const state = useDemoSync(`PerceptronPlayground${props.syncId}`, train
  ? { run: props.run, pass: props.pass, row: Number(props.row) || 0 }
  : { w1: props.w1, w2: props.w2, b: props.b, row: Number(props.row) || 0 })
const all = computed(() => unpack(data.value))

// ---- train mode: the recorded states of the file's runs --------------------------------------------
const runs = computed(() => data.value?.training?.runs ?? [])
const run = computed(() => runs.value.find((r) => r.id === state.run) ?? runs.value[0] ?? null)
const lastPass = computed(() => run.value?.states[run.value.states.length - 1].pass ?? 0)
// the recorded state nearest to a pass (the earlier one of two equally near), and the last one not after it
function nearestAt(states, pass) {
  let best = 0
  for (let k = 1; k < states.length; k++) if (Math.abs(states[k].pass - pass) < Math.abs(states[best].pass - pass)) best = k
  return best
}
function lastAt(states, pass) {
  let k = 0
  while (k + 1 < states.length && states[k + 1].pass <= pass) k++
  return k
}
const at = computed(() => (run.value ? nearestAt(run.value.states, state.pass) : 0))
const cur = computed(() => run.value?.states[at.value] ?? null)
// the weights drawn and read out: the sliders', or the recorded state's as stored
const wNow = computed(() => (train
  ? { w1: cur.value?.w1 ?? 0, w2: cur.value?.w2 ?? 0, b: cur.value?.b ?? 0 }
  : { w1: state.w1, w2: state.w2, b: state.b }))

// ---- the neuron in whole numbers: w in units of 0.0001, b in units of 0.001, x in thousandths -------
const W = computed(() => ({ a: Math.round(state.w1 * 1e4), b: Math.round(state.w2 * 1e4), c: Math.round(state.b * 1e3) }))
function rowsRight(a, b, c) {
  const { n, x1, x2, y } = all.value
  const c4 = c * 1e4
  let right = 0
  for (let k = 0; k < n; k++) if ((a * x1[k] + b * x2[k] + c4 > 0) === (y[k] === 1)) right++
  return right
}
const right = computed(() => rowsRight(W.value.a, W.value.b, W.value.c))
watchEffect(() => {
  if (!ready.value || train) return
  for (const p of data.value.presets) {
    const mine = rowsRight(Math.round(p.w1 * 1e4), Math.round(p.w2 * 1e4), Math.round(p.b * 1e3))
    if (mine !== p.right) console.error(`[PerceptronPlayground] preset ${p.id}: ${mine} rows right counted, ${p.right} in ${props.src}.json`)
  }
})
const pct = (n, of) => fmt(Number(((100 * n) / of).toPrecision(12)), { digits: 1, unit: '%' })

// ---- the drawn rows -------------------------------------------------------------------------------
const box = usePlotBox()
const ax = useAxis(() => {
  if (!ready.value) return { x: { min: 0, max: 1 }, y: { min: 0, max: 1 } }
  const d = data.value
  return {
    x: { min: d.x1.shown[0], max: d.x1.shown[1], step: 50, minor: 5, label: d.x1.axis },
    y: { min: d.x2.shown[0], max: d.x2.shown[1], step: 20, minor: 2, label: d.x2.axis },
    margin: { t: train ? 48 : 30 },
  }
}, box)
const inFrame = (x, y) => {
  const d = data.value
  return x >= d.x1.shown[0] && x <= d.x1.shown[1] && y >= d.x2.shown[0] && y <= d.x2.shown[1]
}
const dots = computed(() => {
  const A = ax.value
  if (!A.ready || !ready.value) return null
  const d = data.value.drawn
  const paths = ['', '']
  let beyond = 0
  const r = 2.1
  for (let k = 0; k < d.EventId.length; k++) {
    const x = d.x1_MeV[k] / 1000
    const y = d.x2_MeV[k] / 1000
    if (!inFrame(x, y)) { beyond++; continue }
    paths[d.signal[k]] += `M${(A.x(x) - r).toFixed(1)} ${A.y(y).toFixed(1)}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0`
  }
  return { paths, beyond, drawn: d.EventId.length }
})

// the side u > 0 of the frame, and the line u = 0 inside it
const uAt = (x, y) => wNow.value.w1 * x + wNow.value.w2 * y + wNow.value.b
const corners = computed(() => {
  const d = data.value
  const [x0, x1] = d.x1.shown
  const [y0, y1] = d.x2.shown
  return [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
})
const side = computed(() => {
  const A = ax.value
  const out = []
  const cut = []
  const c = corners.value
  for (let k = 0; k < 4; k++) {
    const P = c[k]
    const Q = c[(k + 1) % 4]
    const up = uAt(...P)
    const uq = uAt(...Q)
    if (up > 0) out.push(P)
    if ((up > 0) !== (uq > 0)) {
      const t = up / (up - uq)
      const X = [P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1])]
      out.push(X)
      cut.push(X)
    }
  }
  const px = ([x, y]) => `${A.x(x).toFixed(1)} ${A.y(y).toFixed(1)}`
  return {
    region: out.length >= 3 ? `M${out.map(px).join('L')}Z` : '',
    line: cut.length === 2 ? `M${px(cut[0])}L${px(cut[1])}` : '',
  }
})

// ---- the row pushed through -------------------------------------------------------------------------
const chosen = computed(() => {
  const d = data.value.drawn
  const k = d.EventId.indexOf(state.row)
  if (k < 0) return null
  const x1 = d.x1_MeV[k]
  const x2 = d.x2_MeV[k]
  if (train) {                                      // the state's weights as stored, in floating point
    const w = wNow.value
    const p1 = (w.w1 * x1) / 1000
    const p2 = (w.w2 * x2) / 1000
    const u = p1 + p2 + w.b
    return { id: d.EventId[k], x1: x1 / 1000, x2: x2 / 1000, label: d.signal[k], p1, p2, u, says: u > 0 ? 1 : 0, shown: inFrame(x1 / 1000, x2 / 1000) }
  }
  const { a, b, c } = W.value
  const u = (a * x1 + b * x2 + c * 1e4) / 1e7
  return {
    id: d.EventId[k], x1: x1 / 1000, x2: x2 / 1000, label: d.signal[k],
    p1: (a * x1) / 1e7, p2: (b * x2) / 1e7, u, says: u > 0 ? 1 : 0,
    shown: inFrame(x1 / 1000, x2 / 1000),
  }
})
const ring = computed(() => (chosen.value?.shown ? { x: ax.value.x(chosen.value.x1), y: ax.value.y(chosen.value.x2) } : null))
function pick(p) {
  const A = ax.value
  const d = data.value.drawn
  let best = -1
  let near = 18 * 18
  for (let k = 0; k < d.EventId.length; k++) {
    const dx = A.x(d.x1_MeV[k] / 1000) - p.x
    const dy = A.y(d.x2_MeV[k] / 1000) - p.y
    const dist = dx * dx + dy * dy
    if (dist < near) { near = dist; best = k }
  }
  if (best >= 0) state.row = d.EventId[best]
}

// ---- train mode: the mean loss against the pass ------------------------------------------------------
// Across: log10 of the pass; pass 0 has no logarithm and stands half a decade left of pass 1, past a
// break in the axis.
const T0 = -0.5
const tOf = (pass) => (pass > 0 ? Math.log10(pass) : T0)
const boxLoss = usePlotBox()
const lossSpan = computed(() => {
  let lo = Infinity
  let hi = -Infinity
  let top = 1
  for (const r of runs.value) for (const s of r.states) { lo = Math.min(lo, s.loss); hi = Math.max(hi, s.loss); top = Math.max(top, s.pass) }
  const decades = Math.floor(Math.log10(top) + 1e-9)
  return {
    lo: Number((Math.floor((lo - 0.004) * 100) / 100).toPrecision(12)),
    hi: Number((Math.ceil((hi + 0.002) * 100) / 100).toPrecision(12)),
    tMax: Math.log10(top) + 0.2,
    decades,
    ticks: [T0, ...Array.from({ length: decades + 1 }, (_, k) => k)],
  }
})
const axLoss = useAxis(() => {
  if (!train || !ready.value) return { x: { min: 0, max: 1 }, y: { min: 0, max: 1 } }
  const S = lossSpan.value
  return {
    x: { min: T0 - 0.3, max: S.tMax, ticks: S.ticks, format: (v) => (v < 0 ? '0' : pow10(Math.round(v))), label: 'pass' },
    y: { min: S.lo, max: S.hi, step: 0.05, minor: 5, digits: 2, label: 'mean loss' },
    margin: { t: 48 },
  }
}, boxLoss)
const passX = (pass) => axLoss.value.x(tOf(pass))
const loss = computed(() => {
  const A = axLoss.value
  if (!train || !A.ready || !ready.value || !cur.value) return null
  const S = lossSpan.value
  const traces = runs.value.map((r) => ({
    id: r.id,
    label: r.label,
    on: r.id === run.value.id,
    d: r.states.map((s, k) => `${k ? 'L' : 'M'}${passX(s.pass).toFixed(1)} ${A.y(s.loss).toFixed(1)}`).join(''),
  }))
  let keyX = A.box.l
  const key = traces.map((t) => {
    const k = { id: t.id, label: t.label, on: t.on, x: keyX }
    keyX += 22 + 6.6 * t.label.length + 14
    return k
  })
  // the minor marks of the logarithmic part: 2 to 9 of each decade
  let minor = ''
  for (let k = 0; k <= S.decades; k++) {
    for (let m = 2; m <= 9; m++) {
      const t = Math.log10(m) + k
      if (t >= S.tMax - 1e-9) break
      const x = A.x(t).toFixed(2)
      minor += `M${x} ${A.box.b}v${-TICK.minor}M${x} ${A.box.t}v${TICK.minor}`
    }
  }
  return {
    traces: [...traces.filter((t) => !t.on), ...traces.filter((t) => t.on)],
    key,
    minor,
    breakX: A.x(T0 / 2),
    dot: { x: passX(cur.value.pass), y: A.y(cur.value.loss) },
  }
})
function pickPass(p) {
  if (!run.value) return
  let best = 0
  let near = Infinity
  run.value.states.forEach((s, k) => {
    const dist = Math.abs(passX(s.pass) - p.x)
    if (dist < near) { near = dist; best = k }
  })
  play.stop()
  state.pass = run.value.states[best].pass
}

// ---- train mode: the controls ---------------------------------------------------------------------------
// "play" counts the passes on a logarithmic clock, so the point moves evenly along the logarithmic axis;
// the state shown is the last recorded one not after the count.
const play = usePlay({
  max: () => lastPass.value,
  get: () => cur.value?.pass ?? 0,
  set: (n) => { if (run.value) state.pass = run.value.states[lastAt(run.value.states, n)].pass },
})
const stateAt = computed({
  get: () => at.value,
  set: (k) => { play.stop(); state.pass = run.value.states[k].pass },
})
const runButtons = computed(() => runs.value.map((r) => ({ id: r.id, label: r.label })))
function setRun(id) {
  play.stop()
  if (id === run.value?.id) return
  Object.assign(state, { run: id, pass: 0 })        // a run opens at its start
}
const playButtons = computed(() => [{ id: 'play', label: play.on.value ? 'pause' : 'play' }])
function resetTrain() { play.stop(); state.$reset() }

// ---- controls and readout ---------------------------------------------------------------------------
const three = (v) => fmt(Math.abs(v) < 5e-7 ? 0 : v, { digits: 3 })
const signed = (v) => (v < 0 ? `− ${three(-v)}` : `+ ${three(v)}`)
const presets = computed(() => (data.value?.presets ?? []).map((p) => ({ id: p.id, label: p.label })))
const near = (a, b) => Math.abs(a - b) < 1e-9
const activePreset = computed(() => data.value?.presets.find((p) => near(p.w1, state.w1) && near(p.w2, state.w2) && near(p.b, state.b))?.id ?? null)
function press(id) {
  const p = data.value.presets.find((q) => q.id === id)
  if (p) Object.assign(state, { w1: p.w1, w2: p.w2, b: p.b })
}
const readout = computed(() => {
  const d = data.value
  const rows = [
    { label: 'rows right', value: `${fmt(right.value)} · ${pct(right.value, d.rows)}`, tone: 'accent' },
  ]
  const r = chosen.value
  if (r) {
    rows.push({ wide: `row ${r.id}, ${d.classes[r.label]}: ${three(r.x1)}, ${three(r.x2)}`, tone: 'dim' })
    rows.push({ wide: `*w*_1 *x*_1 = ${fmt(state.w1)} × ${three(r.x1)} = ${three(r.p1)}` })
    rows.push({ wide: `*w*_2 *x*_2 = ${fmt(state.w2)} × ${three(r.x2)} = ${three(r.p2)}` })
    rows.push({ wide: `*u* = ${three(r.p1)} ${signed(r.p2)} ${signed(state.b)} = ${three(r.u)}`, tone: 'read' })
    rows.push({ wide: `${r.u > 0 ? '*u* > 0' : '*u* ≤ 0'}: the neuron says ${d.classes[r.says]}`, tone: 'dim' })
  }
  return rows
})
const label = computed(() => (ready.value ? `${fmt(data.value.drawn.EventId.length)} rows by the two columns, coloured by label; the line where the score is zero; ${fmt(train ? cur.value.right : right.value)} of ${fmt(data.value.rows)} rows right` : ''))

// train mode: the state's weights, its mean loss and rows right as the file holds them, and the row's
// score with these weights. The labels stay short: the column of the values must hold two weights
// of four significant digits ("−0.03015, −0.00001732"). The pass is printed at the slider (its three terms are not printed: rounded one by one to three
// decimals they would not add up to the rounded score at most passes)
const weight = (v) => (v === 0 ? '0' : fmt(v, { sig: 4 }))
const weight3 = (v) => (v === 0 ? '0' : fmt(v, { digits: 3 }))   // b: three decimals, and 0 printed as the weights print it
const trainReadout = computed(() => {
  const d = data.value
  const s = cur.value
  if (!s) return []
  const rows = [
    { label: '*w*_1, *w*_2', value: `${weight(s.w1)}, ${weight(s.w2)}` },
    { label: '*b*', value: weight3(s.b) },
    { label: 'mean loss', value: fmt(s.loss, { digits: 4 }) },
    { label: 'rows right', value: `${fmt(s.right)} · ${pct(s.right, d.rows)}`, tone: 'accent' },
  ]
  // the last state of a run that a preset prints rounded ("trained"): that preset's count beside it, so the two
  // neighbouring numbers (178 924 unrounded, 178 914 as printed) are both on the slide
  const last = run.value.states[run.value.states.length - 1]
  const printed = s === last ? d.presets.find((p) => p.id === 'trained' && Math.abs(p.w1 - s.w1) < 5e-5 && Math.abs(p.w2 - s.w2) < 5e-5 && Math.abs(p.b - s.b) < 5e-4) : null
  if (printed) {
    rows[3].label = 'rows right, unrounded'
    rows.splice(4, 0, { label: 'as printed', value: fmt(printed.right), tone: 'dim' })
  }
  if (!side.value.line) rows.push({ wide: s.w1 === 0 && s.w2 === 0 ? `no line: *u* = ${weight3(s.b)} on every row` : 'no line inside the frame', tone: 'dim' })
  const r = chosen.value
  if (r) {
    rows.push({ wide: `row ${r.id}, ${d.classes[r.label]}: ${three(r.x1)}, ${three(r.x2)}`, tone: 'dim' })
    rows.push({ label: '*u*', value: weight3(r.u), tone: 'read' })
    rows.push({ wide: `${r.u > 0 ? '*u* > 0' : '*u* ≤ 0'}: the neuron says ${d.classes[r.says]}`, tone: 'dim' })
  }
  return rows
})
const lossLabel = computed(() => (train && ready.value && cur.value ? `the mean loss over ${fmt(data.value.rows)} rows against the pass, on a logarithmic axis, for ${runs.value.map((r) => r.label).join(' and ')}; ${run.value.label}, pass ${fmt(cur.value.pass)}: ${fmt(cur.value.loss, { digits: 4 })}` : ''))
</script>

<template>
  <DemoFrame class="ppg" :ready="ready" :side="train ? '17rem' : '19rem'" :cols="train ? '1.3fr 1fr' : ''" :instruction="instruction">
    <template #plot>
      <DemoPlot v-slot="{ id }" :box="box" :label="label" interactive @press="pick">
        <template v-if="ax.ready && ready && dots">
          <g :clip-path="`url(#${id})`">
            <path v-if="side.region" class="ppg-side" :d="side.region" />
            <path class="ppg-dots ppg-bkg" :d="dots.paths[0]" />
            <path class="ppg-dots ppg-sig" :d="dots.paths[1]" />
            <path v-if="side.line" class="ppg-line" :d="side.line" />
          </g>
          <!-- the key, above the frame -->
          <circle class="ppg-sig" :cx="ax.box.l + 6" cy="14" r="4.5" />
          <text class="dm-text" :x="ax.box.l + 16" y="18.5">{{ data.classes[1] }}</text>
          <circle class="ppg-bkg" :cx="ax.box.l + 72" cy="14" r="4.5" />
          <text class="dm-text" :x="ax.box.l + 82" y="18.5">{{ data.classes[0] }}</text>
          <rect class="ppg-side ppg-side-key" :x="ax.box.l + (train ? 160 : 172)" y="7" width="20" height="14" />
          <text class="dm-text" :x="ax.box.l + (train ? 187 : 199)" y="18.5"><tspan font-style="italic">u</tspan> &gt; 0</text>
          <text class="dm-text-dim" :x="train ? ax.box.l : ax.box.r" :y="train ? 36.5 : 18.5" :text-anchor="train ? 'start' : 'end'">{{ fmt(dots.drawn) }} rows drawn, {{ fmt(dots.beyond) }} beyond the frame</text>
        </template>
        <DemoAxes :axis="ax" :clip="id" />
        <g v-if="ax.ready && ring" class="ppg-ring">
          <line :x1="ring.x" :x2="ring.x" :y1="ring.y + 9" :y2="ax.box.b" />
          <line :x1="ax.box.l" :x2="ring.x - 9" :y1="ring.y" :y2="ring.y" />
          <circle :cx="ring.x" :cy="ring.y" r="8" />
        </g>
      </DemoPlot>
      <!-- train mode: the mean loss against the pass, both runs -->
      <DemoPlot v-if="train" v-slot="{ id }" :box="boxLoss" :label="lossLabel" interactive @press="pickPass" @drag="pickPass">
        <template v-if="axLoss.ready && loss">
          <g :clip-path="`url(#${id})`">
            <path v-for="t in loss.traces" :key="t.id" class="ppg-trace" :class="{ on: t.on }" :d="t.d" />
          </g>
          <!-- the key, above the frame -->
          <template v-for="k in loss.key" :key="k.id">
            <line class="ppg-trace" :class="{ on: k.on }" :x1="k.x + 1" :x2="k.x + 17" y1="14" y2="14" />
            <text :class="k.on ? 'dm-text' : 'dm-text-dim'" :x="k.x + 22" y="18.5">{{ k.label }}</text>
          </template>
          <text class="dm-text-dim" :x="axLoss.box.l" y="36.5">all {{ fmt(data.rows) }} training rows</text>
        </template>
        <DemoAxes :axis="axLoss" :clip="id" />
        <g v-if="axLoss.ready && loss">
          <path class="ixf-minor" :d="loss.minor" />
          <g class="ppg-break" :transform="`translate(${loss.breakX.toFixed(1)} ${axLoss.box.b})`">
            <line class="ppg-break-gap" x1="-3" x2="3" y1="0" y2="0" />
            <line x1="-5" x2="-1" y1="4" y2="-4" />
            <line x1="1" x2="5" y1="4" y2="-4" />
          </g>
          <g class="ppg-ring">
            <line :x1="loss.dot.x" :x2="loss.dot.x" :y1="loss.dot.y + 6" :y2="axLoss.box.b" />
            <line :x1="axLoss.box.l" :x2="loss.dot.x - 6" :y1="loss.dot.y" :y2="loss.dot.y" />
          </g>
          <circle class="ppg-now" :cx="loss.dot.x" :cy="loss.dot.y" r="5" />
        </g>
      </DemoPlot>
    </template>

    <template #controls>
      <template v-if="!train">
        <template v-if="ready">
          <DemoSlider v-model="state.w1" label="*w*_1" :min="data.range.w1[0]" :max="data.range.w1[1]" :step="data.range.w1[2]" />
          <DemoSlider v-model="state.w2" label="*w*_2" :min="data.range.w2[0]" :max="data.range.w2[1]" :step="data.range.w2[2]" />
          <DemoSlider v-model="state.b" label="*b*" :min="data.range.b[0]" :max="data.range.b[1]" :step="data.range.b[2]" />
        </template>
        <DemoButtons :buttons="presets" :active="activePreset" reset @press="press" @reset="state.$reset()" />
      </template>
      <template v-else-if="ready && run">
        <DemoButtons :buttons="runButtons" :active="run.id" @press="setRun" />
        <DemoSlider v-model="stateAt" :label="`pass (*η* = ${fmt(run.eta)})`" :min="0" :max="run.states.length - 1" :step="1" :text="`${fmt(cur.pass)} of ${fmt(lastPass)}`" />
        <DemoButtons :buttons="playButtons" :active="play.on.value ? 'play' : null" reset @press="play.toggle()" @reset="resetTrain" />
      </template>
    </template>

    <template #readout>
      <DemoReadout v-if="ready" :rows="train ? trainReadout : readout" />
    </template>
  </DemoFrame>
</template>

<style scoped>
.ppg-dots { stroke: none; opacity: 0.8; }
.ppg-sig { fill: var(--demo-c1); }
.ppg-bkg { fill: var(--demo-c2); }
.ppg-side { fill: color-mix(in srgb, var(--fg) 9%, transparent); stroke: none; }
.ppg-side-key { stroke: var(--hair-strong); stroke-width: 1; }
.ppg-line { fill: none; stroke: var(--demo-c4); stroke-width: 2.6; stroke-linecap: round; }
.ppg-ring circle { fill: none; stroke: var(--demo-c3); stroke-width: 2; }
.ppg-ring line { stroke: var(--demo-c3); stroke-width: 1; stroke-dasharray: 3 3; }
.ppg-trace { fill: none; stroke: var(--demo-c6); stroke-width: 1.8; stroke-dasharray: 5 4; stroke-linecap: round; stroke-linejoin: round; opacity: 0.85; }
.ppg-trace.on { stroke: var(--demo-c4); stroke-width: 2.6; stroke-dasharray: none; opacity: 1; }
.ppg-now { fill: var(--demo-c3); stroke: var(--bg); stroke-width: 1.5; }
.ppg-break line { stroke: var(--fg); stroke-width: 1; }
.ppg-break .ppg-break-gap { stroke: var(--bg); stroke-width: 3; }
.ppg :deep(.demo-tone-read) { color: var(--demo-c3); }
.ppg :deep(.demo-controls) { gap: 0.3rem; }
</style>
