/*
 * stats.js — the few statistical functions the demos share.
 *
 *   erf(x), erfc(x)          the error function and 1 − erf, to about 1e-13
 *   gaussArea(z)             the share of a Gaussian between −z and +z: erf(z ÷ √2)
 *   gaussPdf(x, mu, sigma)   the height of the Gaussian curve
 *   sd(list)                 the standard deviation with N − 1
 *   tableStats(first, bars)  mean and s of counts given as bars (bars[k] values equal to first + k)
 *   bin(values, start, width, count)   a histogram, the left edge included
 *
 * Checked against Python's math.erf: erf(1 ÷ √2) = 0.682689492137,
 * erf(2 ÷ √2) = 0.954499736104, erf(3 ÷ √2) = 0.997300203937,
 * erf(1.96 ÷ √2) = 0.950004209704, erfc(4 ÷ √2) = 6.33424836662e-5.
 */
const SQRT_PI = Math.sqrt(Math.PI)

// The power series for |x| < 3, the continued fraction of erfc beyond it.
export function erfc(x) {
  if (!Number.isFinite(x)) return x > 0 ? 0 : x < 0 ? 2 : NaN
  if (x < 0) return 2 - erfc(-x)
  if (x < 3) return 1 - erf(x)
  // Lentz's method on erfc(x) = exp(−x²) ÷ √π × 1 ÷ (x + (1/2) ÷ (x + 1 ÷ (x + (3/2) ÷ (x + …))))
  const tiny = 1e-300
  let f = x
  let c = x
  let d = 0
  for (let k = 1; k < 200; k++) {
    const a = k / 2
    d = x + a * d
    if (d === 0) d = tiny
    c = x + a / c
    if (c === 0) c = tiny
    d = 1 / d
    const delta = c * d
    f *= delta
    if (Math.abs(delta - 1) < 1e-15) break
  }
  return Math.exp(-x * x) / (SQRT_PI * f)
}

export function erf(x) {
  if (!Number.isFinite(x)) return x > 0 ? 1 : x < 0 ? -1 : NaN
  if (x < 0) return -erf(-x)
  if (x >= 3) return 1 - erfc(x)
  let term = x
  let total = x
  for (let n = 1; n < 200; n++) {
    term *= (-x * x) / n
    const add = term / (2 * n + 1)
    total += add
    if (Math.abs(add) < 1e-17 * Math.abs(total)) break
  }
  return (2 / SQRT_PI) * total
}

export const gaussArea = (z) => erf(Math.abs(z) / Math.SQRT2)
export const gaussPdf = (x, mu, sigma) => Math.exp(-0.5 * ((x - mu) / sigma) ** 2) / (sigma * Math.sqrt(2 * Math.PI))

export function sd(list) {
  const n = list.length
  if (n < 2) return 0
  let m = 0
  for (const v of list) m += v
  m /= n
  let ss = 0
  for (const v of list) ss += (v - m) ** 2
  return Math.sqrt(ss / (n - 1))
}

export function tableStats(first, bars) {
  let n = 0
  let sum = 0
  for (let k = 0; k < bars.length; k++) { n += bars[k]; sum += bars[k] * (first + k) }
  const mean = n ? sum / n : 0
  let ss = 0
  for (let k = 0; k < bars.length; k++) ss += bars[k] * (first + k - mean) ** 2
  return { n, mean, s: n > 1 ? Math.sqrt(ss / (n - 1)) : 0 }
}

export function bin(values, start, width, count) {
  const out = new Array(count).fill(0)
  for (const v of values) {
    const k = Math.floor((v - start) / width + 1e-9)
    if (k >= 0 && k < count) out[k] += 1
  }
  return out
}
