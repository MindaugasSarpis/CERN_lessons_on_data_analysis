#!/usr/bin/env node
/**
 * run-ff2026-notebooks.mjs — open each "Run it" notebook of the FF2026
 * projects page in headless Chromium, run every cell in JupyterLite (Pyodide),
 * and report: cold-load time (page open → kernel ready), run time, errors,
 * figures produced. Needs the Pyodide CDN and the data hosts the notebooks
 * fetch from, so it is a local check (like `pnpm qa:runners`), not a CI gate.
 *
 *   node scripts/run-ff2026-notebooks.mjs [--site <dir>] [--only A,B] [--json out.json]
 *     --site  a built ff2026 folder (default .ff2026-dist/ff2026, made by
 *             `python scripts/build-ff2026.py --out .ff2026-dist/ff2026`)
 *     --only  folder names (Name_Lastname) to run; default every notebook
 *
 * Each notebook runs in a fresh browser context (an empty cache, so the load
 * time is a cold one). Exit 1 if any notebook errors or shows no figure.
 */
import { chromium } from 'playwright-chromium';
import { createServer } from 'node:http';
import { readFile, readdir, stat, writeFile } from 'node:fs/promises';
import { join, extname, resolve } from 'node:path';

const argv = process.argv.slice(2);
const opt = (n, d) => { const i = argv.indexOf(n); return i > -1 ? argv[i + 1] : d; };
const SITE = resolve(opt('--site', '.ff2026-dist/ff2026'));
const ONLY = opt('--only', '') ? new Set(opt('--only').split(',')) : null;
const JSON_OUT = opt('--json', '');
const TIMEOUT = Number(opt('--timeout', '300')) * 1000;

const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json',
  '.wasm': 'application/wasm', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.whl': 'application/zip', '.ipynb': 'application/json',
  '.csv': 'text/csv', '.woff2': 'font/woff2', '.woff': 'font/woff' };
// serve SITE under /ff2026/ (the address it has on the course site)
const server = createServer(async (req, res) => {
  let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  if (!p.startsWith('/ff2026/')) { res.writeHead(404); return res.end(); }
  let f = join(SITE, p.slice('/ff2026/'.length));
  try { if ((await stat(f)).isDirectory()) f = join(f, 'index.html'); const b = await readFile(f);
    res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' }); res.end(b); }
  catch { res.writeHead(404); res.end(); }
});
await new Promise((r) => server.listen(0, r));
const ORIGIN = `http://localhost:${server.address().port}`;

const files = (await readdir(join(SITE, 'lab', 'files'))).filter((f) => f.endsWith('.ipynb'))
  .filter((f) => !ONLY || ONLY.has(f.replace(/\.ipynb$/, '')));
const browser = await chromium.launch();
const results = [];
for (const nb of files) {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 } });
  const page = await ctx.newPage();
  const t0 = Date.now();
  const r = { notebook: nb, ok: false };
  try {
    await page.goto(`${ORIGIN}/ff2026/lab/notebooks/index.html?path=${encodeURIComponent(nb)}`);
    await page.waitForFunction(() => {
      const w = window.jupyterapp?.shell?.currentWidget;
      return w?.sessionContext?.session?.kernel?.status === 'idle';
    }, null, { timeout: TIMEOUT, polling: 250 });
    r.loadSeconds = +((Date.now() - t0) / 1000).toFixed(1);
    const t1 = Date.now();
    await page.evaluate(() => window.jupyterapp.commands.execute('notebook:run-all-cells'));
    await page.waitForFunction(() => {
      const w = window.jupyterapp.shell.currentWidget;
      const cells = w.content.widgets.filter((c) => c.model.type === 'code');
      const errored = cells.some((c) => c.model.outputs.toJSON().some((o) => o.output_type === 'error'));
      const done = cells.every((c) => c.model.executionCount != null) && w.sessionContext.session.kernel.status === 'idle';
      return errored || done;
    }, null, { timeout: TIMEOUT, polling: 500 });
    r.runSeconds = +((Date.now() - t1) / 1000).toFixed(1);
    Object.assign(r, await page.evaluate(() => {
      const w = window.jupyterapp.shell.currentWidget;
      const outs = w.content.widgets.filter((c) => c.model.type === 'code').flatMap((c) => c.model.outputs.toJSON());
      const err = outs.find((o) => o.output_type === 'error');
      const figures = outs.filter((o) => o.data && Object.keys(o.data).some((k) => /^image\/|plotly|html/.test(k) && (k !== 'text/html' || /<svg|<img|plotly/i.test(String(o.data[k]))))).length;
      return { error: err ? `${err.ename}: ${err.evalue}` : null, figures };
    }));
    // figures drawn inside widgets (Plotly, ipywidgets Output) are not cell
    // outputs: count what the page shows, waiting for Plotly to draw
    const SEL = '.jp-RenderedImage img, .jp-RenderedSVG svg, .js-plotly-plot';
    if (!r.error) {
      await page.waitForFunction((sel) => [...document.querySelectorAll(sel)].some((e) => e.getBoundingClientRect().height > 20), SEL, { timeout: 60000, polling: 500 }).catch(() => {});
      await page.waitForTimeout(1500);
      r.shown = await page.evaluate((sel) => [...document.querySelectorAll(sel)].filter((e) => e.getBoundingClientRect().height > 20).length, SEL);
      r.stderr = await page.evaluate(() => [...document.querySelectorAll('[data-mime-type="application/vnd.jupyter.stderr"]')]
        .map((e) => e.textContent).filter((t) => /Error|Traceback/.test(t)).map((t) => t.trim().split('\n').slice(-1)[0]).slice(0, 3));
      r.figures = Math.max(r.figures, r.shown);
      // the screenshot shows the first visible figure
      const fig = await page.evaluateHandle((sel) => [...document.querySelectorAll(sel)].find((e) => e.getBoundingClientRect().height > 20) || null, SEL);
      if (fig.asElement()) await fig.asElement().scrollIntoViewIfNeeded().catch(() => {});
      await page.waitForTimeout(800);
    }
    r.ok = !r.error && r.figures > 0;
  } catch (e) { r.error = String(e.message || e).split('\n')[0]; }
  const shot = join(SITE, '..', `run-${nb.replace(/\.ipynb$/, '')}.png`);
  await page.screenshot({ path: shot, fullPage: false }).catch(() => {});
  results.push(r);
  console.log(`${r.ok ? '✓' : '✗'} ${nb.padEnd(32)} load ${String(r.loadSeconds ?? '–').padStart(5)} s  run ${String(r.runSeconds ?? '–').padStart(5)} s  figures ${r.figures ?? 0}${r.error ? `  ${r.error}` : ''}${r.stderr?.length ? `  stderr: ${r.stderr.join(' | ')}` : ''}`);
  await ctx.close();
}
await browser.close();
server.close();
if (JSON_OUT) await writeFile(JSON_OUT, JSON.stringify(results, null, 1));
process.exit(results.every((r) => r.ok) ? 0 : 1);
