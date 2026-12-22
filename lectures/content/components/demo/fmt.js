/*
 * fmt.js — how a demo prints a number (docs/style-guide.md, section 5).
 *
 *   fmt(-16.3)                         "−16.3"      the minus sign is U+2212
 *   fmt(60189.018, { digits: 3 })      "60 189.018" a thin space from five digits up
 *   fmt(4332.589, { digits: 3 })       "4332.589"   four-digit numbers closed
 *   fmt(-0.0004, { digits: 2 })        "0.00"       never "−0"
 *   fmt(0.38, { digits: 2, sign: true })   "+0.38"
 *   fmt(0.0797, { sig: 2 })            "0.080"      two significant digits
 *   fmt(8.033, { digits: 2, unit: '°C' })  "8.03 °C"  one space before a unit
 *   fmt(68.3, { digits: 1, unit: '%' })    "68.3%"    none before %
 *   fmt(0.0035, { digits: 4, trim: 3 })    "0.0035"   zeros beyond 3 decimals dropped (0.003)
 *   pm(0.393, 0.057)                   "0.393 ± 0.057"  the ± with two significant digits,
 *   pm(1.0524, 0.7966, { sign: true }) "+1.05 ± 0.80"   the value to the same decimals
 *
 * A number that is not finite prints as JavaScript writes it ("NaN",
 * "Infinity"), so scripts/check-demos.mjs finds it.
 *
 * sym('*σ_i* = 0.724 °C') parses the kit's small markup for symbols; DemoSym.vue
 * draws it (HTML or SVG):  *…* italic (a symbol), _x or _{xy} subscript,
 * ^x or ^{xy} superscript, x~ a hat on x, [top|bottom] a stacked fraction.
 */
export const MINUS = '\u2212'
export const THIN = '\u2009'

// x × 10^d on the printed digits; x itself may print with an exponent (1e-9).
function shift(x, d) {
  const [m, e = 0] = String(x).split('e')
  return Number(`${m}e${Number(e) + d}`)
}

// Round half away from zero at d decimals, on the decimal the number prints as
// (2.675 → 2.68, where toFixed gives 2.67).
export function round(x, d = 0) {
  if (!Number.isFinite(x)) return x
  const clean = Number(x.toPrecision(12))
  const r = shift(Math.round(shift(Math.abs(clean), d)), -d)
  return clean < 0 ? -r : r
}

function decimalsFor(x, sig) {
  if (x === 0 || !Number.isFinite(x)) return Math.max(0, sig - 1)
  let d = sig - 1 - Math.floor(Math.log10(Math.abs(x)))
  // 0.0996 at two significant digits is 0.10, not 0.100
  if (Math.abs(round(x, d)) >= 10 ** (sig - d)) d -= 1
  return d
}

function group(intPart) {
  if (intPart.length < 5) return intPart
  return intPart.replace(/\B(?=(\d{3})+(?!\d))/g, THIN)
}

export function fmt(x, opts = {}) {
  if (typeof x !== 'number') x = Number(x)
  if (!Number.isFinite(x)) return String(x)
  const { digits, sig, sign = false, unit = '', trim } = opts
  let d = digits
  if (d == null && sig != null) d = decimalsFor(x, sig)
  let body
  let v
  if (d == null) {
    v = Number(x.toPrecision(12))
    body = String(Math.abs(v))
    if (body.includes('e')) body = Math.abs(v).toFixed(12).replace(/\.?0+$/, '')
  } else if (d < 0) {
    v = round(x, d)
    body = String(Math.abs(v))
  } else {
    v = round(x, d)
    body = Math.abs(v).toFixed(d)
    if (trim != null && d > trim) body = body.replace(new RegExp(`(\\.\\d{${trim}}\\d*?)0+$`), '$1').replace(/\.$/, '')
  }
  const [ip, fp] = body.split('.')
  let out = group(ip) + (fp ? `.${fp}` : '')
  const zero = Number(body) === 0
  if (v < 0 && !zero) out = MINUS + out
  else if (sign && !zero) out = `+${out}`
  if (unit) out += unit === '%' || unit === '°' ? unit : ` ${unit}`
  return out
}

// value ± uncertainty: the ± to `sig` significant digits (two), the value to the same decimals.
export function pm(x, err, opts = {}) {
  const { sig = 2, sign = false, unit = '' } = opts
  const d = Math.max(0, decimalsFor(err, sig))
  const out = `${fmt(x, { digits: d, sign })} ± ${fmt(err, { digits: d })}`
  return unit ? `${out}${unit === '%' ? '' : ' '}${unit}` : out
}

// "10²", "10⁻⁶": a power of ten as a tick label.
const SUP = { '-': '⁻', 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹' }
export function pow10(k) {
  if (k === 0) return '1'
  if (k === 1) return '10'
  return `10${String(k).split('').map((c) => SUP[c]).join('')}`
}

/*
 * The symbol markup → a list of pieces
 *   { t: 'σ', i: true }                 text, italic or not
 *   { t: 'i', i: true, pos: 'sub' }     a subscript ('sup': a superscript)
 *   { t: 'b', i: true, hat: true }      a letter with a hat
 *   { frac: [pieces, pieces] }          a stacked fraction
 */
const HATTED = { a: 'â', y: 'ŷ', e: 'ê', o: 'ô', u: 'û', i: 'î' }
export function sym(text) {
  const out = []
  let italic = false
  const s = String(text ?? '')
  const push = (t, extra = {}) => {
    if (!t) return
    const last = out[out.length - 1]
    if (last && !last.frac && !last.hat && !last.pos && !extra.pos && !extra.hat && last.i === italic) last.t += t
    else out.push({ t, i: italic, ...extra })
  }
  for (let k = 0; k < s.length; k++) {
    const c = s[k]
    if (c === '*') { italic = !italic; continue }
    if ((c === '_' || c === '^') && k + 1 < s.length) {
      let body
      if (s[k + 1] === '{') {
        const end = s.indexOf('}', k)
        body = s.slice(k + 2, end)
        k = end
      } else { body = s[k + 1]; k += 1 }
      out.push({ t: body, i: italic, pos: c === '_' ? 'sub' : 'sup' })
      continue
    }
    if (c === '[') {
      const end = s.indexOf(']', k)
      const bar = s.indexOf('|', k)
      if (end > 0 && bar > 0 && bar < end) {
        out.push({ frac: [sym(s.slice(k + 1, bar)), sym(s.slice(bar + 1, end))] })
        k = end
        continue
      }
    }
    if (c === '~') {                              // *b*~ : the hat after the closing star
      const last = out[out.length - 1]
      if (last && last.t && !last.pos && !last.hat) {
        const ch = last.t.slice(-1)
        last.t = last.t.slice(0, -1)
        if (!last.t) out.pop()
        out.push(HATTED[ch] ? { t: HATTED[ch], i: last.i } : { t: ch, i: last.i, hat: true })
        continue
      }
    }
    if (s[k + 1] === '~') {
      if (HATTED[c]) push(HATTED[c])
      else out.push({ t: c, i: italic, hat: true })
      k += 1
      continue
    }
    push(c)
  }
  return out
}
