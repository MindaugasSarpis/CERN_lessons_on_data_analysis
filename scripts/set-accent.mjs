#!/usr/bin/env node
// set-accent.mjs: set the course's accent colour in one step.
//
//   node scripts/set-accent.mjs            print the accent and where it is written
//   node scripts/set-accent.mjs '#3581f6'  write a new accent
//
// The accent is the token --accent of lectures/content/theme/styles/tokens.css
// (and --c1, the first series colour, which has its value). Every stylesheet
// reads the token. Four files cannot read a CSS variable and hold a copy:
// the Mermaid and the code themes (JavaScript objects), the landing's
// generator (a favicon and a redirect page) and the figures (committed SVGs,
// drawn by figures/src with the colour read from tokens.css). This script
// writes the token and the copies in the three source files; the figures are
// then drawn again with `figures/src/build.py` (it lists how many hold the
// old value).
import { readFileSync, writeFileSync, readdirSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = join(dirname(fileURLToPath(import.meta.url)), '..')
const tokensFile = join(root, 'lectures/content/theme/styles/tokens.css')
const copies = ['lectures/content/setup/mermaid.ts', 'lectures/content/setup/shiki.ts', 'scripts/gen-landing.mjs']
const figures = join(root, 'lectures/content/public/figures')

const tokens = readFileSync(tokensFile, 'utf8')
const now = tokens.match(/--accent:\s*(#[0-9a-fA-F]{6})\s*;/)?.[1]
if (!now) { console.error('tokens.css: no --accent: #rrggbb;'); process.exit(1) }
const bare = (hex) => hex.slice(1)
const count = (text, hex) => (text.match(new RegExp(`(#|%23)${bare(hex)}`, 'gi')) || []).length
const holders = () => readdirSync(figures).filter((f) => f.endsWith('.svg') && count(readFileSync(join(figures, f), 'utf8'), now) > 0)

const next = process.argv[2]
if (!next) {
  console.log(`accent ${now} (tokens.css: --accent, --c1)`)
  for (const f of copies) console.log(`  ${f}: ${count(readFileSync(join(root, f), 'utf8'), now)} copies`)
  console.log(`  figures: ${holders().length} SVG files hold ${now}`)
  process.exit(0)
}
if (!/^#[0-9a-fA-F]{6}$/.test(next)) { console.error(`not a colour: ${next} (use '#rrggbb')`); process.exit(1) }

const swap = (text) => text.replace(new RegExp(`(#|%23)${bare(now)}`, 'gi'), (_, lead) => lead + bare(next).toLowerCase())
writeFileSync(tokensFile, tokens
  .replace(/(--accent:\s*)#[0-9a-fA-F]{6}(\s*;)/, `$1${next.toLowerCase()}$2`)
  .replace(/(--c1:\s*)#[0-9a-fA-F]{6}(\s*;)/, `$1${next.toLowerCase()}$2`))
for (const f of copies) { const p = join(root, f); writeFileSync(p, swap(readFileSync(p, 'utf8'))) }
const left = holders()
console.log(`accent ${now} -> ${next.toLowerCase()}: tokens.css and ${copies.length} files written.`)
console.log(`${left.length} figures still hold ${now}: draw them again (figures/src/build.py).`)
