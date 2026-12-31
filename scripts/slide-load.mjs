#!/usr/bin/env node
/**
 * slide-load.mjs — how much each slide of a deck's main path carries, against
 * the 2027 look: ONE main point per slide (a picture, a number or a short
 * line; the rest goes to the speaker note). Owner, 31 Dec 2026: "some slides
 * are way too busy".
 *
 *   node scripts/slide-load.mjs <slug>|--edition 2027 [--json] [--check]
 *
 * Main path: every slide before the section `# For the **Curious**` or
 * `# Check **Yourself**`, without `layout: cover | quote | section` (the
 * Recap stays in). Counted from the markdown source, speaker notes left out:
 *   words        prose words as scripts/slide-words.mjs counts them
 *   elements     main elements (see countElements below)
 *   boxes        `class="card …"` divs
 *   tableRows/Cols  the largest markdown table: body rows and columns
 *   codeLines    lines inside code fences (a magic-move block: its longest step,
 *                the one on screen)
 *   formulaSteps the longest FormulaSteps (its steps) or $$ block (its lines)
 * Slide numbers are the deck's, as slide-words.mjs counts them (1 = the cover).
 * Prints one line per failing slide and a summary line per deck; --json the
 * full per-slide records; --check exits 1 when a slide fails.
 */
import { readFile } from 'node:fs/promises';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { splitSlides } from './timing-model.mjs';

// The gate.
const MAX_WORDS = 25; // prose a room reads; the rest goes to the note (CLAUDE.md rule 17)
const MAX_ELEMENTS = 1; // one main point: a figure, a demo, a table, a code block, a formula
const MAX_BOXES = 3; // cards on one slide
const MAX_TABLE_ROWS = 6; // body rows of the largest table
const MAX_TABLE_COLS = 3; // columns of the largest table
const MAX_CODE_LINES = 8; // lines of code and output on screen (rule 16: over ~5, cut)
const MAX_FORMULA_STEPS = 3; // steps of the longest formula

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const CONTENT = join(ROOT, 'lectures', 'content');

/** Words of prose a room reads on one slide (copied from scripts/slide-words.mjs,
 * which runs its CLI when imported). */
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

const OFF_PATH = /^#\s+(For\s+the\s+\*\*Curious\*\*|Check\s+\*\*Yourself\*\*)\s*$/m;
const SKIP_LAYOUTS = new Set(['cover', 'quote', 'section']);
// Components that are no element of their own.
const NOT_ELEMENTS = new Set(['DemoSym']);
// Components with a kind of their own; any other capitalised tag is a demo.
const KINDS = { FormulaSteps: 'formula', QuickCheck: 'quickcheck', MachineCheck: 'machinecheck', DataCard: 'datacard', MCQ: 'quiz', VideoPlayer: 'figure' };

/** Index of the `>` that ends the tag at the start of `s`, outside quotes; -1 if not yet. */
function tagEnd(s) {
  let q = null;
  for (let k = 1; k < s.length; k++) {
    const ch = s[k];
    if (q) { if (ch === q) q = null; }
    else if (ch === '"' || ch === "'") q = ch;
    else if (ch === '>') return k;
  }
  return -1;
}

/** Steps of one <FormulaSteps …> tag (its source text from `<FormulaSteps` on). */
function formulaStepCount(tag) {
  const plain = tag.match(/\ssteps="([^"]*)"/);
  if (plain) return plain[1].split('\n').filter((l) => l.trim()).length;
  const bound = tag.match(/:steps="\[([\s\S]*?)\]"/);
  if (bound) return (bound[1].match(/'(?:[^'\\]|\\.)*'/g) || []).length;
  return 1;
}

/**
 * Walk one slide's source and count what is on it.
 * Elements, in source order, each with the card it sits in (innermost) and
 * whether it is under a <v-click>; then merged:
 *   - code fences with no other element between, in one card or one <v-click>
 *     chain: one element (a command and its output);
 *   - a fence directly followed (no prose between) by its output: a fence
 *     revealed on a click, in a card without a heading, or after a bare script
 *     (a magic-move block carries its own output, so a bare fence after it is
 *     another element); the same command in a 🍎 card beside a 🪟 card: one
 *     element (CLAUDE.md rule 12);
 *   - pictures or components shown one at a time (v-if / v-else on each or on
 *     the div around it, one after the other): one element;
 *   - what a component holds between its tags (the table in a <MachineCheck>
 *     or a <QuickCheck> answer) is part of it, no element of its own;
 *   - a table needs its `|--|` line: a prose line starting with `|z|` is none;
 *   - consecutive formulas in one card with nothing at all between: one element;
 *   - cards that hold only prose (a `##` heading and text): one element per
 *     grid of them, one for a lone card; a heading-less prose card in a
 *     grid-side / grid-main beside a figure is its caption, no element;
 *   - a card that wraps a table or a fence adds nothing to the table or fence.
 */
export function measure(content) {
  const src = content.replace(/<!--[\s\S]*?-->/g, '');
  const lines = src.split('\n');
  const items = []; // { kind, card, vclick, seq, lines? }
  const stack = []; // open divs/v-clicks: { type: 'div'|'vclick', classes, cardId, gridId }
  const cards = []; // { id, grid, hasHeading, hasText, hasOther, sideGrid }
  const grids = []; // { id, side }
  let boxes = 0;
  let tableRows = 0, tableCols = 0, codeLines = 0, formulaSteps = 0;
  let seq = 0; // bumps on every non-blank, non-wrapper line, so "nothing between" can be told
  const curCard = () => { for (let k = stack.length - 1; k >= 0; k--) if (stack[k].cardId != null) return cards[stack[k].cardId]; return null; };
  const curGrid = () => { for (let k = stack.length - 1; k >= 0; k--) if (stack[k].gridId != null) return grids[stack[k].gridId]; return null; };
  const inVclick = () => stack.some((s) => s.type === 'vclick') ;
  // Inside a component's children (<MachineCheck>…</MachineCheck>, <QuickCheck>…): its own content.
  const inComponent = () => stack.some((s) => s.type === 'component');
  const add = (kind, extra = {}) => {
    if (inComponent()) return;
    const card = curCard();
    if (card) card.hasOther = true;
    const cond = extra.cond || stack.some((s) => s.cond);
    items.push({ kind, card: card ? card.id : null, vclick: inVclick(), seq: ++seq, ...extra, cond });
  };
  const text = () => { const c = curCard(); if (c) c.hasText = true; seq++; };

  let i = 0;
  while (i < lines.length) {
    const line = lines[i];
    const t = line.trim();
    // Code fences (``` or ````; a ````md magic-move block is one element).
    const fence = t.match(/^(`{3,}|~{3,})(.*)$/);
    if (fence) {
      const mark = fence[1];
      const info = fence[2].trim();
      let j = i + 1;
      const body = [];
      while (j < lines.length && !lines[j].trim().startsWith(mark)) { body.push(lines[j]); j++; }
      if (/magic-move/.test(info)) {
        // Steps: the inner fences; the longest is what is on screen.
        let longest = 0, n = 0, inner = false;
        for (const b of body) {
          if (/^\s*(```|~~~)/.test(b)) { if (inner) longest = Math.max(longest, n); inner = !inner; n = 0; }
          else if (inner) n++;
        }
        codeLines += longest;
        add('code', { lines: longest, magic: true });
      } else if (/^mermaid/.test(info)) {
        add('figure');
      } else {
        codeLines += body.length;
        add('code', { lines: body.length });
      }
      i = j + 1;
      continue;
    }
    // $$ … $$ blocks.
    if (t.startsWith('$$')) {
      let j = i;
      const body = [];
      if (t.length > 2 && t.slice(2).includes('$$')) body.push(t.slice(2, t.lastIndexOf('$$')));
      else {
        if (t.length > 2) body.push(t.slice(2));
        j = i + 1;
        while (j < lines.length && !lines[j].includes('$$')) { body.push(lines[j]); j++; }
        if (j < lines.length) body.push(lines[j].slice(0, lines[j].indexOf('$$')));
      }
      const rows = body
        .flatMap((b) => b.split(/\\\\/))
        .filter((b) => b.trim() && !/^\s*\\(begin|end)\{/.test(b)).length;
      formulaSteps = Math.max(formulaSteps, rows || 1);
      add('formula', { steps: rows || 1 });
      i = j + 1;
      continue;
    }
    // Markdown tables.
    if (/^\s*\|/.test(line) && /^\s*\|[\s:|-]+\|?\s*$/.test(lines[i + 1] || '') && /-/.test(lines[i + 1])) {
      let j = i;
      const rows = [];
      while (j < lines.length && /^\s*\|/.test(lines[j])) { rows.push(lines[j]); j++; }
      const cells = (r) => r.trim().replace(/^\|/, '').replace(/\|\s*$/, '').split(/(?<!\\)\|/).length;
      const body = rows.filter((r, k) => k > 0 && !/^\s*\|[\s:|-]+\|?\s*$/.test(r)).length;
      if (body > tableRows || (body === tableRows && cells(rows[0]) > tableCols)) { tableRows = body; tableCols = cells(rows[0]); }
      add('table');
      i = j;
      continue;
    }
    // HTML tags on this line, in order: open/close divs and v-clicks, components, images.
    const tagRe = /<(\/?)(div|v-clicks?|v-after|img|figure|[A-Z][A-Za-z0-9]*)\b([^>]*)(>?)/g;
    let m;
    let tagged = false;
    let rest = line;
    let skipClose = 0; // closes of divs opened and closed on this line
    while ((m = tagRe.exec(line))) {
      tagged = true;
      const [, close, name, attrs] = m;
      if (name === 'div') {
        if (close) { if (skipClose) skipClose--; else stack.pop(); continue; }
        // A div opened and closed on one line holds inline content only.
        const classes = (attrs.match(/class="([^"]*)"/) || [, ''])[1].split(/\s+/);
        const entry = { type: 'div', classes, cardId: null, gridId: null, cond: /\sv-(if|else-if|else|show)\b/.test(attrs) };
        if (attrs.includes('v-click')) entry.type = 'vclick';
        if (classes.includes('card')) {
          boxes++;
          const g = curGrid();
          entry.cardId = cards.length;
          cards.push({ id: cards.length, grid: g ? g.id : null, sideGrid: g ? g.side : false, hasHeading: false, heading: '', hasText: false, hasOther: false });
        }
        if (classes.some((c) => /^grid-/.test(c))) {
          entry.gridId = grids.length;
          grids.push({ id: grids.length, side: classes.includes('grid-side') || classes.includes('grid-main') });
        }
        const selfClosed = /<\/div>/.test(line.slice(m.index));
        if (!selfClosed) stack.push(entry);
        else skipClose++;
        if (selfClosed && entry.cardId != null) {
          const inner = line.slice(m.index).replace(/<[^>]+>/g, ' ');
          if (inner.trim()) cards[entry.cardId].hasText = true;
        }
        continue;
      }
      if (/^v-/.test(name)) {
        if (close) { for (let k = stack.length - 1; k >= 0; k--) if (stack[k].type === 'vclick' && stack[k].tag) { stack.splice(k, 1); break; } }
        else if (!/<\/v-/.test(line.slice(m.index))) stack.push({ type: 'vclick', tag: true, classes: [], cardId: null, gridId: null });
        continue;
      }
      if (close) {
        for (let k = stack.length - 1; k >= 0; k--) if (stack[k].type === 'component' && stack[k].name === name) { stack.splice(k, 1); break; }
        continue;
      }
      // Pictures shown one at a time (v-if / v-else on each) are one element.
      const cond = /\sv-(if|else-if|else|show)\b/.test(attrs);
      if (name === 'img' || name === 'figure') { add('figure', { cond }); continue; }
      if (NOT_ELEMENTS.has(name)) continue;
      // A component inside a prose line (text before it on the line) is inline.
      const before = line.slice(0, m.index).replace(/<[^>]+>/g, '').trim();
      if (before) continue;
      // The full tag, which may run over several lines: read on to its `>` outside quotes.
      let j = i;
      let tag = line.slice(m.index);
      let end = tagEnd(tag);
      while (end < 0 && j + 1 < lines.length) { j++; tag += '\n' + lines[j]; end = tagEnd(tag); }
      const selfClosing = end >= 0 && tag[end - 1] === '/';
      if (name === 'FormulaSteps') {
        const steps = formulaStepCount(tag);
        formulaSteps = Math.max(formulaSteps, steps);
        add('formula', { steps });
      } else add(KINDS[name] || 'demo', { name, cond });
      // A component with children: what it holds is part of it, not another element.
      if (!selfClosing && !new RegExp(`</${name}>`).test(tag)) stack.push({ type: 'component', name, classes: [], cardId: null, gridId: null });
      if (j > i) { i = j; rest = ''; break; } // the attribute lines are no prose
    }
    if (tagged) rest = rest.replace(/<[^>]+>/g, '');
    // Prose and headings.
    if (rest.trim() && !/^\s*[<>]/.test(rest.trim()) && !/^\s*\/?>?\s*$/.test(rest)) {
      if (/^\s*##\s/.test(rest)) { const c = curCard(); if (c) { c.hasHeading = true; c.heading = rest; } }
      else if (!/^\s*#\s/.test(rest) && !/^\s*[a-z:@-]+=/.test(rest.trim())) text();
    }
    i++;
  }

  // Merge code and formula runs.
  const elements = [];
  for (const it of items) {
    const prev = elements[elements.length - 1];
    if (prev && it.kind === 'code' && prev.kind === 'code') {
      const adjacent = it.seq === prev.seq + 1; // no prose or other element between
      const sameCard = it.card != null && it.card === prev.card; // prose may stand between
      const vclickChain = it.vclick && (prev.vclick || prev.chain) ; // one <v-click> chain
      // Next to each other, the second fence is the first one's output when it is
      // revealed on a click, sits in a card with no heading of its own, or follows a
      // bare script (not a magic-move block, which carries its own output).
      const output = adjacent && (it.vclick || (it.card != null && !cards[it.card].hasHeading) || (prev.card == null && !prev.magic && !it.magic) || (prev.card == null && it.card != null));
      // The same command in a 🍎 card and a 🪟 card: one element (CLAUDE.md rule 12).
      const osPair = adjacent && it.card != null && prev.card != null && /[🍎🪟]/u.test(cards[it.card].heading) && /[🍎🪟]/u.test(cards[prev.card].heading);
      if (sameCard || vclickChain || output || osPair) { prev.seq = it.seq; prev.chain = true; continue; }
    }
    if (prev && it.kind === 'formula' && prev.kind === 'formula' && it.seq === prev.seq + 1 && it.card === prev.card) { prev.seq = it.seq; continue; }
    if (prev && it.cond && prev.cond && it.seq === prev.seq + 1) { prev.seq = it.seq; continue; }
    elements.push({ ...it });
  }
  // Prose-only cards: one per grid, one per lone card; captions beside a figure are none.
  const proseGroups = new Set();
  let captions = 0;
  for (const c of cards) {
    if (c.hasOther || !(c.hasText || c.hasHeading)) continue;
    if (c.sideGrid && !c.hasHeading) { captions++; continue; }
    proseGroups.add(c.grid != null ? `g${c.grid}` : `c${c.id}`);
  }
  for (const g of proseGroups) elements.push({ kind: 'cards', group: g });

  return {
    words: proseWords(content),
    elements: elements.length,
    kinds: elements.map((e) => (e.kind === 'demo' ? e.name : e.kind)),
    boxes,
    tableRows,
    tableCols,
    codeLines,
    formulaSteps,
    captions,
  };
}

/** Which rules a slide fails. */
export function failures(r) {
  const f = [];
  if (r.words > MAX_WORDS) f.push('words');
  if (r.elements > MAX_ELEMENTS) f.push('elements');
  if (r.boxes > MAX_BOXES) f.push('boxes');
  if (r.tableRows > MAX_TABLE_ROWS || r.tableCols > MAX_TABLE_COLS) f.push('table');
  if (r.codeLines > MAX_CODE_LINES) f.push('code');
  if (r.formulaSteps > MAX_FORMULA_STEPS) f.push('formula');
  return f;
}

/** Records of every main-path slide of one deck. */
export async function measureDeck(deck) {
  const records = [];
  let n = 0, offPath = false;
  for (const s of deck.srcs) {
    for (const slide of splitSlides(await readFile(join(CONTENT, 'slides', s), 'utf8'))) {
      n += 1;
      if (OFF_PATH.test(slide.content)) offPath = true;
      if (offPath) continue;
      const layout = (slide.frontmatter.match(/^layout\s*:\s*(\S+)/m) || [])[1];
      if (SKIP_LAYOUTS.has(layout)) continue;
      const cls = (slide.frontmatter.match(/^class\s*:\s*"?([^"\n]*)"?/m) || [, ''])[1].split(/\s+/);
      const title = (slide.content.match(/^#\s+(.+)$/m) || [, ''])[1].replace(/\*\*/g, '').trim();
      const r = { slide: n, title, demo: cls.includes('demo'), ...measure(slide.content) };
      r.fails = failures(r);
      records.push(r);
    }
  }
  return records;
}

function summary(slug, records) {
  const by = (k) => records.filter((r) => r.fails.includes(k)).length;
  const failing = records.filter((r) => r.fails.length).length;
  return `${slug}: ${failing} of ${records.length} main-path slides fail (words ${by('words')}, elements ${by('elements')}, boxes ${by('boxes')}, table ${by('table')}, code ${by('code')}, formula ${by('formula')})`;
}

export function line(r) {
  const c = `w=${r.words} e=${r.elements} b=${r.boxes} t=${r.tableRows}x${r.tableCols} c=${r.codeLines} f=${r.formulaSteps}`;
  return `${String(r.slide).padStart(3, '0')}  ${c.padEnd(34)}  FAILS: ${r.fails.join(',').padEnd(22)}  ${r.title}`;
}

const isMain = process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url);
if (isMain) {
  const args = process.argv.slice(2);
  const JSON_OUT = args.includes('--json');
  const CHECK = args.includes('--check');
  const edAt = args.indexOf('--edition');
  const target = args.find((a, k) => !a.startsWith('--') && !(edAt >= 0 && k === edAt + 1));
  const all = JSON.parse(await readFile(join(CONTENT, 'decks.json'), 'utf8')).decks;
  let decks;
  if (edAt >= 0) decks = all.filter((d) => String(d.edition) === args[edAt + 1]);
  else if (target) decks = all.filter((d) => d.slug === target).concat(all.filter((d) => d.slug !== target && d.slug.startsWith(`${target}-`) && d.edition === 2027)).slice(0, 1);
  if (!decks || !decks.length) { console.error('usage: node scripts/slide-load.mjs <slug>|--edition 2027 [--json] [--check]'); process.exit(2); }
  let anyFail = false;
  const out = {};
  for (const d of decks) {
    const records = await measureDeck(d);
    if (records.some((r) => r.fails.length)) anyFail = true;
    if (JSON_OUT) { out[d.slug] = records; continue; }
    for (const r of records) if (r.fails.length) console.log(line(r));
    console.log(summary(d.slug, records));
    if (decks.length > 1) console.log('');
  }
  if (JSON_OUT) console.log(JSON.stringify(decks.length === 1 ? out[decks[0].slug] : out, null, 2));
  process.exitCode = CHECK && anyFail ? 1 : 0;
}
