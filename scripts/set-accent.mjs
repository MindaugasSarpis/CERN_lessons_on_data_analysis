#!/usr/bin/env node
// set-accent.mjs: set the course's accent colour in one step.
//
//   node scripts/set-accent.mjs            print the accent and where it is written
//   node scripts/set-accent.mjs '#3786f6'  write a new accent
//   node scripts/set-accent.mjs '#59aaf8' --c4 '#7dd3fc' --c5 '#a84af1' --fn '#7dd3fc'
//                                          and, in the same step, new values
//                                          for the series colours --c4 and
//                                          --c5 and for the code colour of
//                                          functions (setup/shiki.ts)
//
// The accent is the token --accent of lectures/content/theme/styles/tokens.css
// (and --c1, the first series colour, which has its value). Every stylesheet
// reads the token. These cannot read a CSS variable and hold a copy: the
// Mermaid and the code themes (JavaScript objects), the landing's generator
// (a favicon and a redirect page), the decks' tab icon, the workbook's
// stylesheet (another build) and the figures (committed SVGs, drawn by
// figures/src with the colour read from tokens.css). This script writes the
// token and the copies in the source files; the figures are then drawn again
// (scripts/roll-accent.sh does both and runs the palette check).
import { readFileSync, writeFileSync, readdirSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'

const root = join(dirname(fileURLToPath(import.meta.url)), '..')
const tokensFile = join(root, 'lectures/content/theme/styles/tokens.css')
const copies = ['lectures/content/setup/mermaid.ts', 'lectures/content/setup/shiki.ts', 'scripts/gen-landing.mjs',
  'lectures/content/public/favicon.svg', 'lectures/workbook/docs/stylesheets/course.css']
const figures = join(root, 'lectures/content/public/figures')

const tokens = readFileSync(tokensFile, 'utf8')
const now = tokens.match(/--accent:\s*(#[0-9a-fA-F]{6})\s*;/)?.[1]
if (!now) { console.error('tokens.css: no --accent: #rrggbb;'); process.exit(1) }
const bare = (hex) => hex.slice(1)
const count = (text, hex) => (text.match(new RegExp(`(#|%23)${bare(hex)}`, 'gi')) || []).length
const holders = () => readdirSync(figures).filter((f) => f.endsWith('.svg') && count(readFileSync(join(figures, f), 'utf8'), now) > 0)

const next = process.argv[2]
const isColour = (c) => /^#[0-9a-fA-F]{6}$/.test(c || '')
const option = (name) => {
  const at = process.argv.indexOf(name)
  if (at < 0) return null
  const value = process.argv[at + 1]
  if (!isColour(value)) { console.error(`${name}: not a colour: ${value} (use '#rrggbb')`); process.exit(1) }
  return value.toLowerCase()
}
const c4 = option('--c4'), c5 = option('--c5'), fn = option('--fn')
if (!next) {
  console.log(`accent ${now} (tokens.css: --accent, --c1)`)
  for (const f of copies) console.log(`  ${f}: ${count(readFileSync(join(root, f), 'utf8'), now)} copies`)
  console.log(`  figures: ${holders().length} SVG files hold ${now}`)
  process.exit(0)
}
if (!isColour(next)) { console.error(`not a colour: ${next} (use '#rrggbb')`); process.exit(1) }

const swap = (text) => text.replace(new RegExp(`(#|%23)${bare(now)}`, 'gi'), (_, lead) => lead + bare(next).toLowerCase())
let written = tokens
  .replace(/(--accent:\s*)#[0-9a-fA-F]{6}(\s*;)/, `$1${next.toLowerCase()}$2`)
  .replace(/(--c1:\s*)#[0-9a-fA-F]{6}(\s*;)/, `$1${next.toLowerCase()}$2`)
if (c4) written = written.replace(/(--c4:\s*)#[0-9a-fA-F]{6}(\s*;)/, `$1${c4}$2`)
if (c5) written = written.replace(/(--c5:\s*)#[0-9a-fA-F]{6}(\s*;)/, `$1${c5}$2`)
writeFileSync(tokensFile, written)
for (const f of copies) { const p = join(root, f); writeFileSync(p, swap(readFileSync(p, 'utf8'))) }
if (fn) {   // after the swap: the new value may be the old accent
  const p = join(root, 'lectures/content/setup/shiki.ts'), text = readFileSync(p, 'utf8')
  if (!/const fn = '#[0-9a-fA-F]{6}'/.test(text)) { console.error("setup/shiki.ts: no const fn = '#rrggbb'"); process.exit(1) }
  writeFileSync(p, text.replace(/(const fn = ')#[0-9a-fA-F]{6}(')/, `$1${fn}$2`))
}
const left = holders()
const also = [c4 && `c4 -> ${c4}`, c5 && `c5 -> ${c5}`, fn && `code functions -> ${fn}`].filter(Boolean)
console.log(`accent ${now} -> ${next.toLowerCase()}${also.length ? ', ' + also.join(', ') : ''}: tokens.css and ${copies.length} files written.`)
console.log(`${left.length} figures hold ${now}${c4 === now.toLowerCase() ? ' (now the value of c4 too)' : ''}: draw them again (scripts/roll-accent.sh).`)
