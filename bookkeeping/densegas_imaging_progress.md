# densegas_imaging_progress

Quick view generated from `densegas_imaging_progress.xlsx` (saved 2026-12-10 07:03) by `tools/xlsx_to_markdown.py`. Edit the spreadsheet, not this file; the GitHub Action regenerates this view on every push.

Status: ✅ done · 🔄 running · ❌ failed · ⬜ todo · – not applicable

Tabs: [Summary](#summary) · [almond](#almond) · [bars_densegas](#bars_densegas) · [ngc2903_densegas](#ngc2903_densegas) · [ngc4254_densegas](#ngc4254_densegas) · [ngc4321_densegas](#ngc4321_densegas)

## Summary

**Data reduction progress**

| Project | Stage cells | done | running | failed | todo | Done (%) |
|---|---|---|---|---|---|---|
| almond | 850 | 295 | 50 | 0 | 505 | 34.7% |
| bars_densegas | 442 | 37 | 122 | 0 | 283 | 8.4% |
| ngc2903_densegas | 102 | 17 | 0 | 0 | 85 | 16.7% |
| ngc4254_densegas | 102 | 15 | 21 | 0 | 66 | 14.7% |
| ngc4321_densegas | 78 | 4 | 1 | 0 | 73 | 5.1% |

**How to use**

Edit only the coloured status cells on the project tabs (Download, Calibration, Imaging <line>), plus Updated and Notes.

Imaging lines: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha in all projects, and cont (continuum, interferometer rows only).

Status values (dropdown): todo, running, done, failed. Grey cells = stage does not apply to that row.

Download = raw + auxiliary data in calibration/ (singledish and single-array rows). Calibration = scriptForPI restore (single arrays only).

Imaging = PHANGS TP pipeline for singledish rows, imaging for interferometer rows, feathering with TP for the +tp rows.

Post-processing is not tracked yet.

Project ID(s) = ALMA projects of the data used for the row (active ms_file_key entries; for configuration rows without data yet also the expected, not yet delivered data).

Rows exist only where the galaxy has data for every array of the configuration (from the ms_file_key of each project).

12m in bars_densegas / ngc4254_densegas / ngc2903_densegas: one row per 12m configuration (12m_c5/12m_c2, 12m_c4/12m_c1, 12m_c4/12m_c2) with Download and Calibration;

  the 12m row combines both configurations (imaging only). Configuration rows are listed before their data arrive (see Notes).

Example: almond, ngc0628 TP: Download = done, Imaging HCN = running (2026-11-28).

Summary counts update automatically.


## almond

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Project ID(s) | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc0628 | TP | 2017.1.00230.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-01 | single-dish step running (HCN only) after the utilsSingleDish NumPy 2 patch (solved and merged by 01.12.26) |
| ngc0628 | 7m | 2017.1.00230.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | ⬜ | 2026-12-09 | HCN test 09.12. OK with pblimit 0.5; re-imaging all lines with pblimit 0.25 (as in A. Barnes' delivery) started 09.12.; continuum not run yet |
| ngc0628 | 7m+tp | 2017.1.00230.S | feather | – | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-09 | all lines running with pblimit 0.25 (started 09.12.) |
| ngc1097 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1097 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc1097 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1365 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc1365 | 7m+tp | 2019.2.00134.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1385 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1385 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-03 |  |
| ngc1385 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1511 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1511 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc1511 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1546 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1546 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc1546 | 7m+tp | 2019.2.00134.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1566 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1566 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-03 |  |
| ngc1566 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1672 | 7m | 2017.1.00230.S, 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc1672 | 7m+tp | 2017.1.00230.S, 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1792 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1792 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-03 |  |
| ngc1792 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2566 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc2566 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-03 |  |
| ngc2566 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2903 | TP | 2017.1.00230.S, 2021.1.00740.S | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-09 | TP pipeline still running (20 EBs): at hsd_blflag, EB 13/20 on 09.12. 07:27 UTC |
| ngc2903 | 7m | 2017.1.00230.S, 2021.1.00740.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc2903 | 7m+tp | 2017.1.00230.S, 2021.1.00740.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2997 | TP | 2019.2.00134.S | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-09 | TP pipeline still running (22 EBs): at hsd_baseline, EB 16/22 on 09.12. 07:23 UTC |
| ngc2997 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc2997 | 7m+tp | 2019.2.00134.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc3059 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc3059 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-03 |  |
| ngc3059 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc3521 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc3521 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc3521 | 7m+tp | 2019.2.00134.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc3621 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc3621 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc3621 | 7m+tp | 2019.2.00134.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc4303 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc4303 | 7m+tp | 2019.2.00134.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | TP | 2017.1.00815.S | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-09 | TP pipeline still running (105 EBs, 2017.1.00815.S): at hsd_flagdata, EB 31/105 on 09.12. 07:27 UTC; expect several more days |
| ngc4321 | 7m | 2017.1.00815.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc4321 | 7m+tp | 2017.1.00815.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4535 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc4535 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc4535 | 7m+tp | 2019.2.00134.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4536 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc4536 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc4536 | 7m+tp | 2019.2.00134.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4569 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc4569 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 | restored with CASA 6.1.1.15 pipeline 2020.1.0.40 (rerun; first run failed: pipeline import, missing libssl.so.10/libcrypto.so.10, now in compat_libs) |
| ngc4569 | 7m+tp | 2019.2.00134.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4826 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc4826 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc4826 | 7m+tp | 2019.2.00134.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc5248 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc5248 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 | restored with CASA 6.1.1.15 pipeline 2020.1.0.40 (rerun; first run failed: pipeline import, missing libssl.so.10/libcrypto.so.10, now in compat_libs) |
| ngc5248 | 7m+tp | 2019.2.00134.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc5643 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc5643 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-03 |  |
| ngc5643 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc6300 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc6300 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-03 |  |
| ngc6300 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc7496 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc7496 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc7496 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |


## bars_densegas

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Project ID(s) | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc1097 | TP | 2018.1.01171.S | singledish | ✅ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-02 |  |
| ngc1097 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 | calibration of the ALMOND-project 7m data (2018.1.01171.S) done |
| ngc1097 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | TP | 2019.2.00134.S, 2025.1.01648.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-10 | downloaded: 2019.2.00134.S, 2025.1.01648.S; TP imaging done (all 10 lines; confirmed 10.12.) |
| ngc1365 | 7m | 2019.2.00134.S, 2025.1.01648.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | ⬜ | 2026-12-09 | 7m line imaging with pblimit 0.25 running (restarted 09.12.); cont postponed (weight outliers in the continuum MS) |
| ngc1365 | 12m | 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1365 | 12m_c5 | 2025.1.01648.S | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM1 not in the archive yet |
| ngc1365 | 12m_c2 | 2025.1.01648.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | ⬜ | 2026-12-09 | 12m_c2 line imaging running since 09.12. (pblimit 0.25, no cont) |
| ngc1365 | 12m+7m | 2019.2.00134.S, 2025.1.01648.S | interferometer combination | – | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | ⬜ | 2026-12-09 | line imaging running since 09.12. with 12m_c2 + 7m only (12m_c5 not available yet: redo when it is); no cont |
| ngc1365 | 7m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-09 | feather of the 7m lines with TP running (09.12.) |
| ngc1365 | 12m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | 12m+7m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-09 | feather of 12m+7m (C-2 + 7m only) with TP running (09.12.); redo with C-5 |
| ngc1672 | TP | 2018.1.01171.S, 2025.1.01648.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-10 | downloaded: 2018.1.01171.S, 2025.1.01648.S; TP imaging done (all 10 lines; confirmed 10.12.) |
| ngc1672 | 7m | 2017.1.00230.S, 2018.1.01171.S, 2025.1.01648.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | ⬜ | 2026-12-09 | 7m line imaging with pblimit 0.25 running (restarted 09.12.); cont postponed (weight outliers in the continuum MS) |
| ngc1672 | 12m | 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1672 | 12m_c5 | 2025.1.01648.S | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM1 observed, QA2 not passed yet (not in key) |
| ngc1672 | 12m_c2 | 2025.1.01648.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | ⬜ | 2026-12-09 | 12m_c2 line imaging running since 09.12. (pblimit 0.25, no cont) |
| ngc1672 | 12m+7m | 2017.1.00230.S, 2018.1.01171.S, 2025.1.01648.S | interferometer combination | – | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | ⬜ | 2026-12-09 | line imaging running since 09.12. with 12m_c2 + 7m only (12m_c5 not available yet: redo when it is); no cont |
| ngc1672 | 7m+tp | 2017.1.00230.S, 2018.1.01171.S, 2025.1.01648.S | feather | – | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-09 | feather of the 7m lines with TP running (09.12.) |
| ngc1672 | 12m+tp | 2018.1.01171.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | 12m+7m+tp | 2017.1.00230.S, 2018.1.01171.S, 2025.1.01648.S | feather | – | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-09 | feather of 12m+7m (C-2 + 7m only) with TP running (09.12.); redo with C-5 |
| ngc4303 | TP | 2019.2.00134.S, 2025.1.01648.S | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-02 | downloaded: 2019.2.00134.S; still needed: 2025.1.01648.S |
| ngc4303 | 7m | 2019.2.00134.S, 2025.1.01648.S | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 | downloaded: 2019.2.00134.S; still needed: 2025.1.01648.S; calibration of the ALMOND-project 7m data (2019.2.00134.S) done |
| ngc4303 | 12m | 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4303 | 12m_c5 | 2025.1.01648.S | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4303 | 12m_c2 | 2025.1.01648.S | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM2 not in the archive yet |
| ngc4303 | 12m+7m | 2019.2.00134.S, 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4303 | 7m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | 12m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | 12m+7m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | TP | 2017.1.00815.S, 2025.1.01648.S | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-08 | downloaded: 2017.1.00815.S, 2025.1.01648.S; TP imaging running (parallel, one process per galaxy) |
| ngc4321 | 7m | 2017.1.00815.S, 2025.1.01648.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 2026-12-08 | downloaded: 2017.1.00815.S, 2025.1.01648.S; calibration done; imaging running (staging + imaging, all lines + cont; post-processing after TP) \| 09.12.: pblimit changed to 0.25 (cubes + cont, was 0.2/0.5); to be re-imaged |
| ngc4321 | 12m | 2017.1.00815.S, 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 12m_c5 | 2025.1.01648.S | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM1 observed, QA2 not passed yet (not in key) |
| ngc4321 | 12m_c2 | 2017.1.00815.S, 2025.1.01648.S | interferometer | ✅ | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 | downloaded: 2017.1.00815.S, 2025.1.01648.S; calibration of 2025.1.01648.S done, 2017.1.00815.S 12m (X128e/X382) restore running (CASA 5.4.0-70 pipeline); 2013.1.00634.S commented out for now (downloaded, not restored) |
| ngc4321 | 12m+7m | 2017.1.00815.S, 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 7m+tp | 2017.1.00815.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 12m+tp | 2017.1.00815.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 12m+7m+tp | 2017.1.00815.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |


## ngc2903_densegas

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Project ID(s) | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc2903 | TP | 2017.1.00230.S, 2021.1.00740.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-03 |  |
| ngc2903 | 7m | 2017.1.00230.S, 2021.1.00740.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 | calibration of 2017.1.00230.S and 2021.1.00740.S done (ALMOND-project run) |
| ngc2903 | 12m | 2018.1.01695.S, 2021.1.00740.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-03 |  |
| ngc2903 | 12m_c4 | 2018.1.01695.S, 2021.1.00740.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 | calibration of 2018.1.01695.S and 2021.1.00740.S done |
| ngc2903 | 12m_c2 | 2018.1.01695.S, 2021.1.00740.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 | calibration of 2018.1.01695.S and 2021.1.00740.S done (2021.1.00740.S X1590/X1cea restored as *.ms, not *.ms.split.cal) |
| ngc2903 | 12m+7m | 2017.1.00230.S, 2018.1.01695.S, 2021.1.00740.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc2903 | 7m+tp | 2017.1.00230.S, 2021.1.00740.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2903 | 12m+tp | 2017.1.00230.S, 2018.1.01695.S, 2021.1.00740.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2903 | 12m+7m+tp | 2017.1.00230.S, 2018.1.01695.S, 2021.1.00740.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |


## ngc4254_densegas

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Project ID(s) | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc4254 | TP | 2024.1.01512.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – |  |  |
| ngc4254 | 7m | 2024.1.01512.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | ⬜ | 2026-12-09 | all 35 EBs restored (rerun with --redo, CASA 6.7.4.8, pipeline 2026.2.0.27; finished 09.12.); line imaging started 09.12. (staging, imaging, postprocess with 7m+tp feather; continuum not included) \| 09.12.: pblimit changed to 0.25 (cubes + cont, was 0.2/0.5); to be re-imaged |
| ngc4254 | 12m | 2024.1.01512.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | Dec 1: issue with postprocessing (SD needed) |
| ngc4254 | 12m_c4 | 2024.1.01512.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 2026-12-08 | imaging running (staging, imaging, post-processing; all lines + cont; CO 7m+TP clean mask; no TP feather for 12m_c4) \| 09.12.: pblimit changed to 0.25 (cubes + cont, was 0.2/0.5); to be re-imaged |
| ngc4254 | 12m_c1 | 2024.1.01512.S | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM2 observed 2026-11-13, QA2 not passed yet (not in key) |
| ngc4254 | 12m+7m | 2024.1.01512.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4254 | 7m+tp | 2024.1.01512.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4254 | 12m+tp | 2024.1.01512.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4254 | 12m+7m+tp | 2024.1.01512.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |


## ngc4321_densegas

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Project ID(s) | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc4321 | TP | 2017.1.00815.S | singledish | ✅ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 7m | 2017.1.00815.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 | calibration done (ALMOND-project run) |
| ngc4321 | 12m | 2017.1.00815.S | interferometer | ✅ | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 | restore of 2017.1.00815.S 12m (X128e/X382) running (CASA 5.4.0-70 pipeline; same data as bars_densegas 12m_c2) |
| ngc4321 | 12m+7m | 2017.1.00815.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 7m+tp | 2017.1.00815.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 12m+tp | 2017.1.00815.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 12m+7m+tp | 2017.1.00815.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
