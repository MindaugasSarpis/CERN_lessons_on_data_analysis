#!/bin/bash
# roll-accent.sh: give the 2027 course a new accent, figures included.
#
#   render-slot scripts/roll-accent.sh '#59aaf8' --c4 '#7dd3fc' --c5 '#a84af1' --fn '#7dd3fc'
#                                       accent     and, optional: two series colours, the code colour of functions
#
# 1. scripts/set-accent.mjs writes --accent and --c1 (and --c4, --c5 when
#    given) in theme/styles/tokens.css and the copies that cannot read a CSS
#    variable; --fn is the code theme's colour of functions.
# 2. figures/src/palette_check.py must pass: the six series colours apart from
#    each other and from --warn, --ok, --dim and --fg, for normal, protan and
#    deutan readers. If it fails, everything is put back.
# 3. The 2027 figure families (pNN) are drawn again with the canonical
#    environment, and the one figure of a 2026 family that a 2027 deck shows
#    (viz_hardware_fpga.svg). The other 2026 figures keep their colours: the
#    2026 edition is served from its archive, not from this tree.
# 4. It prints what changed. Nothing is committed.
#
# Needs a clean working tree. The figure step takes a few minutes of CPU:
# run it through render-slot.
set -euo pipefail
cd "$(dirname "$0")/.."
accent=${1:?usage: scripts/roll-accent.sh '#rrggbb' [--c4 '#rrggbb'] [--c5 '#rrggbb'] [--fn '#rrggbb']}
shift
PY=${FIGURES_PYTHON:-$HOME/micromamba/envs/figures/bin/python}
FIG=lectures/content/public/figures

if [ -n "$(git status --porcelain)" ]; then echo "roll-accent: the working tree is not clean; commit or set aside first." >&2; exit 1; fi
old=$(grep -oE -- '--accent:\s*#[0-9a-fA-F]{6}' lectures/content/theme/styles/tokens.css | grep -oE '#[0-9a-fA-F]{6}')

node scripts/set-accent.mjs "$accent" "$@"

if ! "$PY" figures/src/palette_check.py > /tmp/roll-accent-palette.txt 2>&1; then
  grep -i "too close" /tmp/roll-accent-palette.txt >&2 || tail -5 /tmp/roll-accent-palette.txt >&2
  git checkout -q -- .
  echo "roll-accent: the palette check failed; nothing was changed." >&2; exit 1
fi
echo "palette check: passed"

families=$("$PY" -c "import sys; sys.path.insert(0, 'figures/src'); import build; print(','.join(f for f in build.FAMILIES if build.is_2027(f)))")
"$PY" figures/src/build.py --only "$families,hardware" > /tmp/roll-accent-figures.txt 2>&1 || { tail -20 /tmp/roll-accent-figures.txt >&2; echo "roll-accent: the figure build failed; see /tmp/roll-accent-figures.txt. The tree holds the new tokens and part of the figures: git checkout -- . puts it back." >&2; exit 1; }
tail -1 /tmp/roll-accent-figures.txt
# of the 2026 family only the figure a 2027 deck shows is kept
{ git status --porcelain -- "$FIG" | awk '{print $2}' | grep '/viz_hardware_' | grep -v '/viz_hardware_fpga\.svg$' || true; } | xargs -r git checkout -q --

changed=$(git status --porcelain -- "$FIG" | wc -l)
echo "figures changed: $changed"
echo "2027 figures that hold $old (expected only if a series colour now has that value):"
{ grep -li -- "$old" "$FIG"/viz_p[0-9]*_*.svg 2>/dev/null || true; } | wc -l
echo "bitmaps inside the changed figures (must be 0):"
{ git status --porcelain -- "$FIG" | awk '{print $2}' | xargs -r grep -l '<image' 2>/dev/null || true; } | wc -l
echo
echo "Next: look at the figures (git diff --stat), then the gates of docs/superpowers/specs/2027-darker-blue/rollout.md."
