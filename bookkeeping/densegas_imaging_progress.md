# densegas_imaging_progress

Quick view generated from `densegas_imaging_progress.xlsx` (saved 2026-12-21 08:26) by `tools/xlsx_to_markdown.py`. Edit the spreadsheet, not this file; the GitHub Action regenerates this view on every push.

Status: ✅ done · 🔄 running · ❌ failed · ⬜ todo · – not applicable

Tabs: [Summary](#summary) · [almond](#almond) · [bars_densegas](#bars_densegas) · [ngc2903_densegas](#ngc2903_densegas) · [ngc4254_densegas](#ngc4254_densegas) · [ngc4321_densegas](#ngc4321_densegas)

## Summary

**Data reduction progress**

| Project | Stage cells | done | running | failed | todo | Done (%) |
|---|---|---|---|---|---|---|
| almond | 850 | 366 | 0 | 0 | 484 | 43.1% |
| bars_densegas | 484 | 137 | 22 | 0 | 325 | 28.3% |
| ngc2903_densegas | 102 | 17 | 0 | 0 | 85 | 16.7% |
| ngc4254_densegas | 102 | 41 | 11 | 0 | 50 | 40.2% |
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
| ngc0628 | 7m | 2017.1.00230.S | interferometer | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | 2026-12-11 | HCN test 09.12. OK with pblimit 0.5; re-imaging all lines with pblimit 0.25 (as in A. Barnes' delivery) started 09.12.; continuum not run yet \| 10.12.: imaging of all 10 lines done (pblimit 0.25; CCH-H40a resumed after NFS cleanpsf crash); postprocess running \| 11.12.: all 10 lines imaged and post-processed (pblimit 0.25) |
| ngc0628 | 7m+tp | 2017.1.00230.S | feather | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-11 | all lines running with pblimit 0.25 (started 09.12.) \| 10.12.: 7m imaging done; postprocess + 7m+tp feather running \| 11.12.: all 10 lines feathered with TP |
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
| ngc1672 | 7m | 2017.1.00230.S, 2018.1.01171.S | interferometer | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | 2026-12-13 | 11.12.: all 10 lines imaged and post-processed (pblimit 0.25); continuum not run \| 11.12.: continuum run started (--cont-only, default settings: mtmfs nterms 2, pblimit 0.25, auto image size, one channel per window, no statwt) \| 13.12.: 7m continuum imaged and post-processed (default settings: 1 channel per window, no statwt, auto size); not yet inspected |
| ngc1672 | 7m+tp | 2017.1.00230.S, 2018.1.01171.S | feather | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-11 | 11.12.: all 10 lines feathered with TP |
| ngc1792 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1792 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-03 |  |
| ngc1792 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2566 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc2566 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-03 |  |
| ngc2566 | 7m+tp | 2018.1.01171.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2903 | TP | 2017.1.00230.S, 2021.1.00740.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-11 | TP imaging done (all 10 lines; confirmed 11.12.) |
| ngc2903 | 7m | 2017.1.00230.S, 2021.1.00740.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 |  |
| ngc2903 | 7m+tp | 2017.1.00230.S, 2021.1.00740.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2997 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-10 | TP imaging done (all 10 lines; confirmed 10.12.) |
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
| ngc4321 | TP | 2017.1.00815.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-16 | TP imaging done (all 10 lines, 105 EBs, 2017.1.00815.S; confirmed 16.12.) |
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
| ngc1365 | 7m | 2019.2.00134.S, 2025.1.01648.S | interferometer | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | 2026-12-11 | 7m line imaging with pblimit 0.25 running (restarted 09.12.); cont postponed (weight outliers in the continuum MS) \| 11.12.: all 10 lines done (pblimit 0.25) |
| ngc1365 | 12m | 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1365 | 12m_c5 | 2025.1.01648.S | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM1 not in the archive yet |
| ngc1365 | 12m_c2 | 2025.1.01648.S | interferometer | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | 2026-12-11 | 12m_c2 line imaging running since 09.12. (pblimit 0.25, no cont) \| 11.12.: all 10 lines done (pblimit 0.25, old clean scales 0/2.5/5/10 arcsec: re-image with auto scales) |
| ngc1365 | 12m+7m | 2019.2.00134.S, 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-11 | not made: the 09.12. runs only had 7m / 12m_c2 in --configs; image once C-5 is in the key (C-2 + 7m now in 12m_c2+7m) |
| ngc1365 | 7m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-11 | feather of the 7m lines with TP running (09.12.) \| 11.12.: all 10 lines feathered with TP |
| ngc1365 | 12m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | 12m+7m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-11 | not made: the 09.12. runs only had 7m / 12m_c2 in --configs; image once C-5 is in the key (C-2 + 7m now in 12m_c2+7m) |
| ngc1672 | TP | 2018.1.01171.S, 2025.1.01648.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-10 | downloaded: 2018.1.01171.S, 2025.1.01648.S; TP imaging done (all 10 lines; confirmed 10.12.) |
| ngc1672 | 7m | 2017.1.00230.S, 2018.1.01171.S, 2025.1.01648.S | interferometer | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | 2026-12-13 | 7m line imaging with pblimit 0.25 running (restarted 09.12.); cont postponed (weight outliers in the continuum MS) \| 13.12.: all 10 lines done (pblimit 0.25) |
| ngc1672 | 12m | 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1672 | 12m_c5 | 2025.1.01648.S | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM1 observed, QA2 not passed yet (not in key) |
| ngc1672 | 12m_c2 | 2025.1.01648.S | interferometer | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | 2026-12-13 | 12m_c2 line imaging running since 09.12. (pblimit 0.25, no cont) \| 13.12.: all 10 lines done (pblimit 0.25; old clean scales 0, 2.5, 5, 10 arcsec: re-image with auto scales) |
| ngc1672 | 12m+7m | 2017.1.00230.S, 2018.1.01171.S, 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-11 | not made: the 09.12. runs only had 7m / 12m_c2 in --configs; image once C-5 is in the key (C-2 + 7m now in 12m_c2+7m) |
| ngc1672 | 7m+tp | 2017.1.00230.S, 2018.1.01171.S, 2025.1.01648.S | feather | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-13 | feather of the 7m lines with TP running (09.12.) \| 13.12.: all 10 lines feathered with TP |
| ngc1672 | 12m+tp | 2018.1.01171.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | 12m+7m+tp | 2017.1.00230.S, 2018.1.01171.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-11 | not made: the 09.12. runs only had 7m / 12m_c2 in --configs; image once C-5 is in the key (C-2 + 7m now in 12m_c2+7m) |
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
| ngc1365 | 12m_c2+7m | 2019.2.00134.S, 2025.1.01648.S | interferometer combination | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | 2026-12-13 | C-2 + 7m line imaging running (staging, imaging, postprocess; started 11.12.; no cont) \| 13.12.: all 10 lines done (imaged and post-processed; check log for clean scales used) |
| ngc1365 | 12m_c2+7m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-13 | feather of 12m_c2+7m with TP, part of the 11.12. run \| 13.12.: all 10 lines done (feathered with TP) |
| ngc1672 | 12m_c2+7m | 2017.1.00230.S, 2018.1.01171.S, 2025.1.01648.S | interferometer combination | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | 2026-12-21 | all 10 lines done (12m_c2 + 7m; staging, imaging, postprocess; pblimit 0.25, auto clean scales; started 14.12., confirmed 21.12.); cont not started |
| ngc1672 | 12m_c2+7m+tp | 2017.1.00230.S, 2018.1.01171.S, 2025.1.01648.S | feather | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-21 | all 10 lines feathered with TP (part of the 14.12. 12m_c2+7m run; confirmed 21.12.) |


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
| ngc4254 | 7m | 2024.1.01512.S | interferometer | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | 2026-12-11 | all 35 EBs restored (rerun with --redo, CASA 6.7.4.8, pipeline 2026.2.0.27; finished 09.12.); line imaging started 09.12. (staging, imaging, postprocess with 7m+tp feather; continuum not included) \| 09.12.: pblimit changed to 0.25 (cubes + cont, was 0.2/0.5); to be re-imaged \| 11.12.: all 10 lines imaged (pblimit 0.25) and post-processed; continuum not run |
| ngc4254 | 12m | 2024.1.01512.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | Dec 1: issue with postprocessing (SD needed) |
| ngc4254 | 12m_c4 | 2024.1.01512.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 2026-12-08 | imaging running (staging, imaging, post-processing; all lines + cont; CO 7m+TP clean mask; no TP feather for 12m_c4) \| 09.12.: pblimit changed to 0.25 (cubes + cont, was 0.2/0.5); to be re-imaged |
| ngc4254 | 12m_c1 | 2024.1.01512.S | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-13 | TM2 (member X37c7/Xb5), proprietary; 6 QA0-pass EBs in ms_file_key (X1430c9d_X38f07 not QA0-pass, commented out); downloaded 10.12., restored with scriptForPI (pipeline) 11.-13.12.; imaging next |
| ngc4254 | 12m+7m | 2024.1.01512.S | interferometer combination | – | – | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-16 | HCN and HCO+ done (16.12.) (C-4 + C-1 + 7m; staging, imaging, postprocess; pblimit 0.25, auto clean scales; started 13.12.); other lines and cont not started |
| ngc4254 | 7m+tp | 2024.1.01512.S | feather | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-11 | all 10 lines feathered with TP (7m run, 11.12.) |
| ngc4254 | 12m+tp | 2024.1.01512.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4254 | 12m+7m+tp | 2024.1.01512.S | feather | – | – | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-16 | HCN and HCO+ feather with TP done (16.12.; part of the 13.12. 12m+7m run); other lines not started |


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
