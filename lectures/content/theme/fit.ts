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
 * Then the short pieces: set large, a narrow column breaks a table cell of a
 * word or two ("156.0 / m") or a code chip in the middle of its string. The
 * slide gives up to a fifth of its factor (GIVE), never going under 1, to
 * keep whole the pieces that are whole at factor 1.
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
const MAX_QUESTION = 1.8
const FS_SMALL = '0.8125' // formula steps at 1.3em, not 1.6em
const MAX_CHECK = 1.5 // a machine-check slide: one size from deck to deck, whatever its rows hold
const CHIP_LINE = 32 // characters: inline code up to this length is one line (a piece: CHIP)
const STEP = 0.05
const LEAD_SHARE = 0.42
const MEASURE = 9.5 // em: the narrowest column of text
const TOL = 1.5 // slide px

type Mode = 'grow' | 'shrink' | 'quiz'
interface Fitted { f: number, mode: Mode, words?: boolean }

const fitted = new WeakMap<HTMLElement, Fitted>()
const observed = new WeakSet<Element>()
let resizeObserver: ResizeObserver | null = null
let started = false

const BOXES = '.card, [class*="grid-"] > *, .quick-check-card'
const CODE_LEAST = 0.9 // of the code's size at factor 1: 13 px, the size of the Python editor.
const CODE_GIVE = 0.75 // of the code's size on its slide: the most a long line takes from it
const SKIP = '.video-player, video, iframe'
const MAX_QUIZ = 1.4
const QUIZ_PAD = 16 // px: the most a row of answers gains above and below
const FIXED = '.demo-frame, section.x3d, .slidev-monaco-container, .mermaid'

function modeOf(layout: HTMLElement): Mode | null {
  const c = layout.classList
  if (!c.contains('default')) return null
  if (layout.querySelector(SKIP)) return null
  if (layout.querySelector('.mcq-container')) return 'quiz'
  if (c.contains('demo') || layout.querySelector(FIXED)) return 'shrink'
  // a fill slide whose figure comes on a later click (a machine check: the table first) is a slide of text until then
  if (c.contains('fill')) return layout.querySelector('.fig-fill, img.fig, svg') ? 'shrink' : 'grow'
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
 * slide's code is set smaller (`--code-fit`, down to 13 px) until its
 * longest line fits. One size for all the blocks of a slide. A block with a
 * line that is too long even then (a line of a log, a long pipeline) wraps
 * its lines as a terminal does (class `code-wrap`): read from the back row,
 * a line in two parts serves better than one at 9 px or one cut off.
 */
/**
 * A block that turns into its next step on a click (magic-move). Only the
 * step shown is in the page, so the slide is fitted again at each step: once,
 * when the move has ended (`settle`), not on the sizes its parts have on the
 * way. A later step that wraps does not take the size from the slide's text,
 * so a press changes the size of the code at most.
 */
function steps(layout: HTMLElement) {
  return !!layout.querySelector('.shiki-magic-move-container')
}

function fitCode(layout: HTMLElement) {
  const blocks = [...layout.querySelectorAll<HTMLElement>('pre.slidev-code, pre.shiki')].filter((b) => b.clientWidth > 0)
  if (!blocks.length) return
  let cur = 1
  // the least size is 13 px on every slide: where the text is set under 1 the code gives less;
  // where it is set larger, a long line gives up to a quarter of its size while the text grows
  const CODE_MIN = Math.min(1, Math.max(CODE_GIVE, CODE_LEAST / (Number(layout.style.getPropertyValue('--fit')) || 1)))
  for (const b of blocks) b.classList.remove('code-wrap')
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
  // a block in a grid widens its column where it could scroll, and the last column then hangs out
  // of the grid: smaller here too, until the columns hold
  const grids = new Set(blocks.map((b) => b.closest<HTMLElement>('[class*="grid-"]')).filter((g): g is HTMLElement => !!g))
  const hangs = () => [...grids].some((g) => { const edge = g.getBoundingClientRect().right; return [...g.children].some((c) => c.getBoundingClientRect().right > edge + 2) })
  while (cur > CODE_MIN && hangs()) {
    cur = Math.max(CODE_MIN, cur - 0.04)
    layout.style.setProperty('--code-fit', cur.toFixed(2))
  }
  for (const b of blocks) if (b.scrollWidth > b.clientWidth + 1) b.classList.add('code-wrap')
}

const wraps = (layout: HTMLElement) => !!layout.querySelector('pre.code-wrap')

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
  const wide: Element[] = [...boxesOf(root), ...formulasOf(root)].filter((b) => b.scrollWidth > b.clientWidth + 1)
  // and what hangs out of its grid at the right
  for (const g of root.querySelectorAll<HTMLElement>('[class*="grid-"]')) {
    const edge = g.getBoundingClientRect().right
    for (const c of g.children) if (c.getBoundingClientRect().right > edge + 2) wide.push(c)
  }
  // a box inside a too-wide box is too wide because of it
  return new Set<Element>(wide.flatMap((b) => { const up: Element[] = []; for (let e: Element | null = b; e && e !== root.parentElement; e = e.parentElement) up.push(e); return up }))
}

/**
 * Short pieces stay whole. Set large, a narrow column breaks a cell of a word
 * or two ("156.0 / m"), a column heading ("Read / as") and a code chip in the
 * middle of its string. After the fit (`keepPieces`) the factor is taken down, by GIVE of
 * itself at most and never under 1, to the first step at which every piece
 * that is whole at factor 1 is whole again. A piece broken at factor 1 too is
 * left out (`split`); when no step in that range helps, the factor stays.
 */
const PIECE = 16 // characters: a table cell up to this length is one piece
const SUM = 24 // characters: a cell of digits and signs only, up to this length, is one piece
const SUM_ONLY = /^(?=.*\d)[\d\s.,×÷+−–\-=±≈/()%]+$/
const CHIP = 32 // characters: a code chip up to this length is one piece
const GIVE = 0.2
let split = new Set<Element>()
let strict = false

function piecesOf(root: HTMLElement) {
  const out: HTMLElement[] = []
  for (const el of root.querySelectorAll<HTMLElement>('td, th, code')) {
    if (el.closest('pre, .demo-frame, .data-card, .mcq-container, .katex, .slidev-monaco-container')) continue
    const chip = el.matches('code')
    const text = (el.textContent || '').trim()
    if (!text || text.length > (chip ? CHIP : PIECE) || !el.getClientRects().length) continue
    if (!chip && el.querySelector('br, p + p, ul, ol, img, svg')) continue
    // a body cell of two plain words may take two lines; a heading, a cell with a number and a chip may not
    if (el.matches('td') && !/\d/.test(text)) continue
    out.push(el)
  }
  return out
}

/**
 * A short cell with a number in it ("49 488", "10 097 ± 100", "156.0 m",
 * "7 June") is never broken: a thin space between thousands is a place where
 * a browser breaks a line, and a number in two halves reads as two numbers.
 * A short column heading stays on one line too. Such a cell gets the class
 * `fit-num` (course-2027.css: one line), and the tests that follow see the
 * column at the width it then needs.
 */
function markNumbers(layout: HTMLElement) {
  for (const el of layout.querySelectorAll<HTMLElement>('td, th')) {
    if (el.classList.contains('fit-num') || el.closest('.demo-frame, .data-card, .mcq-container, .slidev-monaco-container')) continue
    const text = (el.textContent || '').trim()
    if (el.querySelector('br, p + p, ul, ol, img, svg, .katex')) continue
    // a short column heading, a short cell with a number, and a cell that is one sum
    // ("0.500 × 0.438 = 0.219"); a body cell of plain words may wrap
    const sum = text.length <= SUM && SUM_ONLY.test(text)
    // a body cell of two or three plain words ("no excess") is whole unless the slide gains by breaking it
    if (!sum && el.matches('td') && text.length <= PIECE && !/\d/.test(text)) {
      if (/\s/.test(text)) el.classList.add('fit-word')
      continue
    }
    // so is a sum longer than a short cell
    if (sum && text.length > PIECE) { el.classList.add('fit-word'); continue }
    if (!sum && (text.length > PIECE || (el.matches('th') ? !text : !/\d/.test(text)))) continue
    el.classList.add('fit-num')
  }
  // a short piece of code in a sentence ("-n 1", "--global") stays on one line; a long one may break
  for (const el of layout.querySelectorAll<HTMLElement>('code')) {
    if (el.closest('pre, .demo-frame, .slidev-monaco-container, .data-card-row')) continue
    const long = (el.textContent || '').length > CHIP_LINE
    el.classList.toggle('chip-long', long)
    // a long one breaks between its words only, never inside "--global" or "pull.rebase"
    if (long && el.childNodes.length === 1 && el.firstChild?.nodeType === Node.TEXT_NODE) {
      const words = (el.textContent || '').split(/(\s+)/)
      el.textContent = ''
      for (const word of words) {
        if (!word.trim()) el.append(word)
        else el.append(Object.assign(document.createElement('span'), { className: 'nobr', textContent: word }))
      }
    }
  }
  if (noEmoji) dropEmoji(layout)
}

/**
 * The label headings start with a pictogram ("💻 zsh · Git Bash"). A computer
 * without a colour emoji face draws nothing for it and leaves its width
 * empty, so there the pictogram and its space are taken out of the heading.
 */
let noEmoji = false
function emojiMissing() {
  const c = document.createElement('canvas')
  c.width = c.height = 40
  const x = c.getContext('2d', { willReadFrequently: true })
  if (!x) return false
  x.textBaseline = 'top'
  x.fillStyle = '#000'
  x.font = '28px sans-serif'
  x.fillText('💻', 2, 2)
  const d = x.getImageData(0, 0, 40, 40).data
  // a colour glyph has pixels that are not the fill colour; an empty box or nothing has none
  for (let i = 0; i < d.length; i += 4) if (d[i + 3] > 40 && d[i] + d[i + 1] + d[i + 2] > 60) return false
  return true
}
const PICTOGRAM = /^\s*(?:\p{Extended_Pictographic}[\uFE0F\u200D]*)+\s*/u
function dropEmoji(layout: HTMLElement) {
  for (const h of layout.querySelectorAll('h2, h3, h4')) {
    const first = h.firstChild
    if (first?.nodeType !== Node.TEXT_NODE || !h.children.length) continue
    const text = first.nodeValue || ''
    if (PICTOGRAM.test(text)) first.nodeValue = text.replace(PICTOGRAM, '')
  }
}

/**
 * A number in running text is not broken either. The decks write thousands
 * with a thin space ("91 583") and a unit after a space ("2.5 µs"), and a
 * browser breaks a line at both. In the text of the slide as it is shown
 * (never in the source, never in code, formulas, figures or demos) the thin
 * space between digits becomes the narrow no-break space, and the space
 * between a number and its unit, around ± × ÷ / → and after = the no-break
 * space; a short symbol stays with its equals sign ("b = −0.9"), a range
 * with its dash ("1860–1862"). A middle dot between two fragments stays at
 * the end of its line, never alone at the start of the next.
 * Each pair has one width in Lecture Sans, so nothing moves but the breaks.
 */
const GLUE_SKIP = 'pre, code, .katex, svg, .demo-frame, .slidev-monaco-container, .mermaid, textarea, script, style'
const UNIT =
  '(?:°C|°|%|[kMGTPcmµμnpf]?(?:eV|Hz|bytes?|bits?|rad|Pa|[BbsmgWVTAJK]))(?:/[A-Za-z]+)?[²³]?(?![A-Za-z])'
const GLUE: [RegExp, string][] = [
  [/(\d)\u2009(?=\d)/g, '$1\u202F'],
  [new RegExp(`(\\d)\\u0020(?=${UNIT})`, 'g'), '$1\u00A0'],
  [/\u0020([±×÷/])\u0020(?=\d)/g, '\u00A0$1\u00A0'],
  [/(\d)\u0020→\u0020(?=[−-]?\d)/g, '$1\u00A0→\u00A0'],
  [/(\d)–(?=\d)/g, '$1–\u2060'],
  [/=\u0020(?=[−-]?\d)/g, '=\u00A0'],
  [/(^|[\s(])([^\s=]{1,3})\u0020(?==\u00A0)/g, '$1$2\u00A0'],
  [/\u0020·(?=\u0020)/g, '\u00A0·'],
]
const SUM_RUN = /(?:[\d.,²³√()]*\d[\d.,²³√()]*[\u0020\u00A0][+−][\u0020\u00A0])+[\d.,²³√()]*\d[\d.,²³√()]*/g
function glueNumbers(layout: HTMLElement) {
  const walker = document.createTreeWalker(layout, NodeFilter.SHOW_TEXT)
  for (let n = walker.nextNode(); n; n = walker.nextNode()) {
    const text = n.nodeValue || ''
    if (!/[\d·]/.test(text) || !/[\u0020\u2009]/.test(text)) continue
    if (n.parentElement?.closest(GLUE_SKIP)) continue
    let out = text
    for (const [from, to] of GLUE) out = out.replace(from, to)
    // a short sum in a sentence ("√(1.0² + 0.5²)") stays whole
    out = out.replace(SUM_RUN, (run) => (run.length <= SUM ? run.replace(/\u0020/g, '\u00A0') : run))
    if (out !== text) n.nodeValue = out
  }
}

/** The lines a piece is set on: a raised or lowered sign stays on its line. */
function lines(el: HTMLElement) {
  if (el.matches('code')) return el.getClientRects().length
  const range = document.createRange()
  range.selectNodeContents(el)
  const rects = [...range.getClientRects()].filter((r) => r.width > 0.5 && r.height > 0.5).sort((a, b) => a.top - b.top)
  let n = 0
  let bottom = -Infinity
  for (const r of rects) {
    if (r.top >= bottom - r.height * 0.35) n++
    bottom = Math.max(bottom, r.bottom)
  }
  return n
}

const brokenPieces = (root: HTMLElement) => new Set<Element>(piecesOf(root).filter((el) => lines(el) > 1))

/**
 * A body cell of words may wrap, but its column does not become one word
 * wide: a cell runs over at most CELL_LINES lines, or as many as it has at
 * factor 1.
 */
const CELL_LINES = 3
let rows = new Map<Element, number>()
function cellsOf(root: HTMLElement) {
  return [...root.querySelectorAll<HTMLElement>('td')].filter(
    (el) => !el.closest('.demo-frame, .data-card, .mcq-container, .slidev-monaco-container') && el.getClientRects().length,
  )
}
const cellsHold = (root: HTMLElement) => cellsOf(root).every((el) => lines(el) <= Math.max(CELL_LINES, rows.get(el) ?? 0))

function piecesWhole(root: HTMLElement) {
  if (!strict) return true
  for (const el of piecesOf(root)) if (!split.has(el) && lines(el) > 1) return false
  return cellsHold(root)
}

function keepPieces(set: (f: number) => void, fits: () => boolean, f: number, root: HTMLElement) {
  if (f <= 1 + 1e-6) return f
  set(1)
  split = brokenPieces(root)
  rows = new Map(cellsOf(root).map((el) => [el, lines(el)]))
  set(f)
  if (piecesOf(root).every((el) => split.has(el) || lines(el) <= 1) && cellsHold(root)) return f
  strict = true
  let kept = f
  const lo = Math.max(1, f * (1 - GIVE))
  for (let t = f - STEP; t >= lo - 1e-6; t -= STEP) {
    set(t)
    if (fits()) { kept = t; break }
  }
  strict = false
  set(kept)
  return kept
}

/** A card or a cell that hangs out of its grid at the right (a table that does not wrap). */
function gridsHold(root: HTMLElement) {
  const grids = [...root.querySelectorAll<HTMLElement>('[class*="grid-"]')]
  if (root.matches('[class*="grid-"]')) grids.push(root)
  for (const g of grids) {
    const edge = g.getBoundingClientRect().right
    for (const c of g.children) {
      if (ignored.has(c)) continue
      const r = c.getBoundingClientRect()
      if (r.width && r.right > edge + 2) return false
    }
  }
  return true
}

/**
 * A step of a formula that is not shown yet waits 0.35 em under its place
 * (FormulaSteps: `.fs-future`), so the box around it scrolls by that much
 * while nothing shown is cut. That much is let through.
 */
function waiting(b: HTMLElement) {
  const step = b.querySelector<HTMLElement>('.fs-future')
  return step ? 0.36 * parseFloat(getComputedStyle(step).fontSize) : 0
}

function boxesFit(root: HTMLElement) {
  if (!piecesWhole(root) || !gridsHold(root)) return false
  for (const b of boxesOf(root)) {
    if (!ignored.has(b) && b.scrollWidth > b.clientWidth + 1) return false
    if (b.scrollHeight > b.clientHeight + 2 + waiting(b)) return false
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
  // a slide is not enlarged for its two lines of text when that makes its code wrap
  if (Number(layout.style.getPropertyValue('--fit')) > 1 && wraps(layout) && !steps(layout)) return false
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
  if (cell.scrollHeight > cell.clientHeight + 2 + waiting(cell)) return false
  // a cell as tall as its content (a card beside a figure) ends inside its grid
  if (cell.parentElement && cell.getBoundingClientRect().bottom > cell.parentElement.getBoundingClientRect().bottom + 2) return false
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
  const fits = () => cellFits(cell, layout)
  keepPieces(set, fits, search(set, fits, MIN, measureCap(cell, MAX_CELL), cell), cell)
}

function fitSlide(layout: HTMLElement) {
  const mode = modeOf(layout)
  if (!mode || !visible(layout)) return
  markNumbers(layout)
  glueNumbers(layout)
  const set = (f: number) => layout.style.setProperty('--fit', f.toFixed(3))
  const fits = () => slideFits(layout)
  const was = fitted.get(layout)
  let f: number

  if (mode === 'shrink') {
    // the figure keeps its height: the cells beside it first, then the slide's own text
    for (const g of layout.querySelectorAll<HTMLElement>(':scope > .fig-fill')) g.style.removeProperty('--sink')
    layout.classList.add('words-wrap') // beside a figure the columns are narrow
    set(1)
    const cells = sideCells(layout)
    for (const cell of cells) cell.style.setProperty('--fit', '1')
    noteFigures(layout)
    for (const cell of cells) fitCell(cell, layout)
    f = search(set, fits, MIN, 1, layout)
    fitCode(layout)
    fitted.set(layout, { f, mode })
    layout.dataset.fitted = f.toFixed(2)
    sink(layout, frameOf(layout).scale)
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
  layout.style.removeProperty('--fs-scale')
  // the choice of the last fit holds, so a slide is set the same way each time it is fitted
  let words = !!(was && was.mode === mode && was.words)
  layout.classList.toggle('words-wrap', words)
  set(1)
  noteFigures(layout)
  // a slide that is one question (class quick-check) is set larger than a slide of text
  const hi = measureCap(layout, layout.classList.contains('quick-check') ? MAX_QUESTION : layout.classList.contains('machine-check') ? MAX_CHECK : MAX)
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
  // formula steps beside a table: set smaller when the slide's text gains two steps by it
  if (layout.querySelector('.fs') && [...layout.querySelectorAll('table')].some((t) => !t.closest('.demo-frame'))) {
    layout.style.setProperty('--fs-scale', FS_SMALL)
    const g = search(set, fits, MIN, hi, layout)
    if (g >= f + 2 * STEP - 1e-6) f = g
    else { layout.style.removeProperty('--fs-scale'); set(f) }
  }
  f = keepPieces(set, fits, f, layout)
  // two-word cells may break when the slide's text gains two steps by it, or does not fit without
  if (!words && layout.querySelector('.fit-word')) {
    const held = fits()
    layout.classList.add('words-wrap')
    const g = keepPieces(set, fits, search(set, fits, MIN, hi, layout), layout)
    if (!held || g >= f + 2 * STEP - 1e-6) { f = g; words = true }
    else { layout.classList.remove('words-wrap'); set(f) }
  }
  fitted.set(layout, { f, mode, words })
  // the code's own factor and its wrapping were last set for the factor last tried: set them for this one
  fitCode(layout)
  layout.dataset.fitted = f.toFixed(2)

  const fr = frameOf(layout)
  const room = (fr.bottom - contentBottom(layout)) / fr.scale
  if (room > 6) layout.style.setProperty('--fit-lead', `${Math.floor(room * LEAD_SHARE)}px`)
}

/** Where what is drawn in a column ends: a figure smaller than its box, a plain box taller than its content. */
function drawnBottom(el: Element): number {
  const r = el.getBoundingClientRect()
  if (el instanceof HTMLImageElement) {
    if (!el.naturalWidth || !r.width) return r.bottom
    const drawn = Math.min(r.height, (r.width * el.naturalHeight) / el.naturalWidth)
    const atTop = /\s0(%|px)?$/.test(getComputedStyle(el).objectPosition)
    return atTop ? r.top + drawn : r.top + (r.height + drawn) / 2
  }
  if (el.classList.contains('card') || !el.children.length) return r.bottom
  let low = -Infinity
  for (const c of el.children) if (c.getClientRects().length) low = Math.max(low, drawnBottom(c))
  return Math.min(r.bottom, low)
}

/**
 * A row of a figure and a card takes the rest of a `fill` slide. When neither
 * column reaches the bottom of the row, the columns are set lower by the share
 * the other slides give to the room above their content, so the row does not
 * sit under the title with the lower half of the slide empty.
 */
const SINK_LEAST = 40
function sink(layout: HTMLElement, scale: number) {
  for (const g of layout.querySelectorAll<HTMLElement>(':scope > .fig-fill[class*="grid-"]')) {
    g.style.removeProperty('--sink')
    // a figure still on its way has no size to go by: once more when it is there
    for (const img of g.querySelectorAll('img')) {
      if (!img.complete) img.addEventListener('load', () => later(layout), { once: true })
    }
    let low = -Infinity
    for (const c of g.children) low = Math.max(low, drawnBottom(c))
    const room = (g.getBoundingClientRect().bottom - low) / scale
    if (room > SINK_LEAST) g.style.setProperty('--sink', `${Math.floor(room * LEAD_SHARE)}px`)
  }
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
    if (b.scrollHeight > b.clientHeight + 2 + waiting(b)) out.push(`<${b.tagName.toLowerCase()} class="${b.className}"> holds something ${b.scrollHeight - b.clientHeight} px taller than itself`)
  }
  if (!formulasFit(layout, layout, fr.scale)) out.push('a formula step leaves its column or lies on its neighbour')
  fitCode(layout)
  if (wraps(layout)) out.push(`a line of code would wrap (code at ${layout.style.getPropertyValue('--code-fit')} of its size)`)
  if (!figuresHold(layout)) out.push('a figure or demo would lose more than 5 % of its size')
  if (!gridsHold(layout)) out.push('a column would hang out of its grid at the right')
  for (const el of piecesOf(layout)) if (!split.has(el) && lines(el) > 1) out.push(`"${(el.textContent || '').trim()}" is broken over ${lines(el)} lines`)
  layout.style.setProperty('--fit', '1')
  const cap = measureCap(layout, MAX)
  if (f + STEP > cap + 1e-6) out.push(`the measure: the narrowest column allows ${cap.toFixed(2)}`)
  layout.style.setProperty('--fit', f.toFixed(3))
  fitCode(layout)
  layout.style.setProperty('--fit-lead', lead)
  const code = layout.querySelector<HTMLElement>('pre.slidev-code, pre.shiki')
  return { fit: f, code: code ? `${parseFloat(getComputedStyle(code).fontSize).toFixed(1)} px, ${layout.style.getPropertyValue('--code-fit')}` : undefined, stops: out }
}

// ---- when it runs ----------------------------------------------------------------------------

const queue = new Set<HTMLElement>()
let frame = 0

const MOVE = 900 // ms: a magic-move step takes 800
const moving = new WeakMap<HTMLElement, number>()

/** Fit once the step under way has ended. */
function settle(layout: HTMLElement) {
  moving.set(layout, performance.now() + MOVE)
  setTimeout(() => {
    if ((moving.get(layout) ?? 0) > performance.now() + 20) return // a later press took over
    moving.delete(layout)
    if (layout.isConnected && visible(layout)) fitSlide(layout)
  }, MOVE)
}

function later(layout: HTMLElement) {
  if ((moving.get(layout) ?? 0) > performance.now()) return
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
  noEmoji = emojiMissing()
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
          if (!l) continue
          watch(l)
          if (n.closest('.shiki-magic-move-container') && fitted.has(l)) settle(l)
          else later(l)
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
