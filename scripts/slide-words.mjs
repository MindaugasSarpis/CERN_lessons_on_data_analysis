#!/usr/bin/env node
/**
 * slide-words.mjs — the words of prose on each slide, to keep slides schematic
 * (CLAUDE.md rule 17; lecturer, 1 Dec 2026: "quite a lot of words on each slide …
 * I ended up skipping slides because they are quite wordy").
 *
 *   node scripts/slide-words.mjs <slug|file.md> [--max 25] [--all]
 *
 * Counted: the text a room reads. Not counted: frontmatter, speaker notes, code
 * fences, math ($…$, $$…$$), tables, HTML tags, components (<MCQ …/>, <img>,
 * <VideoPlayer>), the `# ` title and `## ` card headings.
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

const CURIOUS = /^#\s+(For\s+the\s+\*\*Curious\*\*|Check\s+\*\*Yourself\*\*)\s*$/m;
let n = 0, over = 0, offPath = false;
for (const f of files) {
  for (const s of splitSlides(await readFile(f, 'utf8'))) {
    n += 1;
    if (CURIOUS.test(s.content)) offPath = true;
    const words = proseWords(s.content);
    const title = (s.content.match(/^#\s+(.+)$/m) || [, ''])[1].replace(/\*\*/g, '').trim();
    if (ALL || words > MAX) console.log(`${String(n).padStart(4)}  ${String(words).padStart(4)}${offPath ? ' (off the main path)' : ''}  ${title}`);
    if (words > MAX && !offPath) over += 1;
  }
}
if (!ALL) console.log(`\n${over} slide(s) of the main path over ${MAX} words`);
process.exit(over ? 1 : 0);
