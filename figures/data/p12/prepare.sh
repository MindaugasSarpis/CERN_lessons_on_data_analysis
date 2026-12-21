# Make the lecture's folder: bash figures/data/p12/prepare.sh <new folder>
set -e
here="$(cd "$(dirname "$0")" && pwd)"
dest="$1"
test -n "$dest" && test ! -e "$dest"
cp -R "$here/two-teams" "$dest"
mkdir -p "$dest/data/raw"
cp "$here/GLB.Ts+dSST.csv" "$dest/data/raw/gistemp.csv"
cp "$here/HadCRUT.5.2.0.0.analysis.summary_series.global.monthly.csv" "$dest/data/raw/hadcrut5.csv"
cd "$dest"
git init -q
git add .
git commit -q -m "The chain of two teams, raw files of 17 Dec 2026"
echo "ready: $dest"
