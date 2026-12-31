#!/usr/bin/env node
/**
 * check-style.test.mjs — one small fixture deck per rule of check-style.mjs.
 *
 *   node scripts/check-style.test.mjs
 *
 * GOOD is a 2027 deck of week 9 that passes every rule. Each case changes it
 * in one place and expects the rule it breaks, at its level (fail or warn);
 * GOOD itself must give no finding at all. Exit 1 on any failed case.
 */
import { checkDeck, sourceSlides } from './check-style.mjs';
import { loadNotation } from './notation.mjs';

const notation = loadNotation();

/** A deck from slides `{fm, body}`; a slide without frontmatter gets an empty one. */
const md = (slides) => slides.map(({ fm = '', body }) => `---\n${fm}${fm ? '\n' : ''}---\n\n${body}\n`).join('\n');
const note = (min = 1) => `<!--\n**Say:** one line.\n(~${min} min)\n-->`;

const GOOD = [
  { fm: 'layout: cover\ntitle: "Fitting by Gradient Descent"\naims: [tool-agnosticism, reproducibility]', body: note(0.5) },
  { fm: 'layout: quote', body: `# "Nature is written in the language of mathematics."\n\nGalileo\n\n${note()}` },
  { body: `# The Data: Daily Weather of **Vilnius**\n\n<DataCard id="ghcn-vilnius" deck="p10" />\n\n${note(2)}` },
  { body: `# The Yearly Mean Rose by 0.55 °C per **Decade**\n\n${note()}` },
  { fm: 'layout: section\nhideInToc: true', body: '# Section **Number**' },
  { fm: 'class: demo', body: `# The Mean Makes S **Smallest**\n\n<MissSquares src="p10_yearly_means" />\n\n${note(3)}` },
  { body: `# S of Four **Values**\n\n$$\nS = \\sum d_i^2\n$$\n\n<FormulaSteps steps="\nS = 1 + 4 + 0 + 9\n= 14\n" />\n\n${note(2)}` },
  { body: `# The Smallest S of Three **Values**\n\n<QuickCheck>\n<template #task>\n\nValues 1, 2 and 6: the μ with the smallest S.\n\n</template>\n<template #answer>\n\n3, the mean.\n\n</template>\n</QuickCheck>\n\n${note()}` },
  { fm: 'class: room', body: `# A Rope Laid as a **Valley**\n\n${note(5)}` },
  { body: `# The Slope of S at Its **Minimum**\n\n<QuickCheck>\n<template #task>\n\nS at 2 and at 4.\n\n</template>\n<template #answer>\n\n17 and 17.\n\n</template>\n</QuickCheck>\n\n${note()}` },
  { body: `# Is Vilnius Getting **Warmer**\n\n<MachineCheck asked="Fit the yearly means." tool="a chat assistant" date="21 December 2026" ran="yes" hand="+0.55 ± 0.11 °C per decade" machine="+0.054 °C per decade" />\n\n${note(5)}` },
  { fm: 'layout: section\nhideInToc: true', body: '# Section **Line**' },
  { fm: 'class: demo', body: `# A Line Walks **Downhill**\n\n<LineDescent src="p10_yearly_means" />\n\n${note(3)}` },
  { body: `# One Step of the **Slope**\n\n$\\hat{a} \\leftarrow a - \\eta \\frac{\\partial S}{\\partial a}$, 12% of the 42 439 days.\n\n<QuickCheck>\n<template #task>\n\nη = 0.1, slope 2: the step.\n\n</template>\n<template #answer>\n\n0.2.\n\n</template>\n</QuickCheck>\n\n${note()}` },
  { fm: 'class: demo', body: `# The Slope by Start **Year**\n\n<StartYear src="p10_yearly_means" />\n\n<VideoPlayer src="x.mp4" credit="CERN" />\n\n${note(3)}` },
  { body: `# Two Starts, One **Slope**\n\n<QuickCheck>\n<template #task>\n\nFrom 1961 and 1991.\n\n</template>\n<template #answer>\n\n+0.39 and +0.55.\n\n</template>\n</QuickCheck>\n\n${note()}` },
  { body: `# Recap\n\n| Part | You can now |\n|--|--|\n| Number | find the μ with the smallest S |\n| Line | fit a and b by steps |\n\n${note()}` },
  { fm: 'layout: section\nhideInToc: true', body: '# For the **Curious**' },
  { body: `# The Poisson Height\n\n$\\lambda^k$\n\n${note()}` },
  { fm: 'layout: section\nhideInToc: true', body: '# Check **Yourself**' },
  { body: '<MCQ question="Which μ?" />' },
];

const cases = [];
/** expect(name, rule, level, change): `change` edits a copy of GOOD's slides. */
const expect = (name, rule, level, change) => cases.push({ name, rule, level, change });
const body = (i, f) => (d) => { d[i].body = f(d[i].body); };

expect('card-glass in a 2027 deck', 'card-glass', 'fail', body(3, (b) => `${b}\n\n<div class="card card-primary card-glass pad-compact">\n\nx\n\n</div>`));
expect('"last week" in visible text', 'cross-lecture', 'fail', body(3, (b) => b.replace('# The Yearly', 'Last week: the yearly mean.\n\n# The Yearly')));
expect('"Lecture 9" in a title', 'cross-lecture', 'fail', body(3, (b) => b.replace('per **Decade**', 'per **Decade**, as in Lecture 9')));
expect('"as we saw" in a card', 'cross-lecture', 'fail', body(5, (b) => `${b}\n\nAs we saw, S is smallest at the mean.`));
expect('"previous lecture"', 'cross-lecture', 'fail', body(3, (b) => `${b}\n\nThe previous lecture fitted one number.`));
expect('cross-lecture words in a note are allowed', null, null, body(3, (b) => b.replace('one line.', 'one line, as last week.')));
expect('a retired token (θ)', 'notation-retired', 'fail', body(6, (b) => b.replace('S = \\sum d_i^2', 'S(\\theta) = \\sum d_i^2')));
expect('a retired token (capital Z)', 'notation-retired', 'fail', body(13, (b) => b.replace('$\\hat{a}', '$Z = 3$, $\\hat{a}')));
expect('a retired token in FormulaSteps (∝)', 'notation-retired', 'fail', body(6, (b) => b.replace('= 14\n', '= 14\n\\propto N\n')));
expect('a bare log (base not written)', 'notation-retired', 'fail', body(6, (b) => b.replace('= 14\n', '= 14\n= \\log 14\n')));
expect('λ off the main path is allowed', null, null, () => {});
expect('λ on the main path', 'notation-retired', 'fail', body(13, (b) => b.replace('$\\hat{a}', '$\\lambda$, $\\hat{a}')));
expect('a token before its week (m, P10, in P9)', 'notation-early', 'fail', body(6, (b) => b.replace('S = \\sum d_i^2', 'S = \\sum d_i^2 + m')));
expect('a token before its week off the main path', 'notation-early', 'warn', body(18, (b) => b.replace('$\\lambda^k$', '$\\lambda^k + u$')));
expect('a temperature unit in a formula is not a symbol', null, null, body(6, (b) => b.replace('S = \\sum d_i^2', 'S = \\sum d_i^2 = 9.32 °C = 9.32^\\circ C')));
expect('an unknown token', 'notation-unknown', 'warn', body(6, (b) => b.replace('S = \\sum d_i^2', 'S = \\sum d_i^2 + g')));
expect('a command FormulaSteps does not draw', 'formula-command', 'fail', body(6, (b) => b.replace('= 14\n', '= 14 \\boxed\n')));
expect('commands FormulaSteps draws (÷, ←)', null, null, body(6, (b) => b.replace('= 14\n', '= 14 \\div 1 \\leftarrow 14\n')));
expect('a $$ block without FormulaSteps', 'formula-steps', 'fail', body(6, (b) => b.replace(/<FormulaSteps[\s\S]*?\/>/, '')));
expect('FormulaSteps on the next slide is enough', null, null, (d) => {
  const fs = d[6].body.match(/<FormulaSteps[\s\S]*?\/>/)[0];
  d[6].body = d[6].body.replace(fs, '');
  d[7].body = `${fs}\n\n${d[7].body}`;
});
expect('two demos only', 'demos', 'fail', (d) => { d[14].fm = ''; });
expect('ten demos on the main path are allowed', null, null, (d) => {
  for (let k = 0; k < 7; k++) d.splice(6, 0, { fm: 'class: demo', body: `# Demo ${k} **Here**\n\n${note(3)}` });
});
expect('no room slide', 'room', 'fail', (d) => { d[8].fm = ''; });
expect('four live slides', 'live', 'fail', (d) => {
  for (const k of [3, 6, 7, 9]) d[k].fm = 'class: live';
});
expect('four videos', 'videos', 'fail', body(14, (b) => `${b}\n\n<VideoPlayer src="a.mp4" credit="a" />\n<VideoPlayer src="b.mp4" credit="b" />\n<VideoPlayer src="c.mp4" credit="c" />`));
expect('a video without credit', 'videos', 'fail', body(14, (b) => b.replace(' credit="CERN"', '')));
expect('a recap row that is not a section keyword', 'recap', 'fail', body(16, (b) => b.replace('| Line |', '| Fit |')));
expect('a recap with a missing row', 'recap', 'fail', body(16, (b) => b.replace('| Line | fit a and b by steps |\n', '')));
expect('no data card in the first four slides', 'data-card', 'fail', body(2, (b) => b.replace('<DataCard id="ghcn-vilnius" deck="p10" />', '')));
expect('three Quick checks', 'quick-check', 'fail', body(15, (b) => b.replace(/<QuickCheck>[\s\S]*<\/QuickCheck>/, '')));
expect('seven Quick checks', 'quick-check', 'fail', (d) => {
  const qc = d[7].body.match(/<QuickCheck>[\s\S]*<\/QuickCheck>/)[0];
  for (const k of [3, 6, 9]) d[k].body = `${d[k].body}\n\n${qc}`;
});
expect('a machine check in the last part', 'machine-check', 'fail', (d) => {
  const [mc] = d.splice(10, 1);
  d.splice(12, 0, mc);
});
const checkSlide = (attrs) => (d) => { d.splice(11, 0, { body: `# The Check of the **Slope**\n\n<MachineCheck part="check"${attrs}>\n\n| Start | By hand |\n|--|--|\n| 1991 | +0.55 |\n\n</MachineCheck>\n\n${note()}` }); };
expect('a machine check with both lines, one per row', null, null, checkSlide('\n  verify="the same years by hand: slope > 0 again"\n  validate="the start year"'));
expect('a machine check with verify only', 'machine-check', 'fail', checkSlide(' verify="the same years by hand"'));
expect('a machine check with an empty validate', 'machine-check', 'fail', checkSlide(' verify="the same years by hand" validate=""'));
expect('a machine check in the 2026 form', 'machine-check', 'fail', checkSlide(' check="The same years by hand: the same slope"'));
expect('the 2026 form in a 2026 deck', null, null, checkSlide(' check="The same years by hand: the same slope"'));
cases.at(-1).opts = { edition2027: false };
expect('no machine check', 'machine-check', 'warn', (d) => { d.splice(10, 1); });
expect('more new symbols than the budget', 'symbol-budget', 'warn', body(13, (b) => b.replace('$\\hat{a}', '$h, \\chi^2$, $\\hat{a}')));
cases.at(-1).opts = { notation: { ...notation, budget: { P9: 8 } } };
expect('a space before %', 'percent', 'fail', body(13, (b) => b.replace('12%', '12 %')));
expect('five digits without a thin space', 'thousands', 'fail', body(13, (b) => b.replace('42 439', '42439')));
expect('five digits grouped with a plain space', 'thousands', 'fail', body(13, (b) => b.replace('42\u2009439', '42 439')));
expect('a run of bits is not a number', null, null, body(13, (b) => b.replace('42 439 days', '42 439 days; 01000001 is A')));
expect('a station id is not a number', null, null, body(3, (b) => `${b}\n\nStation LH000026730.`));
expect('a slash between digits', 'division', 'warn', body(13, (b) => b.replace('12%', '56/124 = 0.45, 12%')));
expect('a unit with a solidus is allowed', null, null, body(13, (b) => b.replace('12%', '59.9 km/s, 12%')));
expect('the 2027 rules do not run on a 2026 deck', null, null, () => {});
cases.at(-1).opts = { edition2027: false };
expect('a 2026 deck with card-glass is not flagged', null, null, body(3, (b) => `${b}\n\n<div class="card card-glass">x</div>`));
cases.at(-1).opts = { edition2027: false };
// the seminar form: no cover, quote, demos, room, data card or quick checks, and five clips without credit
cases.push({ name: 'seminar form: the structure rules are left out', rule: null, level: null, change: (d) => {
  d.splice(0, 17,
    { body: `<VideoPlayer src="a.mp4" />\n\n${note()}` }, { body: `<VideoPlayer src="b.mp4" />\n\n${note()}` },
    { body: `<VideoPlayer src="c.mp4" />\n\n${note()}` }, { body: `<VideoPlayer src="d.mp4" />\n\n${note()}` },
    { body: `<VideoPlayer src="e.mp4" />\n\n${note()}` },
    { body: `# Recap\n\n| Part | You can now |\n|--|--|\n| Bits | read a byte |\n\n${note()}` });
}, opts: { form: 'seminar' } });
cases.push({ name: 'seminar form: a per-slide rule still holds', rule: 'minus', level: 'fail', change: (d) => { d[3].body = d[3].body.replace('0.55 °C', '-0.55 °C'); }, opts: { form: 'seminar' } });

let failed = 0;
const run = (deck, opts) => checkDeck(sourceSlides(md(deck)), { edition2027: true, week: 9, notation, ...opts });

const base = run(GOOD.map((s) => ({ ...s })));
if (base.length) {
  failed += 1;
  console.log('✗ GOOD gives findings:');
  for (const f of base) console.log(`    slide ${f.slide} ${f.rule} [${f.level}] ${f.detail}`);
} else console.log('✓ GOOD: no finding');

for (const c of cases) {
  const deck = GOOD.map((s) => ({ ...s }));
  c.change(deck);
  const found = run(deck, c.opts);
  const ok = c.rule
    ? found.some((f) => f.rule === c.rule && f.level === c.level) && !found.some((f) => f.rule !== c.rule && f.level === 'fail')
    : !found.length;
  if (!ok) failed += 1;
  console.log(`${ok ? '✓' : '✗'} ${c.name}${c.rule ? ` → ${c.rule} (${c.level})` : ' → nothing'}`);
  if (!ok) for (const f of found) console.log(`    slide ${f.slide} ${f.rule} [${f.level}] ${f.detail}`);
}
console.log(`\n${cases.length + 1 - failed} of ${cases.length + 1} passed`);
process.exit(failed ? 1 : 0);
