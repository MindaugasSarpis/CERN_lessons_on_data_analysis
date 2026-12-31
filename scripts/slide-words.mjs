#!/usr/bin/env node
/**
 * slide-words.mjs — the words of prose on each slide, to keep slides schematic
 * (CLAUDE.md rule 17; lecturer, 1 Dec 2026: "quite a lot of words on each slide …
 * I ended up skipping slides because they are quite wordy").
 *
 *   node scripts/slide-words.mjs <slug|file.md> [--max 25] [--all] [--prose] [--summary]
 *
 * Counted: the text a room reads: prose, slot text of components, table cells,
 * the visible string props of components (MachineCheck's asked, tool, hand …;
 * not ids, classes, sources or settings) and a DataCard's fields from
 * datasets.json (31 Dec 2026, so that busy shared components show in the count).
 * Not counted: frontmatter, speaker notes, code fences, math ($…$, $$…$$), HTML
 * tags, <MCQ>, <VideoPlayer>, the `# ` title and `## ` card headings.
 * --prose: the older count (no tables, no props, no DataCard), the one
 * check-style.mjs uses. --summary: one line, the main path's mean and max.
 * Prints `slide  words  title` for every slide over --max (every slide with --all);
 * exit 1 when a slide of the main path (before "For the Curious" / "Check
 * Yourself") is over --max.
 */
import { readFile } from 'node:fs/promises';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { splitSlides } from './timing-model.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const CONTENT = join(ROOT, 'lectures', 'content');
const args = process.argv.slice(2);
const maxAt = args.indexOf('--max');
const target = args.find((a, i) => !a.startsWith('--') && !(maxAt >= 0 && i === maxAt + 1));
const MAX = maxAt >= 0 ? Number(args[maxAt + 1]) : 25;
const ALL = args.includes('--all');
const PROSE = args.includes('--prose');
const SUMMARY = args.includes('--summary');
if (!target) { console.error('usage: node scripts/slide-words.mjs <slug|file.md> [--max 25] [--all]'); process.exit(2); }

let files;
if (target.endsWith('.md')) files = [resolve(target)];
else {
  const deck = JSON.parse(await readFile(join(CONTENT, 'decks.json'), 'utf8')).decks.find((d) => d.slug === target || d.slug.startsWith(`${target}-`));
  if (!deck) { console.error(`no deck ${target} in decks.json`); process.exit(2); }
  files = deck.srcs.map((s) => join(CONTENT, 'slides', s));
}

/** Words of prose a room reads on one slide. */
export function proseWords(content) {
  const text = content
    .replace(/<!--[\s\S]*?-->/g, ' ')
    .replace(/^(```|~~~)[\s\S]*?^\1\s*$/gm, ' ')
    .replace(/\$\$[\s\S]*?\$\$/g, ' ')
    .replace(/\$[^$\n]+\$/g, ' ')
    .replace(/<(MCQ|VideoPlayer|style|script)\b[\s\S]*?(\/>|<\/\1>)/g, ' ')
    .replace(/<[^>]+>/g, ' ')
    .split('\n')
    .filter((l) => !/^\s*\|/.test(l) && !/^\s*#{1,2}\s/.test(l))
    .join(' ')
    .replace(/[*_`>\-=[\](){}|]/g, ' ');
  return text.split(/\s+/).filter((w) => /[\p{L}\p{N}]/u.test(w)).length;
}

// String props a room does not read: identities, sources, settings, layout.
const HIDDEN_PROPS = new Set(['id', 'deck', 'src', 'href', 'class', 'style', 'sync', 'part', 'unit', 'mode', 'kind',
  'color', 'colour', 'layout', 'name', 'type', 'size', 'width', 'height', 'alt', 'at', 'start', 'key', 'key-at',
  'keyAt', 'lang', 'fit', 'tone', 'variant', 'icon', 'poster', 'data', 'spec', 'view', 'ref', 'slot', 'v-click',
  'v-after', 'transition', 'position', 'align', 'family', 'figure', 'file']);
const datasets = JSON.parse(await readFile(join(CONTENT, 'datasets.json'), 'utf8'));
const count = (t) => String(t ?? '').replace(/[*_`>\-=[\](){}|]/g, ' ').split(/\s+/).filter((w) => /[\p{L}\p{N}]/u.test(w)).length;

/** Words a room reads on one slide, components and tables included. */
export function visibleWords(content) {
  const body = content.replace(/<!--[\s\S]*?-->/g, ' ').replace(/^(```|~~~)[\s\S]*?^\1\s*$/gm, ' ');
  let words = proseWords(content);
  for (const line of body.split('\n')) {                     // table cells (not the |--| row)
    if (/^\s*\|/.test(line) && !/^\s*\|[\s:|-]+\|\s*$/.test(line)) words += count(line.replace(/\$[^$\n]+\$/g, ' '));
  }
  for (const m of body.matchAll(/<([A-Z][A-Za-z0-9]*)\b([^>]*?)\/?>/g)) {   // a component's visible string props
    const [, tag, attrs] = m;
    if (tag === 'MCQ' || tag === 'VideoPlayer') continue;
    for (const a of attrs.matchAll(/(?:^|\s)([A-Za-z][\w-]*)="([^"]*)"/g)) {
      if (!HIDDEN_PROPS.has(a[1])) words += count(a[2]);
    }
    if (tag === 'DataCard') {
      const id = /\bid="([^"]+)"/.exec(attrs)?.[1], deck = /\bdeck="([^"]+)"/.exec(attrs)?.[1];
      const e = datasets[id] || {}, c = e.common || {}, o = e.decks?.[deck] || {};
      words += [o.what, c.maker, c.address, c.licence, o.columns_used, c.size, c.mark, o.row_reading].map(count).reduce((x, y) => x + y, 0);
    }
  }
  return words;
}

const CURIOUS = /^#\s+(For\s+the\s+\*\*Curious\*\*|Check\s+\*\*Yourself\*\*)\s*$/m;
let n = 0, over = 0, offPath = false;
const main = [];
for (const f of files) {
  for (const s of splitSlides(await readFile(f, 'utf8'))) {
    n += 1;
    if (CURIOUS.test(s.content)) offPath = true;
    const words = PROSE ? proseWords(s.content) : visibleWords(s.content);
    if (!offPath) main.push(words);
    const title = (s.content.match(/^#\s+(.+)$/m) || [, ''])[1].replace(/\*\*/g, '').trim();
    if (!SUMMARY && (ALL || words > MAX)) console.log(`${String(n).padStart(4)}  ${String(words).padStart(4)}${offPath ? ' (off the main path)' : ''}  ${title}`);
    if (words > MAX && !offPath) over += 1;
  }
}
if (SUMMARY) {
  const mean = main.reduce((a, b) => a + b, 0) / (main.length || 1);
  console.log(`${target}  main path ${main.length} slides  mean ${mean.toFixed(1)}  max ${Math.max(0, ...main)}  over ${MAX}: ${over}`);
} else if (!ALL) console.log(`\n${over} slide(s) of the main path over ${MAX} words`);
process.exit(over ? 1 : 0);
