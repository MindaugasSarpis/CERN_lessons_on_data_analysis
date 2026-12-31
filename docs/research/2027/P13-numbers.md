# P13 · From a Laptop to the Grid: the numbers

Written by `figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py` (do not edit by hand).
Brief: `docs/superpowers/specs/2027-briefs/P13-13-from-a-laptop-to-the-grid.md`.

```bash
~/micromamba/envs/figures/bin/python -I figures/src/data2027/p13_13_from_a_laptop_to_the_grid.py
```

Window and sidebands are P11's (1841–1889; 1816–1836 and 1894–1914 MeV/c²), a candidate in a
region when lo ≤ M < hi. N_bkg is rounded to whole candidates first; every ratio is computed
from the rounded counts.

## The machine of the times

AMD Ryzen 7 9800X3D 8-Core Processor, 16 logical cores, Linux 6.18.58.1-microsoft-standard-WSL2 (WSL2), Python 3.14.4, start method `forkserver`, NumPy 2.5.0, measured 2026-12-22; other programs used at most 0.98 of the cores while a time was taken. Each time is the smallest of five. These stand in for the lecturer's laptop until `--measure` is run there.

## Numbers that differ from the brief

| Name | Brief | Computed | How |
|--|--|--|--|
| `pt_sum_four_parts` | 315863189.719001 | 315863189.719002 | four quarters each summed by the loop, then the four added |
| `light_round_trip_ms` | 16.5 | 16.45 | twice |
| `atlas_loose_next` | 330 | 333 | 1 MHz ÷ 3 kHz |
| `lhcb_bytes_per_crossing` | 170 | 167 | 5 TB ÷ 30 million |
| `lhcb_after_hlt1_gb` | 170 | 167 | 5 TB ÷ 30 |
| `t_loop_ms` | 0.62 | 0.63 | the loop, one pass, smallest of five |
| `t_array_ms` | 0.014 | 0.0111 | numpy sum, smallest of five |
| `t_four_started_ms` | 16.6 | 14.4 | Pool(4) started each time, one pass |
| `t_four_running_ms` | 3.2 | 2.87 | Pool(4) already running, one pass |
| `ratio_four_over_loop` | 27 | 23 | four started ÷ loop |
| `ratio_loop_over_array` | 44 | 57 | loop ÷ array |
| `t1000_loop_ms` | 623 | 637 | 1000 passes, the loop, no process started |
| `t1000_four_ms` | 200 | 178 | 1000 passes, four processes |
| `ratio_1000` | 3.1 | 3.57865 | loop ÷ four processes, measured |
| `ping_cern_ms` | 46 | 42 | mean of four ping times to cern.ch |
| `one_request_1gbit_s` | 0.08 | 0.073 | ping + 3 926 142 bytes ÷ 125 MB/s |

## Every number

| Name | Value | Unit | How | Brief |
|--|--|--|--|--|
| `rows` | 91583 | rows | data rows of D0_KPi.csv | 91583 |
| `csv_bytes` | 3926142 | bytes | size of D0_KPi.csv | 3926142 |
| `csv_mb` | 3.9 | MB | bytes ÷ 10⁶ | 3.9 |
| `row_verbatim` | 1880.649,3000.9534,0.00041271152,1299.1675 |  | the first data row as it stands in the file | 1880.649,3000.9534,0.00041271152,1299.1675 |
| `tau_mark_rows` | 49 | rows | rows with TAU = -100.0 | 49 |
| `bytes_per_row` | 42.9 | bytes | file bytes ÷ rows (with the header) |  |
| `pt_min` | 755.3 | MeV/c | smallest PT | 755.3 |
| `pt_max` | 64510 | MeV/c | largest PT | 64510 |
| `pt_mean` | 3448.9 | MeV/c | mean of PT | 3448.9 |
| `pt_median` | 3048.9 | MeV/c | median of PT | 3048.9 |
| `pt_above_12000` | 233 | rows | PT > 12 000 | 233 |
| `pt_sum_loop` | 315863189.718998 | MeV/c | the loop of slide 32: total += v, row by row (repr) | 315863189.718998 |
| `pt_sum_fsum` | 315863189.719 | MeV/c | math.fsum: the exact sum rounded once |  |
| `pt_sum_four_parts` | 315863189.719002 | MeV/c | four quarters each summed by the loop, then the four added | 315863189.719001 |
| `pt_first_row` | 3000.95 | MeV/c | PT of the first row | 3000.95 |
| `pt_mean_first_10000` | 3474.8 | MeV/c | mean PT of rows 1-10 000 | 3474.8 |
| `pt_mean_rest` | 3445.8 | MeV/c | mean PT of the other 81 583 rows | 3445.8 |
| `pt_mean_of_means` | 3460.3 | MeV/c | the mean of the two means | 3460.3 |
| `pt_sum_first_10000` | 34748053.368 | MeV/c | sum of PT, rows 1-10 000 |  |
| `pt_sum_rest` | 281115136.351 | MeV/c | sum of PT, the other 81 583 rows |  |
| `pt_below_2500` | 69 | rows | PT < 2500 | 69 |
| `pt_2250_2500` | 68 | rows | 2250 <= PT < 2500 | 68 |
| `pt_2500_2750` | 25184 | rows | 2500 <= PT < 2750 | 25184 |
| `rows_in_mass_range` | 90120 | rows | 1816 <= M < 1914 | 90120 |
| `window_seen` | 55112 | rows | 1841 <= M < 1889 | 55112 |
| `sb_lo` | 14496 | rows | 1816 <= M < 1836 | 14496 |
| `sb_hi` | 13318 | rows | 1894 <= M < 1914 | 13318 |
| `sidebands` | 27814 | rows | both sidebands | 27814 |
| `n_bkg_exact` | 33376.8 | rows | sidebands × 48 ÷ 40 | 33376.8 |
| `n_bkg` | 33377 | rows | rounded to whole candidates | 33377 |
| `n_sig` | 21735 | rows | seen − N_bkg | 21735 |
| `s_over_b` | 0.65 |  | N_sig ÷ N_bkg | 0.65 |
| `purity_none` | 39.4 | % | N_sig ÷ seen | 39.4 |
| `pt_mean_sidebands` | 3226 | MeV/c | mean PT in the sidebands | 3226 |
| `pt_mean_window` | 3593 | MeV/c | mean PT in the window | 3593 |
| `pt_mean_d0` | 4155 | MeV/c | (sum in window − 1.2 × sum in sidebands) ÷ (count likewise) | 4155 |
| `cut3000_kept` | 48636 | rows | PT > 3000 | 48636 |
| `cut3000_kept_share` | 53.1059 | % | kept ÷ 91 583 | 53.1 |
| `cut3000_window` | 31657 | rows | kept, in the window | 31657 |
| `cut3000_sb_lo` | 6646 | rows | kept, lower sideband | 6646 |
| `cut3000_sb_hi` | 6223 | rows | kept, upper sideband | 6223 |
| `cut3000_n_bkg` | 15443 | rows | (sidebands) × 48 ÷ 40, rounded | 15443 |
| `cut3000_n_sig` | 16214 | rows | window − N_bkg | 16214 |
| `cut3000_efficiency` | 74.5986 | % | N_sig ÷ 21 735 | 74.6 |
| `cut3000_false_alarm` | 46.2684 | % | N_bkg ÷ 33 377 | 46.3 |
| `cut3000_purity` | 51.2177 | % | N_sig ÷ window | 51.2 |
| `cut3000_s_over_b` | 1.04993 |  | N_sig ÷ N_bkg | 1.05 |
| `cut4000_kept` | 16776 | rows | PT > 4000 | 16776 |
| `cut4000_kept_share` | 18.3178 | % | kept ÷ 91 583 | 18.3 |
| `cut4000_window` | 12568 | rows | kept, in the window | 12568 |
| `cut4000_sb_lo` | 1645 | rows | kept, lower sideband | 1645 |
| `cut4000_sb_hi` | 1540 | rows | kept, upper sideband | 1540 |
| `cut4000_n_bkg` | 3822 | rows | (sidebands) × 48 ÷ 40, rounded | 3822 |
| `cut4000_n_sig` | 8746 | rows | window − N_bkg | 8746 |
| `cut4000_efficiency` | 40.2392 | % | N_sig ÷ 21 735 | 40.2 |
| `cut4000_false_alarm` | 11.451 | % | N_bkg ÷ 33 377 | 11.5 |
| `cut4000_purity` | 69.5894 | % | N_sig ÷ window | 69.6 |
| `cut4000_s_over_b` | 2.28833 |  | N_sig ÷ N_bkg | 2.29 |
| `cut6000_kept` | 3649 | rows | PT > 6000 | 3649 |
| `cut6000_kept_share` | 3.98436 | % | kept ÷ 91 583 | 3.98 |
| `cut6000_window` | 2997 | rows | kept, in the window | 2997 |
| `cut6000_sb_lo` | 256 | rows | kept, lower sideband | 256 |
| `cut6000_sb_hi` | 222 | rows | kept, upper sideband | 222 |
| `cut6000_n_bkg` | 574 | rows | (sidebands) × 48 ÷ 40, rounded | 574 |
| `cut6000_n_sig` | 2423 | rows | window − N_bkg | 2423 |
| `cut6000_efficiency` | 11.1479 | % | N_sig ÷ 21 735 | 11.1 |
| `cut6000_false_alarm` | 1.71975 | % | N_bkg ÷ 33 377 | 1.72 |
| `cut6000_purity` | 80.8475 | % | N_sig ÷ window | 80.8 |
| `cut6000_s_over_b` | 4.22125 |  | N_sig ÷ N_bkg | 4.22 |
| `cut7000_kept` | 2068 | rows | PT > 7000 | 2068 |
| `cut7000_kept_share` | 2.25806 | % | kept ÷ 91 583 | 2.26 |
| `cut7000_window` | 1709 | rows | kept, in the window | 1709 |
| `cut7000_sb_lo` | 141 | rows | kept, lower sideband | 141 |
| `cut7000_sb_hi` | 121 | rows | kept, upper sideband | 121 |
| `cut7000_n_bkg` | 314 | rows | (sidebands) × 48 ÷ 40, rounded | 314 |
| `cut7000_n_sig` | 1395 | rows | window − N_bkg | 1395 |
| `cut7000_efficiency` | 6.41822 | % | N_sig ÷ 21 735 | 6.4 |
| `cut7000_false_alarm` | 0.940768 | % | N_bkg ÷ 33 377 | 0.94 |
| `cut7000_purity` | 81.6267 | % | N_sig ÷ window | 81.6 |
| `cut7000_s_over_b` | 4.44268 |  | N_sig ÷ N_bkg | 4.44 |
| `cut10000_kept` | 506 | rows | PT > 10000 | 506 |
| `cut10000_kept_share` | 0.552504 | % | kept ÷ 91 583 | 0.55 |
| `cut10000_window` | 383 | rows | kept, in the window | 383 |
| `cut10000_sb_lo` | 41 | rows | kept, lower sideband | 41 |
| `cut10000_sb_hi` | 45 | rows | kept, upper sideband | 45 |
| `cut10000_n_bkg` | 103 | rows | (sidebands) × 48 ÷ 40, rounded | 103 |
| `cut10000_n_sig` | 280 | rows | window − N_bkg | 280 |
| `cut10000_efficiency` | 1.28824 | % | N_sig ÷ 21 735 | 1.29 |
| `cut10000_false_alarm` | 0.308596 | % | N_bkg ÷ 33 377 | 0.31 |
| `cut10000_purity` | 73.107 | % | N_sig ÷ window | 73.1 |
| `cut10000_s_over_b` | 2.71845 |  | N_sig ÷ N_bkg | 2.72 |
| `cut0_z` | 80.2 |  | N_sig ÷ √(N_bkg + (1.2 × √sidebands)²) |  |
| `cut0_z_known_bkg` | 119 |  | N_sig ÷ √N_bkg: holds only for a background known without a ± |  |
| `cut0_err_sig` | 308.5 | rows | √(window + (1.2 × √sidebands)²) |  |
| `cut0_err_sig_pct` | 1.42 | % | ± of N_sig ÷ N_sig |  |
| `cut3000_z` | 88 |  | N_sig ÷ √(N_bkg + (1.2 × √sidebands)²) |  |
| `cut3000_z_known_bkg` | 130.5 |  | N_sig ÷ √N_bkg: holds only for a background known without a ± |  |
| `cut3000_err_sig` | 224 | rows | √(window + (1.2 × √sidebands)²) |  |
| `cut3000_err_sig_pct` | 1.38 | % | ± of N_sig ÷ N_sig |  |
| `cut4000_z` | 95.4 |  | N_sig ÷ √(N_bkg + (1.2 × √sidebands)²) |  |
| `cut4000_z_known_bkg` | 141.5 |  | N_sig ÷ √N_bkg: holds only for a background known without a ± |  |
| `cut4000_err_sig` | 131 | rows | √(window + (1.2 × √sidebands)²) |  |
| `cut4000_err_sig_pct` | 1.5 | % | ± of N_sig ÷ N_sig |  |
| `cut6000_z` | 68.2 |  | N_sig ÷ √(N_bkg + (1.2 × √sidebands)²) |  |
| `cut6000_z_known_bkg` | 101.1 |  | N_sig ÷ √N_bkg: holds only for a background known without a ± |  |
| `cut6000_err_sig` | 60.7 | rows | √(window + (1.2 × √sidebands)²) |  |
| `cut6000_err_sig_pct` | 2.51 | % | ± of N_sig ÷ N_sig |  |
| `cut7000_z` | 53.1 |  | N_sig ÷ √(N_bkg + (1.2 × √sidebands)²) |  |
| `cut7000_z_known_bkg` | 78.7 |  | N_sig ÷ √N_bkg: holds only for a background known without a ± |  |
| `cut7000_err_sig` | 45.7 | rows | √(window + (1.2 × √sidebands)²) |  |
| `cut7000_err_sig_pct` | 3.27 | % | ± of N_sig ÷ N_sig |  |
| `cut10000_z` | 18.6 |  | N_sig ÷ √(N_bkg + (1.2 × √sidebands)²) |  |
| `cut10000_z_known_bkg` | 27.6 |  | N_sig ÷ √N_bkg: holds only for a background known without a ± |  |
| `cut10000_err_sig` | 22.5 | rows | √(window + (1.2 × √sidebands)²) |  |
| `cut10000_err_sig_pct` | 8.04 | % | ± of N_sig ÷ N_sig |  |
| `cut6000_err_no_d0` | 35.5 | rows | √(24.0² + 26.2²) |  |
| `cut6000_sqrt_n_bkg` | 24 | rows | √574 |  |
| `cut0_err_no_d0` | 271 | rows | √(33 377 + (1.2 × √27 814)²) |  |
| `cut0_sqrt_n_bkg` | 183 | rows | √33 377 |  |
| `cut0_err_bkg` | 200 | rows | 1.2 × √27 814 |  |
| `cut0_err_no_d0_rounded` | 271 | rows | √(183² + 200²), from the two rounded parts |  |
| `yield_err_ratio_6000` | 1.8 |  | ± of the yield in % at 6000 ÷ without a cut |  |
| `file_ratio_6000` | 25 |  | 91 583 ÷ 3649 |  |
| `mark_purest` | 7000 | MeV/c | among the cuts in steps of 250 |  |
| `mark_purest_values` | [81.6, 53.1, 3.27] | %, z, % | purity, z, ± of N_sig |  |
| `mark_largest_z` | 3750 | MeV/c | among the cuts in steps of 250 |  |
| `mark_largest_z_values` | [66.2, 95.7, 1.44] | %, z, % | purity, z, ± of N_sig |  |
| `mark_smallest_err` | 3000 | MeV/c | among the cuts in steps of 250 |  |
| `mark_smallest_err_values` | [51.2, 88, 1.38] | %, z, % | purity, z, ± of N_sig |  |
| `cut6500_s_over_b` | 4.277 |  | N_sig ÷ N_bkg | 4.28 |
| `cut7250_s_over_b` | 4.4059 |  | N_sig ÷ N_bkg | 4.41 |
| `cut7500_s_over_b` | 4.18623 |  | N_sig ÷ N_bkg | 4.19 |
| `cut8000_s_over_b` | 4.0303 |  | N_sig ÷ N_bkg | 4.03 |
| `s_over_b_largest_at` | 7000 | MeV/c | the cut (steps of 250) with the largest signal to background | 7000 |
| `cut6000_sidebands` | 478 | rows | 256 + 222 | 478 |
| `cut6000_n_bkg_exact` | 573.6 | rows | 478 × 48 ÷ 40 | 573.6 |
| `cut6000_d0_removed` | 19312 | rows | 21 735 − 2423 | 19312 |
| `cut6000_d0_lost` | 88.8521 | % | 19 312 ÷ 21 735 | 88.9 |
| `cut6000_bkg_removed` | 32803 | rows | 33 377 − 574 | 32803 |
| `cut6000_window_removed` | 52115 | rows | 55 112 − 2997 | 52115 |
| `cut6000_purity_rounded` | 81 | % | 2423 ÷ 2997 | 81 |
| `cut6000_far_rounded` | 1.7 | % | 574 ÷ 33 377 | 1.7 |
| `share_6000` | 0.03984 |  | 3649 ÷ 91 583 | 0.03984 |
| `sqrt_3649` | 60.4 |  | √3649 | 60.4 |
| `share_err_small` | 0.00066 |  | √3649 ÷ 91 583 | 0.00066 |
| `share_err_factor` | 0.98 |  | √(1 − share) | 0.98 |
| `share_err_full` | 0.00065 |  | √n ÷ N × √(1 − share) | 0.00065 |
| `share_pct` | 3.984 | % | kept share | 3.984 |
| `yield_err_seen` | 54.7 | rows | √2997 | 54.7 |
| `yield_err_sb` | 21.9 | rows | √478 | 21.9 |
| `yield_err_bkg` | 26.2 | rows | 1.2 × √478 | 26.2 |
| `yield_6000_exact` | 2423.4 | rows | 2997 − 573.6 |  |
| `yield_err` | 60.7 | rows | √(54.7² + 26.2²) | 60.7 |
| `eff_6000_pct_2dp` | 11.15 | % | 2423 ÷ 21 735 | 11.15 |
| `eff_6000_err_pct` | 0.28 | % | 60.7 ÷ 21 735 | 0.28 |
| `cards_32` | [3, 1, 4, 1, 5, 9, 2, 6, …] |  | the first 32 digits of π, one per card |  |
| `cards_sum_32` | 155 |  | sum of the 32 cards | 155 |
| `cards_sum_16` | 80 |  | sum of the first 16 cards | 80 |
| `rounds_8` | 3 | rounds | log₂ 8, rounded up |  |
| `rounds_16` | 4 | rounds | log₂ 16, rounded up |  |
| `rounds_32` | 5 | rounds | log₂ 32, rounded up |  |
| `rounds_91583` | 17 | rounds | log₂ 91583, rounded up |  |
| `rounds_1000000` | 20 | rounds | log₂ 1000000, rounded up |  |
| `rounds_1000000000` | 30 | rounds | log₂ 1000000000, rounded up |  |
| `rounds_1024` | 10 | rounds | log₂ 1024, rounded up |  |
| `log2_rows` | 16.48 |  | log₂ 91 583 | 16.48 |
| `passes_gpu` | 5.6 |  | 91 583 rows ÷ 16 384 cores | 5.6 |
| `amdahl95_12` | 7.74194 |  | 1 ÷ (0.05 + 0.95 ÷ 12) | 7.74 |
| `amdahl95_12_run` | 12.9167 | s | 5 + 95 ÷ 12 |  |
| `amdahl95_100` | 16.8067 |  | 1 ÷ (0.05 + 0.95 ÷ 100) | 16.8 |
| `amdahl95_100_run` | 5.95 | s | 5 + 95 ÷ 100 |  |
| `amdahl95_16384` | 19.9768 |  | 1 ÷ (0.05 + 0.95 ÷ 16384) | 19.98 |
| `amdahl95_16384_run` | 5.0058 | s | 5 + 95 ÷ 16384 |  |
| `amdahl99_12` | 10.8108 |  | f = 0.99, 12 cores | 10.81 |
| `amdahl50_12` | 1.84615 |  | f = 0.5, 12 cores | 1.85 |
| `amdahl50_10` | 1.81818 |  | f = 0.5, 10 cores | 1.82 |
| `amdahl90_12` | 5.71429 |  | f = 0.9, 12 cores | 5.71 |
| `amdahl90_9` | 5 |  | f = 0.9, 9 cores | 5 |
| `grid95_speedup` | 20 |  | 1 ÷ (0.05 + 0.95 ÷ 1 400 000) |  |
| `grid_half_rest` | 7.14286e-07 |  | 1 ÷ 1 400 000: the share that may not split for half the cores' speed-up |  |
| `grid_half_speedup` | 700000 |  | the law with that share |  |
| `grid_jobs_per_s` | 23 | jobs/s | 2 million a day ÷ 86 400 s |  |
| `link_100mbit_MBps` | 12.5 | MB/s | 100 Mbit/s ÷ 8 | 12.5 |
| `file_time_100mbit` | 0.31 | s | 3 926 142 bytes ÷ 12.5 MB/s | 0.31 |
| `tb_time_100mbit_s` | 80000 | s | 10¹² ÷ 12.5 × 10⁶ | 80000 |
| `tb_time_100mbit_h` | 22.2 | h | 80 000 s ÷ 3600 | 22 |
| `tb_time_1gbit_h` | 2.22 | h | 10¹² ÷ 125 MB/s | 2.2 |
| `tb_time_100gbit_s` | 80 | s | 10¹² ÷ 12.5 GB/s | 80 |
| `packets_1500` | 2618 | packets | 3 926 142 ÷ 1500, rounded up | 2618 |
| `vilnius_cern_km` | 1645 | km | great circle, mean Earth radius 6371 km | 1645 |
| `light_glass_kms_index` | 207111 | km/s | c ÷ 1.4475 (core index, rp-photonics) |  |
| `light_one_way_ms` | 8.225 | ms | 1645 km ÷ 200 000 km/s | 8.2 |
| `light_round_trip_ms` | 16.45 | ms | twice | 16.5 |
| `mass_bins` | 49 | bins | bins of 2 MeV/c² from 1816 to 1914 | 49 |
| `crossing_rate` | 40000000 | Hz | 1 s ÷ 25 ns | 40000000 |
| `atlas_keep_first` | 400 |  | 40 MHz ÷ 100 kHz | 400 |
| `atlas_keep_second` | 33.3 |  | 100 kHz ÷ 3 kHz | 33 |
| `atlas_keep_all` | 13333 |  | 40 MHz ÷ 3 kHz | 13333 |
| `cms_keep_first` | 363.6 |  | 40 MHz ÷ 110 kHz | 364 |
| `cms_keep_all` | 8000 |  | 40 MHz ÷ 5 kHz |  |
| `atlas_loose_rate` | 1000000 | Hz | ATLAS at 1 in 40 | 1000000 |
| `atlas_loose_next` | 333 |  | 1 MHz ÷ 3 kHz | 330 |
| `lhcb_bytes_in` | 5000000000000 | bytes/s | 40 Tbit/s ÷ 8 | 5e12 |
| `lhcb_bytes_per_crossing` | 167 | kB | 5 TB ÷ 30 million | 170 |
| `lhcb_after_hlt1_gb` | 167 | GB/s | 5 TB ÷ 30 | 170 |
| `lhcb_disk_full_s` | 6 | s | 1 TB ÷ 167 GB/s | 6 |
| `lhcb_after_hlt1_60_gb` | 83 | GB/s | 5 TB ÷ 60 | 83 |
| `lhcb_disk_full_60_s` | 12 | s | 1 TB ÷ 83 GB/s | 12 |
| `laptop_disk_full_s` | 0.2 | s | 1 TB ÷ 5 TB a second | 0.2 |
| `lhcb_bytes_kept` | 500 |  | 5 TB ÷ 10 GB | 500 |
| `atlas_bytes_all_tb` | 120 | TB/s | 40 MHz × 3.0 MB (every crossing, if read out) |  |
| `atlas_bytes_after_l1_gb` | 300 | GB/s | 100 kHz × 3.0 MB |  |
| `atlas_disk_full_s` | 3.3 | s | 1 TB ÷ 300 GB/s |  |
| `cms_bytes_all_tb` | 64 | TB/s | 40 MHz × 1.6 MB (every crossing, if read out) |  |
| `cms_bytes_after_l1_gb` | 176 | GB/s | 110 kHz × 1.6 MB |  |
| `cms_bytes_stored_gb` | 5.6 | GB/s | 5 kHz × 1.6 MB × 0.70 (compressed) |  |
| `measured_machine` | AMD Ryzen 7 9800X3D 8-Core Processor, 16 logical cores, Linux 6.18.58.1-microsoft-standard-WSL2 (WSL2), Python 3.14.4, start method forkserver, 2026-12-22 |  | p13_overhead.json |  |
| `t_loop_ms` | 0.63 | ms | the loop, one pass, smallest of five | 0.62 |
| `t_array_ms` | 0.0111 | ms | numpy sum, smallest of five | 0.014 |
| `t_four_started_ms` | 14.4 | ms | Pool(4) started each time, one pass | 16.6 |
| `t_four_running_ms` | 2.87 | ms | Pool(4) already running, one pass | 3.2 |
| `t_loop_per_row_ns` | 6.9 | ns | loop ÷ 91 583 |  |
| `ratio_four_over_loop` | 23 |  | four started ÷ loop | 27 |
| `ratio_loop_over_array` | 57 |  | loop ÷ array | 44 |
| `t1000_loop_ms` | 637 | ms | 1000 passes, the loop, no process started | 623 |
| `t1000_four_ms` | 178 | ms | 1000 passes, four processes | 200 |
| `ratio_1000` | 3.57865 |  | loop ÷ four processes, measured | 3.1 |
| `law_t1_ms` | 633 | ms | 1000 passes, the program with one process |  |
| `law_t2_ms` | 330 | ms | 1000 passes, two processes |  |
| `law_diff_ms` | 303 | ms | one − two: half of the part that splits |  |
| `law_split_ms` | 606 | ms | 2 × the difference |  |
| `law_rest_ms` | 27 | ms | one − split |  |
| `law_f` | 0.957 |  | split ÷ one |  |
| `law_12` | 8.14664 |  | law on 12 cores, from the rounded f |  |
| `law_ceiling` | 23.2558 |  | 1 ÷ (1 − f), from the rounded f |  |
| `law_pred_4_ms` | 178.5 | ms | rest + split ÷ 4 |  |
| `law_t4_ms` | 178 | ms | 1000 passes, 4 processes, measured |  |
| `law_4_longer_pct` | -0.280112 | % | measured ÷ predicted − 1 |  |
| `law_speedup_4` | 3.55618 |  | one ÷ 4 processes, measured |  |
| `law_speedup_pred_4` | 3.54622 |  | one ÷ 4 processes, predicted |  |
| `law_pred_8_ms` | 102.75 | ms | rest + split ÷ 8 |  |
| `law_t8_ms` | 107 | ms | 1000 passes, 8 processes, measured |  |
| `law_8_longer_pct` | 4.13625 | % | measured ÷ predicted − 1 |  |
| `law_speedup_8` | 5.91589 |  | one ÷ 8 processes, measured |  |
| `law_speedup_pred_8` | 6.16058 |  | one ÷ 8 processes, predicted |  |
| `law_speedup_2` | 1.91818 |  | one ÷ two processes, measured |  |
| `law_alt_t1_ms` | 637 | ms | 1000 passes as a loop, no process started (t1000_loop_ms) |  |
| `law_alt_minus_t1_ms` | 4 | ms | the loop − the program with one process |  |
| `law_alt_split_ms` | 614 | ms | 2 × (loop − two processes) |  |
| `law_alt_rest_ms` | 23 | ms | loop − split |  |
| `law_alt_f` | 0.964 |  | split ÷ loop |  |
| `law_alt_ceiling` | 27.7778 |  | 1 ÷ (1 − f), from the rounded f |  |
| `law_alt_pred_8_ms` | 99.75 | ms | rest + split ÷ 8 |  |
| `law_alt_8_longer_pct` | 7.26817 | % | measured ÷ predicted − 1 |  |
| `law_curve_2` | 1.92 |  | 1 ÷ ((1 − f) + f ÷ 2), from the rounded f |  |
| `law_curve_4` | 3.54 |  | 1 ÷ ((1 − f) + f ÷ 4), from the rounded f |  |
| `law_curve_8` | 6.15 |  | 1 ÷ ((1 − f) + f ÷ 8), from the rounded f |  |
| `four_faster_from_passes` | 100 | passes | the first measured point where four processes beat the loop |  |
| `four_faster_from_additions` | 9158300 | additions | passes × 91 583 |  |
| `ping_cern_ms` | 42 | ms | mean of four ping times to cern.ch | 46 |
| `ping_over_memory` | 419750 |  | ping ÷ 100 ns |  |
| `one_request_all_rows_s` | 0.356 | s | ping + 3 926 142 bytes ÷ 12.5 MB/s | 0.36 |
| `one_request_1gbit_s` | 0.073 | s | ping + 3 926 142 bytes ÷ 125 MB/s | 0.08 |
| `one_request_per_row_min` | 64 | min | 91 583 × ping |  |
| `brief_46ms_per_row_s` | 4213 | s | 91 583 × 46 ms | 4213 |
| `brief_46ms_per_row_min` | 70 | min | 4213 s ÷ 60 | 70 |
| `yellow_2024_01_bytes` | 49961641 | bytes | file size | 49961641 |
| `yellow_2024_01_rows` | 2964624 | rows | Parquet footer | 2964624 |
| `yellow_2024_01_columns` | 19 | columns | Parquet footer | 19 |
| `green_2024_01_bytes` | 1362284 | bytes | file size | 1362284 |
| `green_2024_01_rows` | 56551 | rows | Parquet footer | 56551 |
| `green_2024_rows` | 660218 | rows | the twelve green files |  |
| `green_2024_bytes` | 15920032 | bytes | the twelve green files |  |
| `job_read_sum_ms` | 31.7 | ms | read D0_KPi.csv and sum PT, the smallest of five (AMD Ryzen 7 9800X3D 8-Core Processor, 2026-12-31; p13_read.json) |  |
| `job_rate_mb_s` | 124 | MB/s | 3 926 142 bytes ÷ the time to read and sum |  |
| `job_script_bytes` | 1769 | bytes | root_to_csv.py, the script that wrote the CSV |  |
| `job_pb_one_s` | 8064702 | s | 1 PB ÷ the rate, one job |  |
| `job_pb_one_days` | 93 | days | the same in days |  |
| `job_pb_10000_min` | 13 | min | 1 PB ÷ 10 000 jobs ÷ the rate |  |
| `job_pb_copy_100g_h` | 22.2 | h | 1 PB × 8 ÷ 100 Gbit/s |  |
| `job_script_100m_ms` | 0.14 | ms | the script × 8 ÷ 100 Mbit/s |  |

## Published facts (quoted line on the cached source)

| Name | Quoted | Source |
|--|--|--|
| `grid_cores_storage` | "WLCG combines about 1.4 million computer cores and 1.5 exabytes of storage from over 170 sites in 42 countries." | https://home.cern/science/computing/grid/ |
| `grid_physicists` | "more than 12 000 physicists" | https://home.cern/science/computing/grid/ |
| `grid_tasks` | "It runs over 2 million tasks per day" | https://home.cern/science/computing/grid/ |
| `grid_cern_share` | "CERN provides about 20% of the resources of WLCG." | https://home.cern/science/computing/grid/ |
| `dc_cores` | "The 450 000 processor cores and 10 000 servers run 24/7." | https://home.cern/science/computing/data-centre/ |
| `tier0` | "Tier 0 is responsible for the safe-keeping of the raw data (first copy), first pass reconstruction" | https://wlcg-public.web.cern.ch/tiers/ |
| `tier1` | "These are fifteen large computer centres" | https://wlcg-public.web.cern.ch/tiers/ |
| `tier2` | "There are currently around 170 Tier 2 sites" | https://wlcg-public.web.cern.ch/tiers/ |
| `web_proposal` | "Tim Berners-Lee wrote the first proposal for the World Wide Web in March 1989." | https://home.cern/science/computing/the-birth-of-the-web/short-history-web/ |
| `web_first_server` | "By the end of 1990, Tim Berners-Lee had the first Web server and browser up and running at CERN" | https://home.cern/science/computing/the-birth-of-the-web/short-history-web/ |
| `web_info_cern` | "info.cern.ch was the address of the world's first website and Web server" | https://home.cern/science/computing/the-birth-of-the-web/short-history-web/ |
| `web_1991` | "In 1991, Berners-Lee released his WWW software." | https://home.cern/science/computing/the-birth-of-the-web/short-history-web/ |
| `web_restore` | "In 2013, CERN launched a project to restore this first ever website" | https://home.cern/science/computing/the-birth-of-the-web/ |
| `web_public_domain` | "On 30 April 1993, CERN put the World Wide Web software in the public domain." | https://home.cern/science/computing/the-birth-of-the-web/ |
| `vague` | "like “Vague but exciting…”" | https://www.w3.org/community/webhistory/2012/10/30/vague-but-exciting/ |
| `vague_sendall` | "Anita (who I warmly thank) tells me they're from Mike Sendall, Tim's boss at the time." | https://www.w3.org/community/webhistory/2012/10/30/vague-but-exciting/ |
| `atlas_l1` | "accepted at a rate up to the maximum detector read-out rate of 100 kHz (down from the bunch crossing rate of about 40 MHz) at a fixed latency (detector read-out time window) below 2.5 µs." | https://arxiv.org/abs/2401.06630 (ATLAS, "The ATLAS trigger system for LHC Run 3 and trigger performance in 2022", JINST 19 (2024) P06029) |
| `atlas_hlt` | "The physics output rate of the HLT during an ATLAS data-taking run is expected to be 3 kHz on average" | https://arxiv.org/abs/2401.06630 (ATLAS, "The ATLAS trigger system for LHC Run 3 and trigger performance in 2022", JINST 19 (2024) P06029) |
| `cms_l1` | "select events at a rate of up to 110 kHz within a fixed latency of about 4 µs." | https://arxiv.org/abs/2309.05466 (CMS, "Development of the CMS detector for the CERN LHC Run 3", CERN-EP-2023-136) |
| `cms_hlt` | "During Run 3, the L1 trigger and HLT operate at typical output rates of 110 kHz and 5 kHz, respectively." | https://arxiv.org/abs/2309.05466 (CMS, "Development of the CMS detector for the CERN LHC Run 3", CERN-EP-2023-136) |
| `atlas_event_size` | "LHC collision rate & event size 40 MHz 3.0 MB" | https://arxiv.org/abs/2401.06630 (ATLAS, "The ATLAS trigger system for LHC Run 3 and trigger performance in 2022", JINST 19 (2024) P06029) |
| `atlas_compressed` | "Data are compressed prior to processing from the original event size of about 3 MB to below 2 MB." | https://arxiv.org/abs/2401.06630 (ATLAS, "The ATLAS trigger system for LHC Run 3 and trigger performance in 2022", JINST 19 (2024) P06029) |
| `atlas_storage` | "High Level Trigger 3 kHz 6 GB/s" | https://arxiv.org/abs/2401.06630 (ATLAS, "The ATLAS trigger system for LHC Run 3 and trigger performance in 2022", JINST 19 (2024) P06029) |
| `cms_event_size` | "The event size in Run 3 at the planned peak luminosity of L = 2 × 1034 cm−2 s−1 (⟨PU⟩ = 56) is 1.6 MB." | https://arxiv.org/abs/2309.05466 (CMS, "Development of the CMS detector for the CERN LHC Run 3", CERN-EP-2023-136) |
| `cms_compression` | "reduces the total event size to about 70% of the input event size for proton runs" | https://arxiv.org/abs/2309.05466 (CMS, "Development of the CMS detector for the CERN LHC Run 3", CERN-EP-2023-136) |
| `cms_ep_l1` | "In Run 3, the L1T outputs events at a peak rate of 100 – 110 kHz" | https://ep-news.web.cern.ch/cms-trigger-system-run-3/ |
| `lhcb_readout` | "the full bunch crossing rate of 30 MHz, or a maximum data rate of 40 Tbit/s." | https://doi.org/10.1007/s41781-020-00039-7 (LHCb, "Allen: A high level trigger on GPUs for LHCb", Comput. Softw. Big Sci. 4 (2020) 7; arXiv:1912.09161) |
| `lhcb_gpus_allen` | "500 GPUs are able to consume the" | https://doi.org/10.1007/s41781-020-00039-7 (LHCb, "Allen: A high level trigger on GPUs for LHCb", Comput. Softw. Big Sci. 4 (2020) 7; arXiv:1912.09161) |
| `lhcb_hlt1` | "reduces the event rate from 30 MHz to approximately 1 MHz" | https://arxiv.org/abs/2502.09557 (LHCb, "An Automated Bandwidth Division for the LHCb Upgrade Trigger", 2025) |
| `lhcb_gpus` | "HLT1 runs on ∼ 500 GPUs" | https://arxiv.org/abs/2502.09557 (LHCb, "An Automated Bandwidth Division for the LHCb Upgrade Trigger", 2025) |
| `lhcb_storage` | "approximately 10 GB/s is written to permanent offline storage." | https://arxiv.org/abs/2502.09557 (LHCb, "An Automated Bandwidth Division for the LHCb Upgrade Trigger", 2025) |
| `lhcb_output_4tb` | "the total output of the detector is around 4 TB/s." | https://arxiv.org/abs/2502.09557 (LHCb, "An Automated Bandwidth Division for the LHCb Upgrade Trigger", 2025) |
| `lhcb_hlt1_tunings` | "typically between 0.5 and 1.5 MHz" | https://arxiv.org/abs/2502.09557 (LHCb, "An Automated Bandwidth Division for the LHCb Upgrade Trigger", 2025) |
| `lhcb2011_l0` | "L0 reduces the rate of crossings with at least one inelastic pp interaction to below 1.1 MHz" | https://arxiv.org/abs/1211.3055 (LHCb, "The LHCb Trigger and its Performance in 2011", JINST 8 (2013) P04022) |
| `lhcb2011_hlt` | "The HLT reduces the rate of accepted events to ∼ 3 kHz, and all such events are written to storage." | https://arxiv.org/abs/1211.3055 (LHCb, "The LHCb Trigger and its Performance in 2011", JINST 8 (2013) P04022) |
| `lhcb2011_crossings` | "the roughly 11 MHz of bunch-bunch crossings that contain at least one inelastic pp interaction" | https://arxiv.org/abs/1211.3055 (LHCb, "The LHCb Trigger and its Performance in 2011", JINST 8 (2013) P04022) |
| `masterclass_2011` | "randomly collected LHC interactions during 2011 data taking" | http://web.archive.org/web/20251213162103/http://opendata.cern.ch/docs/lhcb-masterclass (opendata.cern.ch answered 504 on 17 Dec 2026) |
| `masterclass_loose` | "pre-selected using loose criteria" | http://web.archive.org/web/20251213162103/http://opendata.cern.ch/docs/lhcb-masterclass (opendata.cern.ch answered 504 on 17 Dec 2026) |
| `record401_cc0` | "Creative Commons Zero v1.0 Universal" | http://web.archive.org/web/20260211035729/http://opendata.cern.ch/record/401 |
| `record401_events` | "53948 events. 1 file." | http://web.archive.org/web/20260211035729/http://opendata.cern.ch/record/401 |
| `pos224_2012` | "in the LHCb 2012 data set" | https://pos.sissa.it/224/228/pdf (B. Couturier for LHCb, "LHCb in the International Particle Physics Masterclasses", PoS(FFP14)228) |
| `pdg_d0_mass` | "1864.84 \pm0.04}$ OUR FIT" | https://pdglive.lbl.gov/DataBlock.action?node=S032M (PDG 2026, D0 mass) |
| `rtx4090_cores` | "NVIDIA CUDA Cores 16384" | https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/ |
| `rtx4090_memory` | "Memory Size 24 GB" | https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/ |
| `m2pro_cores` | "12-core CPU with 8 performance cores and 4 efficiency cores" | https://support.apple.com/en-us/111340 (MacBook Pro 14-inch, 2023, technical specifications) |
| `willow_qubits` | "With 105 qubits" | https://blog.google/innovation-and-ai/technology/research/google-willow-quantum-chip/ |
| `hllhc_start` | "to June 2030" | https://home.cern/updated-schedule-cerns-accelerators/ |
| `cms_hllhc_rate` | "increasing the L1 maximum rate to 750 kHz" | https://pos.sissa.it/390/884/pdf (A. Zabi, "The CMS Trigger system for the HL-LHC", PoS(ICHEP2020)884) |
| `cms_hllhc_latency` | "The total latency will be increased from 3.8 µs to 12.5 µs" | https://pos.sissa.it/390/884/pdf (A. Zabi, "The CMS Trigger system for the HL-LHC", PoS(ICHEP2020)884) |
| `fibre_core_index` | "The core index is ≈ 1.4475" | https://www.rp-photonics.com/fibers.html |
| `fibre_rule_of_thumb` | "will travel at around 200,000 kilometers per second" | https://en.wikipedia.org/wiki/Optical_fiber (wikitext through the API) |
| `codata_c` | "299 792 458 m s -1" | https://physics.nist.gov/cgi-bin/cuu/Value?c |
| `wr_accuracy` | "sub-nanosecond accuracy and picoseconds precision of synchronization" | https://white-rabbit.web.cern.ch/ |
| `wr_nodes` | "connecting thousands of nodes" | https://white-rabbit.web.cern.ch/ |
| `wr_distance` | "typical distances of 10 km between network elements" | https://white-rabbit.web.cern.ch/ |
| `wr_gigabit` | "Gigabit rate of data transfer" | https://white-rabbit.web.cern.ch/ |
| `wr_ieee` | "This extension has been incorporated into the new 2019 revision of IEEE 1588 standard" | https://white-rabbit.web.cern.ch/ |
| `ohl_freedoms` | "support the freedom to use, study, modify, share and distribute hardware designs" | https://cern-ohl.web.cern.ch/ |
| `ohl_v2` | "The current version is version 2" | https://cern-ohl.web.cern.ch/ |
| `ohl_s` | "CERN-OHL-S (strongly reciprocal" | https://cern-ohl.web.cern.ch/ |
| `ohl_w` | "CERN-OHL-W (weakly reciprocal" | https://cern-ohl.web.cern.ch/ |
| `ohl_p` | "CERN-OHL-P (permissive" | https://cern-ohl.web.cern.ch/ |
| `cvmfs_mount` | "Files and directories are hosted on standard web servers and mounted in the universal namespace /cvmfs." | https://cernvm.cern.ch/fs/ |
| `cvmfs_readonly` | "CernVM-FS is implemented as a POSIX read-only file system in user space" | https://cernvm.cern.ch/fs/ |
| `cvmfs_http` | "CernVM-FS uses outgoing HTTP connections only" | https://cernvm.cern.ch/fs/ |
| `cvmfs_on_demand` | "It transfers data and meta-data on demand and verifies data integrity by cryptographic hashes." | https://cernvm.cern.ch/fs/ |
| `geant4_energy` | "over an energy range that starts from milli-eV (for thermal neutrons), eV (electrons) or typically keV (hadrons), up to hundreds of GeV (or even in part up to 100 TeV)" | https://geant4.web.cern.ch/about/ |
| `geant4_release` | "04 Dec 2026 Release 11.5" | https://geant4.web.cern.ch/ |
| `geant4_paper_2003` | "Geant4 - A Simulation Toolkit , S. Agostinelli et al., Nucl. Instrum. Meth. A 506 (2003) 250-303" | https://geant4.web.cern.ch/ |
| `tlc_parquet` | "the parquet schema" | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page |
| `tlc_licence` | "License http://www1.nyc.gov/home/terms-of-use.page" | https://registry.opendata.aws/nyc-tlc-trip-records-pds/ |

## Sources and files

| Key | Address | Bytes | SHA-256 |
|--|--|--|--|
| D0_KPi.csv | https://opendata.cern.ch/record/401 (MasterclassData.root; the CSV is its four filled columns, root_to_csv.py) | 3926142 | `25c3c97299ea844f27308fde20a00ecaa87580868f3c767d7ade5621c1505136` |
| web:grid | https://home.cern/science/computing/grid/ | 302801 | `1954114a680af091bd0b82a32af00bd3e833899ce72db938ee9d9ec27b58ce7e` |
| web:datacentre | https://home.cern/science/computing/data-centre/ | 304717 | `85ca053aea8955c6223b7e9fa7ca34b7fa879fccb256c9e3b4412ad9f13cda32` |
| web:tiers | https://wlcg-public.web.cern.ch/tiers/ | 280392 | `1f7bdf7e58b6f9d91a1fd02c171783898472acc4224dc35224450c98884ffc93` |
| web:wlcg_public | https://wlcg-public.web.cern.ch/ | 297945 | `6ee5484e7e8404c148ae6ecb122681d3737fed3990d8cbbe8e7312221ca6afd6` |
| web:birth_web | https://home.cern/science/computing/the-birth-of-the-web/ | 301249 | `2403c7d3a54de17583b634e212818d4cae4e1183fef56ccc6e5e8cda17ee7605` |
| web:short_history | https://home.cern/science/computing/the-birth-of-the-web/short-history-web/ | 315024 | `8eefeb6a063df54868c0bb3117a64a78dd6247d00a404791a181e9a6facf5490` |
| web:vague | https://www.w3.org/community/webhistory/2012/10/30/vague-but-exciting/ | 40638 | `14a0b24347abb3bc05601d2fbd8faf33e9853767708f8c91f0dfa0f4a76b5994` |
| web:atlas_trigger | https://arxiv.org/abs/2401.06630 (ATLAS, "The ATLAS trigger system for LHC Run 3 and trigger performance in 2022", JINST 19 (2024) P06029) | 577226 | `2c1653860b9de3c2fa46d998a2011902cdb4b60b421ebab478fa5d1299e6ed9c` |
| web:cms_run3 | https://arxiv.org/abs/2309.05466 (CMS, "Development of the CMS detector for the CERN LHC Run 3", CERN-EP-2023-136) | 915279 | `dc866c07fc4df80b77635104a4698b0ab0adaff66828cbff560c8210fa609e58` |
| web:cms_ep | https://ep-news.web.cern.ch/cms-trigger-system-run-3/ | 306926 | `4b032c475391c1be94796c58376f2c1c2c5e62b45f58fd896d14cf4c83bd5bb6` |
| web:allen | https://doi.org/10.1007/s41781-020-00039-7 (LHCb, "Allen: A high level trigger on GPUs for LHCb", Comput. Softw. Big Sci. 4 (2020) 7; arXiv:1912.09161) | 70429 | `b8824753aeadff464dd704055df4e983fb68c8c70fe43844522c77f2ebba0a7f` |
| web:lhcb_2025 | https://arxiv.org/abs/2502.09557 (LHCb, "An Automated Bandwidth Division for the LHCb Upgrade Trigger", 2025) | 41399 | `2ae50df2fc8d87967664439ba527f417b60b4074bf9282868197e646848392e3` |
| web:lhcb_2011 | https://arxiv.org/abs/1211.3055 (LHCb, "The LHCb Trigger and its Performance in 2011", JINST 8 (2013) P04022) | 80045 | `fe4e2fe1d7f9745c0968820297dedcfb51880d15dfc487d57b2bd5c8a3fd37be` |
| web:masterclass | http://web.archive.org/web/20251213162103/http://opendata.cern.ch/docs/lhcb-masterclass (opendata.cern.ch answered 504 on 17 Dec 2026) | 30258 | `ebbb28fd098adc05d8d8f8118b62fe87344d016c5c6e54ea0df4df24e21d469a` |
| web:record401 | http://web.archive.org/web/20260211035729/http://opendata.cern.ch/record/401 | 20102 | `3d365e01a312cc2f06b930d9469820fb4e7d3f63d26819e56a330ffaf1518ff5` |
| web:pos224 | https://pos.sissa.it/224/228/pdf (B. Couturier for LHCb, "LHCb in the International Particle Physics Masterclasses", PoS(FFP14)228) | 16697 | `afd44a975548ef2c12036627a0650e0618fea3e24208c525959843b046698442` |
| web:pdg_d0 | https://pdglive.lbl.gov/DataBlock.action?node=S032M (PDG 2026, D0 mass) | 59693 | `5312a7bb980015ab0d6b3fcc5fc849a888497f068144205691a18f4d8025722a` |
| web:rtx4090 | https://www.nvidia.com/en-us/geforce/graphics-cards/40-series/rtx-4090/ | 569603 | `ac36885a5d403c795ddb74df55ba269773dc11cca4b45180b7bb801787b5af08` |
| web:m2pro | https://support.apple.com/en-us/111340 (MacBook Pro 14-inch, 2023, technical specifications) | 156540 | `fa21407f5e8504e496c582766c299ad52df9fe70a0471f067acdcccab9f135b7` |
| web:willow | https://blog.google/innovation-and-ai/technology/research/google-willow-quantum-chip/ | 461267 | `ade7af8d34569d04394d2fd8a81b3eacd5e0e092d25b9384c3a2bd518e823943` |
| web:schedule | https://home.cern/updated-schedule-cerns-accelerators/ | 318024 | `d0bed73d6cbbc5745f4bcaafa0ab0d48f4140caea48e5048d36817d5cba7435e` |
| web:cms_hllhc | https://pos.sissa.it/390/884/pdf (A. Zabi, "The CMS Trigger system for the HL-LHC", PoS(ICHEP2020)884) | 22834 | `7d4f827121cce29b495593b8fdb00c0a4481de96d19162609da2d552db73917e` |
| web:fibre_index | https://www.rp-photonics.com/fibers.html | 146380 | `a480baae3463deb88937eff5d135f8191e6496932ff0b4fee53ff71b73bae850` |
| web:fibre_wiki | https://en.wikipedia.org/wiki/Optical_fiber (wikitext through the API) | 104907 | `377cd594c225e745f8d2b7cd3fa601f9197d8dea18af3d0d77b7b19c03cb086d` |
| web:codata_c | https://physics.nist.gov/cgi-bin/cuu/Value?c | 7917 | `596186765a19203e6f7b6dd019b145dd3b9dd7d5d50c1459473198149d1894ec` |
| web:tlc | https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page | 146158 | `62719d58f66b0bdd0628896550367f9af9e37add75a38aefec1bd4aaf49a0472` |
| web:tlc_aws | https://registry.opendata.aws/nyc-tlc-trip-records-pds/ | 7985 | `7ad5fe372a36fd541cd0e1da1a20934372af69c4a9649d1366947b7ce7c00329` |
| web:white_rabbit | https://white-rabbit.web.cern.ch/ | 7067 | `50c6999f5518d71e31362a80347a38b35ecadbdbb8c9215e9fe1a2da8e6f8c7f` |
| web:cern_ohl | https://cern-ohl.web.cern.ch/ | 285713 | `d4b967fddb3ffcf4e1c91a3cd36b53427dcf78f1350dd979b33b81f6005b0c81` |
| web:cvmfs | https://cernvm.cern.ch/fs/ | 30091 | `0585cef3e63fa33fd2e785104463dee0b51ec3006f60f5347e4ad87eecab0a76` |
| web:geant4 | https://geant4.web.cern.ch/ | 34041 | `df38a59f155710fda408666294a2cfd878e3c7c6eabb1aeae16c9ad0d395a9e5` |
| web:geant4_about | https://geant4.web.cern.ch/about/ | 14375 | `8a01da3853dd4adec4e7d490f1ed3bf513c5ff0f422c07b2d3f747374b0b8cfe` |
| yellow_tripdata_2024-01.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet | 49961641 | `c4d59da7bbc8abaeeeb1727947ee93d9891a71acb42854bd80db1571b2030510` |
| green_tripdata_2024-01.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-01.parquet | 1362284 | `1512a953bed564ac68dcb622827424dfb4f68ad93c2a4572e50ef6ab0b09c1ad` |
| green_tripdata_2024-02.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-02.parquet | 1283805 | `cb7eb405ee7e795c9fd6b8ad1b291f46f4e0a1cd60a57067b0aaca2420e8bc5d` |
| green_tripdata_2024-03.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-03.parquet | 1372372 | `43dedd66dd556acfc38da679a174b6adc32e01dd6dccad14bdfdf1521a14abed` |
| green_tripdata_2024-04.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-04.parquet | 1346502 | `af174977258a02f8f44c37534abc9a8b4eaa5ec6d2f9c2bc49782327628b608c` |
| green_tripdata_2024-05.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-05.parquet | 1453912 | `aa8b1965ed36f0bda1b342930d5e6f5a89f8fe56d0c6c6d77d9c156b408aa0ea` |
| green_tripdata_2024-06.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-06.parquet | 1326194 | `47e7c37dd39069c474364aee3d76c9ddc887a3f714e9bb550b5866fe0b89b9cd` |
| green_tripdata_2024-07.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-07.parquet | 1250973 | `ce0d7591316050bea21da49e383eb733411e98ae17e114afcc7fbe4b36b116f2` |
| green_tripdata_2024-08.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-08.parquet | 1267079 | `733210fb27cbe8cf8b0ad9f5d6fff03dfafcc8ff7c2beb1c1b707825d72f0376` |
| green_tripdata_2024-09.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-09.parquet | 1326186 | `8f6aa8f3e8a2040fc161c7fbcb60e5418238b27e7e95998363572a4c977b69ce` |
| green_tripdata_2024-10.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-10.parquet | 1353731 | `6e737b7c4edac91f865aa210f7110d0118a9992b3a96720936e090277c24edaa` |
| green_tripdata_2024-11.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-11.parquet | 1264688 | `fde255b43d4158124921b7c085d9abf15de5c5a9128c2ce0fb4e2372bc1e0d4a` |
| green_tripdata_2024-12.parquet | https://d37ci6vzurychx.cloudfront.net/trip-data/green_tripdata_2024-12.parquet | 1312306 | `1d708f58d29b0795a54ca11a36db6df61262986d122985f0fb52a56acc064bac` |
