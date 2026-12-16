#!/usr/bin/env node
/**
 * check-style.mjs — the style gate of docs/style-guide.md, run by `pnpm qa`.
 *
 *   node scripts/check-style.mjs [--only a,b] [--quiet]
 *
 * For every deck in decks.json it checks the slide sources against the style
 * guide (lecturer, 14 Dec 2026: "The style, visuals, language should be
 * centralized and even across the entire slide deck"). A deck marked
 * `"style": 2027` in decks.json fails on any finding; the other decks (the
 * 2026 edition) only report, so the live site keeps deploying.
 *
 * Rules (style-guide section in brackets):
 *   card-colour   a card class other than card-primary                     [3]
 *   emoji         an emoji in a `# ` title or `## ` heading, except the
 *                 system labels of house rule 12 (💻 🍎 🪟 with zsh/Git Bash/
 *                 macOS/Windows)                                             [3]
 *   gradient      gradient-text                                            [3]
 *   layout        layout fact, center, statement or intro                  [3]
 *   inline-style  an inline style= with a size, font or grid              [3]
 *   minus         a hyphen used as a minus before a digit in prose          [5]
 *   question      a title ending in "?" on the main path                    [1]
 *   objectives    a "Learning Objectives" slide                             [2]
 *   speaker       a note in the old `Speaker:` form                         [7]
 *   words         more than 25 words of prose on a main-path slide          [3]
 *   note          a main-path slide without a note ending in (~N min)       [7]
 *   skeleton      cover not first, quote not second, no Recap, or Recap /
 *                 For the Curious / Check Yourself out of order             [2]
 */
import { readFile } from 'node:fs/promises';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { splitSlides } from './timing-model.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const CONTENT = join(ROOT, 'lectures', 'content');
const argv = process.argv.slice(2);
const opt = (n) => { const i = argv.indexOf(n); return i > -1 ? argv[i + 1] : null; };
const ONLY = opt('--only') ? opt('--only').split(',') : null;
const QUIET = argv.includes('--quiet');
const MAX_WORDS = 25;

/** Words of prose a room reads on one slide (the same count as slide-words.mjs). */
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

const EMOJI = /\p{Extended_Pictographic}/u;
const SYSTEM_LABEL = /(💻|🍎|🪟)\s*\*\*[^*]*(zsh|Git Bash|macOS|Windows)[^*]*\*\*/;
const CURIOUS = /^#\s+For\s+the\s+\*\*Curious\*\*\s*$/m;
const CHECK = /^#\s+Check\s+\*\*Yourself\*\*\s*$/m;
const RECAP = /^#\s+\**Recap\b/m;

/** The text of a slide that a room reads: no notes, code, math or inline code. */
function readable(content) {
  return content
    .replace(/<!--[\s\S]*?-->/g, ' ')
    .replace(/^(```|~~~)[\s\S]*?^\1\s*$/gm, ' ')
    .replace(/\$\$[\s\S]*?\$\$/g, ' ')
    .replace(/\$[^$\n]+\$/g, ' ')
    .replace(/`[^`\n]*`/g, ' ');
}

export function checkDeck(slides) {
  const out = [];
  const add = (n, rule, detail) => out.push({ slide: n, rule, detail });
  let offPath = false;
  let recapAt = -1, curiousAt = -1, checkAt = -1;
  slides.forEach((s, i) => {
    const n = i + 1;
    const c = s.content;
    const fmLayout = ((s.frontmatter || '').match(/^layout:\s*(\S+)/m) || [])[1];
    if (CURIOUS.test(c)) { curiousAt = n; offPath = true; }
    if (CHECK.test(c)) { checkAt = n; offPath = true; }
    if (RECAP.test(c) && recapAt < 0) recapAt = n;
    const title = (c.match(/^#\s+(.+)$/m) || [, ''])[1].replace(/\*\*/g, '').trim();

    for (const m of c.matchAll(/class="([^"]*)"/g)) {
      const classes = m[1].split(/\s+/);
      const bad = classes.filter((k) => /^card-(secondary|accent|info|success|warning)$/.test(k));
      if (bad.length) add(n, 'card-colour', bad.join(' '));
      if (classes.includes('gradient-text')) add(n, 'gradient', 'gradient-text');
    }
    for (const line of c.replace(/<!--[\s\S]*?-->/g, '').split('\n')) {
      if (/^\s*#{1,2}\s/.test(line) && EMOJI.test(line) && !SYSTEM_LABEL.test(line)) add(n, 'emoji', line.trim().slice(0, 60));
    }
    const layout = fmLayout || (c.match(/^layout:\s*(\S+)/m) || [])[1];
    if (/^(fact|center|statement|intro)$/.test(layout || '')) add(n, 'layout', layout);
    for (const m of c.matchAll(/style="([^"]*)"/g)) {
      if (/(font-size|font-family|grid-template|width|height)\s*:/.test(m[1])) add(n, 'inline-style', m[1].slice(0, 60));
    }
    const prose = readable(c);
    for (const m of prose.matchAll(/(^|[\s(=:≈~,])-(\d)/gm)) add(n, 'minus', `…${prose.slice(Math.max(0, m.index - 10), m.index + 8).replace(/\s+/g, ' ')}…`);
    if (/learning\s+objectives/i.test(title)) add(n, 'objectives', title);
    if (/<!--[\s\S]*?\bSpeaker:/.test(c)) add(n, 'speaker', 'Speaker: note');
    if (!offPath && n > 1) {
      if (title.endsWith('?')) add(n, 'question', title);
      const words = proseWords(c);
      if (words > MAX_WORDS) add(n, 'words', `${words} words`);
      const notes = (c.match(/<!--([\s\S]*?)-->/g) || []).join(' ');
      const isSection = /^section$/.test(layout || '');
      if (!isSection && !/\(~\s*\d+(\.\d+)?\s*min\)/.test(notes)) add(n, 'note', 'no note with (~N min)');
    }
  });
  const layoutOf = (k) => slides[k] && (((slides[k].frontmatter || '').match(/^layout:\s*(\S+)/m) || [])[1] || (slides[k].content.match(/^layout:\s*(\S+)/m) || [])[1]);
  if (layoutOf(0) !== 'cover') add(1, 'skeleton', 'the first slide is not the cover');
  if (layoutOf(1) !== 'quote') add(2, 'skeleton', 'the second slide is not the quote');
  if (recapAt < 0) add(0, 'skeleton', 'no Recap slide');
  if (checkAt < 0) add(0, 'skeleton', 'no Check Yourself section');
  if (recapAt > 0 && curiousAt > 0 && curiousAt < recapAt) add(curiousAt, 'skeleton', 'For the Curious before the Recap');
  if (recapAt > 0 && checkAt > 0 && checkAt < recapAt) add(checkAt, 'skeleton', 'Check Yourself before the Recap');
  if (curiousAt > 0 && checkAt > 0 && checkAt < curiousAt) add(checkAt, 'skeleton', 'Check Yourself before For the Curious');
  return out;
}

const isMain = resolve(process.argv[1] || '') === fileURLToPath(import.meta.url);
if (isMain) {
  const manifest = JSON.parse(await readFile(join(CONTENT, 'decks.json'), 'utf8'));
  const decks = manifest.decks.filter((d) => !ONLY || ONLY.includes(d.slug));
  let failing = 0;
  for (const d of decks) {
    const slides = [];
    for (const src of d.srcs) slides.push(...splitSlides(await readFile(join(CONTENT, 'slides', src), 'utf8')));
    const found = checkDeck(slides);
    const strict = d.style === 2027;
    const byRule = {};
    for (const f of found) byRule[f.rule] = (byRule[f.rule] || 0) + 1;
    const tally = Object.entries(byRule).map(([r, k]) => `${r} ${k}`).join(', ');
    if (!found.length) { console.log(`✓ ${d.slug}: style clean`); continue; }
    if (strict) {
      failing += 1;
      console.log(`✗ ${d.slug}: ${found.length} style finding(s) (${tally})`);
      for (const f of found) console.log(`    slide ${String(f.slide).padStart(3)}  ${f.rule.padEnd(12)} ${f.detail}`);
    } else {
      console.log(`– ${d.slug}: ${found.length} style finding(s), 2026 edition, reported only (${tally})`);
      if (!QUIET) for (const f of found.slice(0, 5)) console.log(`    slide ${String(f.slide).padStart(3)}  ${f.rule.padEnd(12)} ${f.detail}`);
    }
  }
  if (failing) { console.error(`\n❌ ${failing} deck(s) of the 2027 edition break the style guide.`); process.exit(1); }
  console.log('\n✅ style gate passed');
}
