<script setup lang="ts">
import { computed, ref, onMounted } from 'vue'
import { useSlideContext } from '@slidev/client'
import manifest from '../../decks.json'

// The cover is the landing hero carried into the deck: same black, same type,
// same staggered line-in, same corner labels. Every lecture cover has the same
// markdown (author #, course #, lecture ##, aims badge #####), and this layout
// re-casts it — the lecture title becomes the hero, the course title a small
// link home. Spec: docs/superpowers/specs/2026-10-05-decks-match-landing-design.md
//
// A 2027 cover (kit contract 2026-12-21, section 2) has no markdown body: its
// frontmatter is `layout: cover`, `title` and `aims: [...]`. gen-entries.mjs
// puts `courseTerm` and `courseWeek` into the deck's headmatter (Slidev's
// `$slidev.configs`), and this layout draws the cover from them (the second
// template and the last style block): the course and the term at the top,
// "Lecture N", the title set as it is written (a title holds symbols: D⁰ is
// not d⁰) at a size chosen by its length, the aims as words, and the course
// as an axis of its lectures with this one marked, the presenter under it.
// A 2026 cover (no `courseWeek`) is drawn from its markdown, unchanged.

const { $slidev, $frontmatter } = useSlideContext()
const configs = computed(() => ($slidev?.configs ?? {}) as Record<string, any>)
const is2027 = computed(() => configs.value.courseWeek != null)
const AIM_WORDS: Record<string, string> = {
  'tool-agnosticism': 'tool-agnosticism',
  reproducibility: 'reproducibility',
  automation: 'automation',
  'data-and-files': 'efficient work with data and files',
}
const aims = computed(() => {
  const raw = ($frontmatter as any)?.aims ?? []
  const list = Array.isArray(raw) ? raw : String(raw).split(',')
  return list.map((a: string) => AIM_WORDS[String(a).trim()] ?? String(a).trim()).filter(Boolean)
})
const heroWords = computed(() => String(configs.value.title ?? '').trim().split(/\s+/).filter(Boolean))
// The 2027 cover: the title's size by its length, and the course's lectures.
const heroTitle = computed(() => String(configs.value.title ?? '').trim())
const heroSize = computed(() => {
  const n = heroTitle.value.length
  return n <= 18 ? 'xl' : n <= 30 ? 'lg' : n <= 44 ? 'md' : 'sm'
})
const lectures = computed(() => (manifest.decks as any[]).filter((d) => d.edition === 2027))
const lectureNo = computed(() => Number(configs.value.courseWeek))
const courseHome = computed(() => (import.meta.env.BASE_URL || '/').replace(/[^/]+\/$/, '') || '/')
const coverRoot = ref<HTMLElement | null>(null)
const mounted = ref(false)

// "LECTURE 02 · BLOCK A" from the manifest, matched on the deck title (set by
// gen-entries.mjs from decks.json, so it works in dev and build). The combined
// authoring deck has its own title → no match → no label.
const deckLabel = computed(() => {
  const title = $slidev?.configs?.title
  const i = manifest.decks.findIndex((d: { title: string }) => d.title === title)
  if (i < 0) return ''
  const d = manifest.decks[i]
  // The number in the slug, as the landing shows it (gen-landing.mjs), so an
  // unused number (no deck 13 since 9 Nov 2026) does not shift the later ones.
  const n = d.slug.split('-')[0]
  if (is2027.value) return `Week ${configs.value.courseWeek} · Block ${d.block}`
  return `Lecture ${n} · Block ${d.block}`
})
// Same text as the landing's top-right corner (scripts/gen-landing.mjs);
// a 2027 deck's term comes from decks.json through gen-entries.mjs.
const term = computed(() => (is2027.value ? configs.value.courseTerm : 'Autumn 2026'))

onMounted(() => {
  const el = coverRoot.value
  if (!el) return
  const reduce = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches

  // Split the hero title into words, each in a clipping wrapper, so they rise
  // in one after another like the landing title's lines.
  const hero = el.querySelector<HTMLElement>('.cover-content h2')
  if (hero && !hero.dataset.split) {
    hero.dataset.split = '1'
    const words = (hero.textContent || '').trim().split(/\s+/)
    hero.textContent = ''
    words.forEach((w, i) => {
      const wrap = document.createElement('span')
      wrap.className = 'w-wrap'
      const inner = document.createElement('span')
      inner.className = 'w'
      inner.style.setProperty('--i', String(i))
      inner.textContent = w
      wrap.appendChild(inner)
      hero.appendChild(wrap)
      if (i < words.length - 1) hero.appendChild(document.createTextNode(' '))
    })
  }
  if (reduce) mounted.value = true
  else requestAnimationFrame(() => requestAnimationFrame(() => { mounted.value = true }))

  // The course title links back to the landing page (one path segment up from
  // the deck base), for every deck without editing each cover's markdown.
  const home = (import.meta.env.BASE_URL || '/').replace(/[^/]+\/$/, '') || '/'
  const h1s = Array.from(el.querySelectorAll<HTMLElement>('.cover-content h1'))
  const title = h1s.find((h) => /Best Research and Data Analysis/i.test(h.textContent || ''))
  if (title && !title.dataset.homeLink) {
    title.dataset.homeLink = '1'
    title.classList.add('cover-home-link')
    title.setAttribute('role', 'link')
    title.setAttribute('tabindex', '0')
    title.setAttribute('title', 'Course home')
    const go = () => { window.location.href = home }
    title.addEventListener('click', go)
    title.addEventListener('keydown', (e: KeyboardEvent) => {
      if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); go() }
    })
  }
})
</script>

<template>
  <div v-if="is2027" class="slidev-layout cover cover-2027">
    <div class="c27-top">
      <a class="c27-course" :href="courseHome" title="Course home">{{ manifest.course }}</a>
      <span>{{ term }}</span>
    </div>
    <div class="c27-main">
      <div class="c27-no">Lecture {{ lectureNo }}</div>
      <h1 class="c27-title" :class="'c27-' + heroSize">{{ heroTitle }}</h1>
      <p v-if="aims.length" class="c27-aims">Aims: {{ aims.join(', ') }}</p>
    </div>
    <div class="c27-foot">
      <div v-if="lectures.length > 1" class="c27-axis" aria-hidden="true">
        <span
          v-for="(d, i) in lectures" :key="d.slug" class="c27-tick"
          :class="{ now: i + 1 === lectureNo, past: i + 1 < lectureNo }"
        ><i></i>{{ i + 1 }}</span>
      </div>
      <div class="c27-who">{{ manifest.presenter }}</div>
    </div>
  </div>
  <div v-else class="slidev-layout cover cover-root" :class="{ 'is-mounted': mounted }" ref="coverRoot">
    <div class="corner corner-tr" aria-hidden="true">{{ term }}</div>
    <div v-if="deckLabel" class="corner corner-br" aria-hidden="true">{{ deckLabel }}</div>

    <div class="cover-content">
      <template v-if="is2027">
        <h1>{{ manifest.presenter }}</h1>
        <h1>{{ manifest.course }}</h1>
        <h2 data-split="1"><template v-for="(w, i) in heroWords" :key="i"><span class="w-wrap"><span class="w" :style="{ '--i': i }">{{ w }}</span></span>{{ i < heroWords.length - 1 ? ' ' : '' }}</template></h2>
        <p v-if="aims.length" class="cover-aims">{{ aims.join(' · ') }}</p>
      </template>
      <slot v-else />
    </div>
  </div>
</template>

<style scoped>
.cover-root {
  position: relative;
  width: 100%;
  height: 100%;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 2.4rem 4rem;
}

/* Corner labels — the landing's .corner */
.corner {
  position: absolute;
  right: 4rem;
  color: var(--dim);
  font-size: 0.62rem;
  font-weight: 500;
  text-transform: uppercase;
  letter-spacing: 0.14em;
  opacity: 0;
  transition: opacity 1s var(--ease) 0.9s;
}
.corner-tr { top: 2.2rem; }
.corner-br { bottom: 2.2rem; }
.is-mounted .corner { opacity: 1; }

/* Re-cast the cover markdown into the hero order with flex `order`:
   author kicker → course link → hero lecture title → aims badge → rest. */
.cover-content {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  max-width: 88%;
}

/* # Dr. … — the landing's kicker */
.cover-root :deep(.cover-content h1:first-child) {
  order: 1;
  font-size: 0.7rem;
  font-weight: 500;
  color: var(--accent);
  text-transform: uppercase;
  letter-spacing: 0.12em;
  line-height: 1.4;
  margin: 0 0 0.35rem;
}

/* # Best Research … — small, dim, links home */
.cover-root :deep(.cover-content h1:not(:first-child)) {
  order: 2;
  font-size: 0.7rem;
  font-weight: 500;
  color: var(--dim);
  text-transform: uppercase;
  letter-spacing: 0.12em;
  line-height: 1.4;
  margin: 0 0 1.6rem;
}
.cover-root :deep(.cover-home-link) {
  cursor: pointer;
  width: fit-content;
  border-bottom: 1px solid transparent;
  transition: color 0.35s var(--ease), border-color 0.35s var(--ease);
}
.cover-root :deep(.cover-home-link:hover),
.cover-root :deep(.cover-home-link:focus-visible) {
  color: var(--accent);
  border-bottom-color: var(--accent);
  outline: none;
}

/* ## Lecture title — the hero */
.cover-root :deep(.cover-content h2) {
  order: 3;
  margin: 0;
  font-size: 3.7rem;
  font-weight: 700;
  line-height: 0.98;
  letter-spacing: -0.02em;
  text-transform: uppercase;
  color: var(--fg);
  text-wrap: balance;
}
.cover-root :deep(.w-wrap) {
  display: inline-block;
  overflow: hidden;
  vertical-align: top;
  /* Room for descender-free caps; the clip must not cut accents (Š). */
  padding-top: 0.06em;
  margin-top: -0.06em;
}
.cover-root :deep(.w) {
  display: inline-block;
  transform: translateY(112%);
  transition: transform 0.9s var(--ease);
  transition-delay: calc(0.15s + var(--i) * 0.09s);
}
.cover-root.is-mounted :deep(.w) { transform: translateY(0); }

/* ##### aims badge (and any extra line such as L07's "Inspired by") */
.cover-root :deep(.cover-content h3),
.cover-root :deep(.cover-content h5),
.cover-root :deep(.cover-content p) {
  order: 4;
  margin: 1.8rem 0 0;
  font-size: 0.7rem;
  font-weight: 500;
  color: var(--dim);
  letter-spacing: 0.08em;
  opacity: 0;
  transition: opacity 1s var(--ease) 0.7s;
}
.cover-root :deep(.cover-content h5 + h5) { margin-top: 0.6rem; }
.cover-root.is-mounted :deep(.cover-content h3),
.cover-root.is-mounted :deep(.cover-content h5),
.cover-root.is-mounted :deep(.cover-content p) { opacity: 1; }

@media (prefers-reduced-motion: reduce) {
  .corner,
  .cover-root :deep(.w),
  .cover-root :deep(.cover-content h3),
  .cover-root :deep(.cover-content h5),
  .cover-root :deep(.cover-content p) { transition: none; }
}
</style>

<style>
/* The cover of a 2027 deck. Every rule names .cover-2027. */
.course-2027 .slidev-layout.cover-2027 {
  display: grid;
  grid-template-rows: auto 1fr auto;
  height: 100%;
  padding: 1.85rem 3.25rem 1.6rem;
  background: var(--bg);
  color: var(--fg);
}
.course-2027 .cover-2027 .c27-top {
  display: flex;
  justify-content: space-between;
  gap: 2rem;
  padding-right: 4.2rem;                 /* the menu's two buttons */
  font-size: 1rem;
  color: var(--fg-2);
}
.course-2027 .cover-2027 .c27-course { color: var(--fg-2); border: none; text-decoration: none; }
.course-2027 .cover-2027 .c27-course:hover,
.course-2027 .cover-2027 .c27-course:focus-visible { color: var(--accent); outline: none; }
.course-2027 .cover-2027 .c27-main { align-self: center; padding-bottom: 0.4rem; }
.course-2027 .cover-2027 .c27-no { font-size: 1.5rem; font-weight: 600; color: var(--accent); margin-bottom: 0.7rem; }
.course-2027 .cover-2027 .c27-title {
  margin: 0;
  padding: 0;
  font-weight: 600;
  line-height: 1.02;
  letter-spacing: -0.032em;
  color: var(--fg);
  text-wrap: balance;
}
.course-2027 .cover-2027 .c27-xl { font-size: 6rem; }
.course-2027 .cover-2027 .c27-lg { font-size: 5rem; }
.course-2027 .cover-2027 .c27-md { font-size: 4rem; }
.course-2027 .cover-2027 .c27-sm { font-size: 3.2rem; line-height: 1.06; }
.course-2027 .cover-2027 .c27-aims { margin: 1.3rem 0 0; font-size: 1.25rem; line-height: 1.3; color: var(--fg-2); }
/* The course as an axis: one tick a lecture, the lectures given filled, this one marked. */
.course-2027 .cover-2027 .c27-axis {
  display: grid;
  grid-auto-flow: column;
  grid-auto-columns: minmax(0, 1fr);
  border-top: 1.5px solid var(--hair-strong);
}
.course-2027 .cover-2027 .c27-tick {
  position: relative;
  padding-top: 0.75rem;
  font-size: 0.9rem;
  font-variant-numeric: tabular-nums;
  line-height: 1;
  color: var(--dim);
}
.course-2027 .cover-2027 .c27-tick i {
  position: absolute;
  left: 0;
  top: 0;
  width: 1.5px;
  height: 0.5rem;
  background: var(--hair-strong);
}
.course-2027 .cover-2027 .c27-tick.past i { background: var(--dim); }
.course-2027 .cover-2027 .c27-tick.now { color: var(--accent); font-weight: 700; }
.course-2027 .cover-2027 .c27-tick.now i { width: 100%; height: 0.3rem; top: -1.5px; background: var(--accent); }
.course-2027 .cover-2027 .c27-who { margin-top: 0.9rem; font-size: 1rem; color: var(--fg-2); }
</style>
