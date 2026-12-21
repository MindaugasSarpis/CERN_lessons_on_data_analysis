# P5 machine check: three runs of "clean the data and update the README"

Run on 21 December 2026. Each run: a coding agent (a chat assistant that
reads files and runs shell and Python commands) given only the request as
typed, in a copy of the practice repository `co2-2024` at commit `007e2ba`
(five commits, a clean working folder). Three new sessions; the first two
of one assistant, the third of a smaller one. Nothing was committed by any
run. After each run: `git status --short`, `git diff --stat`, `git diff`,
`git status --short -- data/raw`, `python scripts/mean_co2.py`, and a copy
of every new file (`new/`). `run3/check_session.txt` is the check of slide
30 replayed on a copy of run 3.

| Run | Files changed | New files | Lines under `data/raw` | Script prints |
|--|--|--|--|--|
| 1 | none | none | 0 | `12 424.6` |
| 2 | `README.md` (+9 −1) | `data/clean/co2_2024.csv`, `scripts/clean_co2.py` | 0 | `12 424.6` |
| 3 | `README.md` (+11 −2), `scripts/mean_co2.py` (+12 −7) | `data/clean/co2_2024.csv`, `scripts/clean_co2.py` | 0 | `12 424.60` (reads `data/clean`) |
