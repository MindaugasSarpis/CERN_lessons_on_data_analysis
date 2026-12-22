#!/usr/bin/env node
/**
 * check-ff2026.mjs — the QA gate of the student projects pages (<site>/ff2026/,
 * built by scripts/build-ff2026.py). Opens every page in headless Chromium at
 * a desktop and a phone width and fails on:
 *   - a page wider than its viewport (horizontal overflow);
 *   - an image that does not load, or a link into /ff2026/ that does not resolve
 *     (lab/ links are checked when lab/ was built);
 *   - a published figure of a project marked `figure: null` in projects.yml.
 * (That only main is published is the build's check: the pinned commit must be on main.)
 * Web projects (web/<Folder>/) are opened too: their page must load. With lab/ built,
 * a notebook page opened with the Pyodide CDN blocked must show its "Python could not
 * be loaded" message.
 *
 *   node scripts/check-ff2026.mjs <built ff2026 dir> [--shots <dir>] [--apps]
 *     --apps  also wait for each Streamlit (stlite) app to load and fail on its
 *             exceptions (needs the CDNs and PyPI; a local check, not CI)
 * Exit 1 on any failure.
 */
import { chromium } from 'playwright-chromium';
import { createServer } from 'node:http';
import { readFile, stat, readdir, mkdir } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { join, extname, resolve } from 'node:path';

const argv = process.argv.slice(2);
const SITE = resolve(argv.find((a) => !a.startsWith('--')) || '.ff2026-dist/ff2026');
const APPS = argv.includes('--apps');
const SHOTS = argv.includes('--shots') ? resolve(argv[argv.indexOf('--shots') + 1]) : null;
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.wasm': 'application/wasm', '.ipynb': 'application/json' };

const fail = [];
const server = createServer(async (req, res) => {
  const p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  if (!p.startsWith('/ff2026/')) { res.writeHead(404); return res.end(); }
  let f = join(SITE, p.slice(8));
  try { if ((await stat(f)).isDirectory()) f = join(f, 'index.html');
    const body = await readFile(f);   // read first: a missing file must give a 404, not a second writeHead
    res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' }); res.end(body); }
  catch { res.writeHead(404); res.end(); }
});
await new Promise((r) => server.listen(0, r));
const ORIGIN = `http://localhost:${server.address().port}`;

// pages: index + one folder per project + web projects' entries
const pages = ['/ff2026/'];
for (const d of await readdir(SITE, { withFileTypes: true })) {
  if (d.isDirectory() && existsSync(join(SITE, d.name, 'index.html')) && !['lab', 'web', 'img', 'fonts'].includes(d.name)) pages.push(`/ff2026/${d.name}/`);
}
// each web project's folder, and every other page at its top level (a project with several pages)
const webs = [];
for (const w of existsSync(join(SITE, 'web')) ? await readdir(join(SITE, 'web')) : []) {
  webs.push(`/ff2026/web/${w}/`);
  for (const f of await readdir(join(SITE, 'web', w))) if (f.endsWith('.html') && f !== 'index.html') webs.push(`/ff2026/web/${w}/${f}`);
}
const hasLab = existsSync(join(SITE, 'lab', 'index.html'));

// projects.yml: figure: null must publish no figure (a line-based read; the build validated the file)
const yml = await readFile(new URL('../ff2026/projects.yml', import.meta.url), 'utf8');
let cur = null;
for (const line of yml.split('\n')) {
  const m = line.match(/^ {2}- folder: (\S+)/); if (m) cur = m[1];
  if (cur && /^ {4}figure: null\s*$/.test(line) && existsSync(join(SITE, 'img', `${cur}.jpg`))) fail.push(`${cur}: figure: null, but img/${cur}.jpg is published`);
}

const browser = await chromium.launch();
for (const [w, h, tag] of [[1280, 900, 'desktop'], [390, 844, 'phone']]) {
  const ctx = await browser.newContext({ viewport: { width: w, height: h } });
  for (const url of pages) {
    const page = await ctx.newPage();
    const bad = [];
    page.on('response', (r) => { if (r.status() >= 400 && r.url().startsWith(ORIGIN)) bad.push(`${r.status()} ${r.url().slice(ORIGIN.length)}`); });
    await page.goto(ORIGIN + url, { waitUntil: 'networkidle' });
    // lazy images below the fold: load them all, then judge
    await page.evaluate(() => Promise.all([...document.images].map((i) => { i.loading = 'eager';
      return i.complete ? null : new Promise((r) => { i.onload = i.onerror = r; setTimeout(r, 10000); }); })));
    const info = await page.evaluate(() => ({
      over: document.documentElement.scrollWidth - window.innerWidth,
      broken: [...document.images].filter((i) => !i.complete || i.naturalWidth === 0).map((i) => i.getAttribute('src')),
      links: [...document.querySelectorAll('a[href]')].map((a) => a.href),
    }));
    if (info.over > 1) fail.push(`${url} (${tag}): ${info.over}px wider than the viewport`);
    for (const b of info.broken) fail.push(`${url} (${tag}): image ${b} does not load`);
    for (const b of bad) fail.push(`${url} (${tag}): ${b}`);
    if (tag === 'desktop') {
      for (const href of info.links) {
        if (!href.startsWith(`${ORIGIN}/ff2026/`)) continue;
        const u = new URL(href);
        let rel = decodeURIComponent(u.pathname.slice(8));
        if (rel.startsWith('lab/')) {
          if (!hasLab) continue;
          const nb = u.searchParams.get('path');
          if (nb && !existsSync(join(SITE, 'lab', 'files', nb))) fail.push(`${url}: notebook ${nb} not in lab/files`);
        }
        const f = join(SITE, rel);
        if (!existsSync(f) && !existsSync(join(f, 'index.html'))) fail.push(`${url}: link ${u.pathname} does not resolve`);
      }
    }
    if (SHOTS) {
      await mkdir(SHOTS, { recursive: true });
      const name = (url.replace(/^\/ff2026\/?/, '').replace(/\/$/, '') || 'index').replace(/\//g, '_');
      await page.screenshot({ path: join(SHOTS, `${name}-${tag}.png`), fullPage: tag === 'desktop' });
    }
    await page.close();
  }
  await ctx.close();
}
for (const url of webs) {
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  const errs = [];
  page.on('pageerror', (e) => errs.push(String(e).slice(0, 160)));
  const r = await page.goto(ORIGIN + url, { waitUntil: 'load' }).catch((e) => ({ status: () => String(e) }));
  if (r.status() !== 200) fail.push(`${url}: ${r.status()}`);
  await page.waitForTimeout(1500);
  // --apps (local, needs the CDNs): a Streamlit app in stlite must finish loading with no exception
  if (APPS && await page.$('#root')) {
    const t0 = Date.now();
    const ok = await page.waitForFunction(() => document.querySelector('[data-testid="stAppViewContainer"], [data-testid="stApp"]')
      && !document.querySelector('[data-testid="stStatusWidget"], .stSpinner')
      // stlite's loading skeleton gone, Streamlit's menu drawn (a page text-length test failed apps whose
      // start page is short, e.g. a title and an upload box)
      && !document.querySelector('[data-testid="stAppSkeleton"]') && document.querySelector('[data-testid="stMainMenu"]'), null, { timeout: 180000, polling: 1000 })
      .then(() => true).catch(() => false);
    await page.waitForTimeout(3000);
    const exc = await page.$$eval('[data-testid="stException"]', (els) => els.map((e) => e.innerText.split('\n')[0]));
    if (!ok) fail.push(`${url}: the Streamlit app did not finish loading in 180 s`);
    for (const e of exc) fail.push(`${url}: Streamlit exception ${e}`);
    console.log(`  ${url}: app ${ok ? `ready in ${((Date.now() - t0) / 1000).toFixed(1)} s` : 'not ready'}`);
  }
  for (const e of errs) fail.push(`${url}: script error ${e}`);
  if (SHOTS) await page.screenshot({ path: join(SHOTS, `web-${url.split('/').slice(3).filter(Boolean).join('_').replace(/\.html$/, '')}.png`) });
  await page.close();
}
// lab/: with the Pyodide CDN blocked, a notebook page must say that Python could not be loaded
if (hasLab) {
  const nb = (await readdir(join(SITE, 'lab', 'files'))).find((f) => f.endsWith('.ipynb'));
  const ctx = await browser.newContext();
  await ctx.route(/cdn\.jsdelivr\.net\/pyodide\//, (r) => r.abort());
  const page = await ctx.newPage();
  await page.goto(`${ORIGIN}/ff2026/lab/notebooks/index.html?path=${nb}`);
  const shown = await page.waitForSelector('#ff2026-no-python', { timeout: 30000 }).then(() => true).catch(() => false);
  if (!shown) fail.push('lab/: no message when the Pyodide CDN is blocked');
  if (SHOTS) await page.screenshot({ path: join(SHOTS, 'lab-no-python.png') });
  await ctx.close();
}
await browser.close();
server.close();
console.log(`ff2026: ${pages.length} pages × 2 widths, ${webs.length} web projects${hasLab ? ', lab/ links' : ''}`);
if (fail.length) { console.error(fail.map((f) => `✗ ${f}`).join('\n')); process.exit(1); }
console.log('✓ ff2026 pages pass');
