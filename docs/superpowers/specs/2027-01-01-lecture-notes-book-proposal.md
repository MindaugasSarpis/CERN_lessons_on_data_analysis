# Lecture notes as one PDF: proposal

1 January 2027, branch `r27-n1`. Plan and one sample chapter; nothing is deployed.
Sample: Chapter 8, "Uncertainty of a Measurement" (27 pages: 24 of text, exercises and solutions, plus title, contents and bibliography).

## 1. What exists

| Source | Amount | What a textbook can take from it |
|:--|:--|:--|
| 14 workbook lecture pages | 4,300 to 11,800 words each | the explanations, in full sentences, but ordered and numbered by slide |
| 14 seminar pages | 3,000 to 7,000 words each | complete scripts with their real output, one solved problem each |
| 14 decks with notes | 6,400 to 14,600 words each | the order of the argument, formula steps, 261 figures |
| `lectures/content/data2027/p1.json` to `p14.json` | 169 to 616 entries each | every number on the slides with its unit and how it was computed |
| `figures/src/pNN_figures.py` | one module per deck (Lecture 6 has two) | the figures, drawn from the data |
| glossary, bibliographies of the pages | | terms and sources |

What is missing for a textbook:

- text that can be read without the slides beside it;
- derivations written out (for Lecture 8: the Poisson distribution, adding in squares, N − 1, the weighted mean);
- worked examples with every intermediate number;
- printed figures where the deck has a live demo;
- exercises with full solutions (the pages have quiz questions);
- numbered equations, figures and tables that the text can refer to, and one bibliography.

The chapter therefore has to be written. It cannot be exported from the pages or the decks.

## 2. Form

One PDF for the course, one chapter per lecture, chapter number = lecture number. Each chapter is also a PDF of its own, for printing before a lecture. At the length of the sample the book has about 350 pages.

A split into two books (Data, Computing) was considered and dropped: the later chapters refer to the earlier ones across that line, and one file is easier to find.

Each chapter has the same parts: what it covers and what it needs, sections with derivations and worked examples on the lecture's own data, a table of its formulas, about ten exercises, solutions.

Lecture 1 is the overview lecture. Its chapter would be shorter and mostly descriptive, with the worked examples on bits, rates and data volumes.

## 3. One source for each thing

| Thing | Source | How the chapter gets it |
|:--|:--|:--|
| numbers from the data | `data2027/pN.json`, the file the deck uses | written as a key, `` {n}`michelson.mean:.1f` ``; a missing key stops the build |
| numbers inside worked examples | the raw data | `checks/NN.py` recomputes each one; a typed number in neither list stops the check |
| figures | the deck's figure module | the same function drawn for print: light colours, PDF, column width |
| figures in place of demos | the same module, list `PRINT_FIGURES` | drawn from the same data and seed as the demo |
| code | the chapter | the check runs it in order and compares the printed output |
| sources | `refs.bib` | `[@key]` |

The explanation exists twice today: in the "Lecture notes" section of the workbook page and, now, in the chapter. Recommended: when a chapter is approved, it replaces that section. The workbook page keeps the lecture plan, the machine-check records and the quiz answers, and links to the chapter.

## 4. Build

Chapter in MyST Markdown → LaTeX → LuaLaTeX. Everything is installed already: mystmd 1.15 and TeX Live 2024. The physics path builds its notes the same way, so the two can share the tools. Pandoc, Typst and Quarto are not installed and would add a second toolchain. Printing the workbook pages to PDF from a browser was rejected: no numbered equations, no references by page, and the slide-by-slide text would stay as it is.

    course book figures 8     draw the figures for print
    course book check 8       numbers, code, recomputed values
    course book pdf [8]       the whole book, or one chapter

In the sample these are `node lectures/book/tools/book.mjs figures|check|pdf`.

Where the parts belong:

| presentation_tools | this repo |
|:--|:--|
| `packages/course`: the commands, the number reader, the MyST plugin (examples, exercises, solutions, references, tables) | the chapters, `book.json`, `refs.bib` |
| `packages/style`: the LaTeX layout, the print palette (its `tokens.json` already has the light colours) | `checks/NN.py`, the figure modules |

They sit in `lectures/book/tools/` for the sample only. This repo then needs `mystmd` as a dev dependency.

## 5. Where students find it

The site is built in CI, which has no TeX. The 2026 edition is already handled as a release asset with a pinned SHA-256, and the PDF can work the same way:

1. build the PDF on the workstation and attach it to a GitHub release;
2. pin its SHA-256 in `scripts/`;
3. `build-site.mjs` fetches and checks it, and puts it at `/2027/notes/lecture-notes.pdf`, with `/2027/notes/chapter-08.pdf` and so on beside it.

Links: the 2027 front page ("Lecture notes (PDF)"), the workbook home page, each workbook lecture page (its own chapter), and the ☰ menu of the decks.

Each PDF would carry its date on the title page, so that a printed copy can be compared with the current one. The sample has only the edition.

## 6. Questions for the owner

| | Question | Recommendation |
|:--|:--|:--|
| 1 | Is the level and length of the sample right (24 pages, derivations included)? | keep; it covers what the lecture covers, plus the derivations |
| 2 | Do the solutions go into the public PDF? | yes, at the end of each chapter; graded work uses other problems |
| 3 | Does the chapter replace the "Lecture notes" section of the workbook page? | yes, otherwise two texts have to be kept equal |
| 4 | Also as web pages, from the same source? | later, after the PDF; MyST can write HTML, which was not tried here |
| 5 | Typeface: Termes (the sample, matches the figures) or Latin Modern (the physics path)? | Termes |
| 6 | Section 8.6.3 reports what Claude answered to the same question, as the slides do. Keep such sections in the book? | keep them short and dated; they age faster than the rest |
| 7 | The repo has no licence file. Under which licence are the notes published? | CC BY 4.0 for the text, unless the university asks for something else |
| 8 | Put the chapters out one by one, or the whole book at once? | one by one, each before its lecture; the book file grows |

## 7. Work for the other 13 chapters

Basis: the survey, the tools and the sample together took me about half an hour.

| Step | My time |
|:--|:--|
| move the tools into presentation_tools, with tests; release and pin | about 1 hour |
| one chapter: text, print figures, checks, reading the pages | about 15 to 25 minutes, more when the render queue is full |
| 13 chapters one after the other | 4 to 6 hours; less with several sessions in parallel |
| one reading of the whole book for consistency of terms and symbols | about 1 hour |
| links and the release step | about half an hour |

The heaviest chapters are 6 (74 figures to choose from), 9, 10 and 14 (most mathematics and demos). Chapters 3, 4, 5 and 11 have little mathematics; their worked examples are command-line sessions and programs, which the check has to run in a shell as well as in Python. That part of the tool does not exist yet.

The time the owner needs to read each chapter is not included.

Suggested order: tools first, then 7 and 9 (they share symbols with 8), then the rest in the order of the lectures.
