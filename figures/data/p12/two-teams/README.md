# Two teams, one question: the global temperature trend 1970–2025

Two analyses of the global mean surface temperature, GISTEMP v4 (NASA) and
HadCRUT5 (Met Office and CRU), put on one baseline (reference period
1961–1990), and a straight line fitted to each over 1970–2025.

## How to rebuild

    conda env create -f environment.yml
    conda activate two-teams
    bash rebuild.sh

`results/` is written by `rebuild.sh` and is not in Git. The last step runs
`scripts/test_trend.py` (seven tests) and stops the rebuild if one fails.

## The raw files (never edited)

| File | Address | Downloaded | Bytes | sha256 |
|--|--|--|--|--|
| `data/raw/gistemp.csv` | https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv | 17 Dec 2026 | 12 890 | `013cf13e48b738c7a15e702c780d85bcc35bb16903e3ad98e88c74850d739b6a` |
| `data/raw/hadcrut5.csv` | https://www.metoffice.gov.uk/hadobs/hadcrut5/data/HadCRUT.5.2.0.0/analysis/diagnostics/HadCRUT.5.2.0.0.analysis.summary_series.global.monthly.csv | 17 Dec 2026 | 89 673 | `0374543a368f896c2d9da3ef03630aba1f3b7126fbe6d98f164128456e4ab922` |

Both addresses serve a file that grows every month: a new download is
another file. GISTEMP: cite the GISTEMP Team (2026), GISS Surface
Temperature Analysis (GISTEMP), version 4, with the date of access, and
Lenssen et al. (2024), J. Geophys. Res. Atmos. 129, e2023JD040179.
HadCRUT5: Open Government Licence v3; Morice et al. (2021), J. Geophys.
Res. Atmos. 126, e2019JD032361.

## The chain

| Step | Reads | Writes |
|--|--|--|
| `scripts/yearly_gistemp.py` | `data/raw/gistemp.csv` | `results/gistemp.csv` |
| `scripts/yearly_hadcrut.py` | `data/raw/hadcrut5.csv` | `results/hadcrut5.csv` |
| `scripts/baseline.py` | the two yearly tables | `results/anomalies.csv` |
| `scripts/trend.py` | `results/anomalies.csv` | `results/trends.txt` |
| `scripts/plot.py` | `results/anomalies.csv`, `results/trends.txt` | `results/two_teams.svg` |
