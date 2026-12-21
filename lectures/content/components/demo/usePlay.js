/*
 * usePlay.js — the "play" button of a demo that counts steps: 0 to `max` in
 * `ms` on a logarithmic clock, so the first steps are seen one by one and
 * the last hundreds pass quickly.
 *
 *   const play = usePlay({ max: () => 500, get: () => state.n, set: (n) => (state.n = n) })
 *   play.toggle()    start from the step shown (from 0 when it is at the end), or pause
 *   play.stop()      before any other change of the step
 *   play.on          a ref: playing now
 *
 * With "reduce motion" set, play goes to the end at once.
 */
import { onBeforeUnmount, ref, toValue } from 'vue'

export function usePlay({ max, get, set, ms = 4000 }) {
  const on = ref(false)
  let raf = 0
  let t0 = 0
  const top = () => toValue(max)
  const stepAt = (u) => (u >= 1 ? top() : Math.max(0, Math.floor((top() + 1) ** u - 1)))
  const timeOf = (n) => (Math.log(n + 1) / Math.log(top() + 1)) * ms
  function stop() {
    if (raf) cancelAnimationFrame(raf)
    raf = 0
    on.value = false
  }
  function frame(now) {
    const u = (now - t0) / ms
    const n = stepAt(u)
    if (n !== get()) set(n)
    if (u >= 1) { stop(); return }
    raf = requestAnimationFrame(frame)
  }
  function toggle() {
    if (on.value) { stop(); return }
    if (typeof window !== 'undefined' && window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) { set(top()); return }
    const from = get() >= top() ? 0 : get()
    set(from)
    t0 = performance.now() - timeOf(from)
    on.value = true
    raf = requestAnimationFrame(frame)
  }
  onBeforeUnmount(stop)
  return { on, toggle, stop }
}
