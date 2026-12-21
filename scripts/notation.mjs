/**
 * notation.mjs — the notation registry (lectures/content/notation.json) as
 * code: the KaTeX of a slide split into tokens, each token looked up in the
 * registry. Used by check-style.mjs (retired and early tokens, the symbol
 * budget) and gen-glossary.mjs (the generated "Symbols" slide of a 2027 deck
 * and the workbook page "Symbols").
 *
 * A token is what a reader sees as one symbol:
 *   - a control word: `\mu`, `\eta`, `\sqrt`, `\pm`; followed by a subscript
 *     it is `\sigma_` (σ with a subscript, a different registry row from σ);
 *   - a composite: `\bar{x}`, `\hat`, `\chi^2`, `\log_2`, `\log_10`;
 *   - a letter: `N`, `x`; with a subscript `x_`; with a word as its
 *     subscript `N_{sig}` (written `N_\text{sig}`);
 *   - three retired forms: `S(N)`, `k!`, `\sigma(`.
 * Words in `\text{}` (units, labels), digits, operators and the layout
 * commands of STRUCTURAL are not tokens.
 *
 * Lookup falls back from the specific to the general: `N_{sig}` → `N_` → `N`.
 */
import { readFileSync } from 'node:fs';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
export const NOTATION_FILE = join(ROOT, 'lectures', 'content', 'notation.json');

/** Layout and relation commands: never a symbol of the registry. */
const STRUCTURAL = new Set(`
  frac dfrac tfrac cfrac cdot cdotp times div ge geq ne neq lt gt ll gg
  ldots dots cdots vdots quad qquad enspace space hspace vspace left right big Big bigg Bigg
  bigl bigr Bigl Bigr hl color textcolor displaystyle textstyle scriptstyle
  underbrace overbrace underset overset stackrel begin end mid vert lvert rvert Vert
  lbrace rbrace langle rangle lfloor rfloor lceil rceil circ degree phantom boxed
  min max exp sin cos tan equiv sim simeq to rightarrow Rightarrow longrightarrow
  leftrightarrow in notin infty colon prime underline aligned cases array tag notag
  nonumber limits nolimits percent dagger star ast bullet checkmark
`.trim().split(/\s+/));

/** Commands whose argument is words, not symbols. */
const TEXTLIKE = /\\(?:text|mathrm|textrm|textbf|textit|textsf|texttt|operatorname|mathit|mathsf|rm|unit|mbox|hbox)\s*\{[^{}]*\}/g;

export function loadNotation(file = NOTATION_FILE) {
  return JSON.parse(readFileSync(file, 'utf8'));
}

/** The tokens of one piece of KaTeX source, each once, in order of first appearance. */
export function texTokens(tex) {
  let s = ` ${tex} `;
  const out = [];
  const push = (t) => { if (!out.includes(t)) out.push(t); };
  // a word as a subscript: N_\text{sig}, N_{\text{bkg}}, \sigma_\text{stat}
  s = s.replace(/(\\[A-Za-z]+|[A-Za-z])\s*_\s*\{?\s*\\(?:text|mathrm|textrm|rm)\s*\{([^{}]*)\}\s*\}?/g, (_, base, sub) => {
    push(base.startsWith('\\') ? `${base}_` : `${base}_{${sub.trim()}}`);
    return ' ';
  });
  s = s.replace(TEXTLIKE, ' ');
  // a temperature unit: 9.32 °C, 9.32^\circ C, \degree C
  s = s.replace(/(?:°|\^\s*\{?\s*\\circ\s*\}?|\\degree(?![A-Za-z]))\s*[CFK]?(?![A-Za-z])/g, ' ');
  // retired forms that are more than one character
  if (/(^|[^A-Za-z\\])S\s*\(\s*N\s*\)/.test(s)) push('S(N)');
  if (/(^|[^A-Za-z\\])k\s*!/.test(s)) push('k!');
  if (/\\sigma\s*(\\left)?\s*\(/.test(s)) push('\\sigma(');
  // composites
  s = s.replace(/\\(?:bar|overline)\s*\{?\s*([A-Za-z])\s*\}?/g, (_, x) => { push(`\\bar{${x}}`); return ' '; });
  s = s.replace(/\\(?:hat|widehat)(?![A-Za-z])/g, () => { push('\\hat'); return ' '; });
  s = s.replace(/\\chi\s*\^\s*\{?\s*2\s*\}?/g, () => { push('\\chi^2'); return ' '; });
  s = s.replace(/\\log\s*_\s*\{?\s*(\d+)\s*\}?/g, (_, b) => { push(`\\log_${b}`); return ' '; });
  // control words; a subscript after one makes it `\name_`
  s = s.replace(/\\([A-Za-z]+)(\s*_)?/g, (_, name, sub) => {
    if (!STRUCTURAL.has(name)) push(sub ? `\\${name}_` : `\\${name}`);
    return ' ';
  });
  s = s.replace(/\\[^A-Za-z]/g, ' ');
  // letters
  for (const m of s.matchAll(/([A-Za-z])(\s*_)?/g)) push(m[2] ? `${m[1]}_` : m[1]);
  return out;
}

/** The KaTeX of a slide: `$…$`, `$$…$$` and FormulaSteps steps, outside notes and code. */
export function mathSources(content) {
  const text = content
    .replace(/<!--[\s\S]*?-->/g, ' ')
    .replace(/^(\s*)(```|~~~)[\s\S]*?^\s*\2\s*$/gm, ' ');
  const out = [];
  for (const m of text.matchAll(/<FormulaSteps\b([\s\S]*?)\/?>/g)) {
    const attrs = m[1];
    const plain = attrs.match(/(?<![:\w-])steps="([^"]*)"/);
    if (plain) for (const line of plain[1].split('\n')) if (line.trim()) out.push({ kind: 'steps', tex: line.trim() });
    const bound = attrs.match(/:steps="([^"]*)"/);
    if (bound) for (const q of bound[1].matchAll(/'((?:[^'\\]|\\.)*)'/g)) out.push({ kind: 'steps', tex: q[1].replace(/\\\\/g, '\\') });
  }
  const rest = text.replace(/<FormulaSteps\b[\s\S]*?\/?>/g, ' ').replace(/`[^`\n]*`/g, ' ');
  for (const m of rest.matchAll(/\$\$([\s\S]*?)\$\$/g)) out.push({ kind: 'display', tex: m[1] });
  const inline = rest.replace(/\$\$[\s\S]*?\$\$/g, ' ');
  for (const m of inline.matchAll(/(?<![\\$])\$([^$\n]+?)\$(?!\d)/g)) out.push({ kind: 'inline', tex: m[1] });
  return out;
}

/** A lookup function token → { entries, retired } for one registry. */
export function makeLookup(notation) {
  const byToken = new Map();
  for (const e of notation.symbols) {
    for (const t of e.tokens || []) {
      if (!byToken.has(t)) byToken.set(t, []);
      byToken.get(t).push(e);
    }
  }
  const retired = new Map((notation.retired || []).filter((r) => r.token).map((r) => [r.token, r]));
  return function lookup(token) {
    if (retired.has(token)) return { entries: [], retired: retired.get(token) };
    const tries = [token];
    const us = token.indexOf('_');
    if (us > 0) tries.push(token.slice(0, us + 1), token.slice(0, us));
    for (const t of tries) if (byToken.has(t)) return { entries: byToken.get(t), retired: null };
    return { entries: [], retired: null };
  };
}

/** The earliest week any of the entries allows the token on a main path. */
export const firstWeek = (entries) => Math.min(...entries.map((e) => e.week));

/**
 * The one entry a deck of week `week` means by a token with several entries
 * (`f`: the line in P10, the share of the work in P13): the latest entry
 * introduced by that week, else the earliest.
 */
export function entryForWeek(entries, week) {
  const known = entries.filter((e) => e.week <= week).sort((a, b) => b.week - a.week);
  return known[0] ?? [...entries].sort((a, b) => a.week - b.week)[0];
}

/** The week of a 2027 deck: `week` in decks.json, else the number of its slug. */
export const deckWeek = (deck) => deck.week ?? Number(String(deck.slug).slice(0, 2));
