# P10 · Fitting by Gradient Descent: the numbers

Date: 17 December 2026. Branch `ff2027`. Brief:
`docs/superpowers/specs/2027-briefs/P10-10-fitting-by-gradient-descent.md`.

Every number below is printed by one script,
`figures/src/data2027/p10_10_fitting_by_gradient_descent.py`, run with the
canonical environment:

```bash
~/micromamba/envs/figures/bin/python -I figures/src/data2027/p10_10_fitting_by_gradient_descent.py
```

It reads the files from `~/claude_sessions/data-cache/course2027/p10/`
(downloading any that are missing), stops if a file's SHA-256 differs from
the one recorded on 17 Dec 2026 (data files in the script, web pages in
`figures/src/data2027/p10_sources_sha256.json`), and writes
`lectures/content/data2027/p10.json` (name → value, unit, how; published
facts with their address and quoted line), `p10_yearly_means.json` (the
yearly means 1961–2024 and all 134 counted years, three decimals, the
four values at two) and `p10_planets.json` (the eight planets with address
and "Last Updated" per page). Two runs give byte-identical files
(SHA-256 of `p10.json`, `p10_planets.json`, `p10_yearly_means.json` equal
across runs). Installed: NumPy 2.5.0, SciPy 1.18.0; iminuit is not in the
`figures` environment: its numbers are recorded (see Minuit, below).

All Part 2 and Part 3 numbers are computed from the yearly means rounded
to three decimals (decision 2 of the brief); the seminar numbers
(`seminar_*`) from the unrounded means, as SciPy would see them. Note: the
brief names `figures/src/p10_data.py` → `public/data/p10_*.json`; this
task's paths are used instead (`figures/src/data2027/`,
`lectures/content/data2027/`); move them when the deck is built if the
brief's paths win.

## Data sets

| Data set | Address | Licence / terms (from the source, 17 Dec 2026) | Size | SHA-256 |
|--|--|--|--|--|
| Vilnius daily, NOAA GHCN-Daily `LH000026730` | https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv | NOAA record `gov.noaa.ncdc:C00861` (its landing page answered HTTP 503 five times today; the same record read as XML at https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/xml): use constraints "Cite as: Menne, Matthew J., … (2012): Global Historical Climatology Network - Daily (GHCN-Daily), Version 3. [indicate subset used]. NOAA National Climatic Data Center. doi:10.7289/V5D21VHZ [access date]."; fees "In most cases, electronic downloads of the data are free."; no licence named; the word "WMO" does not occur in the record | 6 119 696 bytes; 51 041 rows + header, 16 columns; 1881-01-01 to 2025-08-24 | `961626c02edd138f946dfa6dca0baee8e3919250fe588d421072fc6472fe8071` (= the brief's) |
| GHCN-Daily readme (for the quoted lines) | https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt | as above | 29 587 bytes, "Version 3.35" | `0e4e6f0e6947cf1add884c328a01760f31c56ef5fb86b85ed57dd5dc4c4aeaa6` |
| Eight planets, NASA NSSDCA per-planet fact sheets | https://nssdc.gsfc.nasa.gov/planetary/factsheet/<planet>fact.html (8 pages, HTTP 200) | the pages state no terms; NASA's media guidelines (https://www.nasa.gov/nasa-brand-center/images-and-media/): "NASA content – images, audio, video, and media files used in the rendition of 3-dimensional models, such as texture maps and polygon data in any format – generally are not subject to copyright in the United States." | 8 rows × 2 values used (+ tropical period kept); pages 5 490–13 261 bytes | per page in `p10.json` → `sources` |
| Planetary fact sheet summary table | https://nssdc.gsfc.nasa.gov/planetary/factsheet/ | as above | 14 366 bytes; "Last Updated: 13 November 2026" | in `sources` |
| NASA Exoplanet Archive, `pscomppars` (seminar problem) | https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+pl_name,hostname,pl_orbper,pl_orbsmax,st_mass,discoverymethod+from+pscomppars&format=csv | no licence named; the archive asks for the acknowledgement "This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program." (docs/acknowledge.html); table DOI 10.26133/NEA13 (docs/doi.html) | 478 297 bytes; 6477 rows + header, 6 columns | `ba9baeec4c7f3093f6aec015e2eaf43d14e863fa593bb3e88cfa792d1af07df4` |
| NOAA GML Mauna Loa monthly CO₂ (seminar, optional) | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | file header: "These data are made freely available to the public and the scientific community in the belief that their wide dissemination will lead to greater understanding and new scientific insights." (and a request to cite) | 38 821 bytes; 40 comment lines, header, 824 monthly rows (1958-03 onward; "File Creation: Thu Nov 19 14:14:34 2026") | `163cadae3baa6dec7d3ae066108b50d1018a78447b1b6fc2b6e3936465549d16` |

## Every number

Values as the script writes them (rounded only for storage; the slide's
digits are the brief's). Lists follow the order named in "How".

| Name | Value | Unit | How (file: Vilnius `LH000026730.csv` unless the name says planets/exo/co2/seminar) |
|--|--|--|--|
| `vilnius_bytes` | 6119696 | bytes | size of the downloaded file |
| `vilnius_rows` | 51041 | rows | data rows of the CSV (header not counted) |
| `vilnius_columns` | 16 | columns | columns of the CSV header |
| `vilnius_first_date` | "1881-01-01" |  | DATE of the first row |
| `vilnius_last_date` | "2025-08-24" |  | DATE of the last row |
| `vilnius_row_verbatim_2024_07_01` | "\"LH000026730\",\"2024-07-01\",\"54.6331\",\"25.1\",\"156.0\",\"VILNIUS, LH\",,,,,,,,,\"  226\",\"H,,S\"" |  | the line of 1 July 2024 as it stands in the file |
| `tavg_rows` | 50814 | rows | rows with a TAVG value |
| `tavg_quality_flags` | 0 | rows | TAVG rows with a quality flag (second attribute) set |
| `tavg_mflag_H_rows` | 11635 | rows | TAVG rows whose first attribute is H (average of hourly values) |
| `tavg_source_last_r` | "1993-12-31" |  | last DATE whose TAVG source (third attribute) is r |
| `tavg_source_first_S_from_1994` | "1994-01-01" |  | first DATE in 1994 or later with source S |
| `tavg_source_S_days_1992` | 92 | days | TAVG days of 1992 with source S |
| `tavg_source_S_days_before_1994` | 92 | days | TAVG days before 1994 with source S |
| `tavg_sources` | ["S", "r"] |  | TAVG source letters present |
| `tmax_source_last_r` | "1993-12-31" |  | last DATE whose TMAX source is r |
| `tmax_source_first_E_from_1994` | "1994-01-01" |  | first DATE in 1994 or later whose TMAX source is E |
| `tmax_source_E_before_1994` | [5832, "1900-01-01", "1992-07-31"] | days, first, last | TMAX days with source E before 1994: count, first and last date |
| `tmax_sources_from_1994` | {"E": 5843, "S": 4055, "r": 0} | days | TMAX days from 1994 on, by source letter |
| `tmin_source_last_r` | "1993-12-31" |  | last DATE whose TMIN source is r |
| `tmin_source_first_E_from_1994` | "1994-01-01" |  | first DATE in 1994 or later whose TMIN source is E |
| `tmin_source_E_before_1994` | [5156, "1900-01-01", "1992-07-31"] | days, first, last | TMIN days with source E before 1994: count, first and last date |
| `tmin_sources_from_1994` | {"E": 5844, "S": 1854, "r": 0} | days | TMIN days from 1994 on, by source letter |
| `years_with_values` | 142 | years | calendar years with at least one TAVG value |
| `years_without_values` | [1916, 1917, 1944] |  | years between the first and last year of the file with no TAVG value |
| `years_counted` | 134 | years | years up to 2024 with at least 350 TAVG values |
| `years_counted_first_last` | [1881, 2024] |  | first and last counted year |
| `years_under_360_days` | {"1883": 59, "1884": 294, "1890": 335, "1892": 335, "1915": 212, "1920": 213, "1941": 212, "2024": 355, "2025": 236} | days | years with fewer than 360 TAVG values, and their counts |
| `complete_1961_2024` | true |  | every year 1961-2024 has at least 350 values |
| `missing_days_2024` | ["2024-03-28", "2024-03-29", "2024-03-30", "2024-03-31", "2024-05-01", "2024-08-12", "2024-11-18", "2024-11-19", "2024-11-20", "2024-11-21", "2024-12-01"] |  | dates of 2024 without TAVG |
| `days_2024` | 355 | days | TAVG values in 2024 |
| `sum_2024_tenths` | 33095 | tenths of °C | sum of TAVG in 2024 |
| `mean_2024_tenths` | 93.23 | tenths of °C | sum ÷ days, two decimals |
| `days_1941` | 212 | days | TAVG values in 1941 |
| `days_2025` | 236 | days | TAVG values in 2025 |
| `days_1883` | 59 | days | TAVG values in 1883 |
| `mean_1883_incomplete` | -5.63 | °C | mean of the 59 values of 1883 ÷ 10 |
| `mean_2025_incomplete` | 8.99 | °C | mean of the values of 2025 (to the last date) ÷ 10 |
| `four_values` | [7.05, 7.55, 8.46, 9.32] | °C | yearly means 2021-2024 at two decimals |
| `four_sum` | 32.38 | °C | sum of the four |
| `four_mean` | 8.095 | °C | sum ÷ 4 |
| `four_misses_mu_8` | [-0.95, -0.45, 0.46, 1.32] | °C | d_i = y_i − μ at μ = 8 |
| `four_sum_misses_mu_8` | 0.38 | °C | Σ d_i |
| `four_squares_mu_8` | [0.9025, 0.2025, 0.2116, 1.7424] | °C² | d_i² |
| `four_S_mu_8` | 3.059 | °C² | S = Σ d_i² |
| `four_dSdmu_mu_8` | -0.76 | °C² per °C | dS/dμ = −2 Σ d_i |
| `four_misses_mu_8_5` | [-1.45, -0.95, -0.04, 0.82] | °C | d_i = y_i − μ at μ = 8.5 |
| `four_sum_misses_mu_8_5` | -1.62 | °C | Σ d_i |
| `four_squares_mu_8_5` | [2.1025, 0.9025, 0.0016, 0.6724] | °C² | d_i² |
| `four_S_mu_8_5` | 3.679 | °C² | S = Σ d_i² |
| `four_dSdmu_mu_8_5` | 3.24 | °C² per °C | dS/dμ = −2 Σ d_i |
| `four_misses_mu_mean` | [-1.045, -0.545, 0.365, 1.225] | °C | d_i = y_i − μ at μ = 8.095 |
| `four_sum_misses_mu_mean` | 0.0 | °C | Σ d_i |
| `four_squares_mu_mean` | [1.092025, 0.297025, 0.133225, 1.500625] | °C² | d_i² |
| `four_S_mu_mean` | 3.0229 | °C² | S = Σ d_i² |
| `four_dSdmu_mu_mean` | 0.0 | °C² per °C | dS/dμ = −2 Σ d_i |
| `four_misses_mu_9` | [-1.95, -1.45, -0.54, 0.32] | °C | d_i = y_i − μ at μ = 9 |
| `four_sum_misses_mu_9` | -3.62 | °C | Σ d_i |
| `four_squares_mu_9` | [3.8025, 2.1025, 0.2916, 0.1024] | °C² | d_i² |
| `four_S_mu_9` | 6.299 | °C² | S = Σ d_i² |
| `four_dSdmu_mu_9` | 7.24 | °C² per °C | dS/dμ = −2 Σ d_i |
| `four_S_min` | 3.0229 | °C² | S at the mean; S(μ) = S_min + 4 (μ − mean)² |
| `four_nudge_S_h_1` | 6.299 | °C² | S(8 + 1) |
| `four_nudge_rate_h_1` | 3.24 | °C² per °C | (S(8 + h) − S(8)) ÷ h, h = 1; differs from the tangent −0.76 by 4h |
| `four_nudge_S_h_0.1` | 3.023 | °C² | S(8 + 0.1) |
| `four_nudge_rate_h_0.1` | -0.36 | °C² per °C | (S(8 + h) − S(8)) ÷ h, h = 0.1; differs from the tangent −0.76 by 4h |
| `four_nudge_S_h_0.01` | 3.0518 | °C² | S(8 + 0.01) |
| `four_nudge_rate_h_0.01` | -0.72 | °C² per °C | (S(8 + h) − S(8)) ÷ h, h = 0.01; differs from the tangent −0.76 by 4h |
| `four_nudge_S_h_0.001` | 3.058244 | °C² | S(8 + 0.001) |
| `four_nudge_rate_h_0.001` | -0.756 | °C² per °C | (S(8 + h) − S(8)) ÷ h, h = 0.001; differs from the tangent −0.76 by 4h |
| `one_term_nudge_2024` | -2.63 | °C² per °C | ((1.32 − 0.01)² − 1.32²) ÷ 0.01 = −2 d + h |
| `four_terms_minus2d_mu_8` | [1.9, 0.9, -0.92, -2.64] | °C² per °C | −2 d_i at μ = 8 |
| `descent_first_slope` | -24.76 | °C² per °C | dS/dμ at μ = 5 |
| `descent_eta_0.1_path` | [7.476, 7.9712, 8.0702, 8.09, 8.094] | °C | μ ← μ − η dS/dμ from 5, η = 0.1, 5 steps |
| `descent_eta_0.1_slopes` | [-24.76, -4.952, -0.9904, -0.1981, -0.0396] | °C² per °C | dS/dμ before each step |
| `descent_eta_0.1_gap_factor` | 0.2 |  | 1 − 8η: each step multiplies the gap to the mean by it |
| `descent_eta_0.125_path` | [8.095] | °C | μ ← μ − η dS/dμ from 5, η = 0.125, 1 steps |
| `descent_eta_0.125_slopes` | [-24.76] | °C² per °C | dS/dμ before each step |
| `descent_eta_0.125_gap_factor` | 0.0 |  | 1 − 8η: each step multiplies the gap to the mean by it |
| `descent_eta_0.2_path` | [9.952, 6.9808, 8.7635, 7.6939, 8.3357] | °C | μ ← μ − η dS/dμ from 5, η = 0.2, 5 steps |
| `descent_eta_0.2_slopes` | [-24.76, 14.856, -8.9136, 5.3482, -3.2089] | °C² per °C | dS/dμ before each step |
| `descent_eta_0.2_gap_factor` | -0.6 |  | 1 − 8η: each step multiplies the gap to the mean by it |
| `descent_eta_0.25_path` | [11.19, 5.0, 11.19, 5.0] | °C | μ ← μ − η dS/dμ from 5, η = 0.25, 4 steps |
| `descent_eta_0.25_slopes` | [-24.76, 24.76, -24.76, 24.76] | °C² per °C | dS/dμ before each step |
| `descent_eta_0.25_gap_factor` | -1.0 |  | 1 − 8η: each step multiplies the gap to the mean by it |
| `descent_eta_0.3_path` | [12.428, 2.0288, 16.5877, -3.7948] | °C | μ ← μ − η dS/dμ from 5, η = 0.3, 4 steps |
| `descent_eta_0.3_slopes` | [-24.76, 34.664, -48.5296, 67.9414] | °C² per °C | dS/dμ before each step |
| `descent_eta_0.3_gap_factor` | -1.4 |  | 1 − 8η: each step multiplies the gap to the mean by it |
| `descent_eta_0.01_path` | [5.2476, 5.4754, 5.685, 5.8778, 6.0551] | °C | μ ← μ − η dS/dμ from 5, η = 0.01, 5 steps |
| `descent_eta_0.01_slopes` | [-24.76, -22.7792, -20.9569, -19.2803, -17.7379] | °C² per °C | dS/dμ before each step |
| `descent_eta_0.01_gap_factor` | 0.92 |  | 1 − 8η: each step multiplies the gap to the mean by it |
| `descent_eta_limit` | 0.25 |  | the steps settle for η below 2 ÷ 8 (\|1 − 8η\| < 1) |
| `quickcheck_123_mean` | 3.0 |  | mean of [1, 2, 6] |
| `quickcheck_123_S_at_mean` | 14.0 |  | S at the mean |
| `quickcheck_249_mean` | 5.0 |  | mean of [2, 4, 9] |
| `quickcheck_249_S_at_mean` | 26.0 |  | S at the mean |
| `quickcheck_123_S_at_2` | 17.0 |  | S at 2 for 1, 2, 6: 1 + 0 + 16 |
| `ten_values` | [8.213, 7.273, 7.228, 7.922, 8.613, 8.698, 7.048, 7.547, 8.461, 9.323] | °C | yearly means 2015-2024, three decimals |
| `ten_sum` | 80.326 | °C | Σ y |
| `ten_mean` | 8.0326 | °C | Σ y ÷ 10 |
| `ten_sum_x` | 45.0 |  | Σ x, x = year − 2015 |
| `ten_sum_x2` | 285.0 |  | Σ x² |
| `ten_sxx` | 82.5 |  | Σ (x − 4.5)² |
| `ten_sum_xy` | 370.149 |  | Σ x y |
| `line_a` | 0.10524 | °C per year | least squares, closed form, on the three-decimal means |
| `line_a_per_decade` | 1.052 | °C per decade | â × 10 |
| `line_b` | 7.559 | °C | b̂, the line in 2015 |
| `line_S` | 4.189 | °C² | S at the best line |
| `line_at_mid` | 8.0326 | °C | b̂ + â × 4.5 |
| `line_sxy` | 8.682 | °C | Σ (x − 4.5)(y − mean): â = this ÷ 82.5 |
| `flat_S` | 5.1027 | °C² | S of the flat line at the mean |
| `five_year_means` | [7.8498, 8.2154] | °C | means of 2015-2019 and 2020-2024 |
| `five_year_rate` | 0.0731 | °C per year | difference ÷ 5 years |
| `change_2020_2021` | -1.65 | °C | 2021 − 2020 |
| `rate_2021_2024` | 0.7583 | °C per year | (2024 − 2021) ÷ 3 |
| `trial_A_S` | 5.1133 | °C² | S of the line a = 0, b = 8 |
| `trial_A_misses` | [0.213, -0.727, -0.772, -0.078, 0.613, 0.698, -0.952, -0.453, 0.461, 1.323] | °C | d_i = y_i − (a x_i + b) |
| `trial_A_sum_d` | 0.326 | °C | Σ d_i |
| `trial_A_sum_dx` | 10.149 | °C | Σ d_i x_i |
| `trial_A_dSda` | -20.298 | °C² per (°C per year) | ∂S/∂a = −2 Σ d_i x_i |
| `trial_A_dSdb` | -0.652 | °C² per °C | ∂S/∂b = −2 Σ d_i |
| `trial_B_S` | 6.2797 | °C² | S of the line a = 0.2, b = 7.5 |
| `trial_B_misses` | [0.713, -0.427, -0.672, -0.178, 0.313, 0.198, -1.652, -1.353, -0.639, 0.023] | °C | d_i = y_i − (a x_i + b) |
| `trial_B_sum_d` | -3.674 | °C | Σ d_i |
| `trial_B_sum_dx` | -24.351 | °C | Σ d_i x_i |
| `trial_B_dSda` | 48.702 | °C² per (°C per year) | ∂S/∂a = −2 Σ d_i x_i |
| `trial_B_dSdb` | 7.348 | °C² per °C | ∂S/∂b = −2 Σ d_i |
| `trial_C_S` | 4.2595 | °C² | S of the line a = 0.1, b = 7.5 |
| `trial_C_misses` | [0.713, -0.327, -0.472, 0.122, 0.713, 0.698, -1.052, -0.653, 0.161, 0.923] | °C | d_i = y_i − (a x_i + b) |
| `trial_C_sum_d` | 0.826 | °C | Σ d_i |
| `trial_C_sum_dx` | 4.149 | °C | Σ d_i x_i |
| `trial_C_dSda` | -8.298 | °C² per (°C per year) | ∂S/∂a = −2 Σ d_i x_i |
| `trial_C_dSdb` | -1.652 | °C² per °C | ∂S/∂b = −2 Σ d_i |
| `trial_B_miss_2021` | -1.652 | °C | line B's miss of 2021 |
| `trial_B_miss_2021_squared` | 2.729 | °C² | its square |
| `trial_C_f9` | 8.4 | °C | f(9) of a = 0.1, b = 7.5 |
| `trial_C_miss_2024` | 0.923 | °C | 2024 − 8.4 |
| `one_year_2024_dSda` | -23.814 |  | −2 × d × x for 2024 at (0, 8) |
| `one_year_2024_nudge` | -23.004 |  | ((d − 9h)² − d²) ÷ h, h = 0.01: the nudge of a, 2024's term |
| `nudge_a_S_h_0.1` | 5.9335 | °C² | S(0 + 0.1, 8) |
| `nudge_a_rate_h_0.1` | 8.202 |  | (S(h, 8) − S(0, 8)) ÷ h; differs from ∂S/∂a by 285 h |
| `nudge_a_S_h_0.01` | 4.9388 | °C² | S(0 + 0.01, 8) |
| `nudge_a_rate_h_0.01` | -17.448 |  | (S(h, 8) − S(0, 8)) ÷ h; differs from ∂S/∂a by 285 h |
| `nudge_a_S_h_0.001` | 5.0933 | °C² | S(0 + 0.001, 8) |
| `nudge_a_rate_h_0.001` | -20.013 |  | (S(h, 8) − S(0, 8)) ÷ h; differs from ∂S/∂a by 285 h |
| `nudge_b_rate_h_0.001` | -0.642 |  | (S(0, 8.001) − S(0, 8)) ÷ 0.001; differs from ∂S/∂b by 10 h |
| `cut_b8_a_min` | 0.0356 | °C per year | lowest S along a with b = 8: −(∂S/∂a) ÷ (2 Σx²) |
| `cut_b8_S_min` | 4.7519 | °C² | S there |
| `gd_step_1` | [0.0609, 8.002, 4.9436] | °C per year, °C, °C² | (a, b, S) after 1 steps, η = 0.003, from (0, 8) |
| `gd_step_2` | [0.0171, 7.9874, 4.8396] | °C per year, °C, °C² | (a, b, S) after 2 steps, η = 0.003, from (0, 8) |
| `gd_step_3` | [0.0521, 7.9854, 4.7731] | °C per year, °C, °C² | (a, b, S) after 3 steps, η = 0.003, from (0, 8) |
| `gd_step_10` | [0.0432, 7.935, 4.6002] | °C per year, °C, °C² | (a, b, S) after 10 steps, η = 0.003, from (0, 8) |
| `gd_step_100` | [0.0923, 7.6399, 4.2079] | °C per year, °C, °C² | (a, b, S) after 100 steps, η = 0.003, from (0, 8) |
| `gd_step_500` | [0.1052, 7.5591, 4.189] | °C per year, °C, °C² | (a, b, S) after 500 steps, η = 0.003, from (0, 8) |
| `gd_steps_to_converge` | 291 | steps | first step with a within 0.0005 °C per year and b within 0.005 °C of the best line, η = 0.003 |
| `gd_sums_to_converge` | 582 | sums | two sums (the two partial derivatives) per step |
| `hessian_eigenvalues` | [584.353, 5.6473] |  | eigenvalues of [[2Σx², 2Σx], [2Σx, 2N]]: across and along the valley |
| `eta_limit_line` | 0.003423 |  | 2 ÷ the larger eigenvalue |
| `eta_limit_ratio` | 73.04 |  | 0.25 ÷ (2 ÷ 584.35) |
| `eta_limit_ratio_rounded` | 73.5 |  | 0.25 ÷ 0.0034 as printed on slide 34 |
| `eigen_ratio` | 103.48 |  | 584.35 ÷ 5.647 (a in °C per year) |
| `hessian_centred` | [165.0, 20.0] |  | with x counted from the middle year: 2 Σ(x − 4.5)², 2N |
| `gd_eta_0.0035_S_over_1000_step` | 90 | step | first step with S > 1000, η = 0.0035 |
| `gd_eta_0.004_excess_over_100_step` | 10 | step | first step with S − S_min > 100, η = 0.004 |
| `start_0.3_7.5_S` | 14.0 | °C² | S at (0.3, 7.5) |
| `start_0.3_7.5_grad` | [105.702, 16.348] |  | (∂S/∂a, ∂S/∂b) |
| `start_0.3_7.5_steps` | [[-0.0171, 7.451], [0.2213, 7.4905], [0.0414, 7.4633]] |  | (a, b) after steps 1-3, η = 0.003 |
| `start_-0.1_8.5_S` | 7.667 | °C² | S at (-0.1, 8.5) |
| `start_-0.1_8.5_grad` | [-32.298, 0.348] |  | (∂S/∂a, ∂S/∂b) |
| `start_-0.1_8.5_steps` | [[-0.0031, 8.499]] |  | (a, b) after steps 1-1, η = 0.003 |
| `start_-0.05_8.55_S` | 7.032 | °C² | S at (-0.05, 8.55) |
| `start_-0.05_8.55_grad` | [0.702, 5.848] |  | (∂S/∂a, ∂S/∂b) |
| `start_-0.05_8.55_steps` | [[-0.0521, 8.5325], [-0.0459, 8.5165], [-0.046, 8.4999]] |  | (a, b) after steps 1-3, η = 0.003 |
| `sgd_step_500` | [0.0653, 7.8881, 4.5433] |  | (a, b, S) after 500 one-year steps, η = 0.001, years in order |
| `sgd_step_5000` | [0.1152, 7.5525, 4.2118] |  | (a, b, S) after 5000 one-year steps |
| `sgd_last_pass_S_range` | [4.1898, 4.2702] | °C² | lowest and highest S within the last pass (steps 4991-5000) |
| `s_ten` | 0.753 | °C | s = √(Σ(y − mean)² ÷ 9) |
| `se_ten` | 0.2381 | °C | s ÷ √10 |
| `s_ten_squared` | 0.567 | °C² | s² |
| `bars_reaching_mean` | 6 | of 10 | points whose bar ± s reaches the mean |
| `bars_missing_mean` | [2016, 2017, 2021, 2024] |  | years whose bar does not reach the mean |
| `bar_2015` | [8.213, 7.46, 8.966] | °C | 2015 ± s |
| `z_flat` | [0.24, -1.009, -1.069, -0.147, 0.771, 0.884, -1.308, -0.645, 0.569, 1.714] |  | pulls about the mean, σ_i = s |
| `z2_flat` | [0.057, 1.018, 1.142, 0.022, 0.594, 0.781, 1.71, 0.416, 0.324, 2.937] |  | their squares |
| `chi2_flat_own_sigma` | 9.0 |  | Σ z² = S ÷ s² |
| `z_2024_flat` | 1.714 |  | (9.323 − 8.033) ÷ 0.753 |
| `chi2_mean_pm1se` | [7.7945, 8.2707, 10.0] | °C, °C, – | μ = mean ∓ 1 standard errors and χ² there |
| `chi2_mean_pm2se` | [7.5564, 8.5088, 13.0] | °C, °C, – | μ = mean ∓ 2 standard errors and χ² there |
| `line_sigma_i` | 0.72362 | °C | √(S ÷ 8) |
| `line_sigma_i_squared` | 0.5236 | °C² | σ_i² |
| `line_sigma_a` | 0.07967 | °C per year | σ_i ÷ √82.5 |
| `line_sigma_a_per_decade` | 0.797 | °C per decade | × 10 |
| `line_sigma_a_from_0.72` | 0.0793 | °C per year | 0.72 ÷ √82.5: why 0.724 is printed |
| `line_sigma_b` | 0.4253 | °C | σ_i √(Σx² ÷ (N Σ(x − 4.5)²)) |
| `line_corr_ab` | -0.843 |  | correlation of â and b̂: −Σx ÷ √(N Σx²) |
| `line_pulls` | [0.904, -0.541, -0.748, 0.065, 0.875, 0.847, -1.579, -1.035, 0.083, 1.129] |  | d_i ÷ σ_i about the line |
| `line_pulls_inside_1` | 7 | of 10 | \|pull\| ≤ 1 |
| `line_chi2` | 8.0 |  | S ÷ σ_i² |
| `line_z` | 1.321 |  | â ÷ σ_a |
| `line_a_m1sig` | [0.256, 9.0] | °C per decade, – | slope one σ_a away with b following (through the mean point) and χ² there |
| `line_a_p1sig` | [1.849, 9.0] | °C per decade, – | slope one σ_a away with b following (through the mean point) and χ² there |
| `line_chi2_b_held` | 11.455 |  | χ² at â + σ_a with b held at b̂ |
| `flat_chi2_line_sigma` | 9.745 |  | S_flat ÷ σ_i² (line's σ_i) |
| `flat_minus_line_chi2` | 1.745 |  | difference = z² |
| `interval_68_per_decade` | [0.26, 1.85] | °C per decade | â ± σ_a |
| `interval_95_per_decade` | [-0.78, 2.89] | °C per decade | â ± 2.306 σ_a (Student's t, 8 degrees of freedom); until 22 December 2026 [-0.54, 2.65], â ± 2σ_a |
| `student_t_8_975` | 2.306 |  | Student's t, 8 degrees of freedom, 97.5% point (for 'If asked') |
| `toys_seed` | 2027 |  | numpy.random.default_rng(2027); 1000 × normal(0, 0.724, 10) about 7.559 + 0.1052 x |
| `toys_slope_mean_per_decade` | 1.04 | °C per decade | mean of the 1000 fitted slopes |
| `toys_slope_scatter_per_decade` | 0.809 | °C per decade | standard deviation (N − 1) of the 1000 slopes |
| `toys_within_own_sigma` | 629 | of 1000 | toys whose \|â − 0.1052\| is within their own σ_a |
| `neighbour_diff_ten` | [0.596, 0.626] | °C | differences of neighbouring years ÷ √2: root mean square, standard deviation; 2015-2024 |
| `neighbour_diff_1991` | [0.545, 0.551] | °C | the same on 1991-2024 |
| `start_year_table` | {"1961": {"N": 64, "a_per_decade": 0.393, "sigma_a_per_decade": 0.057, "sigma_i": 0.847, "z": 6.86}, "1971": {"N": 54, "a_per_decade": 0.456, "sigma_a_per_decade": 0.072, "sigma_i": 0.821, "z": 6.36}, "1981": {"N": 44, "a_per_decade": 0.484, "sigma_a_per_decade": 0.09, "sigma_i": 0.759, "z": 5.37}, "1991": {"N": 34, "a_per_decade": 0.548, "sigma_a_per_decade": 0.112, "sigma_i": 0.641, "z": 4.89},  … | °C per decade; °C | least squares on the three-decimal yearly means from the start year to 2024 |
| `start_years_all_positive` | true |  | every start 1961-2015 gives a positive slope |
| `start_year_largest_slope` | 2010 |  | start year with the largest slope |
| `start_year_z_below_2_from` | 2013 |  | first start year from which every later start has z below 2 |
| `start_year_all` | {"1961": [0.393, 0.057], "1962": [0.426, 0.056], "1963": [0.436, 0.057], "1964": [0.446, 0.059], "1965": [0.454, 0.061], "1966": [0.443, 0.063], "1967": [0.454, 0.064], "1968": [0.477, 0.065], "1969": [0.479, 0.068], "1970": [0.46, 0.069], "1971": [0.456, 0.072], "1972": [0.474, 0.074], "1973": [0.493, 0.076], "1974": [0.504, 0.078], "1975": [0.524, 0.081], "1976": [0.579, 0.077], "1977": [0.558,  … | °C per decade | â, σ_a for every start year (StartYear demo) |
| `window10_lowest` | ["1997-2006", -0.23, 0.63] | °C per decade | ten-year windows starting 1991-2015: lowest slope |
| `window10_highest` | ["2010-2019", 1.74, 0.54] | °C per decade | highest slope |
| `ten_without_2024` | [0.372, 0.869] | °C per decade | 2015-2024 without 2024 |
| `ten_without_2015` | [1.597, 0.918] | °C per decade | 2015-2024 without 2015 |
| `ten_without_2021` | [1.29, 0.694] | °C per decade | 2015-2024 without 2021 |
| `all_years_fit` | [134, 0.05361, 0.02045, 0.97] | years, °C per decade, °C per decade, °C | all counted years 1881-2024 |
| `ten_above_all_years_line` | true |  | every year 2015-2024 lies above the all-years line |
| `all_years_with_incomplete_fit` | [142, 0.0843, 0.0284] | years, °C per decade, °C per decade | every year with a value, however few days (unrounded means) |
| `polynomials` | {"0": {"S": 5.1027, "chi2": 9.745, "value_2025": 8.03}, "1": {"S": 4.189, "chi2": 8.0, "value_2025": 8.61}, "2": {"S": 3.7334, "chi2": 7.13, "value_2025": 9.26}, "3": {"S": 3.4985, "chi2": 6.681, "value_2025": 10.01}, "4": {"S": 1.5404, "chi2": 2.942, "value_2025": 13.75}, "5": {"S": 1.0894, "chi2": 2.08, "value_2025": 10.31}, "6": {"S": 0.3965, "chi2": 0.757, "value_2025": 1.04}, "7": {"S": 0.390 … | °C², –, °C | least-squares polynomial of each degree on x = 0…9; χ² with σ_i of the line; value at x = 10 (2025) |
| `chi2_drop_34_years` | 23.91 |  | 1991-2024: (S_flat − S_line) ÷ σ_i², σ_i of the line |
| `typo_2016_fit` | [3.17, 2.02] | °C per decade | 2016 typed as 2.273 |
| `tavg_minus_midrange_by_year` | {"1984": -0.218, "1985": -0.195, "1986": -0.173, "1987": -0.165, "1988": -0.239, "1989": -0.249, "1990": -0.241, "1991": -0.277, "1992": -0.147, "1993": -0.228, "1994": 0.015, "1995": -0.008, "1996": 0.083, "1997": 0.04, "1998": -0.134, "1999": 0.97, "2000": -0.256, "2001": -0.545, "2002": -0.464, "2003": -0.439, "2004": -0.419, "2005": -0.392, "2006": -0.319, "2007": -0.337, "2008": -0.26, "2009" … | °C | mean per year of TAVG − (TMAX + TMIN) ÷ 2 over days with all three |
| `midrange_1984_1993_mean` | -0.213 | °C | mean of the ten yearly values 1984-1993 |
| `midrange_1984_1993_range` | [-0.277, -0.147] | °C | lowest and highest of them |
| `midrange_1994_1997_mean` | 0.033 | °C | mean of the yearly values 1994-1997 |
| `midrange_step_1994` | 0.246 | °C | 1994-1997 mean − 1984-1993 mean |
| `midrange_2000_2009_range` | [-0.54, -0.25] | °C | range of the yearly values 2000-2009 |
| `tmax_tmin_coverage_2010_2024_max` | 0.307 |  | largest share of the days of a year 2010-2024 that have both TMAX and TMIN |
| `step_removed_from_1991` | [0.548, 0.513, -0.035] | °C per decade | slope from 1991: as measured, with the step taken off every year from 1994, the shift |
| `step_removed_from_1961` | [0.393, 0.336, -0.058] | °C per decade | slope from 1961: as measured, with the step taken off every year from 1994, the shift |
| `missing_days_normal_mean` | 4.05 | °C | mean of the 1991-2020 daily means of the 11 missing days |
| `year_normal_mean` | 7.08 | °C | mean of the 1991-2020 daily means over the 366 days of 2024 |
| `mean_2024_filled` | 9.164 | °C | 2024 with the missing days filled by their 1991-2020 daily means, ÷ 366 |
| `ten_fit_2024_filled` | [0.966, 0.773] | °C per decade | 2015-2024 with 2024 filled |
| `fill_shift_from_1991` | -0.008 | °C per decade | shift of the slope from 1991 when 2024 is filled |
| `fill_shift_from_1961` | -0.0023 | °C per decade | shift of the slope from 1961 when 2024 is filled |
| `fill_shift_ten` | -0.087 | °C per decade | shift of the ten-year slope |
| `minuit_version` | 2.33.0, 2.34.0 |  | recorded: iminuit is not in the canonical figures environment |
| `minuit_migrad_calls` | 32 | calls | recorded: this function with iminuit 2.33.0 (17 Dec 2026) and 2.34.0 (31 Dec 2026); MIGRAD on S from (0, 8), no gradient supplied: calls of S |
| `minuit_hesse_calls` | 10 | calls | recorded, as above: calls HESSE adds |
| `minuit_chi2_fit` | [0.1052, 0.0797, 7.559, 0.425] |  | recorded, as above: MIGRAD + HESSE on χ² with σ_i of the line: a, ±a, b, ±b |
| `planets_table` | [["Mercury", 57.909, 87.969, 87.968, "11 January 2024"], ["Venus", 108.21, 224.701, 224.695, "11 January 2024"], ["Earth", 149.598, 365.256, 365.242, "15 November 2024"], ["Mars", 227.956, 686.98, 686.972, "19 May 2025"], ["Jupiter", 778.479, 4332.589, 4330.595, "2 October 2024"], ["Saturn", 1432.041, 10755.699, 10746.94, "18 March 2025"], ["Uranus", 2867.043, 30685.4, 30588.74, "2 October 2024"], … | 10⁶ km, days, days | per-planet fact sheets: semimajor axis, sidereal and tropical orbit period, 'Last Updated' |
| `planets_log_slope` | [1.49902, 0.0006] |  | linregress of log10 period on log10 distance: slope, stderr |
| `planets_log_z_from_1.5` | 1.63 |  | (1.5 − slope) ÷ stderr |
| `planets_log_scatter` | 0.00111 | log10 units | √(Σ residual² ÷ 6) |
| `planets_log_scatter_percent` | 0.257 | % | 10^scatter − 1 |
| `planets_misses_percent` | {"Mercury": -0.065, "Venus": -0.005, "Earth": 0.028, "Mars": 0.06, "Jupiter": 0.113, "Saturn": -0.326, "Uranus": 0.45, "Neptune": -0.253} | % | period ÷ fitted period − 1 for each planet |
| `jupiter_distance_ratio` | 5.2038 |  | 778.479 ÷ 149.598 |
| `jupiter_log_ratio` | 0.7163 |  | log10 of it |
| `jupiter_log_ratio_x1.5` | 1.0745 |  | 0.7163 × 1.5 |
| `jupiter_period_pred` | 11.871 |  | 10^1.0745 |
| `jupiter_period_ratio` | 11.862 |  | 4332.589 ÷ 365.256 |
| `ten_to_1.5` | 31.62 |  | 10^1.5 |
| `planets_linear_fit` | [13.116, -3202.6] | days per 10⁶ km, days | straight line on linear axes |
| `planets_linear_max_miss` | 4824.7 | days | largest \|miss\| of that line |
| `planets_linear_mercury` | -2443.0 | days | the line's value at Mercury's distance |
| `planets_S_by_slope` | {"1": 0.857239, "1.4": 0.03376, "1.5": 1.1e-05, "1.6": 0.03511, "2": 0.86399} |  | S of the logs, line through the mean point |
| `planets_S_min` | 7.4e-06 |  | S at the fitted slope |
| `planets_log_sxx` | 3.4424 |  | Σ (log10 a − mean)² |
| `planets_dS_at_1` | -3.4357 |  | dS/d(slope) at slope 1 |
| `planets_descent_eta_0.1` | [1.3436, 1.4506, 1.4839, 1.4943, 1.4976, 1.4986] |  | slope ← slope − η dS/d(slope) from 1, η = 0.1 |
| `planets_descent_eta_0.15` | [1.5153, 1.4985] |  | slope ← slope − η dS/d(slope) from 1, η = 0.15 |
| `planets_eta_limit` | 0.29 |  | the steps settle for η below 2 ÷ (2 Σ(log a − mean)²) |
| `summary_table_periods` | [88.0, 224.7, 365.2, 687.0, 4331.0, 10747.0, 30589.0, 59800.0] | days | 'Orbital Period' row of the summary table (Last Updated: 13 November 2026), Moon and Pluto left out |
| `summary_table_distances` | [57.9, 108.2, 149.6, 228.0, 778.5, 1432.0, 2867.0, 4515.0] | 10⁶ km | 'Distance from Sun' row of the summary table |
| `summary_table_updated` | "13 November 2026" |  | the summary table's 'Last Updated' line |
| `summary_periods_page_axes_slope` | [1.49783, 0.00075, 2.9] |  | summary periods against the per-planet semimajor axes, on the logs: slope, stderr, (1.5 − slope) ÷ stderr |
| `summary_periods_summary_distances_slope` | [1.49781, 0.00074, 2.97] |  | summary periods against the summary distances, on the logs |
| `planets_saturn_10759.22_slope` | [1.49904, 0.00058] |  | the same fit with Saturn's period 10 759.22 days |
| `planets_direct_fits` | [[1e-06, 1.0, 0.2114, 1.49255, 0.00338], [0.0001, 0.82, 0.2114, 1.49255, 0.00338], [0.01, 0.64, 0.2114, 1.49255, 0.00338], [1.0, 0.46, 0.2114, 1.49255, 0.00338], [100.0, 0.28, 0.2114, 1.49255, 0.00338], [1000.0, 0.1, 0.2114, 1.49255, 0.00338]] |  | curve_fit(c d^k) from six p0 (c, k): c, k, ±k (relative sigma, SciPy default) |
| `planets_direct_k` | [1.4926, 0.0034, 0.211] |  | k, ±k, c of the direct fit, p0 = (1, 1.5) |
| `planets_direct_misses` | {"Mercury": -2.4, "Venus": -5.1, "Earth": -7.3, "Mars": -11.6, "Jupiter": -36.0, "Saturn": -94.4, "Uranus": 107.5, "Neptune": -34.7} | days | period − c d^k |
| `scipy_version` | "1.18.0" |  | installed SciPy |
| `numpy_version` | "2.5.0" |  | installed NumPy |
| `seminar_linregress_ten` | [0.10518, 0.07967, 7.5593] | °C per year, °C per year, °C | linregress on the unrounded yearly means 2015-2024 |
| `seminar_linregress_starts` | {"1961": [0.393, 0.057], "1991": [0.548, 0.112], "2015": [1.052, 0.797]} | °C per decade | linregress from 1961, 1991, 2015 to 2024, unrounded means |
| `seminar_sigma_i` | 0.72365 | °C | σ_i from the unrounded means |
| `seminar_curve_fit` | [0.1052, 0.0797, 7.559, 0.425] |  | a, ±a, b, ±b with sigma = σ_i, absolute_sigma=True |
| `seminar_curve_fit_corr` | -0.843 |  | correlation of a and b |
| `seminar_largest_pull` | [2021, -1.58] |  | year and pull |
| `seminar_chi2_steps` | [8.0, 9.0, 11.455] |  | χ² at the best fit; a + ±a with b refitted; a + ±a with b held |
| `seminar_minimize` | [3, 15, 0.1052, 7.559] |  | scipy.optimize.minimize (default method, OptimizeResult) from (0, 8): iterations, calls of S, a, b |
| `seminar_gd_steps` | 291 | steps | gradient descent η = 0.003 from (0, 8) on the unrounded means, same stopping rule |
| `seminar_years_kept` | 134 | years | years with ≥ 350 days up to 2024 |
| `exo_rows` | 6477 | planets | rows of the pscomppars query |
| `exo_blank_period` | 358 | rows | pl_orbper blank |
| `exo_blank_distance` | 499 | rows | pl_orbsmax blank |
| `exo_rows_both` | 5627 | planets | period and distance both given and positive |
| `exo_slope` | [1.4655, 0.0021, 16.3] |  | linregress log10 P on log10 a: slope, stderr, (1.5 − slope) ÷ stderr |
| `exo_largest_pull` | ["Gaia-14 AB b", 1344.0, 0.0336, 27.4] | name, days, au, – | planet with the largest \|residual\| ÷ scatter |
| `exo_sunlike` | [1899, 1.4942, 0.0028] | planets, –, – | hosts with 0.9 < st_mass < 1.1 |
| `exo_mass_scaled` | [5627, 1.497, 0.0011] | planets, –, – | distance ÷ cube root of host mass |
| `co2_comment_lines` | 40 | lines | lines starting with # |
| `co2_full_years` | [67, 1959, 2025] | years | years with 12 monthly means |
| `co2_line` | [1.672, 4.623] | ppm per year, ppm | line through the yearly means: slope, √(S ÷ (N − 2)) |
| `co2_line_sign_runs` | [[1, 13], [-1, 1], [1, 1], [-1, 39], [1, 13]] |  | runs of misses above (+1) and below (−1) the line, in year order |
| `co2_parabola_scatter` | 0.76 | ppm | parabola: √(S ÷ (N − 3)) |


## Published numbers and facts (not computed from a file)

Each quoted line is checked by the script against the cached page; a line that is no longer on the page stops it.

| Name | Value or quoted line | Source (opened 17 Dec 2026) | Note |
|--|--|--|--|
| `readme_version` | "Version 3.35" | https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt | quoted from the source, opened on 2026-12-17 |
| `readme_tavg_S` | "[Note that TAVG from source 'S' corresponds to an average of hourly readings for the period ending at 2400 UTC rather than local midnight or other Local Standard Time according to a specific Met Service's protocol]" | https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt | quoted from the source, opened on 2026-12-17 |
| `readme_tavg_other` | "[For sources other than 'S' TAVG is computed in a variety of ways including traditional fixed hours of the day whereas TAXN is solely computed as (TMAX+TMIN)/2.0]" | https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt | quoted from the source, opened on 2026-12-17 |
| `readme_source_r` | "r = All-Russian Research Institute of Hydrometeorological Information-World Data Center" | https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt | quoted from the source, opened on 2026-12-17 |
| `readme_source_S` | "S = Global Summary of the Day (NCDC DSI-9618)" | https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt | quoted from the source, opened on 2026-12-17 |
| `readme_mflag_H` | "H = for TMAX/TMIN/TAVG represents highest or lowest hourly temperature (TMAX or TMIN) or the average of hourly values (TAVG)" | https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt | quoted from the source, opened on 2026-12-17 |
| `readme_citation` | "NOAA National Climatic Data Center. http://doi.org/10.7289/V5D21VHZ [access date]." | https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt | quoted from the source, opened on 2026-12-17 |
| `noaa_record_fees` | "In most cases, electronic downloads of the data are free." | https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/xml | quoted from the source, opened on 2026-12-17 |
| `noaa_record_cite` | "Cite as: Menne, Matthew J., Imke Durre, Bryant Korzeniewski, Shelley McNeill, Kristy Thomas, Xungang Yin, Steven Anthony, Ron Ray, Russell S. Vose, Byron E.Gleason, and Tamara G. Houston (2012): Global Historical Climatology Network - Daily (GHCN-Daily), Version 3. [indicate subset used]. NOAA National Climatic Data Center. doi:10.7289/V5D21VHZ [access date]." | https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/xml | quoted from the source, opened on 2026-12-17 |
| `noaa_record_homogenized` | "GHCNd data have not been homogenized to account for the potential artifacts associated with the various reporting practices at stations." | https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/xml | quoted from the source, opened on 2026-12-17 |
| `noaa_record_mentions_wmo` | False | https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/xml | the record's text contains 'WMO' |
| `nasa_media_policy` | "NASA content – images, audio, video, and media files used in the rendition of 3-dimensional models, such as texture maps and polygon data in any format – generally are not subject to copyright in the United States." | https://www.nasa.gov/nasa-brand-center/images-and-media/ | quoted from the source, opened on 2026-12-17 |
| `nasa_sidereal_definition` | "Sidereal orbit period (days) The time it takes the body to make one revolution about the Sun relative to the fixed stars in days." | https://nssdc.gsfc.nasa.gov/planetary/factsheet/fact_notes.html | quoted from the source, opened on 2026-12-17 |
| `nasa_tropical_definition` | "Tropical orbit period (days) The average time for the body to make one revolution about the Sun from one point in its seasonal orbit to the equivalent point (e.g. equinox to equinox) in days." | https://nssdc.gsfc.nasa.gov/planetary/factsheet/fact_notes.html | quoted from the source, opened on 2026-12-17 |
| `nasa_semimajor_definition` | "Semimajor axis (10 6 km) Approximate mean distance from the Sun (or other central body in the case of satellites) from center to center in 10^6 kilometers." | https://nssdc.gsfc.nasa.gov/planetary/factsheet/fact_notes.html | quoted from the source, opened on 2026-12-17 |
| `minuit_written_at_cern` | "M was initially written in Fortran around 1975-1980 at CERN by Fred James." | https://root.cern/doc/master/Minuit2Page.html | quoted from the source, opened on 2026-12-17 |
| `iminuit_maintained` | "iminuit is a Jupyter-friendly Python interface for the Minuit2 C++ library maintained by CERN's ROOT team ." | https://scikit-hep.org/iminuit/ | quoted from the source, opened on 2026-12-17 |
| `iminuit_docs_version` | "These docs are for iminuit version: 2.33.0" | https://scikit-hep.org/iminuit/ | quoted from the source, opened on 2026-12-17 |
| `iminuit_reference_bib` | "reportNumber = "CERN-DD-75-20"" | https://scikit-hep.org/iminuit/ | quoted from the source, opened on 2026-12-17 |
| `iminuit_errordef` | "Access FCN increment above minimum that corresponds to one standard deviation. Default value is 1.0. errordef should be 1.0 for a least-squares cost function and 0.5 for a negative log-likelihood function." | https://scikit-hep.org/iminuit/reference.html | quoted from the source, opened on 2026-12-17 |
| `james_roos_reference` | F. James and M. Roos, "Minuit - a system for function minimization and analysis of the parameter errors and correlations", Computer Physics Communications 10 (1975) 343-367, doi:10.1016/0010-4655(75)90039-9 | https://api.crossref.org/works/10.1016/0010-4655(75)90039-9 | Crossref record of the DOI |
| `box_1979_reference` | G.E.P. Box, "Robustness in the Strategy of Scientific Model Building", in Robustness in Statistics, 1979, pp. 201-236, doi:10.1016/b978-0-12-438150-6.50018-2 | https://api.crossref.org/works/10.1016/B978-0-12-438150-6.50018-2 | Crossref record of the DOI (the chapter's text is not open; the 1979 wording of the sentence is UNVERIFIED) |
| `iminuit_latest_on_pypi` | 2.33.0 | https://pypi.org/pypi/iminuit/json | latest iminuit release on PyPI |
| `3b1b_clip_terms` | "You may use still images or clips from 3b1b videos as long as you follow all of these criteria : You are using less than 60 seconds of material, and clearly adding to it in the surrounding context (i.e. you are not reuploading a clip whole-sale). There is clear on-screen attribution to 3Blue1Brown. You provide links where applicable so someone can easily find the original content." | https://www.3blue1brown.com/faq | 3Blue1Brown FAQ (the address redirects to https://www.3blue1brown.com/about/) |
| `box_1987_wording` | "The fact that the polynomial is an approximation does not necessarily detract from its usefulness because all models are approximations. Essentially, all models are wrong, but some are useful." | https://en.wikipedia.org/wiki/All_models_are_wrong | Box and Draper (1987), p. 424, as quoted by Wikipedia (secondary source); the deck cites 1979, whose text is not open |
| `exo_acknowledgement` | "This research has made use of the NASA Exoplanet Archive, which is operated by the California Institute of Technology, under contract with the National Aeronautics and Space Administration under the Exoplanet Exploration Program." | https://exoplanetarchive.ipac.caltech.edu/docs/acknowledge.html | quoted from the source, opened on 2026-12-17 |
| `exo_pscomppars_doi` | 10.26133/NEA13 — "Planetary Systems Composite Parameters Table" | https://exoplanetarchive.ipac.caltech.edu/docs/doi.html | the DOI listed beside the table on the archive's DOI page |
| `co2_terms` | These data are made freely available to the public and the scientific community in the belief that their wide dissemination will lead to greater understanding and new scientific insights. | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | quoted from the file's header |


## Files read, with their checksums

| Key | Address | Bytes | SHA-256 |
|--|--|--|--|
| vilnius | https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv | 6119696 | `961626c02edd138f946dfa6dca0baee8e3919250fe588d421072fc6472fe8071` |
| ghcnd_readme | https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt | 29587 | `0e4e6f0e6947cf1add884c328a01760f31c56ef5fb86b85ed57dd5dc4c4aeaa6` |
| noaa_record | https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/xml | 184457 | `132a61d748baba7f7f18bc0f7a9db49f8036f7a4ef4fd3b7939e0fdb188fe4d5` |
| co2 | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | 38821 | `163cadae3baa6dec7d3ae066108b50d1018a78447b1b6fc2b6e3936465549d16` |
| exoplanets | https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+pl_name,hostname,pl_orbper,pl_orbsmax,st_mass,discoverymethod+from+pscomppars&format=csv | 478297 | `ba9baeec4c7f3093f6aec015e2eaf43d14e863fa593bb3e88cfa792d1af07df4` |
| factsheet_index | https://nssdc.gsfc.nasa.gov/planetary/factsheet/ | 14366 | `4eec48c665260ca52ba0fcefe30bfb0a04fba2fff28c4a5f4236f0b6dad81518` |
| fact_notes | https://nssdc.gsfc.nasa.gov/planetary/factsheet/fact_notes.html | 14276 | `549150c04a2fd9bb90d68326adfd604e0f5f028b48c9572bf0972bce1bf87825` |
| nasa_media | https://www.nasa.gov/nasa-brand-center/images-and-media/ | 319570 | `3d0f7d19117ab734746c86ddb4e245cb10270be1b48d7ee15140dfd691d9ff96` |
| minuit2 | https://root.cern/doc/master/Minuit2Page.html | 125295 | `268a62660f9f6409afd1d06c70eebc4feed045cd715bd1642977450bfca26e97` |
| iminuit_home | https://scikit-hep.org/iminuit/ | 23873 | `24fddfde479791bf5783e46ed1da6fe3e46620babe53f48e2eb8967ca5a7539c` |
| iminuit_reference | https://scikit-hep.org/iminuit/reference.html | 498590 | `cbfb0ad2940aefef46c5a6167c73ffeae4858bf9002466c81a8008254586b771` |
| james_roos | https://api.crossref.org/works/10.1016/0010-4655(75)90039-9 | 4158 | `3b09ebb2d9786bf6507230580f95048e95921c2b1fe01bbb300cd89143c12fc5` |
| box1979 | https://api.crossref.org/works/10.1016/B978-0-12-438150-6.50018-2 | 7087 | `66b412bb69358fe2487340a70269f76d4652c26582addbef053d58b23e114d2e` |
| pypi_iminuit | https://pypi.org/pypi/iminuit/json | 2003338 | `47abd07d4420fa2d9df847b262565178a63dc5fa7cd1ee1b1e9d6279b33e8026` |
| 3b1b | https://www.3blue1brown.com/faq | 105787 | `b777c41ac9973271568a0a9f10ec40ab701ecb383d0280752bd3b9a7ea67a3af` |
| wiki_box | https://en.wikipedia.org/wiki/All_models_are_wrong | 132709 | `4fb9074fb377da9264e139477d21e0edc11b9a14aef48c6074dd6e5c8b38f090` |
| exo_ack | https://exoplanetarchive.ipac.caltech.edu/docs/acknowledge.html | 27506 | `480c064570d47c6c4f69baf86767bbb5c1dac20115c66c2b6da8c61a994147b6` |
| exo_doi | https://exoplanetarchive.ipac.caltech.edu/docs/doi.html | 39122 | `52de3e7779e10f47c4e7ed3a908c29a5b5ac51706d95b514c767bbb25bb07ff0` |
| mercury | https://nssdc.gsfc.nasa.gov/planetary/factsheet/mercuryfact.html | 10878 | `170d9f2d2ba7f7ae322c68d473ccb0b35ab94f4b4aca197bf74fe3b7e4e10f3f` |
| venus | https://nssdc.gsfc.nasa.gov/planetary/factsheet/venusfact.html | 10558 | `473c61da0bf7188764ec8ae5b12c0fdc9f922bccd9e3f6b47c885fef0723541c` |
| earth | https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html | 5490 | `1b06e3ec31249d063d40d1b38837fac89ddcd2f4b25268b38e8a6d5f413e70ef` |
| mars | https://nssdc.gsfc.nasa.gov/planetary/factsheet/marsfact.html | 13261 | `366b0ce9b69cbee370be904956748af954468a41b93dc71a796a986519aa8d74` |
| jupiter | https://nssdc.gsfc.nasa.gov/planetary/factsheet/jupiterfact.html | 11195 | `9ac7835ae5387261bc02019a641bbfc8450122ffebebffea5678c3de6c54d0cb` |
| saturn | https://nssdc.gsfc.nasa.gov/planetary/factsheet/saturnfact.html | 11257 | `6d09ba010cacef61c8ae1a1ff137b06e5464e99461faf8f32c107419c474d06d` |
| uranus | https://nssdc.gsfc.nasa.gov/planetary/factsheet/uranusfact.html | 10941 | `02389139f8345a4328fc8f8956012cb72f691c6c7c2854c03c0b2512a063de81` |
| neptune | https://nssdc.gsfc.nasa.gov/planetary/factsheet/neptunefact.html | 11071 | `4b9166f959be2b507eea77a9eef56f4e5679b693ba75151072a28bb228f44328` |

## Agrees with the brief

Every number of section 1.3 marked **(c)** comes out again at the brief's
printed digits: the data card (51 041 rows, 6 119 696 bytes, `TAVG` on
50 814 rows, no quality flag, `r` to 1993-12-31 and `S` from 1994-01-01
plus 92 days of 1992, `H` on 11 635 rows); the yearly-mean rules (142
years with values, 134 counted, the nine short years, 1916, 1917 and 1944
empty, 2024's eleven missing days, 33 095 ÷ 355 = 93.23 tenths); Part 1
(the table at μ = 8, 8.5, 8.095, 9; the nudges; the six descents); Part 2
(â = 0.1052, b̂ = 7.559, S = 4.189, the trial lines, the nudges of a and
b, the cut at b = 8, the descent at η = 0.003 and its 291 steps, 584.35
and 5.647, steps 90 and 10, the three other starts, one year per step);
Part 3 (s, the bars, the pulls, χ² 9.00 / 10.00 / 13.00 and 8.00 / 9.00 /
11.45 / 9.74, the intervals, the toys +1.04 / 0.81 / 629, the start-year
table, the windows, the left-out years, all 134 years, the polynomials,
the typo, the 1994 step of 0.246 °C and its shifts −0.035 and −0.058, the
filled 2024); the planets (1.49902 ± 0.00060, 1.6 standard errors, the
misses, Jupiter, the linear line, S by slope, the descents, the summary
table's 1.49781 ± 0.00074, Saturn at 10 759.22); the seminar (linregress,
curve_fit, minimize 3 iterations and 15 calls, the direct power law
1.4926 ± 0.0034 with c = 0.211 from six starts, the exoplanet counts and
slopes, Gaia-14 AB b, Mauna Loa); and, in a scratch environment, Minuit's
32 + 10 calls and its ± (see Minuit, below).

## Disagrees with the brief

1. **Slide 34, "0.25 ÷ 0.0034 = 73".** With the digits printed on the
   slide the quotient is 73.5 (`eta_limit_ratio_rounded`); 73 is 0.25 ÷
   0.003423 (`eta_limit_ratio` = 73.04). Print "0.25 ÷ 0.00342 = 73" or
   "about 70 times".
2. **"`TMAX` and `TMIN` change their source on the same day (`r` to
   `E`)"** (1.2 A, slide 49 note). The last `r` is 1993-12-31 and the first
   `E` from 1994 on is 1994-01-01 for both, as the brief says, but `E`
   (European Climate Assessment and Dataset) already supplies 5832 `TMAX`
   and 5156 `TMIN` days between 1900-01-01 and 1992-07-31, and from 1994
   on `S` supplies 4055 `TMAX` and 1854 `TMIN` days beside `E`'s 5843 and
   5844. "From 1994 no `r`; `E` and `S` instead" is the accurate wording.
   It does not change the 0.246 °C step.
3. **Box's sentence, 1979 (slide 2).** The 1979 source exists (Crossref:
   G. E. P. Box, "Robustness in the Strategy of Scientific Model
   Building", in Robustness in Statistics, 1979, pp. 201–236,
   doi:10.1016/B978-0-12-438150-6.50018-2), but its text is not open, so
   the 1979 wording could not be read. The one wording read today is
   Box and Draper (1987, p. 424), as quoted by Wikipedia: "Essentially,
   all models are wrong, but some are useful." (with a comma). Wikipedia
   also dates the phrase "all models are wrong" to a 1976 paper of Box.
   The slide's wording "All models are wrong but some are useful", 1979,
   stays UNVERIFIED.
4. **Minuit "written at CERN by F. James and M. Roos" (4.2).** The paper
   is James and Roos, Comput. Phys. Commun. 10 (1975) 343–367,
   doi:10.1016/0010-4655(75)90039-9 (Crossref; iminuit's page gives report
   number CERN-DD-75-20). ROOT's Minuit2 page says "M was initially written
   in Fortran around 1975-1980 at CERN by Fred James." So "written at
   CERN" is sourced, but to Fred James alone; "by F. James and M. Roos"
   fits the 1975 paper, not the program.
5. **SciPy version.** The brief's seminar outputs were made with SciPy
   1.18.1; the canonical environment has 1.18.0. The outputs agree at
   every printed digit (minimize: 3 iterations, 15 calls; direct power
   law 1.4926 ± 0.0034).
6. **Toys' generator line.** The script draws `7.559 + 0.1052 x +
   rng.normal(0, 0.724, 10)` per decade with `default_rng(2027)` and the
   rounded line and scatter; this reproduces +1.04, 0.81 and 629. A
   different draw order or the unrounded line gives other digits (the
   brief already says they change with the generator).
7. **Saturn's 10 759.22 days** (7.3 item 3) is the brief's memory value;
   no page giving it was opened today. The fit with it (1.49904 ±
   0.00058) is reproduced, the value itself is UNVERIFIED.
8. **Design, not brief:** the design's "+0.39 ± 0.06" (1961) and "1.4997"
   (planets) are +0.393 ± 0.057 and 1.49902 ± 0.00060 here, as the brief
   already says; the design's "0.64 … 0.55" are 0.641 (34 years about
   their line) and 0.545 / 0.551 (neighbour differences ÷ √2, root mean
   square / standard deviation).

Small roundings, no disagreement: the missing days' normals average
4.046 °C (brief 4.0), the year's 7.08 (7.1); the fill shift from 1961 is
−0.0023 (−0.002); 2024 filled is 9.164 (9.16); `σ_a` of all 134 years is
0.02045 per decade (0.020).

## Unverified

- **Box's 1979 wording** (above).
- **Saturn 10 759.22 days** (above).
- **NOAA landing page** `…/landing-page/bin/iso?id=gov.noaa.ncdc:C00861`:
  HTTP 503 or timeout five times today; the record was read through the
  geoportal XML of the same id instead.
- **The machine check's run** (4.1) is not a number of this script: it
  needs the live chat tools on the day.
- **3Blue1Brown excerpt**: its terms were read (FAQ, quoted above: under
  60 seconds, on-screen attribution, links); which excerpt is used is not
  in the brief, so its length is not checked.

## Added by the content review (22 December 2026)

One stored number changed, `interval_95_per_decade` (above). `polynomials`
gained, per degree, the fall of χ², the value and miss of 2014 and the
misses of years left out.

| Name | Value | Unit | How |
|--|--|--|--|
| `four_sizes_and_squares` | {"7.55": [3.18, 4.211], "8": [3.18, 3.059], "8.095": [3.18, 3.0229], "8.46": [3.18, 3.5558], "8.5": [3.26, 3.679]} | °C, °C² | μ: Σ ∣d_i∣ and Σ d_i² |
| `four_rise_from_lowest` | {"7.55": [4.211, 1.1881, 1.1881], "8": [3.059, 0.0361, 0.0361], "8.5": [3.679, 0.6561, 0.6561]} | °C² | μ: S(μ), S(μ) − S_min, 4 (μ − 8.095)² |
| `one_year_2024_nudge_0.001` | [-23.733, -23.733] |  | ((d − 9h)² − d²) ÷ h and −18 d + 81 h, h = 0.001 |
| `trial_A_dx` | [0.0, -0.727, -1.544, -0.234, 2.452, 3.49, -5.712, -3.171, 3.688, 11.907] | °C | d_i x_i at (0, 8); their sum is trial_A_sum_dx |
| `trial_A_dx_without_2024` | -1.758 | °C | the sum of the first nine |
| `student_t_8_within` | [65.3, 91.9] | % | share within 1 and within 2 of the estimated ±, 8 degrees of freedom |
| `relative_likelihood` | {"best": 1.0, "one standard error": 0.607, "no trend": 0.418, "two standard errors": 0.135} |  | e^(−Δχ² ÷ 2): how probable the ten years are at that slope, against the best one |
| `toys_within_2.306_own_sigma` | 950 | of 1000 | toys whose ∣â − 0.1052∣ is within 2.306 of their own σ_a |
| `all_years_z` | 2.62 |  | â ÷ σ_a, all counted years 1881-2024 |
| `mean_2014` | 7.702 | °C | the year before the window, not used by the fit |
| `fall_3.74_by_chance` | [0.053, 0.39, 3.84] |  | an unneeded term lowers χ² by more than 3.74: share of cases; at least one of nine terms; the fall exceeded in 1 case of 20 |
| `left_out_longer_windows` | {"1991": [0.848, 0.666, 0.649], "1961": [1.123, 0.862, 0.838]} | °C | each year left out in turn, from that year to 2024: root mean square miss at degree 0, 1, 2 |
| `line_checks` | {"1881": {"N": 134, "pulls_inside_1": 94, "longest_run": [12, 2013, 2024], "run_by_chance": [7, 3.0], "fall_slope": 6.87, "chi2_line": 132.0, "chi2_with_x2": 108.78, "fall": 23.22, "fall_step_removed": 18.36}, "1961": {"N": 64, "pulls_inside_1": 45, "longest_run": [7, 1976, 1982], "run_by_chance": [6, 38.4], "fall_slope": 47.1, "chi2_line": 62.0, "chi2_with_x2": 56.79, "fall": 5.21, "fall_step_rem … |  | from each start year to 2024: years; pulls inside ± 1; the longest run of misses on one side (years, first, last); the run that half of all fair tosses of N reach, and the share (%) that reach the run seen; the fall of χ² when the slope is added to a flat line; χ² of the line (σ_i of the line), with a term c x² added, its fall; the fall with the 1994 step taken off |
| `all_years_misses_blocks` | {"1881-1920": [32, 0.32, 22], "1921-1960": [38, -0.1, 20], "1961-1990": [30, -0.68, 6], "1991-2014": [24, 0.1, 12], "2015-2024": [10, 1.17, 10]} | years, °C, years | misses of the 1881-2024 line: years counted, mean miss, years above the line |
| `ten_on_one_side` | 0.2 | % | ten fair tosses all on one side: 2 × 0.5¹⁰ |
| `neighbouring_years` | {"1961": {"r": 0.24, "factor": 1.28, "sigma_a": 0.073, "z": 5.4}, "blocks_of_4": [0.56, 0.42], "blocks_of_8": [0.29, 0.3], "1991": {"r": 0.19, "factor": 1.22, "sigma_a": 0.137, "z": 4.0}} |  | misses of a year and the next: r; √((1 + r) ÷ (1 − r)); σ_a times it, °C per decade; z; from 1961: scatter of the means of blocks of B misses against σ_i ÷ √B |

## Minuit (settled 31 Dec 2026)

MIGRAD's 32 calls, HESSE's 10, and Minuit's ± on χ² (a = 0.1052 ± 0.0797,
b = 7.559 ± 0.425) come from `cern()` with iminuit installed: on 17 Dec 2026
in a throwaway conda-forge environment (iminuit 2.33.0, NumPy 2.5.5, SciPy
1.18.0) and on 31 Dec 2026 in a throwaway venv over the `figures`
environment (`/tmp/r27-l09/venv`: iminuit 2.34.0, NumPy 2.5.0, SciPy
1.18.0); both gave these values exactly, and every other number of the
31 Dec run equals the canonical file. iminuit stays out of `figures`; the
canonical run writes the recorded values, marked "recorded", so two
canonical runs still give byte-identical files.

