#!/usr/bin/env node
/**
 * archive-2026.mjs — the 2026 edition of the site as one archive, built once
 * (plan 2026-12-22-course-2027-site-switch-plan.md, section 3).
 *
 * How the archive of 23 December 2026 was made (docs/site-editions.md):
 *   the Pages artifact of the deploy of 81fee1b (tag `edition-2026`; run 51149194348,
 *   the site live until 2027 was added), unpacked; ff2026/ taken out (it is built on
 *   every deploy from its pinned commit); the figures each deck does not name deleted
 *   (prune-figures.mjs); packed by `pack`. Its SHA-256 is scripts/archive-2026.sha256;
 *   the file is the asset edition-2026.tar.gz of the GitHub release `edition-2026`.
 *
 *   node scripts/archive-2026.mjs pack <site-dir> [--out edition-2026.tar.gz] [--video-base <url>]
 *       a reproducible tar.gz of <site-dir> (sorted names, time 0, owner 0), its SHA-256
 *       written to scripts/archive-2026.sha256. --video-base <url> first replaces the
 *       address of the videos (the release `videos`) in every file of <site-dir>, for
 *       a move of the videos: a new archive, a new checksum, a new release asset.
 *   node scripts/archive-2026.mjs fetch <dest-dir> [--file <tar.gz>]
 *       download the release asset (gh, or --file a local copy), check its SHA-256
 *       against scripts/archive-2026.sha256, unpack it into <dest-dir>.
 *   node scripts/archive-2026.mjs verify <site-dir> <archive-dir> [--own 2027,ff2026]
 *       every file of the archive stands in the built site with the same bytes, and no
 *       file of the site outside the archive lies outside the folders --own names
 *       (default 2027 and ff2026). After the switch of the front page (decks.json `front`,
 *       edition-switch.mjs) the files it changes must have the bytes it gives them.
 *       Exit 1 on the first difference, listing them all.
 */
import { readFile, writeFile, readdir, stat } from 'node:fs/promises';
import { existsSync, mkdirSync, createReadStream } from 'node:fs';
import { createHash } from 'node:crypto';
import { spawnSync } from 'node:child_process';
import { join, dirname, resolve, relative } from 'node:path';
import { fileURLToPath } from 'node:url';
import { expected2026, added2026, SWITCHED, FRONT } from './edition-switch.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const SUMFILE = join(ROOT, 'scripts', 'archive-2026.sha256');
const ASSET = 'edition-2026.tar.gz';
const RELEASE = 'edition-2026';
const REPO = 'MindaugasSarpis/CERN_lessons_on_data_analysis';
export const VIDEO_BASE_2026 = `https://github.com/${REPO}/releases/download/videos`;

const argv = process.argv.slice(2);
const opt = (n, d) => { const i = argv.indexOf(n); return i > -1 ? argv[i + 1] : d; };
const run = (cmd, args, o = {}) => {
  const r = spawnSync(cmd, args, { stdio: 'inherit', ...o });
  if (r.status !== 0) { console.error(`✗ ${cmd} ${args.join(' ')}`); process.exit(1); }
  return r;
};
const fileSha = (f) => new Promise((ok, no) => {
  const h = createHash('sha256');
  createReadStream(f).on('data', (d) => h.update(d)).on('end', () => ok(h.digest('hex'))).on('error', no);
});

async function* walk(dir) {
  for (const e of await readdir(dir, { withFileTypes: true })) {
    const p = join(dir, e.name);
    if (e.isDirectory()) yield* walk(p);
    else if (e.isFile()) yield p;
  }
}

async function pack(site, out, videoBase) {
  if (videoBase) {
    let n = 0;
    for await (const f of walk(site)) {
      if (!/\.(js|html|css|json)$/.test(f)) continue;
      const s = await readFile(f, 'utf8');
      if (s.includes(VIDEO_BASE_2026)) { await writeFile(f, s.split(VIDEO_BASE_2026).join(videoBase.replace(/\/$/, ''))); n++; }
    }
    console.log(`videos: ${VIDEO_BASE_2026} → ${videoBase} in ${n} files`);
  }
  // GNU tar: the same tree gives the same bytes (names sorted, times and owners fixed)
  const tar = spawnSync('tar', ['--sort=name', '--mtime=@0', '--owner=0', '--group=0', '--numeric-owner',
    '--format=gnu', '-C', site, '-cf', '-', '.'], { maxBuffer: 4e9 });
  if (tar.status !== 0) { console.error(String(tar.stderr)); process.exit(1); }
  const gz = spawnSync('gzip', ['-n', '-9'], { input: tar.stdout, maxBuffer: 4e9 });
  if (gz.status !== 0) { console.error(String(gz.stderr)); process.exit(1); }
  await writeFile(out, gz.stdout);
  const sum = await fileSha(out);
  await writeFile(SUMFILE, `${sum}  ${ASSET}\n`);
  console.log(`✓ ${out}: ${(gz.stdout.length / 1e6).toFixed(1)} MB, sha256 ${sum} → ${relative(ROOT, SUMFILE)}`);
}

async function fetchArchive(dest, file) {
  const want = (await readFile(SUMFILE, 'utf8')).split(/\s+/)[0];
  if (!file) {
    file = join(dest + '.download', ASSET);
    mkdirSync(dirname(file), { recursive: true });
    if (!existsSync(file)) run('gh', ['release', 'download', RELEASE, '-R', REPO, '-p', ASSET, '-D', dirname(file), '--clobber']);
  }
  const got = await fileSha(file);
  if (got !== want) { console.error(`✗ ${file}: sha256 ${got}, scripts/archive-2026.sha256 says ${want}`); process.exit(1); }
  mkdirSync(dest, { recursive: true });
  run('tar', ['-xzf', file, '-C', dest]);
  console.log(`✓ the 2026 archive (sha256 ${want.slice(0, 12)}…) unpacked into ${dest}`);
}

async function verify(site, archive, own) {
  const fails = [];
  let n = 0, switched = 0;
  const inArchive = new Set();
  for await (const f of walk(archive)) {
    const rel = relative(archive, f);
    inArchive.add(rel);
    n++;
    const g = join(site, rel);
    if (!existsSync(g)) { fails.push(`missing  /${rel}`); continue; }
    if (rel.endsWith('.html') || /^workbook\/sitemap\.xml(\.gz)?$/.test(rel)) {
      // an HTML page (or the 2026 workbook's sitemap, emptied while 2026 is hidden): the bytes
      // of the archive, or what the switch of the front page makes of them
      const orig = await readFile(f);
      const want = expected2026(rel, orig, site);
      if (want !== orig) switched++;
      if (!want.equals(await readFile(g))) fails.push(`changed  /${rel}${want !== orig ? ' (not as the switch makes it)' : ''}`);
      continue;
    }
    const [a, b] = await Promise.all([stat(f), stat(g)]);
    if (a.size !== b.size || await fileSha(f) !== await fileSha(g)) fails.push(`changed  /${rel}`);
  }
  // the files the switch adds (the 2026 front page at /2026/), byte for byte
  const added = added2026(archive);
  for (const [rel, want] of Object.entries(added)) {
    const g = join(site, rel);
    if (!existsSync(g)) fails.push(`missing  /${rel}`);
    else if (!want.equals(await readFile(g))) fails.push(`changed  /${rel} (not the 2026 front page as the switch makes it)`);
  }
  let extra = 0;
  for await (const f of walk(site)) {
    const rel = relative(site, f);
    if (inArchive.has(rel) || rel in added) continue;
    extra++;
    if (!own.includes(rel.split('/')[0])) fails.push(`outside  /${rel} (not in the archive, not under ${own.map((o) => `/${o}/`).join(' or ')})`);
  }
  if (fails.length) {
    console.error(`✗ ${fails.length} differences from the 2026 archive:\n  ${fails.slice(0, 200).join('\n  ')}${fails.length > 200 ? `\n  … ${fails.length - 200} more` : ''}`);
    process.exit(1);
  }
  console.log(`✓ all ${n} files of the 2026 archive stand in ${site}: ${n - switched} unchanged${SWITCHED ? `, ${switched} as the switch of the front page to ${FRONT} makes them (/, /all/, the workbook's line), and /2026/ the 2026 front page` : ''}; the ${extra} other files are under ${own.map((o) => `/${o}/`).join(', ')}`);
}

const [cmd, a, b] = argv.filter((x, i) => !x.startsWith('--') && !(i > 0 && argv[i - 1].startsWith('--')));
if (cmd === 'pack' && a) await pack(resolve(a), resolve(opt('--out', ASSET)), opt('--video-base', ''));
else if (cmd === 'fetch' && a) await fetchArchive(resolve(a), opt('--file', '') && resolve(opt('--file')));
else if (cmd === 'verify' && a && b) await verify(resolve(a), resolve(b), opt('--own', '2027,ff2026').split(','));
else { console.error('usage: pack <site> [--out f] [--video-base url] | fetch <dest> [--file f] | verify <site> <archive> [--own a,b]'); process.exit(2); }
