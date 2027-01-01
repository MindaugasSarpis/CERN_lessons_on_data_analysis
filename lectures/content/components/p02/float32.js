/*
 * float32.js — what FloatBits.vue reads off a 32-bit float (week P2): the
 * pattern of a number, its three fields, the neighbouring floats, and the
 * stored value written out exactly (whole-number arithmetic, no rounding by
 * the machine that draws it).
 *
 *   patternOf(0.1)            0x3DCCCCCD, the nearest float32 (DataView)
 *   parts(p)                  { sign, field, frac, lead, power, m }
 *                             value = (−1)^sign × m × 2^(power − 23)
 *   neighbour(p, +1 | −1)     the next float up or down in value
 *   exactDecimal(p)           "0.100000001490116119384765625"
 *   sigRound(dec, n)          a decimal text to n significant digits
 *   storedText, stepText, digitsText, shareText, askedText: as the readout prints them
 */
import { MINUS, THIN, fmt } from 'slidev-addon-course/demo/fmt.js'

const view = new DataView(new ArrayBuffer(4))
export function patternOf(x) { view.setFloat32(0, x); return view.getUint32(0) }
export function valueOf(p) { view.setUint32(0, p >>> 0); return view.getFloat32(0) }
export const LARGEST = 0x7f7fffff            // the pattern of the largest float32, 3.4028235 × 10³⁸

export function parts(p) {
  const sign = p >>> 31
  const field = (p >>> 23) & 0xff
  const frac = p & 0x7fffff
  const lead = field > 0 ? 1 : 0              // a field of 0: no leading 1 (zero and the smallest floats)
  return { sign, field, frac, lead, power: lead ? field - 127 : -126, m: lead * 0x800000 + frac }
}

// The floats in the order of their values: −LARGEST … 0 … LARGEST.
const order = (p) => ((p >>> 31) ? -(p & 0x7fffffff) : p & 0x7fffffff)
const fromOrder = (o) => (o < 0 ? (0x80000000 - o) >>> 0 : o)
export const neighbour = (p, dir) => fromOrder(Math.max(-LARGEST, Math.min(LARGEST, order(p) + dir)))
export const floatsApart = (p, q) => order(p) - order(q)

// m × 2^e as a decimal text, exactly.
function decimalOf(m, e) {
  if (m === 0) return '0'
  if (e >= 0) return (BigInt(m) << BigInt(e)).toString()
  const k = -e
  const s = (BigInt(m) * 5n ** BigInt(k)).toString().padStart(k + 1, '0')
  return `${s.slice(0, s.length - k)}.${s.slice(s.length - k)}`.replace(/0+$/, '').replace(/\.$/, '')
}
export function exactDecimal(p) {
  const { sign, m, power } = parts(p)
  return (sign && m ? '-' : '') + decimalOf(m, power - 23)
}

const split = (dec) => {
  const neg = dec.startsWith('-')
  const [ip, fp = ''] = (neg ? dec.slice(1) : dec).split('.')
  return { neg, ip, fp, all: ip + fp, first: (ip + fp).search(/[1-9]/) }
}
export function sigDigits(dec) {
  const { all, first } = split(dec)
  return first < 0 ? 0 : all.replace(/0+$/, '').length - first
}
// Round half up at n significant digits; zeros at the end of a fraction are dropped.
export function sigRound(dec, n) {
  const { neg, ip, all, first } = split(dec)
  if (first < 0) return '0'
  if (all.length - first <= n) return dec
  const kept = all.slice(0, first + n)
  let s = (BigInt(kept) + (all[first + n] >= '5' ? 1n : 0n)).toString().padStart(kept.length, '0')
  const intLen = ip.length + (s.length - kept.length)
  if (s.length < intLen) s = s.padEnd(intLen, '0')
  let out = s.slice(0, intLen) + (s.length > intLen ? `.${s.slice(intLen)}` : '')
  if (out.includes('.')) out = out.replace(/0+$/, '').replace(/\.$/, '')
  return (neg ? '-' : '') + out
}

const SUP = { '-': '⁻', 0: '⁰', 1: '¹', 2: '²', 3: '³', 4: '⁴', 5: '⁵', 6: '⁶', 7: '⁷', 8: '⁸', 9: '⁹' }
export const sup = (k) => String(k).split('').map((c) => SUP[c]).join('')

// a × 10^k with n significant digits, for a number too long to write out
function sci(dec, n) {
  const { neg, ip, all, first } = split(dec)
  if (first < 0) return '0'
  let k = ip.length - 1 - first
  const digs = all.slice(first)
  let a = sigRound(`${digs[0]}.${digs.slice(1) || '0'}`, n)
  if (a === '10') { a = '1'; k += 1 }
  return `${neg ? '-' : ''}${a} × 10${sup(k)}`
}

// A decimal text as the slides print a number: U+2212, a thin space from five digits up.
export function show(dec) {
  const neg = dec.startsWith('-')
  const [ip, ...rest] = (neg ? dec.slice(1) : dec).split('.')
  const grouped = /^\d{5,}$/.test(ip) ? ip.replace(/\B(?=(\d{3})+(?!\d))/g, THIN) : ip
  return (neg ? MINUS : '') + [grouped, ...rest].join('.').replace(/-/g, MINUS)
}
const fit = (dec, n, max) => {
  const plain = sigDigits(dec) > n ? sigRound(dec, n) : dec
  return show(plain.replace('-', '').length > max ? sci(dec, Math.min(n, 15)) : plain)
}

// The value a pattern stores: in full up to 17 significant digits, else 15.
export const storedText = (p) => {
  const dec = exactDecimal(p)
  return fit(dec, sigDigits(dec) <= 17 ? 17 : 15, 22)
}
// The step to the next float (away from zero), two significant digits.
export const stepExact = (p) => decimalOf(1, parts(p).power - 23)
export const stepText = (p) => fit(stepExact(p), 2, 14)
// The digits (1.xxx, 8 significant digits) times the power of two.
export function digitsText(p) {
  const { sign, m, power } = parts(p)
  if (!m) return '0'
  const digits = sigRound(decimalOf(m, -23), 8)
  const meaning = power < 0 && power >= -24 ? ` (÷ ${fmt(2 ** -power)})` : ''
  return `${sign ? MINUS : ''}${digits} × 2${sup(power)}${meaning}`
}
export const digitsOnly = (p) => sigRound(decimalOf(parts(p).m, -23), 8)
// The step as a share of the number: the number is m steps.
export function shareText(p) {
  const { m } = parts(p)
  if (!m) return ''
  return `1 in ${m >= 1e6 ? `${fmt(Number((m / 1e6).toPrecision(2)))} million` : fmt(Number(m.toPrecision(2)))}`
}

// What was typed: a number, or null. A hyphen is read as a minus.
export function parseAsked(raw) {
  const t = String(raw ?? '').trim().replace(/[\u2212\u2013]/g, '-').replace(/[\s\u2009\u202f]/g, '').replace(',', '.')
  if (!/^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(t)) return null
  const x = Number(t)
  return { text: t, x, tooLarge: !Number.isFinite(Math.fround(x)) }
}
// (a zero keeps no sign: the slides never print "−0")
export const askedText = (t) => show(String(t).replace(/^\+/, '').replace(/^-(?=[0.]*(e|$))/i, ''))
