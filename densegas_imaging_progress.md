# densegas_imaging_progress

Quick view generated from `densegas_imaging_progress.xlsx` (saved 2026-12-02 10:47) by `tools/xlsx_to_markdown.py`. Edit the spreadsheet, not this file; the GitHub Action regenerates this view on every push.

Status: ✅ done · 🔄 running · ❌ failed · ⬜ todo · – not applicable

Tabs: [Summary](#summary) · [almond](#almond) · [bars_densegas](#bars_densegas) · [ngc2903_densegas](#ngc2903_densegas) · [ngc4254_densegas](#ngc4254_densegas) · [ngc4321_densegas](#ngc4321_densegas)

## Summary

**Data reduction progress**

| Project | Stage cells | done | running | failed | todo | Done (%) |
|---|---|---|---|---|---|---|
| almond | 850 | 60 | 241 | 0 | 549 | 7.1% |
| bars_densegas | 442 | 2 | 10 | 0 | 430 | 0.5% |
| ngc2903_densegas | 78 | 3 | 0 | 0 | 75 | 3.8% |
| ngc4254_densegas | 102 | 3 | 2 | 0 | 97 | 2.9% |
| ngc4321_densegas | 78 | 3 | 0 | 0 | 75 | 3.8% |

**How to use**

Edit only the coloured status cells on the project tabs (Download, Calibration, Imaging <line>), plus Updated and Notes.

Imaging lines: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha in all projects, and cont (continuum, interferometer rows only).

Status values (dropdown): todo, running, done, failed. Grey cells = stage does not apply to that row.

Download = raw + auxiliary data in calibration/ (singledish and single-array rows). Calibration = scriptForPI restore (single arrays only).

Imaging = PHANGS TP pipeline for singledish rows, imaging for interferometer rows, feathering with TP for the +tp rows.

Post-processing is not tracked yet.

Rows exist only where the galaxy has data for every array of the configuration (from the ms_file_key of each project).

12m in bars_densegas / ngc4254_densegas: one row per 12m configuration (12m_c5/12m_c2, 12m_c4/12m_c1 = Observing Tool C-5/C-2, C-4/C-1) with Download and Calibration;

  the 12m row combines both configurations (imaging only). Configuration rows are listed before their data arrive (see Notes).

Example: almond, ngc0628 TP: Download = done, Imaging HCN = running (2026-11-28).

Summary counts update automatically.


## almond

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc0628 | TP | singledish | ✅ | – | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ | – | 2026-12-01 | single-dish step running (HCN only) after the utilsSingleDish NumPy 2 patch (solved and merged by 01.12.26) |
| ngc0628 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc0628 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1097 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc1097 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc1097 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc1365 | 7m | interferometer | ✅ | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc1365 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1385 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc1385 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc1385 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1511 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc1511 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc1511 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1546 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc1546 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc1546 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1566 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc1566 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc1566 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc1672 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc1672 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1792 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc1792 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc1792 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2566 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc2566 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc2566 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2903 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc2903 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc2903 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2997 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc2997 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc2997 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc3059 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc3059 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc3059 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc3521 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc3521 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc3521 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc3621 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc3621 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc3621 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc4303 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc4303 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc4321 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc4321 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4535 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc4535 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc4535 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4536 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc4536 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc4536 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4569 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc4569 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc4569 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4826 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc4826 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc4826 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc5248 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc5248 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc5248 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc5643 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc5643 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc5643 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc6300 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc6300 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc6300 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc7496 | TP | singledish | ✅ | – | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | 🔄 | – | 2026-12-02 |  |
| ngc7496 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc7496 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |


## bars_densegas

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc1097 | TP | singledish | ✅ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-02 |  |
| ngc1097 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc1097 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | TP | singledish | 🔄 | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-02 | downloaded: 2019.2.00134.S; still needed: 2025.1.01648.S |
| ngc1365 | 7m | interferometer | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 | downloaded: 2019.2.00134.S; still needed: 2025.1.01648.S |
| ngc1365 | 12m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1365 | 12m_c5 | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM1 not in the archive yet |
| ngc1365 | 12m_c2 | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1365 | 12m+7m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1365 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1365 | 12m+7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | TP | singledish | 🔄 | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-02 | downloaded: 2018.1.01171.S; still needed: 2025.1.01648.S |
| ngc1672 | 7m | interferometer | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 | downloaded: 2017.1.00230.S, 2018.1.01171.S; still needed: 2025.1.01648.S |
| ngc1672 | 12m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1672 | 12m_c5 | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM1 observed, QA2 not passed yet (not in key) |
| ngc1672 | 12m_c2 | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1672 | 12m+7m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc1672 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc1672 | 12m+7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | TP | singledish | 🔄 | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-02 | downloaded: 2019.2.00134.S; still needed: 2025.1.01648.S |
| ngc4303 | 7m | interferometer | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 | downloaded: 2019.2.00134.S; still needed: 2025.1.01648.S |
| ngc4303 | 12m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4303 | 12m_c5 | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4303 | 12m_c2 | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM2 not in the archive yet |
| ngc4303 | 12m+7m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4303 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4303 | 12m+7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | TP | singledish | 🔄 | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-02 | downloaded: 2017.1.00815.S; still needed: 2025.1.01648.S |
| ngc4321 | 7m | interferometer | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 | downloaded: 2017.1.00815.S; still needed: 2025.1.01648.S |
| ngc4321 | 12m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 12m_c5 | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM1 observed, QA2 not passed yet (not in key) |
| ngc4321 | 12m_c2 | interferometer | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 | downloaded: 2017.1.00815.S; still needed: 2013.1.00634.S, 2025.1.01648.S |
| ngc4321 | 12m+7m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4321 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4321 | 12m+7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |


## ngc2903_densegas

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc2903 | TP | singledish | ✅ | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – | 2026-12-02 |  |
| ngc2903 | 7m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc2903 | 12m | interferometer | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | 2026-12-02 |  |
| ngc2903 | 12m+7m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc2903 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2903 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc2903 | 12m+7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |


## ngc4254_densegas

_Imaging: HCN, HCO+, CS, HNCO, SiO, H13CN, H13CO+, CCH, SO, Halpha, cont_

| Target | Config | Kind | Download | Calibration | HCN | HCO+ | CS | HNCO | SiO | H13CN | H13CO+ | CCH | SO | Halpha | cont | Updated | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ngc4254 | TP | singledish | ✅ | – | 🔄 | 🔄 | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4254 | 7m | interferometer | ✅ | ✅ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4254 | 12m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | Dec 1: issue with postprocessing (SD needed) |
| ngc4254 | 12m_c4 | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4254 | 12m_c1 | interferometer | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  | TM2 observed 2026-11-13, QA2 not passed yet (not in key) |
| ngc4254 | 12m+7m | interferometer combination | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ |  |  |
| ngc4254 | 7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4254 | 12m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |
| ngc4254 | 12m+7m+tp | feather | – | – | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | ⬜ | – |  |  |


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
