/*
 * useSlideTag.js — a slide form puts its corner tag on its slide: it adds a
 * class to the slide's layout element, and custom-slides.css draws the tag
 * (the same place and style as `class: demo`, `room`, `live`, `cern`).
 *
 *   const root = useSlideTag('quick-check')      // <div ref="root">
 */
import { onMounted, onUpdated, ref } from 'vue'

export function useSlideTag(name) {
  const root = ref(null)
  const mark = () => root.value?.closest?.('.slidev-layout')?.classList.add(name)
  onMounted(mark)
  onUpdated(mark)
  return root
}
