#!/usr/bin/env node
/**
 * gen-landing.mjs — emit the course-home landing page (<out>/index.html +
 * <out>/404.html) from decks.json. References the landing enhancement bundle
 * at `./assets/landing.css` + `./assets/landing.js` (built by
 * build-landing.mjs / build:landing:assets) — it does not build that bundle
 * itself. Decks are grouped by block; each links to its own deck at
 * `<prefix>/<slug>/`. Decks with `draft: true`
 * render in place as a greyed, unlinked "coming soon" row (staged release
 * during the semester: flip the flag on delivery day and redeploy).
 *
 * `opts.all` (build-all.mjs --all <dir>): the same page with every deck
 * linked, drafts included: a released deck links to its course address
 * `<prefix>/<slug>/`, a draft to its copy `<prefix>/<dir>/<slug>/`; written to
 * <out>/<dir>/index.html with the landing assets of <out>/assets (no 404.html).
 * Lecturer, 8 Dec 2026: "Want a separate url (page) with all of the slides
 * released. This should always be updated in sync with the live course one."
 * "I mean all 16 weeks": decks marked `allOnly: true` in decks.json (the
 * lectures not taught in 2026) are listed here and left off the course page.
 * Every deck there is listed alike, with no draft tag (lecturer, 14 Dec 2026:
 * all lectures available), and the tab title starts "All lectures · ".
 *
 * Exported as genLanding() for build-landing.mjs; also runnable standalone
 * (assumes ./assets/* already exist next to the output):
 *   node scripts/gen-landing.mjs [--out dist] [--base <prefix>]
 */
import { readFile, writeFile, mkdir } from 'node:fs/promises';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { REVIEW_DIR } from './gen-review.mjs';

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

export async function genLanding(manifest, outDir, prefix = '', opts = {}) {
  const base = prefix.replace(/\/$/, '');
  const all = opts.all || '';          // '' = the course page; else the folder of the all-decks page
  const href = (d) => (all && d.draft ? `${base}/${all}/${d.slug}/` : `${base}/${d.slug}/`);
  const assets = all ? '../assets' : './assets';
  const fullManifest = manifest;
  // `allOnly` decks (decks.json) appear on the all-decks page only, never on the course page
  manifest = { ...manifest, decks: all ? manifest.decks : manifest.decks.filter((d) => !d.allOnly) };
  const byBlock = new Map(Object.keys(manifest.blocks).map((k) => [k, []]));
  for (const d of manifest.decks) (byBlock.get(d.block) || byBlock.set(d.block, []).get(d.block)).push(d);

  // Hero title lines: art-directed via manifest.titleLines when present,
  // else split the course title into ~equal lines.
  let lines = manifest.titleLines;
  if (!Array.isArray(lines) || !lines.length) {
    const words = manifest.course.split(' ');
    const per = Math.ceil(words.length / 3);
    lines = [];
    for (let i = 0; i < words.length; i += per) lines.push(words.slice(i, i + per).join(' '));
  }

  const titleHtml = lines.map((l, i) =>
    `<span class="line-wrap"><span class="line" style="--i:${i}">${esc(l)}</span></span>`).join('\n        ');

  let rowIdx = 0;
  const row = (d) => d.draft && !all ? `
          <li class="reveal" style="--i:${rowIdx++ % 8}">
            <span class="row soon" data-slug="${esc(d.slug)}">
              <span class="num">${esc(d.slug.split('-')[0])}</span>
              <span class="rt">${esc(d.title)}</span>
              <span class="tag">coming soon</span>
            </span>
          </li>` : `
          <li class="reveal" style="--i:${rowIdx++ % 8}">
            <a class="row" href="${href(d)}">
              <span class="num">${esc(d.slug.split('-')[0])}</span>
              <span class="rt">${esc(d.title)}</span>
              <span class="arrow" aria-hidden="true">&#8594;</span>
            </a>
          </li>`;

  const blockSections = [...byBlock.entries()]
    .filter(([, decks]) => decks.length)
    .map(([key, decks]) => {
      rowIdx = 0;
      return `
      <section class="block">
        <h2 class="block-head reveal" style="--i:0">
          <span class="block-key">Block ${esc(key)}</span>
          <span class="block-name">${esc(manifest.blocks[key])}</span>
          ${key === 'E' ? '<span class="tag">drop if short on time</span>' : ''}
        </h2>
        <ol class="rows">${decks.map(row).join('')}
        </ol>
      </section>`;
    }).join('');


  // Social/SEO metadata — emitted only when the canonical site URL is known.
  const descr = opts.edition ? `Lecture slides, autumn ${opts.edition}: ${manifest.decks.length} lectures.` : 'Lecture slides: nine lectures in three blocks.';
  // an edition's page stands in its own folder: <site>/<edition>/
  const siteUrl = manifest.site && manifest.site.url ? manifest.site.url.replace(/\/$/, '') + (opts.edition ? `/${opts.edition}` : '') : '';
  const metaTags = siteUrl ? `
<meta name="description" content="${esc(descr)}">
<meta property="og:title" content="${esc(manifest.course)}">
<meta property="og:description" content="${esc(descr)}">
<meta property="og:type" content="website">
<meta property="og:url" content="${esc(siteUrl)}/">
<meta property="og:image" content="${esc(siteUrl)}/assets/og.png">
<meta name="twitter:card" content="summary_large_image">` : '';

  const html = `<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${all ? 'All lectures · ' : opts.edition ? `Autumn ${esc(opts.edition)} · ` : ''}${esc(manifest.course)}</title>${metaTags}
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Ccircle cx='8' cy='8' r='5' fill='%237dd3fc'/%3E%3C/svg%3E">
<style>
  /* Critical: correct first paint before landing.css arrives. */
  :root { color-scheme: dark; }
  html { background: #050507; color: #f2f5f9; }
  body { margin: 0; font-family: 'Space Grotesk', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif; }
</style>
<link rel="stylesheet" href="${assets}/landing.css">${all ? '\n<meta name="robots" content="noindex">' : ''}
</head><body>
  <canvas id="field" aria-hidden="true"></canvas>
  <div class="grain" aria-hidden="true"></div>
  <main class="wrap">
    <header class="hero">
      <div class="corner corner-tr" aria-hidden="true">${all ? 'All lectures' : opts.edition ? `Autumn ${esc(opts.edition)}` : 'Autumn 2026'}</div>
      <div class="corner corner-br" aria-hidden="true">${manifest.decks.length} lectures</div>
      <p class="kicker">${esc(manifest.presenter)}</p>
      <h1 class="title">
        ${titleHtml}
      </h1>
      <p class="sub">${manifest.decks.length} lectures in ${[...byBlock.values()].filter((d) => d.length).length} blocks.</p>${opts.edition ? `
      <p class="sub">The autumn ${esc(opts.edition)} edition: every lecture is open now and is still being improved.</p>` : ''}${opts.edition && opts.previous ? `
      <p class="sub">The autumn ${Number(opts.edition) - 1} edition, its lectures and workbook: <a href="${esc(opts.previous)}">${esc(opts.previous.replace(/^.*?([^/]+\/)$/, '/$1'))}</a>.</p>` : ''}
      <div class="scroll-hint" aria-hidden="true"><span class="shline"></span><span class="shlabel">Scroll</span></div>
    </header>
    ${blockSections}
    <footer class="foot">
      <p>Lecture notes are in the <a href="${base}/workbook/">workbook &#8594;</a>.</p>
    </footer>
  </main>
  <script type="module" src="${assets}/landing.js"></script>
</body></html>`;

  const dir = all ? join(outDir, all) : outDir;
  await mkdir(dir, { recursive: true });
  await writeFile(join(dir, 'index.html'), html, 'utf8');
  // one edition on its own (opts.edition, the preview) has no old addresses to send on
  if (!all && !opts.edition) await writeFile(join(outDir, '404.html'), gen404(fullManifest, base, opts.allDir || 'all'), 'utf8');
  return join(dir, 'index.html');
}

// Old deck addresses (every slug decks.json has carried, from its git
// history and the parked decks' README) → the deck that holds that content
// now. `true` keeps the slide number: the same deck under a new name. A
// parked deck goes to the closest current deck. Root-level addresses of
// `allOnly` decks (`/<slug>/`) are added below and go to `all/<slug>/`.
const REDIRECTS = {
  '02-cern': ['01-orientation'],
  '03-command-line-and-files': ['04-command-line-and-files'],
  '04-how-computers-work': ['03-how-computers-work'],
  '05-markdown-and-vscode': ['02-intro-to-data'],
  '05-version-control': ['06-version-control'],
  '06-python-foundations': ['05-python-foundations'],
  '07-python': ['05-python-foundations'],
  '07-python-foundations': ['05-python-foundations'],
  '07-python-for-data-and-numpy': ['05-python-foundations'],
  '08-python-for-data': ['05-python-foundations'],
  '08-python-for-data-and-numpy': ['05-python-foundations'],
  '08-data-visualisation': ['07-data-visualisation'],
  '09-data-visualisation': ['07-data-visualisation'],
  '10-data-visualisation': ['07-data-visualisation'],
  '09-probability-and-statistics': ['08-data-quality-and-uncertainty'],
  '10-probability-and-statistics': ['08-data-quality-and-uncertainty'],
  '11-probability-and-statistics': ['08-data-quality-and-uncertainty'],
  '12-pandas-and-data-cleaning': ['08-data-quality-and-uncertainty'],
  '13-numpy-and-pandas': ['08-data-quality-and-uncertainty'],
  '09-parameter-estimation-and-fitting': ['09-hardware-fitting-reproducibility', true],
  '10-data-fitting': ['09-hardware-fitting-reproducibility'],
  '12-data-fitting': ['09-hardware-fitting-reproducibility'],
  '11-the-perceptron': ['10-classification-and-the-perceptron'],
  '08-concepts-of-data-analysis': ['14-concepts-of-data-analysis'],
  '09-concepts-of-data-analysis': ['14-concepts-of-data-analysis'],
  '14-reproducible-workflows': ['13-reproducible-workflows'],
};

// Root-level 404.html — the only 404 page GitHub Pages honors (per-deck copies
// in subdirectories are ignored). Decks use hash routing, but links shared
// before the switch look like `<base>/<slug>/5`; rewrite those to
// `<base>/<slug>/#/5` so they keep working. Old slugs and root-level allOnly
// slugs are sent on (REDIRECTS). Anything else (including a not-yet-released
// draft deck) gets a link home.
function gen404(manifest, base, allDir) {
  const slugs = manifest.decks.filter((d) => !d.draft).map((d) => d.slug);
  const where = new Map(manifest.decks.map((d) => [d.slug, d.allOnly ? `${allDir}/${d.slug}` : d.draft ? null : d.slug]));
  const map = {};
  for (const [from, [to, keep]] of Object.entries(REDIRECTS)) {
    if (!where.has(to)) throw new Error(`gen-landing: redirect ${from} → ${to}, but ${to} is not in decks.json`);
    if (where.get(to)) map[from] = [where.get(to), !!keep];
  }
  for (const d of manifest.decks) if (d.allOnly) map[d.slug] = [`${allDir}/${d.slug}`, true];
  return `<!doctype html>
<html lang="en"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found — ${esc(manifest.course)}</title>
<script>
(function () {
  var base = ${JSON.stringify(base)};
  var slugs = ${JSON.stringify(slugs)};
  var map = ${JSON.stringify(map)};
  var path = location.pathname;
  if (base && path.indexOf(base) === 0) path = path.slice(base.length);
  var m = path.match(/^\\/([^/]+)\\/?(.*)$/);
  // the report page once kept its own copies of the drafts: ataskaita/<slug>/
  if (m && m[1] === ${JSON.stringify(REVIEW_DIR)} && m[2]) m = ('/' + m[2]).match(/^\\/([^/]+)\\/?(.*)$/);
  if (m && slugs.indexOf(m[1]) !== -1) {
    if (!m[2]) return;                 // the deck itself is missing: no loop, show the link home
    var rest = '#/' + m[2];
    location.replace(base + '/' + m[1] + '/' + location.search + rest);
  } else if (m && map.hasOwnProperty(m[1])) {
    var to = map[m[1]];
    var keep = to[1] ? (m[2] ? '#/' + m[2].replace(/\\/$/, '') : location.hash) : '';
    location.replace(base + '/' + to[0] + '/' + location.search + keep);
  }
})();
</script>
<style>
  :root { color-scheme: dark; }
  body { margin: 0; min-height: 100vh; display: grid; place-items: center;
         font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
         background: #050507; color: #f2f5f9; }
  a { color: #7dd3fc; }
</style>
</head><body>
  <p>Page not found — <a href="${esc(base)}/">go to the course home</a>.</p>
</body></html>`;
}

// Standalone runner
if (import.meta.url === `file://${process.argv[1]}`) {
  const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
  const argv = process.argv.slice(2);
  const opt = (n, d) => { const i = argv.indexOf(n); return i > -1 ? argv[i + 1] : d; };
  const manifest = JSON.parse(await readFile(join(ROOT, 'lectures', 'content', 'decks.json'), 'utf8'));
  const out = resolve(ROOT, opt('--out', 'dist'));
  const p = await genLanding(manifest, out, opt('--base', ''));
  console.log(`Landing → ${p}`);
}
