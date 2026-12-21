/*
 * fits.js — the arithmetic the fitting demos share, written as the slides
 * write it (sums over the rows), so a number on a demo can be redone by hand.
 *
 *   sumSquares(values, mu)            S = Σ (y_i − μ)²
 *   lineFit(x, y)                     least squares: a, b, S, the means, Σ(x − x̄)²,
 *                                     sigmaI = √(S ÷ (N − 2)), sigmaA = sigmaI ÷ √Σ(x − x̄)²
 *   lineS(x, y, a, b)                 S of a trial line; lineGrad: [∂S/∂a, ∂S/∂b]
 *   descend(x, y, a, b, eta, n)       n steps of gradient descent: rows [a, b, S]
 *   descendOne(x, y, a, b, eta, n)    one row per step, in order (stochastic gradient descent)
 *   steepness(x)                      how fast the gradient changes across and along the
 *                                     valley of S(a, b): the eigenvalues of 2 [[Σx², Σx], [Σx, N]]
 *   polyFit(x, y, degree)             least-squares polynomial by Householder QR on
 *                                     u = (x − mid) ÷ half-width; returns value(x) and S
 *
 * Checked against the P10 data (data2027/p10_yearly_means.json, 2015–2024,
 * x = year − 2015): a = 0.1052, b = 7.559, S = 4.189, sigmaI = 0.7236,
 * sigmaA = 0.0797; steepness 584.35 and 5.647; degree 9: S = 0, 211.11 °C in
 * 2025 (figures/src/data2027/p10_10_fitting_by_gradient_descent.py prints the same).
 */
export const sum = (list) => list.reduce((s, v) => s + v, 0)
export const mean = (list) => sum(list) / list.length
export const sumSquares = (values, mu) => values.reduce((s, v) => s + (v - mu) ** 2, 0)

export function lineS(x, y, a, b) {
  let s = 0
  for (let i = 0; i < x.length; i++) s += (y[i] - a * x[i] - b) ** 2
  return s
}
// The misses are data minus model, d_i = y_i − (a x_i + b): ∂S/∂a = −2 Σ d_i x_i, ∂S/∂b = −2 Σ d_i.
export function lineGrad(x, y, a, b) {
  let ga = 0
  let gb = 0
  for (let i = 0; i < x.length; i++) {
    const d = y[i] - a * x[i] - b
    ga -= 2 * d * x[i]
    gb -= 2 * d
  }
  return [ga, gb]
}

export function lineFit(x, y) {
  const n = x.length
  const xbar = mean(x)
  const ybar = mean(y)
  let sxx = 0
  let sxy = 0
  for (let i = 0; i < n; i++) { sxx += (x[i] - xbar) ** 2; sxy += (x[i] - xbar) * (y[i] - ybar) }
  const a = sxy / sxx
  const b = ybar - a * xbar
  const S = lineS(x, y, a, b)
  const sigmaI = n > 2 ? Math.sqrt(S / (n - 2)) : NaN
  return { n, a, b, S, xbar, ybar, sxx, sigmaI, sigmaA: sigmaI / Math.sqrt(sxx), Sflat: sumSquares(y, ybar) }
}

export function descend(x, y, a0, b0, eta, n) {
  let a = a0
  let b = b0
  const rows = [[a, b, lineS(x, y, a, b)]]
  for (let k = 0; k < n; k++) {
    const [ga, gb] = lineGrad(x, y, a, b)
    a -= eta * ga
    b -= eta * gb
    rows.push([a, b, lineS(x, y, a, b)])
  }
  return rows
}
// Step k uses row (k − 1) mod N only: a ← a + η · 2 d x, b ← b + η · 2 d.
export function descendOne(x, y, a0, b0, eta, n) {
  let a = a0
  let b = b0
  const rows = [[a, b, lineS(x, y, a, b)]]
  for (let k = 0; k < n; k++) {
    const i = k % x.length
    const d = y[i] - a * x[i] - b
    a += eta * 2 * d * x[i]
    b += eta * 2 * d
    rows.push([a, b, lineS(x, y, a, b)])
  }
  return rows
}

export function steepness(x) {
  const h11 = 2 * x.reduce((s, v) => s + v * v, 0)
  const h22 = 2 * x.length
  const h12 = 2 * sum(x)
  const tr = h11 + h22
  const det = h11 * h22 - h12 * h12
  const root = Math.sqrt(tr * tr - 4 * det)
  return { across: (tr + root) / 2, along: (tr - root) / 2 }
}

// Least squares by Householder QR: A (n × p, rows), y (n) → coefficients (p).
function lsq(A, y) {
  const n = A.length
  const p = A[0].length
  const R = A.map((r) => r.slice())
  const b = y.slice()
  for (let k = 0; k < p; k++) {
    let norm = 0
    for (let i = k; i < n; i++) norm += R[i][k] * R[i][k]
    norm = Math.sqrt(norm)
    if (norm === 0) continue
    const alpha = R[k][k] > 0 ? -norm : norm
    const v = new Array(n).fill(0)
    for (let i = k; i < n; i++) v[i] = R[i][k]
    v[k] -= alpha
    let vv = 0
    for (let i = k; i < n; i++) vv += v[i] * v[i]
    if (vv === 0) continue
    for (let j = k; j < p; j++) {
      let s = 0
      for (let i = k; i < n; i++) s += v[i] * R[i][j]
      s = (2 * s) / vv
      for (let i = k; i < n; i++) R[i][j] -= s * v[i]
    }
    let s = 0
    for (let i = k; i < n; i++) s += v[i] * b[i]
    s = (2 * s) / vv
    for (let i = k; i < n; i++) b[i] -= s * v[i]
  }
  const c = new Array(p).fill(0)
  for (let k = p - 1; k >= 0; k--) {
    let s = b[k]
    for (let j = k + 1; j < p; j++) s -= R[k][j] * c[j]
    c[k] = s / R[k][k]
  }
  return c
}

export function polyFit(x, y, degree) {
  const lo = Math.min(...x)
  const hi = Math.max(...x)
  const mid = (lo + hi) / 2
  const half = (hi - lo) / 2 || 1
  const u = (v) => (v - mid) / half
  const row = (v) => { const r = [1]; for (let k = 1; k <= degree; k++) r.push(r[k - 1] * u(v)); return r }
  const c = lsq(x.map(row), y)
  const value = (v) => { let s = 0; const t = u(v); for (let k = degree; k >= 0; k--) s = s * t + c[k]; return s }
  let S = 0
  for (let i = 0; i < x.length; i++) S += (y[i] - value(x[i])) ** 2
  return { degree, value, S }
}

// The years from `from` (to `to`) of a file { years, means }: x = year − x0.
export function yearsFrom(d, from, x0 = from, to = Infinity) {
  if (!d?.years || !d?.means) return null
  const years = []
  const y = []
  d.years.forEach((yr, i) => { if (yr >= from && yr <= to && Number.isFinite(d.means[i])) { years.push(yr); y.push(d.means[i]) } })
  return years.length ? { years, x: years.map((v) => v - x0), y } : null
}
