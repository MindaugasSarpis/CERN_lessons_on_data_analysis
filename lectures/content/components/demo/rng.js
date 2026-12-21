/*
 * rng.js — seeded random numbers for the demos, so a speaker note can quote
 * what a press of "draw again" shows.
 *
 *   const r = rng(2027)
 *   r.next()            a number in [0, 1)
 *   r.uniform(a, b)     in [a, b)
 *   r.int(n)            0 … n − 1
 *   r.normal(mu, sigma) a Gaussian draw (Box–Muller, two uniforms a draw)
 *   r.pick(list)        one item
 *   r.shuffle(list)     a shuffled copy (Fisher–Yates)
 *
 * The generator is mulberry32: 32 bits of state, the same sequence in every
 * browser. mulberry32(1)() = 0.6270739405881613 (checked in Node 24).
 */
export function mulberry32(seed) {
  let a = seed >>> 0
  return () => {
    a = (a + 0x6D2B79F5) | 0
    let t = Math.imul(a ^ (a >>> 15), 1 | a)
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296
  }
}

export function rng(seed = 1) {
  const next = mulberry32(seed)
  const api = {
    next,
    uniform: (a = 0, b = 1) => a + (b - a) * next(),
    int: (n) => Math.floor(next() * n),
    normal: (mu = 0, sigma = 1) => {
      const u = 1 - next()
      const v = next()
      return mu + sigma * Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v)
    },
    pick: (list) => list[Math.floor(next() * list.length)],
    shuffle: (list) => {
      const out = list.slice()
      for (let i = out.length - 1; i > 0; i--) {
        const j = Math.floor(next() * (i + 1))
        ;[out[i], out[j]] = [out[j], out[i]]
      }
      return out
    },
  }
  return api
}
