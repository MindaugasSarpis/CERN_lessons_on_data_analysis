/**
 * axis.ts — a lecture drawn as an axis: its slides from the first to the
 * last, a tick where each part begins, and the slide that is shown.
 *
 * The parts are the deck's `layout: section` slides; a part's name is the
 * keyword of its title (`# Information in **Bits**` → "Bits"). Read from
 * Slidev's own list of slides, so the axis is right in a build, in dev and in
 * the presenter's window. Used by global-top.vue (the thin axis at the foot of
 * every slide) and by layouts/section.vue (the same axis with the parts'
 * names).
 */
import { computed } from 'vue'
import { useSlideContext } from '@slidev/client'

export interface AxisPart { no: number, name: string, title: string, from: number, to: number }

const plain = (t: string) => t.replace(/<[^>]+>/g, '').replace(/[*_`]/g, '').replace(/\s+/g, ' ').trim()

export function useLectureAxis() {
  const { $slidev } = useSlideContext()
  const slides = computed(() => ($slidev?.nav?.slides ?? []) as any[])
  const total = computed(() => slides.value.length)
  const parts = computed<AxisPart[]>(() => {
    const out: AxisPart[] = []
    for (const r of slides.value) {
      const info = r.meta?.slide ?? {}
      if (info.frontmatter?.layout !== 'section') continue
      const raw = String(info.title ?? info.frontmatter?.title ?? '')
      const key = raw.match(/\*\*(.+?)\*\*/)
      if (out.length) out[out.length - 1].to = r.no - 1
      out.push({ no: out.length + 1, name: plain(key ? key[1] : raw), title: plain(raw), from: r.no, to: total.value })
    }
    return out
  })
  /** The place of slide `no` on an axis from 0 to 1. */
  const at = (no: number) => (total.value > 1 ? (no - 1) / (total.value - 1) : 0)
  return { slides, total, parts, at }
}
