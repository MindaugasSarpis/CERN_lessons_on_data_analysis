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
 */
import { readFileSync } from 'node:fs';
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

/** The 2026 front page as it stands at /2026/. */
export function page2026(archiveIndex) {
  const s = archiveIndex.toString('utf8')
    .replace('href="./assets/', 'href="../assets/').replace('src="./assets/', 'src="../assets/');
  return Buffer.from(afterFirstSub(s, '/2026/'));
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
  if (rel === 'all/index.html') return Buffer.from(afterFirstSub(buf.toString('utf8'), '/all/'));
  if (rel.startsWith('workbook/') && rel.endsWith('.html')) {
    const s = buf.toString('utf8');
    if (s.includes(ARTICLE)) return Buffer.from(once(s, ARTICLE, WORKBOOK_LINE, `/${rel}`));
  }
  return buf;
}

/** Files the switch adds outside the archive: path → bytes. */
export function added2026(archive) {
  if (!SWITCHED) return {};
  return { [`${OLD}/index.html`]: page2026(readFileSync(join(archive, 'index.html'))) };
}
