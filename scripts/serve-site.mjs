#!/usr/bin/env node
/**
 * serve-site.mjs — serve a built site under its real prefix, as GitHub Pages does:
 * <dir>/x is http://localhost:<port><base>/x, a folder answers with its index.html,
 * a missing file with <dir>/404.html and status 404. For the browser checks of
 * build-site.mjs's output (docs/site-editions.md).
 *
 *   node scripts/serve-site.mjs [.site-dist] [--port 4830] [--base /CERN_lessons_on_data_analysis]
 */
import { createServer } from 'node:http';
import { createReadStream, existsSync, statSync } from 'node:fs';
import { join, resolve, extname, normalize } from 'node:path';

const argv = process.argv.slice(2);
const opt = (n, d) => { const i = argv.indexOf(n); return i > -1 ? argv[i + 1] : d; };
const DIR = resolve(argv.find((a, i) => !a.startsWith('--') && !(i > 0 && argv[i - 1].startsWith('--'))) || '.site-dist');
const PORT = Number(opt('--port', '4830'));
const BASE = opt('--base', '/CERN_lessons_on_data_analysis').replace(/\/$/, '');
const MIME = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
  '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
  '.jfif': 'image/jpeg', '.webp': 'image/webp', '.avif': 'image/avif', '.gif': 'image/gif', '.woff2': 'font/woff2',
  '.woff': 'font/woff', '.ttf': 'font/ttf', '.wasm': 'application/wasm', '.csv': 'text/csv', '.txt': 'text/plain',
  '.xml': 'application/xml', '.zip': 'application/zip', '.mp4': 'video/mp4', '.webmanifest': 'application/manifest+json',
  '.ipynb': 'application/json', '.py': 'text/plain',
};

createServer((req, res) => {
  let path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  let file = null;
  if (path === BASE) { res.writeHead(301, { location: BASE + '/' }); return res.end(); }
  if (path.startsWith(BASE + '/')) {
    const rel = normalize(path.slice(BASE.length)).replace(/^(\.\.[/\\])+/, '');
    let f = join(DIR, rel);
    if (existsSync(f) && statSync(f).isDirectory()) {
      if (!path.endsWith('/')) { res.writeHead(301, { location: path + '/' }); return res.end(); }
      f = join(f, 'index.html');
    }
    if (existsSync(f) && statSync(f).isFile()) file = f;
  }
  const status = file ? 200 : 404;
  file = file || join(DIR, '404.html');
  if (!existsSync(file)) { res.writeHead(404); return res.end('not found'); }
  res.writeHead(status, { 'content-type': MIME[extname(file).toLowerCase()] || 'application/octet-stream', 'cache-control': 'no-cache' });
  createReadStream(file).pipe(res);
}).listen(PORT, () => console.log(`serving ${DIR} at http://localhost:${PORT}${BASE}/`));
