/**
 * fit.ts — the text size of each slide of a 2027 deck.
 *
 * A slide has a title and, under it, cards, a table, a formula or a few
 * lines. Set at one size, a table of three rows sits in the top-left corner
 * of an empty slide and a table of twelve rows runs off it. Here each slide
 * gets a factor `--fit` (styles/course-2027.css multiplies the text size by
 * it), the largest between MIN and MAX at which
 *
 *   - nothing passes the slide's padding at the bottom or the sides,
 *   - no card, grid cell or code block is narrower or lower than what it holds,
 *   - no step of a stepped formula leaves its column or lies on its
 *     neighbour (the test of scripts/check-slides.mjs),
 *   - no picture or demo is smaller than it is at factor 1,
 *
 * in steps of STEP, and at which a column of text keeps a measure of at
 * least MEASURE em (about eighteen characters a line: three cards side by side
 * are not blown up until each holds two words a line). A box that is wider
 * than its place even at MIN (a row of a file shown as it is, cut at the
 * slide's edge) is left out of the test. The room that is left (a slide of
 * one line at MAX) is shared out by `--fit-lead`: a part above the content,
 * the rest below.
 *
 * A slide whose figure or demo takes the height left (`class: fill`,
 * `class: demo`) is not enlarged, since larger text would take the height
 * from the figure; its text is only reduced when it does not fit. The text
 * column beside such a figure (a cell of a `fig-fill` grid) is fitted to its
 * cell on its own. A quiz slide is enlarged up to MAX_QUIZ with its question
 * kept at the top, and the room left goes into the rows of its answers. Cover, section, quote and video slides are left alone.
 *
 * It measures; it sets two custom properties on the slide (and `data-fit` and
 * `--fit` on a fitted cell) and nothing else. It runs when a slide is put
 * into the page or shown, when a picture or a font arrives and when the
 * content changes its size. Without it every slide is drawn at factor 1.
 */

const MIN = 0.85
const MAX = 1.6
const MAX_CELL = 1.4
const STEP = 0.05
const LEAD_SHARE = 0.42
const MEASURE = 9.5 // em: the narrowest column of text
const TOL = 1.5 // slide px

type Mode = 'grow' | 'shrink' | 'quiz'
interface Fitted { f: number, mode: Mode }

const fitted = new WeakMap<HTMLElement, Fitted>()
const observed = new WeakSet<Element>()
let resizeObserver: ResizeObserver | null = null
let started = false

const BOXES = '.card, [class*="grid-"] > *, .quick-check-card'
const CODE_MIN = 0.62
const CODE_NEAR = 0.75 // enlarged text is not set beside code reduced below this
const SKIP = '.video-player, video, iframe'
const MAX_QUIZ = 1.4
const QUIZ_PAD = 16 // px: the most a row of answers gains above and below
const FIXED = '.demo-frame, section.x3d, .slidev-monaco-container, .mermaid'

function modeOf(layout: HTMLElement): Mode | null {
  const c = layout.classList
  if (!c.contains('default')) return null
  if (layout.querySelector(SKIP)) return null
  if (layout.querySelector('.mcq-container')) return 'quiz'
  if (c.contains('fill') || c.contains('demo') || layout.querySelector(FIXED)) return 'shrink'
  return 'grow'
}

function visible(el: HTMLElement) {
  return el.offsetHeight > 0 && el.getClientRects().length > 0
}

/** The side cells of a figure's grid: fitted to their own height. */
function sideCells(layout: HTMLElement): HTMLElement[] {
  const cells: HTMLElement[] = []
  for (const grid of layout.querySelectorAll<HTMLElement>(':scope > .fig-fill[class*="grid-"]')) {
    for (const cell of grid.children) {
      if (!(cell instanceof HTMLElement)) continue
      if (cell.matches('img, svg, .demo-frame, .fig, figure') || cell.querySelector('img, svg, .demo-frame, video')) continue
      cells.push(cell)
    }
  }
  return cells
}

/**
 * Code blocks: a line longer than its block is cut at the block's edge, so the
 * slide's code is set smaller (`--code-fit`, down to CODE_MIN) until its
 * longest line fits. One size for all the blocks of a slide. A line that is
 * too long even then stays cut (a row of a file shown as it is).
 */
function fitCode(layout: HTMLElement) {
  const blocks = [...layout.querySelectorAll<HTMLElement>('pre.slidev-code, pre.shiki')].filter((b) => b.clientWidth > 0)
  if (!blocks.length) return
  let cur = 1
  layout.style.setProperty('--code-fit', '1')
  // the block's padding is in em of its own text, so one division is not exact: repeat
  for (let i = 0; i < 5 && cur > CODE_MIN; i++) {
    let ratio = 1
    for (const b of blocks) {
      if (b.scrollWidth <= b.clientWidth + 1) continue
      const cs = getComputedStyle(b)
      const pad = parseFloat(cs.paddingLeft) + parseFloat(cs.paddingRight)
      ratio = Math.min(ratio, (b.clientWidth - pad) / (b.scrollWidth - parseFloat(cs.paddingLeft)))
    }
    if (ratio >= 1) break
    cur = Math.max(CODE_MIN, Math.floor(cur * ratio * 50) / 50)
    layout.style.setProperty('--code-fit', cur.toFixed(2))
  }
}

/** Stepped formulas, as scripts/check-slides.mjs measures them. */
function formulasFit(root: HTMLElement, layout: HTMLElement, scale: number) {
  const steps = root.querySelectorAll<HTMLElement>('.fs')
  if (!steps.length) return true
  const near = [...layout.querySelectorAll<HTMLElement>('img, table, pre, .card, .demo-frame')]
    .filter((x) => x.getClientRects().length && !x.querySelector('.fs') && !x.closest('.fs'))
  for (const f of steps) {
    const par = f.parentElement!.getBoundingClientRect()
    for (const line of f.querySelectorAll<HTMLElement>('.fs-lhs, .fs-rhs, .fs-tok')) {
      const r = line.getBoundingClientRect()
      if (!r.width) continue
      if (Math.max(par.left - r.left, r.right - par.right) > TOL * scale) return false
      for (const x of near) {
        const c = x.getBoundingClientRect()
        const w = Math.min(r.right, c.right) - Math.max(r.left, c.left)
        const h = Math.min(r.bottom, c.bottom) - Math.max(r.top, c.top)
        if (w > TOL * scale && h > 4 * scale) return false
      }
    }
  }
  return true
}

/** Boxes that are wider than their place at any size: shown cut on purpose. */
let ignored = new Set<Element>()

function boxesOf(root: HTMLElement) {
  const boxes = [...root.querySelectorAll<HTMLElement>(BOXES)]
  if (root.matches(BOXES)) boxes.push(root)
  return boxes.filter((b) => !b.matches('img, svg, .data-card-row') && b.clientWidth > 0)
}

/** Stepped formulas: tested for their width only. */
function formulasOf(root: HTMLElement) {
  return [...root.querySelectorAll<HTMLElement>('.fs')].filter((b) => b.clientWidth > 0)
}

function tooWide(root: HTMLElement) {
  const wide = [...boxesOf(root), ...formulasOf(root)].filter((b) => b.scrollWidth > b.clientWidth + 1)
  // a box inside a too-wide box is too wide because of it
  return new Set<Element>(wide.flatMap((b) => { const up: Element[] = []; for (let e: Element | null = b; e && e !== root.parentElement; e = e.parentElement) up.push(e); return up }))
}

function boxesFit(root: HTMLElement) {
  for (const b of boxesOf(root)) {
    if (!ignored.has(b) && b.scrollWidth > b.clientWidth + 1) return false
    if (b.scrollHeight > b.clientHeight + 2) return false
  }
  for (const b of formulasOf(root)) {
    if (!ignored.has(b) && b.scrollWidth > b.clientWidth + 1) return false
  }
  for (const k of root.querySelectorAll<HTMLElement>('.katex-display > .katex')) {
    const r = k.getBoundingClientRect()
    const p = k.parentElement!.getBoundingClientRect()
    if (r.left < p.left - 1 || r.right > p.right + 1) return false
  }
  return true
}

/**
 * Figures keep their size. In a grid a picture has no width of its own: when
 * the table beside it is set larger, the picture's column gives way and the
 * picture shrinks to a stamp. So the size each picture and demo has at factor
 * 1 is noted, and a factor at which one of them is under KEEP of it does not
 * fit.
 */
const KEEP = 0.95
let figures = new Map<HTMLElement, { w: number, h: number }>()

function noteFigures(layout: HTMLElement) {
  figures = new Map()
  const scale = frameOf(layout).scale
  for (const el of layout.querySelectorAll<HTMLElement>('img, .demo-frame')) {
    const r = el.getBoundingClientRect()
    if (r.width > 0 && r.height > 0) figures.set(el, { w: r.width / scale, h: r.height / scale })
  }
}

function figuresHold(layout: HTMLElement) {
  if (!figures.size) return true
  const scale = frameOf(layout).scale
  for (const [el, at1] of figures) {
    const r = el.getBoundingClientRect()
    if (r.width / scale < at1.w * KEEP - 1 || r.height / scale < at1.h * KEEP - 1) return false
  }
  return true
}

interface Frame { scale: number, left: number, right: number, bottom: number }

function frameOf(layout: HTMLElement): Frame {
  const r = layout.getBoundingClientRect()
  const scale = r.height / layout.offsetHeight || 1
  const cs = getComputedStyle(layout)
  return {
    scale,
    left: r.left + parseFloat(cs.paddingLeft) * scale,
    right: r.right - parseFloat(cs.paddingRight) * scale,
    bottom: r.bottom - parseFloat(cs.paddingBottom) * scale,
  }
}

/** The lowest edge of the slide's own content, in screen px. */
function contentBottom(layout: HTMLElement) {
  let bottom = -Infinity
  for (const c of layout.children) {
    if (!(c instanceof HTMLElement)) continue
    const pos = getComputedStyle(c).position
    if (pos === 'absolute' || pos === 'fixed') continue
    const r = c.getBoundingClientRect()
    if (r.height) bottom = Math.max(bottom, r.bottom)
  }
  return bottom
}

/** Nothing of the slide passes its padding (the boxes inside are not looked at). */
function slideHolds(layout: HTMLElement) {
  const fr = frameOf(layout)
  const tol = TOL * fr.scale
  for (const c of layout.children) {
    if (!(c instanceof HTMLElement)) continue
    const pos = getComputedStyle(c).position
    if (pos === 'absolute' || pos === 'fixed') continue
    const r = c.getBoundingClientRect()
    if (r.height && r.bottom > fr.bottom + tol) return false
  }
  return layout.scrollHeight <= layout.clientHeight + 1
}

function slideFits(layout: HTMLElement) {
  fitCode(layout)
  // a slide is not enlarged for its two lines of text while its code is reduced to fit
  if (Number(layout.style.getPropertyValue('--fit')) > 1 && Number(layout.style.getPropertyValue('--code-fit') || 1) < CODE_NEAR) return false
  const fr = frameOf(layout)
  const tol = TOL * fr.scale
  for (const c of layout.children) {
    if (!(c instanceof HTMLElement)) continue
    const pos = getComputedStyle(c).position
    if (pos === 'absolute' || pos === 'fixed') continue
    const r = c.getBoundingClientRect()
    if (!r.height) continue
    if (r.bottom > fr.bottom + tol) return false
    if (!ignored.has(c) && (r.right > fr.right + tol || r.left < fr.left - tol)) return false
  }
  // a quiz: the answer's explanation holds its place before an answer is picked
  for (const part of layout.querySelectorAll<HTMLElement>('.mcq-container > *')) {
    if (part.getBoundingClientRect().bottom > fr.bottom + tol) return false
  }
  if (layout.scrollHeight > layout.clientHeight + 1) return false
  if (!ignored.has(layout) && layout.scrollWidth > layout.clientWidth + 1) return false
  if (!figuresHold(layout)) return false
  return boxesFit(layout) && formulasFit(layout, layout, fr.scale)
}

function cellFits(cell: HTMLElement, layout: HTMLElement) {
  if (cell.scrollHeight > cell.clientHeight + 2) return false
  if (!ignored.has(cell) && cell.scrollWidth > cell.clientWidth + 1) return false
  // a cell that grows with its text pushes the slide's foot down
  if (!slideHolds(layout) || !figuresHold(layout)) return false
  const fr = frameOf(layout)
  return boxesFit(cell) && formulasFit(cell, layout, fr.scale)
}

const snap = (f: number) => Math.max(MIN, Math.floor((f + 1e-6) / STEP) * STEP)

/** The largest factor at which every column of text keeps its measure (never under 1). */
function measureCap(root: HTMLElement, hi: number) {
  let cap = hi
  const base = parseFloat(getComputedStyle(root).fontSize) || 18
  const columns = [...root.querySelectorAll<HTMLElement>('.card, [class*="grid-"] > *')]
  if (root.matches('.card, [class*="grid-"] > *')) columns.push(root)
  for (const b of columns) {
    if (b.matches('img, svg, .demo-frame, .fig') || !b.clientWidth) continue
    if (!b.matches('.card') && b.querySelector('.card, img, svg')) continue
    if (!(b.innerText || '').trim()) continue
    const cs = getComputedStyle(b)
    const width = b.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight)
    cap = Math.min(cap, width / (base * MEASURE))
  }
  return Math.max(1, snap(cap))
}

/** The largest factor in [lo, hi] at which `fits` holds; `lo` if none does. */
function search(set: (f: number) => void, fits: () => boolean, lo: number, hi: number, root?: HTMLElement) {
  if (root) {
    set(lo)
    ignored = tooWide(root)
  }
  set(hi)
  if (fits()) return hi
  set(lo)
  if (!fits()) return lo
  let a = lo
  let b = hi
  for (let i = 0; i < 7 && b - a > STEP / 2; i++) {
    const m = (a + b) / 2
    set(m)
    if (fits()) a = m
    else b = m
  }
  let f = snap(a)
  set(f)
  // wrapping is not monotonic: step down until it holds, then up while it still does
  while (f > lo && !fits()) { f = Math.max(lo, f - STEP); set(f) }
  while (f + STEP <= hi + 1e-6) {
    set(f + STEP)
    if (!fits()) { set(f); fits(); break }
    f += STEP
  }
  return f
}

function fitCell(cell: HTMLElement, layout: HTMLElement) {
  cell.dataset.fit = ''
  const set = (f: number) => cell.style.setProperty('--fit', f.toFixed(3))
  search(set, () => cellFits(cell, layout), MIN, measureCap(cell, MAX_CELL), cell)
}

function fitSlide(layout: HTMLElement) {
  const mode = modeOf(layout)
  if (!mode || !visible(layout)) return
  const set = (f: number) => layout.style.setProperty('--fit', f.toFixed(3))
  const fits = () => slideFits(layout)
  const was = fitted.get(layout)
  let f: number

  if (mode === 'shrink') {
    // the figure keeps its height: the cells beside it first, then the slide's own text
    set(1)
    const cells = sideCells(layout)
    for (const cell of cells) cell.style.setProperty('--fit', '1')
    noteFigures(layout)
    for (const cell of cells) fitCell(cell, layout)
    f = search(set, fits, MIN, 1, layout)
    fitted.set(layout, { f, mode })
    layout.dataset.fitted = f.toFixed(2)
    return
  }

  if (mode === 'quiz') {
    // the question stays at the top of every quiz slide; only its size is fitted
    set(1)
    noteFigures(layout)
    layout.style.setProperty('--quiz-pad', '0px')
    f = search(set, fits, MIN, MAX_QUIZ, layout)
    fitted.set(layout, { f, mode })
    layout.dataset.fitted = f.toFixed(2)
    // the room under the explanation is shared out among the rows of the answers
    const rows = layout.querySelectorAll('.mcq-btn').length
    const last = layout.querySelector<HTMLElement>('.mcq-container > :last-child')
    if (rows && last) {
      const fr = frameOf(layout)
      const room = (fr.bottom - last.getBoundingClientRect().bottom) / fr.scale
      const pad = Math.min(QUIZ_PAD, Math.floor(room * 0.8 / (2 * rows)))
      if (pad > 0) {
        layout.style.setProperty('--quiz-pad', `${pad}px`)
        if (!fits()) layout.style.setProperty('--quiz-pad', '0px')
      }
    }
    return
  }

  layout.style.setProperty('--fit-lead', '0px')
  set(1)
  noteFigures(layout)
  const hi = measureCap(layout, MAX)
  if (was && was.mode === mode) {
    // the factor of the last fit, unless it no longer holds or the next step now does
    set(MIN)
    ignored = tooWide(layout)
    set(Math.min(was.f, hi))
    if (!fits()) f = search(set, fits, MIN, Math.min(was.f, hi))
    else if (was.f >= hi - 1e-6) f = Math.min(was.f, hi)
    else {
      set(Math.min(hi, was.f + STEP))
      if (fits()) f = search(set, fits, was.f, hi)
      else { f = Math.min(was.f, hi); set(f) }
    }
  }
  else f = search(set, fits, MIN, hi, layout)
  fitted.set(layout, { f, mode })
  layout.dataset.fitted = f.toFixed(2)

  const fr = frameOf(layout)
  const room = (fr.bottom - contentBottom(layout)) / fr.scale
  if (room > 6) layout.style.setProperty('--fit-lead', `${Math.floor(room * LEAD_SHARE)}px`)
}

/** For the console: which test stops slide `no` from being set one step larger. */
function why(no: number) {
  const layout = document.querySelector<HTMLElement>(`.slidev-page[data-slidev-no="${no}"] .slidev-layout`)
  if (!layout) return 'no such slide in the page'
  const f = Number(layout.style.getPropertyValue('--fit') || 1)
  const lead = layout.style.getPropertyValue('--fit-lead')
  layout.style.setProperty('--fit-lead', '0px')
  layout.style.setProperty('--fit', (f + STEP).toFixed(3))
  const fr = frameOf(layout)
  const out: string[] = []
  for (const c of layout.children) {
    if (!(c instanceof HTMLElement)) continue
    const r = c.getBoundingClientRect()
    if (r.height && r.bottom > fr.bottom + TOL * fr.scale) out.push(`<${c.tagName.toLowerCase()} class="${c.className}"> ends ${Math.round((r.bottom - fr.bottom) / fr.scale)} px under the padding`)
    if (r.height && !ignored.has(c) && r.right > fr.right + TOL * fr.scale) out.push(`<${c.tagName.toLowerCase()} class="${c.className}"> is ${Math.round((r.right - fr.right) / fr.scale)} px too wide`)
  }
  for (const b of boxesOf(layout)) {
    if (!ignored.has(b) && b.scrollWidth > b.clientWidth + 1) out.push(`<${b.tagName.toLowerCase()} class="${b.className}"> holds something ${b.scrollWidth - b.clientWidth} px wider than itself`)
    if (b.scrollHeight > b.clientHeight + 2) out.push(`<${b.tagName.toLowerCase()} class="${b.className}"> holds something ${b.scrollHeight - b.clientHeight} px taller than itself`)
  }
  if (!formulasFit(layout, layout, fr.scale)) out.push('a formula step leaves its column or lies on its neighbour')
  layout.style.setProperty('--fit', '1')
  const cap = measureCap(layout, MAX)
  if (f + STEP > cap + 1e-6) out.push(`the measure: the narrowest column allows ${cap.toFixed(2)}`)
  layout.style.setProperty('--fit', f.toFixed(3))
  layout.style.setProperty('--fit-lead', lead)
  return { fit: f, stops: out }
}

// ---- when it runs ----------------------------------------------------------------------------

const queue = new Set<HTMLElement>()
let frame = 0

function later(layout: HTMLElement) {
  queue.add(layout)
  if (frame) return
  frame = requestAnimationFrame(() => {
    frame = 0
    const batch = [...queue]
    queue.clear()
    for (const l of batch) if (l.isConnected) fitSlide(l)
  })
}

function watch(layout: HTMLElement) {
  if (!resizeObserver) return
  if (!observed.has(layout)) { observed.add(layout); resizeObserver.observe(layout) }
  for (const c of layout.children) {
    if (!observed.has(c)) { observed.add(c); resizeObserver.observe(c) }
  }
}

function layouts(root: ParentNode = document) {
  return [...root.querySelectorAll<HTMLElement>('.slidev-layout')]
}

/** Fit the slides that are in the page now: at once when they are few, else a few per frame. */
export function fitAll(root: ParentNode = document) {
  if (!started) return
  const all = layouts(root)
  for (const l of all) watch(l)
  const shown = all.filter(visible)
  if (shown.length <= 4) for (const l of shown) fitSlide(l)
  else for (const l of shown) later(l)
}

export function startFit() {
  if (started || typeof window === 'undefined' || typeof ResizeObserver === 'undefined') return
  started = true
  resizeObserver = new ResizeObserver((entries) => {
    for (const e of entries) {
      const layout = (e.target as HTMLElement).closest<HTMLElement>('.slidev-layout')
      if (layout) later(layout)
    }
  })
  // a slide put into the page is fitted before anything else runs
  new MutationObserver((records) => {
    const found = new Set<HTMLElement>()
    for (const rec of records) {
      for (const n of rec.addedNodes) {
        if (!(n instanceof HTMLElement)) continue
        if (n.matches('.slidev-layout')) found.add(n)
        else if (n.querySelector('.slidev-layout')) for (const l of layouts(n)) found.add(l)
        else {
          const l = n.closest<HTMLElement>('.slidev-layout')
          if (l) { watch(l); later(l) }
        }
      }
    }
    if (!found.size) return
    for (const l of found) watch(l)
    const shown = [...found].filter(visible)
    if (shown.length <= 4) for (const l of shown) fitSlide(l)
    else for (const l of shown) later(l)
  }).observe(document.body, { childList: true, subtree: true })
  document.addEventListener('load', (e) => {
    const t = e.target
    if (t instanceof HTMLImageElement) {
      const l = t.closest<HTMLElement>('.slidev-layout')
      if (l && visible(l)) fitSlide(l)
    }
  }, true)
  document.fonts?.addEventListener?.('loadingdone', () => fitAll())
  document.fonts?.ready.then(() => fitAll())
  ;(window as any).__courseFit = { why, fitAll }
  fitAll()
}
