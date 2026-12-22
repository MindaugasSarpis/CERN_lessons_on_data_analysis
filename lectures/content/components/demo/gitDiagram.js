/*
 * gitDiagram.js — small helpers of the diagram demos of week 5 (GitPlaces,
 * CommitGraph, PushOrder, DiffHunks, CommitId); the look is git-diagram.css.
 *
 *   arrowHead(x1, y1, x2, y2)        the two strokes of an open arrow head at (x2, y2)
 *   utcWords('2026-12-11 21:22')     { day: '11 December', time: '21:22' }
 *   fileLines('a\nb\n')              ['a', 'b']  (the lines of a file that ends with a line end)
 *   plural(3, 'commit')              '3 commits'   (the count printed by fmt.js)
 *   wrapRows('a long line', 62)      the line as rows of at most 62 characters, broken at spaces;
 *                                    a row after the first is `hang` (2) characters shorter, for its indent
 */
import { fmt } from './fmt.js'

export function arrowHead(x1, y1, x2, y2, size = 7) {
  const a = Math.atan2(y2 - y1, x2 - x1)
  const p = (da) => `${(x2 - size * Math.cos(a + da)).toFixed(1)} ${(y2 - size * Math.sin(a + da)).toFixed(1)}`
  return `M${p(0.5)}L${x2.toFixed(1)} ${y2.toFixed(1)}L${p(-0.5)}`
}

const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
export function utcWords(stamp) {
  const m = String(stamp ?? '').match(/^(\d{4})-(\d\d)-(\d\d)(?:[ T](\d\d:\d\d))?/)
  if (!m) return { day: '', time: '' }
  return { day: `${Number(m[3])} ${MONTHS[Number(m[2]) - 1]}`, time: m[4] ?? '' }
}

export function fileLines(text) {
  const lines = String(text ?? '').split('\n')
  if (lines[lines.length - 1] === '') lines.pop()
  return lines
}

export function plural(n, word, many = `${word}s`) {
  return `${fmt(n)} ${n === 1 ? word : many}`
}

// A line in rows, so that no part of it is cut: the leading spaces of the line
// stay on its first row, a space at a break is dropped, and a word longer than
// a row is broken where the row ends.
export function wrapRows(text, cols, hang = 2) {
  const rows = []
  let row = ''
  let width = Math.max(1, cols)
  const next = () => { rows.push(row); width = Math.max(1, cols - hang) }
  for (const word of String(text ?? '').match(/\s*\S+|\s+$/g) ?? ['']) {
    if (row && row.length + word.length > width) { next(); row = word.trimStart() } else row += word
    while (row.length > width) { const rest = row.slice(width); row = row.slice(0, width); next(); row = rest }
  }
  rows.push(row)
  return rows
}
