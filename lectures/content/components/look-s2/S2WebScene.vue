<!--
  S2WebScene: the toolkit's scene of the World Wide Web (slidev-addon-visuals,
  the core `web`: servers, the network between them, pages, a request that
  runs to a server and a copy of the page that comes back) on a lecture slide
  (look proposal, r27-s2). In Lecture 3 it shows what one line of the NASA
  log records: one request answered by one server.

    <S2WebScene fallback="/figures/photo_s2_web_still.png" />

  Needs WebGL2. Without it, in the overview, in print, under
  prefers-reduced-motion or after a lost context it shows `fallback`, a still
  of the same scene (the library's golden picture "busy"). It runs only while
  its slide is shown and starts again on entry. No sound in a lecture.
  The wrapper follows the talks' own (outreach_talks, WebScene.vue).
-->
<script setup>
import { ref, computed, watch, onMounted, onUnmounted } from 'vue'
import { useIsSlideActive, useSlideContext } from '@slidev/client'

const props = defineProps({ fallback: { type: String, default: '' } })
const root = ref(null)
const canvas = ref(null)
const isActive = useIsSlideActive()
const { $renderContext } = useSlideContext()
const isLive = computed(() => $renderContext.value === 'slide' || $renderContext.value === 'presenter')
const failed = ref(false)
const showFallback = computed(() => failed.value || !isLive.value)
const still = computed(() => (import.meta.env.BASE_URL || '/').replace(/\/$/, '') + props.fallback)

let sc = null
let mounted = false
let create = null
function fallBack() { failed.value = true; sc?.dispose(); sc = null }
async function boot() {
  if (sc || failed.value || !isLive.value) return
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || new URLSearchParams(location.search).has('s2-still')) { failed.value = true; return }
  try {
    create ??= (await import('slidev-addon-visuals/web')).createWebScene
    if (!mounted || sc) return
    sc = create(canvas.value, root.value, { onLost: fallBack, sound: false })
  } catch { sc = null; failed.value = true }
}
async function activate() {
  await boot()
  if (!sc) return
  sc.restart()
  sc.setPaused(document.hidden || !isActive.value)
}
watch(isActive, (active) => { if (!mounted) return; if (active) activate(); else sc?.setPaused(true) })
const onVisibility = () => sc?.setPaused(document.hidden || !isActive.value)
onMounted(() => { mounted = true; document.addEventListener('visibilitychange', onVisibility); if (isActive.value) activate() })
onUnmounted(() => { mounted = false; document.removeEventListener('visibilitychange', onVisibility); sc?.dispose(); sc = null })
</script>

<template>
  <div ref="root" class="s2-scene" data-scene="web">
    <canvas v-show="!showFallback" ref="canvas" aria-hidden="true"></canvas>
    <img v-if="fallback && showFallback" :src="still" alt="">
  </div>
</template>

<style scoped>
.s2-scene { position: absolute; inset: 0; background: #000; overflow: hidden; z-index: 0; }
.s2-scene canvas, .s2-scene img { position: absolute; inset: 0; width: 100%; height: 100%; display: block; object-fit: cover; }
</style>
