/*
 * stats.js — the numbers that describe one column, as week 8 defines them
 * (the mean, the variance with N − 1, the median, percentiles by the
 * course's rule, the box plot's whiskers), for the demos that recompute
 * them as a value moves. The fits of week 10 are in fits.js.
 *
 *   sum(xs)  mean(xs)
 *   sumSquares(xs)        Σ (x_i − x̄)², the deviations from the list's own mean
 *   variance(xs)          the same ÷ (N − 1)       sd(xs)  its root
 *   median(xs)            the middle of the sorted values
 *   percentile(xs, 0.25)  the course's rule: share × N places along the sorted
 *                         values; a whole number, halfway between that value and
 *                         the next; otherwise the next value up
 *   box(xs)               { q1, median, q3, fences: [lo, hi], whiskers: [lo, hi],
 *                           beyond: [values outside the fences] }; a fence is
 *                           1.5 box lengths from the box
 *
 * Checked against figures/src/data2027/p8_08_describing_data_and_probability.py
 * on the 342 body masses (data2027/p8_penguins.json, key body_mass_g): mean
 * 4201.75 g, s 801.95 g, median 4050 g; 5%, 25%, 50%, 75%, 95%: 3150, 3550,
 * 4050, 4750, 5650 g; fences 1750 and 6550 g, whiskers 2700 and 6300 g.
 */
export const sum = (xs) => xs.reduce((s, v) => s + v, 0)
export const mean = (xs) => sum(xs) / xs.length

export function sumSquares(xs) {
  const m = mean(xs)
  return xs.reduce((s, v) => s + (v - m) * (v - m), 0)
}
export const variance = (xs) => sumSquares(xs) / (xs.length - 1)
export const sd = (xs) => Math.sqrt(variance(xs))

const sorted = (xs) => xs.slice().sort((a, b) => a - b)

export function percentile(xs, share) {
  const s = sorted(xs)
  const places = share * s.length
  const k = Math.round(places)
  if (Math.abs(places - k) < 1e-9) return (s[Math.max(0, k - 1)] + s[Math.min(s.length - 1, k)]) / 2
  return s[Math.ceil(places) - 1]
}
export const median = (xs) => percentile(xs, 0.5)

export function box(xs) {
  const q1 = percentile(xs, 0.25)
  const q3 = percentile(xs, 0.75)
  const fences = [q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)]
  const inside = xs.filter((v) => v >= fences[0] && v <= fences[1])
  return {
    q1,
    median: median(xs),
    q3,
    fences,
    whiskers: [Math.min(...inside), Math.max(...inside)],
    beyond: sorted(xs.filter((v) => v < fences[0] || v > fences[1])),
  }
}

// The greatest common step of a list of whole numbers (25 for masses weighed to 25 g).
export function gridOf(xs) {
  const gcd = (a, b) => (b ? gcd(b, a % b) : Math.abs(a))
  return xs.reduce((g, v) => gcd(g, Math.round(v)), 0) || 1
}
