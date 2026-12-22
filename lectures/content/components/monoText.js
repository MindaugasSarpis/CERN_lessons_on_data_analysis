/*
 * monoText.js — monospace text inside a demo's SVG: the width of one
 * character, and a line cut to the characters that fit.
 *
 *   const CW = monoWidth(13.75)                  // px of one character at that size
 *   <text :textLength="line.length * CW" …>      // the text takes exactly that width
 *   cutEnd(line, 40)                             // [{ t }, { t: '…', cut: true }]
 *   cutField(line, 40, 4)                        // the first 4 fields, then ' …' (a whole log line)
 *
 * The width is that of the theme's monospace, Space Mono: every character is
 * 0.612 of the size. A text drawn with `textLength` keeps that width in any
 * font, so the layout does not wait for the font and is the same in every
 * window.
 *
 * Used by GrepLines, PipeStages and PathWalk (week 3).
 */
export const MONO_ADVANCE = 0.612
export const monoWidth = (size) => MONO_ADVANCE * size

// The characters of `line` that fit in `cap`, the last one "…" when it is cut.
export function cutEnd(line, cap) {
  const s = String(line ?? '')
  if (s.length <= cap) return [{ t: s }]
  return [{ t: s.slice(0, Math.max(0, cap - 1)) }, { t: '…', cut: true }]
}

// A line of fields separated by single spaces: its first `fields` fields, then " …".
// A line with fewer fields, or one whose fields do not fit, is cut at the end.
export function cutField(line, cap, fields) {
  const s = String(line ?? '')
  if (s.length <= cap) return [{ t: s }]
  const parts = s.split(' ')
  if (parts.length > fields) {
    const head = parts.slice(0, fields).join(' ')
    if (head.length + 2 <= cap) return [{ t: `${head} ` }, { t: '…', cut: true }]
  }
  return cutEnd(s, cap)
}
