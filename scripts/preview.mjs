#!/usr/bin/env node
/**
 * preview.mjs — look at one edition of the course on this machine, without a
 * deploy: a front page with its lectures in order, every deck, its workbook.
 *
 *   node scripts/preview.mjs 2027            # serve .preview/2027, build it first if missing
 *   node scripts/preview.mjs 2027 --build    # build again (all decks), then serve
 *   node scripts/preview.mjs 2027 --build --only a,b   # rebuild these decks and the workbook in place
 *   options: --port 4827, --no-serve
 *
 * Listens on 127.0.0.1 only; under WSL2 the Windows browser reaches it at the
 * same address, http://localhost:<port>/. A build goes to a folder beside the
 * old one and takes its place when it is complete, so a running server never
 * shows half a site. The workbook needs mkdocs-material: $MKDOCS, else the
 * environment `workbook` of micromamba, else `mkdocs` on the PATH.
 */
import { createServer } from 'node:http';
import { createReadStream, existsSync } from 'node:fs';
import { stat, rm, rename, mkdir } from 'node:fs/promises';
import { spawnSync } from 'node:child_process';
import { join, dirname, resolve, extname, normalize, sep } from 'node:path';
import { homedir } from 'node:os';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const argv = process.argv.slice(2);
const opt = (n, d) => { const i = argv.indexOf(n); return i > -1 ? argv[i + 1] : d; };
const EDITION = /^\d{4}$/.test(argv[0] || '') ? argv[0] : '2027';
const PORT = Number(opt('--port', '4827'));
const SITE = join(ROOT, '.preview', EDITION);
const ONLY = opt('--only', '');

const env = { ...process.env, PATH: `${dirname(process.execPath)}:${process.env.PATH}` };
const wbEnv = join(homedir(), 'micromamba', 'envs', 'workbook', 'bin', 'mkdocs');
if (!env.MKDOCS && existsSync(wbEnv)) env.MKDOCS = wbEnv;

if (argv.includes('--build') || !existsSync(join(SITE, 'index.html'))) {
  const next = `${SITE}.next`;
  const args = [join(ROOT, 'scripts', 'build-all.mjs'), '--edition', EDITION, '--out', next, ...(ONLY ? ['--only', ONLY] : [])];
  const r = spawnSync(process.execPath, args, { cwd: ROOT, stdio: 'inherit', env });
  // the ☰ menu's list back to the course's own decks, for the next ordinary build
  spawnSync(process.execPath, [join(ROOT, 'scripts', 'gen-entries.mjs')], { cwd: ROOT, stdio: 'ignore', env: { ...env, EDITION: '' } });
  if (r.status !== 0) { console.error('preview: the build failed; the site before it is unchanged'); process.exit(1); }
  if (!existsSync(join(next, 'workbook', 'index.html'))) { console.error('preview: the workbook was not built (see above)'); process.exit(1); }
  if (ONLY && existsSync(SITE)) {
    for (const part of [...ONLY.split(','), 'workbook', 'assets', 'index.html']) {
      await rm(join(SITE, part), { recursive: true, force: true });
      await rename(join(next, part), join(SITE, part));
    }
    await rm(next, { recursive: true, force: true });
  } else {
    await mkdir(dirname(SITE), { recursive: true });
    await rm(SITE, { recursive: true, force: true });
    await rename(next, SITE);
  }
}
if (argv.includes('--no-serve')) process.exit(0);

const MIME = {
  '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css',
  '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
  '.webp': 'image/webp', '.gif': 'image/gif', '.ico': 'image/x-icon', '.woff': 'font/woff', '.woff2': 'font/woff2', '.ttf': 'font/ttf',
  '.mp4': 'video/mp4', '.wasm': 'application/wasm', '.csv': 'text/csv; charset=utf-8', '.txt': 'text/plain; charset=utf-8',
  '.xml': 'application/xml', '.pdf': 'application/pdf',
};
createServer(async (req, res) => {
  let path;
  try { path = normalize(decodeURIComponent(new URL(req.url, 'http://x').pathname)); } catch { res.writeHead(400); return res.end(); }
  let file = join(SITE, path);
  if (file !== SITE && !file.startsWith(SITE + sep)) { res.writeHead(403); return res.end(); }
  let s = await stat(file).catch(() => null);
  if (s?.isDirectory()) {
    if (!path.endsWith('/')) { res.writeHead(302, { Location: `${path}/` }); return res.end(); }
    file = join(file, 'index.html'); s = await stat(file).catch(() => null);
  }
  if (!s) { res.writeHead(404, { 'Content-Type': 'text/plain' }); return res.end('not found\n'); }
  const head = { 'Content-Type': MIME[extname(file).toLowerCase()] || 'application/octet-stream', 'Cache-Control': 'no-cache', 'Accept-Ranges': 'bytes' };
  const m = /^bytes=(\d+)-(\d*)$/.exec(req.headers.range || '');
  const from = m ? Number(m[1]) : 0;
  const to = m && m[2] ? Math.min(Number(m[2]), s.size - 1) : s.size - 1;
  if (m && from > to) { res.writeHead(416, { 'Content-Range': `bytes */${s.size}` }); return res.end(); }
  if (m) head['Content-Range'] = `bytes ${from}-${to}/${s.size}`;
  res.writeHead(m ? 206 : 200, { ...head, 'Content-Length': s.size ? to - from + 1 : 0 });
  if (req.method === 'HEAD' || !s.size) return res.end();
  createReadStream(file, { start: from, end: to }).on('error', () => res.destroy()).pipe(res);
}).on('error', (e) => {
  console.error(e.code === 'EADDRINUSE' ? `preview: port ${PORT} is in use (perhaps by a preview already running: http://localhost:${PORT}/); --port <n> for another` : e.message);
  process.exit(1);
}).listen(PORT, '127.0.0.1', () => console.log(`Course ${EDITION}: http://localhost:${PORT}/   (Ctrl+C stops it)`));
