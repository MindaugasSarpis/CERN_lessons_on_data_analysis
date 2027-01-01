// A number of the course's data files as it is printed: "michelson.mean:.1f", "slide5.first4[0]:.0f", "ref4.offsets[1]:+.1f".
// The keys are those of lectures/content/data2027/pN.json, which the week's data script computes from the data.
import fs from 'node:fs'

const KEY = /^([\w.]+?)(?:\[(\d+)\])?(?::(\+)?\.(\d+)f)?$/
/** some files keep the numbers under "numbers", the others at the top level */
const numbersOf = (d) => d.numbers ?? d
const files = new Map()
const load = (f) => { if (!files.has(f)) files.set(f, numbersOf(JSON.parse(fs.readFileSync(f, 'utf8')))); return files.get(f) }

/** -> { value, text }: text has U+2212 for a minus and U+2009 between groups of three digits from five digits on */
export function number(file, body) {
  const m = KEY.exec(body.trim())
  if (!m) throw new Error(`not a number key: "${body}"`)
  const [, key, at, plus, digits] = m, entry = load(file)[key]
  if (!entry) throw new Error(`no number "${key}" in ${file}`)
  const value = at === undefined ? entry.value : entry.value[Number(at)]
  if (typeof value !== 'number') throw new Error(`"${body}" is ${Array.isArray(value) ? `a list of ${value.length}: add [0] to [${value.length - 1}]` : 'no number'}`)
  let s = digits === undefined ? String(Math.abs(value)) : Math.abs(value).toFixed(Number(digits))
  const [whole, part] = s.split('.')
  s = (whole.length > 4 ? whole.replace(/\B(?=(\d{3})+$)/g, '\u2009') : whole) + (part ? `.${part}` : '')
  return { value, text: `${value < 0 ? '−' : plus ? '+' : ''}${s}` }
}
const asTex = (t) => { const s = t.replace(/\u2009/g, '\\,').replace(/−/g, '-'); return /^[+-]/.test(s) ? `{${s}}` : s } // in braces: a sign, not a difference

const PLACE = /\{n\}`([^`]+)`|%\{([^}]+)\}/g
export const keys = (md) => [...md.matchAll(PLACE)].map((m) => m[1] ?? m[2])
/** The chapter with its numbers written in: {n}`key` in the text, %{key} in a formula. Done before MyST reads the page, which would take % for a comment. */
export const fill = (md, file) => md.replace(PLACE, (_, text, math) => (text ? number(file, text).text : asTex(number(file, math).text)))
