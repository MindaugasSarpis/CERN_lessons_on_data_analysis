#!/usr/bin/env node
/**
 * check-slides.mjs — fast full-deck visual QA harness.
 *
 * Renders EVERY slide of a built deck and (a) measures content overflow and
 * (b) optionally screenshots each slide, so the whole deck can be checked for
 * overflow AND reviewed for content/style on each styling iteration.
 *
 * Speed: instead of a full page-reload per slide, each worker loads the deck
 * ONCE and then client-side-navigates (history + popstate) through its shard,
 * settling on `.slidev-page[data-slidev-no=N]` (instant, reliable). N workers
 * run in parallel. ~10-20s for the whole published deck vs ~5min for reload-
 * per-slide.
 *
 * Runner editors ({monaco-run}): the check waits for Monaco and the runner
 * row to mount before measuring, and fails a slide whose code has a line
 * wider than its editor (cut off at the right edge on the projector).
 *
 * 3D explainers (`<Explain3D>`, slidev-addon-explain3d): the check waits for
 * each to load and draw, and fails a slide whose explainer is not drawn live
 * as SVG (still loading after 8 s, or fallen back to its still picture).
 *
 * Formula steps (`<FormulaSteps>`): every step is shown for the measurement,
 * and a step that leaves its column or lies on a figure, table or card fails.
 *
 * The 2027 decks (`.course-2027`), faults that stay inside the slide's
 * picture: content in the slide's padding, a column that ends under or beside
 * its grid (a card on the caption below it), a line of code longer than its
 * block, a line of code wrapped with a word or two alone on its second line
 * ("-n 1"), and words run together: a word space drawn at under half its
 * width ("Whatit does"), or a narrow space between two letters. A block of
 * code that changes on a click (magic-move) is then stepped through as the
 * lecturer does it, transitions on, and fails at a step whose code is wider
 * than its block or wraps that way.
 *
 * Flake guard: offenders and unrendered slides are re-measured once on a
 * fresh page before the gate fails — near-tolerance one-offs under parallel
 * load (the ~10px flake) clear themselves; only reproducible overflow fails.
 *
 * Usage:
 *   1. Build through a generated deck entry (NOT a single slides/NN_*.md —
 *      that drops the custom theme), e.g.:
 *        node scripts/build-all.mjs --flat-base --out .qa-dist --only 06-version-control
 *   2. node scripts/check-slides.mjs .qa-dist/06-version-control [options]
 *        --shots <dir>      also write <dir>/slide-<NNN>.png for every slide
 *        --workers <n>      parallel browser pages (default 6)
 *        --tolerance <px>   overflow tolerance (default 6)
 *        --only 8,76,...    check only these slide numbers
 *
 * Exit 0 = all slides fit; 1 = at least one overflows (or error).
 * Requires playwright-chromium (already a devDependency).
 */
import { createServer } from 'node:http';
import { readFile, stat, mkdir } from 'node:fs/promises';
import { join, extname, normalize } from 'node:path';
import { chromium } from 'playwright-chromium';

const argv = process.argv.slice(2);
const distDir = argv[0];
if (!distDir || distDir.startsWith('--')) {
  console.error('usage: node scripts/check-slides.mjs <distDir> [--shots <dir>] [--workers n] [--tolerance px] [--only a,b,c]');
  process.exit(2);
}
const opt = (name, def) => { const i = argv.indexOf(name); return i > -1 ? argv[i + 1] : def; };
const TOL = Number(opt('--tolerance', 6));
const WORKERS = Number(opt('--workers', 6));
const SHOTS = opt('--shots', null);
const ONLY = argv.includes('--only') ? opt('--only').split(',').map(Number) : null;

const MIME = {
  '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript',
  '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.jfif': 'image/jpeg',
  '.webp': 'image/webp', '.avif': 'image/avif', '.gif': 'image/gif',
  '.woff': 'font/woff', '.woff2': 'font/woff2', '.ttf': 'font/ttf',
  '.mp4': 'video/mp4', '.ico': 'image/x-icon',
};

const server = createServer(async (req, res) => {
  try {
    const url = decodeURIComponent(req.url.split('?')[0]);
    let fp = normalize(join(distDir, url));
    if (!fp.startsWith(normalize(distDir))) { res.statusCode = 403; return res.end(); }
    let s = await stat(fp).catch(() => null);
    if (s && s.isDirectory()) { fp = join(fp, 'index.html'); s = await stat(fp).catch(() => null); }
    if (!s) fp = join(distDir, 'index.html'); // SPA fallback
    res.setHeader('Content-Type', MIME[extname(fp)] || 'application/octet-stream');
    res.end(await readFile(fp));
  } catch (e) { res.statusCode = 500; res.end(String(e)); }
});
const port = await new Promise((r) => server.listen(0, '127.0.0.1', () => r(server.address().port)));
const base = `http://127.0.0.1:${port}`;

// Hide decorative backdrops (they intentionally bleed past the frame) and
// pre-click v-click transforms (parked off-frame before reveal), plus all
// transitions (so no outgoing slide lingers), so we measure real CONTENT.
const NEUTRALIZE = `
  *, *::before, *::after { transition: none !important; animation: none !important; }
  .aurora, .vol-light, .cover-bg, .cover-accent, .section-accent { display: none !important; }
  /* Force the fully-revealed end-state: v-click/reveal content is otherwise
     hidden at click-index 0, so screenshots would miss it and overflow would
     be measured pre-reveal. Showing all of it makes screenshots faithful and
     overflow worst-case (fits in every click state → fits, period). */
  .slidev-vclick-hidden, .reveal-left, .reveal-up, .reveal-scale, .reveal-blur {
    transform: none !important; filter: none !important;
    visibility: visible !important; opacity: 1 !important;
  }
  .anim-ex.slidev-vclick-hidden { max-height: none !important; }
  .fs-future { visibility: visible !important; opacity: 1 !important; transform: none !important; }`;

// Code and words of a 2027 slide, measured in the page (window.__qaWords).
//  tail:   a line of code wrapped by the theme (a terminal wraps a line longer than the smallest
//          code size allows) whose last visual line holds under TAIL characters: "-n 1" under a
//          command reads as a line of its own.
//  spaces: where the word spaces of the slide's text are (up to SPACES of them, evenly taken),
//          for the look at the picture below (lostSpaces): a word space drawn at under 0.45 of
//          the width the face gives it. Chromium on Linux paints each letter at a whole pixel
//          unless the text is set with text-rendering: geometricPrecision; at the fitted sizes
//          the letters then spread and the space closes ("Whatit does", "them.Whether": review
//          3, 31 Dec 2026). The page's own measures (ranges) do not show it: they give the place
//          a letter has in the line, not where it is painted.
//  narrow: a narrow or zero-width space between two letters (a typesetting rule gone wrong: the
//          narrow no-break space belongs between the digits of a number only).
//  steps:  the slide holds a block of code that changes on a click.
const TAIL = 16;
const SPACES = 80;
function qaWords(el, TAIL, SPACES) {
  const zoom = el.getBoundingClientRect().width / el.offsetWidth || 1;
  const shown = (x) => {
    for (let a = x; a && a !== el; a = a.parentElement) {
      const p = getComputedStyle(a);
      if (p.position === 'fixed' || p.visibility === 'hidden' || p.display === 'none' || p.opacity === '0') return false;
    }
    return true;
  };
  const range = document.createRange();
  const box = (node, i) => { range.setStart(node, i); range.setEnd(node, i + 1); const r = range.getClientRects(); return r.length ? r[r.length - 1] : null; };
  // code: the characters of each line as typed, by the visual line they are drawn on
  let tail = '';
  for (const pre of el.querySelectorAll('pre')) {
    if (pre.closest('.demo-frame, .slidev-monaco-container') || !pre.clientWidth || !shown(pre)) continue;
    if (!getComputedStyle(pre.querySelector('code') || pre).whiteSpace.startsWith('pre-wrap')) continue;
    const lines = [[]];
    const walk = document.createTreeWalker(pre, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
    for (let t = walk.nextNode(); t; t = walk.nextNode()) {
      if (t.nodeType === 1) { if (t.tagName === 'BR') lines.push([]); continue; }
      for (let i = 0; i < t.nodeValue.length; i++) {
        const ch = t.nodeValue[i];
        if (ch === '\n') { lines.push([]); continue; }
        const r = box(t, i);
        if (r && r.width) lines[lines.length - 1].push([ch, r.top]);
      }
    }
    for (const line of lines) {
      if (!line.length) continue;
      const last = Math.max(...line.map((c) => c[1]));
      const first = Math.min(...line.map((c) => c[1]));
      if (last - first < 4) continue;
      const end = line.filter((c) => c[1] > last - 4).map((c) => c[0]).join('').trim();
      if (end.length < TAIL && !tail) tail = end;
    }
  }
  // words
  const SKIP = 'pre, code, .katex, .fs, svg, .demo-frame, .slidev-monaco-container, .mermaid, textarea, script, style, nav, .slidev-icon-btn';
  const spaces = [], narrow = [];
  const space = new Map();
  const canvas = document.createElement('canvas').getContext('2d');
  const walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
  for (let t = walk.nextNode(); t; t = walk.nextNode()) {
    const s = t.nodeValue, p = t.parentElement;
    if (!p || !s.trim() || p.closest(SKIP) || !p.getClientRects().length || !shown(p)) continue;
    const cs = getComputedStyle(p);
    if (cs.letterSpacing !== 'normal' && parseFloat(cs.letterSpacing) < 0) continue;
    const px = parseFloat(cs.fontSize);
    const face = `${cs.fontStyle} ${cs.fontWeight} 100px ${cs.fontFamily}`;
    if (!space.has(face)) { canvas.font = face; space.set(face, (canvas.measureText('n n').width - canvas.measureText('nn').width) / 100); }
    const wide = space.get(face) * px * zoom; // a word space of this face, in screen px
    for (let i = 1; i < s.length - 1; i++) {
      const c = s.charCodeAt(i);
      const letters = /\p{L}/u.test(s[i - 1]) && /\p{L}/u.test(s[i + 1]);
      if ((c === 0x202F || c === 0x2009 || c === 0x200A || c === 0x200B) && letters) narrow.push(s.slice(Math.max(0, i - 10), i + 10).trim());
      if ((c !== 0x20 && c !== 0xA0) || /\s/.test(s[i - 1]) || /\s/.test(s[i + 1])) continue;
      const a = box(t, i - 1), b = box(t, i + 1);
      if (!a || !b || !a.width || !b.width || Math.abs(a.top - b.top) > 2) continue;
      // with the letters of the two words around it, up to four a side, on the same line
      let l = a.left, r = b.right;
      for (let k = i - 2; k >= Math.max(0, i - 4) && !/\s/.test(s[k]); k--) { const q = box(t, k); if (!q || Math.abs(q.top - a.top) > 2) break; l = Math.min(l, q.left); }
      for (let k = i + 2; k <= Math.min(s.length - 1, i + 4) && !/\s/.test(s[k]); k++) { const q = box(t, k); if (!q || Math.abs(q.top - a.top) > 2) break; r = Math.max(r, q.right); }
      if (l < 0 || r > innerWidth || a.top < 0 || a.bottom > innerHeight) continue;
      spaces.push({ l, r, sl: a.right, sr: b.left, t: Math.min(a.top, b.top), b: Math.max(a.bottom, b.bottom), wide, text: s.slice(Math.max(0, i - 10), i + 10).trim() });
    }
  }
  const every = Math.ceil(spaces.length / SPACES);
  return { tail, spaces: spaces.filter((_, i) => i % every === 0), narrow, steps: !!el.querySelector('.shiki-magic-move-container'),
           plain: getComputedStyle(el).textRendering.toLowerCase() !== 'geometricprecision' };
}
const QA_WORDS = `window.__qaWords = (el) => (${qaWords.toString()})(el, ${TAIL}, ${SPACES});`;

// Waits, at most `ms`, for the faces of the text under `root`. document.fonts.ready alone is
// not enough: on a fresh page it resolves at once (no face asked for yet), and with the 3D
// stage of Lecture 1 the faces then take 13-23 s, so a slide was measured in one face and
// painted in another. document.fonts.load asks for each face and resolves when it is in.
async function qaFonts(root, ms) {
  const faces = new Map();
  for (const e of root.querySelectorAll('*')) {
    const text = [...e.childNodes].filter((c) => c.nodeType === 3).map((c) => c.nodeValue).join('').trim();
    if (!text) continue;
    const cs = getComputedStyle(e), f = `${cs.fontStyle} ${cs.fontWeight} 16px ${cs.fontFamily}`;
    faces.set(f, ((faces.get(f) || '') + text).slice(0, 400));
  }
  const asked = [...faces].map(([f, text]) => document.fonts.load(f, text).catch(() => {}));
  await Promise.race([Promise.all(asked).then(() => document.fonts.ready), new Promise((r) => setTimeout(r, ms))]);
}
const QA_FONTS = `window.__qaFonts = ${qaFonts.toString()};`;

// The word spaces of a slide as they are painted. In the screenshot, for each space: the
// columns without ink between its two letters, less the usual gap between two letters of
// the words around it, as a share of the width the face gives a space (1 when the text is
// painted as it is laid out). Returns the shares and the texts around those under LOST. One
// screen pixel is a quarter of a space at the smallest sizes, so a single share is rough:
// with geometricPrecision the 3070 spaces of Lectures 3 and 6 lie at 0.49 or more (median
// 0.99), without it 18 lie under 0.5 and the lowest at 0.18 (31 Dec 2026). The check fails
// under LOST, and fails any slide whose text is not set with geometricPrecision.
const LOST = 0.3;
async function paintedSpaces(page, spaces) {
  if (!spaces.length) return { shares: [], low: [] };
  const png = (await page.screenshot()).toString('base64');
  return page.evaluate(async ({ png, spaces, LOST }) => {
    const img = new Image();
    img.src = 'data:image/png;base64,' + png;
    await img.decode();
    const c = document.createElement('canvas');
    c.width = img.width; c.height = img.height;
    const ctx = c.getContext('2d', { willReadFrequently: true });
    ctx.drawImage(img, 0, 0);
    const shares = [], low = [];
    for (const sp of spaces) {
      const x0 = Math.max(0, Math.floor(sp.l) - 1), x1 = Math.min(c.width, Math.ceil(sp.r) + 1);
      const y0 = Math.max(0, Math.floor(sp.t)), y1 = Math.min(c.height, Math.ceil(sp.b));
      const w = x1 - x0, h = y1 - y0;
      if (w < 6 || h < 3) continue;
      const d = ctx.getImageData(x0, y0, w, h).data;
      const lum = new Float32Array(w * h);
      const count = new Map();
      for (let i = 0; i < w * h; i++) {
        lum[i] = 0.299 * d[4 * i] + 0.587 * d[4 * i + 1] + 0.114 * d[4 * i + 2];
        const k = Math.round(lum[i] / 8);
        count.set(k, (count.get(k) || 0) + 1);
      }
      const ground = [...count].sort((a, b) => b[1] - a[1])[0][0] * 8;
      const dev = new Float32Array(w);
      let most = 0;
      for (let x = 0; x < w; x++) for (let y = 0; y < h; y++) { const v = Math.abs(lum[y * w + x] - ground); if (v > dev[x]) dev[x] = v; if (v > most) most = v; }
      if (most < 40) continue; // nothing painted here (text that waits for its click)
      const ink = (x) => dev[x] > Math.max(20, 0.35 * most);
      // the runs of columns without ink, between columns with ink
      const runs = [];
      for (let x = 0, from = -1, seen = false; x < w; x++) {
        if (ink(x)) { if (seen && from >= 0) runs.push([from, x - 1]); from = -1; seen = true; }
        else if (from < 0) from = x;
      }
      const mid = (sp.sl + sp.sr) / 2 - x0;
      const at = runs.findIndex((r) => r[0] - 1 <= mid && mid <= r[1] + 1);
      const others = runs.filter((_, i) => i !== at).map((r) => r[1] - r[0] + 1).sort((a, b) => a - b);
      if (!others.length) continue;
      const usual = others[Math.floor((others.length - 1) / 2)];
      const share = ((at < 0 ? 0 : runs[at][1] - runs[at][0] + 1) - usual) / sp.wide;
      shares.push(share);
      if (share < LOST) low.push(sp.text);
    }
    return { shares, low };
  }, { png, spaces, LOST });
}

if (SHOTS) await mkdir(SHOTS, { recursive: true });
const browser = await chromium.launch();

// Video slides never reach networkidle (streaming / remote-release fallback
// fetches), and their downloads starve the per-slide JS chunk loads — one
// video slide can time out an entire worker's shard. Videos contribute
// nothing to overflow measurement, so abort all media requests up front.
async function newQAPage() {
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  await page.addInitScript(QA_WORDS);
  await page.addInitScript(QA_FONTS);
  await page.route('**/*', (route) =>
    route.request().resourceType() === 'media' || /\.(mp4|webm|mov)(\?|$)/i.test(route.request().url())
      ? route.abort()
      : route.continue());
  return page;
}

// Read total slide count once from the "N / M" nav counter.
const probe = await newQAPage();
await probe.goto(`${base}/1`, { waitUntil: 'domcontentloaded' });
await probe.waitForSelector('.slidev-layout', { timeout: 30000 }).catch(() => {});
await probe.waitForTimeout(1000);
const total = await probe.evaluate(() => {
  for (const el of document.querySelectorAll('*')) {
    if (el.children.length) continue;
    const m = (el.textContent || '').trim().match(/^(\d+)\s*\/\s*(\d+)$/);
    if (m) return Number(m[2]);
  }
  const bm = document.body.innerText.match(/\b\d+\s*\/\s*(\d+)\b/);
  return bm ? Number(bm[1]) : null;
});
await probe.close();
if (!total) { console.error('Could not read slide count.'); await browser.close(); server.close(); process.exit(2); }

const slides = ONLY ? ONLY.filter((n) => n >= 1 && n <= total) : Array.from({ length: total }, (_, i) => i + 1);
console.log(`Checking ${slides.length}/${total} slides with ${WORKERS} workers${SHOTS ? `, screenshots → ${SHOTS}` : ''} (tolerance ${TOL}px)...`);

// Split into contiguous shards, one per worker.
const shardSize = Math.ceil(slides.length / WORKERS);
const shards = [];
for (let i = 0; i < slides.length; i += shardSize) shards.push(slides.slice(i, i + shardSize));

const offenders = [];
const skipped = [];
const stepped = new Set(); // slides with a block of code that changes on a click
const counted = new Set(); // slides whose word spaces are in the two counts below
let spacesSeen = 0, spacesHalf = 0;
let measured = 0;
const t0 = Date.now();

async function runShard(shard, { shots = SHOTS, collect = { offenders, skipped } } = {}) {
  const page = await newQAPage();
  await page.goto(`${base}/${shard[0]}`, { waitUntil: 'domcontentloaded' });
  await page.waitForSelector('.slidev-layout', { timeout: 30000 }).catch(() => {});
  await page.addStyleTag({ content: NEUTRALIZE });
  // Decks build with `routerMode: hash` (GitHub Pages has no SPA rewrites); a
  // hash build normalizes its URL to `#/1` on load, which is how we detect it.
  // History-mode fallback kept for legacy builds (e.g. the combined entry).
  const hashNav = await page.evaluate(() => location.hash.startsWith('#/'));
  for (const n of shard) {
    await page.evaluate(({ n, hashNav }) => {
      if (hashNav) location.hash = '#/' + n;
      else { history.pushState({}, '', '/' + n); window.dispatchEvent(new PopStateEvent('popstate')); }
    }, { n, hashNav });
    await page.waitForSelector(`.slidev-page[data-slidev-no="${n}"] .slidev-layout`, { timeout: 8000 }).catch(() => {});
    await page.addStyleTag({ content: NEUTRALIZE }); // re-assert after slide swap
    // Wait for the slide's images (SVG figures, photos) to finish loading and
    // decoding before measuring or capturing — otherwise a fast worker measures
    // a layout with zero-height <img>s and screenshots a blank figure area.
    await page.evaluate(async (n) => {
      const pg = document.querySelector(`.slidev-page[data-slidev-no="${n}"]`) || document;
      const imgs = [...pg.querySelectorAll('img')];
      const settle = imgs.map((img) => (img.complete ? Promise.resolve() : new Promise((r) => { img.onload = img.onerror = r; }))
        .then(() => (img.decode ? img.decode().catch(() => {}) : undefined)));
      await Promise.race([Promise.all(settle), new Promise((r) => setTimeout(r, 4000))]);
      // Python runner blocks mount late: Monaco is a lazy chunk (the editor
      // has no height until it lays out) and the runner's status row is an
      // async component. Measured before both are in, a runner slide reads
      // ~1.5rem shorter than it shows live.
      const ready = () => [...pg.querySelectorAll('.slidev-monaco-container')].every((c) =>
        c.querySelector('.monaco-editor .view-line') && c.querySelector(':scope > .border-t')
        && c.querySelector('.slidev-monaco-container-inner').getBoundingClientRect().height > 20);
      for (let t = 0; t < 80 && !ready(); t++) await new Promise((r) => setTimeout(r, 100));
      // A 3D explainer (slidev-addon-explain3d) loads its scene as a lazy
      // chunk, then draws: wait until none is still loading and each live one
      // has its paths, so the screenshot shows it and the check below is fair.
      const drawn = () => [...pg.querySelectorAll('section.x3d')].every((x) => x.dataset.state === 'fallback'
        || (x.dataset.state === 'live' && x.querySelectorAll('g.x3d-items path').length > 10));
      for (let t = 0; t < 80 && !drawn(); t++) await new Promise((r) => setTimeout(r, 100));
      // A demo (DemoFrame) reads its data after it mounts and is an empty frame
      // until then; check-demos.mjs fails one that never becomes ready.
      const demos = () => [...pg.querySelectorAll('.demo-frame')].every((d) => d.dataset.ready === 'yes');
      for (let t = 0; t < 80 && !demos(); t++) await new Promise((r) => setTimeout(r, 100));
      // A formula is laid out in the fallback serif, which is wider, until KaTeX's font is in.
      const fresh = !window.__qaFontsWaited; window.__qaFontsWaited = true;
      await window.__qaFonts(pg, fresh ? 30000 : 4000);
    }, n).catch(() => {});
    const m = await page.evaluate((n) => {
      const pg = document.querySelector(`.slidev-page[data-slidev-no="${n}"]`);
      const el = pg ? pg.querySelector('.slidev-layout') : document.querySelector('.slidev-layout');
      if (!el) return null;
      const h = el.querySelector('h1, h2');
      // Runner editors: a code line wider than its editor is cut off at the
      // right edge (Monaco scrolls sideways instead of wrapping) — on a
      // projector that is clipped code, as bad as overflow. Report the worst
      // line's excess in slide px.
      let cx = 0;
      for (const ed of el.querySelectorAll('.slidev-monaco-container .monaco-scrollable-element')) {
        const right = ed.getBoundingClientRect().right;
        const scale = ed.getBoundingClientRect().width / ed.offsetWidth || 1;
        for (const s of ed.querySelectorAll('.view-line > span')) {
          cx = Math.max(cx, Math.round((s.getBoundingClientRect().right - right) / scale));
        }
      }
      // 3D explainers that are not drawn live: still loading after 8 s, or
      // fallen back to their still picture (the scene failed to load or draw).
      const x3d = [...el.querySelectorAll('section.x3d')].filter((x) => x.dataset.state !== 'live'
        || x.querySelectorAll('g.x3d-items path').length <= 10 || x.querySelector('canvas, image')).length;
      // FormulaSteps: a step wider than its column runs over the figure or the
      // table beside it but stays inside the frame, so ox is 0. fx is the worst
      // excess, or the width by which a step lies on a neighbour, in slide px.
      let fx = 0;
      const zoom = el.getBoundingClientRect().width / el.offsetWidth || 1;
      const near = [...el.querySelectorAll('img, table, pre, .card, .demo-frame')]
        .filter((x) => x.getClientRects().length && !x.querySelector('.fs') && !x.closest('.fs'));
      for (const f of el.querySelectorAll('.fs')) {
        const par = f.parentElement.getBoundingClientRect();
        if (/;;/.test(f.innerText)) fx = Math.max(fx, 999);
        if (![...document.fonts].some((x) => x.family.includes('KaTeX_Main'))) fx = Math.max(fx, 9999);
        for (const line of f.querySelectorAll('.fs-lhs, .fs-rhs, .fs-tok')) {
          const r = line.getBoundingClientRect();
          if (!r.width) continue;
          let d = Math.max(par.left - r.left, r.right - par.right);
          for (const x of near) {
            const c = x.getBoundingClientRect();
            const w = Math.min(r.right, c.right) - Math.max(r.left, c.left);
            const h = Math.min(r.bottom, c.bottom) - Math.max(r.top, c.top);
            if (w > 0 && h > 4) d = Math.max(d, w);
          }
          fx = Math.max(fx, Math.round(d / zoom));
        }
      }
      // The 2027 decks: three faults that stay inside the slide, so oy and ox are 0.
      // edge: content in the slide's padding (text or a card that runs to the edge
      // of the picture); hang: a column that ends under or beside its grid (a card
      // on the caption below it); cut: a line of code longer than its block.
      let edge = 0, hang = 0, cut = 0;
      if (el.closest('.course-2027') && el.classList.contains('default')) {
        const cs = getComputedStyle(el);
        const lr = el.getBoundingClientRect();
        const right = lr.right - parseFloat(cs.paddingRight) * zoom;
        const bottom = lr.bottom - parseFloat(cs.paddingBottom) * zoom;
        const inFlow = (x) => {
          for (let a = x; a && a !== el; a = a.parentElement) {
            const p = getComputedStyle(a);
            if (p.position === 'absolute' || p.position === 'fixed' || p.visibility === 'hidden' || p.display === 'none') return false;
          }
          return true;
        };
        for (const x of el.querySelectorAll('img, pre, table, .card, .katex-display, .note-text, p, li, h1, h2, h3, .demo-frame')) {
          if (x.closest('.demo-frame, .slidev-monaco-container') && !x.matches('.demo-frame')) continue;
          const r = x.getBoundingClientRect();
          if (!r.width || !r.height || !inFlow(x)) continue;
          edge = Math.max(edge, Math.round(Math.max(r.right - right, r.bottom - bottom) / zoom));
        }
        for (const g of el.querySelectorAll('[class*="grid-"]')) {
          if (g.closest('.demo-frame') || !inFlow(g)) continue;
          const gr = g.getBoundingClientRect();
          for (const c of g.children) {
            const r = c.getBoundingClientRect();
            if (!r.width || !r.height || !inFlow(c)) continue;
            hang = Math.max(hang, Math.round(Math.max(r.right - gr.right, r.bottom - gr.bottom) / zoom));
          }
        }
        for (const pre of el.querySelectorAll('pre')) {
          if (pre.closest('.demo-frame, .slidev-monaco-container') || !inFlow(pre)) continue;
          cut = Math.max(cut, pre.scrollWidth - pre.clientWidth);
        }
      }
      const words = el.closest('.course-2027') ? window.__qaWords(el) : { tail: '', spaces: [], narrow: [], steps: false, plain: false };
      return { oy: el.scrollHeight - el.clientHeight, ox: el.scrollWidth - el.clientWidth, cx, x3d, fx, edge, hang, cut, ...words,
               title: (h ? h.textContent : '').trim().slice(0, 60) };
    }, n);
    if (m) {
      const painted = await paintedSpaces(page, m.spaces).catch(() => ({ shares: [], low: [] }));
      delete m.spaces;
      m.gaps = painted.low;
      if (!counted.has(n)) { counted.add(n); spacesSeen += painted.shares.length; spacesHalf += painted.shares.filter((x) => x < 0.5).length; }
    }
    if (shots) {
      // Force the revealed end-state for the screenshot. Some theme rules
      // (e.g. `.card-glass.slidev-vclick-hidden{opacity:0!important}`) out-
      // specify a stylesheet override, so set inline styles — inline !important
      // beats any stylesheet !important regardless of specificity.
      await page.evaluate(() => {
        // Also reveal mount-gated content wrappers (section/cover fade in on a
        // setTimeout after mount; a fast screenshot would otherwise catch them
        // at opacity 0 → blank slide).
        for (const el of document.querySelectorAll('.slidev-vclick-hidden, .reveal-left, .reveal-up, .reveal-scale, .reveal-blur, .section-body, .cover-content')) {
          el.style.setProperty('opacity', '1', 'important');
          el.style.setProperty('visibility', 'visible', 'important');
          el.style.setProperty('transform', 'none', 'important');
          el.style.setProperty('filter', 'none', 'important');
        }
      });
      await page.screenshot({ path: join(shots, `slide-${String(n).padStart(3, '0')}.png`) });
    }
    // Note: for .anim-card slides (L06 / video deck) the neutralized state
    // shows a large heading AND fully-expanded examples at once — taller than
    // ever renders live — so those may be *over*-reported. That can only inflate
    // the offender list, never hide real overflow.
    if (!m) { collect.skipped.push(n); continue; } // slide never settled — do NOT count as "fits"
    measured++;
    if (m.steps) stepped.add(n);
    if (m.oy > TOL || m.ox > TOL || m.cx > 0 || m.x3d > 0 || m.fx > TOL || m.edge > TOL || m.hang > TOL || m.cut > TOL || m.tail || m.gaps.length || m.narrow.length || m.plain) {
      collect.offenders.push({ n, ...m });
      const code = m.cx > 0 ? `, runner code ${m.cx}px wider than its editor` : '';
      const steps = m.fx === 9999 ? ', a formula without the KaTeX font' : m.fx === 999 ? ', a formula step with a stray ;;' : m.fx > TOL ? `, a formula step ${m.fx}px outside its column` : '';
      const x3d = m.x3d > 0 ? `, ${m.x3d} 3D explainer(s) not drawn live` : '';
      const inside = (m.edge > TOL ? `, content ${m.edge}px into the slide's padding` : '')
        + (m.hang > TOL ? `, a column ${m.hang}px out of its grid` : '')
        + (m.cut > TOL ? `, a line of code ${m.cut}px longer than its block` : '')
        + (m.tail ? `, a line of code wrapped with only "${m.tail}" on its last line` : '')
        + (m.gaps.length ? `, ${m.gaps.length} word space(s) all but closed ("${m.gaps.slice(0, 3).join('", "')}")` : '')
        + (m.narrow.length ? `, a narrow space between two letters ("${m.narrow[0]}")` : '')
        + (m.plain ? ', text not set with text-rendering: geometricPrecision (word spaces close in the screenshots)' : '');
      console.log(`  ✗ slide ${n}: overflow y=${m.oy}px x=${m.ox}px${code}${x3d}${steps}${inside}  — "${m.title}"`);
    }
  }
  await page.close();
}

await Promise.all(shards.map((s) => runShard(s)));

// Re-verify pass: a slide can one-off over-measure by a few px (or fail to
// settle) under parallel-worker load — the known near-tolerance flake. Before
// failing the gate, re-measure every offender and every unrendered slide once,
// sequentially, on a fresh page. Keep only reproducible offenders; a slide
// that renders and fits on retry was a flake, not a regression.
const suspects = [...new Set([...offenders.map((o) => o.n), ...skipped])].sort((a, b) => a - b);
if (suspects.length && suspects.length <= 30) {
  console.log(`\nRe-verifying ${suspects.length} suspect slide(s) on a fresh page …`);
  const retry = { offenders: [], skipped: [] };
  await runShard(suspects, { shots: null, collect: retry });
  const stillOver = new Set(retry.offenders.map((o) => o.n));
  const flaked = offenders.filter((o) => !stillOver.has(o.n) && !retry.skipped.includes(o.n));
  if (flaked.length) console.log(`  ↺ flake(s) cleared on retry: ${flaked.map((o) => o.n).join(', ')}`);
  offenders.length = 0;
  offenders.push(...retry.offenders);
  // Any suspect that didn't settle on retry stays unverified (this includes a
  // main-pass offender that failed to render the second time — never let one
  // drop off both lists and pass silently).
  skipped.length = 0;
  skipped.push(...retry.skipped);
}

// The steps of a block of code (magic-move), as the lecturer sees them: transitions on, one
// press at a time. The theme fits the code again when a step's transition has ended; a step
// whose longest line is still wider than its block is cut at the right edge on the projector
// (Lecture 3, 31 Dec 2026). The first state was measured above.
const SETTLE = 2600; // ms after a press: the move takes 1.4 s, the fit follows 0.45 s after its end
async function runSteps(n) {
  const page = await newQAPage();
  const found = [];
  try {
    await page.goto(`${base}/#/${n}`, { waitUntil: 'domcontentloaded' });
    await page.waitForSelector(`.slidev-page[data-slidev-no="${n}"] .slidev-layout`, { timeout: 30000 });
    await page.evaluate((n) => window.__qaFonts(document.querySelector(`.slidev-page[data-slidev-no="${n}"]`), 30000), n); // a fresh page each time
    await page.waitForTimeout(1500);
    for (let k = 1; k <= 40; k++) {
      await page.keyboard.press('ArrowRight');
      await page.waitForTimeout(300);
      if (await page.evaluate((n) => !new RegExp(`^#/${n}(\\?|$)`).test(location.hash), n)) break;
      await page.waitForTimeout(SETTLE - 300);
      const m = await page.evaluate((n) => {
        const el = document.querySelector(`.slidev-page[data-slidev-no="${n}"] .slidev-layout`);
        if (!el) return null;
        let cut = 0;
        for (const pre of el.querySelectorAll('pre')) {
          if (pre.closest('.demo-frame, .slidev-monaco-container') || !pre.clientWidth) continue;
          cut = Math.max(cut, pre.scrollWidth - pre.clientWidth);
        }
        return { cut, tail: window.__qaWords(el).tail };
      }, n);
      if (m && (m.cut > TOL || m.tail)) found.push({ k, ...m });
    }
  } catch (e) { found.push({ k: 0, cut: 0, tail: '', error: String(e).split('\n')[0] }); }
  await page.close();
  return found;
}
if (stepped.size) {
  const list = [...stepped].sort((a, b) => a - b);
  console.log(`\nStepping through ${list.length} slide(s) with code that changes on a click …`);
  const queue = [...list];
  await Promise.all(Array.from({ length: Math.min(3, queue.length) }, async () => {
    for (let n = queue.shift(); n !== undefined; n = queue.shift()) {
      const found = await runSteps(n);
      if (!found.length) continue;
      const f = found[0];
      const what = f.error ? `could not be stepped (${f.error})`
        : f.cut > TOL ? `at click ${f.k} a line of code ${f.cut}px longer than its block`
          : `at click ${f.k} a line of code wrapped with only "${f.tail}" on its last line`;
      console.log(`  ✗ slide ${n}: ${what}`);
      if (!offenders.some((o) => o.n === n)) offenders.push({ n });
    }
  }));
}

await browser.close();
server.close();

offenders.sort((a, b) => a.n - b.n);
skipped.sort((a, b) => a - b);
const secs = ((Date.now() - t0) / 1000).toFixed(1);
console.log(`\nMeasured ${measured}/${slides.length} slides in ${secs}s.`);
if (spacesSeen) console.log(`Word spaces as painted: ${spacesSeen} measured, ${spacesHalf} under half a space (fails under ${LOST}).`);
if (skipped.length) {
  // A slide that never rendered was NOT verified — never report it as "fits".
  console.log(`⚠️  ${skipped.length} slide(s) failed to render and were NOT checked: ${skipped.join(', ')}`);
}
if (offenders.length) {
  console.log(`❌ ${offenders.length} slide(s) overflow the frame (tolerance ${TOL}px), clip or wrap code badly, run words together or do not draw a 3D explainer.`);
  console.log('   Offending slides: ' + offenders.map((o) => o.n).join(', '));
}
if (offenders.length === 0 && skipped.length === 0) {
  console.log(`✅ No overflow: all ${slides.length} slides fit the frame.`);
  process.exit(0);
}
process.exit(1);
