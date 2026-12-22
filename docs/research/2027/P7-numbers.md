# P7 · Data Visualisation: the numbers

Computed on 17 December 2026 by `figures/src/data2027/p7_07_data_visualisation.py`
(run with `~/micromamba/envs/figures/bin/python -I`; twice, byte-identical output)
from the files below, read from the cache `~/claude_sessions/data-cache/course2027/p7/`
after their SHA-256 was checked. Output: `lectures/content/data2027/p7.json`
(name → value, unit, how; where the brief quotes the number, `brief` and `agrees`),
and the demo tables `p07_hist.json`, `p07_july2025.json`, `p07_draws.json`,
`p07_weekgrid.json`, `p07_month_hist.json`, `p07_daily.json`, `p07_scatter4.json`,
`p07_gapminder.json`, `p07_volcano.json` in the same folder (each < 45 kB; the brief
names `public/data/` as their final place, which the build step copies them to).

Brief: `docs/superpowers/specs/2027-briefs/P7-07-data-visualisation.md`.
249 numbers, 227 of them quoted by the brief; all 227 agree. (On 17 December
226 agreed and 1 did not, the July mean of 2008; the brief was corrected on
22 December 2026, item 1 under "Disagrees with the brief".)
On 22 December 2026 the script gained 19 numbers, 268 in all; none of the 249
changed. New: the 200 counts of four bins against their expected counts and the
bars that reach them (`spread4`, `draws_bar_reaches_running`,
`bar_reaches_all_bins`), the bins beyond two bars (`pulls_all_draws`), draw 1 in
six bin widths (`draw1_widths`), the points on the same and on opposite sides of
the means (`same_opposite`, `anscombe_same_opposite`), the sorted July 2025 with
its median, quartiles and box (`july2025_sorted` …); `p07_hist.json` also holds
draw 1 at each tenth (`sample`). Later that day one more, 269 in all:
`bins005_all`, the bins of 0.05 °C from −27.0 to 35.4 °C that the bin-width demo
counts (1249, 566 with a value, 683 without).
The script exits with 1 if one of the brief's section 7.2 checks fails; all pass.

Definitions the script uses (each settled by matching the brief's checked numbers):
"measured day" = a day with an unflagged `TMAX` (86 complete years only this way);
bins of 1 °C put an edge value into the bin on its right (`floor(tenths / 10)`);
r is Pearson's, on days where both values are present and unflagged;
the percentile is the course rule (share × N places; whole → halfway to the next;
else the next value up); a moving mean over w days is centred and cut at the
ends of 2008–2009 (full windows only: −4.0 °C for 21 days, see the table);
the July precipitation of For the Curious 5 is the mean of the 19 July totals of
the days that have a value (only 2 of the 19 Julys have every day measured).
Numbers are rounded half away from zero, to the decimals the brief writes.

## Data sets

| Data set | Address | Licence (from the source's own page, read 17 Dec 2026) | Size | Rows | SHA-256 |
|--|--|--|--|--|--|
| Vilnius daily record, GHCN-Daily `LH000026730` | https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/LH000026730.csv | No licence named. NOAA's metadata record (https://www.ncei.noaa.gov/metadata/geoportal/rest/metadata/item/gov.noaa.ncdc:C00861/html), "Use Constraints": "Cite as: Menne, Matthew J., Imke Durre, Bryant Korzeniewski, Shelley McNeill, Kristy Thomas, Xungang Yin, Steven Anthony, Ron Ray, Russell S. Vose, Byron E.Gleason, and Tamara G. Houston (2012): Global Historical Climatology Network - Daily (GHCN-Daily), Version 3. [indicate subset used]. NOAA National Climatic Data Center. doi:10.7289/V5D21VHZ [access date]."; "Fees": "In most cases, electronic downloads of the data are free." The page does not mention WMO Resolution 40 (checked today, as the brief asked). | 6 119 696 bytes | 51 041 (+ header), 16 columns | `961626c02edd138f946dfa6dca0baee8e3919250fe588d421072fc6472fe8071` |
| GHCN-Daily readme (flag meanings) | https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt | as above | 29 587 bytes | – | `0e4e6f0e6947cf1add884c328a01760f31c56ef5fb86b85ed57dd5dc4c4aeaa6` |
| Old Faithful (`faithful`) | https://vincentarelbundock.github.io/Rdatasets/csv/datasets/faithful.csv | Rdatasets' page has no licence line; source "W. Härdle", reference "Härdle, W. (1991). Smoothing Techniques with Implementation in S. New York: Springer." R's `datasets` package: "License: Part of R" (R: GPL-2 or later) | 3 260 bytes | 272, columns `rownames, eruptions, waiting` | `5043db1e2c51c8e8fd67e0868c768ae589770cc76ad0ac0c5b7afd1fca31fc57` |
| Gapminder excerpt (`gapminder`) | https://vincentarelbundock.github.io/Rdatasets/csv/gapminder/gapminder.csv | Gapminder: "All Gapminder material linking here are freely available under the Creative Commons Attribution 4.0 International license." (https://www.gapminder.org/free-material/); the R package `gapminder` 1.0.1 by Jennifer Bryan: "License: CC0" (CRAN) | 89 519 bytes | 1704, 7 columns | `787a909f89c853d2b6ea02106c4e0d8f3f7f0f992ba36149af41c6b31817e425` |
| Maunga Whau (`volcano`) | https://vincentarelbundock.github.io/Rdatasets/csv/datasets/volcano.csv | R source `volcano.Rd`: "Digitized from a topographic map by Ross Ihaka. These data should not be regarded as accurate."; file header "Copyright 1995-2007 R Core Team / Distributed under GPL 2 or later" | 21 306 bytes | 87 × 61 heights | `4f4ccd84f23d21a959b52161e9a57924862bb9ba6277ad52811f9383988dddb5` |
| Anscombe's quartet (`anscombe`) | https://vincentarelbundock.github.io/Rdatasets/csv/datasets/anscombe.csv | R `datasets` (Part of R, GPL); F. J. Anscombe, The American Statistician 27(1), 17–21 (1973), doi:10.1080/00031305.1973.10478966 (Crossref) | 381 bytes | 11, 8 value columns | `02a87e7348a05d2fc235e79e6bd89a9e279110d9398e98e32975d82323eb535c` |
| Median household income by age, USA (Census table H-10 as tabulated by C. O. Wilke) | https://raw.githubusercontent.com/clauswilke/dviz.supp/master/data-raw/income_by_age/income_by_age.csv | Wilke's README: "Table H10 downloaded from: https://www.census.gov/data/tables/time-series/demo/income-poverty/historical-income-households.html (United States Census Bureau) Accessed: Feb. 11, 2018"; `dviz.supp`: "License: MIT + file LICENSE"; the Census table is a US government work | 1 278 bytes | 41 (+ header) | `b37d50a167fe51dcde8da1043a564076e4f45c336d37eb479ca1edaa6c5507b5` |
| CO₂ annual means, Mauna Loa (For the Curious 6) | https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.csv | file header: "These data are made freely available to the public and the scientific community …"; "File Creation: Thu Nov 19 14:14:39 2026" | 3 134 bytes | 67 years, 1959–2025 | `5df206a964928180284f38d0111f35899f016ee00b0a7d945a71659f663b5bdb` |

Not downloaded: `lectures/content/public/data/l07_gapminder.json` (in the repository)
was not used; `p07_gapminder.json` is rebuilt from the Rdatasets CSV above in the
same structure.

## Published numbers and sentences (opened 17 Dec 2026)

| What | Value / quote | Source |
|--|--|--|
| Flag letters (slide 3, *If asked*) | "D = failed duplicate check", "I = failed internal consistency check", "N = failed naught check", "X = failed bounds check" | GHCN-Daily readme.txt (above) |
| Source letters (data card) | "E = European Climate Assessment and Dataset (Klein Tank et al., 2002)", "r = All-Russian Research Institute of Hydrometeorological Information-World Data Center", "S = Global Summary of the Day (NCDC DSI-9618)" | readme.txt |
| Tukey's sentence (slide 2) | "The greatest value of a picture is when it forces us to notice what we never expected to see." Preface, page vi, of *Exploratory Data Analysis* (1977) | scan of the preface, https://rewberl.github.io/nr592/resources/tukey1977preface.pdf |
| Tufte's limits (slide 55) | "Lie Factors greater than 1.05 or less than .95 indicate substantial distortion, far beyond minor inaccuracies in plotting." p. 57 | *The Visual Display of Quantitative Information*, text scan at archive.org: https://ia800408.us.archive.org/15/items/tufte_visual_display_of_quantitative_information_low-res/tufte_visual_display_of_quantitative_information_low-res_text.pdf (a 2nd-edition scan; the page and the sentence are those of the book; the year 1983 is the first edition) |
| Colour-vision deficiency (slide 41) | "the prevalence of deficiency in European Caucasians is about 8% in men and about 0.4% in women"; J. Birch, J. Opt. Soc. Am. A 29(3), 313–320 (2012), doi:10.1364/JOSAA.29.000313 | PubMed abstract via https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22472762&rettype=abstract |
| Cleveland and McGill (slide 36) | J. Am. Stat. Assoc. 79(387), 531–554 (Sept. 1984), doi:10.1080/01621459.1984.10478080. The six groups: **UNVERIFIED** (the paper's text was not opened; see Unresolved) | Crossref https://api.crossref.org/works/10.1080/01621459.1984.10478080 |
| Kelvin (slide 44) | "One Celsius degree is an interval of 1 K, and zero degrees Celsius is 273.15 K." | https://www.nist.gov/pml/owm/si-units-temperature |
| LHCb candidate (slide 29) | LHCb, Eur. Phys. J. C 74 (2014) 2888, arXiv:1402.4430, doi:10.1140/epjc/s10052-014-2888-1; licence per Crossref https://creativecommons.org/licenses/by/4.0. Fig. 3a (`Fig_3a.pdf`, `hidef_Fig_3a.png`, 1200 × 861): P(n) against n, data points with a grey band, five generator lines (PYTHIA 6.426 LHCb, default, Perugia 0, Perugia NOCR; PHOJET 1.12), label "LHCb √s = 7 TeV", log y axis, **no lower panel**. The page offers PDF, PNG and `.C`, no EPS, and carries no licence line of its own | https://lhcbproject.web.cern.ch/Publications/LHCbProjectPublic/LHCb-PAPER-2013-070.html |

## Every number

Value = as the brief writes it (rounded to its decimals; the exact value is in
`p7.json`). From = the file of the table above. Agrees = the computed value, so
rounded, equals the brief's.

| Name | Value (as shown) | Unit | From | How | Brief | Agrees |
|--|--|--|--|--|--|--|
| `americas_2007_78_or_more` | [["United States", 78.2], ["Cuba", 78.3], ["Chile", 78.6], ["Puerto Rico", 78.7], ["Costa Rica", 78.8], ["Canada", 80.7]] | country, years | gapminder.csv | life expectancy 78 or more | [["United States", 78.2], ["Cuba", 78.3], ["Chile", 78.6], ["Puerto Rico", 78.7], ["Costa Rica", 78.8], ["Canada", 80.7]] | yes |
| `americas_2007_all` | [["Argentina", 75.32], ["Bolivia", 65.554], ["Brazil", 72.39], ["Canada", 80.653], ["Chile", 78.553], ["Colombia", 72.889], ["Costa Rica", 78.782], ["Cuba", 78.273], ["Dominican Republic", 72.235], ["Ecuador", 74.994]… | country, years | gapminder.csv | the 25 rows in alphabetical order (for viz_p07_lifeexp_*) | – | – |
| `americas_2007_below_70` | [["Haiti", 60.9], ["Bolivia", 65.6], ["Trinidad and Tobago", 69.8]] | country, years | gapminder.csv | below 70 | [["Haiti", 60.9], ["Bolivia", 65.6], ["Trinidad and Tobago", 69.8]] | yes |
| `americas_2007_count` | 25 | countries | gapminder.csv | continent Americas, 2007 | 25 | yes |
| `americas_2007_range` | [["Haiti", 60.9], ["Canada", 80.7]] | country, years | gapminder.csv | lowest, highest | [["Haiti", 60.9], ["Canada", 80.7]] | yes |
| `anscombe` | [[11, 9.0, 7.5, 0.82], [11, 9.0, 7.5, 0.82], [11, 9.0, 7.5, 0.82], [11, 9.0, 7.5, 0.82]] | points, mean x, mean y, r | anscombe.csv | each of the four tables | [[11, 9.0, 7.5, 0.82], [11, 9.0, 7.5, 0.82], [11, 9.0, 7.5, 0.82], [11, 9.0, 7.5, 0.82]] | yes |
| `bands4` | [7072, 13574, 11927, 9866] | days | LH000026730.csv | below 0, 0-10, 10-20, 20 and above (degC) | [7072, 13574, 11927, 9866] | yes |
| `bands4_pct` | [16.7, 32.0, 28.1, 23.2] | % | LH000026730.csv | the same / 42 439 | [16.7, 32.0, 28.1, 23.2] | yes |
| `bin2_0_2` | 3873 | days | LH000026730.csv | bin 0-2 degC | 3873 | yes |
| `bin2_20_22` | 2952 | days | LH000026730.csv | bin 20-22 degC | 2952 | yes |
| `bin_0_1` | 1857 | days | LH000026730.csv | bin 0-1 degC | 1857 | yes |
| `bin_10_11` | 997 | days | LH000026730.csv | bin 10-11 degC (the mean's bin) | 997 | yes |
| `bin_11_12` | 961 | days | LH000026730.csv | bin 11-12 degC, the lowest of the dip | 961 | yes |
| `bin_13_14` | [49, 37.0] | days | LH000026730.csv | draw 1 and expected, 13-14 degC | [49, 37.0] | yes |
| `bin_1_2` | 2016 | days | LH000026730.csv | bin 1-2 degC | 2016 | yes |
| `bin_20_21` | 1490 | days | LH000026730.csv | bin 20-21 degC | 1490 | yes |
| `bin_21_22` | 1462 | days | LH000026730.csv | bin 21-22 degC | 1462 | yes |
| `bin_31_32` | 112 | days | LH000026730.csv | bin 31-32 degC (slide 30) | 112 | yes |
| `bin_34_35` | 14 | days | LH000026730.csv | bin 34-35 degC (slide 30) | 14 | yes |
| `bin_35_36` | 1 | days | LH000026730.csv | bin 35-36 degC (slide 30) | 1 | yes |
| `bin_minus1_0` | 1242 | days | LH000026730.csv | bin -1 to 0 degC | 1242 | yes |
| `bins005_0_205` | [41, 20] | bins, empty bins | LH000026730.csv | 41 bins of 0.05 degC from 0.00 to 2.05, how many hold no value | [41, 20] | yes |
| `bins10_counts` | [29, 774, 6269, 13574, 11927, 9470, 396] | days | LH000026730.csv | bins of 10 degC from -30 to 40 | [29, 774, 6269, 13574, 11927, 9470, 396] | yes |
| `bins1_count` | 63 | bins | LH000026730.csv | bins of 1 degC from -27 to 36 | 63 | yes |
| `bins1_counts` | [1, 0, 5, 3, 7, 2, 11, 18, 21, 30, 39, 54, 80, 95, 122, 138, 177, 233, 316, 340, 435, 519, 637, 710, 866, 971, 1242, 1857, 2016, 1711, 1501, 1244, 1133, 1021, 1048, 1035, 1008, 997, 961, 997, 1046, 1137, 1207, 1346, 1… | days | LH000026730.csv | days per bin of 1 degC from -27 (left edge) to 35 | [1, 0, 5, 3, 7, 2, 11, 18, 21, 30, 39, 54, 80, 95, 122, 138, 177, 233, 316, 340, 435, 519, 637, 710, 866, 971, 1242, 1857, 2016, 1711, 1501, 1244, 1133, 1021, 1048, 1035, 1008, 997, 961, 997, 1046, 1137, 1207, 1346, 1… | yes |
| `bins1_empty` | [[-26, -25]] | degC | LH000026730.csv | the empty bin | [[-26, -25]] | yes |
| `bins1_with_days` | 62 | bins | LH000026730.csv | bins that hold a day | 62 | yes |
| `bins2_tallest` | [0, 3873] | degC, days | LH000026730.csv | tallest bin of 2 degC (left edge, days) | [0, 3873] | yes |
| `bins5_0_25` | [8329, 5245, 5138, 6789, 6506] | days | LH000026730.csv | bins of 5 degC: 0-5, 5-10, 10-15, 15-20, 20-25 | [8329, 5245, 5138, 6789, 6506] | yes |
| `bins_10_or_more` | 37 | bins | LH000026730.csv | bins with 10 days or more in draw 1 | 37 | yes |
| `bins_20_22_sum` | 2952 | days | LH000026730.csv | 1490 + 1462 (Quick check, slide 11) | 2952 | yes |
| `box_beyond_lower` | [-24.9, -25.0, -27.0] | degC | LH000026730.csv | values below the lower limit | [-24.9, -25.0, -27.0] | yes |
| `box_beyond_upper` | [] | degC | LH000026730.csv | values above the upper limit | [] | yes |
| `box_length` | 17.7 | degC | LH000026730.csv | Q3 - Q1 | 17.7 | yes |
| `box_limits` | [-24.85, 45.95] | degC | LH000026730.csv | Q1 - 1.5 box lengths, Q3 + 1.5 box lengths | [-24.85, 45.95] | yes |
| `box_whiskers` | [-24.8, 35.4] | degC | LH000026730.csv | last values inside the limits | [-24.8, 35.4] | yes |
| `cold_peak_nov_mar` | 1889 | days | LH000026730.csv | of the days at 1-2 degC, those of November to March | 1889 | yes |
| `cold_peak_nov_mar_pct` | 94 | % | LH000026730.csv | 1889 / 2016 | 94 | yes |
| `complete_years` | [86, 1918, 2009] | years, first, last | LH000026730.csv | years with 360 or more unflagged values | [86, 1918, 2009] | yes |
| `complete_years_coldest` | [1980, 8.0] | year, degC | LH000026730.csv | lowest yearly mean | [1980, 8.0] | yes |
| `complete_years_mean` | 10.3 | degC | LH000026730.csv | mean of the 86 yearly means | 10.3 | yes |
| `complete_years_warmest` | [1934, 12.5] | year, degC | LH000026730.csv | highest yearly mean | [1934, 12.5] | yes |
| `cy1_empty_share` | 0.8 | share | arithmetic (slide numbers) | steps of 0.5 mm in bins of 0.1 mm: 4 of every 5 bins empty | – | – |
| `cy3` | [15, 210, 240] | days | arithmetic (slide numbers) | 225 +- 15 | [15, 210, 240] | yes |
| `cy4` | [5.5, -2.2, -2.2] | days, bars | arithmetic (slide numbers) | bar of 30; pull unrounded; pull with the bar rounded to 5.5 | [5.5, -2.2, -2.2] | yes |
| `cy5` | [4, 8, 20] | units, 1 | arithmetic (slide numbers) | bars of 80, 84 from 76; lie factor | [4, 8, 20] | yes |
| `daily_0809_days` | [731, 731] | days | LH000026730.csv | days of 2008-2009, with a value | [731, 731] | yes |
| `daily_0809_max` | [31.0, "2009-07-19"] | degC, date | LH000026730.csv | highest | [31.0, "2009-07-19"] | yes |
| `daily_0809_min` | [-12.9, "2009-12-21"] | degC, date | LH000026730.csv | lowest | [-12.9, "2009-12-21"] | yes |
| `days_2025_to_aug24` | 236 | days | LH000026730.csv | 1 January to 24 August 2025 | 236 | yes |
| `days_20_2003_2009` | [85, 77, 96, 97, 96, 90, 93] | days | LH000026730.csv | maximum 20 degC or more | [85, 77, 96, 97, 96, 90, 93] | yes |
| `days_25_2003_2009` | [32, 20, 32, 36, 40, 24, 19] | days | LH000026730.csv | maximum 25 degC or more | [32, 20, 32, 36, 40, 24, 19] | yes |
| `days_30_or_more` | 396 | days | LH000026730.csv | maxima of 30 degC or more | 396 | yes |
| `days_below_minus20` | 29 | days | LH000026730.csv | maxima below -20 degC | 29 | yes |
| `days_without_tmax_2010_2024` | [62, 174] | days | LH000026730.csv | days of the year without an unflagged value, fewest and most, 2010-2024 | [62, 174] | yes |
| `default10_all_counts` | [3078, 26856, 12783, 0, 0, 0, 0, 0, 1, 1] | values | LH000026730.csv | numpy.histogram(all 42 719 values, bins=10) | [3078, 26856, 12783, 0, 0, 0, 0, 0, 1, 1] | yes |
| `default10_all_counts_edge_left` | [3142, 26963, 12612, 0, 0, 0, 0, 0, 1, 1] | values | LH000026730.csv | the same bins, an edge value counted into the bin on its LEFT (the design's 3142, 26 963, 12 612) | [3142, 26963, 12612, 0, 0, 0, 0, 0, 1, 1] | yes |
| `default10_all_first_three` | 42717 | values | LH000026730.csv | the three full bars together | 42717 | yes |
| `default10_all_range` | [-27.0, 198.0, 22.5] | degC | LH000026730.csv | lowest edge, highest edge, width | [-27.0, 198.0, 22.5] | yes |
| `default10_unflagged_counts` | [23, 205, 1067, 3564, 9701, 6591, 6838, 8870, 4945, 635] | values | LH000026730.csv | numpy.histogram(42 439 unflagged, bins=10) | [23, 205, 1067, 3564, 9701, 6591, 6838, 8870, 4945, 635] | yes |
| `default10_unflagged_width` | 6.24 | degC | LH000026730.csv | (35.4 - (-27.0)) / 10 | 6.24 | yes |
| `density_0_2` | 0.0456 | per degC | LH000026730.csv | 3873 / 42 439 / 2 degC | 0.0456 | yes |
| `density_0_5` | 0.039 | per degC | LH000026730.csv | 8329 / 42 439 / 5 degC | 0.039 | yes |
| `density_1_2` | 0.0475 | per degC | LH000026730.csv | 2016 / 42 439 / 1 degC | 0.0475 | yes |
| `density_area_check` | [1.0, 1.0] | 1 | LH000026730.csv | width x height of all bars added up, bins of 1 and 2 degC | [1.0, 1.0] | yes |
| `dip_lowest_bin` | [11, 12, 961] | degC, degC, days | LH000026730.csv | lowest bin between the two peaks | [11, 12, 961] | yes |
| `distance_20_21` | 14.3 | days | LH000026730.csv | 67 - 52.7 | 14.3 | yes |
| `distinct_values` | 566 | values | LH000026730.csv | different values among the 42 439 | 566 | yes |
| `draw1_20_21` | [67, 8.2] | days | LH000026730.csv | count and its bar | [67, 8.2] | yes |
| `draw1_bar_1_2` | [69, 8.3, 60.7, 77.3] | days | LH000026730.csv | 69, square root of 69, its two ends | [69, 8.3, 60.7, 77.3] | yes |
| `draw1_bin_10_11` | 35 | days | LH000026730.csv | draw 1, bin 10-11 degC | 35 | yes |
| `draw1_bins_with_days` | 52 | bins | LH000026730.csv | bins of 1 degC holding a day in draw 1 | 52 | yes |
| `draw1_mean` | 10.8 | degC | LH000026730.csv | mean of draw 1 | 10.8 | yes |
| `draw1_r` | [0.96, 0.92, 0.09] | r | LH000026730.csv | draw 1: max against max of the day before, the minimum, precipitation | [0.96, 0.92, 0.09] | yes |
| `draw1_r_days` | [1449, 1367, 1297] | days | LH000026730.csv | days with both values | [1449, 1367, 1297] | yes |
| `draw1_range` | [-19.8, 33.1] | degC | LH000026730.csv | lowest and highest of draw 1 | [-19.8, 33.1] | yes |
| `draw1_tallest` | [[1, 69], [20, 67], [0, 63], [18, 59]] | left edge degC, days | LH000026730.csv | four tallest bins of draw 1 | [[1, 69], [20, 67], [0, 63], [18, 59]] | yes |
| `draw1_with_snow` | 72 | days | LH000026730.csv | of the 1236, those with an unflagged snow depth (read as: of the 1236 days of the scatter; see also draw1_with_snow_all) | 72 | yes |
| `draw1_with_snow_all` | 107 | days | LH000026730.csv | of all 1500 days of draw 1, those with an unflagged snow depth (the brief's 72 counts the 1236) | – | – |
| `draws_bin_1_2_first10` | [69, 69, 74, 69, 90, 77, 63, 55, 82, 76] | days | LH000026730.csv | bin 1-2 degC in draws 1-10 | [69, 69, 74, 69, 90, 77, 63, 55, 82, 76] | yes |
| `draws_bin_1_2_mean` | 70.6 | days | LH000026730.csv | mean over 200 draws | 70.6 | yes |
| `draws_bin_1_2_range` | [51, 92] | days | LH000026730.csv | bin 1-2 degC over all 200 draws | [51, 92] | yes |
| `draws_bin_1_2_sd` | [8.1, 8.1] | days | LH000026730.csv | standard deviation over 200 draws, divided by N and by N-1 | [8.1, 8.1] | yes |
| `draws_inside_bar1` | [140, 199, 70] | draws, of, % | LH000026730.csv | other draws whose count lies within 69 +- 8.31 | [140, 199, 70] | yes |
| `draws_inside_bar1_20_21` | 39 | draws | LH000026730.csv | other draws inside 67 +- 8.19 | 39 | yes |
| `draws_inside_running_2_11` | [[2, 69, 1, 1], [3, 74, 2, 2], [4, 69, 3, 3], [5, 90, 3, 4], [6, 77, 4, 5], [7, 63, 5, 6], [8, 55, 5, 7], [9, 82, 5, 8], [10, 76, 6, 9], [11, 73, 7, 10]] | draw, count, inside, of | LH000026730.csv | after each of draws 2 to 11 | [[2, 69, 1, 1], [3, 74, 2, 2], [4, 69, 3, 3], [5, 90, 3, 4], [6, 77, 4, 5], [7, 63, 5, 6], [8, 55, 5, 7], [9, 82, 5, 8], [10, 76, 6, 9], [11, 73, 7, 10]] | yes |
| `edge_values` | [64, 171] | values | LH000026730.csv | values exactly at -4.5 and 18.0 degC | [64, 171] | yes |
| `even_tenth_share_1900` | 0.66 | share | LH000026730.csv | share of even tenths in 1900 | 0.66 | yes |
| `even_tenth_share_1900_1920` | 90 | % | LH000026730.csv | the same, 1900-1920 | 90 | yes |
| `even_tenth_share_1905_1910` | 100 | % | LH000026730.csv | the same, 1905-1910 | 100 | yes |
| `even_tenth_share_1905_1910_by_year` | [1.0, 1.0, 1.0, 1.0, 1.0, 1.0] | share | LH000026730.csv | each year 1905-1910 | [1.0, 1.0, 1.0, 1.0, 1.0, 1.0] | yes |
| `even_tenth_share_all` | 58 | % | LH000026730.csv | values ending in an even tenth | 58 | yes |
| `even_tenth_share_from_1918` | [0.45, 0.53, 0.65] | share | LH000026730.csv | min, mean, max of the yearly shares from 1918 (the brief says 'about 0.5 from 1918') | – | – |
| `expected_20_21` | 52.7 | days | LH000026730.csv | 1490 / 42 439 x 1500 | 52.7 | yes |
| `expected_bin_1_2` | 71.3 | days | LH000026730.csv | 2016 / 42 439 x 1500 | 71.3 | yes |
| `faithful_after_eruption` | [97, 54.5, 175, 80.0] | waits, min, waits, min | faithful.csv | waits in the same row as an eruption shorter than 3 min, and 3 min or longer | [97, 54.5, 175, 80.0] | yes |
| `faithful_bins_10` | [21, 56, 26, 77, 80, 12] | eruptions | faithful.csv | bins of 10 min from 40 | [21, 56, 26, 77, 80, 12] | yes |
| `faithful_bins_1_range` | [0, 15] | eruptions | faithful.csv | bins of 1 min from 43 to 96: fewest and most | [0, 15] | yes |
| `faithful_bins_20` | [77, 103, 92] | eruptions | faithful.csv | bins of 20 min from 40 | [77, 103, 92] | yes |
| `faithful_bins_5` | [1, 20, 32, 24, 17, 9, 23, 54, 57, 23, 11, 1] | eruptions | faithful.csv | bins of 5 min from 40 | [1, 20, 32, 24, 17, 9, 23, 54, 57, 23, 11, 1] | yes |
| `faithful_default10` | [5.3, 16, 28, 26, 24, 9, 23, 62, 55, 23, 6] | min, eruptions | faithful.csv | numpy.histogram(waiting, bins=10): width and counts | [5.3, 16, 28, 26, 24, 9, 23, 62, 55, 23, 6] | yes |
| `faithful_r` | 0.9 | r | faithful.csv | eruptions against waiting | 0.9 | yes |
| `faithful_rows` | 272 | rows | faithful.csv | eruptions | 272 | yes |
| `faithful_split_68` | [100, 54.8, 172, 80.3] | waits, min, waits, min | faithful.csv | below 68 min and from 68 min | [100, 54.8, 172, 80.3] | yes |
| `faithful_waiting_distinct` | 51 | values | faithful.csv | different waits | 51 | yes |
| `faithful_waiting_mean` | 70.9 | min | faithful.csv | mean wait | 70.9 | yes |
| `faithful_waiting_median` | 76 | min | faithful.csv | course rule: 136 places, halfway between 136th and 137th | 76 | yes |
| `faithful_waiting_range` | [43, 96] | min | faithful.csv | lowest, highest | [43, 96] | yes |
| `faithful_waiting_sd` | [13.6, 13.6] | min | faithful.csv | SD, N and N-1 | [13.6, 13.6] | yes |
| `farthest_two` | [[20, 1.75], [13, 1.7]] | left edge, pull | LH000026730.csv | the two largest \|pull\| | [[20, 1.75], [13, 1.7]] | yes |
| `ftc10_pie` | {"back_band": 2, "front_ink": 0.38, "front_share": 0.167, "inks": [0.38, 0.27, 0.121, 0.229], "lie_factor_front_back": -0.993} | share, ratio | LH000026730.csv | front wedge (below 0 degC) share of the days, share of the ink; lie factor front against the back wedge; geometry of figures/src/reading.py pie3d (tilt 28 deg, distance 3.2, depth 0.32) | – | – |
| `ftc11_window` | [10.6, 11.8, 1.2, -1.0] | degC | LH000026730.csv | yearly means 2004, 2007; change 2004->2007, 2007->2009 | [10.6, 11.8, 1.2, -1.0] | yes |
| `ftc5_july` | [23.8, 57.0, 19] | degC, mm, Julys | LH000026730.csv | 1991-2009: mean July daily maximum; mean of the 19 July totals of the days that have a precipitation (empty days count as nothing) | [23.8, 57.0, 19] | yes |
| `ftc5_july_complete` | [2, 108.1, 329] | Julys, mm, days | LH000026730.csv | Julys 1991-2009 with every day's precipitation; their mean total; July days with a precipitation (of 589) | – | – |
| `ftc5_monthly` | {"months_complete": [4, 4, 5, 4, 3, 4, 2, 5, 4, 4, 6, 5], "prcp": [40.2, 35.4, 36.9, 38.9, 42.8, 40.6, 57.0, 46.3, 46.5, 50.6, 35.6, 43.3], "tmax": [-1.0, -0.6, 4.0, 12.5, 18.0, 21.2, 23.8, 22.9, 17.2, 10.1, 3.3, -0.3]} | degC, mm | LH000026730.csv | 1991-2009 monthly means of the daily maximum and of the monthly precipitation total (days without a value count as nothing); months_complete: months with every day measured | – | – |
| `ftc6_co2` | {"1960": 316.91, "1990": 354.45, "2000": 369.71, "2005": 379.98, "2025": 427.35} | ppm | co2_annmean_mlo.csv | NOAA GML annual means at Mauna Loa | – | – |
| `ftc6_co2_rates` | [1.3, 2.3] | ppm a year | co2_annmean_mlo.csv | 1960->2000 and 2000->2025 | [1.3, 2.3] | yes |
| `ftc6_co2_steps` | [15.3, 1.53, 10.3, 2.05, -0.95] | ppm, ppm a year, ppm, ppm a year, 1 | co2_annmean_mlo.csv | 1990->2000 rise and rate; 2000->2005 rise and rate; lie factor of the equal steps | [15.3, 1.53, 10.3, 2.05, -0.95] | yes |
| `gap_2022` | ["2022-08-30", "2022-10-04", 36] | dates, days | LH000026730.csv | the run of days without a value after 29 August 2022 | ["2022-08-30", "2022-10-04", 36] | yes |
| `gap_2022_edges` | [28.1, 14.2] | degC | LH000026730.csv | 29 August and 5 October 2022 | [28.1, 14.2] | yes |
| `gap_2022_line_at_sep15` | 22 | degC | LH000026730.csv | the straight line from 29 Aug (28.1) to 5 Oct (14.2) read at 15 September 2022 (the note of slide 59 says 'about 22 degC') | 22 | yes |
| `gapminder_2007_first_tenth` | [66, 65] | countries | gapminder.csv | of 142: income below 5000 US$ (a tenth of a 0-50 000 axis); below a tenth of the highest | – | – |
| `gapminder_2007_gdp_range` | [278, 49357] | US$ | gapminder.csv | lowest and highest income per person, 2007 | – | – |
| `gapminder_2007_rows` | 142 | rows | gapminder.csv | rows of 2007 | 142 | yes |
| `gapminder_columns` | ["rownames", "country", "continent", "year", "lifeExp", "pop", "gdpPercap"] | names | gapminder.csv | header | ["rownames", "country", "continent", "year", "lifeExp", "pop", "gdpPercap"] | yes |
| `gapminder_countries` | [142, 1952, 2007] | countries, first, last year | gapminder.csv | distinct | [142, 1952, 2007] | yes |
| `gapminder_rows` | 1704 | rows | gapminder.csv | rows of gapminder.csv | 1704 | yes |
| `highest` | [35.4, "1959-07-13"] | degC, date | LH000026730.csv | highest unflagged value and its date | [35.4, "1959-07-13"] | yes |
| `hist_json_entries` | 625 | entries | LH000026730.csv | tenths from -27.0 to 35.4 | 625 | yes |
| `ice_2015` | [8, 239, 41] | days | LH000026730.csv | 2015: ice days, measured days, measured in Jan+Feb+Dec (of 90) | [8, 239, 41] | yes |
| `ice_days_2003_2009` | [58, 56, 65, 64, 46, 28, 53] | days | LH000026730.csv | maximum below 0 degC | [58, 56, 65, 64, 46, 28, 53] | yes |
| `ice_days_2003_2025` | [58, 56, 65, 64, 46, 28, 53, 44, 27, 36, 39, 30, 8, 12, 17, 50, 21, 9, 38, 21, 9, 13, 17] | days | LH000026730.csv | unflagged maxima below 0 degC per year | [58, 56, 65, 64, 46, 28, 53, 44, 27, 36, 39, 30, 8, 12, 17, 50, 21, 9, 38, 21, 9, 13, 17] | yes |
| `income_by_age_2016` | [["15 to 24", 41655], ["25 to 34", 60932], ["35 to 44", 74481], ["45 to 54", 77213], ["55 to 64", 65239], ["65 to 74", 49072], ["75 and over", 31313]] | age group, US$ | income_by_age.csv | US Census Bureau table H-10 as tabulated by C. O. Wilke (dviz.supp), year 2016, all races | – | – |
| `income_by_age_2016_thousands` | [42, 61, 74, 77, 65, 49, 31] | thousand US$ | income_by_age.csv | the same in thousands (slide 46 quotes 15-24, 45-54, 75+) | [42, 61, 74, 77, 65, 49, 31] | yes |
| `july2025_blank_days` | [3, 9, 10, 14, 30] | day of July | LH000026730.csv | days with no value | [3, 9, 10, 14, 30] | yes |
| `july2025_empty_bins_17_29` | [18, 19] | left edge degC | LH000026730.csv | empty bins between 17 and 29 degC | [18, 19] | yes |
| `july2025_first_three` | [21.8, 27.3, 22.9] | degC | LH000026730.csv | first three values (slide 7) | [21.8, 27.3, 22.9] | yes |
| `july2025_measured` | 26 | days | LH000026730.csv | July 2025 with an unflagged TMAX | 26 | yes |
| `july2025_rows` | [31, 26, 5] | rows | LH000026730.csv | rows read, values placed, rows without a value | [31, 26, 5] | yes |
| `july2025_sum` | 642.8 | degC | LH000026730.csv | sum of the 26 values | 642.8 | yes |
| `july2025_tally_1c` | [[17, 1], [20, 1], [21, 2], [22, 2], [23, 2], [24, 4], [25, 6], [26, 3], [27, 3], [28, 2]] | left edge degC, days | LH000026730.csv | bins of 1 degC | [[17, 1], [20, 1], [21, 2], [22, 2], [23, 2], [24, 4], [25, 6], [26, 3], [27, 3], [28, 2]] | yes |
| `july2025_tally_2c` | [[16, 1], [20, 3], [22, 4], [24, 10], [26, 6], [28, 2]] | left edge degC, days | LH000026730.csv | bins of 2 degC (slide 9 Do) | [[16, 1], [20, 3], [22, 4], [24, 10], [26, 6], [28, 2]] | yes |
| `july2025_values` | [21.8, 27.3, 22.9, 21.9, 27.8, 28.0, 24.8, 20.2, 24.8, 26.5, 26.2, 25.3, 23.3, 26.4, 25.8, 24.9, 25.9, 28.2, 22.6, 25.7, 25.4, 25.6, 27.0, 24.5, 23.0, 17.0] | degC | LH000026730.csv | the 26 values in date order | [21.8, 27.3, 22.9, 21.9, 27.8, 28.0, 24.8, 20.2, 24.8, 26.5, 26.2, 25.3, 23.3, 26.4, 25.8, 24.9, 25.9, 28.2, 22.6, 25.7, 25.4, 25.6, 27.0, 24.5, 23.0, 17.0] | yes |
| `july_2006_2007_kelvin` | [300.2, 294.8] | K | LH000026730.csv | degC + 273.15 | [300.2, 294.8] | yes |
| `july_2006_2007_two_decimals` | [27.08, 21.61] | degC | LH000026730.csv | the two July means | [27.08, 21.61] | yes |
| `july_days_2005_2009` | [31, 31, 31, 31, 31] | days | LH000026730.csv | July days measured | [31, 31, 31, 31, 31] | yes |
| `july_means_2005_2009` | [24.9, 27.1, 21.6, 22.7, 23.2] | degC | LH000026730.csv | July mean of the daily maximum | [24.9, 27.1, 21.6, 22.7, 23.2] | yes |
| `july_ratio_celsius` | 1.25 | ratio | LH000026730.csv | 27.1 / 21.6 | 1.25 | yes |
| `july_ratio_kelvin` | 1.02 | ratio | LH000026730.csv | 300.2 / 294.8 | 1.02 | yes |
| `just_outside_one_bar` | [[16, 1.001], [24, 1.018], [18, 1.027]] | left edge, |pull| | LH000026730.csv | bins just beyond one bar | [[16, 1.001], [24, 1.018], [18, 1.027]] | yes |
| `lowest` | [-27.0, "1956-01-31"] | degC, date | LH000026730.csv | lowest unflagged value and its date | [-27.0, "1956-01-31"] | yes |
| `mean` | 10.44 | degC | LH000026730.csv | sum of the 42 439 values / 42 439 | 10.44 | yes |
| `mean_slide` | 10.4 | degC | LH000026730.csv | the same, one decimal | 10.4 | yes |
| `measured_days_2003_2025` | [365, 366, 365, 365, 363, 366, 365, 241, 266, 242, 238, 247, 239, 260, 273, 285, 300, 304, 291, 191, 215, 277, 186] | days | LH000026730.csv | unflagged values per year (for the hollow bars) | – | – |
| `measured_days_2010_2024_range` | [191, 304] | days | LH000026730.csv | fewest and most, 2010-2024 | [191, 304] | yes |
| `measured_days_2010_2025` | [241, 266, 242, 238, 247, 239, 260, 273, 285, 300, 304, 291, 191, 215, 277, 186] | days | LH000026730.csv | unflagged values per year | [241, 266, 242, 238, 247, 239, 260, 273, 285, 300, 304, 291, 191, 215, 277, 186] | yes |
| `measured_days_2022_jul_sep` | [9, 7, 0] | days | LH000026730.csv | July, August, September 2022 | [9, 7, 0] | yes |
| `measured_days_2022_jun_oct` | [25, 9, 7, 0, 21] | days | LH000026730.csv | unflagged values per month, June to October 2022 (seminar gaps.py) (the seminar quotes July 9, August 7, September 0) | – | – |
| `median` | 10.5 | degC | LH000026730.csv | course rule: 1/2 x 42 439 = 21219.5 places | 10.5 | yes |
| `median_position` | 21220 | place | LH000026730.csv | the place taken by the course rule | 21220 | yes |
| `monthly_complete_1956` | true | bool | LH000026730.csv | every month of 1956 has a value on every day | true | yes |
| `monthly_complete_2008` | true | bool | LH000026730.csv | every month of 2008 has a value on every day | true | yes |
| `monthly_days` | [3560, 3346, 3701, 3601, 3720, 3580, 3643, 3594, 3352, 3558, 3358, 3426] | days | LH000026730.csv | values per month | [3560, 3346, 3701, 3601, 3720, 3580, 3643, 3594, 3352, 3558, 3358, 3426] | yes |
| `monthly_means` | [-2.8, -1.6, 3.2, 11.0, 17.9, 21.2, 22.9, 22.0, 17.1, 10.2, 3.4, -0.7] | degC | LH000026730.csv | mean of all unflagged values of each month | [-2.8, -1.6, 3.2, 11.0, 17.9, 21.2, 22.9, 22.0, 17.1, 10.2, 3.4, -0.7] | yes |
| `monthly_means_1956` | [-1.8, -9.1, 1.7, 7.1, 17.85, 24.9, 21.5, 19.8, 16.5, 10.0, -0.3, 0.0] | degC | LH000026730.csv | monthly means of 1956, each to the decimals the brief uses | [-1.8, -9.1, 1.7, 7.1, 17.85, 24.9, 21.5, 19.8, 16.5, 10.0, -0.3, 0.0] | yes |
| `monthly_means_1956_exact` | ["-564/310", "-2626/290", "520/310", "2132/300", "5532/310", "7482/300", "6671/310", "6149/310", "4940/300", "3107/310", "-101/300", "0/310"] | degC (fraction) | LH000026730.csv | the monthly means of 1956 as exact fractions (sum of tenths / (10 x days)) | – | – |
| `monthly_means_2008` | [0.2, 3.2, 5.1, 13.9, 16.6, 21.5, 22.75, 22.9, 16.0, 11.8, 4.6, 1.3] | degC | LH000026730.csv | monthly means of 2008, each to the decimals the brief uses | [0.2, 3.2, 5.1, 13.9, 16.6, 21.5, 22.75, 22.9, 16.0, 11.8, 4.6, 1.3] | yes |
| `monthly_means_2008_exact` | ["49/310", "939/290", "1577/310", "4173/300", "5151/310", "6448/300", "7051/310", "7102/310", "4788/300", "3658/310", "1387/300", "398/310"] | degC (fraction) | LH000026730.csv | the monthly means of 2008 as exact fractions (sum of tenths / (10 x days)) | – | – |
| `parallel_r_all_pairs` | {"max_diff": 0.6109659696697486, "max_prcp": 0.0853436517099866, "min_prcp": 0.16655386638200503} | r | LH000026730.csv | the other pairs, for a different axis order | – | – |
| `parallel_r_neighbours` | [0.92, 0.26, -0.13] | r | LH000026730.csv | the 1236 days: max-min, min-(max-min), (max-min)-precipitation (axis order of For the Curious 13) | – | – |
| `pull_20_21` | 1.75 | bars | LH000026730.csv | unrounded | 1.75 | yes |
| `pull_20_21_slide` | 1.7 | bars | LH000026730.csv | (67 - 52.7) / 8.2 | 1.7 | yes |
| `pull_20_21_slide_2dp` | 1.74 | bars | LH000026730.csv | the same, two decimals | 1.74 | yes |
| `q1` | 1.7 | degC | LH000026730.csv | course rule: 1/4 x 42 439 = 10609.75 places | 1.7 | yes |
| `q1_position` | 10610 | place | LH000026730.csv | the place taken by the course rule | 10610 | yes |
| `q3` | 19.4 | degC | LH000026730.csv | course rule: 3/4 x 42 439 = 31829.25 places | 19.4 | yes |
| `q3_position` | 31830 | place | LH000026730.csv | the place taken by the course rule | 31830 | yes |
| `qc14_width` | 6.24 | degC | arithmetic (slide numbers) | (35.4 - (-27.0)) / 10 | 6.24 | yes |
| `qc22` | [30, 42, 12] | days | arithmetic (slide numbers) | 36 +- 6; four times the days: bar of 144 | [30, 42, 12] | yes |
| `quartiles_statistics_module` | [[1.7, 10.5, 19.4], [1.7, 10.5, 19.4]] | degC | LH000026730.csv | statistics.quantiles(n=4), methods exclusive and inclusive | [[1.7, 10.5, 19.4], [1.7, 10.5, 19.4]] | yes |
| `r_max_min` | [0.92, 38901] | r, days | LH000026730.csv | maximum against the unflagged minimum | [0.92, 38901] | yes |
| `r_max_prcp` | [0.1, 36578] | r, days | LH000026730.csv | maximum against the unflagged precipitation | [0.1, 36578] | yes |
| `r_max_prevday` | [0.96, 41246] | r, days | LH000026730.csv | maximum against the unflagged maximum of the day before | [0.96, 41246] | yes |
| `r_snow_max_djf` | [-0.26, 2399] | r, days | LH000026730.csv | snow depth against the maximum, December to February, unflagged both | [-0.26, 2399] | yes |
| `record_bytes` | 6119696 | bytes | LH000026730.csv | size of LH000026730.csv as downloaded | 6119696 | yes |
| `record_columns` | 16 | columns | LH000026730.csv | fields of the header line | 16 | yes |
| `record_first_date` | "1881-01-01" | date | LH000026730.csv | first DATE | "1881-01-01" | yes |
| `record_last_date` | "2025-08-24" | date | LH000026730.csv | last DATE | "2025-08-24" | yes |
| `record_rows` | 51041 | rows | LH000026730.csv | data rows of the CSV (header not counted) | 51041 | yes |
| `record_station` | ["54.6331", "25.1", "156.0", "VILNIUS, LH"] | deg, deg, m, name | LH000026730.csv | LATITUDE, LONGITUDE, ELEVATION, NAME of the first row | ["54.6331", "25.1", "156.0", "VILNIUS, LH"] | yes |
| `row_verbatim_1959_07_13` | "\"LH000026730\",\"1959-07-13\",\"54.6331\",\"25.1\",\"156.0\",\"VILNIUS, LH\",\"    0\",\",,r\",,,\"  354\",\",,r\",\"  223\",\",,r\",\"  292\",\",,r\"" | text | LH000026730.csv | the line of 13 July 1959, verbatim | "\"LH000026730\",\"1959-07-13\",\"54.6331\",\"25.1\",\"156.0\",\"VILNIUS, LH\",\"    0\",\",,r\",,,\"  354\",\",,r\",\"  223\",\",,r\",\"  292\",\",,r\"" | yes |
| `running_mean_21` | [-4.3, 24.6] | degC | LH000026730.csv | centred mean over 21 days, the window cut at 1 Jan 2008 and 31 Dec 2009, lowest and highest | [-4.3, 24.6] | yes |
| `running_mean_21_full_windows` | [-4.0, 24.6] | degC | LH000026730.csv | the same with full windows only | – | – |
| `running_mean_61` | [-1.9, 23.2] | degC | LH000026730.csv | centred mean over 61 days, the window cut at 1 Jan 2008 and 31 Dec 2009, lowest and highest | [-1.9, 23.2] | yes |
| `running_mean_61_full_windows` | [-1.9, 23.2] | degC | LH000026730.csv | the same with full windows only | – | – |
| `runs` | [1193, 348, 11399] | runs, single-day runs, longest (days) | LH000026730.csv | runs of consecutive days with an unflagged value | [1193, 348, 11399] | yes |
| `rwanda_1992` | 23.6 | years | gapminder.csv | Rwanda, 1992, lifeExp | 23.6 | yes |
| `scatter4_days` | 1236 | days | LH000026730.csv | draw-1 days with max, min and precipitation | 1236 | yes |
| `scatter4_min_range` | [-31.7, 19.6] | degC | LH000026730.csv | minimum of those days | [-31.7, 19.6] | yes |
| `scatter4_prcp` | [655, 33.2] | days, mm | LH000026730.csv | days with 0 precipitation, largest precipitation | [655, 33.2] | yes |
| `seminar_sample_bin_1_2` | [64, 8.0] | days | LH000026730.csv | random.seed(7); random.sample(values, 1500): bin 1-2 degC and its bar | – | – |
| `share_0_2` | 0.0913 | share | LH000026730.csv | 3873 / 42 439 | 0.0913 | yes |
| `share_0_5` | 0.196 | share | LH000026730.csv | 8329 / 42 439 | 0.196 | yes |
| `share_20_21` | 0.0351 | share | LH000026730.csv | 1490 / 42 439 | 0.0351 | yes |
| `slide31` | 100 | times | arithmetic (slide numbers) | two tenfold steps | 100 | yes |
| `slide37_areas` | [3.14, 12.56, 6.24, 1.99] | squares | arithmetic (slide numbers) | 3.14 x r x r for r = 1, 2, 1.41; 1.41 x 1.41 | [3.14, 12.56, 6.24, 1.99] | yes |
| `slide37_ratio` | 2.0 | ratio | arithmetic (slide numbers) | 6.24 / 3.14 | 2.0 | yes |
| `slide41_room_of_40` | 1.68 | people | arithmetic (slide numbers) | 20 men x 8% + 20 women x 0.4% (Birch 2012) (the note says 'one or two people') | – | – |
| `slide54_bars_at_88` | [9, 2, 4.5, 1.08] | units, ratio | arithmetic (slide numbers) | bars of 2006 and 2008 on an axis from 88; their ratio; ratio of the values | [9, 2, 4.5, 1.08] | yes |
| `slide55_lie_factor` | [0.078, 3.5, 45.0, 1.0] | 1 | arithmetic (slide numbers) | effect in data, effect shown, lie factor, from 0 | [0.078, 3.5, 45, 1.0] | yes |
| `slide55_lie_factor_slide` | 45 | 1 | arithmetic (slide numbers) | 3.5 / 0.078 | 45 | yes |
| `slide56_circles` | [1.41, 2.0, 2.4] | ratio | arithmetic (slide numbers) | 2005 / 2007 ice days; circle area ratio; lie factor | [1.41, 2.0, 2.4] | yes |
| `slide56_circles_lf_slide` | 2.4 | 1 | arithmetic (slide numbers) | 1.0 / 0.41 | 2.4 | yes |
| `slide57_changes` | [-40, 15, -0.38] | %, %, 1 | arithmetic (slide numbers) | 2007->2008 yearly, total; lie factor | [-40, 15, -0.38] | yes |
| `slide57_running_total` | [32, 52, 84, 120, 160, 184, 203] | days | arithmetic (slide numbers) | days of 25 degC or more added up from 2003 | [32, 52, 84, 120, 160, 184, 203] | yes |
| `slide60` | [2, 25] | ratio, 1 | arithmetic (slide numbers) | bars 50 and 52 from 48: length ratio; lie factor | [2, 25] | yes |
| `snwd_rows` | [3889, "1973-01-04"] | rows, date | LH000026730.csv | rows with an unflagged snow depth, the first | [3889, "1973-01-04"] | yes |
| `snwd_rows_any` | 3901 | rows | LH000026730.csv | rows with any snow depth, flagged ones included (12 carry G, O or W) | – | – |
| `sqrt69_squared` | 68.89 | days | LH000026730.csv | 8.3 x 8.3 | 68.89 | yes |
| `tenths_0_to_2_present` | 21 | values | LH000026730.csv | different tenths between 0.0 and 2.0 that occur | 21 | yes |
| `tmax_X_values` | [["1904-07-10", 168.0], ["1911-08-27", 198.0]] | date, degC | LH000026730.csv | the two X-flagged values | [["1904-07-10", 168.0], ["1911-08-27", 198.0]] | yes |
| `tmax_empty_rows` | 8322 | rows | LH000026730.csv | rows whose TMAX field is empty | 8322 | yes |
| `tmax_first_date` | "1900-01-01" | date | LH000026730.csv | first date with a TMAX | "1900-01-01" | yes |
| `tmax_flag_D` | 62 | values | LH000026730.csv | quality flag D | 62 | yes |
| `tmax_flag_D_years` | [1914] | years | LH000026730.csv | years of the D-flagged values | [1914] | yes |
| `tmax_flag_I` | 210 | values | LH000026730.csv | quality flag I | 210 | yes |
| `tmax_flag_N` | 6 | values | LH000026730.csv | quality flag N | 6 | yes |
| `tmax_flag_X` | 2 | values | LH000026730.csv | quality flag X | 2 | yes |
| `tmax_flag_other` | 0 | values | LH000026730.csv | other flags | 0 | yes |
| `tmax_flagged` | 280 | values | LH000026730.csv | TMAX with a letter in the 2nd field of TMAX_ATTRIBUTES | 280 | yes |
| `tmax_flagged_range` | [-22.6, 198.0] | degC | LH000026730.csv | lowest and highest flagged value | [-22.6, 198.0] | yes |
| `tmax_highest_raw` | 1980 | tenths of degC | LH000026730.csv | the largest raw TMAX (the machine's axis 'left in tenths' runs to it) | 1980 | yes |
| `tmax_rows` | 42719 | values | LH000026730.csv | rows whose TMAX field is not empty | 42719 | yes |
| `tmax_source_E` | 11675 | values | LH000026730.csv | third field of TMAX_ATTRIBUTES = E | 11675 | yes |
| `tmax_source_S` | 4055 | values | LH000026730.csv | third field of TMAX_ATTRIBUTES = S | 4055 | yes |
| `tmax_source_other` | 0 | values | LH000026730.csv | any other source letter | 0 | yes |
| `tmax_source_r` | 26989 | values | LH000026730.csv | third field of TMAX_ATTRIBUTES = r | 26989 | yes |
| `tmax_unflagged` | 42439 | values | LH000026730.csv | TMAX present and unflagged | 42439 | yes |
| `tmax_years_without` | [1881, 1882, 1883, 1884, 1885, 1886, 1887, 1888, 1889, 1890, 1891, 1892, 1893, 1894, 1895, 1896, 1897, 1898, 1899, 1916, 1917] | years | LH000026730.csv | years 1881-2025 with no TMAX at all | [1881, 1882, 1883, 1884, 1885, 1886, 1887, 1888, 1889, 1890, 1891, 1892, 1893, 1894, 1895, 1896, 1897, 1898, 1899, 1916, 1917] | yes |
| `unflagged_2007` | [363, 2] | days, flagged | LH000026730.csv | 2007: unflagged days, flagged values | [363, 2] | yes |
| `volcano` | [87, 61, 94, 195] | rows, columns, m, m | volcano.csv | R volcano: grid size, lowest and highest height | [87, 61, 94, 195] | yes |
| `warm_peak_may_sep` | 1369 | days | LH000026730.csv | of the days at 20-21 degC, those of May to September | 1369 | yes |
| `warm_peak_may_sep_pct` | 92 | % | LH000026730.csv | 1369 / 1490 | 92 | yes |
| `weekgrid_coldest` | [["1987-01-08", "1987-01-14", -16.8], ["1929-02-05", "1929-02-11", -16.4]] | dates, degC | LH000026730.csv | two coldest weeks | [["1987-01-08", "1987-01-14", -16.8], ["1929-02-05", "1929-02-11", -16.4]] | yes |
| `weekgrid_filled` | [4582, 4628] | cells | LH000026730.csv | weeks with 4 or more measured days, 1921-2009 | [4582, 4628] | yes |
| `weekgrid_warmest` | [["1963-07-30", "1963-08-05", 32.0], ["1994-07-30", "1994-08-05", 31.8]] | dates, degC | LH000026730.csv | two warmest weeks | [["1963-07-30", "1963-08-05", 32.0], ["1994-07-30", "1994-08-05", 31.8]] | yes |
| `within_one_bar` | 26 | bins | LH000026730.csv | \|pull\| <= 1 | 26 | yes |
| `within_two_bars` | 37 | bins | LH000026730.csv | \|pull\| <= 2 | 37 | yes |
| `yearly_mean_2003_2009` | [10.7, 10.6, 11.0, 11.3, 11.8, 11.7, 10.8] | degC | LH000026730.csv | yearly means | [10.7, 10.6, 11.0, 11.3, 11.8, 11.7, 10.8] | yes |

## Disagrees with the brief

1. **Resolved on 22 December 2026: the brief now says 22.7.** As found on
   17 December: **the July mean of 2008 is 22.7 °C, not 22.8** (slide 44, decision 4,
   `viz_maxima_july_bars`/`_dots`; and in the brief's 1.1 list "24.9, 27.1,
   21.6, 22.8, 23.2"). The exact mean is 7051 ÷ 310 = 22.745 °C (31 days), which
   rounds to 22.7. The brief's slide 27 writes it 22.75 and calls it "a
   rounding edge"; it is not one: 22.745… is below 22.75. The same holds for May
   1956: 5532 ÷ 310 = 17.845 °C, 17.8 at one decimal. The two-decimal values the
   brief gives on slide 27 (17.85, 22.75) are right as two decimals.
2. **Section 7.4 item 2 / decision 2 confirmed, the design is wrong:** NumPy's
   ten default bins on the 42 719 values hold 3078, 26 856, 12 783, 0, 0, 0, 0,
   0, 1, 1; the design's 3142, 26 963, 12 612 come out exactly when an edge
   value is counted into the bin on its left (64 values at −4.5 °C, 171 at
   18.0 °C). The design's section 10 needs the correction; the brief is right.
3. **Precision only, not a disagreement of value** (the brief rounds once more
   than the slide would): the second-farthest pull, 13–14 °C, is +1.72
   (brief: +1.7); the circles' lie factor of slide 56 is 2.41 unrounded (2.4 with
   the slide's 1.0 ÷ 0.41); 6.24 ÷ 3.14 on slide 37 is 1.99, "2.0 times" at one
   decimal; the running total's lie factor of slide 57 is exactly −0.375,
   −0.38 when rounded half away from zero (−0.37 with round-half-even).
4. **The meaning of "72 days with a snow depth":** 72 is the count among the
   1236 days of the scatter (max, min and precipitation present). Of all 1500
   days of draw 1, 107 have an unflagged snow depth. The brief's sentence "of the
   1500 days of draw 1 … only 72 have a snow depth too" is right only when "too"
   means "on top of the three values"; the note should say "72 of the 1236".
5. **The file's snow depth on 3889 rows** counts unflagged values only; 3901
   rows have a snow depth field, 12 of them flagged (G 7, O 3, W 2).
6. **The 21-day moving mean of 2008–2009, −4.3 °C,** needs windows cut at the
   ends of the two years (the coldest stretch is in late December 2009); with
   full windows only the lowest is −4.0 °C. The demo has to cut the window the
   same way for the note's number to hold. (61 days: −1.9 either way.)
7. **For the Curious 5, July precipitation 57.0 mm** is the mean of 19 July
   totals in which days without a value count as nothing; only 1991 and 1993
   have all 31 days measured (their mean, 108.1 mm), and the 19 Julys have a
   value on 329 of 589 days. As a monthly precipitation the 57.0 mm is
   therefore an undercount; the slide should not call it a monthly mean without
   saying so, or should take years with complete months (1991–2009 has only 2
   to 6 complete months per calendar month).
8. **The LHCb candidate does not meet rule 4.2:** Fig. 3a (and by its caption
   Figs. 3–7) has points with error bars and generator predictions as lines,
   but no lower panel. Another figure has to be found (see Unresolved).

## Numbers the brief left *to compute*

- For the Curious 10: the front wedge (below 0 °C) holds 16.7% of the days and
  38.0% of the ink, with the 2026 geometry of `figures/src/reading.py` (tilt
  28°, distance 3.2, depth 0.32); the back wedge is 10–20 °C (28.1% of the
  days, 12.1% of the ink); lie factor front against back −0.99. To be measured
  again if `maxima.py` draws the pie differently.
- For the Curious 13: r of the neighbouring axes on the 1236 days, in the order
  maximum, minimum, their difference, precipitation: 0.92, 0.26, −0.13.
- For the Curious 6 (NOAA GML file of 19 Nov 2026): 1990 → 2000 +15.3 ppm,
  1.53 a year; 2000 → 2005 +10.3 ppm, 2.05 a year; lie factor of the equal
  steps −0.95; 1960 → 2000 1.3 ppm a year, 2000 → 2025 2.3 (all as on the 2026
  slide).
- Seminar `sample.py` (`random.seed(7)`, `random.sample(values, 1500)` over the
  42 439 values in file order): 64 days at 1–2 °C, bar 8.0.
- Seminar `countries.py`: incomes of 2007 from 278 to 49 357 US$; 66 of 142
  countries below 5000 US$, a tenth of an axis from 0 to 50 000.
- Seminar `gaps.py`: measured days per month, June to October 2022: 25, 9, 7,
  0, 21.
- Slide 59: the straight line from 29 August (28.1) to 5 October 2022 (14.2)
  reads 21.7 °C on 15 September ("about 22").
- Slide 41: 20 men × 8% + 20 women × 0.4% = 1.7 people ("one or two").
