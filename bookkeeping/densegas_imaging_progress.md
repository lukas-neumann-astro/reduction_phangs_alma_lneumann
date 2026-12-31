# densegas_imaging_progress

Quick view generated from `densegas_imaging_progress.xlsx` (saved 2026-12-31 09:30) by `tools/xlsx_to_markdown.py`. Edit the spreadsheet, not this file; the GitHub Action regenerates this view on every push.

Status: ✅ done · 🔄 running · ❌ failed · ⬜ todo · – not applicable

Tabs: [Summary](#summary) · [almond](#almond) · [bars_densegas](#bars_densegas) · [ngc2903_densegas](#ngc2903_densegas) · [ngc4254_densegas](#ngc4254_densegas) · [ngc4321_densegas](#ngc4321_densegas) · [Timing](#timing)

## Summary

**Data reduction progress**

| Project | Stage cells | done | running | failed | todo | Done (%) |
|---|---|---|---|---|---|---|
| almond | 850 | 325 | 100 | 0 | 425 | 38.2% |
| bars_densegas | 471 | 148 | 30 | 0 | 293 | 31.4% |
| ngc2903_densegas | 102 | 17 | 0 | 0 | 85 | 16.7% |
| ngc4254_densegas | 102 | 45 | 11 | 0 | 46 | 44.1% |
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
| ngc0628 | 7m | 2017.1.00230.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN test 09.12. OK with pblimit 0.5; re-imaging all lines with pblimit 0.25 (as in A. Barnes' delivery) started 09.12.; continuum not run yet \| 10.12.: imaging of all 10 lines done (pblimit 0.25; CCH-H40a resumed after NFS cleanpsf crash); postprocess running \| 11.12.: all 10 lines imaged and post-processed (pblimit 0.25) \| CS re-imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): re-imaging running (started 30.12.; previously done 11.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc0628 | 7m+tp | 2017.1.00230.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | all lines running with pblimit 0.25 (started 09.12.) \| 10.12.: 7m imaging done; postprocess + 7m+tp feather running \| 11.12.: all 10 lines feathered with TP \| CS re-imaged and feathered with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): re-imaging and TP feather running (started 30.12.; previously done 11.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc1097 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1097 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc1097 | 7m+tp | 2018.1.01171.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc1365 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1365 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc1365 | 7m+tp | 2019.2.00134.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc1385 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1385 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc1385 | 7m+tp | 2018.1.01171.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc1511 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1511 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc1511 | 7m+tp | 2018.1.01171.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc1546 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1546 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc1546 | 7m+tp | 2019.2.00134.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc1566 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1566 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc1566 | 7m+tp | 2018.1.01171.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc1672 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1672 | 7m | 2017.1.00230.S, 2018.1.01171.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | 11.12.: all 10 lines imaged and post-processed (pblimit 0.25); continuum not run \| 11.12.: continuum run started (--cont-only, default settings: mtmfs nterms 2, pblimit 0.25, auto image size, one channel per window, no statwt) \| 13.12.: 7m continuum imaged and post-processed (default settings: 1 channel per window, no statwt, auto size); not yet inspected \| CS re-imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): re-imaging running (started 30.12.; previously done 11.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc1672 | 7m+tp | 2017.1.00230.S, 2018.1.01171.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | 11.12.: all 10 lines feathered with TP \| CS re-imaged and feathered with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): re-imaging and TP feather running (started 30.12.; previously done 11.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc1792 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc1792 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc1792 | 7m+tp | 2018.1.01171.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc2566 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-08 |  |
| ngc2566 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc2566 | 7m+tp | 2018.1.01171.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc2903 | TP | 2017.1.00230.S, 2021.1.00740.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-11 | TP imaging done (all 10 lines; confirmed 11.12.) |
| ngc2903 | 7m | 2017.1.00230.S, 2021.1.00740.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc2903 | 7m+tp | 2017.1.00230.S, 2021.1.00740.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc2997 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-10 | TP imaging done (all 10 lines; confirmed 10.12.) |
| ngc2997 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc2997 | 7m+tp | 2019.2.00134.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc3059 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc3059 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc3059 | 7m+tp | 2018.1.01171.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc3521 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc3521 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc3521 | 7m+tp | 2019.2.00134.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc3621 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc3621 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc3621 | 7m+tp | 2019.2.00134.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc4303 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc4303 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc4303 | 7m+tp | 2019.2.00134.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc4321 | TP | 2017.1.00815.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-16 | TP imaging done (all 10 lines, 105 EBs, 2017.1.00815.S; confirmed 16.12.) |
| ngc4321 | 7m | 2017.1.00815.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc4321 | 7m+tp | 2017.1.00815.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc4535 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc4535 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc4535 | 7m+tp | 2019.2.00134.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc4536 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc4536 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc4536 | 7m+tp | 2019.2.00134.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc4569 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc4569 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | restored with CASA 6.1.1.15 pipeline 2020.1.0.40 (rerun; first run failed: pipeline import, missing libssl.so.10/libcrypto.so.10, now in compat_libs) \| HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc4569 | 7m+tp | 2019.2.00134.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc4826 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc4826 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc4826 | 7m+tp | 2019.2.00134.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc5248 | TP | 2019.2.00134.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc5248 | 7m | 2019.2.00134.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | restored with CASA 6.1.1.15 pipeline 2020.1.0.40 (rerun; first run failed: pipeline import, missing libssl.so.10/libcrypto.so.10, now in compat_libs) \| HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc5248 | 7m+tp | 2019.2.00134.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc5643 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc5643 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc5643 | 7m+tp | 2018.1.01171.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc6300 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc6300 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc6300 | 7m+tp | 2018.1.01171.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |
| ngc7496 | TP | 2018.1.01171.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-09 |  |
| ngc7496 | 7m | 2018.1.01171.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-30 | HCN done (started 21.12., confirmed 24.12.; pblimit 0.25); HCO+ done (started 24.12., confirmed 28.12.) \| CS imaging done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging running; all other products reset to todo |
| ngc7496 | 7m+tp | 2018.1.01171.S | feather | – | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-30 | HCN feather with TP done (confirmed 24.12.); HCO+ feather with TP done (confirmed 28.12.) \| CS feather with TP done (started 28.12., confirmed 30.12.) \| remaining 7 lines (HNCO to H40a): imaging and TP feather running (started 30.12.) \| 30.12.: full re-run with the complete set of clean masks (some masks were missing before): HCN and HCO+ re-imaging and TP feather running; all other products reset to todo |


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
| ngc4303 | TP | 2019.2.00134.S, 2025.1.01648.S | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-02 | downloaded: 2019.2.00134.S; still needed: 2025.1.01648.S \| 21.12.: download of 2025.1.01648.S (goal NGC_4303_b: TP X664, 7m X662, 12m C-5 X65e) prepared |
| ngc4303 | 7m | 2019.2.00134.S, 2025.1.01648.S | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-08 | downloaded: 2019.2.00134.S; still needed: 2025.1.01648.S; calibration of the ALMOND-project 7m data (2019.2.00134.S) done \| 21.12.: download of 2025.1.01648.S (goal NGC_4303_b: TP X664, 7m X662, 12m C-5 X65e) prepared |
| ngc4303 | 12m | 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | 12m = C-5 only (no C-2 data, see 12m_c2) |
| ngc4303 | 12m_c5 | 2025.1.01648.S | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | 21.12.: download of 2025.1.01648.S (goal NGC_4303_b: TP X664, 7m X662, 12m C-5 X65e) prepared |
| ngc4303 | 12m_c2 | 2025.1.01648.S | interferometer | – | – | – | – | – | – | – | – | – | – | – | – | – | 2026-12-21 | not observed: the C-2 (TM2) part of 2025.1.01648.S will not be observed (21.12.); NGC 4303 is imaged with TP, 7m and 12m C-5 only |
| ngc4303 | 12m+7m | 2019.2.00134.S, 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | 12m+7m = C-5 + 7m only (no C-2 data, see 12m_c2) |
| ngc4303 | 7m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | 12m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  | 12m+tp = C-5 + TP only (no C-2 data) |
| ngc4303 | 12m+7m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  | 12m+7m+tp = C-5 + 7m + TP only (no C-2 data) |
| ngc4321 | TP | 2017.1.00815.S, 2025.1.01648.S | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-21 | downloaded: 2017.1.00815.S, 2025.1.01648.S; TP imaging done (all 10 lines; 08.-16.12., 183 h; cubes confirmed on the server 21.12.) |
| ngc4321 | 7m | 2017.1.00815.S, 2025.1.01648.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | ⬜ | 2026-12-21 | 7m: all 10 lines running (re-run started 21.12., with 12m_c2 and 12m_c2+7m in one process; pblimit 0.25; no cont) |
| ngc4321 | 12m | 2017.1.00815.S, 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 12m_c5 | 2025.1.01648.S | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM1 observed, QA2 not passed yet (not in key) |
| ngc4321 | 12m_c2 | 2017.1.00815.S, 2025.1.01648.S | interferometer | ✅ | ✅ | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | ⬜ | 2026-12-21 | 12m_c2 (2017.1.00815.S 9 EBs + 2025.1.01648.S 2 EBs): all 10 lines running (started 21.12.; auto clean scales; no cont) |
| ngc4321 | 12m+7m | 2017.1.00815.S, 2025.1.01648.S | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 7m+tp | 2017.1.00815.S, 2025.1.01648.S | feather | – | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-21 | feather of 7m with TP, part of the 21.12. run |
| ngc4321 | 12m+tp | 2017.1.00815.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 12m+7m+tp | 2017.1.00815.S, 2025.1.01648.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | 12m_c2+7m | 2019.2.00134.S, 2025.1.01648.S | interferometer combination | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | 2026-12-13 | C-2 + 7m line imaging running (staging, imaging, postprocess; started 11.12.; no cont) \| 13.12.: all 10 lines done (imaged and post-processed; check log for clean scales used) |
| ngc1365 | 12m_c2+7m+tp | 2019.2.00134.S, 2025.1.01648.S | feather | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-13 | feather of 12m_c2+7m with TP, part of the 11.12. run \| 13.12.: all 10 lines done (feathered with TP) |
| ngc1672 | 12m_c2+7m | 2017.1.00230.S, 2018.1.01171.S, 2025.1.01648.S | interferometer combination | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ⬜ | 2026-12-21 | all 10 lines done (12m_c2 + 7m; staging, imaging, postprocess; pblimit 0.25, auto clean scales; started 14.12., confirmed 21.12.); cont not started |
| ngc1672 | 12m_c2+7m+tp | 2017.1.00230.S, 2018.1.01171.S, 2025.1.01648.S | feather | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-21 | all 10 lines feathered with TP (part of the 14.12. 12m_c2+7m run; confirmed 21.12.) |
| ngc4321 | 12m_c2+7m | 2017.1.00815.S, 2025.1.01648.S | interferometer combination | – | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | ⬜ | 2026-12-21 | C-2 + 7m: all 10 lines running (started 21.12.; auto clean scales; no cont) |
| ngc4321 | 12m_c2+7m+tp | 2017.1.00815.S, 2025.1.01648.S | feather | – | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-21 | feather of 12m_c2+7m with TP, part of the 21.12. run |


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
| ngc4254 | 12m+7m | 2024.1.01512.S | interferometer combination | – | – | ✅ | ✅ | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-28 | HCN and HCO+ done (16.12.); CS done (21.-24.12., imaging 64 h); HNCO done (confirmed 28.12.) (C-4 + C-1 + 7m; staging, imaging, postprocess; pblimit 0.25, auto clean scales); other lines and cont not started |
| ngc4254 | 7m+tp | 2024.1.01512.S | feather | – | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-11 | all 10 lines feathered with TP (7m run, 11.12.) |
| ngc4254 | 12m+tp | 2024.1.01512.S | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4254 | 12m+7m+tp | 2024.1.01512.S | feather | – | – | ✅ | ✅ | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-31 | HCN and HCO+ feather with TP done (16.12.); CS done (24.12.); HNCO done (confirmed 28.12.); other lines not started \| HCN sdintimaging test done (started 28.12., confirmed 31.12., output in products/sdint/; comparison with tclean + feather pending); the status columns refer to tclean + feather |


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


## Timing

**Computation time**

Generated by tools/timing_to_xlsx.py from bookkeeping/timing/*.csv (4 log file(s), 2026-12-21); edit the logs or the run scripts, not this tab.

Wall = elapsed time; CPU = CPU time of the process (Cores used = CPU / Wall); peak memory sampled during the step (Linux). restore rows: project = ALMA project, config = array; CPU only for --cores 1.

| Project | Step | Rows | Wall (h) | CPU (h) | Failed |
|---|---|---|---|---|---|
| 2017.1.00815.S | restore | 1 | 31.27 | 26.36 | 0 |
| 2019.2.00134.S | restore | 2 | 1.49 | 0 | 0 |
| 2024.1.01512.S | restore | 1 | 7.61 | 36.08 | 0 |
| 2025.1.01648.S | restore | 6 | 18.28 | 0 | 0 |
| almond | singledish | 15 | 367.35 | 342.43 | 0 |
| almond | staging | 2 | 6.44 | 82.98 | 0 |
| almond | imaging | 21 | 51.79 | 3215.9 | 0 |
| bars_densegas | singledish | 3 | 212.84 | 241.62 | 0 |
| bars_densegas | staging | 7 | 49.94 | 288 | 0 |
| bars_densegas | imaging | 70 | 208.73 | 7798.37 | 1 |
| bars_densegas | postprocess | 16 | 0.45 | 3.81 | 0 |
| ngc4254_densegas | singledish | 1 | 8.23 | 22.34 | 0 |
| ngc4254_densegas | staging | 3 | 104.49 | 444.44 | 0 |
| ngc4254_densegas | imaging | 23 | 212.06 | 9378.33 | 1 |
| ngc4254_densegas | postprocess | 2 | 0.17 | 1.94 | 0 |

**Per step, target, config and product (times of the latest successful run)**

| Project | Step | Target | Config | Product | Member | Status | Wall (h) | CPU (h) | Cores used | Peak memory (GB) | Host | Cores available | Finished | Runs | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2017.1.00815.S | restore | NGC_4321 | 12m |  | uid://A001/X128e/X382 | ✅ | 31.27 | 26.36 | 0.8 |  | scicomp3 | 112 | 2026-12-09 22:10 | 1 | CASA 5.4.0-70; raw 1032.3 GB; ok |
| 2019.2.00134.S | restore | NGC_4569 | 7m |  | uid://A001/X14c3/X105f | ✅ | 0.42 |  |  |  | scicomp3 | 112 | 2026-12-08 10:16 | 1 | CASA 6.1.1.15; raw 5.6 GB; ok |
| 2019.2.00134.S | restore | NGC_5248 | 7m |  | uid://A001/X14c3/X106b | ✅ | 1.08 |  |  |  | scicomp3 | 112 | 2026-12-08 10:56 | 1 | CASA 6.1.1.15; raw 14.3 GB; ok |
| 2024.1.01512.S | restore | M99 | 7m |  | uid://A001/X37c7/Xb7 | ✅ | 7.61 | 36.08 | 4.7 |  | scicomp3 | 112 | 2026-12-08 21:38 | 1 | CASA 6.7.4.8; raw 138.7 GB; ok |
| 2025.1.01648.S | restore | NGC_1365 | 12m |  | uid://A001/X3833/X20e | ✅ | 5.39 |  |  |  | scicomp3 | 112 | 2026-12-07 18:30 | 1 | CASA 6.6.6.18; raw 100.9 GB; ok |
| 2025.1.01648.S | restore | NGC_1365 | 7m |  | uid://A001/X3833/X210 | ✅ | 1.75 |  |  |  | scicomp3 | 112 | 2026-12-07 14:51 | 1 | CASA 6.6.6.17; raw 22.8 GB; ok |
| 2025.1.01648.S | restore | NGC_1672 | 12m |  | uid://A001/X3833/X218 | ✅ | 5.67 |  |  |  | scicomp3 | 112 | 2026-12-07 18:47 | 1 | CASA 6.6.6.17; raw 106.3 GB; ok |
| 2025.1.01648.S | restore | NGC_1672 | 7m |  | uid://A001/X3833/X21a | ✅ | 1.81 |  |  |  | scicomp3 | 112 | 2026-12-07 14:55 | 1 | CASA 6.6.6.17; raw 23.8 GB; ok |
| 2025.1.01648.S | restore | NGC_4321 | 12m |  | uid://A001/X3833/X22c | ✅ | 2.55 |  |  |  | scicomp3 | 112 | 2026-12-07 15:40 | 1 | CASA 6.7.4.8; raw 95.0 GB; ok |
| 2025.1.01648.S | restore | NGC_4321 | 7m |  | uid://A001/X3833/X22e | ✅ | 1.11 |  |  |  | scicomp3 | 112 | 2026-12-07 14:13 | 1 | CASA 6.6.6.18; raw 25.7 GB; ok |
| almond | singledish | ngc2903 |  |  |  | ✅ | 72.82 | 68 | 0.9 | 47 | scicomp3 | 112 | 2026-12-11 09:32 | 1 |  |
| almond | singledish | ngc2997 |  |  |  | ✅ | 32.59 | 28.83 | 0.9 | 16.5 | scicomp3 | 112 | 2026-12-09 17:19 | 1 |  |
| almond | singledish | ngc3059 |  |  |  | ✅ | 6.6 | 6.08 | 0.9 | 4.9 | scicomp3 | 112 | 2026-12-08 15:20 | 1 |  |
| almond | singledish | ngc3521 |  |  |  | ✅ | 13.65 | 12.51 | 0.9 | 8.4 | scicomp3 | 112 | 2026-12-08 22:23 | 1 |  |
| almond | singledish | ngc3621 |  |  |  | ✅ | 12.22 | 11.22 | 0.9 | 8 | scicomp3 | 112 | 2026-12-08 20:58 | 1 |  |
| almond | singledish | ngc4303 |  |  |  | ✅ | 7.27 | 6.25 | 0.9 | 7.3 | scicomp3 | 112 | 2026-12-08 16:01 | 1 |  |
| almond | singledish | ngc4321 |  |  |  | ✅ | 174.29 | 167.5 | 1 | 89.2 | scicomp3 | 112 | 2026-12-15 15:02 | 1 |  |
| almond | singledish | ngc4535 |  |  |  | ✅ | 3.01 | 2.39 | 0.8 | 4.2 | scicomp3 | 112 | 2026-12-08 11:46 | 1 |  |
| almond | singledish | ngc4536 |  |  |  | ✅ | 3.33 | 2.59 | 0.8 | 3.8 | scicomp3 | 112 | 2026-12-08 12:06 | 1 |  |
| almond | singledish | ngc4569 |  |  |  | ✅ | 5.81 | 4.94 | 0.9 | 5 | scicomp3 | 112 | 2026-12-08 14:35 | 1 |  |
| almond | singledish | ngc4826 |  |  |  | ✅ | 4.98 | 4.24 | 0.9 | 5.1 | scicomp3 | 112 | 2026-12-08 13:45 | 1 |  |
| almond | singledish | ngc5248 |  |  |  | ✅ | 9.64 | 8.88 | 0.9 | 6 | scicomp3 | 112 | 2026-12-08 18:25 | 1 |  |
| almond | singledish | ngc5643 |  |  |  | ✅ | 7.53 | 6.69 | 0.9 | 7.8 | scicomp3 | 112 | 2026-12-08 16:19 | 1 |  |
| almond | singledish | ngc6300 |  |  |  | ✅ | 4.79 | 4.11 | 0.9 | 4.1 | scicomp3 | 112 | 2026-12-08 13:35 | 1 |  |
| almond | singledish | ngc7496 |  |  |  | ✅ | 8.84 | 8.19 | 0.9 | 6.2 | scicomp3 | 112 | 2026-12-08 17:38 | 1 |  |
| almond | staging | ngc0628 | 7m |  |  | ✅ | 2.39 | 31.92 | 13.4 | 0.8 | scicomp3 | 112 | 2026-12-09 13:14 | 2 |  |
| almond | staging | ngc1672 | 7m |  |  | ✅ | 4.05 | 51.06 | 12.6 | 0.8 | scicomp1 | 112 | 2026-12-11 14:36 | 2 |  |
| almond | imaging | ngc0628 | 7m | cch10 |  | ✅ | 1.59 | 62.82 | 39.5 | 0.5 | scicomp2 | 112 | 2026-12-10 09:26 | 1 |  |
| almond | imaging | ngc0628 | 7m | cs21 |  | ✅ | 1.89 | 128.62 | 68.2 | 0.4 | scicomp3 | 112 | 2026-12-09 21:52 | 1 |  |
| almond | imaging | ngc0628 | 7m | h13cn10 |  | ✅ | 1.06 | 56.46 | 53.4 | 0.4 | scicomp3 | 112 | 2026-12-10 01:23 | 1 |  |
| almond | imaging | ngc0628 | 7m | h13cop10 |  | ✅ | 2.28 | 122.57 | 53.7 | 0.4 | scicomp3 | 112 | 2026-12-10 03:40 | 1 |  |
| almond | imaging | ngc0628 | 7m | h40alpha |  | ✅ | 1.67 | 65.55 | 39.2 | 0.5 | scicomp2 | 112 | 2026-12-10 12:47 | 1 |  |
| almond | imaging | ngc0628 | 7m | hcn10 |  | ✅ | 4.67 | 296.18 | 63.5 | 0.5 | scicomp3 | 112 | 2026-12-09 17:54 | 2 |  |
| almond | imaging | ngc0628 | 7m | hcop10 |  | ✅ | 2.07 | 172.71 | 83.4 | 0.4 | scicomp3 | 112 | 2026-12-09 19:58 | 1 |  |
| almond | imaging | ngc0628 | 7m | hnco43 |  | ✅ | 0.95 | 51.02 | 53.9 | 0.4 | scicomp3 | 112 | 2026-12-09 22:48 | 1 |  |
| almond | imaging | ngc0628 | 7m | sio21 |  | ✅ | 1.52 | 78.87 | 52 | 0.4 | scicomp3 | 112 | 2026-12-10 00:19 | 1 |  |
| almond | imaging | ngc0628 | 7m | so32 |  | ✅ | 1.68 | 65.45 | 38.9 | 0.5 | scicomp2 | 112 | 2026-12-10 11:07 | 1 |  |
| almond | imaging | ngc1672 | 7m | cch10 |  | ✅ | 0.36 | 21.33 | 60 | 2.2 | scicomp1 | 112 | 2026-12-10 22:19 | 1 |  |
| almond | imaging | ngc1672 | 7m | cont |  | ✅ | 29.03 | 1904.79 | 65.6 | 0.5 | scicomp1 | 112 | 2026-12-12 19:38 | 1 |  |
| almond | imaging | ngc1672 | 7m | cs21 |  | ✅ | 0.36 | 21.01 | 58.5 | 1.7 | scicomp1 | 112 | 2026-12-10 20:53 | 1 |  |
| almond | imaging | ngc1672 | 7m | h13cn10 |  | ✅ | 0.24 | 14.74 | 60.6 | 2 | scicomp1 | 112 | 2026-12-10 21:39 | 1 |  |
| almond | imaging | ngc1672 | 7m | h13cop10 |  | ✅ | 0.31 | 18.58 | 60.3 | 2 | scicomp1 | 112 | 2026-12-10 21:58 | 1 |  |
| almond | imaging | ngc1672 | 7m | h40alpha |  | ✅ | 0.25 | 14.86 | 58.8 | 2.2 | scicomp1 | 112 | 2026-12-10 22:53 | 1 |  |
| almond | imaging | ngc1672 | 7m | hcn10 |  | ✅ | 0.53 | 37.42 | 70.8 | 1.3 | scicomp1 | 112 | 2026-12-10 20:02 | 1 |  |
| almond | imaging | ngc1672 | 7m | hcop10 |  | ✅ | 0.49 | 31.26 | 64.1 | 1.5 | scicomp1 | 112 | 2026-12-10 20:32 | 1 |  |
| almond | imaging | ngc1672 | 7m | hnco43 |  | ✅ | 0.28 | 18.13 | 64.8 | 1.7 | scicomp1 | 112 | 2026-12-10 21:10 | 1 |  |
| almond | imaging | ngc1672 | 7m | sio21 |  | ✅ | 0.24 | 14.69 | 60.3 | 1.9 | scicomp1 | 112 | 2026-12-10 21:25 | 1 |  |
| almond | imaging | ngc1672 | 7m | so32 |  | ✅ | 0.32 | 18.84 | 58.7 | 2.1 | scicomp1 | 112 | 2026-12-10 22:38 | 1 |  |
| bars_densegas | singledish | ngc1365 |  |  |  | ✅ | 20.23 | 23.18 | 1.1 | 12.7 | scicomp3 | 112 | 2026-12-09 10:52 | 2 |  |
| bars_densegas | singledish | ngc1672 |  |  |  | ✅ | 9.68 | 10.75 | 1.1 | 6.1 | scicomp3 | 112 | 2026-12-09 00:20 | 1 |  |
| bars_densegas | singledish | ngc4321 |  |  |  | ✅ | 182.93 | 207.69 | 1.1 | 93.8 | scicomp3 | 112 | 2026-12-16 05:35 | 2 |  |
| bars_densegas | staging | ngc1365 | 12m_c2 |  |  | ✅ | 3.26 | 11.62 | 3.6 | 1.4 | scicomp2 | 112 | 2026-12-09 17:53 | 1 |  |
| bars_densegas | staging | ngc1365 | 12m_c2+7m |  |  | ✅ | 6.1 | 50.45 | 8.3 | 1.5 | scicomp1 | 112 | 2026-12-11 16:00 | 1 |  |
| bars_densegas | staging | ngc1365 | 7m |  |  | ✅ | 2.16 | 33.09 | 15.3 | 0.8 | scicomp2 | 112 | 2026-12-09 20:03 | 4 |  |
| bars_densegas | staging | ngc1672 | 12m_c2 |  |  | ✅ | 3.85 | 13.55 | 3.5 | 1.8 | scicomp2 | 112 | 2026-12-09 18:32 | 1 |  |
| bars_densegas | staging | ngc1672 | 12m_c2+7m |  |  | ✅ | 10.31 | 90.64 | 8.8 | 1.5 | scicomp3 | 112 | 2026-12-14 19:39 | 1 |  |
| bars_densegas | staging | ngc1672 | 7m |  |  | ✅ | 5.07 | 70.16 | 13.8 | 0.8 | scicomp2 | 112 | 2026-12-09 23:36 | 4 |  |
| bars_densegas | staging | ngc4321 | 7m |  |  | ✅ | 19.19 | 18.48 | 1 | 1.4 | scicomp2 | 112 | 2026-12-09 10:19 | 2 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2 | cch |  | ✅ | 1.17 | 39.27 | 33.6 | 4.5 | scicomp2 | 112 | 2026-12-10 05:29 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2 | cs |  | ✅ | 1.5 | 49.52 | 33 | 4.2 | scicomp2 | 112 | 2026-12-10 00:13 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2 | h13cn |  | ✅ | 0.96 | 31.93 | 33.2 | 4.4 | scicomp2 | 112 | 2026-12-10 03:25 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2 | h13cop |  | ✅ | 0.9 | 29.47 | 32.8 | 4.5 | scicomp2 | 112 | 2026-12-10 04:19 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2 | halpha |  | ✅ | 0.57 | 17.87 | 31.5 | 4.3 | scicomp2 | 112 | 2026-12-10 07:06 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2 | hcn |  | ✅ | 1.32 | 50.03 | 38 | 3.9 | scicomp2 | 112 | 2026-12-09 21:21 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2 | hcop |  | ✅ | 1.37 | 50.32 | 36.8 | 3.9 | scicomp2 | 112 | 2026-12-09 22:43 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2 | hnco |  | ✅ | 1.25 | 44.57 | 35.5 | 3.7 | scicomp2 | 112 | 2026-12-10 01:29 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2 | sio |  | ✅ | 0.97 | 31.88 | 32.8 | 4.4 | scicomp2 | 112 | 2026-12-10 02:27 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2 | so |  | ✅ | 1.06 | 34.18 | 32.2 | 4.2 | scicomp2 | 112 | 2026-12-10 06:32 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2+7m | cch |  | ✅ | 1.47 | 71.17 | 48.3 | 6.4 | scicomp1 | 112 | 2026-12-13 00:57 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2+7m | cs |  | ✅ | 7.56 | 327.48 | 43.3 | 6 | scicomp1 | 112 | 2026-12-12 13:38 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2+7m | h13cn |  | ✅ | 1.22 | 59.35 | 48.8 | 6.3 | scicomp1 | 112 | 2026-12-12 22:04 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2+7m | h13cop |  | ✅ | 1.42 | 69.71 | 49.2 | 6.3 | scicomp1 | 112 | 2026-12-12 23:29 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2+7m | halpha |  | ✅ | 1.42 | 65.2 | 45.9 | 6.1 | scicomp1 | 112 | 2026-12-13 04:05 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2+7m | hcn |  | ✅ | 5.51 | 242.18 | 44 | 5.4 | scicomp1 | 112 | 2026-12-11 21:31 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2+7m | hcop |  | ✅ | 8.56 | 388.46 | 45.4 | 5.5 | scicomp1 | 112 | 2026-12-12 06:04 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2+7m | hnco |  | ✅ | 5.38 | 242.25 | 45 | 5.5 | scicomp1 | 112 | 2026-12-12 19:01 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2+7m | sio |  | ✅ | 1.84 | 85.59 | 46.6 | 6.3 | scicomp1 | 112 | 2026-12-12 20:51 | 1 |  |
| bars_densegas | imaging | ngc1365 | 12m_c2+7m | so |  | ✅ | 1.71 | 80.06 | 46.7 | 6.1 | scicomp1 | 112 | 2026-12-13 02:40 | 1 |  |
| bars_densegas | imaging | ngc1365 | 7m | cch |  | ✅ | 2.06 | 98.11 | 47.6 | 0.8 | scicomp2 | 112 | 2026-12-10 21:47 | 2 |  |
| bars_densegas | imaging | ngc1365 | 7m | cont |  | ❌ | 0.02 | 0.09 | 5.4 | 0.6 | scicomp2 | 112 | 2026-12-09 11:24 | 2 | RuntimeError: Error in running Minor Cycle : MT-Cleaner error : Non-invertible Hessian. Please check if the multi-frequency data selection is appropriate for a polynomial fit of the desired order. |
| bars_densegas | imaging | ngc1365 | 7m | cs |  | ✅ | 1.68 | 101.42 | 60.4 | 0.8 | scicomp2 | 112 | 2026-12-10 14:46 | 2 |  |
| bars_densegas | imaging | ngc1365 | 7m | h13cn |  | ✅ | 1.33 | 62.64 | 47 | 0.8 | scicomp2 | 112 | 2026-12-10 18:26 | 2 |  |
| bars_densegas | imaging | ngc1365 | 7m | h13cop |  | ✅ | 1.29 | 62.04 | 47.9 | 0.8 | scicomp2 | 112 | 2026-12-10 19:44 | 2 |  |
| bars_densegas | imaging | ngc1365 | 7m | halpha |  | ✅ | 1.11 | 52.02 | 46.8 | 0.8 | scicomp2 | 112 | 2026-12-11 00:14 | 2 |  |
| bars_densegas | imaging | ngc1365 | 7m | hcn |  | ✅ | 2.93 | 130.33 | 44.5 | 0.8 | scicomp2 | 112 | 2026-12-10 10:02 | 3 |  |
| bars_densegas | imaging | ngc1365 | 7m | hcop |  | ✅ | 3.06 | 124.15 | 40.6 | 0.8 | scicomp2 | 112 | 2026-12-10 13:05 | 2 |  |
| bars_densegas | imaging | ngc1365 | 7m | hnco |  | ✅ | 1.2 | 75.05 | 62.4 | 0.8 | scicomp2 | 112 | 2026-12-10 15:59 | 2 |  |
| bars_densegas | imaging | ngc1365 | 7m | sio |  | ✅ | 1.13 | 59.64 | 53 | 0.8 | scicomp2 | 112 | 2026-12-10 17:06 | 2 |  |
| bars_densegas | imaging | ngc1365 | 7m | so |  | ✅ | 1.34 | 62.53 | 46.7 | 0.8 | scicomp2 | 112 | 2026-12-10 23:08 | 2 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2 | cch |  | ✅ | 2.16 | 37.41 | 17.3 | 3.2 | scicomp2 | 112 | 2026-12-10 13:08 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2 | cs |  | ✅ | 1.76 | 43.28 | 24.5 | 3.1 | scicomp2 | 112 | 2026-12-10 04:50 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2 | h13cn |  | ✅ | 1.85 | 33.52 | 18.2 | 3.2 | scicomp2 | 112 | 2026-12-10 09:00 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2 | h13cop |  | ✅ | 1.98 | 33.69 | 17 | 3.3 | scicomp2 | 112 | 2026-12-10 10:59 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2 | halpha |  | ✅ | 1.44 | 28.96 | 20.1 | 3.1 | scicomp2 | 112 | 2026-12-10 16:20 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2 | hcn |  | ✅ | 1.75 | 45.64 | 26.2 | 2.9 | scicomp2 | 112 | 2026-12-10 01:21 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2 | hcop |  | ✅ | 1.73 | 45.58 | 26.3 | 2.8 | scicomp2 | 112 | 2026-12-10 03:05 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2 | hnco |  | ✅ | 1.09 | 28.84 | 26.6 | 2.8 | scicomp2 | 112 | 2026-12-10 05:56 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2 | sio |  | ✅ | 1.23 | 30.48 | 24.9 | 3.2 | scicomp2 | 112 | 2026-12-10 07:09 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2 | so |  | ✅ | 1.74 | 36.37 | 20.9 | 3.2 | scicomp2 | 112 | 2026-12-10 14:53 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2+7m | cch |  | ✅ | 20.74 | 369.84 | 17.8 | 6.1 | scicomp3 | 112 | 2026-12-18 06:14 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2+7m | cs |  | ✅ | 11.64 | 418.29 | 35.9 | 5.7 | scicomp3 | 112 | 2026-12-16 10:13 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2+7m | h13cn |  | ✅ | 5.41 | 269.75 | 49.9 | 6 | scicomp3 | 112 | 2026-12-17 03:52 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2+7m | h13cop |  | ✅ | 5.63 | 271.04 | 48.2 | 6 | scicomp3 | 112 | 2026-12-17 09:30 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2+7m | halpha |  | ✅ | 5.91 | 203.11 | 34.3 | 5.8 | scicomp3 | 112 | 2026-12-19 03:31 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2+7m | hcn |  | ✅ | 13.29 | 486.19 | 36.6 | 5.2 | scicomp3 | 112 | 2026-12-15 08:56 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2+7m | hcop |  | ✅ | 13.64 | 473.82 | 34.7 | 5.2 | scicomp3 | 112 | 2026-12-15 22:34 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2+7m | hnco |  | ✅ | 6.4 | 263.03 | 41.1 | 5.2 | scicomp3 | 112 | 2026-12-16 16:37 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2+7m | sio |  | ✅ | 5.85 | 291 | 49.8 | 6 | scicomp3 | 112 | 2026-12-16 22:28 | 1 |  |
| bars_densegas | imaging | ngc1672 | 12m_c2+7m | so |  | ✅ | 15.37 | 323.35 | 21 | 5.8 | scicomp3 | 112 | 2026-12-18 21:36 | 1 |  |
| bars_densegas | imaging | ngc1672 | 7m | cch |  | ✅ | 1.82 | 127.47 | 70.1 | 1.9 | scicomp2 | 112 | 2026-12-11 09:41 | 2 |  |
| bars_densegas | imaging | ngc1672 | 7m | cont |  | ✅ | 0.18 | 9.29 | 50.3 | 0.9 | scicomp2 | 112 | 2026-12-09 10:33 | 1 |  |
| bars_densegas | imaging | ngc1672 | 7m | cs |  | ✅ | 1.82 | 127.14 | 70 | 1.6 | scicomp2 | 112 | 2026-12-11 03:00 | 2 |  |
| bars_densegas | imaging | ngc1672 | 7m | h13cn |  | ✅ | 1.22 | 86.46 | 70.8 | 1.8 | scicomp2 | 112 | 2026-12-11 06:38 | 2 |  |
| bars_densegas | imaging | ngc1672 | 7m | h13cop |  | ✅ | 1.23 | 86.45 | 70.4 | 1.8 | scicomp2 | 112 | 2026-12-11 07:52 | 2 |  |
| bars_densegas | imaging | ngc1672 | 7m | halpha |  | ✅ | 1.26 | 86.38 | 68.7 | 1.9 | scicomp2 | 112 | 2026-12-11 12:31 | 4 |  |
| bars_densegas | imaging | ngc1672 | 7m | hcn |  | ✅ | 4.93 | 214.46 | 43.5 | 1.3 | scicomp2 | 112 | 2026-12-10 21:16 | 3 |  |
| bars_densegas | imaging | ngc1672 | 7m | hcop |  | ✅ | 3.92 | 198.58 | 50.7 | 1.4 | scicomp2 | 112 | 2026-12-11 01:11 | 3 |  |
| bars_densegas | imaging | ngc1672 | 7m | hnco |  | ✅ | 1.19 | 85.78 | 72.1 | 1.6 | scicomp2 | 112 | 2026-12-11 04:11 | 2 |  |
| bars_densegas | imaging | ngc1672 | 7m | sio |  | ✅ | 1.23 | 86.44 | 70.4 | 1.8 | scicomp2 | 112 | 2026-12-11 05:25 | 2 |  |
| bars_densegas | imaging | ngc1672 | 7m | so |  | ✅ | 1.59 | 108.9 | 68.7 | 1.9 | scicomp2 | 112 | 2026-12-11 11:16 | 2 |  |
| bars_densegas | imaging | ngc4321 | 7m | cch |  | interrupted | 0.44 | 1.22 | 2.8 | 1.3 | scicomp2 | 112 | 2026-12-09 13:50 | 1 |  |
| bars_densegas | imaging | ngc4321 | 7m | cs |  | ✅ | 0.48 | 1.27 | 2.6 | 1.3 | scicomp2 | 112 | 2026-12-09 11:57 | 1 |  |
| bars_densegas | imaging | ngc4321 | 7m | h13cn |  | ✅ | 0.42 | 1.11 | 2.7 | 1.3 | scicomp2 | 112 | 2026-12-09 13:03 | 1 |  |
| bars_densegas | imaging | ngc4321 | 7m | h13cop |  | ✅ | 0.35 | 0.93 | 2.7 | 1.3 | scicomp2 | 112 | 2026-12-09 13:24 | 1 |  |
| bars_densegas | imaging | ngc4321 | 7m | hcn |  | ✅ | 0.56 | 1.53 | 2.7 | 1.2 | scicomp2 | 112 | 2026-12-09 14:31 | 2 |  |
| bars_densegas | imaging | ngc4321 | 7m | hcop |  | interrupted | 0.53 | 1.47 | 2.8 | 1.3 | scicomp2 | 112 | 2026-12-09 11:28 | 2 |  |
| bars_densegas | imaging | ngc4321 | 7m | hnco |  | ✅ | 0.33 | 0.87 | 2.7 | 1.3 | scicomp2 | 112 | 2026-12-09 12:17 | 1 |  |
| bars_densegas | imaging | ngc4321 | 7m | sio |  | ✅ | 0.35 | 0.94 | 2.7 | 1.3 | scicomp2 | 112 | 2026-12-09 12:38 | 1 |  |
| bars_densegas | postprocess | ngc1365 | all | cch |  | ✅ | 0.02 | 0.08 | 4 | 1.3 | scicomp1 | 112 | 2026-12-13 04:17 | 2 |  |
| bars_densegas | postprocess | ngc1365 | all | cs |  | ✅ | 0.03 | 0.29 | 10.1 | 1.3 | scicomp1 | 112 | 2026-12-13 04:10 | 2 |  |
| bars_densegas | postprocess | ngc1365 | all | h13cn |  | ✅ | 0.05 | 0.2 | 4.1 | 0.7 | scicomp2 | 112 | 2026-12-11 00:28 | 1 |  |
| bars_densegas | postprocess | ngc1365 | all | h13cop |  | ✅ | 0.02 | 0.12 | 5.2 | 1.3 | scicomp1 | 112 | 2026-12-13 04:16 | 2 |  |
| bars_densegas | postprocess | ngc1365 | all | halpha |  | ✅ | 0.05 | 0.45 | 9.2 | 0.8 | scicomp1 | 112 | 2026-12-13 04:23 | 2 |  |
| bars_densegas | postprocess | ngc1365 | all | hcn |  | ✅ | 0.02 | 0.3 | 13.7 | 1.3 | scicomp1 | 112 | 2026-12-13 04:07 | 2 |  |
| bars_densegas | postprocess | ngc1365 | all | hcop |  | ✅ | 0.03 | 0.33 | 10.8 | 1.1 | scicomp1 | 112 | 2026-12-13 04:08 | 2 |  |
| bars_densegas | postprocess | ngc1365 | all | hnco |  | ✅ | 0.03 | 0.24 | 8.7 | 1.3 | scicomp1 | 112 | 2026-12-13 04:12 | 2 |  |
| bars_densegas | postprocess | ngc1365 | all | sio |  | ✅ | 0.03 | 0.24 | 8.6 | 1.4 | scicomp1 | 112 | 2026-12-13 04:13 | 2 |  |
| bars_densegas | postprocess | ngc1365 | all | so |  | ✅ | 0.04 | 0.31 | 7.6 | 0.8 | scicomp1 | 112 | 2026-12-13 04:20 | 2 |  |
| bars_densegas | postprocess | ngc1672 | all | cs |  | ✅ | 0.03 | 0.29 | 10.6 | 1 | scicomp3 | 112 | 2026-12-19 03:35 | 1 |  |
| bars_densegas | postprocess | ngc1672 | all | halpha |  | ✅ | 0.02 | 0.27 | 11.5 | 0.8 | scicomp3 | 112 | 2026-12-19 03:42 | 1 |  |
| bars_densegas | postprocess | ngc1672 | all | hcn |  | ✅ | 0.02 | 0.14 | 7.2 | 0.8 | scicomp3 | 112 | 2026-12-19 03:32 | 2 |  |
| bars_densegas | postprocess | ngc1672 | all | hcop |  | ✅ | 0.02 | 0.14 | 7.2 | 0.8 | scicomp3 | 112 | 2026-12-19 03:33 | 2 |  |
| bars_densegas | postprocess | ngc1672 | all | hnco |  | ✅ | 0.02 | 0.14 | 7.4 | 0.8 | scicomp3 | 112 | 2026-12-19 03:36 | 2 |  |
| bars_densegas | postprocess | ngc1672 | all | so |  | ✅ | 0.02 | 0.28 | 11.4 | 0.8 | scicomp3 | 112 | 2026-12-19 03:40 | 1 |  |
| ngc4254_densegas | singledish | ngc4254 |  |  |  | ✅ | 8.23 | 22.34 | 2.7 | 22.4 | scicomp1 | 112 | 2026-12-04 15:44 | 1 |  |
| ngc4254_densegas | staging | ngc4254 | 12m+7m |  |  | ✅ | 8.84 | 49.63 | 5.6 | 1.9 | scicomp1 | 112 | 2026-12-13 20:01 | 1 |  |
| ngc4254_densegas | staging | ngc4254 | 12m_c4 |  |  | ✅ | 84.54 | 226.21 | 2.7 | 2.3 | scicomp3 | 112 | 2026-12-12 02:50 | 1 |  |
| ngc4254_densegas | staging | ngc4254 | 7m |  |  | ✅ | 11.11 | 168.6 | 15.2 | 0.8 | scicomp3 | 112 | 2026-12-09 20:58 | 2 |  |
| ngc4254_densegas | imaging | ngc4254 | 12m+7m | hcn |  | ✅ | 16.9 | 830.9 | 49.2 | 16.1 | scicomp1 | 112 | 2026-12-14 12:55 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 12m+7m | hcop |  | ✅ | 49.31 | 1723.01 | 34.9 | 16.3 | scicomp1 | 112 | 2026-12-16 14:13 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 12m_c4 | cch |  | ✅ | 19.77 | 590.21 | 29.8 | 11.9 | scicomp3 | 112 | 2026-12-16 00:07 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 12m_c4 | cont |  | ❌ | 2.72 | 151.9 | 55.9 | 1.8 | scicomp3 | 112 | 2026-12-16 13:25 | 1 | RuntimeError: Error in running Minor Cycle : MT-Cleaner error : Non-invertible Hessian. Please check if the multi-frequency data selection is appropriate for a polynomial fit of the desired order. |
| ngc4254_densegas | imaging | ngc4254 | 12m_c4 | cs |  | ✅ | 14.04 | 588.19 | 41.9 | 12.1 | scicomp3 | 112 | 2026-12-13 19:48 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 12m_c4 | h13cn |  | ✅ | 3.7 | 130.64 | 35.3 | 11.8 | scicomp3 | 112 | 2026-12-14 11:55 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 12m_c4 | h13cop |  | ✅ | 16.42 | 551.72 | 33.6 | 11.8 | scicomp3 | 112 | 2026-12-15 04:21 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 12m_c4 | halpha |  | ✅ | 4.33 | 139.59 | 32.2 | 12 | scicomp3 | 112 | 2026-12-16 10:42 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 12m_c4 | hcn |  | ✅ | 14.02 | 594.72 | 42.4 | 10.9 | scicomp3 | 112 | 2026-12-12 16:51 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 12m_c4 | hcop |  | ✅ | 12.9 | 606.42 | 47 | 11.2 | scicomp3 | 112 | 2026-12-13 05:46 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 12m_c4 | hnco |  | ✅ | 9.19 | 436.29 | 47.5 | 11 | scicomp3 | 112 | 2026-12-14 05:00 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 12m_c4 | sio |  | ✅ | 3.23 | 130.46 | 40.4 | 11.9 | scicomp3 | 112 | 2026-12-14 08:13 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 12m_c4 | so |  | ✅ | 6.25 | 204.43 | 32.7 | 12.2 | scicomp3 | 112 | 2026-12-16 06:22 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 7m | cch |  | ✅ | 3.35 | 249.05 | 74.2 | 1.1 | scicomp3 | 112 | 2026-12-11 05:49 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 7m | cs |  | ✅ | 4.67 | 280.8 | 60.2 | 1.1 | scicomp3 | 112 | 2026-12-10 14:00 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 7m | h13cn |  | ✅ | 2.78 | 197.5 | 71.1 | 1.1 | scicomp3 | 112 | 2026-12-10 23:46 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 7m | h13cop |  | ✅ | 2.69 | 196.86 | 73.2 | 1.1 | scicomp3 | 112 | 2026-12-11 02:28 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 7m | halpha |  | ✅ | 3.25 | 241.95 | 74.4 | 1.1 | scicomp3 | 112 | 2026-12-11 12:14 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 7m | hcn |  | ✅ | 7.77 | 406.81 | 52.4 | 1 | scicomp3 | 112 | 2026-12-10 04:44 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 7m | hcop |  | ✅ | 4.6 | 416.29 | 90.4 | 1 | scicomp3 | 112 | 2026-12-10 09:20 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 7m | hnco |  | ✅ | 3.4 | 199.39 | 58.6 | 1 | scicomp3 | 112 | 2026-12-10 17:24 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 7m | sio |  | ✅ | 3.59 | 251.91 | 70.1 | 1.1 | scicomp3 | 112 | 2026-12-10 21:00 | 1 |  |
| ngc4254_densegas | imaging | ngc4254 | 7m | so |  | ✅ | 3.16 | 259.29 | 82 | 1.1 | scicomp3 | 112 | 2026-12-11 08:59 | 1 |  |
| ngc4254_densegas | postprocess | ngc4254 | all | hcn |  | ✅ | 0.11 | 1.35 | 12.7 | 3.7 | scicomp1 | 112 | 2026-12-16 14:20 | 1 |  |
| ngc4254_densegas | postprocess | ngc4254 | all | hcop |  | ✅ | 0.06 | 0.58 | 9.9 | 3.7 | scicomp1 | 112 | 2026-12-16 14:23 | 1 |  |
