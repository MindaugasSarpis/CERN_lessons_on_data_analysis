#!/usr/bin/env node
/**
 * check-site.mjs — the checks of the published site, both editions
 * (plan 2026-12-22-course-2027-site-switch-plan.md, section 6; docs/site-editions.md).
 *
 *   node scripts/check-site.mjs <dist> [--archive .site-cache/edition-2026] [--no-ff2026]
 *       before a deploy (build-site.mjs runs it):
 *       1. every 2026 address of scripts/addresses-2026.json is a file, with its title
 *          and its anchors;
 *       2. with --archive: every file of the 2026 archive has its bytes, and no other
 *          file lies outside /2027/ and /ff2026/;
 *       3. 2027: the list /2027/ links each 2027 deck of decks.json, none a draft; each
 *          deck /2027/<slug>/ has its title and its ☰ menu of the 2027 decks; the
 *          workbook /2027/workbook/ has every page of its sitemap;
 *       3b. the front pages: after the switch (decks.json `front`, edition-switch.mjs) / is
 *          the list of that edition (with `showPrevious`: and links /2026/, the 2026 front
 *          page); /2026/ and /all/ carry the line naming the present course; every link of
 *          /, /2026/, /2027/ and /all/ into the site answers;
 *       3c. the 2026 edition hidden (no `showPrevious`; owner, 31 Dec 2026): no page a 2027
 *          reader sees (/, /2027/, each 2027 deck, each 2027 workbook page) links an address
 *          outside /2027/ (a 2026 page, /all/, /workbook/, /ff2026/) or names the 2026 edition;
 *       4. the size: fails above 0.9 GB unpacked.
 *   node scripts/check-site.mjs https://mindaugassarpis.github.io/CERN_lessons_on_data_analysis
 *       after a deploy: 1, 3 and 3b on the live site, each address 200 with its title.
 *   Exit 1 if anything fails, listing every failure.
 */
import { readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import { checkAddresses } from './addresses-2026.mjs';
import { reportSize } from './prune-figures.mjs';
import { SWITCHED, SHOW_OLD, FRONT, OLD } from './edition-switch.mjs';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const argv = process.argv.slice(2);
const opt = (n) => { const i = argv.indexOf(n); return i > -1 ? argv[i + 1] : null; };
const target = argv[0];
if (!target) { console.error('usage: check-site.mjs <dist> [--archive dir] [--no-ff2026] | <site-url>'); process.exit(2); }
const LIVE = /^https?:\/\//.test(target);
const EDITION = '2027';
const UA = { 'user-agent': 'course-site-address-check' };
let failed = 0;
const report = (name, fails, okText) => {
  if (fails.length) { failed++; console.error(`✗ ${name}: ${fails.length} failures\n  ${fails.slice(0, 100).join('\n  ')}${fails.length > 100 ? `\n  … ${fails.length - 100} more` : ''}`); }
  else console.log(`✓ ${name}: ${okText}`);
};

// read a path of the site: { status, text }
async function get(path) {
  if (LIVE) {
    const r = await fetch(target.replace(/\/$/, '') + encodeURI(path), { headers: UA, redirect: 'manual' });
    return { status: r.status, text: r.status === 200 ? await r.text() : '' };
  }
  const f = join(resolve(target), path, path.endsWith('/') ? 'index.html' : '');
  return existsSync(f) ? { status: 200, text: await readFile(f, 'utf8') } : { status: 404, text: '' };
}
const titleOf = (html) => (html.match(/<title>([\s\S]*?)<\/title>/i) || [, null])[1]?.trim()
  .replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'");

// 1. the 2026 addresses
{
  const skip = argv.includes('--no-ff2026') ? ['ff2026'] : [];
  const moved = SWITCHED ? { '/': `/${OLD}/` } : {};
  const { fails, count } = await checkAddresses(LIVE ? { url: target, moved } : { dir: resolve(target), skip, moved });
  report('2026 addresses', fails, `all ${count} stand (title, anchors${LIVE ? ', 200' : ''})${SWITCHED ? `; the 2026 front page at /${OLD}/, / is the ${FRONT} list` : ''}`);
}

// 2. the archive, byte for byte, and nothing new outside /2027/ and /ff2026/
if (!LIVE && opt('--archive')) {
  const r = spawnSync(process.execPath, [join(ROOT, 'scripts', 'archive-2026.mjs'), 'verify', resolve(target), resolve(opt('--archive')), '--own', `${EDITION},ff2026`], { stdio: 'inherit' });
  if (r.status !== 0) failed++;
}

// 3. the 2027 edition
{
  const manifest = JSON.parse(await readFile(join(ROOT, 'lectures', 'content', 'decks.json'), 'utf8'));
  const decks = manifest.decks.filter((d) => String(d.edition) === EDITION);
  const fails = [];
  const base = new URL(manifest.site.url.replace(/\/$/, '') + '/').pathname.replace(/\/$/, ''); // /CERN_lessons_on_data_analysis
  const list = await get(`/${EDITION}/`);
  if (list.status !== 200) fails.push(`${list.status} /${EDITION}/`);
  else {
    if (/coming soon/.test(list.text)) fails.push(`/${EDITION}/ shows a deck as "coming soon"`);
    for (const d of decks) if (!list.text.includes(`/${EDITION}/${d.slug}/"`)) fails.push(`/${EDITION}/ does not link ${d.slug}`);
    if (!list.text.includes(`/${EDITION}/workbook/"`)) fails.push(`/${EDITION}/ does not link the workbook`);
    for (const a of ['landing.css', 'landing.js']) if ((await get(`/${EDITION}/assets/${a}`)).status !== 200) fails.push(`missing /${EDITION}/assets/${a}`);
  }
  await Promise.all(decks.map(async (d) => {
    const p = `/${EDITION}/${d.slug}/`;
    const r = await get(p);
    if (r.status !== 200) return fails.push(`${r.status} ${p}`);
    const t = titleOf(r.text) || '';
    if (!t.startsWith(d.title)) fails.push(`${p}: title "${t}", decks.json "${d.title}"`);
    if (!r.text.includes(`${base}/${EDITION}/${d.slug}/assets/`)) fails.push(`${p}: not built for its address`);
    const menu = await get(`${p}lectures.json`);
    if (menu.status !== 200) return fails.push(`${menu.status} ${p}lectures.json`);
    const slugs = JSON.parse(menu.text).decks.map((x) => x.slug);
    if (slugs.join() !== decks.map((x) => x.slug).join()) fails.push(`${p}lectures.json: the ☰ menu lists ${slugs.length} decks, not the ${decks.length} of ${EDITION}`);
  }));
  const sm = await get(`/${EDITION}/workbook/sitemap.xml`);
  let pages = 0;
  if (sm.status !== 200) fails.push(`${sm.status} /${EDITION}/workbook/sitemap.xml`);
  else {
    const locs = [...sm.text.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => new URL(m[1]).pathname);
    const prefix = base;
    await Promise.all(locs.map(async (l) => {
      if (!l.startsWith(`${prefix}/${EDITION}/workbook/`)) return fails.push(`sitemap: ${l} is not under /${EDITION}/workbook/`);
      const p = l.slice(prefix.length);
      const r = await get(p);
      if (r.status !== 200) fails.push(`${r.status} ${p}`);
      else if (!titleOf(r.text)) fails.push(`${p}: no title`);
      pages++;
    }));
  }
  report(`${EDITION} edition`, fails, `/${EDITION}/ lists all ${decks.length} decks, each built with its title and its ☰ menu; ${pages} workbook pages`);
}

// 3b. the front pages: after the switch, / is the list of FRONT and names /2026/; on /,
//     /2026/, /2027/ and /all/ every link and file into the site answers
{
  const fails = [];
  const base = new URL(JSON.parse(await readFile(join(ROOT, 'lectures', 'content', 'decks.json'), 'utf8')).site.url.replace(/\/$/, '') + '/').pathname.replace(/\/$/, '');
  const pages = ['/', `/${EDITION}/`, '/all/', ...(SWITCHED ? [`/${OLD}/`] : [])];
  const texts = {};
  for (const p of pages) {
    const r = await get(p);
    if (r.status !== 200) { fails.push(`${r.status} ${p}`); continue; }
    texts[p] = r.text;
  }
  if (SWITCHED && texts['/'] && texts[`/${FRONT}/`]) {
    const front = texts['/'], list = texts[`/${FRONT}/`];
    if (titleOf(front) !== titleOf(list)) fails.push(`/: title "${titleOf(front)}", not the ${FRONT} list's "${titleOf(list)}"`);
    const decksOf = (h) => [...h.matchAll(/class="row" href="([^"]+)"/g)].map((m) => m[1]).join();
    if (decksOf(front) !== decksOf(list) || !decksOf(front)) fails.push(`/ does not link the decks of /${FRONT}/`);
    if (SHOW_OLD && !front.includes(`href="${base}/${OLD}/"`)) fails.push(`/ does not link /${OLD}/`);
    for (const p of [`/${OLD}/`, '/all/']) if (texts[p] && !texts[p].includes(`The autumn 2026 edition. The present course: <a href="${base}/"`)) fails.push(`${p} lacks the line naming the present course`);
  }
  if (!SWITCHED && /href="[^"]*\/2027\//.test(texts['/'] || '')) fails.push('/ links 2027 before the switch');
  let links = 0;
  const seen = new Set();
  for (const [p, html] of Object.entries(texts)) {
    for (const m of html.matchAll(/\s(?:href|src)="([^"#]+)/g)) {
      let u;
      try { u = new URL(m[1].replace(/&amp;/g, '&'), `https://x${base}${p}`); } catch { continue; }
      if (u.host !== 'x' || !u.pathname.startsWith(base + '/')) continue;
      const q = decodeURI(u.pathname.slice(base.length));
      if (seen.has(q)) continue;
      seen.add(q);
      links++;
      const r = await get(q);
      if (r.status !== 200) fails.push(`${r.status} ${q} (linked from ${p})`);
    }
  }
  report('front pages', fails, `${Object.keys(texts).join(' ')}: ${links} links and files answer${SWITCHED ? `; / is the ${FRONT} list${SHOW_OLD ? ` and names /${OLD}/` : ''}` : ''}`);
}

// 3c. the 2026 edition hidden: the pages of 2027 link no 2026 address and name no 2026 edition
if (SWITCHED && !SHOW_OLD) {
  const fails = [];
  const m = JSON.parse(await readFile(join(ROOT, 'lectures', 'content', 'decks.json'), 'utf8'));
  const site = new URL(m.site.url.replace(/\/$/, '') + '/');
  const base = site.pathname.replace(/\/$/, '');
  const pages = ['/', `/${EDITION}/`, ...m.decks.filter((d) => String(d.edition) === EDITION).map((d) => `/${EDITION}/${d.slug}/`)];
  const sm = await get(`/${EDITION}/workbook/sitemap.xml`);
  if (sm.status !== 200) fails.push(`${sm.status} /${EDITION}/workbook/sitemap.xml`);
  else for (const x of sm.text.matchAll(/<loc>([^<]+)<\/loc>/g)) pages.push(decodeURI(new URL(x[1]).pathname.slice(base.length)));
  const NAMES = /autumn 2026 edition|the 2026 edition|Lecture \d+ \(2026\)/i;
  let n = 0;
  for (const p of pages) {
    const r = await get(p);
    if (r.status !== 200) { fails.push(`${r.status} ${p}`); continue; }
    n++;
    for (const x of r.text.matchAll(/\s(?:href|src)="([^"#]+)/g)) {
      let u;
      try { u = new URL(x[1].replace(/&amp;/g, '&'), `https://x${base}${p}`); } catch { continue; }
      if (u.host === site.host) u = new URL(u.pathname, 'https://x'); // a full address of the site itself
      if (u.host !== 'x' || !u.pathname.startsWith(base + '/')) continue;
      const q = decodeURI(u.pathname.slice(base.length));
      if (q === '/' || q === '/index.html' || q.startsWith(`/${EDITION}/`)) continue;
      fails.push(`${p} links ${q}, outside /${EDITION}/`);
    }
    const t = r.text.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, '').replace(/<[^>]+>/g, ' ').match(NAMES);
    if (t) fails.push(`${p} names the 2026 edition: "${t[0]}"`);
  }
  report('2026 hidden', fails, `${n} pages of ${EDITION} (/, /${EDITION}/, its decks, its workbook) link nothing outside /${EDITION}/ and name no 2026 edition`);
}

// 4. the size
if (!LIVE && !(await reportSize(resolve(target), 0.9))) failed++;

if (failed) { console.error(`\n❌ the site fails ${failed} check(s)`); process.exit(1); }
console.log(`\n✅ the site passes${LIVE ? ` at ${target}` : ''}`);
