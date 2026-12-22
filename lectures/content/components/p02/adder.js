/*
 * adder.js — the arithmetic of GateAdder.vue, gate by gate (week P2).
 *
 *   fullAdder(a, b, cin)     the five gates: { s1, c1, sum, c2, carry }
 *   chain(A, B, width, k)    eight full adders after k carry moves
 *   movesToSettle(A, B, w)   the carry moves until nothing changes
 *
 * A carry move: every block reads the carry its right neighbour showed a
 * moment ago and shows its own. From carries all 0 the chain of 7 + 1 settles
 * after 3 moves, 127 + 1 after 7, 255 + 1 after 8 (the eighth leaves the chain).
 */
export function fullAdder(a, b, cin) {
  const s1 = a ^ b            // half adder 1: XOR
  const c1 = a & b            //               AND
  const sum = s1 ^ cin        // half adder 2: XOR
  const c2 = s1 & cin         //               AND
  const carry = c1 | c2       // OR
  return { s1, c1, sum, c2, carry }
}

// The bits of v, index 0 the ones.
export const bitsOf = (v, width) => Array.from({ length: width }, (_, i) => Math.floor(v / 2 ** i) % 2)
export const valueOf = (bits) => bits.reduce((s, b, i) => s + b * 2 ** i, 0)

function move(a, b, c) {
  const next = [0]
  for (let i = 0; i < a.length; i++) next.push(fullAdder(a[i], b[i], c[i]).carry)
  return next
}

export function movesToSettle(A, B, width) {
  const a = bitsOf(A, width)
  const b = bitsOf(B, width)
  let c = new Array(width + 1).fill(0)
  for (let n = 0; n <= width; n++) {
    const next = move(a, b, c)
    if (next.every((v, i) => v === c[i])) return n
    c = next
  }
  return width
}

// After k moves: carries[i] is the carry into column i (carries[width] leaves the chain).
export function chain(A, B, width, k) {
  const a = bitsOf(A, width)
  const b = bitsOf(B, width)
  const needed = movesToSettle(A, B, width)
  const done = Math.max(0, Math.min(k, needed))
  let carries = new Array(width + 1).fill(0)
  for (let n = 0; n < done; n++) carries = move(a, b, carries)
  const sum = a.map((_, i) => fullAdder(a[i], b[i], carries[i]).sum)
  return { a, b, carries, sum, needed, done, settled: done >= needed, carryOut: carries[width] }
}
