// Writes proposal.html: the note, then every pair. node scripts/look-s2/page.mjs <out-dir>
import { readFileSync, writeFileSync, readdirSync } from 'node:fs'
import { createRequire } from 'node:module'
const require = createRequire(import.meta.url)
let MarkdownIt
try { MarkdownIt = require('markdown-it') } catch { MarkdownIt = require(require.resolve('markdown-it', { paths: [require.resolve('@slidev/cli/package.json')] })) }
const out = process.argv[2]
const md = new MarkdownIt({ html: false })
const note = md.render(readFileSync('docs/superpowers/specs/2027-look-s2/proposal.md', 'utf8'))
const order = ['L03', 'L07', 'L10', 'L02']
const files = readdirSync(`${out}/pairs`).filter((f) => f.endsWith('.png'))
const light = files.filter((f) => f.includes('-light-')).sort()
const rest = files.filter((f) => !f.includes('-light-')).sort((a, b) => order.indexOf(a.slice(0, 3)) - order.indexOf(b.slice(0, 3)) || a.localeCompare(b))
const fig = (f) => `<figure><img loading="lazy" src="pairs/${f}" alt="${f}"><figcaption>${f}</figcaption></figure>`
const html = `<!doctype html><html lang="en"><meta charset="utf-8"><title>2027 lectures: new look, proposal</title>
<style>
body{background:#0c0e11;color:#e6ebf2;font:17px/1.5 system-ui,sans-serif;margin:0}
main{max-width:1000px;margin:0 auto;padding:40px 24px}
.pairs{max-width:1900px;margin:0 auto;padding:0 24px 80px}
h1{font-size:30px}h2{font-size:21px;margin-top:36px}
table{border-collapse:collapse;margin:12px 0}td,th{border-bottom:1px solid #2a2f37;padding:6px 14px 6px 0;text-align:left;vertical-align:top}
code{background:#171a1f;padding:1px 5px;border-radius:4px;font-size:.92em}
figure{margin:0 0 34px}img{width:100%;display:block;border:1px solid #23272e}figcaption{color:#8b97a6;font-size:14px;margin-top:6px}
a{color:#7dd3fc}
</style>
<main>${note}
<p>Other files in this folder: <a href="busy-slides.md">busy-slides.md</a> (the slides that fail the gate, per lecture), <code>new/</code> (the 29 sample slides at full size), <code>pairs/</code>.</p>
</main>
<div class="pairs"><h2>Shared components, lighter (now · new · new after one press)</h2>${light.map(fig).join('')}
<h2>Lecture slides (now · new)</h2>${rest.map(fig).join('')}</div></html>`
writeFileSync(`${out}/proposal.html`, html)
console.log('wrote', `${out}/proposal.html`, files.length, 'pairs')
