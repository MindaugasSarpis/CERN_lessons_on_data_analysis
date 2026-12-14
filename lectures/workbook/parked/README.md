# Parked workbook pages

Lecture and seminar pages of decks not taught in the autumn 2026 semester
(Lectures 10–12 and 14–16, and the NumPy seminar that was Seminar 9 until
1 December 2026). Outside `docs/`, so MkDocs neither builds nor links them;
kept for another course (a business school) or next year.

To bring a page back: move it into `docs/lectures/` or `docs/seminars/`
(`seminar_09_numpy.md` back to a free `seminar_NN.md`), restore its nav line
in `mkdocs.yml`, and bring its deck back as
`lectures/content/parked/decks/README.md` says. Seminars 10–12 still start
from a handed-out zip, which the course rules no longer allow: rework them
first (`docs/seminar-page-recipe.md`, rule 7).

## `data/`

Files moved out of `docs/data/` on 14 December 2026 because no slide,
workbook page, script or figure source names them, so the site no longer
serves them: the bikes, books and inbox projects, the helper files of the
old pendulum Seminars 1 and 3 (`project_files.py` and what it writes), the
HPC job scripts, the perceptron points, the Seminar 12 and workflow
scripts. A generator here reads its inputs next to itself: to rerun one,
move it back into `docs/data/` with its outputs.
