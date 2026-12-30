#!/usr/bin/env node
/**
 * curriculum-map.mjs — what each 2027 lecture needs from the lectures before it.
 *
 *   node scripts/curriculum-map.mjs            # write docs/curriculum-2027/map.yaml, sources.yaml, needs.md
 *   node scripts/curriculum-map.mjs --check    # the same, written nowhere; exit 1 on a forward use
 *
 * A lecture N needs lecture M when the room sees, on N's main path, a term of
 * lectures/content/terms.json whose first lecture is M and that N's own glossary
 * (lectures/content/glossary/2027/NN.md) does not explain again. A term whose
 * first lecture is LATER than N is a forward use: the course would not be
 * self-consistent if it stopped after N. A term's first lecture is the earlier of
 * terms.json's "week" and the first lecture whose glossary lists it. Symbols are checked by check-style.mjs
 * (notation-early); this script adds the terms and writes the map that
 * `course map check` and `course map route` (package presentation-course) read.
 *
 * Seen text: slide text with the speaker notes, code fences, HTML tags, the
 * For the Curious part, the quizzes and the generated glossary left out.
 * Matching: whole words, case-insensitive, the term and its other_names;
 * terms of one or two letters are skipped (too many accidental hits).
 */
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const CONTENT = join(ROOT, 'lectures/content');
const OUT = join(ROOT, 'docs/curriculum-2027');
const CHECK = process.argv.includes('--check');

const decks = JSON.parse(readFileSync(join(CONTENT, 'decks.json'), 'utf8')).decks.filter((d) => d.edition === 2027);
const terms = JSON.parse(readFileSync(join(CONTENT, 'terms.json'), 'utf8')).terms;
const weekOf = (d) => Number(d.slug.split('-')[0]);

/** The main path's seen text: up to the For the Curious or Check Yourself section. */
function seenText(md) {
  let t = md.replace(/<!--[\s\S]*?-->/g, ' ');
  const cut = t.search(/^#\s+(For the \*\*Curious\*\*|Check \*\*Yourself\*\*)/m);
  if (cut > 0) t = t.slice(0, cut);
  t = t.replace(/^(```|~~~)[\s\S]*?^\1/gm, ' ');
  t = t.replace(/<[^>]+>/g, ' ').replace(/[*_`#|]/g, ' ');
  return t;
}

/** The terms a deck's glossary explains (first column), lower case. */
function explained(nn) {
  const f = join(CONTENT, 'glossary/2027', `${String(nn).padStart(2, '0')}.md`);
  if (!existsSync(f)) return new Set();
  const rows = readFileSync(f, 'utf8').split('\n').filter((l) => l.startsWith('|') && !/^\|\s*(Term|---)/.test(l));
  return new Set(rows.map((l) => l.split('|')[1].trim().replace(/`/g, '').toLowerCase()));
}

/** Uses of a later lecture's word in its everyday sense, reviewed: "L<n> <term>" per line, then " — reason". */
const PLAIN = join(ROOT, 'docs/curriculum-2027/plain-words.txt');
const plain = new Set(existsSync(PLAIN) ? readFileSync(PLAIN, 'utf8').split('\n').map((l) => l.replace(/\s+—.*$/, '').trim()).filter((l) => l && !l.startsWith('#')) : []);

// A term's first lecture: the earlier of its "week" in terms.json and the first 2027
// lecture whose glossary explains it (by term or other name), so a lecture that adds
// a term to its glossary needs no edit of terms.json. A difference between the two
// is reported: either terms.json or a glossary is behind.
const glossaryOf = new Map(decks.map((d) => [weekOf(d), explained(weekOf(d))]));
const firstLecture = (t) => {
  const names = [t.term, ...(t.other_names || [])].map((s) => s.replace(/`/g, '').toLowerCase());
  const ls = [...glossaryOf.entries()].filter(([, g]) => names.some((x) => g.has(x))).map(([n]) => n);
  return ls.length ? Math.min(t.week, ...ls) : t.week;
};
const firstGlossary = (t) => {
  const names = [t.term, ...(t.other_names || [])].map((s) => s.replace(/`/g, '').toLowerCase());
  const ls = [...glossaryOf.entries()].filter(([, g]) => names.some((x) => g.has(x))).map(([n]) => n);
  return ls.length ? Math.min(...ls) : null;
};
const drift = terms.filter((t) => firstGlossary(t) !== null && firstGlossary(t) !== t.week).map((t) => ({ term: t.term, registry: t.week, glossary: firstGlossary(t) }));

const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const patterns = terms.map((t) => ({
  term: t.term,
  week: firstLecture(t),
  re: [t.term, ...(t.other_names || [])]
    .map((n) => n.replace(/\s*\([^)]*\)\s*$/, '').replace(/`/g, '').trim())
    .filter((n) => n.length > 2)
    .map((n) => new RegExp(`(?<![\\p{L}\\p{N}])${esc(n)}(?![\\p{L}\\p{N}])`, 'iu')),
}));

const rows = [];
const forward = [];
for (const d of decks) {
  const n = weekOf(d);
  const text = d.srcs.map((s) => seenText(readFileSync(join(CONTENT, 'slides', s), 'utf8'))).join('\n');
  const own = explained(n);
  const needs = new Map(); // lecture → terms
  for (const p of patterns) {
    if (p.week === n || !p.re.length) continue;
    if (own.has(p.term.toLowerCase()) || (terms.find((x) => x.term === p.term).other_names || []).some((o) => own.has(o.replace(/`/g, '').toLowerCase()))) continue;
    if (!p.re.some((re) => re.test(text))) continue;
    if (p.week > n) {
      const line = text.split('\n').find((l) => p.re.some((re) => re.test(l))) || '';
      const key = `L${n} ${p.term}`;
      if (plain.has(key)) continue;
      forward.push({ lecture: n, term: p.term, first: p.week, line: line.replace(/\s+/g, ' ').trim().slice(0, 140) });
    }
    else needs.set(p.week, [...(needs.get(p.week) || []), p.term]);
  }
  rows.push({ n, slug: d.slug, title: d.title, block: d.block, needs });
}

// direct needs: a lecture that the others already bring is still listed; `course map check` warns of it
const yaml = [];
yaml.push('# Generated by scripts/curriculum-map.mjs from lectures/content/terms.json, the 2027 glossaries and decks: edit those, not this file.');
yaml.push('tracks: { L: "Lectures 2027" }');
yaml.push('topics:');
for (const r of rows) {
  const needs = [...r.needs.keys()].sort((a, b) => a - b).map((m) => `L${m}`);
  yaml.push(`  - { id: L${r.n}, title: ${JSON.stringify(r.title)}, level: BSc, hours: 4, kind: core, needs: [${needs.join(', ')}] }`);
}
yaml.push('routes:');
for (const r of rows) yaml.push(`  stop-after-${r.n}: { topics: "L1-${r.n}" }`);
const sources = ['# Generated by scripts/curriculum-map.mjs: the deck and the workbook page of each lecture.', 'resources:'];
for (const r of rows) {
  sources.push(`  L${r.n}:`);
  sources.push(`    - { cite: ${JSON.stringify(`Deck ${r.slug}`)}, url: ${JSON.stringify(`lectures/content/slides/${decks.find((d) => d.slug === r.slug).srcs[0]}`)} }`);
  sources.push(`    - { cite: ${JSON.stringify(`Lecture notes ${r.n}`)}, url: ${JSON.stringify(`lectures/workbook/docs/lectures/lecture_${r.n}.md`)} }`);
}

const md = ['<!-- Generated by scripts/curriculum-map.mjs: edit terms.json, the glossaries or the decks, not this page. -->', '', '# What each lecture needs from the lectures before it', '',
  'A lecture needs an earlier one when its slides use a term that the earlier lecture explains and that it does not explain again itself (terms of `lectures/content/terms.json`; symbols are checked by `check-style.mjs`). Numbers: how many such terms.', '',
  '| Lecture | Needs (lecture: terms) |', '| --- | --- |'];
for (const r of rows) {
  const cells = [...r.needs.entries()].sort((a, b) => a[0] - b[0]).map(([m, ts]) => `L${m}: ${ts.length} (${ts.slice(0, 6).join(', ')}${ts.length > 6 ? ', …' : ''})`);
  md.push(`| ${r.n} ${r.title} | ${cells.join('; ') || '–'} |`);
}
md.push('', '## Terms used before the lecture that explains them', '');
if (!forward.length) md.push('None: the course can stop after any lecture.');
else { md.push('| Lecture | Term | First explained in | Seen in |', '| --- | --- | --- | --- |'); for (const f of forward) md.push(`| ${f.lecture} | ${f.term} | ${f.first} | ${f.line.replace(/\|/g, '\\|')} |`); }
md.push('', '## terms.json against the glossaries', '');
if (!drift.length) md.push('Every term\'s "week" in terms.json is the first lecture whose glossary explains it.');
else { md.push('The first lecture whose glossary explains the term differs from its "week" in terms.json; the map uses the earlier. Either terms.json or the earlier lecture\'s glossary is behind.', '', '| Term | terms.json | first glossary |', '| --- | --- | --- |'); for (const d of drift) md.push(`| ${d.term} | ${d.registry} | ${d.glossary} |`); }
md.push('');

if (!CHECK) {
  mkdirSync(OUT, { recursive: true });
  writeFileSync(join(OUT, 'map.yaml'), yaml.join('\n') + '\n');
  writeFileSync(join(OUT, 'sources.yaml'), sources.join('\n') + '\n');
  writeFileSync(join(OUT, 'needs.md'), md.join('\n'));
}
for (const r of rows) console.log(`L${String(r.n).padStart(2)} needs ${[...r.needs.keys()].sort((a, b) => a - b).map((m) => `L${m}(${r.needs.get(m).length})`).join(' ') || '–'}`);
console.log(forward.length ? `\n${forward.length} forward use(s):` : '\nno forward uses');
for (const f of forward) console.log(`  L${f.lecture}: "${f.term}" (first in L${f.first}) · ${f.line}`);
if (drift.length) console.log(`\n${drift.length} term(s) whose terms.json week differs from the first glossary: ${drift.map((d) => `${d.term} ${d.registry}→${d.glossary}`).join(', ')}`);
process.exit(CHECK && forward.length ? 1 : 0);
