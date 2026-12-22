#!/usr/bin/env node
/**
 * prune-figures.mjs — leave in a built deck only the figures it uses, and weigh a site.
 *
 * Slidev copies the whole of public/figures/ (75 MB, 692 files in 2027) into every
 * deck it builds; sixteen decks of 2026 and fourteen of 2027 would pass GitHub's
 * limit of 1 GB for a published site (plan 2026-12-22-course-2027-site-switch-plan.md,
 * section 4). A deck names each figure it shows in its built files, as
 * `figures/<name>` (vite.config.mts writes `?v=<hash>` after it); nothing builds a
 * figure's name from parts. So a file of <deck>/figures/ that no other file of the
 * deck names is deleted. The fidelity gate (check-fidelity.mjs) fails a slide whose
 * image is missing, and it runs on pruned decks.
 *
 *   node scripts/prune-figures.mjs <dir>... [--dry-run]
 *       every deck under each <dir> (a folder holding index.html and figures/)
 *   node scripts/prune-figures.mjs --size <site> [--max-gb 0.9]
 *       the unpacked size of a built site, by top folder; exit 1 above the limit
 */
import { readdir, readFile, stat, rm } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { join, extname, resolve } from 'node:path';

const TEXT = new Set(['.js', '.mjs', '.css', '.html', '.json', '.txt', '.md', '.webmanifest']);

async function* walk(dir, skip = () => false) {
  for (const e of await readdir(dir, { withFileTypes: true })) {
    const p = join(dir, e.name);
    if (skip(p)) continue;
    if (e.isDirectory()) yield* walk(p, skip);
    else if (e.isFile()) yield p;
  }
}

/** Delete from one built deck the figures its own files do not name. */
export async function pruneDeck(deck, { dryRun = false } = {}) {
  const figDir = join(deck, 'figures');
  if (!existsSync(figDir)) return { kept: 0, removed: 0, bytes: 0, keptBytes: 0 };
  let text = '';
  for await (const f of walk(deck, (p) => p === figDir)) {
    if (TEXT.has(extname(f))) text += await readFile(f, 'utf8');
  }
  let kept = 0, removed = 0, bytes = 0, keptBytes = 0;
  for await (const f of walk(figDir)) {
    const name = f.slice(figDir.length + 1);
    const size = (await stat(f)).size;
    // the name as a URL holds it: `figures/<name>`, its spaces and the like encoded
    if (text.includes(`figures/${name}`) || text.includes(`figures/${encodeURI(name)}`)) { kept++; keptBytes += size; continue; }
    removed++; bytes += size;
    if (!dryRun) await rm(f);
  }
  return { kept, removed, bytes, keptBytes };
}

/** Every built deck under dir: a folder with index.html and figures/. */
export async function decksUnder(dir) {
  if (existsSync(join(dir, 'index.html')) && existsSync(join(dir, 'figures'))) return [dir];
  const out = [];
  for (const e of await readdir(dir, { withFileTypes: true })) {
    if (e.isDirectory() && !['assets', 'figures', 'node_modules'].includes(e.name)) out.push(...await decksUnder(join(dir, e.name)));
  }
  return out;
}

/** Unpacked size of a built site: total and by top folder (bytes). */
export async function siteSize(dir) {
  const by = new Map();
  let total = 0;
  for await (const f of walk(dir)) {
    const size = (await stat(f)).size;
    total += size;
    const top = f.slice(dir.length + 1).split('/')[0];
    by.set(top, (by.get(top) || 0) + size);
  }
  return { total, by };
}

const MB = (b) => (b / 1e6).toFixed(1).padStart(7) + ' MB';

export async function reportSize(dir, maxGb = 0.9) {
  const { total, by } = await siteSize(dir);
  const rows = [...by.entries()].sort((a, b) => b[1] - a[1]);
  for (const [k, v] of rows.slice(0, 12)) console.log(`  ${MB(v)}  ${k}`);
  if (rows.length > 12) console.log(`  ${MB(rows.slice(12).reduce((s, [, v]) => s + v, 0))}  (${rows.length - 12} more)`);
  const ok = total <= maxGb * 1e9;
  console.log(`${ok ? '✓' : '✗'} site ${dir}: ${(total / 1e9).toFixed(3)} GB unpacked (limit ${maxGb} GB)`);
  return ok;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const argv = process.argv.slice(2);
  const i = argv.indexOf('--size');
  if (i > -1) {
    const j = argv.indexOf('--max-gb');
    process.exit(await reportSize(resolve(argv[i + 1]), j > -1 ? Number(argv[j + 1]) : 0.9) ? 0 : 1);
  }
  const dryRun = argv.includes('--dry-run');
  for (const dir of argv.filter((a) => !a.startsWith('--'))) {
    for (const deck of await decksUnder(resolve(dir))) {
      const r = await pruneDeck(deck, { dryRun });
      console.log(`${dryRun ? '(dry) ' : ''}${deck}: kept ${r.kept} (${MB(r.keptBytes).trim()}), ${dryRun ? 'would delete' : 'deleted'} ${r.removed} (${MB(r.bytes).trim()})`);
    }
  }
}
