/*
 * demo-digest.js — the two checksums TextBytes prints under its prop `digest`,
 * each from a list of bytes, at once (no crypto.subtle: that one answers later
 * and only on a secure address).
 *
 *   adler32(bytes)   "1d042e11"   8 lowercase hex digits, zlib's rule: a starts
 *                    at 1 and b at 0; for each byte a = (a + byte) mod 65521,
 *                    b = (b + a) mod 65521; the number is b · 65536 + a. The
 *                    CERN Open Data portal writes it so: adler32:e4717bbe.
 *   sha256(bytes)    64 lowercase hex digits (FIPS 180-4)
 *
 * `bytes` is an array of numbers 0 to 255 or a Uint8Array.
 *
 * Numbers checked (data2027/p01_record328.json, line 2 with its line end, 235 bytes):
 *   adler32 1d042e11, sha256 db8238cb437850f0c0ef4b72b66ea2c17563ee06df68cfe6ef8649f30876d62a;
 *   with 138.48 in place of 138.47: adler32 1de32e12,
 *   sha256 c14e4c456e1e7c0a0977ea6097d40b4d50ea2cf7ee7786e3b661f32f88f66713.
 *   Also "" and "abc" (the standard's examples) and 2002 random lists (0 to
 *   299 bytes, one of 5000, one of 70 000) against Node's crypto and Python's zlib.
 */
const MOD = 65521

export function adler32(bytes) {
  let a = 1
  let b = 0
  for (const v of bytes) {
    a = (a + v) % MOD
    b = (b + a) % MOD
  }
  return (b * 65536 + a).toString(16).padStart(8, '0')
}

// The first 32 bits of the fractional parts of the cube roots of the first 64 primes.
const K = new Uint32Array([
  0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
  0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
  0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
  0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
  0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
  0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
  0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
  0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
])
const rotr = (x, n) => (x >>> n) | (x << (32 - n))

export function sha256(bytes) {
  const n = bytes.length
  // the bytes, then 80, zeros up to a whole 64, the last 8 bytes the length in bits
  const block = new Uint8Array(Math.ceil((n + 9) / 64) * 64)
  block.set(bytes)
  block[n] = 0x80
  const view = new DataView(block.buffer)
  view.setUint32(block.length - 8, Math.floor(n / 0x20000000))
  view.setUint32(block.length - 4, (n * 8) >>> 0)
  const H = new Uint32Array([0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19])
  const w = new Uint32Array(64)
  for (let at = 0; at < block.length; at += 64) {
    for (let i = 0; i < 16; i++) w[i] = view.getUint32(at + 4 * i)
    for (let i = 16; i < 64; i++) {
      const s0 = rotr(w[i - 15], 7) ^ rotr(w[i - 15], 18) ^ (w[i - 15] >>> 3)
      const s1 = rotr(w[i - 2], 17) ^ rotr(w[i - 2], 19) ^ (w[i - 2] >>> 10)
      w[i] = w[i - 16] + s0 + w[i - 7] + s1
    }
    let [a, b, c, d, e, f, g, h] = H
    for (let i = 0; i < 64; i++) {
      const t1 = (h + (rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25)) + ((e & f) ^ (~e & g)) + K[i] + w[i]) | 0
      const t2 = ((rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22)) + ((a & b) ^ (a & c) ^ (b & c))) | 0
      h = g
      g = f
      f = e
      e = (d + t1) | 0
      d = c
      c = b
      b = a
      a = (t1 + t2) | 0
    }
    H[0] += a; H[1] += b; H[2] += c; H[3] += d; H[4] += e; H[5] += f; H[6] += g; H[7] += h
  }
  return Array.from(H, (v) => v.toString(16).padStart(8, '0')).join('')
}

export const DIGESTS = { adler32, sha256 }
