#!/usr/bin/env node
/**
 * addresses-2026.mjs — the addresses of the 2026 edition, and the check that they
 * all still stand (plan 2026-12-22-course-2027-site-switch-plan.md, section 6).
 *
 *   node scripts/addresses-2026.mjs --collect <site-url>
 *       read the live site and write scripts/addresses-2026.json: the front page and
 *       every same-site file it links to, the workbook (its sitemap.xml and every file
 *       its pages link to), the nine decks and the seven under all/, all/, ataskaita/,
 *       404.html, every page of ff2026/ and the files they link to. For each: its path
 *       under the site, its <title> (HTML) and, for a workbook page, its id anchors;
 *       the SHA-256 of what the site served.
 *   node scripts/addresses-2026.mjs --check-dir <dist> [--sha]
 *       every address is a file in the built site, with the same title and anchors
 *       (--sha: the same bytes too; not for ff2026/, which is built on every deploy).
 *   node scripts/addresses-2026.mjs --check-url <site-url>
 *       every address answers 200 with the same title (after a deploy, section 6.4).
 *   Exit 1 on the first kind of failure, listing every address that fails.
 */
import { readFile, writeFile } from 'node:fs/promises';
import { existsSync, statSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const LIST = join(ROOT, 'scripts', 'addresses-2026.json');
const argv = process.argv.slice(2);
const opt = (n) => { const i = argv.indexOf(n); return i > -1 ? argv[i + 1] : null; };
const UA = { 'user-agent': 'course-site-address-check' };

const sha = (buf) => createHash('sha256').update(buf).digest('hex');
const isHtml = (p) => p.endsWith('/') || p.endsWith('.html');
const titleOf = (html) => {
  const m = html.match(/<title>([\s\S]*?)<\/title>/i);
  return m ? m[1].trim() : null;
};
const anchorsOf = (html) => [...new Set([...html.matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]))].sort();
// href/src values (and srcset's first URL), raw
const linksOf = (html) => [...html.matchAll(/\s(?:href|src)="([^"]*)"/g)].map((m) => m[1].replace(/&amp;/g, '&'));
const kindOf = (p) => (p.startsWith('/workbook/') ? 'workbook' : p.startsWith('/ff2026/') ? 'ff2026' : 'site');

async function collect(site) {
  site = site.replace(/\/$/, '');
  const prefix = new URL(site + '/').pathname.replace(/\/$/, ''); // /CERN_lessons_on_data_analysis
  const seen = new Map(); // path → entry
  const queue = [];
  // resolve a link found on page `from` to a site path ('/x/y'), or null if it leaves the site
  const toPath = (link, from) => {
    if (!link || link.startsWith('#') || /^(data|mailto|javascript):/.test(link)) return null;
    let u;
    try { u = new URL(link, site + from); } catch { return null; }
    if (u.origin !== new URL(site).origin || !u.pathname.startsWith(prefix + '/')) return null;
    return decodeURI(u.pathname.slice(prefix.length));
  };
  const add = (p, follow) => { if (!seen.has(p)) { seen.set(p, null); queue.push([p, follow]); } };

  // the starting points
  for (const p of ['/', '/all/', '/ataskaita/', '/404.html', '/workbook/', '/ff2026/']) add(p, true);
  const sm = await (await fetch(`${site}/workbook/sitemap.xml`, { headers: UA })).text();
  add('/workbook/sitemap.xml', false);
  for (const m of sm.matchAll(/<loc>([^<]+)<\/loc>/g)) { const p = toPath(m[1], '/'); if (p) add(p, true); }

  while (queue.length) {
    const batch = queue.splice(0, 8);
    await Promise.all(batch.map(async ([p, follow]) => {
      const url = site + encodeURI(p);
      const r = await fetch(url, { headers: UA, redirect: 'manual' });
      if (r.status !== 200) { seen.set(p, { path: p, status: r.status }); return; }
      const buf = Buffer.from(await r.arrayBuffer());
      const e = { path: p, kind: kindOf(p), sha256: sha(buf) };
      if (isHtml(p)) {
        const html = buf.toString('utf8');
        e.title = titleOf(html);
        if (e.kind === 'workbook') e.anchors = anchorsOf(html);
        if (follow) {
          for (const l of linksOf(html)) {
            const q = toPath(l, p);
            if (!q) continue;
            // follow a page into the same part of the site; a page in another part is
            // listed and followed only if it is a deck or landing page (one level deep)
            const sameArea = q.split('/')[1] === p.split('/')[1];
            add(q, isHtml(q) && (sameArea || q.split('/').filter(Boolean).length <= 2));
          }
        }
      }
      seen.set(p, e);
    }));
  }
  const entries = [...seen.values()].filter(Boolean);
  const bad = entries.filter((e) => e.status);
  const ok = entries.filter((e) => !e.status).sort((a, b) => a.path.localeCompare(b.path));
  const out = { site, collected: new Date().toISOString().slice(0, 10), count: ok.length, addresses: ok };
  await writeFile(LIST, JSON.stringify(out, null, 1) + '\n');
  console.log(`${ok.length} addresses → ${LIST}`);
  const byKind = {};
  for (const e of ok) byKind[e.kind] = (byKind[e.kind] || 0) + 1;
  console.log(byKind);
  if (bad.length) console.log(`not 200 (linked, left out):\n  ${bad.map((e) => `${e.status} ${e.path}`).join('\n  ')}`);
}

/** The failures of the 2026 addresses in a built folder (dir) or on a site (url). */
export async function checkAddresses({ dir, url, withSha = false, skip = [], moved = {} }) {
  // moved: { '/': '/2026/' } after the switch of the front page: the page of that address
  // is checked at its new address (same title), its old address by the caller
  const list = JSON.parse(await readFile(LIST, 'utf8')).addresses.filter((e) => !skip.includes(e.kind))
    .map((e) => (moved[e.path] ? { ...e, path: moved[e.path], sha256: null } : e));
  const fails = [];
  const one = async (e) => {
    let buf;
    if (dir) {
      let f = join(dir, e.path);
      if (e.path.endsWith('/')) f = join(f, 'index.html');
      if (!existsSync(f) || !statSync(f).isFile()) return fails.push(`missing   ${e.path}`);
      buf = await readFile(f);
    } else {
      const r = await fetch(url.replace(/\/$/, '') + encodeURI(e.path), { headers: UA, redirect: 'manual' });
      if (r.status !== 200) return fails.push(`${r.status}       ${e.path}`);
      buf = Buffer.from(await r.arrayBuffer());
    }
    if (isHtml(e.path)) {
      const html = buf.toString('utf8');
      if (titleOf(html) !== e.title) fails.push(`title     ${e.path}: "${titleOf(html)}" ≠ "${e.title}"`);
      if (e.anchors) {
        const now = new Set(anchorsOf(html));
        const lost = e.anchors.filter((a) => !now.has(a));
        if (lost.length) fails.push(`anchors   ${e.path}: lost #${lost.slice(0, 5).join(' #')}${lost.length > 5 ? ` (+${lost.length - 5})` : ''}`);
      }
    }
    if (withSha && e.kind !== 'ff2026' && e.sha256 && sha(buf) !== e.sha256) fails.push(`bytes     ${e.path}`);
  };
  for (let i = 0; i < list.length; i += 16) await Promise.all(list.slice(i, i + 16).map(one));
  return { fails: fails.sort(), count: list.length };
}

async function check({ dir, url, withSha }) {
  const { fails, count } = await checkAddresses({ dir, url, withSha });
  const list = { length: count };
  if (fails.length) {
    console.error(`✗ ${fails.length} of ${list.length} 2026 addresses fail:\n  ${fails.join('\n  ')}`);
    process.exit(1);
  }
  console.log(`✓ all ${list.length} 2026 addresses stand${dir ? ` in ${dir}` : ` at ${url}`} (title, anchors${withSha ? ', bytes' : ''})`);
}

if (import.meta.url !== `file://${process.argv[1]}`) { /* imported: checkAddresses() only */ }
else if (opt('--collect')) await collect(opt('--collect'));
else if (opt('--check-dir')) await check({ dir: resolve(opt('--check-dir')), withSha: argv.includes('--sha') });
else if (opt('--check-url')) await check({ url: opt('--check-url') });
else { console.error('usage: --collect <url> | --check-dir <dist> [--sha] | --check-url <url>'); process.exit(2); }
