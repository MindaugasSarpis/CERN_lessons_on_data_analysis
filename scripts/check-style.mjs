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
 *   percent       a space between a digit and %                             [5]
 *   thousands     a number of five or more digits without a thin space      [5]
 *   division      warn: "/" between two digits in prose (÷ or a fraction)   [5]
 *
 * The 2027 rules (design 2026-12-17, section 6.6; style guide sections 2,
 * 3, 9 and 10), run only on a deck marked `"style": 2027`:
 *   card-glass       the class card-glass                                   [3]
 *   cross-lecture    "last week", "next week", "Lecture N", "as we saw",
 *                    "previous lecture" in visible slide text                [1]
 *   notation-retired a retired token of notation.json (λ and k! on the
 *                    main path only)                                         [10]
 *   notation-early   a token on the main path before its first week (off
 *                    the main path: a warning)                               [10]
 *   notation-unknown warn: a token notation.json does not know               [10]
 *   symbol-budget    warn: more new symbols on the main path than the budget [10]
 *   formula-steps    a $$ block on the main path with no FormulaSteps after
 *                    it on its slide or the next                             [10]
 *   formula-command  a LaTeX command in <FormulaSteps> that the component does
 *                    not draw: it would show its name as text                [10]
 *   demos            fewer than 3 `class: demo` slides; no upper limit, the
 *                    lecture's minutes are (timing-report.mjs --check)        [2]
 *   room             no `class: room` slide                                  [2]
 *   live             more than 3 `class: live` slides                        [2]
 *   videos           more than 3 VideoPlayers, or one without `credit`       [4]
 *   recap            the Recap's rows differ from the section keywords       [2]
 *   data-card        no <DataCard> among the first four slides, nor after an
 *                    opening part (a section third, the card before the next) [2]
 *   quick-check      fewer than 4 or more than 6 <QuickCheck> on the main path [2]
 *   machine-check    a <MachineCheck> at or after the last section of the
 *                    main path (warn: none at all); a
 *                    <MachineCheck part="check"> without both lines, `verify`
 *                    and `validate`                                          [2]
 *
 * A deck of the seminar form (`"form": "seminar"` in decks.json; Lecture 1 of
 * 2027, a public seminar in film and 3D followed by the course's start, the
 * lecturer, 31 Dec 2026) keeps every per-slide rule and the order Recap, For
 * the Curious, Check Yourself, and is exempt from the rules of a lecture's
 * structure: cover first and quote second, demos, room, live, videos (their
 * number and `credit`), recap, data-card, quick-check and the place of a
 * machine check. Its minutes are still checked (timing-report.mjs --check).
 *
 * A finding is `fail` or `warn`; a 2027 deck fails on a `fail` only.
 * Tests: node scripts/check-style.test.mjs
 */
import { readFile } from 'node:fs/promises';
import { readFileSync } from 'node:fs';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { splitSlides } from './timing-model.mjs';
import { loadNotation, makeLookup, mathSources, texTokens, firstWeek, deckWeek } from './notation.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const CONTENT = join(ROOT, 'lectures', 'content');
const argv = process.argv.slice(2);
const opt = (n) => { const i = argv.indexOf(n); return i > -1 ? argv[i + 1] : null; };
const ONLY = opt('--only') ? opt('--only').split(',') : null;
const QUIET = argv.includes('--quiet');
const MAX_WORDS = 25;

/** The LaTeX commands FormulaSteps.vue draws, read from its tables and branches. */
const FORMULA_COMMANDS = (() => {
  const vue = readFileSync(join(CONTENT, 'components', 'FormulaSteps.vue'), 'utf8');
  const known = new Set([...vue.matchAll(/name === '([A-Za-z]+)'/g)].map((m) => m[1]));
  for (const t of vue.matchAll(/const (?:GREEK|BIG|REL|BIN|ORD|SPACE) = \{([\s\S]*?)\n?\}\n/g)) for (const k of t[1].matchAll(/(?:^|[\s,{])([A-Za-z]+):\s*'/g)) known.add(k[1]);
  for (const m of (vue.match(/const UPRIGHT = new Set\(\[([^\]]*)\]/) || [, ''])[1].matchAll(/'([a-z]+)'/g)) known.add(m[1]);
  return known;
})();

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

const fmOf = (s) => s.frontmatter || '';
const layoutOfSlide = (s) => (fmOf(s).match(/^layout:\s*(\S+)/m) || [])[1] || (s.content.match(/^layout:\s*(\S+)/m) || [])[1];
/** The frontmatter classes of a slide: `class: demo` or `class: "fill live"`. */
const classesOf = (s) => ((fmOf(s).match(/^class:\s*(.+)$/m) || [])[1] || '').replace(/["']/g, '').split(/\s+/).filter(Boolean);

/** Visible prose for the typography rules: no tags, links' targets or addresses. */
function proseForNumbers(text) {
  return text
    .replace(/<[^>]+>/g, ' ')
    .replace(/\]\([^)]*\)/g, '] ')
    .replace(/\b(?:https?:\/\/|www\.)\S+/g, ' ')
    .replace(/\b[\w.-]+\.(?:csv|txt|json|gz|zip|root|py|md|yml|yaml|svg|png|pdf|html)\b/g, ' ');
}

const CROSS_LECTURE = /\b(?:(?:last|next|previous|earlier|coming)\s+(?:week|lecture|lesson|class)|lecture\s+\d+|as\s+we\s+saw|we\s+saw\s+(?:last|before))\b/gi;

/** The bold keyword of a `# Section **KeyWord**` title. */
const sectionKeyword = (c) => {
  const t = (c.match(/^#\s+(.+)$/m) || [])[1] || '';
  const bold = [...t.matchAll(/\*\*([^*]+)\*\*/g)].map((m) => m[1]);
  return (bold.length ? bold[bold.length - 1] : t).trim();
};
const norm = (s) => s.replace(/[*`_]/g, '').replace(/\s+/g, ' ').trim().toLowerCase();

/** The first column of the Recap's table, header and rule left out. */
function recapRows(c) {
  const rows = c.replace(/<!--[\s\S]*?-->/g, '').split('\n').filter((l) => /^\s*\|/.test(l));
  return rows.slice(1).filter((l) => !/^\s*\|[\s:|-]+\|?\s*$/.test(l)).map((l) => l.trim().replace(/^\|/, '').split('|')[0].trim());
}

/**
 * The findings of one deck.
 * @param slides  [{frontmatter, content}] in the deck's order (timing-model's splitSlides)
 * @param opts    { edition2027, week, notation, form } — the 2027 rules run when edition2027;
 *                form 'seminar' leaves out the rules of a lecture's structure (see the header)
 */
export function checkDeck(slides, opts = {}) {
  const out = [];
  // one finding per slide, rule and detail (a FormulaSteps line repeats a token)
  const add = (n, rule, detail, level = 'fail') => {
    if (!out.some((f) => f.slide === n && f.rule === rule && f.detail === detail)) out.push({ slide: n, rule, detail, level });
  };
  const strict = !!opts.edition2027;
  const seminar = opts.form === 'seminar';
  const week = opts.week;
  const notation = strict ? (opts.notation || loadNotation()) : null;
  const lookup = notation ? makeLookup(notation) : null;
  let offPath = false;
  let recapAt = -1, curiousAt = -1, checkAt = -1;
  const sections = []; // main-path section slides before the Recap: { n, keyword }
  const newOnMain = new Set(); // registry rows of this week seen on the main path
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
      if (strict && classes.includes('card-glass')) add(n, 'card-glass', 'card-glass');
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
    // typography (style guide 5)
    const numbers = proseForNumbers(prose);
    const around = (m) => `…${numbers.slice(Math.max(0, m.index - 8), m.index + m[0].length + 4).replace(/\s+/g, ' ')}…`;
    for (const m of numbers.matchAll(/\d[ \u00A0\u2009\u202F]+%/g)) add(n, 'percent', around(m));
    for (const m of numbers.matchAll(/(?<![\w.,\u2009\u202F\/#'"=:-])(?<![A-Z][A-Za-z]+ )\d{5,}(?![\w])/g)) if (!/^[01]+$/.test(m[0])) add(n, 'thousands', around(m)); // 0/1 runs: bits; a number after a capitalised name (Intel 80386) is a name
    for (const m of numbers.matchAll(/(?<![\d.,])\d{1,3}(?: \d{3})+(?![\d])/g)) if (m[0].replace(/ /g, '').length >= 5) add(n, 'thousands', `plain space: ${around(m)}`); // groups need a thin space
    for (const m of numbers.matchAll(/\d\s*\/\s*\d/g)) add(n, 'division', around(m), 'warn');
    if (/learning\s+objectives/i.test(title)) add(n, 'objectives', title);
    if (/<!--[\s\S]*?\bSpeaker:/.test(c)) add(n, 'speaker', 'Speaker: note');
    const isSection = /^section$/.test(layout || '');
    if (!offPath && n > 1) {
      if (title.endsWith('?')) add(n, 'question', title);
      const words = proseWords(c);
      if (words > MAX_WORDS) add(n, 'words', `${words} words`);
      const notes = (c.match(/<!--([\s\S]*?)-->/g) || []).join(' ');
      if (!isSection && !/\(~\s*\d+(\.\d+)?\s*min\)/.test(notes)) add(n, 'note', 'no note with (~N min)');
      if (isSection && recapAt < 0) sections.push({ n, keyword: sectionKeyword(c) });
    }
    if (!strict) return;

    // ---- the 2027 rules, per slide ----
    for (const m of prose.matchAll(CROSS_LECTURE)) add(n, 'cross-lecture', `"${m[0]}"`);
    for (const src of mathSources(c)) {
      for (const tok of texTokens(src.tex)) {
        const { entries, retired } = lookup(tok);
        if (retired) {
          if (retired.where === 'main' && offPath) continue;
          add(n, 'notation-retired', `${tok} (${retired.symbol}: ${retired.why})`);
        } else if (!entries.length) {
          add(n, 'notation-unknown', `${tok} is not in notation.json`, 'warn');
        } else if (week != null) {
          const first = firstWeek(entries);
          if (first > week) add(n, 'notation-early', `${tok} is first on a main path in P${first}, this is P${week}`, offPath ? 'warn' : 'fail');
          else if (!offPath) for (const e of entries) if (e.week === week) newOnMain.add(e.id);
        }
      }
    }
    for (const m of c.replace(/<!--[\s\S]*?-->/g, '').matchAll(/<FormulaSteps\b[\s\S]*?\/>/g)) {
      for (const k of m[0].matchAll(/\\+([A-Za-z]+)/g)) if (!FORMULA_COMMANDS.has(k[1])) add(n, 'formula-command', `\\${k[1]}`);
    }
    if (!offPath && /\$\$/.test(c.replace(/<!--[\s\S]*?-->/g, ''))) {
      const body = c.replace(/<!--[\s\S]*?-->/g, '');
      const after = body.slice(body.lastIndexOf('$$'));
      const next = slides[i + 1]?.content || '';
      if (!/<FormulaSteps\b/.test(after) && !/<FormulaSteps\b/.test(next)) add(n, 'formula-steps', 'a $$ block with no FormulaSteps after it');
    }
    if (!seminar) for (const m of c.matchAll(/<VideoPlayer\b([^>]*)>/g)) if (!/\bcredit\s*=/.test(m[1])) add(n, 'videos', 'a VideoPlayer without credit');
  });

  const layoutOf = (k) => slides[k] && layoutOfSlide(slides[k]);
  if (!seminar && layoutOf(0) !== 'cover') add(1, 'skeleton', 'the first slide is not the cover');
  if (!seminar && layoutOf(1) !== 'quote') add(2, 'skeleton', 'the second slide is not the quote');
  if (recapAt < 0) add(0, 'skeleton', 'no Recap slide');
  if (checkAt < 0) add(0, 'skeleton', 'no Check Yourself section');
  if (recapAt > 0 && curiousAt > 0 && curiousAt < recapAt) add(curiousAt, 'skeleton', 'For the Curious before the Recap');
  if (recapAt > 0 && checkAt > 0 && checkAt < recapAt) add(checkAt, 'skeleton', 'Check Yourself before the Recap');
  if (curiousAt > 0 && checkAt > 0 && checkAt < curiousAt) add(checkAt, 'skeleton', 'Check Yourself before For the Curious');
  if (!strict) return out;

  // ---- the 2027 rules, per deck ----
  const mainEnd = [curiousAt, checkAt].filter((k) => k > 0).reduce((a, b) => Math.min(a, b), slides.length + 1);
  const main = slides.slice(0, mainEnd - 1).map((s, i) => ({ s, n: i + 1 }));
  const withClass = (k, list = slides.map((s, i) => ({ s, n: i + 1 }))) => list.filter(({ s }) => classesOf(s).includes(k));
  const machine = slides.map((s, i) => ({ s, n: i + 1 })).filter(({ s }) => /<MachineCheck\b/.test(s.content));
  if (!seminar) {
  const demos = withClass('demo');
  if (demos.length < 3) add(0, 'demos', `${demos.length} class: demo slide(s), at least 3`);
  if (!withClass('room').length) add(0, 'room', 'no class: room slide');
  const lives = withClass('live');
  if (lives.length > 3) add(lives[3].n, 'live', `${lives.length} class: live slides, at most 3`);
  const videos = slides.reduce((k, s) => k + (s.content.match(/<VideoPlayer\b/g) || []).length, 0);
  if (videos > 3) add(0, 'videos', `${videos} VideoPlayers, at most 3`);
  if (recapAt > 0) {
    const want = sections.map((x) => x.keyword);
    const got = recapRows(slides[recapAt - 1].content);
    if (want.map(norm).join('|') !== got.map(norm).join('|'))
      add(recapAt, 'recap', `rows [${got.join(', ')}] ≠ section keywords [${want.join(', ')}]`);
  }
  // An opening part (a section slide third, right after the quote) may come before the data set:
  // then the DataCard is the first slide of the deck's next stretch, before its second section
  // (Lecture 1, 2027: the part "CERN and Its Data" of the run sheet of 31 Dec 2026).
  const firstCard = slides.findIndex((s) => /<DataCard\b/.test(s.content));
  const secondSection = sections.length > 1 ? sections[1].n - 1 : slides.length;
  const opening = [2, 3].find((k) => layoutOf(k) === 'section');   // the opening part's section: third slide, or fourth after an opening clip
  const openingPart = opening != null && firstCard > opening && firstCard < secondSection;
  if (!(firstCard > -1 && firstCard < 4) && !openingPart) add(0, 'data-card', 'no <DataCard> among the first four slides, nor right after an opening part');
  const quick = main.reduce((k, { s }) => k + (s.content.match(/<QuickCheck\b/g) || []).length, 0);
  if (quick < 4 || quick > 6) add(0, 'quick-check', `${quick} Quick checks on the main path, 4 to 6`);
  const lastSection = sections.length ? sections[sections.length - 1].n : 0;
  if (!machine.length) add(0, 'machine-check', 'no <MachineCheck>', 'warn');
  for (const { n } of machine) if (lastSection && n >= lastSection && n < mainEnd) add(n, 'machine-check', `a machine check in the last part (its section is slide ${lastSection})`);
  }
  for (const { s, n } of machine) {
    for (const m of s.content.replace(/<!--[\s\S]*?-->/g, '').matchAll(/<MachineCheck\b(?:"[^"]*"|[^">])*>/g)) {
      if (!/\spart="check"/.test(m[0])) continue;
      const missing = ['verify', 'validate'].filter((k) => !new RegExp(`\\s${k}="[^"]*\\S[^"]*"`).test(m[0]));
      if (missing.length) add(n, 'machine-check', `<MachineCheck part="check"> without ${missing.join(' and ')}`);
    }
  }
  const budget = notation?.budget?.[`P${week}`];
  if (budget != null && newOnMain.size > budget)
    add(0, 'symbol-budget', `${newOnMain.size} new symbols on the main path (${[...newOnMain].join(', ')}), budget ${budget}`, 'warn');
  return out;
}

/**
 * The slides of one markdown file as Slidev counts them: timing-model's
 * splitSlides, less the empty "slide" it makes of an empty frontmatter
 * (`---` directly followed by `---`, which Slidev reads as one slide).
 */
export const sourceSlides = (markdown) =>
  splitSlides(markdown).filter((s) => (s.frontmatter || '').trim() || s.content.trim());

/** The slides of a deck's srcs, in order. */
export async function deckSourceSlides(deck) {
  const slides = [];
  for (const src of deck.srcs) slides.push(...sourceSlides(await readFile(join(CONTENT, 'slides', src), 'utf8')));
  return slides;
}

const isMain = resolve(process.argv[1] || '') === fileURLToPath(import.meta.url);
if (isMain) {
  const manifest = JSON.parse(await readFile(join(CONTENT, 'decks.json'), 'utf8'));
  const decks = manifest.decks.filter((d) => !ONLY || ONLY.includes(d.slug));
  const notation = loadNotation();
  const line = (f) => `    slide ${String(f.slide).padStart(3)}  ${f.rule.padEnd(16)} ${f.detail}`;
  let failing = 0;
  for (const d of decks) {
    const strict = d.style === 2027;
    const found = checkDeck(await deckSourceSlides(d), { edition2027: strict, week: deckWeek(d), notation, form: d.form });
    const fails = found.filter((f) => f.level === 'fail');
    const warns = found.filter((f) => f.level === 'warn');
    const byRule = {};
    for (const f of found) byRule[f.rule] = (byRule[f.rule] || 0) + 1;
    const tally = Object.entries(byRule).map(([r, k]) => `${r} ${k}`).join(', ');
    if (!found.length) { console.log(`✓ ${d.slug}: style clean`); continue; }
    if (strict) {
      if (fails.length) failing += 1;
      console.log(`${fails.length ? '✗' : '✓'} ${d.slug}: ${fails.length} style finding(s), ${warns.length} warning(s) (${tally})`);
      for (const f of fails) console.log(line(f));
      if (!QUIET) for (const f of warns) console.log(line(f).replace('slide', 'warn '));
    } else {
      console.log(`– ${d.slug}: ${found.length} style finding(s), 2026 edition, reported only (${tally})`);
      if (!QUIET) for (const f of found.slice(0, 5)) console.log(line(f));
    }
  }
  if (failing) { console.error(`\n❌ ${failing} deck(s) of the 2027 edition break the style guide.`); process.exit(1); }
  console.log('\n✅ style gate passed');
}
