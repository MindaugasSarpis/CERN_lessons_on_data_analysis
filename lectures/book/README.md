# Lecture notes (PDF)

The course as a text to read: one chapter per lecture, typeset from Markdown. Chapter 8 is a sample.
The plan is in `docs/superpowers/specs/2027-01-01-lecture-notes-book-proposal.md`.

    export MYST=<path to the mystmd binary>          # not a dependency of this repo yet
    node lectures/book/tools/book.mjs figures 8
    node lectures/book/tools/book.mjs check 8
    node lectures/book/tools/book.mjs pdf 8          # _out/chapter-08.pdf

Needs TeX Live with LuaLaTeX and latexmk, a Python with NumPy and Matplotlib (`BOOK_PYTHON`), and the data cache of the data scripts (`COURSE2027_CACHE`).

- `book.json`: title, chapters, and for each chapter its number file, figure module, data files and check.
- `NN-name.md`: a chapter in MyST. A number from the data is written `` {n}`key[i]:+.1f` `` in text and `%{key[i]:.1f}` in a formula; the keys are those of `lectures/content/data2027/pN.json`.
- A `python` block is run in order with the others; the `text` block after it is its output.
- `checks/NN.py`: recomputes every other number of the chapter (any with a decimal point or three digits) or names its source.
- `refs.bib`: the sources.
- `tools/`: a prototype, to move to `presentation_tools`.
- `figures/`, `_build/`, `_out/` are made by the commands and not committed.
