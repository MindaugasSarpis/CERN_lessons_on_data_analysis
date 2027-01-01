<script>
// Module scope (runs once): state shared by every VideoPlayer instance.
import { ref } from 'vue'

// ---- session volume ---------------------------------------------------------
// `+` / `-` set a presenter-chosen level that sticks for every later clip in
// this browser (this module-scope ref is shared by all players, mirrored to
// localStorage), so one adjustment at the venue fixes the whole lecture. Until
// a key is pressed each clip uses its `volume` prop.
const VOLUME_KEY = 'video-player:volume'
const VOLUME_STEP = 0.1
const sessionVolume = ref(readStoredVolume())
function readStoredVolume() {
  try {
    const v = parseFloat(localStorage.getItem(VOLUME_KEY))
    return Number.isFinite(v) && v >= 0 && v <= 1 ? v : null
  } catch { return null }
}
function setSessionVolume(v) {
  sessionVolume.value = v
  try { localStorage.setItem(VOLUME_KEY, String(v)) } catch {}
}
</script>

<script setup>
import { ref, computed, watch, nextTick, onMounted, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'

// The one address of the videos, set at build time: `VITE_VIDEO_BASE=<url> pnpm build`
// (no trailing slash). Default: the GitHub release `videos`. The 2026 archive keeps the
// default in its built files; scripts/archive-2026.mjs pack --video-base repoints it.
const REMOTE_BASE = (import.meta.env.VITE_VIDEO_BASE || 'https://github.com/MindaugasSarpis/CERN_lessons_on_data_analysis/releases/download/videos').replace(/\/$/, '')

const props = defineProps({
  src:      { type: String, required: true },
  fallback: { type: String, default: '' },
  // Start playing when the slide becomes active. `false` = wait for the
  // presenter to press play (the clip still preloads so its first frame and
  // the controls are visible).
  autoplay: { type: Boolean, default: true },
  loop:     { type: Boolean, default: false },
  muted:    { type: Boolean, default: false },
  controls: { type: Boolean, default: true },
  // Native controls stay hidden and only appear while the pointer is over the
  // bottom control strip, or for a few seconds after a click/tap on the video.
  // `false` = controls always visible (when `controls` is on).
  autoHideControls: { type: Boolean, default: true },
  // Try the venue-quality `videos-hq/` copy first. Opt-in per clip: only
  // manifest `hq = true` entries have one; for any other clip the attempt
  // just 404s and races the fallback chain.
  hq:       { type: Boolean, default: false },
  // Playback volume, 0-1. Applied on every activation (the native bar can
  // still change it for the current clip).
  volume:   { type: Number, default: 0.2 },
  // Who made the clip, as one small line at the lower left of the picture
  // (the maker, the title, the year, the address). Empty = no line.
  credit:   { type: String, default: '' },
})

const base = import.meta.env.BASE_URL || '/'

const hqSrc = computed(() => `${base}videos-hq/${props.src}`)
const localSrc = computed(() => `${base}videos/${props.src}`)
const remoteSrc = computed(() => props.fallback || `${REMOTE_BASE}/${props.src}`)

// Source chain, front to back. `pnpm dev` serves the gitignored local copies,
// so prefer them there (fast, offline): the venue-quality HQ copy written by
// `pnpm videos:encode-hq` first, then the web copy, then the release. In the
// deployed build the local dirs are stripped (served from the GitHub release
// instead), so play straight from the release CDN — requesting an absent local
// file first only 404s and delays playback; the local entries stay at the back
// as the offline tier of a `--keep-videos` build. A build made with
// `VITE_VIDEOS_LOCAL_FIRST=1 pnpm build --keep-videos` prefers the kept local
// copies even in PROD — an offline backup that never waits on the venue network.
const preferRemote = import.meta.env.PROD && import.meta.env.VITE_VIDEOS_LOCAL_FIRST !== '1'
const chain = computed(() => {
  const local = props.hq ? [hqSrc.value, localSrc.value] : [localSrc.value]
  const order = preferRemote ? [remoteSrc.value, ...local] : [...local, remoteSrc.value]
  return [...new Set(order)]
})

const videoRef = ref(null)
const sourceRef = ref(null)
const chainIndex = ref(0)
const currentSrc = computed(() => chain.value[chainIndex.value])
const status = ref('idle')
const isActive = useIsSlideActive()
const hasBeenActive = ref(false)

// Only the real slide (and the presenter's main view) gets a <video>. The
// overview / next-slide preview render a static placeholder instead: the
// overview mounts every slide at once, so a video-heavy deck would put ~20
// media elements on a phone, and its copy of the CURRENT slide is "active"
// too, so it re-downloaded the clip being watched.
const { $renderContext } = useSlideContext()
const isLive = computed(() => $renderContext.value === 'slide' || $renderContext.value === 'presenter')

const mimeType = computed(() => {
  const ext = props.src.split('.').pop()?.toLowerCase()
  if (ext === 'webm') return 'video/webm'
  return 'video/mp4'
})

let switching = false
function onError() {
  if (switching || !hasBeenActive.value) return
  // A <source> error is only real once resource selection has given up
  // (NETWORK_NO_SOURCE). Chrome also fires stale ones — from the empty src the
  // element mounted with, or from a request it aborted itself to re-issue
  // with a Range header — while a fresh load is already in flight; acting on
  // those skips a working tier and can exhaust the chain.
  const video = videoRef.value
  if (video && video.networkState !== HTMLMediaElement.NETWORK_NO_SOURCE) return
  // Advance to the next source in the chain; give up when it is exhausted.
  if (chainIndex.value < chain.value.length - 1) {
    switching = true
    status.value = 'loading'
    chainIndex.value += 1
    nextTick(() => {
      videoRef.value?.load()
      switching = false
    })
  } else {
    status.value = 'error'
  }
}

function syncPlayback() {
  const video = videoRef.value
  if (!video) return
  if (isActive.value) {
    // First activation: attach source and start loading
    if (!hasBeenActive.value) {
      hasBeenActive.value = true
      status.value = 'loading'
      nextTick(() => videoRef.value?.load())
    }
    video.currentTime = 0
    video.volume = sessionVolume.value ?? props.volume
    if (!props.autoplay) {
      // Manual start: the presenter's click on the controls is the gesture,
      // so it may play with sound straight away.
      video.muted = props.muted
      return
    }
    video.muted = true
    video.play().then(() => {
      if (!props.muted) video.muted = false
    }).catch(() => {})
  } else {
    video.pause()
    video.muted = true
    video.currentTime = 0
  }
}

watch(isActive, syncPlayback, { immediate: true })

function onLoaded() {
  status.value = 'ready'
  syncPlayback()
}

// ---- auto-hiding controls -------------------------------------------------
// The native control bar sits along the bottom edge. We toggle the `controls`
// attribute itself (not CSS: the bar's DOM differs per browser), so it is
// simply absent until wanted: pointer inside the bottom strip → shown; pointer
// elsewhere or gone → hidden after a short grace; click/tap on the video →
// shown for a few seconds. When shown, the bar handles its own hit-testing —
// there is no overlay element to steal its clicks. Pointer tracking is done
// on `window`, not the player: Slidev's own navigation bar floats over the
// bottom of the slide and would otherwise swallow the hover.
const CONTROL_STRIP_PX = 72      // the native bar is ~50-60px tall
const HIDE_GRACE_MS = 700        // pointer left the strip
const CLICK_SHOW_MS = 3500       // after a click/tap
const wrapRef = ref(null)
const controlsVisible = ref(false)
const showControls = computed(() => props.controls && (!props.autoHideControls || controlsVisible.value))
let hideTimer = null
function scheduleHide(ms) {
  clearTimeout(hideTimer)
  hideTimer = setTimeout(() => { controlsVisible.value = false }, ms)
}
function reveal(ms) {
  clearTimeout(hideTimer)
  controlsVisible.value = true
  if (ms != null) scheduleHide(ms)
}
function onWindowMove(e) {
  if (!props.autoHideControls || !isActive.value || !wrapRef.value) return
  const r = wrapRef.value.getBoundingClientRect()
  const inside = e.clientX >= r.left && e.clientX <= r.right && e.clientY >= r.top && e.clientY <= r.bottom
  const inStrip = inside && e.clientY >= r.bottom - CONTROL_STRIP_PX
  if (inStrip) reveal()
  else if (controlsVisible.value) scheduleHide(HIDE_GRACE_MS)
}
function onPointerGone() {
  // Pointer left the player (or the window): no further mousemove will come.
  if (props.autoHideControls && controlsVisible.value) scheduleHide(HIDE_GRACE_MS)
}
function onVideoClick(e) {
  if (!props.autoHideControls) return
  const r = e.currentTarget.getBoundingClientRect()
  // A click inside the strip lands on the (now visible) native bar — leave it
  // to the browser. Elsewhere on the picture: reveal for a moment.
  if (e.clientY < r.bottom - CONTROL_STRIP_PX) reveal(CLICK_SHOW_MS)
}
function onVideoTouch() {
  if (props.autoHideControls) reveal(CLICK_SHOW_MS)
}

// ---- keyboard ---------------------------------------------------------------
// `p` toggles play/pause, `+` / `-` step the volume — all on the active
// slide's player and without revealing the control bar (Slidev binds
// space/arrows/o/d/g/f; these keys are free). `=` counts as `+` so the
// unshifted key works too; `_` likewise as `-`.
const BADGE_MS = 1200
const volumeBadge = ref(null)   // 0-100 while the badge is shown
let badgeTimer = null
function flashVolume(v) {
  volumeBadge.value = Math.round(v * 100)
  clearTimeout(badgeTimer)
  badgeTimer = setTimeout(() => { volumeBadge.value = null }, BADGE_MS)
}
function stepVolume(video, dir) {
  const next = Math.min(1, Math.max(0, Math.round((video.volume + dir * VOLUME_STEP) * 10) / 10))
  video.volume = next
  if (dir > 0 && video.muted && !props.muted) video.muted = false
  setSessionVolume(next)
  flashVolume(next)
}
function onKey(e) {
  if (!isActive.value || !isLive.value) return
  const key = e.key
  const isPlay = key === 'p' || key === 'P'
  const isUp = key === '+' || key === '='
  const isDown = key === '-' || key === '_'
  if (!isPlay && !isUp && !isDown) return
  if (e.metaKey || e.ctrlKey || e.altKey) return
  const t = e.target
  if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.isContentEditable)) return
  const video = videoRef.value
  if (!video) return
  e.preventDefault()
  if (isUp) return stepVolume(video, +1)
  if (isDown) return stepVolume(video, -1)
  if (video.paused) {
    video.muted = props.muted
    video.play().catch(() => {})
  } else {
    video.pause()
  }
}

onMounted(() => {
  window.addEventListener('keydown', onKey)
  window.addEventListener('mousemove', onWindowMove, { passive: true })
  document.documentElement.addEventListener('mouseleave', onPointerGone)
  // Source error events don't bubble to <video> on iOS Safari.
  // Attach error listener directly on the <source> DOM element.
  sourceRef.value?.addEventListener('error', onError)
  // The immediate watcher above may fire before refs are populated —
  // re-run once refs exist so the initially-active slide actually loads.
  syncPlayback()
})
onUnmounted(() => {
  window.removeEventListener('keydown', onKey)
  window.removeEventListener('mousemove', onWindowMove)
  document.documentElement.removeEventListener('mouseleave', onPointerGone)
  clearTimeout(hideTimer)
  clearTimeout(badgeTimer)
})
</script>

<template>
  <div ref="wrapRef" class="video-player" @mouseleave="onPointerGone">
    <div v-if="!isLive" class="video-placeholder">
      <svg class="video-placeholder-icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M9.5 7.5v9l7-4.5z" /></svg>
      <span class="video-status">{{ src }}</span>
    </div>
    <template v-else>
      <div v-if="status === 'loading' || status === 'idle'" class="video-status">Loading video&hellip;</div>
      <div v-if="status === 'error'" class="video-status video-error">
        <span class="video-status-label">Video not available</span>
        <code>{{ src }}</code>
      </div>
      <video
        ref="videoRef"
        :loop="loop"
        :controls="showControls"
        muted
        playsinline
        webkit-playsinline
        :preload="autoplay ? 'none' : 'auto'"
        @loadeddata="onLoaded"
        @error="onError"
        @click="onVideoClick"
        @touchstart.passive="onVideoTouch"
        :class="{ 'video-ready': status === 'ready' }"
      >
        <source ref="sourceRef" :src="hasBeenActive ? currentSrc : ''" :type="mimeType" />
      </video>
      <div v-if="credit" v-show="!controlsVisible" class="video-credit">{{ credit }}</div>
      <Transition name="volume-badge">
        <div v-if="volumeBadge !== null" class="volume-badge" aria-live="polite">
          <span class="volume-badge-label">{{ volumeBadge === 0 ? 'Muted' : 'Volume' }}</span>
          <span class="volume-badge-value">{{ volumeBadge }}%</span>
        </div>
      </Transition>
    </template>
  </div>
</template>

<style scoped>
.video-player {
  position: absolute;
  inset: 0;
  display: flex;
  justify-content: center;
  align-items: center;
  background: var(--bg);
}
.video-player video {
  display: block;
  width: 100%;
  height: 100%;
  /* Fill the slide edge-to-edge with no letterbox strip. `contain` left thin
     black bars on clips that weren't exactly 16:9; `cover` fills the frame
     (minimal crop) so video slides are truly full-screen. */
  object-fit: cover;
  /* keep in layout so iOS Safari loads it, but hide visually until ready */
  opacity: 0;
  pointer-events: none;
}
.video-player video.video-ready {
  opacity: 1;
  pointer-events: auto;
}
/* Chrome on the course tokens (theme/styles/tokens.css): uppercase tracked
   labels in --dim, hairline borders, no shadow/blur. Sizing above is fixed. */
.video-status {
  position: absolute;
  padding: 2rem;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.5rem;
  font-family: var(--font-sans);
  font-size: 0.72rem;
  font-weight: 500;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--dim);
}
.video-status code {
  font-family: var(--font-mono);
  font-size: 0.72rem;
  letter-spacing: 0;
  text-transform: none;
  color: var(--fg-2);
  background: transparent;
  padding: 0;
}
.volume-badge {
  /* Top-left: the top-right corner holds the deck's home / lecture-menu buttons. */
  position: absolute;
  top: 1rem;
  left: 1rem;
  display: flex;
  align-items: baseline;
  gap: 0.6rem;
  padding: 0.35rem 0.7rem;
  border-radius: 4px;
  border: 1px solid var(--hair-strong);
  background: rgba(5, 5, 7, 0.78);  /* palette-ignore: the shade over a video picture */
  color: var(--fg);
  font-family: var(--font-sans);
  pointer-events: none;
}
.video-credit {
  /* Lower left: the lower right corner holds the slide's corner tag. Hidden
     while the native control bar is shown, which takes the same strip. */
  position: absolute;
  left: 1rem;
  bottom: 0.7rem;
  max-width: 75%;
  padding: 0.15rem 0.5rem;
  border-radius: 4px;
  background: rgba(5, 5, 7, 0.62);  /* palette-ignore: the shade over a video picture */
  color: var(--fg-2);
  font-family: var(--font-sans);
  font-size: 0.72rem;
  line-height: 1.3;
  pointer-events: none;
}
.volume-badge-label {
  font-size: 0.72rem;
  font-weight: 500;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--dim);
}
.volume-badge-value {
  font-size: 1rem;
  font-variant-numeric: tabular-nums;
  color: var(--accent);
}
.volume-badge-enter-active,
.volume-badge-leave-active {
  transition: opacity 0.35s var(--ease);
}
.volume-badge-enter-from,
.volume-badge-leave-to {
  opacity: 0;
}
.video-error .video-status-label {
  color: var(--warn);
}
.video-placeholder {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 0.9rem;
  color: var(--dim);
}
.video-placeholder .video-status {
  position: static;
  padding: 0;
  font-family: var(--font-mono);
  letter-spacing: 0;
  text-transform: none;
}
.video-placeholder-icon {
  width: 4rem;
  height: 4rem;
  fill: none;
  stroke: currentColor;
  stroke-width: 1;
  stroke-linejoin: round;
  border: 1px solid var(--hair-strong);
  border-radius: 50%;
  padding: 0.6rem;
}
@media (prefers-reduced-motion: reduce) {
  .volume-badge-enter-active,
  .volume-badge-leave-active {
    transition: none;
  }
}
</style>
