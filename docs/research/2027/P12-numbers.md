# P12 · Reproducible Workflows and Tests: the numbers

Computed and read on 17 December 2026 for the brief
`docs/superpowers/specs/2027-briefs/P12-12-reproducible-workflows-and-tests.md`
(not edited). Every computed number below comes from the script
`figures/src/data2027/p12_12_reproducible_workflows_and_tests.py`, run as

```bash
~/micromamba/envs/figures/bin/python -I figures/src/data2027/p12_12_reproducible_workflows_and_tests.py
```

It reads every file from the cache `~/claude_sessions/data-cache/course2027/p12/`
(it downloads a missing one from its public address), checks each SHA-256
below and stops on a difference, and writes to `lectures/content/data2027/`:

| File | Size | For |
|--|--|--|
| `p12.json` | 41 kB | every number: name → value, unit, how; the datasets; the published numbers with source and quoted line |
| `p12_two_teams.json` | 11 kB | `TwoTeams`: 146 years, both series on their own baselines, HadCRUT5's annual 2.5% and 97.5% limits, the two reference means |
| `p12_tests.json` | 8 kB | `KnownAnswerTests`: the four test series, the 56 GISTEMP values on 1961–1990, the table of the planted mistakes |
| `p12_releases.json` | 1 kB | `VersionOnDate`: matplotlib-base release dates, the three lines, the three states |
| `p12_chain.json` | 1 kB | `StaleChain`: the chain of the brief (section 2) as props, with the opening save times of section 4 |
| `p12_stations.json` | 10 kB | the seminar: seven GHCN-Daily stations, yearly means 1961–2024, fits, the comparison table |
| `p12_anomalies.csv` | 7 kB | the chain's own `anomalies.csv` (full floats), to run `trend` under another Python |

Standard library only; no package was added to the `figures` env. Two runs
gave byte-identical files (SHA-256 of all seven equal). The script follows
the task's naming (`figures/src/data2027/…`, `lectures/content/data2027/`),
not the brief's header (`figures/src/p12_data.py`, `public/data/p12_*.json`);
the demo-kit build decides where the derived tables are copied.

Values in `p12.json` are full floats; the slides round them. Where the brief
gives a rounded value, the table gives the brief's rounding and the full value.

## Data sets

| Data set | Address | Licence (from the source's page) | Size | SHA-256 |
|--|--|--|--|--|
| GISTEMP v4, global land-ocean means | `https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv` | No licence statement on the page; the page asks: "please cite both this webpage and also our most recent scholarly publication about the data … be sure to include the date of access" (Wayback snapshot of 15 Dec 2026, the host did not answer on 17 Dec) | 12 890 bytes, 149 lines (title, header, 147 rows 1880–2026), 19 columns | `013cf13e48b738c7a15e702c780d85bcc35bb16903e3ad98e88c74850d739b6a` |
| HadCRUT.5.2.0.0 global monthly | `https://www.metoffice.gov.uk/hadobs/hadcrut5/data/HadCRUT.5.2.0.0/analysis/diagnostics/HadCRUT.5.2.0.0.analysis.summary_series.global.monthly.csv` | Open Government Licence v3 ("Data are available from the download page without charge under the Open Government License v3.") | 89 673 bytes, 2122 lines (header, 2121 months 1850-01 to 2026-09) | `0374543a368f896c2d9da3ef03630aba1f3b7126fbe6d98f164128456e4ab922` |
| HadCRUT.5.2.0.0 global annual | same folder, `…summary_series.global.annual.csv` | as above | 7047 bytes, 178 lines (header, 177 years 1850–2026) | `ef11ff5df760d5b80a80704379c055e0870e3a4d65aa1b840417ad514ead597c` |
| HadCRUT.5.0.2.0 global monthly (last month only) | `…/HadCRUT.5.0.2.0/analysis/diagnostics/HadCRUT.5.0.2.0.analysis.summary_series.global.monthly.csv` | as above | 88 951 bytes | `75673adde85c4a3a52c8bd987d4ff643c6fc4fc3174a6168ace10dc1b5a70a99` |
| HadCRUT.5.1.0.0 global monthly (last month only) | `…/HadCRUT.5.1.0.0/…/HadCRUT.5.1.0.0.analysis.summary_series.global.monthly.csv` | as above | 89 575 bytes | `1cb8d36b1cf0a210a45476477e61c855555e0413f72f75dbc70b5d0c04ebacca` |
| GHCN-Daily, Reykjavík `IC000004030` | `https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/IC000004030.csv` | Not read today; the 2026 seminar page records "free for research and education (WMO Resolution 40); cite Menne et al. 2012, doi:10.7289/V5D21VHZ" | 3 696 725 bytes | `14eaf892502546d93c9c97461c709eec7244910d20507b57f3eabc03f91b7b92` |
| GHCN-Daily, Helsinki `FIE00142080` | same pattern | as above | 4 042 153 bytes | `ad4ece4b95fea2d66b4e2e86bd0fb6d7366db0393018662b49a458c9728b9274` |
| GHCN-Daily, Tallinn `EN000026038` | same pattern | as above | 3 982 383 bytes | `b85c6148c5612e0cd23562d85914f57bd2d03b363be40edf7c8fc9dd756b534f` |
| GHCN-Daily, Liepāja `LG000026406` | same pattern | as above | 5 618 532 bytes | `ba313ff643ad5fe160c2cd101155895abbb928c2c5c76195ca685ccfa776473d` |
| GHCN-Daily, Kaunas `LH000026629` | same pattern | as above | 4 810 808 bytes | `27b2f140c8385c2d7e8cb27aef1f76b8159402bacb6eb96caaab90bff92751b4` |
| GHCN-Daily, Vilnius `LH000026730` | same pattern | as above | 6 119 696 bytes | `961626c02edd138f946dfa6dca0baee8e3919250fe588d421072fc6472fe8071` |
| GHCN-Daily, Warsaw `PLM00012375` | same pattern | as above | 2 678 522 bytes | `aaacc889dec4bd0de8b8e66e3532466919b94dd5408348799e1a95a56cc962e8` |
| conda-forge `matplotlib-base` file list | `https://api.anaconda.org/package/conda-forge/matplotlib-base/files` | metadata (package licence: PSF-based) | 7 988 919 bytes, 3337 files | `133d4a2e8c2fdaa81d9f7f82a11c2243b2a044e450d054d8679e1547604b6c6a` |
| conda-forge `python` file list | `https://api.anaconda.org/package/conda-forge/python/files` | metadata | 9 593 828 bytes, 4850 files | `01226bc75d329d4d530e88b752d4420c6b78d38315eb6bdc1e804a814776dd43` |
| bioconda `snakemake-minimal` file list | `https://api.anaconda.org/package/bioconda/snakemake-minimal/files` | metadata | 942 686 bytes, 392 files | `f13991f1e6dd9d9189ade6bf5c5923424af68a834e5392044becad2997baa735` |
| conda-forge `graphviz` file list | `https://api.anaconda.org/package/conda-forge/graphviz/files` | metadata | 1 018 517 bytes, 394 files | `d6ca04345eb6d2d6bb951b88e5a90a1fd0b7c4dfbf9118346cd5e6fb72beb7df` |
| Dry-run solves, `python=3.14 matplotlib-base=3.11`, conda-forge only | made by `CONDA_OVERRIDE_OSX=14.0 micromamba create --dry-run --json -y -n p12solvetest --override-channels -c conda-forge --platform <p> "python=3.14" "matplotlib-base=3.11"` (micromamba 2.3.3), the flags of `figures/src/lasting.py` | – | linux-64 98 482, osx-arm64 147 192, osx-64 146 434, win-64 156 175 bytes | linux-64 `b4b87fe802530f0eeef93c063e22f4a7e554c72b4be810a43cb6058a4a6e02d4`; osx-arm64 `95b5a4daac3515936e40df70eafc71f4d47e03e12ee5ca76b7a19a08a553ed7a`; osx-64 `db8b522702312b8860c7d9e091cae02f4d8a1b5fa41387f5c7290e3dcb74a4d1`; win-64 `137909c9a2582c38b19063443494e66da9a8850a5996fdb68980fcda6aaf794a` |

Notes on the downloads:

- **GISTEMP.** `data.giss.nasa.gov` refused every connection on 17 Dec 2026
  (three tries, ports 443 and 80; `www.giss.nasa.gov` also refused). The
  copy in the cache is the Wayback Machine's snapshot of 13 Dec 2026, 06:04
  UTC (`https://web.archive.org/web/20261213060403id_/https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv`),
  byte-identical to the copy downloaded from the address itself at 00:47 on
  17 Dec 2026 (`/tmp/p12data/gistemp/`, the brief's copy). The script tries
  the address first and the snapshot second. The brief's step 0 (commit the
  three files under `figures/data/p12/`) was not done here: the task says
  nothing large is committed and the three files stay in the cache; the
  owner's call (12.9 + 89.7 + 7.0 kB, each under 200 kB).
- **HadCRUT5.** Both 5.2.0.0 files downloaded today from their addresses
  have the brief's checksums.
- **GHCN-Daily and the conda lists** change daily; their checksums are those
  of today's copies. A later download will differ and the script stops:
  delete the file from the cache to refetch, then update `FILES`/`STATIONS`
  and re-read the numbers. The seminar's fits use complete years to 2024
  and should not move.
- All three temperature files: ASCII, LF only (computed).

## The numbers

"Brief" = what the brief says; ✔ = agrees after the brief's rounding.

### The files (slides 3, 9, 10, 11; 1.1)

| Name in `p12.json` | Value | Unit | How | Brief |
|--|--|--|--|--|
| `gistemp_lines`, `gistemp_rows`, `gistemp_columns` | 149, 147, 19 | | lines; data rows 1880–2026; header fields | ✔ |
| `gistemp_title` | `Land-Ocean: Global Means` | | line 1 | ✔ |
| `gistemp_bytes` | 12 890 | bytes | | ✔ |
| `gistemp_star_cells` | 4: 1880 D-N, 1880 DJF, 2026 Dec, 2026 J-D | cells | cells equal to `***` | ✔ |
| `gistemp_years_kept`, `gistemp_years_dropped` | 146 (1880–2025); [2026] | years | J-D not `***` | ✔ |
| `gistemp_last_month` | 2026-11 | | last month with a value | ✔ ("GISTEMP in November 2026") |
| `gistemp_row_2024` | `2024,1.25,1.43,1.39,1.32,1.16,1.23,1.20,1.30,1.21,1.34,1.29,1.26,1.28,1.29,1.35,1.29,1.24,1.28` | | verbatim | ✔ |
| `hadcrut_lines`, `hadcrut_months` | 2122, 2121 (1850-01 to 2026-09) | | | ✔ |
| `hadcrut_bytes` | 89 673 | bytes | | ✔ |
| `hadcrut_header` | `Time,Anomaly (deg C),Lower confidence limit (2.5%),Upper confidence limit (97.5%)` | | verbatim | ✔ (4 columns) |
| `hadcrut_years_read`, `hadcrut_years_kept`, `hadcrut_years_dropped` | 177; 176 (1850–2025); 2026 with 9 months | | grouped by year, 12 months needed | ✔ |
| `hadcrut_row_2024_12` | `2024-12,1.1313747,1.0743006,1.1884487` | | verbatim | ✔ |
| `hadcrut_annual_lines`, `_bytes`, `_years` | 178, 7047, 177 (1850–2026) | | | ✔ |
| `hadcrut_annual_2026` | 1.1261083 (1.13) | °C | annual file, 2026 | ✔ |
| `hadcrut_annual_vs_chain_max_diff` | 4.08 × 10⁻⁸ | °C | max \|annual − mean of 12 months\|, 1880–2025; asserted < 10⁻⁶ | ✔ ("within 4 × 10⁻⁸") |
| `hadcrut_annual_limits_asymmetry_max` | 2.0 × 10⁻⁷ | °C | the annual limits are symmetric about the value to 7 digits | (new) |
| `hadcrut_5020_last_month`, `hadcrut_5100_last_month` | 2025-02, 2026-07 | | last row of each version | ✔ |
| `years_in_both` | 146 (1880–2025) | years | | ✔ |
| `rowsum_cells`, `rowsum_sum`, `rowsum_checksum` | 38, 1865, 73 | | bytes of the HadCRUT row + LF; sum; sum mod 256 | ✔ |
| `rowsum_hex` | `32 30 32 34 2D 31 32 2C … 38 37 0A` | | full list in the JSON | ✔ |
| `rowsum_changed_sum`, `rowsum_changed_checksum` | 1866, 74 | | last digit 7 → 8 | ✔ |

### Baselines and the two teams (slides 13–15, 33–34, 51; `TwoTeams`)

| Name | Value | Unit | How | Brief |
|--|--|--|--|--|
| `gistemp_sum_1961_1990` | 2.99 | °C | sum of 30 J-D values | ✔ |
| `gistemp_mean_1961_1990` | 0.0996667 (0.0997; 0.100) | °C | ÷ 30 | ✔ |
| `hadcrut_mean_1961_1990` | 0.0079907 (0.0080; 0.008) | °C | mean of the 30 yearly means | ✔ |
| `gistemp_mean_1951_1980` | 0.000333 (0.0003) | °C | its own reference period | ✔ |
| `gistemp_2024_own`, `hadcrut_2024_own` | 1.28, 1.187449 | °C | | ✔ |
| `diff_2024_own` | 0.0926 (0.09) | °C | GISTEMP − HadCRUT5 | ✔ |
| `gistemp_2024_1961_1990`, `hadcrut_2024_1961_1990` | 1.180333, 1.179458 | °C | each minus its mean 1961–1990 | ✔ (1.180, 1.179) |
| `diff_2024_1961_1990` | 0.000875 (0.001; 0.00) | °C | | ✔ |
| `gistemp_2025_own`, `hadcrut_2025_own` | 1.19, 1.073217 | °C | | ✔ (1.07) |
| `diff_2025_own` | 0.1168 (0.12) | °C | | ✔ |
| `gistemp_2025_1961_1990`, `hadcrut_2025_1961_1990` | 1.090333, 1.065226 | °C | | ✔ (1.09, 1.07) |
| `diff_2025_1961_1990` | 0.0251 (0.03) | °C | | ✔ |
| `mean_diff_own` → `mean_diff_1961_1990` | +0.08283 → −0.00885 | °C | mean of GISTEMP − HadCRUT5, 146 years | ✔ (0.083 higher → 0.009 lower) |
| `mean_abs_diff_own` → `_1961_1990` | 0.08635 → 0.03897 | °C | mean of the size | ✔ (0.086 → 0.039) |
| `years_within_005_own` → `_1961_1990` | 27 → 104 | of 146 | \|d\| ≤ 0.05 | ✔ |
| `largest_diff_own` → `_1961_1990` | 0.2276 (1892) → −0.1505 (1937) | °C | largest \|d\| | ✔ (0.23, 0.15) |
| `band_halfwidth_1880`, `_1950`, `_2024` | 0.12258, 0.09998, 0.04227 | °C | (upper − lower) ÷ 2, annual file | ✔ (0.123, 0.100, 0.042) |
| `band_halfwidth_from_monthly_1880`, `_1950`, `_2024` | 0.20515, 0.14268, 0.05727 | °C | from the yearly means of the monthly limits (not used) | ✔ (0.205, 0.143, 0.057) |
| `years_inside_band_own` → `_1961_1990` | 50 → 128 | of 146 | \|d\| ≤ half-width of that year | ✔ |

### Trends 1970–2025 (slides 4, 15, 16, 36, 52; `trends.txt`)

| Name | Value | Unit | How | Brief |
|--|--|--|--|--|
| `trend_years` | 56 | years | 1970–2025 | ✔ |
| `trend_gistemp` ± `trend_gistemp_se` | 0.2020745 ± 0.0087092 | °C per decade | least squares, slope × 10; se = scatter ÷ √Σ(x − x̄)² × 10 | ✔ (+0.2021 ± 0.0087) |
| `trend_gistemp_scatter` | 0.10534 | °C | √(Σ miss² ÷ (n − 2)) | ✔ (0.105) |
| `trend_hadcrut` ± `trend_hadcrut_se` | 0.2067126 ± 0.0085794 | °C per decade | same | ✔ (+0.2067 ± 0.0086) |
| `trend_hadcrut_scatter` | 0.10377 | °C | | ✔ (0.104) |
| `line_gistemp_1970`, `line_gistemp_2025` | −0.17198, +0.93943 | °C | fitted line | ✔ (−0.172, +0.939) |
| `line_hadcrut_1970`, `line_hadcrut_2025` | −0.16964, +0.96728 | °C | | ✔ (−0.170, +0.967) |
| `rise_gistemp_1970_2025`, `rise_hadcrut_1970_2025` | 1.1114, 1.1369 | °C | slope × 55 years | ✔ (1.11, 1.14) |
| `gistemp_largest_miss_above` | +0.2611 (2024) | °C | point − line | ✔ (+0.26, 2024) |
| `gistemp_largest_miss_below` | −0.1625 (**1993**); 1992 is next, −0.1520 | °C | | ✘ brief: −0.15 (1992) |
| `trend_difference` | 0.0046381 | °C per decade | HadCRUT5 − GISTEMP | ✔ (0.0046) |
| `trend_difference_percent` | 2.30 | % | ÷ GISTEMP's trend | ✔ (2%) |
| `trend_of_yearly_difference` ± se, scatter | 0.0046381 ± 0.0016181; 0.01957 | °C per decade; °C | line fitted to HadCRUT5 − GISTEMP | ✔ (0.0046 ± 0.0016; 0.020) |
| `trend_gistemp_own_baseline`, `trend_hadcrut_own_baseline` | 0.2020745044429255, 0.20671259371439393 | °C per decade | the same fits before the move | ✔ unchanged (see "Disagrees": no digit moved here) |
| `trend_hadcrut` (Python ≥ 3.12) vs `trend_hadcrut_311` | 0.20671259371439393 vs 0.20671259371439402 | °C per decade | `sum` with Neumaier vs left to right | slide 36's *to compute*: two numbers that differ in the last digits; both write 0.2067 |
| `trend_gistemp` vs `trend_gistemp_311` | 0.2020745044429255 both | °C per decade | | (GISTEMP's does not move) |
| `trends_txt` | the seven lines of the brief's section 2, character for character | | formatted from the numbers above | ✔ |

The last digits depend on the order of the arithmetic in `trend`, not only on
the Python version: the same table (`p12_anomalies.csv`) through a `trend`
written `10 * sxy / sxx` gives HadCRUT5 0.20671259371439396 on Python 3.12.12,
3.13.9, 3.14.4 and 3.15.2, and 0.20671259371439402 on Python 3.11.18 (each
interpreter run on 17 Dec 2026 from the workstation's micromamba envs). The
chain's own `trend.py` fixes which pair slide 36 shows.

### Tests and floats (slides 23–32, 36; For the Curious 2–3; `KnownAnswerTests`)

| Name | Value | Unit | How | Brief |
|--|--|--|--|--|
| `four_values` | 0.85, 0.89, 1.17, 1.28 | °C | GISTEMP J-D 2021–2024 | ✔ |
| `four_sum_312plus`, `four_mean_312plus` | 4.1899999999999995, 1.0474999999999999 | °C | `sum` on Python ≥ 3.12 | ✔ |
| `four_sum_311`, `four_mean_311` | 4.19, 1.0475 | °C | left-to-right sum | ✔ (3.11.18) |
| checked by running each interpreter | 3.11.18: `4.19 1.0475 True`; 3.12.12, 3.13.9, 3.14.4, 3.15.2: `4.1899999999999995 1.0474999999999999 False` | | `sum(four)`, `/4`, `== 1.0475` | ✔ (3.12 to 3.15) |
| `four_mean_minus_10475` | 2.220446049250313 × 10⁻¹⁶ | °C | abs(mean − 1.0475) | ✔ |
| `tolerance_over_rounding` | 4 503 600 | | 10⁻⁹ ÷ 2.22 × 10⁻¹⁶ | ✔ (4.5 million) |
| `four_mean_nminus1`, `four_mean_nminus1_error` | 1.39667, 0.34917 | °C | ÷ (N − 1); its distance from 1.0475 | ✔ (1.3967, 0.35) |
| `stored_085` | 0.84999999999999997780 | | `Decimal(0.85)` | ✔ |
| `four_exact_sum_of_stored` | 4.1899999999999999467093… | | exact sum of the four stored values | ✔ (4.189 999 999 999 999 946 7…) |
| `four_dist_419`, `four_dist_419m` | 4.44 × 10⁻¹⁶, 4.44 × 10⁻¹⁶ | | distances of 4.19 and 4.1899999999999995 from it | ✔ |
| `trend_of_line` | `0.2` | °C per decade | `repr(trend(years, [0.02 * (y − 1970) …]))` on 1970–2025 | ✔ (prints 0.2 with this `trend`; re-check with the chain's own) |
| `kat_no_mistake` | T1 0.2, T2 0.0, T3 0.2, T4 0.2; 4 of 4; GISTEMP 0.20207 | °C per decade | tolerance 10⁻⁹ | ✔ |
| `kat_per_year_not_per_decade` | 0.02, 0.0, 0.02, 0.02; 1 of 4; 0.020207 | | | ✔ |
| `kat_no_constant_term` | 0.2, 0.13514, 0.22703, 0.2; 2 of 4; 0.15559 | | line through 0 at 1970 | ✔ (0.135, 0.227, 0.1556) |
| `kat_no_constant_on_nasa_baseline` | 0.18253 | | the same on GISTEMP's own baseline | ✔ (0.1825) |
| `kat_position_used_as_the_year` | 0.2, 0.0, 0.2, 0.20541; 3 of 4; 0.20207 | | index 0..n−1 as x | ✔ (0.205) |
| `kat_first_and_last_year_only` | 0.2, 0.0, 0.2, 0.2; 4 of 4; 0.21091 | | (last − first) ÷ 5.5 | ✔ (0.2109) |
| `first_last_gistemp_values` | 1970 −0.06967, 2025 1.09033 | °C | on 1961–1990 | ✔ (−0.070, 1.090) |
| `first_last_hadcrut` | 0.21138 | °C per decade | | ✔ (0.2114) |
| `first_last_se` | 0.027086 | °C per decade | 0.10534 × √2 ÷ 5.5 | ✔ (± 0.027) |
| `planted_star_gistemp_rows`, `planted_star_anomalies_rows` | 147, 146 | rows | `***` of 2026 read as 0.0 | ✔ |
| `planted_star_trend` | 0.2020745 | °C per decade | 2026 is outside 1970–2025 | ✔ (0.2021) |
| `planted_star_gistemp_1970_2026` | 0.18285 | °C per decade | GISTEMP alone 1970–2026 with 0.0 | ✔ (0.183, on no slide) |

### The room's table (slide 6)

| Name | Value | Unit | How | Brief |
|--|--|--|--|--|
| `room_row` | 1.24, 1.44, 1.39, 1.54, 1.72, `***` | °C | GISTEMP Jul–Dec 2026 | ✔ |
| `room_sum`, `room_div5`, `room_div6` | 7.33, 1.466, 1.22167 | °C | exact decimal sums | ✔ (1.47, 1.22) |
| `y2026_months`, `y2026_sum` | 11, 14.40 | | | ✔ |
| `y2026_div11`, `y2026_div12` | 1.30909, 1.20 | °C | | ✔ (1.31, 1.20) |
| `y2026_DN`, `y2026_JD` | 1.29, `***` | °C | NASA's own columns | ✔ |

### Environments (slides 37–40; `VersionOnDate`)

| Name | Value | How | Brief |
|--|--|--|--|
| `mpl_releases_since_3_10` | 3.10.0 2024-12-16 · 3.10.1 2025-02-28 · 3.10.3 2025-05-09 · 3.10.5 2025-07-31 · 3.10.6 2025-09-02 · 3.10.7 2025-10-15 · **3.10.8 2025-11-13 · 3.10.9 2026-04-24 · 3.11.0 2026-06-16 · 3.11.1 2026-07-20 · 3.11.2 2026-09-17** | first upload (UTC date) of a file with the label `main`, final versions | ✔ all five |
| `version_on_date` 2025-12-01 | 3.10.8, 3.10.8, 3.10.8 | newest allowed release uploaded by that day; lines `- matplotlib-base`, `=3.10`, `=3.10.8` | ✔ |
| `version_on_date` 2026-04-30 | 3.10.9, 3.10.9, 3.10.8 | | ✔ |
| `version_on_date` 2026-12-17 | 3.11.2, 3.10.9, 3.10.8 | | ✔ |
| `python_newest_3_14`, `python_newest_3_15` | 3.14.11 (2026-12-09), 3.15.3 (2026-12-13) | conda-forge python files | ✔ |
| `packages_python314_mpl311` | osx-arm64 80, osx-64 80, win-64 80, linux-64 86 | distinct package names in the dry-run solve's LINK list | slide 37's *to compute* ("N on macOS, N on Windows, N on Linux") |
| `packages_python314_mpl311_versions` | python 3.14.11, matplotlib-base 3.11.2, numpy 2.5.5 on all four | | ✔ (slide 40's `matplotlib-base=3.11.2`) |

### The seminar (section 7)

| Name | Value | How | Brief / 2026 page |
|--|--|--|--|
| `snakemake_minimal_newest`, `graphviz_newest` | 9.27.2 (bioconda), 14.1.2 (conda-forge) | newest `main` upload | ✔ |
| `seminar_complete_1991_2024` | true for all seven | ≥ 350 days of TAVG every year 1991–2024 | ✔ |
| `seminar_fits` 1991–2024 | Reykjavík +0.29 ± 0.09, Helsinki +0.46 ± 0.12, Tallinn +0.56 ± 0.12, Liepāja +0.46 ± 0.12, Kaunas +0.58 ± 0.12, **Vilnius +0.55 ± 0.11**, Warsaw +0.81 ± 0.12 °C per decade, 34 years each | the 2026 page's `yearly.py` + `fit.py` in plain Python (yearly mean of TAVG ÷ 10 with ≥ 350 days, rounded to 3 decimals; least squares; ± from the scatter; × 10; 2 decimals) | ✔ (Vilnius 0.55) |
| `seminar_fits` 1961–1990 | Reykjavík 0.20 ± 0.30 (16 years), Helsinki 0.06 ± 0.32 (20), Tallinn 0.19 ± 0.22 (30), Liepāja 0.29 ± 0.21 (30), Kaunas 0.18 ± 0.21 (30), Vilnius 0.14 ± 0.21 (30), Warsaw 0.29 ± 0.24 (21) | same | ✔ (2026 page) |
| `seminar_compare` (difference, ±, ratio) | Helsinki 0.40, 0.34, 1.17 · Kaunas 0.40, 0.24, 1.65 · Liepāja 0.17, 0.24, 0.70 · Reykjavík 0.09, 0.31, 0.29 · Tallinn 0.37, 0.25, 1.48 · Vilnius 0.41, 0.24, 1.73 · Warsaw 0.52, 0.27, 1.94 | `compare.py`: after − before of the rounded slopes; √(e₁² + e₂²) | ✔ (2026 page) |
| `seminar_vilnius_by_hand` | 0.41 ± 0.24 | 0.55 − 0.14; √(0.21² + 0.11²) | ✔ |
| `seminar_correlations_1961_2024` | Vilnius–Kaunas 0.98, Helsinki–Warsaw 0.87, Vilnius–Reykjavík 0.23 | Pearson r of the yearly means, years in both | ✔ (2026 page) |
| `seminar_test_known_answer` | `0.2` | the fit on a series rising 0.20 °C per decade, 1991–2024 | ✔ |
| Example 1's printed numbers | 0.2021 and 0.2067; offsets 0.100 and 0.008 | the lecture's numbers (pandas `skiprows=1`, `na_values="***"` gives the same table) | ✔ |

## Published numbers (opened on 17 December 2026)

Each is in `p12.json` under `published` with its address and the quoted line.

| Fact | Value | Source | Quoted line |
|--|--|--|--|
| HadCRUT5 version | HadCRUT.5.2.0.0, 18 Sep 2026 | metoffice.gov.uk/hadobs/hadcrut5/ | "Data set version updated to HadCRUT.5.2.0.0 on 18/09/2026" |
| HadCRUT5 reference period | 1961–1990 | same | "… global historical surface temperature anomalies relative to a 1961-1990 reference period." |
| HadCRUT5 licence | OGL v3 | same | "Data are available from the download page without charge under the Open Government License v3." The terms page adds the required acknowledgement: "HadCRUT.[version number] data were obtained from http://www.metoffice.gov.uk/hadobs/hadcrut5 on [date downloaded] and are © British Crown Copyright, Met Office [year of first publication], provided under an Open Government License" |
| HadCRUT5 citation | Morice et al. (2021), JGR Atmospheres 126, e2019JD032361, doi:10.1029/2019JD032361 | same | "Morice, C. P., Kennedy, J. J., … (2021). An updated assessment of near-surface temperature change from 1850: the HadCRUT5 data set. Journal of Geophysical Research: Atmospheres, 126, e2019JD032361. https://doi.org/10.1029/2019JD032361" |
| HadCRUT5 inputs | CRUTEM5, HadSST4 | same | "The gridded data are a blend of the CRUTEM5 land-surface air temperature dataset and the HadSST4 sea-surface temperature (SST) dataset." |
| GISTEMP base period | 1951–1980 | GLB.Ts+dSST.txt, Wayback 13 Dec 2026 | "GLOBAL Land-Ocean Temperature Index in 0.01 degrees Celsius   base period: 1951-1980" |
| GISTEMP missing mark | `***` (`*****` in the .txt) = missing | same | "Notes: 1950 DJF = Dec 1949 - Feb 1950 ;  ***** = missing" |
| GISTEMP inputs, updates | GHCN v4, ERSST v5; about the 10th of each month | data.giss.nasa.gov/gistemp/, Wayback 15 Dec 2026 | "Graphs and tables are updated about the 10th of every month using current data files from NOAA GHCN v4 (meteorological stations) and ERSST v5 (ocean areas)" |
| GISTEMP citation | GISTEMP Team, 2026; Lenssen et al. 2024, JGR Atmos. 129, e2023JD040179 | same | "GISTEMP Team, 2026: GISS Surface Temperature Analysis (GISTEMP), version 4. … Lenssen, N., G.A. Schmidt, M. Hendrickson, P. Jacobs, M. Menne, and R. Ruedy, 2024: A GISTEMPv4 observational uncertainty ensemble. J. Geophys. Res. Atmos., 129, no. 17, e2023JD040179, doi:10.1029/2023JD040179." |
| GISTEMP source code | published | same | the page's link list: "Analysis Source Code (v4)" |
| GISTEMP on base periods | trends do not depend on it | GISTEMP FAQ, Wayback 4 Dec 2026 | "This base period is specific to GISS, not universal. But note that trends do not depend on the choice of the base period" |
| Python 3.12 `sum` | Neumaier summation | docs.python.org/3/whatsnew/3.12.html | "sum() now uses Neumaier summation to improve accuracy and commutativity when summing floats or mixed ints and floats." |
| Pyodide's Python | 3.12.1 (since 0.26.0) | pyodide.org changelog | "Version 0.26.0 # May 27, 2024 … Upgraded Python to v3.12.1" |
| The quote of slide 2 | Buckheit and Donoho (1995), after Claerbout | Stanford copy of "WaveLab and Reproducible Research" | "we can distill Claerbout's insight into a slogan: An article about computational science in a scientific publication is not the scholarship itself, it is merely advertising of the scholarship." |
| Pinatubo | 15 June 1991; about 0.5 °C cooler, 1991 through 1993 | pubs.usgs.gov/fs/1997/fs113-97/ | "occurred at Mount Pinatubo in the Philippines on June 15, 1991 … caused global temperatures to drop temporarily (1991 through 1993) by about 1°F (0.5°C)." |
| ATLAS case (slide 44) | ATL-PHYS-PUB-2019-032 (2019); original search ATLAS-CONF-2018-039 (25 Jul 2018, 79.8 fb⁻¹); dark Higgs → bb; mediator excluded up to 3.2 TeV for m_χ = 200 GeV | INSPIRE records 1795215 and 1684000 (CDS refused a script: a bot check) | "The reinterpretation of a search for dark matter produced in association with a Higgs boson decaying to b-quarks performed with RECAST … integrated with the wider CERN Analysis Preservation efforts. The reinterpretation targets a model predicting dark matter production in association with a hypothetical dark Higgs boson decaying into b-quarks …" |
| REANA engines | CWL, Serial, Snakemake, Yadage | docs.reana.io | "Supported workflow engines CWL Serial Snakemake Yadage" |
| Zenodo and CERN | launched May 2013 by CERN | about.zenodo.org | "CERN, an OpenAIRE partner and pioneer in open source, open access and open data, provided this capability and Zenodo was launched in May 2013." |
| Zenodo versions | each version its own identifier | help.zenodo.org/docs/deposit/manage-versions/ | "a completely new record with separate metadata, files and persistent identifier" (the page does not say "DOI") |
| FAIR | Wilkinson et al., Scientific Data 3, 160018 (2016) | nature.com/articles/sdata201618 | "Scientific Data volume 3, Article number: 160018 (2016)" |
| The Turing Way | four definitions | book.the-turing-way.org, "Definitions" | "Reproducible: A result is reproducible when the same analysis steps performed on the same dataset consistently produces the same answer. Replicable: … the same analysis performed on different datasets produces qualitatively similar answers. Robust: … the same dataset is subjected to different analysis workflows … Generalisable: Combining replicable and robust findings allow us to form generalisable results." |
| GDPR Art. 4 | personal data | gdpr-info.eu/art-4-gdpr/ | "'personal data' means any information relating to an identified or identifiable natural person ('data subject')" |
| Sweeney, Golle | 87% (1990 census), 63% (2000 census) | crypto.stanford.edu/~pgolle/papers/census.html | "According to a famous study [Swe00] of the 1990 census data, 87% of the US population can be uniquely identified by gender, ZIP code and full date of birth." … "(63% of the US population)" |
| Netflix | 100 480 507 ratings, 480 189 subscribers, Dec 1999–Dec 2005 | arXiv cs/0610105 (Narayanan and Shmatikov) | "Netflix publicly released a dataset containing 100,480,507 movie ratings, created by 480,189 Netflix subscribers between December 1999 and December 2005." |
| Science Europe DMP | six core requirements | Science Europe, Practical Guide (extended edition), PDF | "1. Data description and collection or re-use of existing data 2. Documentation and data quality 3. Storage and backup during the research process 4. Legal and ethical requirements, codes of conduct 5. Data sharing and long-term preservation 6. Data management responsibilities and resources" |
| National Academies 2019 | *Reproducibility and Replicability in Science*, doi:10.17226/25303 | UNVERIFIED wording: nap.nationalacademies.org answered 403 to a script and a fetch | a search summary gave "obtaining consistent computational results using the same input data, computational steps, methods, code, and conditions of analysis" |

## Disagrees with the brief

1. **Largest miss below GISTEMP's line (slide 16, 1.1, section 3).** The
   brief: −0.15 °C in 1992. Computed: the most negative miss is **1993,
   −0.162 °C**; 1992 is second, −0.152 °C. Slide 16's figure, its `FS`
   caption and the note's Pinatubo line should name 1993 (−0.16), or say
   "1992 and 1993". The USGS page puts the cooling at "1991 through 1993",
   so the `**If asked:**` line holds for either year.
2. **"The 16th digit of HadCRUT5's moves" with the baseline (1.1, row
   "The trend before and after the move").** Computed: before and after
   the move both trends are identical to every digit
   (0.2020745044429255; 0.20671259371439393) in this script's `trend`.
   Whether a last digit moves depends on how `trend` orders its
   arithmetic; the four-digit statement on the slides ("unchanged") holds
   either way.
3. **Slide 36's "all digits" row.** The brief quotes 0.20671259375290496 |
   0.206712593752905 from the annual file. On the chain's own table the pair
   is 0.20671259371439402 (Python 3.11) against 0.20671259371439393 (this
   script's `trend`, Python ≥ 3.12) or 0.20671259371439396 (a `trend`
   written `10 * sxy / sxx`, Python 3.12–3.15). The slide takes the pair
   the chain's own `trend.py` prints.
4. **GISTEMP's licence (1.1).** The brief's "a US government work, free to
   use with the citation" is not in the page's own words: the page of 15
   Dec 2026 (Wayback) states no licence; it asks for the citation of the
   page with the access date and of Lenssen et al. (2024), and puts its
   graphics under "NASA Image and Media guidance". Lenssen et al. resolves
   as 2024, J. Geophys. Res. Atmos. 129, e2023JD040179 (the brief left the
   year open).
5. **Netflix (slide 48).** The brief: "100 million film ratings". The paper:
   100 480 507 ratings by 480 189 subscribers (the abstract rounds to
   "500,000 subscribers"). Agrees in size; the slide may say "100 million
   ratings of 480 000 subscribers".
6. **Package counts (slide 37).** Not in the brief (*to compute*): 80 on
   macOS (Apple silicon and Intel), 80 on Windows, 86 on Linux.
   `figures/src/lasting.py` recorded 80 / 79 / 86 for python + matplotlib
   on 9 Nov 2026; Windows has one more today.

No other number differs after the brief's rounding.

## Runs of 22 December 2026 (deck, lecture page, seminar)

- **The chain** (`figures/data/p12/two-teams/`), Python 3.14.10 and
  3.14.11, Matplotlib 3.11.2: `trends.txt` sha256 `63f5d02d…`, the seven
  lines of the brief; `anomalies.csv` `b7835481…` on Python 3.12–3.15 and
  `ee916cac…` on 3.11.18 (68 of 146 rows differ in the last digit);
  `trends.txt` the same on all; HadCRUT5's trend 0.20671259371439396 on
  every version. `***` read as 0.0: `AssertionError: 147`, exit 1.
- **Machine check, the student's question** (three chats with the files,
  one without): 1.28 and 1.19 as published in all three; on 1961–1990
  1.182/1.179, 1.18/1.18 (+0.001), 1.1822/1.1795; "0.00 to 0.03" by period.
  No file: from memory, 1.28 (1951–1980) and 1.53 (1850–1900), "about
  0.05–0.06" on 1850–1900, no code. The expected plain subtraction (0.09
  with no word on baselines) did not happen.
- **Machine check, the specification:** 0.099667 and 0.007991 subtracted;
  2024 1.180333 and 1.179458; difference 0.000875; GISTEMP against itself
  plus 0.10: 0.0.
- **Seminar 12**, conda 26.11.0 on Linux, Python 3.14.11, NumPy 2.5.5,
  pandas 3.1.2, Matplotlib 3.11.2, Snakemake 9.27.2, Graphviz 14.1.2:
  GISTEMP byte-identical to the copy of 17 Dec; HadCRUT5 now 89 710 bytes
  (to October 2026). Twelve-month means: GISTEMP +0.2020 ± 0.0087 (the
  lecture's `J-D` column gives +0.2021), HadCRUT5 +0.2067 ± 0.0086;
  offsets 0.099 and 0.008. Station fits as on the 2026 page (Vilnius
  1991–2024 0.5484 ± 0.1121). "Make this analysis reproducible" given to
  a coding agent: `run.sh` ran in `analysis`, not in the environment made
  from the file; 27 MB of data and results committed; fingerprints of the
  raw files stop the rebuild when a file grows.

## The review of 22 December 2026: numbers added

From the same script; every random draw has a seed, two runs byte-identical.

| Name | Value | Unit | How |
|--|--|--|--|
| `trend_difference_se_independent`, ratio | 0.012225; 0.38 | °C per decade | √(se₁² + se₂²) |
| `trend_difference_se_from_scatter`, ratio | 0.0016181; 2.87 | °C per decade | GISTEMP's ± × 0.01957 ÷ 0.10534: the same 56 years |
| `misses_correlation` | 0.983 | | r of the two series' misses, 1970–2025 |
| `difference_neighbours_r`, two apart | 0.506; 0.393 | | the misses of the yearly difference |
| `trend_difference_se_neighbours`, ratio | 0.0028234; 1.64 | °C per decade | ± × √((1 + r) ÷ (1 − r)) |
| `neighbours_simulated_factor` | 1.751 | | 4000 simulated series, seed 2027; the formula gives 1.745 |
| `trend_difference_by_start` | 1970 +0.0046 ± 0.0016 · 1980 +0.0009 ± 0.0020 · 1990 −0.0056 ± 0.0026 · 2000 −0.0097 ± 0.0036 | °C per decade | line through HadCRUT5 − GISTEMP |
| `years_gistemp_above_own` | 137 of 146 | years | not in 1932–1940; the deck said every year |
| `seed_runs` | no seed (six runs) 0.010073, 0.009861, 0.009544, 0.009867, 0.009912, 0.008975; seed 2027 0.009363; seed 1 0.009827 | °C per decade | `figures/data/p12/trend_resampled.py`; the runs without a seed recorded on 31 Dec 2026 with Python 3.14.4 (`record_unseeded.py` → `unseeded_runs.json`); the two runs of 22 Dec (0.010280, 0.009730, Python 3.14.11) kept only five years each |

The seeded runs give the same file on Python 3.11.18 and 3.14.11. From 1995
the difference is −0.0114 ± 0.0028, the largest of the start years tried; it
is on no slide.

## After the check of 22 December 2026: numbers added

| Name | Value | Unit | How |
|--|--|--|--|
| `trend_years_root` | 120.95 | years | √Σ(x − x̄)² over 1970–2025 (Σ = 14 630); 0.10534 ÷ 120.95 × 10 = 0.0087 |
| `seminar_warsaw_minus_vilnius`, independent | 0.26 ± 0.16; 1.6 | °C per decade | the two rounded slopes of 1991–2024, √(0.12² + 0.11²) |
| `seminar_warsaw_minus_vilnius`, misses_r | 0.93 | | r of the two stations' misses from their lines, the same 34 years |
| `seminar_warsaw_minus_vilnius`, difference_each_year | +0.26 ± 0.05; 5.6 (0.2596 ± 0.0464) | °C per decade | the line through Warsaw − Vilnius per year; scatter 0.27 °C |
| `seminar_warsaw_minus_vilnius`, neighbours | r 0.22; ± 0.06; 4.5 | °C per decade | ± × √((1 + r) ÷ (1 − r)); on no page |

The seminar page's answer in section 4 prints `+0.26 ± 0.05 °C per decade,
34 years`: the page's own `scripts/line.py` run on the yearly means of the
two stations as `p12_stations.json` holds them (the values `yearly.py`
writes, 3 decimals), Python 3.14.10, NumPy 2.5.4, pandas 3.1.1 on Linux.
The scatter by block of 14 years about GISTEMP's line (slide 19's note):
0.103, 0.095, 0.089 and, for 2012–2025, 0.124 °C.
