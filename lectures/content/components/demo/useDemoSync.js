/*
 * useDemoSync.js — one state for a demo, the same in the presenter's window
 * and in the audience's.
 *
 *   const state = useDemoSync('MissSquares', { mu: props.mu })
 *   state.mu = 8.5            // every window showing this slide follows
 *   state.$reset()            // back to the opening state (the props)
 *   state.$live               // false in the overview, the next-slide preview and print
 *
 * `name` is the component's name; add a suffix for a second copy on one
 * slide. The key is name + the slide's number, so the same component on two
 * slides keeps two states.
 *
 * How it travels: the states live in one of Slidev's shared states
 * (createSyncState, the mechanism that carries the page and the clicks), a
 * map of key → the state as JSON. In a built deck Slidev sends it over a
 * BroadcastChannel to the other windows of the same browser. Two things are
 * added here: a "hello" channel, on which a window opened later asks for the
 * states already changed, and the same channel as the carrier under
 * `slidev dev`, where Slidev sends only its own states through the server.
 *
 * Restored on re-entry: the map outlives the slide, so coming back to a slide
 * shows the state it was left in; a reload starts from the opening state.
 * The overview, the presenter's preview of the next slide, print and export
 * get a private copy of the opening state and never send or receive.
 *
 * Only plain data goes into a state (numbers, strings, booleans, arrays and
 * objects of them): it is compared and sent as JSON.
 */
import { onBeforeUnmount, reactive, toRaw, toValue, watch } from 'vue'
import { useSlideContext } from '@slidev/client'
import { createSyncState } from '@slidev/client/state/syncState.ts'

const CHANNEL = 'course-demo-state'
let hub = null

function openHub() {
  if (hub) return hub
  const shared = createSyncState({}, {}, false)
  shared.init(CHANNEL)
  let hello = null
  if (typeof BroadcastChannel !== 'undefined') {
    hello = new BroadcastChannel(`${CHANNEL}:hello`)
    hello.onmessage = ({ data }) => {
      if (data?.type === 'hello') {
        const s = { ...toRaw(shared.state) }
        if (Object.keys(s).length) hello.postMessage({ type: 'state', state: s })
      } else if (data?.type === 'state' && data.state) {
        shared.onUpdate(data.state)
      }
    }
    hello.postMessage({ type: 'hello' })
    // Under the dev server Slidev's own channel is not opened: carry the map here.
    // (A value that arrives is a string equal to the one held, so nothing echoes.)
    if (__SLIDEV_HAS_SERVER__) {
      watch(shared.state, () => hello.postMessage({ type: 'state', state: { ...toRaw(shared.state) } }), { deep: true })
    }
  }
  hub = shared.state
  return hub
}

const clone = (v) => JSON.parse(JSON.stringify(v))

function inPrint() {
  if (typeof location === 'undefined') return true
  return /[?&]print\b/.test(location.search) || /\/(print|export)(\/|$)/.test(location.pathname + location.hash)
}

export function useDemoSync(name, initialState) {
  const opening = clone(toValue(initialState))
  const target = clone(opening)
  let ctx = null
  let page = 0
  try {
    const c = useSlideContext()
    ctx = c.$renderContext?.value
    page = c.$page?.value ?? 0
  } catch { /* outside a slide: a private state */ }
  const live = (ctx === 'slide' || ctx === 'presenter') && !inPrint()

  Object.defineProperty(target, '$live', { value: live, enumerable: false })
  Object.defineProperty(target, '$reset', {
    enumerable: false,
    value: () => { Object.assign(state, clone(opening)) },
  })
  const state = reactive(target)
  if (!live) return state

  const map = openHub()
  const key = `${name}@${page}`
  const apply = (json) => {
    if (!json || json === JSON.stringify(state)) return
    try { Object.assign(state, JSON.parse(json)) } catch { /* not ours */ }
  }
  apply(map[key])                                   // re-entry, or a window opened later
  const stopOut = watch(state, () => {
    const json = JSON.stringify(state)
    if (map[key] !== json) map[key] = json
  }, { deep: true, flush: 'sync' })
  const stopIn = watch(() => map[key], apply, { flush: 'sync' })
  onBeforeUnmount(() => { stopOut(); stopIn() })
  return state
}
