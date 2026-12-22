#!/usr/bin/env node
/**
 * check-demos.mjs — press every control of every demo and look at the result.
 *
 * On every `class: demo` slide of a deck with `"style": 2027` or
 * `"gallery": true` in lectures/content/decks.json (kit contract
 * docs/superpowers/specs/2026-12-21-course-2027-kit-contract.md, section 3):
 *
 *   the opening state, every slider at its minimum, middle and maximum, and
 *   every button once ("reset" last; buttons that appear after a press, as
 *   "descend" does once both axes are logarithmic, are pressed too).
 *
 * In each state the slide is opened twice, as the presenter's window
 * (/presenter/N) and as the audience's (/N), in one browser, and the controls
 * are worked in the presenter's. A state fails on
 *
 *   - overflow: the slide's layout scrolls, or a part of the demo is wider or
 *     taller than its box, or the instruction line is cut or over 60 characters
 *   - "NaN" or "Infinity" in the visible text
 *   - a hyphen before a digit (a minus is U+2212), or "−0" as a number. Text
 *     shown as it is typed or stored (`-0400`, `-n 1`) is left out of this one
 *     check: in a demo, only an element of class `data-verbatim`; in the
 *     slide's own markdown (its title and caption, outside the demo's frame),
 *     also a code span or block, as check-style.mjs reads them
 *   - an audience window that differs from the presenter's (text, slider
 *     values, chosen buttons, and the marks of the 2D plots)
 *   - "reset" not giving the opening state back
 *   - an error on the page
 *
 * One screenshot of the audience window per state goes to
 * .qa-demos/<slug>/slide-NNN-KK-<state>.png.
 *
 * Usage (a heavy render: run it under the lock, one at a time):
 *   flock /tmp/slidev-stage-shots.lock node scripts/check-demos.mjs [--only <slug>[,<slug>]] [--no-build] [--slides 3,7]
 *     --only      these decks (default: every style-2027 and gallery deck)
 *     --no-build  reuse .qa-dist/<slug> (otherwise built with --flat-base)
 *     --slides    only these slide numbers
 *
 * Exit 0 = every state passes; 1 = a failure; 2 = nothing to check or a setup error.
 * Requires playwright-chromium (a devDependency).
 */
import { createServer } from 'node:http';
import { readFile, stat, mkdir, rm } from 'node:fs/promises';
import { readFileSync, existsSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { dirname, join, extname, normalize } from 'node:path';
import { fileURLToPath } from 'node:url';
import { chromium } from 'playwright-chromium';

const ROOT = join(dirname(fileURLToPath(import.meta.url)), '..');
const QA_DIST = join(ROOT, '.qa-dist');
const OUT = join(ROOT, '.qa-demos');
const argv = process.argv.slice(2);
const opt = (name) => { const i = argv.indexOf(name); return i > -1 ? argv[i + 1] : null; };
const ONLY = opt('--only')?.split(',').map((s) => s.trim()).filter(Boolean) ?? null;
const SLIDES = opt('--slides')?.split(',').map(Number) ?? null;
const NO_BUILD = argv.includes('--no-build');
const TOL = 2;                 // px
const SETTLE_MS = 6500;        // a "play" button runs for 4 s
const MAX_BUTTONS = 40;

const manifest = JSON.parse(readFileSync(join(ROOT, 'lectures', 'content', 'decks.json'), 'utf8'));
const decks = manifest.decks.filter((d) => (d.style === 2027 || d.gallery === true) && (!ONLY || ONLY.includes(d.slug)));
if (!decks.length) {
  console.error(ONLY ? `No style-2027 or gallery deck among: ${ONLY.join(', ')}` : 'No style-2027 or gallery deck in decks.json.');
  process.exit(2);
}

if (!NO_BUILD) {
  const build = spawnSync('node', ['scripts/build-all.mjs', '--flat-base', '--out', '.qa-dist', '--only', decks.map((d) => d.slug).join(',')], { cwd: ROOT, stdio: 'inherit' });
  if (build.status !== 0) { console.error('❌ build failed'); process.exit(2); }
}

const MIME = {
  '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
  '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg',
  '.webp': 'image/webp', '.woff': 'font/woff', '.woff2': 'font/woff2', '.ttf': 'font/ttf', '.ico': 'image/x-icon',
};
function serve(distDir) {
  const server = createServer(async (req, res) => {
    try {
      const url = decodeURIComponent(req.url.split('?')[0]);
      let fp = normalize(join(distDir, url));
      if (!fp.startsWith(normalize(distDir))) { res.statusCode = 403; return res.end(); }
      let s = await stat(fp).catch(() => null);
      if (s && s.isDirectory()) { fp = join(fp, 'index.html'); s = await stat(fp).catch(() => null); }
      if (!s) fp = join(distDir, 'index.html');
      res.setHeader('Content-Type', MIME[extname(fp)] || 'application/octet-stream');
      res.end(await readFile(fp));
    } catch (e) { res.statusCode = 500; res.end(String(e)); }
  });
  return new Promise((r) => server.listen(0, '127.0.0.1', () => r({ server, base: `http://127.0.0.1:${server.address().port}` })));
}

// ---- what is read from a window (runs in the page) ----------------------------------------------
// `scope` is the CSS selector of the slide: the audience's page, or the presenter's main slide.
function readState({ scope, tol }) {
  const pg = document.querySelector(scope);
  const layout = pg?.querySelector('.slidev-layout');
  if (!pg || !layout) return { missing: true };
  const frames = [...pg.querySelectorAll('.demo-frame')];
  const shown = (el) => { const cs = getComputedStyle(el); return cs.visibility !== 'hidden' && cs.display !== 'none'; };
  const svgText = [...pg.querySelectorAll('svg text')].filter(shown).map((t) => t.textContent.trim()).filter(Boolean);
  const text = `${layout.innerText}\n${svgText.join('\n')}`;
  const problems = [];
  if (layout.scrollHeight - layout.clientHeight > tol || layout.scrollWidth - layout.clientWidth > tol)
    problems.push(`the slide overflows by ${layout.scrollWidth - layout.clientWidth} × ${layout.scrollHeight - layout.clientHeight} px`);
  const scale = layout.getBoundingClientRect().width / layout.offsetWidth || 1;
  for (const f of frames) {
    const fr = f.getBoundingClientRect();
    for (const el of f.querySelectorAll('.demo-side, .demo-controls, .demo-readouts, .demo-readout, .demo-plots, .demo-plot, .demo-buttons, .demo-slider, .demo-table, .demo-row-wide, .demo-row-value, .demo-row-label')) {
      if (el.scrollWidth - el.clientWidth > tol && getComputedStyle(el).overflowX !== 'visible') problems.push(`.${el.classList[0]} is ${el.scrollWidth - el.clientWidth} px wider than its box`);
      const r = el.getBoundingClientRect();
      const over = Math.max(r.right - fr.right, fr.left - r.left, r.bottom - fr.bottom, fr.top - r.top) / scale;
      if (over > tol) problems.push(`.${el.classList[0]} leaves the demo's frame by ${Math.round(over)} px ("${(el.innerText || '').trim().slice(0, 40)}")`);
    }
    const ins = f.querySelector('.demo-instruction');
    if (ins) {
      const words = ins.textContent.trim();
      if (words.length > 60) problems.push(`the instruction line has ${words.length} characters (at most 60): "${words}"`);
      if (ins.scrollWidth - ins.clientWidth > 1) problems.push(`the instruction line is cut: "${words}"`);
    }
    if (f.dataset.ready !== 'yes') problems.push('the demo did not load its data');
  }
  if (!frames.length) problems.push('no demo (a .demo-frame) on a `class: demo` slide');
  if (/NaN/.test(text)) problems.push('"NaN" in the visible text');
  if (/Infinity/.test(text)) problems.push('"Infinity" in the visible text');
  // Bytes of a file and typed commands keep their hyphens. Their elements are taken out of a copy
  // of the slide, so the same characters anywhere else on the slide are still checked: in a demo
  // only class data-verbatim; outside the demo's frame also the markdown's code spans and blocks.
  const copy = layout.cloneNode(true);
  for (const el of copy.querySelectorAll('.data-verbatim, code, pre')) if (el.matches('.data-verbatim') || !el.closest('.demo-frame')) el.remove();
  copy.style.position = 'absolute';
  layout.after(copy);              // in the page for this one read: innerText and the styles need the layout
  const plain = `${copy.innerText}\n${[...copy.querySelectorAll('svg text')].filter(shown).map((t) => t.textContent.trim()).filter(Boolean).join('\n')}`;
  copy.remove();
  const hyphen = plain.match(/(^|[^\w\d])-\d[\d.,]*/);
  if (hyphen) problems.push(`a hyphen before a digit: "${hyphen[0].trim()}" (a minus is U+2212)`);
  const minusZero = text.match(/\u22120(?:[.,]0+)?(?![\d.,])/);
  if (minusZero) problems.push(`"${minusZero[0]}" in the visible text`);

  // what both windows must agree on
  const num = (v) => (Number.isFinite(Number(v)) ? Math.round(Number(v)) : v);
  const marks = [...pg.querySelectorAll('.demo-svg')].map((svg) => [...svg.querySelectorAll('circle, line, rect, text')].map((el) => {
    const a = (k) => (el.hasAttribute(k) ? num(el.getAttribute(k)) : '');
    return `${el.tagName[0]}${a('cx')},${a('cy')},${a('x1')},${a('y1')},${a('x2')},${a('y2')},${a('x')},${a('y')}`;
  }).join(';')).join('|');
  const sig = JSON.stringify({
    text: frames.map((f) => f.querySelector('.demo-side')?.innerText.replace(/\s+/g, ' ').trim() ?? ''),
    ranges: [...pg.querySelectorAll('.demo-frame input[type=range]')].map((r) => r.value),
    on: [...pg.querySelectorAll('.demo-frame .demo-btn.on')].map((b) => b.dataset.demoButton),
    marks,
  });
  // what "reset" must give back: the readouts and the sliders (not a "turn"/"stop" label, which follows the frame rate)
  const bare = JSON.stringify({
    text: frames.map((f) => f.querySelector('.demo-readouts')?.innerText.replace(/\s+/g, ' ').trim() ?? ''),
    ranges: JSON.parse(sig).ranges,
  });
  return {
    problems,
    sig,
    bare,
    sliders: [...pg.querySelectorAll('.demo-frame input[type=range]')].map((r) => ({ min: Number(r.min), max: Number(r.max), step: Number(r.step) || 1, value: Number(r.value), disabled: r.disabled })),
    buttons: [...pg.querySelectorAll('.demo-frame [data-demo-button]')].filter((b) => !b.disabled).map((b) => b.dataset.demoButton),
  };
}

const slug = (s) => String(s).replace(/\u2212/g, 'm').replace(/[^\w.]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40) || 'state';
const pad = (n, w) => String(n).padStart(w, '0');

async function checkDeck(deck, browser) {
  const distDir = join(QA_DIST, deck.slug);
  if (!existsSync(join(distDir, 'index.html'))) { console.error(`❌ ${deck.slug}: no build at .qa-dist/${deck.slug} (run without --no-build)`); return { fail: 1, states: 0, slides: 0 }; }
  const { server, base } = await serve(distDir);
  const outDir = join(OUT, deck.slug);
  await rm(outDir, { recursive: true, force: true });
  await mkdir(outDir, { recursive: true });

  const context = await browser.newContext({ viewport: { width: 980, height: 552 }, deviceScaleFactor: 2 });
  const errors = [];
  const watch = (page, who) => page.on('pageerror', (e) => { if (!/Wake Lock/i.test(String(e))) errors.push(`${who}: ${String(e).split('\n')[0]}`); });
  const audience = await context.newPage();
  const presenter = await context.newPage();
  await presenter.setViewportSize({ width: 1600, height: 900 });
  watch(audience, 'audience');
  watch(presenter, 'presenter');

  // which slides are demo slides: read every slide's layout class once
  await audience.goto(`${base}/#/1`, { waitUntil: 'networkidle' });
  await audience.waitForSelector('.slidev-layout', { timeout: 30000 });
  const total = await audience.evaluate(() => window.__slidev__?.nav?.total ?? null)
    ?? await audience.evaluate(() => { const m = document.body.innerText.match(/\b\d+\s*\/\s*(\d+)\b/); return m ? Number(m[1]) : null; });
  if (!total) { console.error(`❌ ${deck.slug}: could not read the slide count`); await context.close(); server.close(); return { fail: 1, states: 0, slides: 0 }; }
  const demoSlides = [];
  for (let n = 1; n <= total; n++) {
    if (SLIDES && !SLIDES.includes(n)) continue;
    await audience.evaluate((n) => { location.hash = `#/${n}`; }, n);
    const ok = await audience.waitForSelector(`.slidev-page[data-slidev-no="${n}"] .slidev-layout`, { timeout: 8000 }).then(() => true).catch(() => false);
    if (ok && await audience.evaluate((n) => document.querySelector(`.slidev-page[data-slidev-no="${n}"] .slidev-layout`).classList.contains('demo'), n)) demoSlides.push(n);
  }
  console.log(`▶ ${deck.slug}: ${demoSlides.length} demo slide(s) of ${total}: ${demoSlides.join(', ') || '–'}`);

  let fail = 0;
  let states = 0;
  for (const n of demoSlides) {
    const aScope = `.slidev-page[data-slidev-no="${n}"]`;
    const pScope = `.grid-section.main .slidev-page[data-slidev-no="${n}"]`;
    await presenter.goto(`${base}/#/presenter/${n}`, { waitUntil: 'networkidle' });
    await presenter.reload({ waitUntil: 'networkidle' });
    await audience.goto(`${base}/#/${n}`, { waitUntil: 'networkidle' });
    await audience.reload({ waitUntil: 'networkidle' });
    const title = await audience.evaluate((s) => document.querySelector(`${s} h1`)?.innerText.replace(/\s+/g, ' ').trim() ?? '', aScope);
    const loaded = async (page, scope) => page.waitForSelector(`${scope} .demo-frame[data-ready="yes"]`, { timeout: 15000 }).then(() => true).catch(() => false);
    if (!(await loaded(presenter, pScope)) || !(await loaded(audience, aScope))) {
      console.log(`  ✗ slide ${n} "${title}": the demo did not load in ${await loaded(presenter, pScope) ? 'the audience' : 'the presenter'} window`);
      fail++;
      continue;
    }
    await presenter.waitForTimeout(500);
    const slideFails = [];
    let k = 0;
    let opening = null;

    // read both windows until they agree (or the time is up), then judge the state
    async function state(label) {
      const t0 = Date.now();
      let a, p;
      for (;;) {
        await presenter.waitForTimeout(350);
        p = await presenter.evaluate(readState, { scope: pScope, tol: TOL });
        a = await audience.evaluate(readState, { scope: aScope, tol: TOL });
        if (!p.missing && !a.missing && p.sig === a.sig) {
          await presenter.waitForTimeout(250);                       // and still the same a moment later
          const p2 = await presenter.evaluate(readState, { scope: pScope, tol: TOL });
          if (p2.sig === p.sig) break;
        }
        if (Date.now() - t0 > SETTLE_MS) break;
      }
      states++;
      const problems = [];
      if (p.missing || a.missing) problems.push(`the slide is not shown in ${p.missing ? 'the presenter' : 'the audience'} window`);
      else {
        for (const x of p.problems) problems.push(`presenter: ${x}`);
        for (const x of a.problems) if (!p.problems.includes(x)) problems.push(`audience: ${x}`);
        if (p.sig !== a.sig) {
          const P = JSON.parse(p.sig);
          const A = JSON.parse(a.sig);
          const what = ['text', 'ranges', 'on', 'marks'].filter((key) => JSON.stringify(P[key]) !== JSON.stringify(A[key]));
          problems.push(`the audience window differs from the presenter's (${what.join(', ')})${what.includes('text') ? `: presenter "${P.text.join(' / ').slice(0, 110)}" audience "${A.text.join(' / ').slice(0, 110)}"` : ''}`);
        }
      }
      while (errors.length) problems.push(`error on the page, ${errors.shift()}`);
      const file = `slide-${pad(n, 3)}-${pad(k++, 2)}-${slug(label)}.png`;
      await audience.screenshot({ path: join(outDir, file) });
      if (problems.length) slideFails.push({ label, problems, file });
      return p;
    }

    opening = await state('opening');
    // every slider at its minimum, middle and maximum
    const sliders = opening.sliders ?? [];
    for (let i = 0; i < sliders.length; i++) {
      const now = (await presenter.evaluate(readState, { scope: pScope, tol: TOL })).sliders?.[i];
      if (!now || now.disabled) continue;
      const mid = now.min + Math.round((now.max - now.min) / 2 / now.step) * now.step;
      for (const [name, v] of [['min', now.min], ['mid', Number(mid.toPrecision(12))], ['max', now.max]]) {
        await presenter.locator(`${pScope} .demo-frame input[type=range]`).nth(i).evaluate((el, v) => {
          Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(el, String(v));
          el.dispatchEvent(new Event('input', { bubbles: true }));
        }, v);
        await state(`slider${i + 1}-${name}-${v}`);
      }
    }
    const hasReset = (await presenter.evaluate(readState, { scope: pScope, tol: TOL })).buttons?.includes('reset');
    if (hasReset && sliders.length) {
      await presenter.locator(`${pScope} .demo-frame [data-demo-button="reset"]`).first().click();
      await presenter.waitForTimeout(200);
    }
    // every button once; a button that appears after a press is pressed too
    const pressed = new Set(['reset']);
    for (let guard = 0; guard < MAX_BUTTONS; guard++) {
      const here = await presenter.evaluate(readState, { scope: pScope, tol: TOL });
      const next = (here.buttons ?? []).find((id) => !pressed.has(id));
      if (next === undefined) break;
      pressed.add(next);
      await presenter.locator(`${pScope} .demo-frame [data-demo-button="${next}"]`).first().click();
      await state(`button-${next}`);
    }
    if (hasReset) {
      await presenter.locator(`${pScope} .demo-frame [data-demo-button="reset"]`).first().click();
      const back = await state('button-reset');
      if (!back.missing && back.bare !== opening.bare) slideFails.push({ label: 'button-reset', problems: ['"reset" does not give the opening state back'], file: '' });
    } else slideFails.push({ label: 'controls', problems: ['no "reset" button'], file: '' });

    if (slideFails.length) {
      fail += slideFails.length;
      console.log(`  ✗ slide ${n} "${title}": ${k} states, ${slideFails.length} failed`);
      for (const f of slideFails) for (const p of f.problems) console.log(`      ${f.label}: ${p}${f.file ? `  (${f.file})` : ''}`);
    } else console.log(`  ✓ slide ${n} "${title}": ${k} states (${sliders.length} slider${sliders.length === 1 ? '' : 's'}, ${pressed.size} button${pressed.size === 1 ? '' : 's'})`);
  }
  await context.close();
  server.close();
  return { fail, states, slides: demoSlides.length };
}

const browser = await chromium.launch();
let fail = 0;
let states = 0;
let slides = 0;
for (const deck of decks) {
  const r = await checkDeck(deck, browser);
  fail += r.fail;
  states += r.states;
  slides += r.slides;
}
await browser.close();
if (fail) { console.log(`❌ check-demos: ${fail} failure(s) in ${states} states on ${slides} demo slide(s). Screenshots: .qa-demos/`); process.exit(1); }
if (!slides) { console.log('check-demos: no `class: demo` slide in the selected decks.'); process.exit(0); }
console.log(`✅ check-demos: ${states} states on ${slides} demo slide(s) of ${decks.length} deck(s) pass. Screenshots: .qa-demos/`);
