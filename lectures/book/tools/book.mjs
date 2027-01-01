#!/usr/bin/env node
// The lecture notes as a PDF (prototype: the generic parts belong in presentation-course, see README.md).
//   node lectures/book/tools/book.mjs figures [8]   draw the decks' figures in print colours
//   node lectures/book/tools/book.mjs check [8]     run the code of a chapter, compare its output, recompute its numbers
//   node lectures/book/tools/book.mjs pdf [8]       _out/lecture-notes.pdf, or with a number _out/chapter-08.pdf
// MYST names the mystmd binary (default node_modules/.bin/myst), BOOK_PYTHON a Python with NumPy and Matplotlib.
import fs from 'node:fs'
import os from 'node:os'
import path from 'node:path'
import { spawnSync } from 'node:child_process'
import { fill as fillNumbers, keys as numberKeys, number } from './numbers.mjs'

const HERE = import.meta.dirname, BOOK = path.dirname(HERE), ROOT = path.resolve(BOOK, '../..'), BUILD = path.join(BOOK, '_build'), OUT = path.join(BOOK, '_out')
const book = JSON.parse(fs.readFileSync(path.join(BOOK, 'book.json'), 'utf8'))
const PYTHON = process.env.BOOK_PYTHON ?? path.join(os.homedir(), 'micromamba/envs/figures/bin/python')
const MYST = process.env.MYST ?? path.join(ROOT, 'node_modules/.bin/myst')
const CACHE = process.env.COURSE2027_CACHE ?? path.join(os.homedir(), 'claude_sessions/data-cache/course2027')
const stop = (m) => { console.error(m); process.exit(1) }
const [verb, only] = process.argv.slice(2), chapters = book.chapters.filter((c) => !only || c.n === Number(only))
if (!chapters.length) stop(`book.json has no chapter ${only}`)
const pad = (n) => String(n).padStart(2, '0')
const run = (cmd, args, opts = {}) => { const r = spawnSync(cmd, args, { encoding: 'utf8', maxBuffer: 1e8, ...opts }); if (r.error) stop(`${cmd}: ${r.error.message}`); return r }

/** The fenced code of a chapter, in order: [{ lang, text, line }] */
const fences = (md) => [...md.matchAll(/^```(python|text)\n([\s\S]*?)^```$/gm)].map((m) => ({ lang: m[1], text: m[2], line: md.slice(0, m.index).split('\n').length }))

const verbs = {
  figures() {
    const r = run(PYTHON, [path.join(ROOT, 'figures/src/build.py'), '--medium', 'print', '--only', chapters.map((c) => c.figures).join(',')]); process.stdout.write(r.stdout + r.stderr); if (r.status) process.exit(r.status)
  },
  check() {
    let faults = 0
    for (const c of chapters) {
      const md = fs.readFileSync(path.join(BOOK, c.file), 'utf8'), numbers = path.join(BOOK, c.numbers)
      // 1. every key exists
      const keys = numberKeys(md)
      for (const k of keys) try { number(numbers, k) } catch (e) { console.error(`${c.file}: ${e.message}`); faults++ }
      // 2. the chapter's Python runs as one session in a folder with its data files; each text block after it is its output
      const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'book-')), sets = JSON.parse(fs.readFileSync(numbers, 'utf8')).datasets
      for (const [name, id] of Object.entries(c.data ?? {})) fs.copyFileSync(path.join(CACHE, path.basename(numbers, '.json'), sets[id].file), path.join(dir, name))
      const all = fences(md), parts = all.map((f, i) => ({ ...f, out: all[i + 1]?.lang === 'text' ? all[i + 1].text : '' })).filter((f) => f.lang === 'python'), MARK = '\u0001next\n'
      fs.writeFileSync(path.join(dir, 'session.py'), parts.map((p) => `${p.text}print("\\u0001next")\n`).join(''))
      const r = run(PYTHON, ['session.py'], { cwd: dir }); if (r.status) { console.error(`${c.file}: ${r.stderr.trim().split('\n').slice(-3).join('\n')}`); faults++ }
      const got = r.stdout.split(MARK)
      parts.forEach((p, i) => { if ((got[i] ?? '') !== p.out) { console.error(`${c.file}:${p.line}: the code prints\n${got[i]}the page has\n${p.out}`); faults++ } })
      // 3. the chapter's own check recomputes what is typed
      let typed = ''
      if (c.check) { const k = run(PYTHON, [path.join(BOOK, c.check), path.join(BOOK, c.file), numbers, dir]); typed = k.stdout.trim(); if (k.status) { console.error(`${typed}\n${k.stderr.trim()}`); faults++ } }
      fs.rmSync(dir, { recursive: true, force: true })
      console.log(`chapter ${c.n}: ${keys.length} numbers from ${path.basename(numbers)}, ${parts.length} pieces of code run${typed ? `; ${typed.split('\n').pop()}` : ''}`)
    }
    if (faults) stop(`${faults} fault(s)`)
  },
  pdf() {
    fs.rmSync(BUILD, { recursive: true, force: true }); fs.mkdirSync(BUILD, { recursive: true }); fs.mkdirSync(OUT, { recursive: true })
    for (const c of chapters) fs.writeFileSync(path.join(BUILD, c.file), fillNumbers(fs.readFileSync(path.join(BOOK, c.file), 'utf8'), path.join(BOOK, c.numbers)))
    fs.copyFileSync(path.join(BOOK, book.bibliography), path.join(BUILD, 'main.bib'))
    fs.symlinkSync(path.join(BOOK, 'figures'), path.join(BUILD, 'figures'))
    const bodies = chapters.map((c) => {
      const id = `ch${pad(c.n)}`, tables = path.join(BUILD, `${id}.tables.json`)
      fs.writeFileSync(path.join(BUILD, 'myst.yml'), JSON.stringify({ version: 1, project: { title: book.title, plugins: [path.join(HERE, 'plugin.mjs')], bibliography: ['main.bib'], toc: chapters.map((x) => ({ file: x.file })), exports: [{ format: 'tex', template: path.join(HERE, 'template'), article: c.file, output: `_tex/${id}.tex` }] } }))
      const r = run(MYST, ['build', '--tex', '--force'], { cwd: BUILD, env: { ...process.env, BOOK_PDF: '1', BOOK_TABLES: tables } })
      const bad = (r.stdout + r.stderr).split('\n').filter((l) => /⛔|⚠|error/i.test(l)); if (bad.length) console.log(bad.join('\n')); if (r.status) stop(`MyST stopped:\n${r.stdout}${r.stderr}`)
      const align = fs.existsSync(tables) ? JSON.parse(fs.readFileSync(tables, 'utf8')) : []
      const md = fs.readFileSync(path.join(BOOK, c.file), 'utf8'), title = /^title: (.*)$/m.exec(md)[1], label = /^label: (.*)$/m.exec(md)[1]
      const body = fs.readFileSync(path.join(BUILD, `_tex/${id}.tex`), 'utf8').replace(/^% Created with jtex.*\n/, '')
        .replace(/\\begin\{table\}/g, '\\begin{table}[!htbp]').replace(/\\hline/g, '\\midrule').replace(/\{files\//g, '{_tex/files/')
        .replace(/\\begin\{tabular\}\{(?:p\{[^}]*\})+\}([\s\S]*?)\\end\{tabular\}/g, (_, rows) => table(align.shift(), rows))
        // a sentence that goes on after a formula is no new paragraph
        .replace(/(\\end\{equation\*?\})\n\n(?=[a-z$])/g, '$1\n\\noindent ')
      return `\\setcounter{chapter}{${c.n - 1}}\n\\chapter{${title}}\\label{${label}}\n${body}`
    })
    const one = only ? chapters[0] : null, name = one ? `chapter-${pad(one.n)}` : 'lecture-notes'
    const fill = { TITLE: book.title, SUBTITLE: one ? `${book.subtitle}: Chapter ${one.n}` : book.subtitle, AUTHOR: book.author, EDITION: `Edition ${book.edition}`, NOTE: `Slides, seminars and data: \\url{${book.site}}`, BIB: 'main', CHAPTERS: bodies.join('\n') }
    fs.writeFileSync(path.join(BUILD, `${name}.tex`), fs.readFileSync(path.join(HERE, 'book.tex'), 'utf8').replace(/%%([A-Z]+)%%/g, (m, k) => fill[k] ?? m))
    const r = run('latexmk', ['-lualatex', '-interaction=nonstopmode', '-halt-on-error', `${name}.tex`], { cwd: BUILD })
    if (r.status) stop(`LaTeX stopped, see ${BUILD}/${name}.log\n${(r.stdout.match(/^![\s\S]{0,600}/m) ?? [''])[0]}`)
    const log = fs.readFileSync(path.join(BUILD, `${name}.log`), 'utf8'), notes = [...new Set(log.match(/^.*(?:Missing character|undefined|Overfull \\hbox \((?:[1-9]\d|[1-9]\d\d)\.).*$/gm) ?? [])]
    fs.copyFileSync(path.join(BUILD, `${name}.pdf`), path.join(OUT, `${name}.pdf`))
    console.log(`${path.relative(process.cwd(), path.join(OUT, `${name}.pdf`))}: ${/\((\d+) pages/.exec(log)?.[1]} pages${notes.length ? `\n${notes.join('\n')}` : ', no LaTeX complaint'}`)
  },
}

/** Columns as wide as their text; when the longest cells do not fit in a line, the long columns share it (tabularx). */
function table(cols, rows) {
  const longest = cols.map((c) => Math.max(...c.cells)), total = longest.reduce((a, n) => a + n + 2, 0)
  if (total <= 88) return `\\begin{tabular}{${cols.map((c) => c.align).join('')}}${rows}\\end{tabular}`
  return `\\small\\begin{tabularx}{\\linewidth}{${cols.map((c, i) => (longest[i] > 20 ? '>{\\raggedright\\arraybackslash}X' : c.align)).join('')}}${rows}\\end{tabularx}`
}

if (!verbs[verb]) stop('usage: book.mjs figures|check|pdf [chapter]')
verbs[verb]()
