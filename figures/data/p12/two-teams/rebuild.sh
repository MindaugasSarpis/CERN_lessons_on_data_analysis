set -e
mkdir -p results
python scripts/yearly_gistemp.py
python scripts/yearly_hadcrut.py
python scripts/baseline.py
python scripts/trend.py
python scripts/plot.py
python scripts/test_trend.py
