#!/usr/bin/env node
/**
 * gen-glossary.mjs — the glossary of each lecture, from one hand-edited table.
 *
 * Source (the lecturer edits these): lectures/content/glossary/NN.md, NN = the
 * deck's number (the slug's prefix), a single Markdown table
 *
 *   | Term | Meaning | First on |
 *   | --- | --- | --- |
 *   | Aspect ratio | The width of the plot area divided by its height. | The Aspect Ratio |
 *
 * the term, one line in the lecture's own words (KaTeX `$…$` allowed, a
 * literal pipe written `\|`), and the title of the slide where the term is
 * first explained: the plain text of its `# ` title, without the `**`
 * markers (a `## ` card heading, without its emoji, for a slide that has no
 * title). Decks without a glossary file are skipped.
 *
 * Outputs:
 *   - lectures/content/glossary.<slug>.md (generated, gitignored): a section
 *     slide `# **Glossary**`, then table slides Term · Meaning · Slide, the
 *     terms in the order of the lecture. gen-entries.mjs appends it to the
 *     deck's entry after all its srcs, so the glossary is the very end of the
 *     deck, after `# Check **Yourself**` (0 min: the timing model reads only
 *     the srcs).
 *   - lectures/workbook/docs/glossary.md (committed): every term A–Z with
 *     the lecture and the slide of its first use.
 *
 * The slide number is found at build time: the deck's srcs are split into
 * slides the way Slidev numbers them (@slidev/parser 53: `---` separators
 * outside code fences and HTML comments, a frontmatter block when the next
 * line is not blank, `hide`/`disabled` slides dropped, cover = 1), and the
 * "First on" title is looked up among their `# ` titles (case, `**`,
 * backticks, emoji and HTML tags ignored), then among all their headings.
 * A title that matches no slide is a warning, not an error: its row shows
 * no number.
 *
 * The 2027 edition (a deck with `"edition": 2027` in decks.json):
 *   - its source is lectures/content/glossary/2027/NN.md (the 2026 deck with
 *     the same number keeps glossary/NN.md), the same table; the Meaning
 *     column may be left empty: every meaning is taken from
 *     lectures/content/terms.json (by term or other name, case ignored), so a
 *     term reads the same in every deck. A meaning in the table that differs
 *     is replaced, with a note; a term missing from terms.json keeps the
 *     table's meaning, with a warning.
 *   - after the Glossary come generated "Symbols" slides: every symbol of
 *     lectures/content/notation.json that the deck's KaTeX and FormulaSteps
 *     use (scripts/notation.mjs), in the order of first use, with how it is
 *     read and what it means. Like the Glossary, 0 min.
 *   - the slides use `card card-primary` (no card-glass, style guide 3).
 *   - on the workbook's A–Z page its terms join the 2026 ones: a term in both
 *     editions is one row with the 2027 meaning, its places listed 2027 first,
 *     as "Week N, slide M" with a link to lectures/lecture_N.md, then
 *     "Lecture N (2026), slide M" without one: the lecture pages of the
 *     workbook are those of 2027.
 *   - with the 2026 edition hidden (decks.json `showPrevious` unset or false;
 *     owner, 31 Dec 2026) the A–Z page holds the 2027 decks' terms only.
 *
 * Also writes lectures/workbook/docs/symbols.md (committed): notation.json as
 * a page, with the retired symbols and the budget per week.
 *
 * Runs from gen-entries.mjs (so `pnpm build`, `pnpm qa` and `pnpm dev` keep
 * all outputs fresh), or alone after editing a glossary file:
 *   node scripts/gen-glossary.mjs
 */
import { existsSync, readFileSync } from 'node:fs';
import { readFile, writeFile, readdir, unlink } from 'node:fs/promises';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { loadNotation, makeLookup, mathSources, texTokens, entryForWeek, deckWeek } from './notation.mjs';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const CONTENT = join(ROOT, 'lectures', 'content');
const SOURCES = join(CONTENT, 'glossary');
const WORKBOOK_DOCS = join(ROOT, 'lectures', 'workbook', 'docs');
const PAGE = join(WORKBOOK_DOCS, 'glossary.md');
const SYMBOLS_PAGE = join(WORKBOOK_DOCS, 'symbols.md');
const TERMS = join(CONTENT, 'terms.json');
const is2027 = (deck) => deck.edition === 2027;

const ROWS_PER_SLIDE = 9;

// ---------- slides as Slidev numbers them ----------

// One line of the HTML-comment state machine of @slidev/parser: is the line
// still inside a comment at its end?
function inCommentAfter(line, inComment) {
  let cursor = 0;
  while (cursor < line.length) {
    if (inComment) {
      const end = line.indexOf('-->', cursor);
      if (end < 0) return true;
      inComment = false;
      cursor = end + 3;
    } else {
      const start = line.indexOf('<!--', cursor);
      if (start < 0) return false;
      const end = line.indexOf('-->', start + 4);
      if (end < 0) return true;
      cursor = end + 3;
    }
  }
  return inComment;
}

// The raw text of each slide of one markdown file (@slidev/parser `parse`).
function splitSlides(markdown) {
  const lines = markdown.split(/\r?\n/);
  const slides = [];
  let start = 0;
  let inComment = false;
  const slice = (end) => {
    if (start === end) return;
    slides.push(lines.slice(start, end).join('\n'));
    start = end + 1;
  };
  for (let i = 0; i < lines.length; i++) {
    const line = lines[i].trimEnd();
    if (inComment) {
      inComment = inCommentAfter(lines[i], true);
      continue;
    }
    if (line.startsWith('---')) {
      slice(i);
      if (line[3] !== '-' && lines[i + 1]?.trim()) {
        // frontmatter: up to the next bare `---`
        start = i;
        for (i += 1; i < lines.length; i++) if (lines[i].trimEnd() === '---') break;
      }
    } else if (line.trimStart().startsWith('```')) {
      const fence = line.match(/^\s*`+/)[0];
      let j = i + 1;
      while (j < lines.length && !lines[j].startsWith(fence)) j++;
      if (j !== lines.length) i = j;
    } else {
      inComment = inCommentAfter(lines[i], false);
    }
  }
  if (start <= lines.length - 1) slice(lines.length);
  return slides;
}

function frontmatterOf(raw) {
  const m = raw.match(/^---.*\r?\n([\s\S]*?)---/);
  return m ? { fm: m[1], content: raw.slice(m[0].length) } : { fm: '', content: raw };
}

const fmValue = (fm, key) => fm.match(new RegExp(`^${key}[ \\t]*:[ \\t]*(.*?)\\s*$`, 'm'))?.[1];
const truthy = (v) => v != null && !/^(false|null|~|0|''|""|)$/i.test(v);

// The headings of a slide's content, outside code fences and HTML comments.
function headingsOf(content) {
  const found = [];
  let fence = null;
  let inComment = false;
  for (const line of content.split(/\r?\n/)) {
    if (fence) {
      if (line.startsWith(fence)) fence = null;
      continue;
    }
    if (inComment) {
      inComment = inCommentAfter(line, true);
      continue;
    }
    if (line.trimStart().startsWith('```')) {
      fence = line.match(/^\s*`+/)[0];
      continue;
    }
    const h = line.match(/^ {0,3}(#{1,6})[ \t]+(.+?)(?:[ \t]+#+)?[ \t]*$/);
    if (h) found.push({ level: h[1].length, text: h[2] });
    inComment = inCommentAfter(line, false);
  }
  return found;
}

/** Every slide of a deck in Slidev's order: [{ no, title, headings, file }]. */
export async function deckSlides(srcs) {
  const out = [];
  async function load(file, chain) {
    const md = await readFile(file, 'utf8');
    for (const raw of splitSlides(md)) {
      const { fm, content } = frontmatterOf(raw);
      if (truthy(fmValue(fm, 'disabled')) || truthy(fmValue(fm, 'hide'))) continue;
      const src = fmValue(fm, 'src')?.replace(/^(["'])(.*)\1$/, '$2');
      if (src) {
        const path = src.split('#')[0];
        const target = path.startsWith('/') ? join(CONTENT, path.slice(1)) : resolve(dirname(file), path);
        if (!chain.includes(target) && existsSync(target)) await load(target, [...chain, target]);
        continue;
      }
      const headings = headingsOf(content);
      out.push({ no: out.length + 1, title: headings.find((h) => h.level === 1)?.text ?? null, headings, file });
    }
  }
  for (const s of srcs) {
    const file = join(CONTENT, 'slides', s);
    await load(file, [file]);
  }
  return out;
}

// ---------- matching a "First on" title ----------

const EMOJI = /[\p{Extended_Pictographic}\u{FE0F}\u{200D}\u{20E3}]/gu;

/** A title as plain text: no HTML tags, emoji, `**`, `*` or backticks. */
export function plain(s) {
  return String(s)
    .replace(/<[^>]*>/g, '')
    .replace(EMOJI, '')
    .replace(/\\([\\`*_{}[\]()#+\-.!|])/g, '$1')
    .replace(/[*`]/g, '')
    .replace(/[‘’]/g, "'")
    .replace(/[“”]/g, '"')
    .replace(/[–—]/g, '-')
    .replace(/…/g, '...')
    .replace(/\s+/g, ' ')
    .trim();
}
const key = (s) => plain(s).toLowerCase();

function findSlide(slides, title) {
  const k = key(title);
  return (
    slides.find((s) => s.title != null && key(s.title) === k) ??
    slides.find((s) => s.headings.some((h) => key(h.text) === k)) ??
    null
  );
}

// ---------- the source table ----------

// Cells of one table row, split at unescaped pipes; `\|` stays as written
// (both outputs are Markdown tables again).
function cells(line) {
  const body = line.trim().replace(/^\|/, '').replace(/(?<!\\)\|$/, '');
  return body.split(/(?<!\\)\|/).map((c) => c.trim());
}

function parseTable(text, file) {
  const rows = [];
  const lines = text.split(/\r?\n/).filter((l) => l.trim().startsWith('|'));
  for (const [i, line] of lines.entries()) {
    const c = cells(line);
    if (i === 0) continue; // header
    if (c.every((x) => /^:?-{3,}:?$/.test(x))) continue; // | --- |
    if (c.length !== 3 || !c[0]) {
      console.warn(`⚠ ${file}: skipped a row that does not have three cells: ${line.trim()}`);
      continue;
    }
    rows.push({ term: c[0], meaning: c[1], firstOn: c[2] });
  }
  return rows;
}

// ---------- outputs ----------

const deckNumber = (slug) => slug.slice(0, 2);

function chunk(rows) {
  const n = Math.max(1, Math.ceil(rows.length / ROWS_PER_SLIDE));
  const size = Math.ceil(rows.length / n); // balanced: 19 rows → 7 + 7 + 5
  const out = [];
  for (let i = 0; i < rows.length; i += size) out.push(rows.slice(i, i + size));
  return out;
}

function deckSlidesFile(glossaryFile, rows, { edition2027 = false, symbols = [] } = {}) {
  const card = edition2027 ? 'card card-primary' : 'card card-primary card-glass';
  const tables = chunk(rows).map((part) => [
    '---',
    'hideInToc: true',
    '---',
    '',
    '# Glossary',
    '',
    `<div class="${card} pad-compact table-compact glossary-table">`,
    '',
    '| Term | Meaning | Slide |',
    '| --- | --- | --- |',
    // The number links the slide (Slidev turns a digits-only href into <Link>).
    ...part.map((r) => `| ${r.term} | ${r.meaning} | ${r.slide ? `[${r.slide}](${r.slide})` : ''} |`),
    '',
    '</div>',
    '',
    // table-compact keeps cells on one line; the meanings may wrap.
    '<style>',
    '.glossary-table td:nth-child(2) { white-space: normal; }',
    '.glossary-table td:first-child { white-space: nowrap; }',
    '.glossary-table th:last-child, .glossary-table td:last-child { text-align: right; }',
    '</style>',
    '',
  ].join('\n'));
  const head = rows.length
    ? [
        '---',
        `# Generated by scripts/gen-glossary.mjs from ${glossaryFile}: edit that file, not this one.`,
        'layout: section',
        'hideInToc: true',
        '---',
        '',
        '# **Glossary**',
        '',
        'The words of this lecture, with the slide where each first appears.',
        '',
        ...tables,
      ]
    : [];
  const symbolSlides = chunk(symbols).map((part) => [
    '---',
    ...(rows.length ? [] : ['# Generated by scripts/gen-glossary.mjs from lectures/content/notation.json and the deck\'s KaTeX.']),
    'hideInToc: true',
    '---',
    '',
    '# Symbols',
    '',
    `<div class="${card} pad-compact table-compact glossary-table">`,
    '',
    '| Symbol | Read as | Meaning |',
    '| --- | --- | --- |',
    ...part.map((e) => `| $${e.tex}$ | ${cell(e.read)} | ${cell(sentenceCase(e.meaning))} |`),
    '',
    '</div>',
    '',
    '<style>',
    '.glossary-table td:nth-child(3) { white-space: normal; }',
    '</style>',
    '',
  ].join('\n'));
  return [...head, ...symbolSlides].join('\n');
}

// A meaning starts with a capital, unless its first word is a symbol, one
// letter on its own other than the article "a" ("k doublings": k is the
// symbol, never K; "a counted number" becomes "A counted number").
const sentenceCase = (s) => (/^[b-z](?!\p{L})/u.test(s) ? s : s.replace(/^[a-z]/, (c) => c.toUpperCase()));

// A table cell: a literal pipe escaped.
const cell = (s) => String(s).replace(/(?<!\\)\|/g, '\\|');

// A–Z: by the term's first letter or digit (`.gitignore` under G).
function sortKey(term) {
  const p = plain(term).normalize('NFD').replace(/\p{M}/gu, '').toLowerCase();
  return p.replace(/^[^\p{L}\p{N}]+/u, '') || p;
}
function groupOf(term) {
  const c = sortKey(term)[0] ?? '';
  if (/\p{L}/u.test(c)) return c.toUpperCase();
  return '0–9 and symbols';
}

// The workbook's Python-Markdown keeps the backslash of `\|` inside a code span
// (the deck's markdown-it drops it), and never splits a cell at a pipe inside
// one: on the page, a pipe in backticks is written bare.
const mkdocsCell = (s) => s.replace(/(`+)(.+?)\1/g, (_, tics, code) => tics + code.replace(/\\\|/g, '|') + tics);

function workbookPage(entries) {
  const sorted = [...entries].sort(
    (a, b) => sortKey(a.term).localeCompare(sortKey(b.term), 'en') || a.lecture - b.lecture || (a.slide ?? 0) - (b.slide ?? 0),
  );
  // A term in several lectures (`shell` in 3 and 4, `CSV` in 1 and 2) is one
  // row: the first lecture's term and meaning, then every place it is
  // explained. The same spelling is taken as the same idea, so a word with two
  // meanings is told apart in its table (`standard error (stream)` in L04).
  const merged = new Map();
  for (const e of sorted) {
    const k = sortKey(e.term).replace(/\/$/, '');
    if (merged.has(k)) merged.get(k).places.push(e);
    else merged.set(k, { ...e, places: [e] });
  }
  for (const e of merged.values()) {
    // 2027 places first, then 2026; the words of the 2027 edition win
    e.places.sort((a, b) => !!b.edition2027 - !!a.edition2027 || a.lecture - b.lecture || (a.slide ?? 0) - (b.slide ?? 0));
    const words = e.places.find((p) => p.edition2027) ?? e.places[0];
    Object.assign(e, { term: words.term, meaning: words.meaning });
  }
  const groups = new Map();
  for (const e of merged.values()) {
    const g = groupOf(e.term);
    if (!groups.has(g)) groups.set(g, []);
    groups.get(g).push(e);
  }
  const order = [...groups.keys()].sort((a, b) => (a.length > 1) - (b.length > 1) || a.localeCompare(b, 'en'));
  const where = (e) => {
    const slide = e.slide ? `, slide ${e.slide}` : '';
    // the lecture pages are those of 2027: a 2026 lecture has another number there
    if (!e.edition2027) return `Lecture ${e.lecture} (2026)${slide}`;
    const text = `Lecture ${e.lecture}${slide}`;
    return existsSync(join(WORKBOOK_DOCS, 'lectures', `lecture_${e.lecture}.md`)) ? `[${text}](lectures/lecture_${e.lecture}.md)` : text;
  };
  const out = [
    '<!-- Generated by scripts/gen-glossary.mjs from lectures/content/glossary/NN.md: edit those files, not this page. pnpm build, pnpm qa and pnpm dev regenerate it. -->',
    '',
    '# Glossary',
    '',
    'The words of the lectures, A–Z. The last column names the lecture and the slide where a word first appears, with a link to that lecture\'s page, then the later lectures that explain it again.',
    '',
    ...(entries.some((e) => !e.edition2027) ? ['"(2026)" marks a lecture of autumn 2026, which had other numbers; its pages are not in this workbook.', ''] : []),
  ];
  if (!sorted.length) out.push('No lecture has a glossary yet.', '');
  for (const g of order) {
    out.push(`## ${g}`, '', '| Term | Meaning | First on |', '| --- | --- | --- |');
    for (const e of groups.get(g)) {
      const [first, ...more] = e.places;
      const places = where(first) + (more.length ? `; also ${more.map(where).join(', ')}` : '');
      out.push(`| ${mkdocsCell(e.term)} | ${mkdocsCell(e.meaning)} | ${places} |`);
    }
    out.push('');
  }
  return out.join('\n');
}

async function writeIfChanged(file, text) {
  const old = existsSync(file) ? await readFile(file, 'utf8') : null;
  if (old !== text) await writeFile(file, text, 'utf8');
}

// ---------- the 2027 registries ----------

/** term (or other name), case and backticks ignored → its terms.json row. */
function termsLookup() {
  if (!existsSync(TERMS)) return () => null;
  const rows = JSON.parse(readFileSync(TERMS, 'utf8')).terms;
  const byKey = new Map();
  const k = (s) => plain(s).toLowerCase();
  for (const r of rows) if (!byKey.has(k(r.term))) byKey.set(k(r.term), r);
  for (const r of rows) for (const o of r.other_names || []) if (!byKey.has(k(o))) byKey.set(k(o), r);
  return (term) => byKey.get(k(term)) ?? byKey.get(k(term.replace(/\s*\([^)]*\)\s*$/, ''))) ?? null;
}

/** The registry rows a deck's KaTeX and FormulaSteps use, in the order of first use. */
async function deckSymbols(deck, notation) {
  const lookup = makeLookup(notation);
  const week = deckWeek(deck);
  const seen = [];
  for (const src of deck.srcs) {
    const md = await readFile(join(CONTENT, 'slides', src), 'utf8');
    for (const m of mathSources(md)) {
      for (const tok of texTokens(m.tex)) {
        const { entries } = lookup(tok);
        if (!entries.length) continue;
        const e = entryForWeek(entries, week);
        if (!seen.includes(e)) seen.push(e);
      }
    }
  }
  return seen;
}

/** lectures/workbook/docs/symbols.md from notation.json. */
function symbolsPage(notation) {
  const out = [
    '<!-- Generated by scripts/gen-glossary.mjs from lectures/content/notation.json: edit that file, not this page. pnpm build, pnpm qa and pnpm dev regenerate it. -->',
    '',
    '# Symbols',
    '',
    'Every symbol the lectures write, how it is read aloud and what it means, in the order the lectures introduce them. A symbol stands on a slide from its first lecture on; before that lecture the idea is said in words. Each lecture ends with a slide of the symbols it uses, in these words.',
    '',
    '| Symbol | Read as | Meaning | First lecture | Rule |',
    '| --- | --- | --- | --- | --- |',
  ];
  const sorted = [...notation.symbols].sort((a, b) => a.week - b.week);
  for (const e of sorted) out.push(`| $${e.tex}$ | ${cell(e.read)} | ${cell(e.meaning)} | ${cell(e.first)} | ${cell(e.rule || '–')} |`);
  out.push('', '## Written as words', '', `${notation.words.map((w) => w[0].toUpperCase() + w.slice(1)).join(', ')}: never a letter.`, '');
  out.push('## Not used', '', 'Symbols the lectures do not write, and why.', '', '| Symbol | Why |', '| --- | --- |');
  const shown = new Set(); // two tokens (\mathbf, \boldsymbol) can be one symbol to a reader
  for (const r of notation.retired) {
    if (shown.has(r.symbol)) continue;
    shown.add(r.symbol);
    out.push(`| ${cell(r.symbol)}${r.where === 'main' ? ' (outside For the Curious)' : ''} | ${cell(r.why)} |`);
  }
  out.push('', '## New symbols per lecture', '', 'The most a lecture introduces before its For the Curious slides.', '', '| Lecture | New symbols, at most | Which |', '| --- | --- | --- |');
  for (const [w, n] of Object.entries(notation.budget)) out.push(`| ${w.replace(/^P/, '')} | ${n} | ${cell(notation.budget_notes?.[w] || (n ? '' : 'none'))} |`);
  out.push('');
  return out.join('\n');
}

/**
 * Write every deck's glossary slides (and, for a 2027 deck, its Symbols
 * slides), the workbook's A–Z glossary and its Symbols page.
 * @returns {Promise<Map<string, string>>} slug → the generated file's name
 *   (in lectures/content/), for the decks that have one
 */
export async function genGlossary(manifest) {
  const made = new Map();
  const entries = [];
  const SOURCES_2027 = join(SOURCES, '2027');
  const list = async (dir) => (existsSync(dir) ? (await readdir(dir)).filter((f) => /^\d\d\.md$/.test(f)) : []);
  const sources = await list(SOURCES);
  const sources2027 = await list(SOURCES_2027);
  for (const f of sources) {
    if (!manifest.decks.some((d) => !is2027(d) && deckNumber(d.slug) === f.slice(0, 2)))
      console.warn(`⚠ glossary/${f}: no deck ${f.slice(0, 2)} in decks.json, skipped`);
  }
  for (const f of sources2027) {
    if (!manifest.decks.some((d) => is2027(d) && deckNumber(d.slug) === f.slice(0, 2)))
      console.warn(`⚠ glossary/2027/${f}: no 2027 deck ${f.slice(0, 2)} in decks.json, skipped`);
  }
  const notation = loadNotation();
  const termOf = termsLookup();
  for (const deck of manifest.decks) {
    const nn = deckNumber(deck.slug);
    const edition2027 = is2027(deck);
    const rel = edition2027 ? `glossary/2027/${nn}.md` : `glossary/${nn}.md`;
    const has = (edition2027 ? sources2027 : sources).includes(`${nn}.md`);
    const symbols = edition2027 ? await deckSymbols(deck, notation) : [];
    if (!has && !symbols.length) continue;
    const rows = has ? parseTable(await readFile(join(SOURCES, rel.slice('glossary/'.length)), 'utf8'), rel) : [];
    if (has && !rows.length) console.warn(`⚠ ${rel}: no rows, no glossary for ${deck.slug}`);
    if (!rows.length && !symbols.length) continue;
    if (edition2027) {
      for (const r of rows) {
        const t = termOf(r.term);
        if (!t) {
          console.warn(`⚠ ${rel}: "${r.term}" is not in terms.json${r.meaning ? ', its own meaning kept' : ', and has no meaning'}`);
          continue;
        }
        if (r.meaning && plain(r.meaning) !== plain(t.meaning)) console.log(`  ${rel}: "${r.term}": the meaning of terms.json replaces the table's`);
        r.meaning = cell(t.meaning);
      }
    }
    const slides = await deckSlides(deck.srcs);
    for (const r of rows) {
      const s = findSlide(slides, r.firstOn);
      r.slide = s?.no ?? null;
      if (!s) console.warn(`⚠ ${rel}: "${r.term}": no slide of ${deck.slug} is titled "${r.firstOn}"`);
    }
    // the order of the lecture; a row without a number keeps its place
    let last = 0;
    const ordered = rows
      .map((r, i) => ({ r, i, at: (last = r.slide ?? last) }))
      .sort((a, b) => a.at - b.at || a.i - b.i)
      .map(({ r }) => r);
    const name = `glossary.${deck.slug}.md`;
    await writeIfChanged(join(CONTENT, name), deckSlidesFile(rel, ordered, { edition2027, symbols }));
    made.set(deck.slug, name);
    for (const r of ordered) entries.push({ ...r, lecture: edition2027 ? deckWeek(deck) : Number(nn), edition2027 });
  }
  // stale generated files (a glossary removed, a deck renamed)
  for (const f of await readdir(CONTENT)) {
    if (f.startsWith('glossary.') && f.endsWith('.md') && ![...made.values()].includes(f)) await unlink(join(CONTENT, f));
  }
  // the 2026 edition hidden: the A–Z page of the 2027 workbook names no 2026 lecture
  const hide2026 = manifest.showPrevious !== true && entries.some((e) => e.edition2027);
  await writeIfChanged(PAGE, workbookPage(hide2026 ? entries.filter((e) => e.edition2027) : entries));
  await writeIfChanged(SYMBOLS_PAGE, symbolsPage(notation));
  return made;
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const manifest = JSON.parse(await readFile(join(CONTENT, 'decks.json'), 'utf8'));
  const made = await genGlossary(manifest);
  console.log(`Glossary: ${made.size} deck(s) → lectures/content/glossary.<slug>.md + lectures/workbook/docs/glossary.md`);
}
