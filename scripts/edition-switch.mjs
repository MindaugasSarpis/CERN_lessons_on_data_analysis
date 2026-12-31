/**
 * edition-switch.mjs — step 5 of the plan (2026-12-22-course-2027-site-switch-plan.md):
 * which edition the front page `/` shows, and what the switch changes in the 2026 files.
 *
 * The field `front` of lectures/content/decks.json names the edition of `/`
 * (owner, 23 Dec 2026: the switch to 2027, and a line on the 2026 pages naming the
 * present course). With `front: 2027`, on top of the unchanged archive:
 *   /index.html          the 2027 list (a copy of /2027/index.html, its assets read from /2027/assets/)
 *   /2026/index.html     the 2026 front page of the archive, its assets read from /assets/, plus the line
 *   /all/index.html      the 2026 all-lectures page, plus the line
 *   /workbook/**.html    each 2026 workbook page, plus the line on top of its text
 * Everything else of the archive keeps its bytes. `expected2026()` gives, for each file
 * of the archive, the bytes it must have in the built site, so archive-2026.mjs verify
 * checks the changed files exactly as it checks the others. Setting `front` back to
 * 2026 undoes it all at the next deploy (nothing of the archive is moved).
 *
 * The field `showPrevious` (owner, 31 Dec 2026: "hide reference to 2026, don't need but
 * keep it accessible just in case"): unset or false, the 2027 pages name no 2026 address
 * (no line on / and /2027/, no 2026 places on the workbook's A-Z page), and every 2026
 * page keeps its address with <meta name="robots" content="noindex"> in its head; the
 * 2026 workbook's sitemap lists no page. `true` brings back the line and the old files.
 */
import { readFileSync } from 'node:fs';
import { gzipSync } from 'node:zlib';
import { join, dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const manifest = JSON.parse(readFileSync(join(ROOT, 'lectures', 'content', 'decks.json'), 'utf8'));
export const SITE = manifest.site.url.replace(/\/$/, '');
export const BASE = new URL(SITE + '/').pathname.replace(/\/$/, ''); // /CERN_lessons_on_data_analysis
/** The edition on the front page: 2026 until the switch. */
export const FRONT = String(manifest.front || 2026);
export const SWITCHED = FRONT !== '2026';
export const OLD = '2026';
/** Whether the 2027 pages name the 2026 edition (decks.json `showPrevious`). */
export const SHOW_OLD = manifest.showPrevious === true;
const HIDE_OLD = SWITCHED && !SHOW_OLD;

const shown = SITE.replace(/^https?:\/\//, '');
// the landing pages of 2026 (front page, all lectures): one more line under the hero's first line
// (the link styled inline as the footer's links: the archive's landing.css has no rule for it)
const LANDING_LINE = `<p class="sub">The autumn 2026 edition. The present course: <a href="${BASE}/" style="color:var(--accent);text-decoration:none;border-bottom:1px solid var(--hair)">autumn ${FRONT} &#8594;</a></p>`;
// the workbook pages of 2026: mkdocs-material's own admonition, on top of the page text
const WORKBOOK_LINE = `<div class="admonition info"><p class="admonition-title">The autumn 2026 edition</p><p>The present course: <a href="${BASE}/">autumn ${FRONT}</a>, ${shown}</p></div>`;
const ARTICLE = '<article class="md-content__inner md-typeset">';

const once = (s, marker, add, where) => {
  const i = s.indexOf(marker);
  if (i < 0 || s.indexOf(marker, i + 1) > -1) throw new Error(`edition-switch: "${marker}" not found exactly once in ${where}`);
  return s.slice(0, i + marker.length) + add + s.slice(i + marker.length);
};
const afterFirstSub = (html, where) => {
  const m = html.match(/<p class="sub">[^<]*<\/p>/);
  if (!m) throw new Error(`edition-switch: no <p class="sub"> in ${where}`);
  return html.replace(m[0], m[0] + '\n      ' + LANDING_LINE);
};

// a hidden 2026 page: out of search engines' indexes, its text unchanged; a page that
// has a robots line already (/all/, /ataskaita/) keeps its own
const NOINDEX = '\n<meta name="robots" content="noindex">';
const noindex = (s, where) => (!HIDE_OLD || /<meta name="robots"/.test(s) ? s : once(s, '<head>', NOINDEX, where));
export const noindexHtml = (buf, where) => Buffer.from(noindex(buf.toString('utf8'), where));
// the hidden 2026 workbook's sitemap: the file stays, it lists no page
const EMPTY_SITEMAP = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n</urlset>\n';

/** The 2026 front page as it stands at /2026/. */
export function page2026(archiveIndex) {
  const s = archiveIndex.toString('utf8')
    .replace('href="./assets/', 'href="../assets/').replace('src="./assets/', 'src="../assets/');
  return Buffer.from(noindex(afterFirstSub(s, '/2026/'), '/2026/'));
}

/** The 2027 list as it stands at /: /2027/index.html with its assets read from /2027/assets/. */
export function frontPage(list2027) {
  return Buffer.from(list2027.toString('utf8')
    .replace('href="./assets/', `href="./${FRONT}/assets/`).replace('src="./assets/', `src="./${FRONT}/assets/`));
}

/**
 * The bytes the archive file `rel` (path under the site, no leading slash) must have in
 * the built site. `site` is the built site, for the front page (a copy of the 2027 list).
 */
export function expected2026(rel, buf, site) {
  if (!SWITCHED) return buf;
  if (rel === 'index.html') return frontPage(readFileSync(join(site, FRONT, 'index.html')));
  if (HIDE_OLD && rel === 'workbook/sitemap.xml') return Buffer.from(EMPTY_SITEMAP);
  if (HIDE_OLD && rel === 'workbook/sitemap.xml.gz') return gzipSync(Buffer.from(EMPTY_SITEMAP), { level: 9 });
  if (!rel.endsWith('.html')) return buf;
  let s = buf.toString('utf8');
  if (rel === 'all/index.html') s = afterFirstSub(s, '/all/');
  else if (rel.startsWith('workbook/') && s.includes(ARTICLE)) s = once(s, ARTICLE, WORKBOOK_LINE, `/${rel}`);
  const out = noindex(s, `/${rel}`);
  return out === buf.toString('utf8') ? buf : Buffer.from(out);
}

/** Files the switch adds outside the archive: path → bytes. */
export function added2026(archive) {
  if (!SWITCHED) return {};
  return { [`${OLD}/index.html`]: page2026(readFileSync(join(archive, 'index.html'))) };
}
