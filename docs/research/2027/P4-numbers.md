# P4 · Python and Environments: the numbers

Checked 2026-12-21. Written by `figures/src/data2027/p4_04_python_and_environments.py` (run with `~/micromamba/envs/figures/bin/python -I`); the same numbers are in `lectures/content/data2027/p4.json`, the demo table in `lectures/content/data2027/p4_co2.json`, the tracebacks of the demo in `lectures/content/data2027/p4_tracebacks.json`. Do not edit by hand: rerun the script.

Status: `computed` = from the cached file or a run of the code in this session's Python; `published` = from the page named, opened today, with the line quoted in the JSON; `recorded` = copied by the script from a run written down in the repository (the file named); `UNVERIFIED` = the source did not answer or does not state it (reason in the JSON's `quote`).

## Data sets

| Name | Address | Licence / terms (the source's own words) | Bytes | Rows | SHA-256 |
|--|--|--|--|--|--|
| `co2_mm_mlo.csv` | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_mm_mlo.csv | File header: "These data are made freely available to the public and the scientific community ... To ensure that GML receives fair credit for their work please include relevant citation text in publications." Citation asked on gml.noaa.gov/ccgg/trends/data.html: "Dr. Xin Lan, NOAA/GML (gml.noaa.gov/ccgg/trends/) and Dr. Ralph Keeling, Scripps Institution of Oceanography (scrippsco2.ucsd.edu/)." | 38894 | 867 lines: 41 `#`, 1 header, 825 months | `6b9fb4b215dfc1b83c5248c37c2b6b2d87728600bbd920aaee7bc67b144a52a6` |
| `N_12_extent_v4.0.csv` | https://noaadata.apps.nsidc.org/NOAA/G02135/north/monthly/data/N_12_extent_v4.0.csv | NSIDC Sea Ice Index, Version 4 (G02135, DOI 10.7265/a98x-0f50); nsidc.org/data/g02135/versions/4: "As a condition of using these data, you must cite the use of this data set." Citation: Fetterer, F., Knowles, K., Meier, W. N., Savoie, M., Windnagel, A. K. & Stafford, T. (2025). Sea Ice Index. (G02135, Version 4). [Data Set]. Boulder, Colorado USA. National Snow and Ice Data Center. https://doi.org/10.7265/a98x-0f50. No named licence on the page. | 2352 | 1 header, 48 Decembers | `4bda9d85fd7212bb847dea3a19a5e6a28aa65bb6e38db6a586a88251049ffc94` |
| `ch4_mm_gl.csv` | https://gml.noaa.gov/webdata/ccgg/trends/ch4/ch4_mm_gl.csv | Same NOAA GML header as the CO2 file ("made freely available to the public and the scientific community"; citation asked). | 24097 | 46 `#`, 1 header, 1 blank, 518 months | `d3c7dd3557720cc08d069b6ee10e223b955a86c741e4cead06bf301d3d775e2c` |
| CMS Open Data records 6004, 30522 | https://opendata.cern.ch/api/records/6004 , /30522 | CC0-1.0 (each record's `license`) | — | — | — |

Cache: `~/claude_sessions/data-cache/course2027/p4/2026-12-21/` (outside the repository). The fetch of 17 Dec 2026 (File Creation 19 Nov 2026: 40 `#` lines, 824 months, SHA-256 `163cadae…5549d16`) stays in `p4/`; NOAA's file of 16 Dec 2026 adds November 2026, one `#` line, and revises some monthly means in the second decimal.

## Every number

| Name | Value | Unit | Status | From | How |
|--|--|--|--|--|--|
| `co2.bytes` | 38894 | bytes | computed | `co2_mm_mlo.csv` | size of the cached file |
| `co2.crlf` | False | bool | computed | `co2_mm_mlo.csv` | whether the file holds a CR byte (False = LF line ends) |
| `co2.lines` | 867 | lines | computed | `co2_mm_mlo.csv` | lines of the file |
| `co2.hash_lines` | 41 | lines | computed | `co2_mm_mlo.csv` | lines starting with # |
| `co2.hash_lines_contiguous` | True | bool | computed | `co2_mm_mlo.csv` | the # lines are the first lines of the file |
| `co2.header_line` | 42 | line number | computed | `co2_mm_mlo.csv` | line that starts with 'year' |
| `co2.header` | year,month,decimal date,average,deseasonalized,ndays,sdev,unc | text | computed | `co2_mm_mlo.csv` | the header line verbatim |
| `co2.rows` | 825 | rows | computed | `co2_mm_mlo.csv` | data lines (not # and not the header) |
| `co2.lines_sum` | 41 + 1 + 825 = 867 | text | computed | `co2_mm_mlo.csv` | # lines + header + rows |
| `co2.file_creation` | File Creation: Wed Dec 16 14:31:02 2026 | text | computed | `co2_mm_mlo.csv` | the header's creation line |
| `co2.first_row_verbatim` | 1958,3,1958.2027,315.71,314.44,-1,-9.99,-0.99 | text | computed | `co2_mm_mlo.csv` | first data line verbatim |
| `co2.first_row` | March 1958, 315.71 ppm, line 43 | text | computed | `co2_mm_mlo.csv` | first data row |
| `co2.last_row` | November 2026, 429.18 ppm | text | computed | `co2_mm_mlo.csv` | last data row |
| `co2.last_row_sdev` | 0.55 | ppm | computed | `co2_mm_mlo.csv` | sdev of the last row |
| `co2.lowest_month` | 312.42 ppm (October 1958) | text | computed | `co2_mm_mlo.csv` | min of average |
| `co2.highest_month` | 432.34 ppm (May 2026) | text | computed | `co2_mm_mlo.csv` | max of average |
| `co2.marks.sdev` | 196 | rows | computed | `co2_mm_mlo.csv` | rows with sdev < 0 (all are -9.99) |
| `co2.marks.sdev_values` | ["-9.99"] | text | computed | `co2_mm_mlo.csv` | distinct negative sdev strings |
| `co2.marks.ndays` | 195 | rows | computed | `co2_mm_mlo.csv` | rows with ndays < 0 (all are -1) |
| `co2.marks.ndays_values` | [-1] | days | computed | `co2_mm_mlo.csv` | distinct negative ndays |
| `co2.marks.unc` | 194 | rows | computed | `co2_mm_mlo.csv` | rows with unc < 0 (all are -0.99) |
| `co2.marks.unc_values` | ["-0.99"] | text | computed | `co2_mm_mlo.csv` | distinct negative unc strings |
| `co2.marks.average` | 0 | rows | computed | `co2_mm_mlo.csv` | rows with average < 0 |
| `co2.rows_sio` | 194 | rows | computed | `co2_mm_mlo.csv` | rows March 1958 to April 1974 (Scripps) |
| `co2.marks.sdev_sio_all` | True | bool | computed | `co2_mm_mlo.csv` | every Scripps row has sdev < 0 |
| `co2.marks.sdev_noaa_months` | ["December 1975", "April 1984"] | months | computed | `co2_mm_mlo.csv` | rows after April 1974 with sdev < 0 |
| `co2.marks.noaa_unc` | ["December 1975: unc 0.00, ndays -1", "April 1984: unc 0.00, ndays 2"] | text | computed | `co2_mm_mlo.csv` | unc and ndays of the two NOAA interpolated months |
| `co2.marks.sdev_not_ndays` | ["April 1984"] | months | computed | `co2_mm_mlo.csv` | rows with sdev < 0 but ndays not -1 |
| `co2.marks.sdev_not_unc` | ["December 1975", "April 1984"] | months | computed | `co2_mm_mlo.csv` | rows with sdev < 0 but unc not negative |
| `co2.sdev_zero_rows` | 0 | rows | computed | `co2_mm_mlo.csv` | rows with sdev exactly 0 (an AVERAGEIF ">0" would drop them, the script keeps them) |
| `co2.header_mark_rule_lines` | [33, 35] | line numbers | computed | `co2_mm_mlo.csv` | first and last line of the header's rule for the marks |
| `co2.header_lines_32_34` | ["# Missing months have been interpolated, for NOAA data indicated by negative stdev", "# and uncertainty. We have no information for SIO data about Ndays, stdv, unc", "# so that they are also indicated by negative numbers"] | text | computed | `co2_mm_mlo.csv` | the header's rule for the marks, verbatim |
| `co2.header_maunakea` | ["# NOTE: Due to the eruption of the Mauna Loa Volcano, measurements from Mauna Loa Observatory", "# were suspended as of Nov. 29, 2022 and resumed in July 2023.", "# Observations starting from December 2022 to July 4, 2023 are from a site at the", "# Mauna… | text | computed | `co2_mm_mlo.csv` | lines 37-40 verbatim (the eruption note) |
| `co2.header_keeling` | ["# Data from March 1958 through April 1974 have been obtained by C. David Keeling", "# of the Scripps Institution of Oceanography (SIO) and were obtained from the", "# Scripps website (scrippsco2.ucsd.edu)."] | text | computed | `co2_mm_mlo.csv` | lines 26-28 verbatim (who made the data before May 1974) |
| `co2.header_terms` | ["# These data are made freely available to the public and the scientific", "# community in the belief that their wide dissemination will lead to", "# greater understanding and new scientific insights. To ensure that GML", "# and partner labs (INSTAAR) rece… | text | computed | `co2_mm_mlo.csv` | lines 4-12 verbatim (USE OF NOAA GML DATA) |
| `co2.maunakea_full_months` | 7 | months | computed | `co2_mm_mlo.csv` | December 2022 to June 2023 (the header: 'Observations starting from December 2022 to July 4, 2023 are from a site at the Maunakea Observatories'); July 2023 is partly Maunakea (1-4 July) |
| `co2.sheet_sdev_range` | G43:G867 | cells | computed | `co2_mm_mlo.csv` | first and last data line, column G |
| `co2.sdev.average_all` | -1.99 | ppm | computed | `co2_mm_mlo.csv` | =AVERAGE over all 825 sdev cells: sum() / 825 |
| `co2.sdev.sum_all` | -1638.2 | ppm | computed | `co2_mm_mlo.csv` | sum of all sdev cells |
| `co2.sdev.mean_without_marks` | 0.51 | ppm | computed | `co2_mm_mlo.csv` | mean of sdev >= 0 |
| `co2.sdev.count_without_marks` | 629 | rows | computed | `co2_mm_mlo.csv` | rows with sdev >= 0 |
| `co2.sdev.range_without_marks` | [0.15, 1.31] | ppm | computed | `co2_mm_mlo.csv` | min and max of sdev >= 0 |
| `co2.line_jan_1974` | 233 | line number | computed | `co2_mm_mlo.csv` | file line of January 1974 |
| `co2.line_dec_1974` | 244 | line number | computed | `co2_mm_mlo.csv` | file line of December 1974 |
| `co2.lines_before_jan_1974` | 41 + 1 + 10 + 15 × 12 = 232 | text | computed | `co2_mm_mlo.csv` | # lines + header + 10 months of 1958 + 15 full years 1959-1973 |
| `co2.lines_before_jan_1974_check` | True | bool | computed | `co2_mm_mlo.csv` | the sum equals the line before January 1974 |
| `co2.sdev_1974` | [-9.99, -9.99, -9.99, -9.99, 0.31, 0.37, 0.24, 0.31, 0.47, 0.22, 0.43, 0.29] | ppm | computed | `co2_mm_mlo.csv` | the 12 sdev cells of 1974 |
| `co2.sdev_1974.average` | -3.11 | ppm | computed | `co2_mm_mlo.csv` | AVERAGE of the 12 |
| `co2.sdev_1974.sum` | -37.32 | ppm | computed | `co2_mm_mlo.csv` | sum of the 12 |
| `co2.sdev_1974.mean_without_marks` | 0.33 | ppm | computed | `co2_mm_mlo.csv` | mean of the 8 cells >= 0 |
| `co2.sdev_1974.sum_without_marks` | 2.64 | ppm | computed | `co2_mm_mlo.csv` | sum of the 8 |
| `co2.sdev_1974.count_without_marks` | 8 | cells | computed | `co2_mm_mlo.csv` | cells >= 0 |
| `co2.ndays_1974` | [-1, -1, -1, -1, 13, 25, 24, 26, 22, 24, 26, 29] | days | computed | `co2_mm_mlo.csv` | the 12 ndays cells of 1974 |
| `co2.ndays_1974.sum` | 185 | days | computed | `co2_mm_mlo.csv` | sum of the 12 |
| `co2.ndays_1974.average` | 15.4 | days | computed | `co2_mm_mlo.csv` | AVERAGE of the 12, one decimal |
| `co2.ndays_1974.sum_without_marks` | 189 | days | computed | `co2_mm_mlo.csv` | sum of the 8 cells >= 0 |
| `co2.ndays_1974.mean_without_marks` | 23.6 | days | computed | `co2_mm_mlo.csv` | 189 / 8, one decimal |
| `co2.ndays_1974.quick_check` | (189 − 4) ÷ 12 = 15.4 | text | computed | `co2_mm_mlo.csv` | the quick check's arithmetic |
| `co2.room.values` | [0.31, 0.37, 0.24, 0.31, 0.47] | ppm | computed | `co2_mm_mlo.csv` | sdev of May to September 1974 |
| `co2.room.totals` | [0.31, 0.68, 0.92, 1.23, 1.7] | ppm | computed | `co2_mm_mlo.csv` | running totals, rounded to 2 |
| `co2.room.mean` | 0.34 | ppm | computed | `co2_mm_mlo.csv` | total / count |
| `co2.room.mean_unrounded_repr` | 0.33999999999999997 | text | computed | `co2_mm_mlo.csv` | Python's sum(cells) / len(cells), unrounded |
| `co2.means_1959` | [315.58, 316.49, 316.65, 317.72, 318.29, 318.15, 316.54, 314.8, 313.84, 313.33, 314.81, 315.58] | ppm | computed | `co2_mm_mlo.csv` | the twelve monthly means of 1959 |
| `co2.totals_1959` | [315.58, 632.07, 948.72, 1266.44, 1584.73, 1902.88, 2219.42, 2534.22, 2848.06, 3161.39, 3476.2, 3791.78] | ppm | computed | `co2_mm_mlo.csv` | running totals of the loop, rounded to 2 |
| `co2.totals_1959_raw_second` | 632.0699999999999 | text | computed | `co2_mm_mlo.csv` | repr of the second running total |
| `co2.mean_1959_loop_repr` | 315.9816666666667 | text | computed | `co2_mm_mlo.csv` | loop total / count, unrounded |
| `co2.mean_1959_sum_repr` | 315.9816666666666 | text | computed | `co2_mm_mlo.csv` | sum(year_1959) / len(year_1959), unrounded (Python >= 3.12 sums floats with compensation) |
| `co2.trace_1974_no_if` | [-9.99, -19.98, -29.97, -39.96, -39.65, -39.28, -39.04, -38.73, -38.26, -38.04, -37.61, -37.32] | ppm | computed | `co2_mm_mlo.csv` | running totals without the if, rounded to 2 |
| `co2.trace_1974_with_if` | [0.31, 0.68, 0.92, 1.23, 1.7, 1.92, 2.35, 2.64] | ppm | computed | `co2_mm_mlo.csv` | running totals with the if, rounded to 2 |
| `co2.trace_1974_with_if_raw_second` | 0.6799999999999999 | text | computed | `co2_mm_mlo.csv` | repr of the second total with the if |
| `co2.full_years` | [1959, 2025, 67] | years | computed | `co2_mm_mlo.csv` | first, last and number of full calendar years |
| `co2.yearly_mean.1959` | 315.98 | ppm | computed | `co2_mm_mlo.csv` | loop mean of the 12 months of 1959 |
| `co2.yearly_mean.1969` | 324.62 | ppm | computed | `co2_mm_mlo.csv` | loop mean of the 12 months of 1969 |
| `co2.yearly_mean.2015` | 401.01 | ppm | computed | `co2_mm_mlo.csv` | loop mean of the 12 months of 2015 |
| `co2.yearly_mean.2025` | 427.35 | ppm | computed | `co2_mm_mlo.csv` | loop mean of the 12 months of 2025 |
| `co2.yearly_sum.1959` | 3791.78 | ppm | computed | `co2_mm_mlo.csv` | sum of the 12 months of 1959 |
| `co2.yearly_sum.1969` | 3895.45 | ppm | computed | `co2_mm_mlo.csv` | sum of the 12 months of 1969 |
| `co2.yearly_sum.2015` | 4812.15 | ppm | computed | `co2_mm_mlo.csv` | sum of the 12 months of 2015 |
| `co2.yearly_sum.2025` | 5128.19 | ppm | computed | `co2_mm_mlo.csv` | sum of the 12 months of 2025 |
| `co2.rise_1959_1969` | 8.64 | ppm | computed | `co2_mm_mlo.csv` | yearly mean 1969 - 1959 |
| `co2.rise_2015_2025` | 26.34 | ppm | computed | `co2_mm_mlo.csv` | yearly mean 2025 - 2015 |
| `co2.rise_ratio` | 3.05 | ratio | computed | `co2_mm_mlo.csv` | 26.34 / 8.64 (unrounded rises) |
| `co2.rise_ratio_rounded_inputs` | 3.05 | ratio | computed | `co2_mm_mlo.csv` | 26.34 ÷ 8.64 as on the slide |
| `co2.rise_1959_1969_1dp` | 8.6 | ppm | computed | `co2_mm_mlo.csv` | rounded to one decimal (opening figure) |
| `co2.rise_2015_2025_1dp` | 26.3 | ppm | computed | `co2_mm_mlo.csv` | rounded to one decimal (opening figure) |
| `co2.rate_first` | 0.86 | ppm per year | computed | `co2_mm_mlo.csv` | rise / 10 years |
| `co2.rate_last` | 2.63 | ppm per year | computed | `co2_mm_mlo.csv` | rise / 10 years |
| `co2.rate_first_back` | 8.6 | ppm | computed | `co2_mm_mlo.csv` | 0.86 × 10 |
| `co2.rate_last_back` | 26.3 | ppm | computed | `co2_mm_mlo.csv` | 2.63 × 10 |
| `co2.rate_round_numbers` | (325 − 316) ÷ 10 = 0.9 | text | computed | `co2_mm_mlo.csv` | slide 32: the two yearly means rounded to whole ppm |
| `co2.rise_1959_2025` | 111.37 | ppm | computed | `co2_mm_mlo.csv` | 427.35 - 315.98 (rounded means) |
| `co2.rate_1959_2025` | 1.69 | ppm per year | computed | `co2_mm_mlo.csv` | 111.37 / 66 years |
| `co2.rate_1959_2025_unrounded_inputs` | 1.69 | ppm per year | computed | `co2_mm_mlo.csv` | from the unrounded means |
| `co2.cycle.1959` | 1959: 318.29 (May) to 313.33 (October), 4.96 ppm | text | computed | `co2_mm_mlo.csv` | highest and lowest month of the year |
| `co2.cycle.2025` | 2025: 430.51 (May) to 424.37 (September), 6.14 ppm | text | computed | `co2_mm_mlo.csv` | highest and lowest month of the year |
| `co2.falls.1` | [306, 824] | [months falling, month-to-month steps] | computed | `co2_mm_mlo.csv` | trailing mean, window 1 |
| `co2.falls.6` | [369, 819] | [months falling, steps] | computed | `co2_mm_mlo.csv` | trailing mean, window 6 |
| `co2.falls.12` | [8, 813] | [months falling, steps] | computed | `co2_mm_mlo.csv` | trailing mean, window 12 |
| `co2.falls.24` | [1, 801] | [months falling, steps] | computed | `co2_mm_mlo.csv` | trailing mean, window 24 |
| `co2.trail12.points` | 814 | points | computed | `co2_mm_mlo.csv` | 12-month trailing means |
| `co2.trail12.first` | 315.37 (to February 1959) | text | computed | `co2_mm_mlo.csv` | first 12-month trailing mean |
| `co2.trail12.last` | 429.09 (to November 2026) | text | computed | `co2_mm_mlo.csv` | last 12-month trailing mean |
| `co2.trail12.min_max` | [315.37, 429.09] | ppm | computed | `co2_mm_mlo.csv` | lowest and highest point of the 12-month line |
| `co2.zoom2016.months` | [131, 130] | [months, steps] | computed | `co2_mm_mlo.csv` | January 2016 to the last row |
| `co2.zoom2016.falls.1` | [47, 130] | [months falling, steps] | computed | `co2_mm_mlo.csv` | trailing mean, window 1, from January 2016 |
| `co2.zoom2016.min_max.1` | [401.23, 432.34] | ppm | computed | `co2_mm_mlo.csv` | lowest and highest point of the 1-month line from January 2016, rounded half up |
| `co2.zoom2016.falls.12` | [0, 130] | [months falling, steps] | computed | `co2_mm_mlo.csv` | trailing mean, window 12, from January 2016 |
| `co2.zoom2016.min_max.12` | [401.23, 429.09] | ppm | computed | `co2_mm_mlo.csv` | lowest and highest point of the 12-month line from January 2016, rounded half up |
| `co2.divmod_12` | [68, 9] | [rows of 12, left over] | computed | `co2_mm_mlo.csv` | 825 // 12, 825 % 12 |
| `co2.divmod_check` | True | bool | computed | `co2_mm_mlo.csv` | 68 × 12 + 9 = 825 |
| `co2.calendar` | 10 + 67 × 12 + 11 = 825 | text | computed | `co2_mm_mlo.csv` | months of 1958, full years, months of 2026 |
| `co2.rise_six_decades` | [8.64, 12.22, 16.37, 15.33, 19.1, 24.01] | ppm | computed | `co2_mm_mlo.csv` | two-decimal yearly mean of y+10 minus that of y, for y = 1959, 1969, ..., 2009 (slide 56) |
| `co2.rise_six_decades_unrounded_means` | [8.64, 12.21, 16.37, 15.33, 19.1, 24.01] | ppm | computed | `co2_mm_mlo.csv` | the same from the unrounded yearly means, rounded to 2 at the end |
| `co2.rise10_by_start` | {"1959": 8.64, "1960": 8.77, "1961": 8.68, "1962": 9.01, "1963": 10.69, "1964": 10.57, "1965": 11.09, "1966": 10.66, "1967": 11.66, "1968": 12.36, "1969": 12.22, "1970": 13.08, "1971": 13.8, "1972": 14.02, "1973": 13.47, "1974": 14.68, "1975": 15.22, "1976"… | ppm | computed | `co2_mm_mlo.csv` | two-decimal yearly mean of y+10 minus that of y, for the 57 start years 1959 to 2015 |
| `co2.rise10_starts` | 57 | start years | computed | `co2_mm_mlo.csv` | start years with a full year ten years later |
| `co2.rise10_lowest` | [1959, 8.64] | [start year, ppm] | computed | `co2_mm_mlo.csv` | the smallest ten-year rise |
| `co2.rise10_highest` | [2015, 26.34] | [start year, ppm] | computed | `co2_mm_mlo.csv` | the largest ten-year rise |
| `co2.rise10_differs_from_unrounded` | 11 | start years | computed | `co2_mm_mlo.csv` | ten-year rises that differ by 0.01 between the two conventions |
| `co2.yearly_mean.1979` | 336.84 | ppm | computed | `co2_mm_mlo.csv` | loop mean of the 12 months of 1979 |
| `co2.yearly_mean.1987` | 349.31 | ppm | computed | `co2_mm_mlo.csv` | loop mean of the 12 months of 1987 |
| `co2.yearly_mean.1991` | 355.7 | ppm | computed | `co2_mm_mlo.csv` | loop mean of the 12 months of 1991 |
| `co2.yearly_mean.1997` | 363.88 | ppm | computed | `co2_mm_mlo.csv` | loop mean of the 12 months of 1997 |
| `co2.yearly_mean.2016` | 404.41 | ppm | computed | `co2_mm_mlo.csv` | loop mean of the 12 months of 2016 |
| `co2.rise_1987_1997` | 14.57 | ppm | computed | `co2_mm_mlo.csv` | two-decimal yearly means, 1997 - 1987 |
| `co2.rise_1959_1979` | 20.86 | ppm | computed | `co2_mm_mlo.csv` | two-decimal yearly means, 1979 - 1959 (20 years) |
| `co2.rise_1959_1960` | 0.93 | ppm | computed | `co2_mm_mlo.csv` | two-decimal yearly means, 1960 - 1959 (1 year) |
| `co2.rise_2015_2016` | 3.4 | ppm | computed | `co2_mm_mlo.csv` | two-decimal yearly means, 2016 - 2015 (RiseStep: years at 1, from at 2015) |
| `co2.rise_1991_2025` | 71.65 | ppm | computed | `co2_mm_mlo.csv` | two-decimal yearly means, 2025 - 1991 (RiseStep: years at 34, from held at 1991) |
| `co2.decade_months` | {"1950s": 22, "1960s": 120, "1970s": 120, "1980s": 120, "1990s": 120, "2000s": 120, "2010s": 120, "2020s": 83} | months | computed | `co2_mm_mlo.csv` | rows per year // 10 * 10 |
| `co2.decade_months_1950s_2020s` | [22, 83] | months | computed | `co2_mm_mlo.csv` | months in the 1950s and the 2020s |
| `co2.decade_rise_1950s_1960s` | 4.64 | ppm | computed | `co2_mm_mlo.csv` | mean of the 1960s rows - mean of the 1950s rows |
| `co2.decade_rise_2010s_2020s` | 21.13 | ppm | computed | `co2_mm_mlo.csv` | mean of the 2020s rows - mean of the 2010s rows |
| `co2.decade_means_1950s_1960s` | [315.643, 320.287] | ppm | computed | `co2_mm_mlo.csv` | mean of the months of 1958 and 1959 in the file, and of the 120 months of the 1960s |
| `co2.decade_middles_1950s_1960s` | 71 | months | computed | `co2_mm_mlo.csv` | from the middle of the 1950s' months (1 February 1959) to the middle of the 1960s' (1 January 1965) |
| `co2.decade_rise_1950s_1960s_per_120` | 7.8 | ppm per 120 months | computed | `co2_mm_mlo.csv` | the change of the two means ÷ the months between their middles × 120 |
| `co2.decade_group_of` | {"1958 // 10": 195, "1958 // 10 * 10": 1950, "2026 // 10 * 10": 2020} | int | computed | `co2_mm_mlo.csv` | the machine's line on the first and the last year |
| `co2.line_first_last_per_decade` | 16.52 | ppm per decade | computed | `co2_mm_mlo.csv` | (last average - first average) / (last decimal date - first decimal date) × 10 |
| `co2.line_least_squares_per_decade` | 16.73 | ppm per decade | computed | `co2_mm_mlo.csv` | least-squares slope of average on decimal date, all 825 months, × 10 (one straight line through all months) |
| `co2.bytes_31571` | 33 31 35 2E 37 31 | hex | computed | `co2_mm_mlo.csv` | the six ASCII bytes |
| `python.version` | 3.14.4 | version | computed | local run | sys.version_info of the canonical figures env |
| `py.s12` | 116.63 | output | computed | local run | slide 12 run as written |
| `py.s12_round` | 116.63 | output | computed | local run | the same, rounded to 2 |
| `py.s13` | ["315.58", "318.29", "12"] | output lines | computed | local run | slide 13 |
| `py.s14` | ["8", "315.71", "315.711"] | output lines | computed | local run | slide 14 |
| `py.s15_step1` | TypeError: can only concatenate str (not "int") to str | error | computed | local run | slide 15 step 1 |
| `py.s15_step2` | ["316.71", "1959"] | output lines | computed | local run | slide 15 step 2 |
| `py.s15_step3` | ValueError: could not convert string to float: 'average' | error | computed | local run | slide 15 step 3 |
| `py.s16` | ["-9.991", "-8.99"] | output lines | computed | local run | quick check 16 |
| `py.s17` | 3 | output | computed | local run | slide 17 |
| `py.s18` | ["0.31", "0.37", "0.24", "0.31", "0.47"] | output lines | computed | local run | slide 18 |
| `py.s21` | 315.98 | output | computed | local run | slide 21 |
| `py.s22` | 315.98 ⏎ 315.9816666666666 | output lines | computed | local run | slide 22: rounded, then unrounded |
| `py.s22_named` | ["315.98", "3791.7799999999997", "12", "315.9816666666666"] | output lines | computed | local run | slide 22, one function a line: printed, then total, count and mean unrounded |
| `py.functions_so_far` | ["315.71", "1958", "['1958', '3']", "315.98"] | output lines | computed | local run | the slide 'Functions So Far' (its yearly_mean row: co2.mean_1959_loop_repr) |
| `py.s23_step1` | ["True", "True", "a mark"] | output lines | computed | local run | slide 23 step 1 |
| `py.s23_step2` | ["0.31", "0.37"] | output lines | computed | local run | slide 23 step 2 |
| `py.s24_with_if` | 8 0.33 | output | computed | local run | slide 24, the switch on |
| `py.s24_without_if` | 12 -3.11 | output | computed | local run | slide 24, the switch off |
| `py.s29` | 68 9 | output | computed | local run | slide 29: print(825 // 12, 825 % 12), the rows counted in the file; the same two numbers as co2.divmod_12 |
| `py.mcq3` | 2 0.68 | output | computed | local run | MCQ 3: count and total |
| `py.mcq3_distractor` | -9.31 | output | computed | local run | MCQ 3 distractor −9.31 |
| `py.mcq4` | 2.63 | output | computed | local run | MCQ 4 answer |
| `py.seminar_part1` | ["0.34", "0.33999999999999997"] | output lines | computed | local run | seminar Part 1 step 3 |
| `py.syntax_missing_colon` | SyntaxError: expected ':' | error | computed | local run | For the Curious 'Three Kinds of Error': a for line without ':' |
| `py.module_not_found_pandas` | ModuleNotFoundError: No module named 'pandas' | error | computed | local run | not on a slide: the brief of 17 December expected `import pandas` first; the recorded script imports NumPy first (py.module_not_found_numpy). Run with -I -S (no site-packages) |
| `py.module_not_found_numpy` | ModuleNotFoundError: No module named 'numpy' | error | computed | local run | slide 46, the first import of the machine's script: `import numpy as np` run with -I -S (no site-packages: an environment without the package) |
| `py.module_not_found_uproot` | ModuleNotFoundError: No module named 'uproot' | error | computed | local run | slide 46 fallback and quick check 48: `import uproot` with -I -S |
| `py.uproot_in_figures_env` | not installed | text | computed | local run | whether the canonical figures env has uproot |
| `run.rise_py` | 825 8.64 26.34 | output | computed | local run | python rise.py in a temp folder with co2.py of brief 2.1 |
| `run.sdev_mean_py` | 629 0.51 | output | computed | local run | python sdev_mean.py |
| `run.sdev_mean_no_if` | 825 -1.99 | output | computed | local run | sdev_mean.py with the two lines of the if taken out |
| `run.cycle_py` | ["1959 4.96", "2025 6.14"] | output lines | computed | local run | seminar showcase 6, cycle.py (max - min of a year) |
| `run.count_lines_py` | 867 41 825 | output | computed | local run | seminar showcase 4, three counters |
| `run.sdev_dictreader` | ["825 -1.99", "629 0.51"] | output lines | computed | local run | seminar showcase 5 with csv.DictReader on the non-# lines, without and with the if |
| `run.traceback_case1` | Traceback (most recent call last): ⏎   File "…/rise.py", line 3, in <module> ⏎     rows = co2.read_rows("co2_mm_mlo.csv") ⏎   File "…/co2.py", line 9, in read_rows ⏎     rows.append([int(parts[0]), float(parts[3]), float(parts[6])]) ⏎                  ~~~^^… | text | computed | local run | rise.py with the header test taken out of co2.py (slide 41); folder cut to … |
| `run.traceback_case1_line` | 9 | line number | computed | local run | line of rows.append in co2.py without the header test |
| `run.traceback_case2` | Traceback (most recent call last): ⏎   File "…/machine_rise.py", line 2, in <module> ⏎     import numpy as np ⏎ ModuleNotFoundError: No module named 'numpy' | text | recorded | lectures/workbook/docs/seminars/seminar_04.md | the machine's script run in the environment analysis (slide 46), as recorded on the seminar page, section 7; folder cut to … |
| `run.traceback_case2_line` | 2 | line number | recorded | lectures/workbook/docs/seminars/seminar_04.md | the line of machine_rise.py the frame names |
| `run.missing_year` | ZeroDivisionError: division by zero | error | computed | local run | co2.yearly_mean(rows, 1950) |
| `run.s25` | 867 | output | computed | local run | slide 25: lines counted |
| `run.s25_first_line` | # -------------------------------------------------------------------- | output | computed | local run | slide 25: print(line) of the first line (print adds a blank line) |
| `run.s26_step1` | 826 | output | computed | local run | slide 26 step 1 |
| `run.s26_step2` | ERROR ValueError: invalid literal for int() with base 10: 'year' | output | computed | local run | slide 26 step 2 |
| `run.s26_step3` | 825 | output | computed | local run | slide 26 step 3 |
| `run.s28` | 825 [1958, 315.71, -9.99] [2026, 429.18, 0.55] | output | computed | local run | slide 28 |
| `run.s33_raw` | ["0.8639166666666653", "2.6336666666666586"] | output lines | computed | local run | slide 33's code line, unrounded, for 1959-1969 and 2015-2025 |
| `run.pandas_version` | 3.1.1 | version | computed | local run | pandas in the canonical figures env |
| `run.pandas_read_csv_error` | pandas.errors.ParserError: Error tokenizing data. C error: Expected 1 fields in line 9, saw 2 | error | computed | local run | pd.read_csv('co2_mm_mlo.csv') without comment='#' (machine check, expected failure 2) |
| `ice.bytes` | 2352 | bytes | computed | `N_12_extent_v4.0.csv` | size of the cached file |
| `ice.header` | year, mo,source_dataset, region, extent,   area | text | computed | `N_12_extent_v4.0.csv` | header verbatim |
| `ice.fieldnames_plain` | ["year", " mo", "source_dataset", " region", " extent", "   area"] | text | computed | `N_12_extent_v4.0.csv` | csv.DictReader(f).fieldnames |
| `ice.keyerror` | KeyError: 'extent' | error | computed | `N_12_extent_v4.0.csv` | row['extent'] with plain DictReader |
| `ice.fieldnames_skip` | ["year", "mo", "source_dataset", "region", "extent", "area"] | text | computed | `N_12_extent_v4.0.csv` | fieldnames with skipinitialspace=True |
| `ice.rows` | 48 | rows | computed | `N_12_extent_v4.0.csv` | data rows |
| `ice.years` | [1978, 2025] | years | computed | `N_12_extent_v4.0.csv` | first and last year |
| `ice.months` | ["12"] | text | computed | `N_12_extent_v4.0.csv` | month column values |
| `ice.marks` | ["1987: extent -9999, area -9999"] | text | computed | `N_12_extent_v4.0.csv` | rows with a negative value |
| `ice.rows_used` | 47 | rows | computed | `N_12_extent_v4.0.csv` | rows with extent >= 0 |
| `ice.float_spaces` | 13.67 | text | computed | local run | float('  13.67') |
| `ice.smallest` | -9999.0 | million km² | computed | `N_12_extent_v4.0.csv` | smallest extent read |
| `ice.first_ten_by_hand` | 13.35 | million km² | computed | `N_12_extent_v4.0.csv` | mean of the Decembers 1978-1987 without the mark (9 values) |
| `ice.first_ten_count` | 9 | values | computed | `N_12_extent_v4.0.csv` | values used of the first ten |
| `ice.first_ten_with_mark` | -987.89 | million km² | computed | `N_12_extent_v4.0.csv` | mean of the ten with -9999 in it |
| `ice.single_1979_1989` | 0.05 | million km² per decade | computed | `N_12_extent_v4.0.csv` | (extent 1989 - extent 1979) / 10 years × 10 |
| `ice.single_2015_2025` | -0.82 | million km² per decade | computed | `N_12_extent_v4.0.csv` | (extent 2025 - extent 2015) / 10 years × 10 |
| `ice.last_ten_mean` | 11.73 | million km² | computed | `N_12_extent_v4.0.csv` | mean of 2016-2025 |
| `ice.diff_ten_year_means` | -1.61 | million km² | computed | `N_12_extent_v4.0.csv` | last-ten mean - first-ten mean (9 values) |
| `ice.years_apart` | 38.0 | years | computed | `N_12_extent_v4.0.csv` | centre of 2016-2025 minus centre of 1978-1987 |
| `ice.per_decade` | -0.42 | million km² per decade | computed | `N_12_extent_v4.0.csv` | difference / 38 years × 10 |
| `ice.year_extent` | {"1978": 13.67, "1979": 13.34, "1980": 13.59, "1981": 13.34, "1982": 13.64, "1983": 13.3, "1984": 12.99, "1985": 13.05, "1986": 13.22, "1987": -9999.0, "1988": 13.63, "1989": 13.39, "1990": 13.11, "1991": 12.95, "1992": 13.41, "1993": 13.32, "1994": 13.27, … | million km² | computed | `N_12_extent_v4.0.csv` | December extent by year |
| `ch4.bytes` | 24097 | bytes | computed | `ch4_mm_gl.csv` | size of the cached file |
| `ch4.hash_lines` | 46 | lines | computed | `ch4_mm_gl.csv` | lines starting with # |
| `ch4.header` | year,month,decimal,average,average_unc,trend,trend_unc | text | computed | `ch4_mm_gl.csv` | header verbatim |
| `ch4.blank_after_header` | True | bool | computed | `ch4_mm_gl.csv` | the line after the header is empty |
| `ch4.rows` | 518 | months | computed | `ch4_mm_gl.csv` | data rows |
| `ch4.first_last` | ["1983-07", "2026-08"] | year-month | computed | `ch4_mm_gl.csv` | first and last row |
| `ch4.marks` | 7 | months | computed | `ch4_mm_gl.csv` | rows with a negative average_unc or trend_unc |
| `ch4.marks_last_rows` | True | bool | computed | `ch4_mm_gl.csv` | the marked rows are the last ones |
| `ch4.mark_values` | ["-9.99"] | text | computed | `ch4_mm_gl.csv` | the mark as written |
| `ch4.header_default_line` | # quadrature to give the  reported uncertainties. A default value (-9.9) | text | computed | `ch4_mm_gl.csv` | the header's own line on the mark (it says -9.9; the rows hold -9.99) |
| `pub.quote_sicp` | Thus, programs must be written for people to read, and only incidentally for machines to execute. | text | published | https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/6515/sicp.zip/full-text/book/book-Z-H-7.html | Preface to the First Edition of Structure and Interpretation of Computer Programs (Abelson and Sussman, MIT Press; the first edition is of 1985 — the page itself shows no year) |
| `pub.quote_sicp_year` | — | year | UNVERIFIED | https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/6515/sicp.zip/full-text/book/book-Z-H-7.html | the preface page opened shows no date; 1985 is the first edition's year from memory, not confirmed on a page today |
| `pub.xls_rows` | 65536 | rows | published | https://support.microsoft.com/en-us/excel/worksheet-compatibility-issues | Excel 97-2003 worksheet height; = 2**16 |
| `pub.xlsx_rows` | 1048576 | rows | published | https://support.microsoft.com/en-us/office/excel-specifications-and-limits-1672b34d-7043-467e-8e27-269d656771c3 | Excel 2007+ worksheet height; = 2**20 |
| `calc.2_16` | 65536 | patterns | computed | local run | 2**16 |
| `calc.2_20` | 1048576 | patterns | computed | local run | 2**20 |
| `pub.phe_cases` | 15841 | cases | published | https://www.gov.uk/government/news/phe-statement-on-delayed-reporting-of-covid-19-cases | positive cases left out of England's daily figures |
| `pub.phe_dates` | 25 September to 2 October 2020 | dates | published | https://www.gov.uk/government/news/phe-statement-on-delayed-reporting-of-covid-19-cases | the window of the missing cases |
| `pub.phe_xls` | 65536 | rows | published | https://www.theregister.com/2020/10/05/excel_england_coronavirus_contact_error/ | the .xls row limit named as the cause (press, not PHE) |
| `pub.ziemann_papers` | [704, 3597] | papers | published | https://pmc.ncbi.nlm.nih.gov/articles/PMC4994289/ | papers with gene name errors; papers with gene lists screened |
| `pub.ziemann_share` | 19.57 | % | published | https://pmc.ncbi.nlm.nih.gov/articles/PMC4994289/ | 704 / 3597 × 100 |
| `pub.ziemann_sept2` | SEPT2 -> 2-Sep | text | published | https://pmc.ncbi.nlm.nih.gov/articles/PMC4994289/ | the example on the slide |
| `pub.hgnc_renamed` | 27 | genes | UNVERIFIED | https://www.theverge.com/2020/8/6/21355674/human-genes-rename-microsoft-excel-misreading-dates | human genes renamed so that Excel does not read them as dates (2020) |
| `pub.rr_rows` | lines 30 to 44 instead of lines 30 to 49 | text | published | https://peri.umass.edu/images/WP322.pdf | the spreadsheet error |
| `pub.rr_growth` | [2.2, -0.1] | % per year | published | https://peri.umass.edu/images/WP322.pdf | average real GDP growth above 90% debt/GDP: corrected, published |
| `pub.rr_spreadsheet_share` | -0.3 | percentage points | published | https://peri.umass.edu/images/WP322.pdf | the part of the gap due to the spreadsheet error with other errors |
| `pub.rr_years` | 2010 (Reinhart and Rogoff 2010a, 2010b); critique April 15, 2013 | text | published | https://peri.umass.edu/images/WP322.pdf | years of the row |
| `pub.noaa_citation` | Dr. Xin Lan, NOAA/GML (gml.noaa.gov/ccgg/trends/) and Dr. Ralph Keeling, Scripps Institution of Oceanography (scrippsco2.ucsd.edu/). | text | published | https://gml.noaa.gov/ccgg/trends/data.html | how to reference the trends page |
| `pub.nsidc_terms` | As a condition of using these data, you must cite the use of this data set. | text | published | https://nsidc.org/data/g02135/versions/4 | NSIDC terms of use for G02135 v4 |
| `pub.nsidc_version` | Sea Ice Index, Version 4 (G02135), DOI 10.7265/a98x-0f50 | text | published | https://nsidc.org/data/g02135/versions/4 | data set and version |
| `pub.uproot_pypi` | 5.7.9; BSD-3-Clause; requires Python >=3.10; needs awkward>=2.8.2, cramjam>=2.5.0, fsspec!=2026.2.0, numpy, packaging, xxhash | text | published | https://pypi.org/pypi/uproot/json | PyPI JSON of uproot (not conda-forge) |
| `pub.uproot_conda_forge` | 5.7.9 (noarch); depends on python >=3.10, awkward >=2.4.6, cramjam >=2.5.0, python-xxhash, numpy, fsspec !=2026.2.0, packaging, typing_extensions >=4.1.0 | text | published | https://api.anaconda.org/package/conda-forge/uproot | version and dependencies on conda-forge (api.anaconda.org, latest_version and its file's depends) |
| `conda.python_only_env` | 23 packages, python 3.14.11 and pip 26.3.1 among them | text | computed | local run | micromamba 2.3.3 create --dry-run -c conda-forge --override-channels python=3.14 (linux-64) |
| `conda.uproot_adds` | 21 packages, 29.5 MB to download (linux-64): uproot 5.7.9, awkward 2.15.1, awkward-cpp, cramjam, fsspec, numpy 2.5.5, packaging, python-xxhash, xxhash, typing_extensions, importlib-metadata, zipp, lazy-importer, libblas, libcblas, liblapack, libopenblas, li… | text | computed | local run | the same dry run with uproot added, minus the Python-only list; sizes of the added packages summed |
| `conda.path_base` | ["…/bin", "…/condabin", "/usr/local/bin"] | first lines | recorded | recorded run, 22 December 2026 (conda 26.11.0, zsh 5.9, linux-64) | echo $PATH \| tr ':' '\n' in (base) |
| `conda.path_analysis` | ["…/envs/analysis/bin", "…/condabin", "/usr/local/bin"] | first lines | recorded | recorded run, 22 December 2026 (conda 26.11.0, zsh 5.9, linux-64) | the same after conda activate analysis: base's bin is replaced, the rest stays |
| `conda.type_python` | ["python is …/bin/python", "python is …/envs/analysis/bin/python"] | output | recorded | recorded run, 22 December 2026 (conda 26.11.0, zsh 5.9, linux-64) | type python in (base) and in (analysis) |
| `conda.machine_imports_adds` | 115 | packages | recorded | recorded run, 22 December 2026 (conda 26.11.0, zsh 5.9, linux-64) | conda install numpy pandas matplotlib in an environment of Python 3.14 alone: 23 packages before, 138 after; numpy 2.5.5, pandas 3.1.2, matplotlib 3.11.2; the three imports then run |
| `conda.export_from_history` | {"before": ["python=3.14"], "after": ["python=3.14", "pandas", "numpy", "matplotlib"]} | dependencies | recorded | recorded run, 22 December 2026 (conda 26.11.0, zsh 5.9, linux-64) | conda env export --from-history before and after that install, in the order printed |
| `cern.nanoaod_uproot` | uproot named | text | published | https://opendata.cern.ch/docs/cms-getting-started-nanoaod | CMS's getting-started page for NanoAOD names uproot |
| `cern.record_6004` | {"title": "/DoubleMuParked/Run2012B-22Jan2013-v1/AOD", "doi": "10.7483/OPENDATA.CMS.YLIC.86ZZ", "events": 29308627, "files": 2279, "bytes": 8650555403090, "licence": "CC0-1.0", "release": "CMSSW_5_3_7_patch5", "analysis_release": "CMSSW_5_3_32", "container"… | record fields | published | https://opendata.cern.ch/api/records/6004 | CMS Open Data record 6004 |
| `cern.record_30522` | {"title": "/DoubleMuon/Run2016G-UL2016_MiniAODv2_NanoAODv9-v2/NANOAOD", "doi": "10.7483/OPENDATA.CMS.ZQS3.LGLP", "events": 45235604, "files": 29, "bytes": 42213844893, "licence": "CC0-1.0", "release": "CMSSW_10_6_26"} | record fields | published | https://opendata.cern.ch/api/records/30522 | CMS Open Data record 30522 |
| `run.traceback_case2_fixes` | ["script", "env"] | choices | computed | local run + recorded run | the two ways out of the ModuleNotFoundError: rise.py's output (run.rise_py); the install's count (conda.machine_imports_adds); run 1's fitted slopes, 8.10 and 26.15 ppm per decade, from the lecture page's record of run 1 (lectures/workbook/docs/lectures/lec… |
| `search.sys_path` | ["…/the folder of the script", "…/lib/python314.zip", "…/lib/python3.14", "…/lib/python3.14/lib-dynload", "…/lib/python3.14/site-packages"] | folders | computed | local run | sys.path of a script run from a folder holding co2.py, in the canonical env; the temporary folder cut to …/its name, sys.prefix to … |
| `search.stdlib_names` | 297 | module names | computed | local run | len(sys.stdlib_module_names) of this Python; math and csv among them, numpy not |
| `search.no_site_numpy` | ModuleNotFoundError: No module named 'numpy' | error | computed | local run | the same script run with -S (no site-packages): co2, math and csv are found, numpy is not |
| `conda.miniforge_base` | 114 packages: python 3.14.11, conda, mamba and pip among them; no numpy | text | computed | https://raw.githubusercontent.com/conda-forge/miniforge/main/Miniforge3/construct.yaml + local run | micromamba create --dry-run -c conda-forge --override-channels python=3.14 conda=26.11 mamba=2.10.0 conda-libmamba-solver pip (linux-64), the specs of Miniforge3 26.11.1-0 |
| `plus.results` | {"str\|field\|str": "'315.71317.45'", "str\|field\|float": "TypeError: can only concatenate str (not \"float\") to str", "str\|one\|int": "TypeError: can only concatenate str (not \"int\") to str", "str\|header\|str": "'315.71average'", "str\|header\|float"… | values or errors | computed | local run | `+` on the average of March 1958 (315.71) and of April 1958 (317.45), each as text or float, on 1 and on the header's word; every expression run in a child Python |

## Disagrees with the brief

Each number whose value here differs from the brief's (or that could not be checked):

| Name | Here | Brief | Note |
|--|--|--|--|
| `co2.bytes` | 38894 | 38821 | computed |
| `co2.lines` | 867 | 865 | computed |
| `co2.hash_lines` | 41 | 40 | computed |
| `co2.header_line` | 42 | 41 | computed |
| `co2.rows` | 825 | 824 | computed |
| `co2.lines_sum` | 41 + 1 + 825 = 867 | 40 + 1 + 824 = 865 | computed |
| `co2.file_creation` | File Creation: Wed Dec 16 14:31:02 2026 | File Creation: Thu Nov 19 14:14:34 2026 | computed |
| `co2.first_row` | March 1958, 315.71 ppm, line 43 | March 1958, 315.71 ppm, line 42 | computed |
| `co2.last_row` | November 2026, 429.18 ppm | October 2026, 426.69 ppm | computed |
| `co2.last_row_sdev` | 0.55 | 0.35 | computed |
| `co2.header_mark_rule_lines` | [33, 35] | [32, 34] | computed |
| `co2.sheet_sdev_range` | G43:G867 | G42:G865 | computed |
| `co2.sdev.sum_all` | -1638.2 | -1638.73 | computed |
| `co2.sdev.count_without_marks` | 629 | 628 | computed |
| `co2.line_jan_1974` | 233 | 232 | computed |
| `co2.line_dec_1974` | 244 | 243 | computed |
| `co2.lines_before_jan_1974` | 41 + 1 + 10 + 15 × 12 = 232 | 40 + 1 + 10 + 15 × 12 = 231 | computed |
| `co2.falls.1` | [306, 824] | [306, 823] | computed |
| `co2.falls.6` | [369, 819] | [368, 818] | computed |
| `co2.falls.12` | [8, 813] | [8, 812] | computed |
| `co2.falls.24` | [1, 801] | [1, 800] | computed |
| `co2.trail12.points` | 814 | 813 | computed |
| `co2.trail12.last` | 429.09 (to November 2026) | 428.87 (to October 2026) | computed |
| `co2.trail12.min_max` | [315.37, 429.09] | [315.37, 428.87] | computed |
| `co2.divmod_12` | [68, 9] | [68, 8] | computed |
| `co2.calendar` | 10 + 67 × 12 + 11 = 825 | 10 + 67 × 12 + 10 = 824 | computed |
| `co2.rise_six_decades` | [8.64, 12.22, 16.37, 15.33, 19.1, 24.01] | [8.64, 12.21, 16.37, 15.33, 19.1, 24.01] | the brief subtracted the unrounded means (12.21 from 1969); the deck subtracts the printed two-decimal means, 336.84 − 324.62 = 12.22 (`co2.rise_six_decades_unrounded_means` keeps the other). |
| `co2.decade_months_1950s_2020s` | [22, 83] | [22, 82] | computed |
| `co2.decade_rise_2010s_2020s` | 21.13 | 21.04 | computed |
| `co2.line_first_last_per_decade` | 16.52 | 16.18 | computed |
| `co2.line_least_squares_per_decade` | 16.73 | 16.0 | computed |
| `py.s29` | 68 9 | 68 8 | computed |
| `run.rise_py` | 825 8.64 26.34 | 824 8.64 26.34 | computed |
| `run.sdev_mean_py` | 629 0.51 | 628 0.51 | computed |
| `run.sdev_mean_no_if` | 825 -1.99 | 824 -1.99 | computed |
| `run.count_lines_py` | 867 41 825 | 865 40 824 | computed |
| `run.sdev_dictreader` | ["825 -1.99", "629 0.51"] | ["824 -1.99", "628 0.51"] | a run prints this; the slide's comment must follow the run. |
| `run.s25` | 867 | 865 | computed |
| `run.s26_step1` | 826 | 825 | computed |
| `run.s26_step3` | 825 | 824 | computed |
| `run.s28` | 825 [1958, 315.71, -9.99] [2026, 429.18, 0.55] | 824 [1958, 315.71, -9.99] [2026, 426.69, 0.35] | computed |
| `run.pandas_read_csv_error` | pandas.errors.ParserError: Error tokenizing data. C error: Expected 1 fields in line 9, saw 2 | pandas.errors.ParserError: Error tokenizing data. C error: Expected 1 fields in line 8, saw 2 | computed |
| `ch4.hash_lines` | 46 | 45 | computed |
| `pub.quote_sicp_year` | — | 1985 | the preface page opened today shows no year; Wikipedia (read 21 Dec 2026) says MIT Press published the first edition in 1984; the deck names the book and its first edition's preface, no year. |

## Notes

- Reinhart-Rogoff: the brief's row puts "2.2%, not −0.1%" beside "a mean over rows 30 to 44 instead of 30 to 49". The paper says the 2.2% is the result of correcting all three problems (coding error, excluded years, weighting); the spreadsheet error, "compounded with other errors", accounts for −0.3 percentage point of it. The row should not read as if the row range alone moved −0.1% to 2.2%.
- PHE: the statement of 4 October 2020 names "the maximum file size", not Excel; the .xls limit of 65 536 rows as the cause is from the press (The Register, 5 October 2020, quoted).
- Slide 3 note "since the 2022 eruption seven months come from Maunakea": the header says December 2022 to 4 July 2023, i.e. seven full months (December to June) and four days of July.
- CH₄ fallback: the header says "A default value (-9.9) indicates the uncertainty has not yet been calculated", while the rows hold `-9.99`; the seminar page should quote the rows, not the header.
- `sum()` against the loop (slide 22): Python 3.12+ adds floats in `sum` with compensation, so `sum` and the loop can differ in the last digit; both values are recorded.
- The machine check's straight line: "about 16 ppm per decade (first to last row: 16.18)"; the least-squares line through all months is recorded beside it (`co2.line_least_squares_per_decade`).
- Paths: this script and JSON follow the task (`figures/src/data2027/`, `lectures/content/data2027/p4.json`, `p4_co2.json`), not the brief's `figures/src/p04_data.py` → `public/data/p04_co2.json`; the build decides which one the deck reads.
- uproot on conda-forge and the dry runs: read and run on 21 Dec 2026 (api.anaconda.org; micromamba 2.3.3 on linux-64, conda-forge only); the counts differ on macOS and Windows.
- Machine check, slide 46: the module is NumPy. The recorded run (seminar page, section 7) stops on line 2, `import numpy as np`; pandas and Matplotlib are that script's other imports (lecture page, run 1). The brief had expected pandas before any run was made.
