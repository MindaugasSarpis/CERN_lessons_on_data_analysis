// MyST plugin of the lecture notes.
// With BOOK_PDF set, the parts that MyST's LaTeX export drops or changes are written as LaTeX here: code, exercises and
// solutions, minus signs, references to sections, the alignment of table columns (book.mjs puts it in).
import fs from 'node:fs'

const PDF = Boolean(process.env.BOOK_PDF)
const raw = (tex) => ({ type: 'raw', lang: 'tex', tex, value: tex })
const walk = (n, f) => { f(n); (n.children ?? []).forEach((c) => walk(c, f)) }
const ESC = { '\\': '\\textbackslash{}', '~': '\\textasciitilde{}', '^': '\\textasciicircum{}' }
const esc = (s) => s.replace(/[\\~^&%#_{}$]/g, (c) => ESC[c] ?? `\\${c}`)
const words = (n) => (n.type === 'text' ? esc(n.value) : n.type === 'inlineMath' ? `$${n.value}$` : n.type === 'raw' ? n.tex.replace('\\ensuremath{-}', '−') : (n.children ?? []).map(words).join(''))

// signs in running text: a hyphen before a digit is a minus; MyST writes U+2212 as a hyphen and a thin space as nothing
const NEG = /(^|[\s([=,;:/])-(?=\.?\d)/g
function signs(n) {
  if (!n.children || n.type === 'inlineCode') return
  for (const c of n.children) if (c.type === 'text') c.value = c.value.replace(NEG, '$1−')
  if (PDF) n.children = n.children.flatMap((c) => (c.type !== 'text' ? [c] : c.value.split(/([−\u2009\u202f])/).filter(Boolean).map((s) => (s === '−' ? raw('\\ensuremath{-}') : /^[\u2009\u202f]$/.test(s) ? raw('\\,') : { ...c, value: s }))))
}

const code = (n) => raw(`\\begin{${n.lang === 'python' ? 'pycode' : 'outcode'}}\n${n.value}\n\\end{${n.lang === 'python' ? 'pycode' : 'outcode'}}\n`)

const document = (tree) => walk(tree, (n) => {
  if (n.type === 'math' && !n.label) n.enumerated = false // only an equation with a label has a number
  signs(n)
})

const project = (tree) => {
  if (!PDF) return
  const tables = []
  walk(tree, (n) => {
    if (n.type === 'table') tables.push((n.children[0]?.children ?? []).map((c, i) => ({ align: (n.align?.[i] ?? c.align ?? 'left')[0], cells: n.children.map((r) => words(r.children[i] ?? {}).replace(/\\[a-zA-Z]+/g, 'x').replace(/[\s{}$_^]/g, ' ').trim().length) })))
    if (!n.children) return
    n.children = n.children.map((c) => {
      if (c.type === 'code') return code(c)
      if (c.type === 'crossReference' && c.kind === 'heading') return raw(`Section~\\ref{${c.identifier}}`)
      if (c.type !== 'exercise' && c.type !== 'solution') return c
      const title = c.children.find((x) => x.type === 'admonitionTitle'), rest = c.children.filter((x) => x !== title)
      const own = c.label ?? c.identifier, of = own?.replace(/^sol-/, 'xr-')
      return c.type === 'exercise'
        ? { type: 'block', children: [raw(`\\begin{exercise}{${title ? words(title).replace(/^Exercise\s*/, '') : ''}}{${own}}\n`), ...rest, raw('\n\\end{exercise}\n')] }
        : { type: 'block', children: [raw(`\\begin{solution}{${of}}\n`), ...rest, raw('\n\\end{solution}\n')] }
    })
  })
  if (tables.length && process.env.BOOK_TABLES) fs.writeFileSync(process.env.BOOK_TABLES, JSON.stringify(tables))
}

export default {
  name: 'Lecture notes',
  transforms: [
    { name: 'signs', stage: 'document', plugin: () => document },
    { name: 'latex-parts', stage: 'project', plugin: () => project },
  ],
}
