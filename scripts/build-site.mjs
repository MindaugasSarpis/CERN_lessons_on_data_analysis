#!/usr/bin/env node
/**
 * build-site.mjs — the deploy build: the 2026 edition from its archive, the 2027
 * edition under /2027/, the student projects under /ff2026/, then the checks
 * (docs/site-editions.md; plan 2026-12-22-course-2027-site-switch-plan.md).
 *
 *   node scripts/build-site.mjs [--out dist] [--base /CERN_lessons_on_data_analysis]
 *                               [--archive-file edition-2026.tar.gz] [--no-ff2026]
 *
 *   1. <out>/: the release asset edition-2026.tar.gz, its SHA-256 checked against
 *      scripts/archive-2026.sha256 (archive-2026.mjs): /, /0N-…/, /all/, /workbook/,
 *      /ataskaita/, /404.html, /assets/ exactly as deployed from 81fee1b.
 *   2. <out>/2027/: build-all.mjs --edition 2027: every 2027 deck at /2027/<slug>/
 *      (none a draft), the list at /2027/, the workbook at /2027/workbook/.
 *   2b. with `front: 2027` in decks.json (the switch, edition-switch.mjs): / the 2027 list,
 *      /2026/ the 2026 front page, a line on the 2026 front page, /all/ and workbook pages
 *      naming the present course; every other 2026 file keeps its bytes.
 *   3. <out>/ff2026/: scripts/build-ff2026.py, the pinned commit of the students' repository.
 *   4. check-site.mjs on <out>: every 2026 address with its title and anchors, every
 *      archive file unchanged, nothing new outside /2027/ and /ff2026/, every 2027
 *      deck and workbook page, the size (fails above 0.9 GB unpacked).
 *   Exit 1 if any part fails: CI then uploads nothing and the site stays as it was.
 *   The archive is kept unpacked in .site-cache/edition-2026/ for the check.
 */
import { rm, mkdir, cp, readFile, writeFile, readdir } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { expected2026, added2026, SWITCHED, SHOW_OLD, FRONT, OLD } from './edition-switch.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const argv = process.argv.slice(2);
const opt = (n, d) => { const i = argv.indexOf(n); return i > -1 ? argv[i + 1] : d; };
const OUT = resolve(ROOT, opt('--out', 'dist'));
const BASE = opt('--base', '/CERN_lessons_on_data_analysis').replace(/\/$/, '');
const EDITION = '2027';
const CACHE = join(ROOT, '.site-cache');
const ARCHIVE = join(CACHE, 'edition-2026');

async function htmlUnder(dir, rel) {
  const { readdir } = await import('node:fs/promises');
  const out = [];
  for (const e of await readdir(dir, { withFileTypes: true })) {
    if (e.isDirectory()) out.push(...await htmlUnder(join(dir, e.name), `${rel}/${e.name}`));
    else if (e.name.endsWith('.html')) out.push(`${rel}/${e.name}`);
  }
  return out;
}

const step = (title, cmd, args, env = {}) => {
  console.log(`\n━━ ${title}\n$ ${cmd} ${args.join(' ')}`);
  const r = spawnSync(cmd, args, { cwd: ROOT, stdio: 'inherit', env: { ...process.env, ...env } });
  if (r.status !== 0) { console.error(`\n✗ ${title} failed`); process.exit(1); }
};

// 1. the 2026 edition, unpacked once into the cache, copied into <out>
await rm(ARCHIVE, { recursive: true, force: true });
const file = opt('--archive-file', '');
step('2026: the archive', process.execPath, [join(ROOT, 'scripts', 'archive-2026.mjs'), 'fetch', ARCHIVE, ...(file ? ['--file', resolve(file)] : [])]);
await rm(OUT, { recursive: true, force: true });
await mkdir(OUT, { recursive: true });
await cp(ARCHIVE, OUT, { recursive: true });

// 2. the 2027 edition under /2027/ (build-all empties its own --out only)
step(`${EDITION}: decks, list, workbook`, process.execPath,
  [join(ROOT, 'scripts', 'build-all.mjs'), '--edition', EDITION, '--out', join(OUT, EDITION), '--base', `${BASE}/${EDITION}`,
    ...(SWITCHED && SHOW_OLD ? ['--previous', `${BASE}/${OLD}/`] : [])]);
if (!existsSync(join(OUT, EDITION, 'workbook', 'index.html'))) { console.error(`✗ the ${EDITION} workbook was not built (mkdocs with mkdocs-material on PATH, or $MKDOCS)`); process.exit(1); }
// gen-entries.mjs wrote the ☰ menu of 2027; back to the tree's own list for the next build
spawnSync(process.execPath, [join(ROOT, 'scripts', 'gen-entries.mjs')], { cwd: ROOT, stdio: 'ignore', env: { ...process.env, EDITION: '' } });

// 2b. the switch of the front page (decks.json `front`; edition-switch.mjs): / the 2027
//     list, /2026/ the 2026 front page, the line on the 2026 pages naming the present course
if (SWITCHED) {
  let n = 0;
  // every page of the archive (the noindex line while 2026 is hidden) and the workbook's sitemaps
  const rels = [...(await htmlUnder(ARCHIVE, '')).map((r) => r.replace(/^\//, '')), 'workbook/sitemap.xml', 'workbook/sitemap.xml.gz'];
  for (const rel of rels) {
    const orig = await readFile(join(ARCHIVE, rel));
    const want = expected2026(rel, orig, OUT);
    if (want !== orig) { await writeFile(join(OUT, rel), want); n++; }
  }
  for (const [rel, buf] of Object.entries(added2026(ARCHIVE))) { await mkdir(dirname(join(OUT, rel)), { recursive: true }); await writeFile(join(OUT, rel), buf); }
  console.log(`\n━━ the front page: ${FRONT}; ${n} files of 2026 changed by the switch, the 2026 front page at /${OLD}/`);
}

// 3. the student projects of autumn 2026, built from their pinned commit
if (!argv.includes('--no-ff2026')) {
  step('ff2026: the student projects', process.env.FF2026_PYTHON || 'python3',
    [join(ROOT, 'scripts', 'build-ff2026.py'), '--out', join(OUT, 'ff2026'), '--base', BASE]);
  // hidden with the 2026 edition (edition-switch.mjs, `showPrevious`): the page stays, out of search indexes
  if (SWITCHED && !SHOW_OLD) {
    let n = 0;
    for (const f of await readdir(join(OUT, 'ff2026'), { recursive: true })) {
      if (!f.endsWith('.html')) continue;
      const html = await readFile(join(OUT, 'ff2026', f), 'utf8');
      if (/<meta name="robots"/.test(html) || !/<head(\s[^>]*)?>/.test(html)) continue;
      await writeFile(join(OUT, 'ff2026', f), html.replace(/<head(\s[^>]*)?>/, (h) => `${h}\n<meta name="robots" content="noindex">`)); n++;
    }
    console.log(`ff2026: ${n} pages marked noindex`);
  }
}

// 4. the checks
step('checks', process.execPath, [join(ROOT, 'scripts', 'check-site.mjs'), OUT, '--archive', ARCHIVE, ...(argv.includes('--no-ff2026') ? ['--no-ff2026'] : [])]);
console.log(`\n✅ site → ${OUT}`);
