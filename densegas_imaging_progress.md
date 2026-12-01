# densegas_imaging_progress

<<<<<<< HEAD
Quick view generated from `densegas_imaging_progress.xlsx` (saved 2026-12-01 07:14) by `tools/xlsx_to_markdown.py`. Edit the spreadsheet, not this file; the GitHub Action regenerates this view on every push.
=======
Quick view generated from `densegas_imaging_progress.xlsx` (saved 2026-12-01 07:22) by `tools/xlsx_to_markdown.py`. Edit the spreadsheet, not this file; the GitHub Action regenerates this view on every push.
>>>>>>> ab1e627 (remove columns with EBs (Data) from progress tables)

Status: ✅ done · 🔄 running · ❌ failed · ⬜ todo · – not applicable

Tabs: [Summary](#summary) · [almond](#almond) · [bars_densegas](#bars_densegas) · [ngc2903_densegas](#ngc2903_densegas) · [ngc4254_densegas](#ngc4254_densegas) · [ngc4321_densegas](#ngc4321_densegas)

## Summary

**Data reduction progress**

| Project | Stage cells | done | running | failed | todo | Done (%) |
|---|---|---|---|---|---|---|
| almond | 850 | 5 | 0 | 0 | 845 | 0.6% |
<<<<<<< HEAD
| bars_densegas | 346 | 0 | 0 | 0 | 346 | 0 |
| ngc2903_densegas | 78 | 0 | 0 | 0 | 78 | 0 |
=======
| bars_densegas | 346 | 0 | 0 | 0 | 346 | 0.0% |
| ngc2903_densegas | 78 | 0 | 0 | 0 | 78 | 0.0% |
>>>>>>> ab1e627 (remove columns with EBs (Data) from progress tables)
| ngc4254_densegas | 34 | 2 | 1 | 0 | 31 | 5.9% |
| ngc4321_densegas | 78 | 3 | 0 | 0 | 75 | 3.8% |

**How to use**

Edit only the coloured status cells on the project tabs (Download, Calibration, Imaging <line>), plus Updated and Notes.

Imaging lines: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha in all projects, and cont (continuum, interferometer rows only).

Status values (dropdown): todo, running, done, failed. Grey cells = stage does not apply to that row.

Download = raw + auxiliary data in calibration/ (singledish and single-array rows). Calibration = scriptForPI restore (single arrays only).

Imaging = PHANGS TP pipeline for singledish rows, imaging for interferometer rows, feathering with TP for the +tp rows.

Post-processing is not tracked yet.

Rows exist only where the galaxy has data for every array of the configuration (from the ms_file_key of each project).

Example: almond, ngc0628 TP: Download = done, Imaging HCN = running (2026-11-28).

Summary counts update automatically.


## almond

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc0628 | TP | singledish | ✅ | – | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-11-28 | single-dish step running (HCN only) after the utilsSingleDish NumPy 2 patch |
| ngc0628 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc0628 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1097 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1097 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1097 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1365 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1385 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1385 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1385 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1511 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1511 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1511 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1546 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1546 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1546 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1566 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1566 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1566 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1672 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1792 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1792 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1792 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2566 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2566 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc2566 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2903 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2903 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc2903 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2997 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2997 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc2997 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc3059 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc3059 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc3059 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc3521 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc3521 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc3521 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc3621 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc3621 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc3621 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4303 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | TP | singledish | ✅ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4535 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4535 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4535 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4536 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4536 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4536 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4569 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4569 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4569 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4826 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4826 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4826 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc5248 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc5248 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc5248 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc5643 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc5643 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc5643 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc6300 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc6300 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc6300 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc7496 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc7496 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc7496 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |


## bars_densegas

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc1097 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1097 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1097 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1365 | 12m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1365 | 12m+7m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1365 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | 12m+7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1672 | 12m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1672 | 12m+7m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1672 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | 12m+7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4303 | 12m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4303 | 12m+7m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4303 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | 12m+7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 12m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 12m+7m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 12m+7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |


## ngc2903_densegas

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc2903 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2903 | 7m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc2903 | 12m | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc2903 | 12m+7m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc2903 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2903 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2903 | 12m+7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |


## ngc4254_densegas

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

<<<<<<< HEAD
| Target | Config | Kind | Data | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc4254 | TP | singledish | tp: 1 set | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4254 | 12m | interferometer | 12m: 12 EBs | ✅ | ✅ | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | Dec 1: issue with postprocessing (SD needed) |
| ngc4254 | 12m+tp | feather | 12m: 12 EBs + tp: 1 set | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
=======
| Target | Config | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc4254 | TP | singledish | ⬜ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4254 | 12m | interferometer | ✅ | ✅ | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | Dec 1: issue with postprocessing (SD needed) |
| ngc4254 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
>>>>>>> ab1e627 (remove columns with EBs (Data) from progress tables)


## ngc4321_densegas

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc4321 | TP | singledish | ✅ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 12m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 12m+7m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 12m+7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
