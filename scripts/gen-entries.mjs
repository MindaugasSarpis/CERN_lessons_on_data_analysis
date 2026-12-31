#!/usr/bin/env node
/**
 * gen-entries.mjs — generate one Slidev entry file per deck from decks.json.
 *
 * Entries live in lectures/content/ as `deck.<slug>.md`, co-located with the
 * custom theme AND the public/ dir — both are resolved relative to the entry's
 * directory at build time, so the entry MUST sit beside them (a bare
 * slides/L0X.md build drops the theme AND can't resolve /figures/* — see
 * project memory). The `deck.` prefix keeps cleanup from ever touching the
 * hand-authored entries (lessons_…, staging.md). Each entry carries ALL the
 * deck-level config (theme, router, colour scheme, addons, title, duration) —
 * this is the ONLY place it lives, besides what every deck shares in the
 * theme's `slidev.defaults` (fonts, tab title and icon, timer mode;
 * theme/package.json) — then imports its lecture source file(s) with `src:`.
 * A lecture file's cover frontmatter is just `layout: cover` + `title:` (+ a
 * `python:` block on runner decks, which the addon reads from slide 1 = that
 * cover); any deck-level key written there is dead once the file is imported
 * (Slidev takes config from the entry's headmatter alone).
 *
 * A deck with a glossary (lectures/content/glossary/NN.md) gets its generated
 * glossary slides, `glossary.<slug>.md` (scripts/gen-glossary.mjs, which also
 * rewrites the workbook's glossary page), imported AFTER all its srcs: the
 * glossary is the very end of the deck.
 *
 * A deck of the 2027 edition (`"edition": 2027` in decks.json) also gets
 * `courseTerm` (the deck's `term`, else the manifest's top-level `term`,
 * "Autumn 2027") and `courseWeek` (the deck's `week`, else the number of its
 * slug) in its headmatter, which Slidev passes to `$slidev.configs`: the
 * cover (theme/layouts/cover.vue) prints them. The names are chosen so that
 * no slide's own frontmatter uses them (a headmatter key also lands on every
 * slide of the first src). The cover's `aims:` stay in the cover's own
 * frontmatter; an aim outside the course's four is a warning.
 *
 * A deck may name a head file (`"head": "NN_Title.head.yaml"` in decks.json,
 * a file beside its slides): YAML lines of deck-level config for that deck
 * alone (Lecture 1 of 2027: the stage engine's `stage:` block and the clips'
 * `videos:` block). They are written into the entry's headmatter after the
 * keys every deck gets; an `addons:` block in the head file replaces the
 * default addons. Comment lines and blank lines are left out. The rule of
 * the headmatter holds for it too: no per-slide keys (`layout`, `class`,
 * `transition`, `space`, …). A deck without `head` is written as before.
 */
import { existsSync } from 'node:fs';
import { readFile, writeFile, readdir, unlink } from 'node:fs/promises';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { genGlossary } from './gen-glossary.mjs';
import { estimateDeck } from './timing-model.mjs';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const CONTENT = join(ROOT, 'lectures', 'content');
const SEMINARS = join(ROOT, 'lectures', 'workbook', 'docs', 'seminars');

const manifest = JSON.parse(await readFile(join(CONTENT, 'decks.json'), 'utf8'));

// slug → generated glossary slides file, for the decks that have a glossary
const glossaries = await genGlossary(manifest);

// Deck-level headmatter. The FIRST lecture is imported via `src:` inside the
// headmatter block itself, so the lecture's own cover becomes slide 1 —
// otherwise the headmatter block renders as an empty slide 1 and the cover
// slips to slide 2.
function headmatter(title, firstSrc, minutes, extra = [], head = []) {
  const ownAddons = head.some((l) => /^addons:/.test(l));
  return [
    '---',
    'theme: ./theme',
    // Hash router: GitHub Pages has no SPA rewrites, so history-mode slide
    // URLs (/<slug>/5) 404 on reload. Hash routes (/<slug>/#/5) always hit
    // the deck's real index.html.
    'routerMode: hash',
    // NO per-slide keys (class, transition, background, …) here: because
    // `src:` sits in this same headmatter block, the parser applies EVERY key
    // of this block as a frontmatter override to EVERY slide of the first
    // imported lecture (main entry wins over the slide's own frontmatter).
    // `class: text-left` here silently killed each slide's own
    // `class: text-center/text-size-*`. The cover's background is the
    // cover layout's default (theme/layouts/cover.vue), so nothing to set.
    // No `mermaid:` key either — it is not a Slidev config option; mermaid
    // fences render natively.
    'colorSchema: dark',
    ...(ownAddons ? [] : [
      'addons:',
      '  - slidev-addon-python-runner',
      // the 3D explainers (<Explain3D name="…" />), pinned to a tag of the toolkit in package.json
      '  - slidev-addon-explain3d',
    ]),
    // No `defaults: preload: false` here (the combined 500-slide authoring
    // deck needs it; these per-deck builds don't): it stops Slidev from
    // pre-rendering prev/next (and, after 3s, all) slides, so every FIRST
    // visit to a slide fetched its JS+CSS chunk at click time — a visible
    // flicker on each first slide switch. Videos stay lazy either way
    // (VideoPlayer sets preload="none" and only sets src once active).
    `title: ${JSON.stringify(title)}`,
    // What presenter mode counts down from (the theme's default `timer:
    // countdown`). A deck-level key: like `theme` or `routerMode` it also
    // lands in the frontmatter of every slide of the first lecture, where
    // nothing reads it (Slidev 53; no slide, layout or component uses it).
    `duration: ${minutes}min`,
    ...extra,
    ...head,
    `src: ./slides/${firstSrc}`,
    '---',
  ].join('\n');
}

// The minutes a deck is planned to take: the lecture part of its `split`
// when decks.json gives one, else the timing model's estimate of its main
// path (scripts/timing-model.mjs, the numbers `pnpm timing` prints).
async function plannedMinutes(deck) {
  if (deck.split) return deck.split.lecture;
  let minutes = 0;
  for (const src of deck.srcs)
    minutes += estimateDeck(await readFile(join(CONTENT, 'slides', src), 'utf8'), { byNotes: deck.timing === 'notes' }).minutes;
  return minutes;
}

// The 2027 cover's term and week (see the header).
const AIMS = ['tool-agnosticism', 'reproducibility', 'automation', 'data-and-files'];
function edition2027Config(deck) {
  if (deck.edition !== 2027) return [];
  const term = deck.term ?? manifest.term;
  const week = deck.week ?? Number(deck.slug.slice(0, 2));
  if (!term) console.warn(`⚠ decks.json: no "term" for the 2027 deck ${deck.slug}`);
  return [`courseTerm: ${JSON.stringify(term ?? '')}`, `courseWeek: ${week}`];
}

// The lines of a deck's head file (see the header), comments and blank lines left out.
async function headLines(deck) {
  if (!deck.head) return [];
  const text = await readFile(join(CONTENT, 'slides', deck.head), 'utf8');
  return text.split(/\r?\n/).filter((l) => l.trim() && !/^\s*#/.test(l));
}

function entryContent(deck, minutes, head) {
  const [first, ...rest] = deck.srcs;
  const glossary = glossaries.get(deck.slug);
  const more = [...rest.map((s) => `./slides/${s}`), ...(glossary ? [`./${glossary}`] : [])]
    .map((p) => `\n---\nsrc: ${p}\n---\n`)
    .join('');
  return `${headmatter(deck.title, first, minutes, edition2027Config(deck), head)}\n${more}`;
}

// Clean out stale generated entries (only deck.*.md — never the hand-authored ones).
for (const f of await readdir(CONTENT)) {
  if (f.startsWith('deck.') && f.endsWith('.md')) await unlink(join(CONTENT, f));
}

// The cover's own `title:` is overridden by the entry's in the deck build, but
// it is what the combined authoring deck's TOC shows — warn when it drifts
// from the manifest (the deployed title) instead of letting the two diverge.
async function coverTitle(src) {
  const text = await readFile(join(CONTENT, 'slides', src), 'utf8');
  const fm = text.match(/^---\r?\n([\s\S]*?)\r?\n---/)?.[1] ?? '';
  const raw = fm.match(/^title:[ \t]*(.*)$/m)?.[1]?.trim();
  return raw == null ? null : raw.replace(/^(["'])(.*)\1$/, '$2');
}

// `aims: [a, b]` or a YAML list under `aims:` in the cover's frontmatter.
async function coverAims(src) {
  const text = await readFile(join(CONTENT, 'slides', src), 'utf8');
  const fm = text.match(/^---\r?\n([\s\S]*?)\r?\n---/)?.[1] ?? '';
  const inline = fm.match(/^aims:[ \t]*\[(.*)\][ \t]*$/m)?.[1];
  if (inline != null) return inline.split(',').map((a) => a.trim().replace(/^(["'])(.*)\1$/, '$2')).filter(Boolean);
  const block = fm.match(/^aims:[ \t]*\r?\n((?:[ \t]+-.*\r?\n?)+)/m)?.[1];
  return block ? block.split(/\r?\n/).map((l) => l.replace(/^\s*-\s*/, '').trim().replace(/^(["'])(.*)\1$/, '$2')).filter(Boolean) : [];
}

for (const deck of manifest.decks) {
  await writeFile(join(CONTENT, `deck.${deck.slug}.md`), entryContent(deck, await plannedMinutes(deck), await headLines(deck)), 'utf8');
  const t = await coverTitle(deck.srcs[0]);
  if (t !== deck.title)
    console.warn(`⚠ ${deck.srcs[0]}: cover title ${t === null ? 'missing' : JSON.stringify(t)} ≠ decks.json ${JSON.stringify(deck.title)}`);
  if (deck.edition === 2027) {
    const aims = await coverAims(deck.srcs[0]);
    if (!aims.length) console.warn(`⚠ ${deck.srcs[0]}: the 2027 cover has no aims: [...]`);
    for (const a of aims) if (!AIMS.includes(a)) console.warn(`⚠ ${deck.srcs[0]}: aim "${a}" is not one of ${AIMS.join(', ')}`);
  }
}

// Emit a lightweight lecture index consumed by the in-deck nav overlay
// (global-top.vue fetches `<base>/lectures.json`). Copied into every
// deck's build via public/, so each deck can link back home and to its siblings.
// Generated + gitignored.
//
// `seminar` is the number of the deck's paired workbook page
// (seminars/seminar_NN.md): `seminar` in decks.json when set (a number, or
// null for a lecture without one), else the deck's own number. It is emitted
// only when that page exists, so the menu can never link a 404; a page named
// explicitly in decks.json that is missing fails the build.
function seminarOf(deck, n) {
  const explicit = 'seminar' in deck;
  const no = explicit ? deck.seminar : n;
  if (no == null) return null;
  const page = `seminar_${String(no).padStart(2, '0')}.md`;
  if (existsSync(join(SEMINARS, page))) return no;
  if (explicit)
    throw new Error(`decks.json: ${deck.slug} is paired with seminars/${page}, which does not exist`);
  return null;
}

// $EDITION (build-all.mjs --edition 2027) lists the decks of that edition instead,
// all linked, numbered by their slug.
const EDITION = process.env.EDITION || '';
const lectureIndex = EDITION ? manifest.decks.filter((d) => String(d.edition) === EDITION).map((d, i) => ({
  n: i + 1, slug: d.slug, title: d.title, block: d.block, optional: false, draft: false, seminar: seminarOf(d, i + 1),
})) : manifest.decks.map((d, i) => ({
  n: i + 1,
  slug: d.slug,
  title: d.title,
  block: d.block,
  optional: !!d.optional,
  draft: !!d.draft,
  seminar: seminarOf(d, i + 1),
  allOnly: !!d.allOnly,
})).filter((d) => !d.allOnly).map(({ allOnly, ...d }) => d);  // the ☰ menu lists the course's decks only
await writeFile(
  join(CONTENT, 'public', 'lectures.json'),
  JSON.stringify({ blocks: manifest.blocks, decks: lectureIndex }),
  'utf8',
);

console.log(`Generated ${manifest.decks.length} entry files (lectures/content/deck.*.md) + public/lectures.json, ${glossaries.size} glossary file(s) + the workbook's glossary page`);
