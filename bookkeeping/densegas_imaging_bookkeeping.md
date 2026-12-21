# densegas_imaging_bookkeeping

Quick view generated from `densegas_imaging_bookkeeping.xlsx` (saved 2026-12-13 11:00) by `tools/xlsx_to_markdown.py`. Edit the spreadsheet, not this file; the GitHub Action regenerates this view on every push.

Tabs: [Summary](#summary) · [All data](#all-data) · [almond](#almond) · [bars_densegas](#bars_densegas) · [ngc2903_densegas](#ngc2903_densegas) · [ngc4254_densegas](#ngc4254_densegas) · [ngc4321_densegas](#ngc4321_densegas)

## Summary

**PHANGS dense-gas imaging: data bookkeeping**

| Imaging project | Galaxies | Project IDs | Data sets | In default run | 12m sets | 7m sets | TP sets | MSs / TP dirs in default run | 12m_c5 sets | 12m_c4 sets | 12m_c2 sets | 12m_c1 sets |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| almond | 26 | 5 | 57 | 53 | 0 | 27 | 26 | 223 | 0 | 0 | 0 | 0 |
| bars_densegas | 5 | 7 | 32 | 24 | 5 | 10 | 9 | 130 | 1 | 0 | 4 | 0 |
| ngc2903_densegas | 1 | 3 | 8 | 8 | 4 | 2 | 2 | 58 | 0 | 2 | 2 | 0 |
| ngc4254_densegas | 1 | 2 | 5 | 3 | 1 | 1 | 1 | 48 | 0 | 1 | 0 | 0 |
| ngc4321_densegas | 1 | 1 | 3 | 3 | 1 | 1 | 1 | 64 | 0 | 0 | 0 | 0 |

Note: "In default run" = the data set has active (not commented-out) rows in that project's ms_file_key.txt; the set counts include only those.

**All project IDs**

| Project ID | PI | Title | Members (All data) | Used in |
|---|---|---|---|---|
| 2012.1.00001.S | Sheth, Kartik | The Molecular Medium in the Prototypical Barred Spiral NGC 1097 | 2 | bars_densegas |
| 2013.1.00634.S | Leroy, Adam | Does the Dense Gas Fraction Control SF/H2? | 4 | bars_densegas, ngc4254_densegas |
| 2017.1.00230.S | Leroy, Adam | Dense Gas Tracers, Star Formation, Cloud Properties, and Galaxy Structure in Five Nearby Spiral Galaxies | 8 | almond, bars_densegas, ngc2903_densegas |
| 2017.1.00815.S | Gallagher, Molly | A Wide, Deep Dense Gas Map of M100 to Connect Extragalactic and Galactic Dense Gas Results | 4 | almond, bars_densegas, ngc4321_densegas |
| 2018.1.01171.S | Leroy, Adam | An ACA Survey of Dense Gas Across, the Nearest, Brightest Southern Galaxy Disks | 22 | almond, bars_densegas |
| 2018.1.01695.S | Bigiel, Frank | Extragalactic Cloud Scale Observations of High Critical Density Tracers - Bridging the Gap to the Milky Way | 2 | ngc2903_densegas |
| 2019.2.00134.S | Usero, Antonio | An ACA Survey of Dense Gas in Nearby Galaxies | 24 | almond, bars_densegas |
| 2021.1.00740.S | Barnes, Ashley | Extragalactic Cloud Scale Observations of High Critical Density Tracers - Bridging the Gap to the Milky Way | 4 | almond, ngc2903_densegas |
| 2024.1.01512.S | Neumann, Lukas | A Deep, Full-Galaxy Dense Gas Map of M99 | 4 | ngc4254_densegas |
| 2025.1.01648.S | Neumann, Lukas | Dense gas and star formation in galactic bars | 16 | bars_densegas |

**How to use**

'All data' is the master table (one row per member OUS); edit it there. PI, SB name, QA2 status, data rights and CASA version on the project tabs are looked up from it.

Project tabs list every data set used (or listed but commented out) in that imaging project's keys/ms_file_key.txt.

"Rows in ms key" = number of MSs (12m/7m) or TP member directories listed for that member: active rows only for data in the default run, otherwise all (commented-out) rows.

Counts and lookups are formulas and update automatically when the file is opened.

12m configurations ('All data', last two columns): '12m config (OT)' = configuration requested in

the Observing Tool (TM1/TM2), as given by the PI. 'Observed config (archive)' = nearest standard

configuration of the antenna pads in the archive (ivoa.obscore antenna_arrays, compared with the

CASA alma.cycleN.M.cfg pad lists of the observing cycle), and the longest baseline Lmax. The archive

table lists only one or two sample EBs per member. Cycle 1/2 names: C32-N / C34-N.

12m array tags (project tabs, column Array): the array tag of the member in that project's ms_file_key.txt.

Projects with 12m data in two configurations use one tag per configuration: bars_densegas 12m_c5 / 12m_c2,

ngc2903_densegas 12m_c4 / 12m_c2, ngc4254_densegas 12m_c4 / 12m_c1; ngc4321_densegas and the commented-out

2012.1.00001.S rows keep '12m'. '12m sets' counts all of them; the '12m_c* sets' columns count each configuration.


## All data

| Project ID | PI | Target | Array | Member OUS UID | Group OUS UID | Science goal OUS UID | CASA version | SB name | Band | QA2 status | Data rights | Pipeline version | Reduction mode | Executions | Version source | Notes | 12m config (OT) | Observed config (archive) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2012.1.00001.S | Sheth, Kartik | NGC1097 | 12m | uid://A002/X5a9a13/X7b7 | uid://A002/X5a9a13/X7b6 | uid://A002/X5a9a13/X7b5 |  | NGC1097_110_12m_C32-5 | B3 | Pass | Public |  | manual calibration (no pipeline manifest) | 3 EBs | no pipeline manifest; CASA version only inside the auxiliary tar (not read) | Cycle 1; CS at 0.8 km/s, 0.9". Listed commented out in bars_densegas (small FOV) |  | C34-3, Lmax 556-784 m (3 EBs in archive table) |
| 2012.1.00001.S | Sheth, Kartik | NGC1097 | 12m | uid://A002/X5ce05d/X1d6 | uid://A002/X5ce05d/X1d5 | uid://A002/X5ce05d/X1d4 |  | NGC1097_89_12m_C32-5 | B3 | Pass | Public |  | manual calibration (no pipeline manifest) | 2 EBs | no pipeline manifest; CASA version only inside the auxiliary tar (not read) | Cycle 1; HCN/HCO+ at 0.8 km/s, 1.3". Listed commented out in bars_densegas (small FOV) |  | C34-3, Lmax 646 m (2 EBs in archive table) |
| 2013.1.00634.S | Leroy, Adam | NGC_4321 | 12m | uid://A001/X144/X9a | uid://A001/X144/X99 | uid://A001/X144/X98 |  | NGC_4321_a_03_TE | B3 | Pass | Public |  | manual calibration (no pipeline manifest) | 1 EBs | no pipeline manifest; CASA version only inside the auxiliary tar (not read) | Cycle 2 TE; HCN/HCO+/CS at 3.8 km/s. Listed but commented out in bars_densegas (skipped for now, 2026-12-08) |  | C34-2, Lmax 349 m (1 EB in archive table) |
| 2013.1.00634.S | Leroy, Adam | NGC_4321 | 12m | uid://A001/X144/Xaa | uid://A001/X144/Xa9 | uid://A001/X144/Xa8 |  | NGC_4321_b_03_TE | B3 | Pass | Public |  | manual calibration (no pipeline manifest) | 1 EBs | no pipeline manifest; CASA version only inside the auxiliary tar (not read) | Cycle 2 TE; CS only. Listed but commented out in bars_densegas (skipped for now, 2026-12-08) |  | C34-1, Lmax 349 m (1 EB in archive table) |
| 2013.1.00634.S | Leroy, Adam | NGC_4254 | 12m | uid://A001/X144/X96 | uid://A001/X144/X95 | uid://A001/X144/X94 |  | NGC_4254_a_03_TE | B3 | Pass | Public |  | manual calibration (no pipeline manifest) | 1 EBs | no pipeline manifest; CASA version only inside the auxiliary tar (not read) | Cycle 2 TE, single pointing (~2'); HCN/HCO+/CS at 3.8 km/s. Listed but commented out in ngc4254_densegas (adds little to the imaging) |  | C34-2, Lmax 349 m (1 EB in archive table) |
| 2013.1.00634.S | Leroy, Adam | NGC_4254 | 12m | uid://A001/X144/Xa6 | uid://A001/X144/Xa5 | uid://A001/X144/Xa4 |  | NGC_4254_b_03_TE | B3 | Pass | Public |  | manual calibration (no pipeline manifest) | 1 EBs | no pipeline manifest; CASA version only inside the auxiliary tar (not read) | Cycle 2 TE, single pointing (~2'); CS only. Listed but commented out in ngc4254_densegas (adds little to the imaging) |  | C34-1, Lmax 349 m (1 EB in archive table) |
| 2017.1.00230.S | Leroy, Adam | NGC_0628 | 7m | uid://A001/X12ce/X70 | uid://A001/X12ce/X6f | uid://A001/X12ce/X6e | 5.4.0-70 | NGC_0628_a_03_7M | B3 | Pass | Public | 42254M (Pipeline-CASA54-P1-B) | PL calibration and imaging | 9.80 of 9 | QA2 report (HTML) |  |  |  |
| 2017.1.00230.S | Leroy, Adam | NGC_0628 | TP | uid://A001/X12ce/X72 | uid://A001/X12ce/X6f | uid://A001/X12ce/X6e | 5.1.1-5 | NGC_0628_a_03_TP | B3 | Pass | Public | 40896 (Pipeline-CASA51-P2-B) | PL calibration and imaging | 20.53 of 20 | QA2 report (HTML) |  |  |  |
| 2017.1.00230.S | Leroy, Adam | NGC_1672 | 7m | uid://A001/X12ce/X76 | uid://A001/X12ce/X75 | uid://A001/X12ce/X74 | 5.4.0-70 | NGC_1672_a_03_7M | B3 | Pass | Public | 42254M (Pipeline-CASA54-P1-B) | PL calibration and imaging | 9.00 of 9 | QA2 report (HTML) |  |  |  |
| 2017.1.00230.S | Leroy, Adam | NGC_1672 | TP | uid://A001/X12ce/X78 | uid://A001/X12ce/X75 | uid://A001/X12ce/X74 | 5.4.0-68 | NGC_1672_a_03_TP | B3 | SemiPass | Public | 42030M (Pipeline-CASA54-P1-B) | Pipeline calibration and imaging | 14.11 of 20 | QA2 report (HTML) | SemiPass: only 14.11 of 20 executions observed |  |  |
| 2017.1.00230.S | Leroy, Adam | NGC_2903 | 7m | uid://A001/X12ce/X7c | uid://A001/X12ce/X7b | uid://A001/X12ce/X7a | 5.4.0-70 | NGC_2903_a_03_7M | B3 | Pass | Public | 42254M (Pipeline-CASA54-P1-B) | PL calibration and imaging | 9.00 of 10 | QA2 report (HTML) |  |  |  |
| 2017.1.00230.S | Leroy, Adam | NGC_2903 | TP | uid://A001/X12ce/X7e | uid://A001/X12ce/X7b | uid://A001/X12ce/X7a | 5.4.0-68 | NGC_2903_a_03_TP | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | Pipeline calibration and imaging | 20.60 of 23 | QA2 report (HTML) |  |  |  |
| 2017.1.00230.S | Leroy, Adam | NGC_4303 | 7m | uid://A001/X12ce/X82 | uid://A001/X12ce/X81 | uid://A001/X12ce/X80 |  | NGC_4303_a_03_7M | B3 |  |  |  |  |  | — | Listed as group member in the TP QA2 report; no data for it in the archive |  |  |
| 2017.1.00230.S | Leroy, Adam | NGC_4303 | TP | uid://A001/X12ce/X84 | uid://A001/X12ce/X81 | uid://A001/X12ce/X80 | 5.4.0-68 | NGC_4303_a_03_TP | B3 | SemiPass | Public | 42030M (Pipeline-CASA54-P1-B) | Pipeline calibration and imaging | 2.00 of 19 | QA2 report (HTML) | SemiPass: only 2 of 19 executions; QA2 note: pipeline did not detect any spectral line |  |  |
| 2017.1.00815.S | Gallagher, Molly | NGC_4321 | 12m | uid://A001/X128e/X382 | uid://A001/X128e/X381 | uid://A001/X128e/X380 | 5.4.0-70 | NGC_4321_a_03_TM1 | B3 | Pass | Public | 42254M (Pipeline-CASA54-P1-B) | PL calibration with manual imaging | 12.00 of 11 | QA2 report (HTML) | Manual imaging (CASA 5.4.0-70, 2019-06-19); scriptForImaging.py in delivery |  | C2, Lmax 361 m (2 EBs in archive table) |
| 2017.1.00815.S | Gallagher, Molly | NGC_4321 | 7m | uid://A001/X128e/X384 | uid://A001/X128e/X381 | uid://A001/X128e/X380 | 5.4.0-70 | NGC_4321_a_03_7M | B3 | Pass | Public | 42254 (Pipeline-CASA54-P1-B) | Pipeline calibration and imaging | 52.70 of 52 | QA2 report (HTML) |  |  |  |
| 2017.1.00815.S | Gallagher, Molly | NGC_4321 | TP | uid://A001/X128e/X386 | uid://A001/X128e/X381 | uid://A001/X128e/X380 |  | query_a_03_TP | B3 |  |  |  |  |  | — | Listed as group member in QA2 reports (SB 'query_a_03_TP'); no science data for it in the archive |  |  |
| 2017.1.00815.S | Gallagher, Molly | NGC_4321 | TP | uid://A001/X128e/X388 | uid://A001/X128e/X381 | uid://A001/X128e/X380 | 5.4.0-68 | NGC_4321_a_03_TP | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | Single-dish pipeline (calibration and imaging) | 120.97 of 120 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_1097 | 7m | uid://A001/X133d/X4094 | uid://A001/X133d/X4093 | uid://A001/X133d/X4092 | 5.4.0-70 | NGC_1097_a_03_7M | B3 | Pass | Public | 42254 (Pipeline-CASA54-P1-B) | PL calibration and imaging | 14.10 of 14 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_1097 | TP | uid://A001/X133d/X4096 | uid://A001/X133d/X4093 | uid://A001/X133d/X4092 | 5.4.0-68 | NGC_1097_a_03_TP | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | Pipeline calibration and imaging | 29.60 of 29 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_1385 | 7m | uid://A001/X133d/X409a | uid://A001/X133d/X4099 | uid://A001/X133d/X4098 | 5.4.0-68 | NGC_1385_a_03_7M | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | PL calibration and imaging | 4.50 of 4 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_1385 | TP | uid://A001/X133d/X409c | uid://A001/X133d/X4099 | uid://A001/X133d/X4098 | 5.4.0-68 | NGC_1385_a_03_TP | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | Pipeline calibration and imaging | 9.52 of 9 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_1511 | 7m | uid://A001/X133d/X40a0 | uid://A001/X133d/X409f | uid://A001/X133d/X409e | 5.4.0-68 | NGC_1511_a_03_7M | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | PL calibration and imaging | 3.00 of 3 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_1511 | TP | uid://A001/X133d/X40a2 | uid://A001/X133d/X409f | uid://A001/X133d/X409e | 5.4.0-68 | NGC_1511_a_03_TP | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | Pipeline calibration and imaging | 7.88 of 6 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_1566 | 7m | uid://A001/X133d/X40a6 | uid://A001/X133d/X40a5 | uid://A001/X133d/X40a4 | 5.4.0-70 | NGC_1566_a_03_7M | B3 | Pass | Public | Unknown | PL calibration and imaging | 7.40 of 8 | QA2 report (HTML) | Pipeline version recorded as 'Unknown' in both QA2 report and pipeline_manifest.xml |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_1566 | TP | uid://A001/X133d/X40a8 | uid://A001/X133d/X40a5 | uid://A001/X133d/X40a4 | 5.4.0-70 | NGC_1566_a_03_TP | B3 | Pass | Public | 42254M (Pipeline-CASA54-P1-B) | PL calibration and imaging | 17.80 of 17 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_1672 | 7m | uid://A001/X133d/X40ac | uid://A001/X133d/X40ab | uid://A001/X133d/X40aa | 5.4.0-70 | NGC_1672_a_03_7M | B3 | Pass | Public | 42254 (Pipeline-CASA54-P1-B) | PL calibration and imaging | 6.00 of 6 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_1672 | TP | uid://A001/X133d/X40ae | uid://A001/X133d/X40ab | uid://A001/X133d/X40aa | 5.4.0-68 | NGC_1672_a_03_TP | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | Pipeline calibration and imaging | 14.00 of 13 | QA2 report (HTML) | QA2 note: after combining EBs, spw 17 barely detects two lines |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_1792 | 7m | uid://A001/X133d/X40b2 | uid://A001/X133d/X40b1 | uid://A001/X133d/X40b0 | 5.4.0-68 | NGC_1792_a_03_7M | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | PL calibration and imaging | 6.84 of 6 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_1792 | TP | uid://A001/X133d/X40b4 | uid://A001/X133d/X40b1 | uid://A001/X133d/X40b0 | 5.4.0-68 | NGC_1792_a_03_TP | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | Pipeline calibration and imaging | 15.08 of 15 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_2566 | 7m | uid://A001/X133d/X40b8 | uid://A001/X133d/X40b7 | uid://A001/X133d/X40b6 | 5.4.0-70 | NGC_2566_a_03_7M | B3 | Pass | Public | 42254 (Pipeline-CASA54-P1-B) | PL calibration and imaging | 4.50 of 4 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_2566 | TP | uid://A001/X133d/X40ba | uid://A001/X133d/X40b7 | uid://A001/X133d/X40b6 | 5.4.0-68 | NGC_2566_a_03_TP | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | PL calibration and imaging | 12.00 of 9 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_3059 | 7m | uid://A001/X133d/X40be | uid://A001/X133d/X40bd | uid://A001/X133d/X40bc | 5.4.0-70 | NGC_3059_a_03_7M | B3 | Pass | Public | 42254 (Pipeline-CASA54-P1-B) | PL calibration and imaging | 4.50 of 4 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_3059 | TP | uid://A001/X133d/X40c0 | uid://A001/X133d/X40bd | uid://A001/X133d/X40bc | 5.4.0-68 | NGC_3059_a_03_TP | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | Pipeline calibration and imaging | 8.88 of 8 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_5643 | 7m | uid://A001/X133d/X40c4 | uid://A001/X133d/X40c3 | uid://A001/X133d/X40c2 | 5.4.0-70 | NGC_5643_a_03_7M | B3 | Pass | Public | 42254 (Pipeline-CASA54-P1-B) | PL calibration and imaging | 4.50 of 4 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_5643 | TP | uid://A001/X133d/X40c6 | uid://A001/X133d/X40c3 | uid://A001/X133d/X40c2 | 5.4.0-70 | NGC_5643_a_03_TP | B3 | Pass | Public | 42254 (Pipeline-CASA54-P1-B) | PL calibration and imaging | 10.56 of 9 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_6300 | 7m | uid://A001/X133d/X40ca | uid://A001/X133d/X40c9 | uid://A001/X133d/X40c8 | 5.4.0-70 | NGC_6300_a_03_7M | B3 | Pass | Public | 42254M (Pipeline-CASA54-P1-B) | PL calibration and imaging | 3.59 of 3 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_6300 | TP | uid://A001/X133d/X40cc | uid://A001/X133d/X40c9 | uid://A001/X133d/X40c8 | 5.4.0-70 | NGC_6300_a_03_TP | B3 | Pass | Public | 42254M (Pipeline-CASA54-P1-B) | Pipeline calibration and imaging | 6.17 of 6 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_7496 | 7m | uid://A001/X133d/X40d0 | uid://A001/X133d/X40cf | uid://A001/X133d/X40ce | 5.4.0-68 | NGC_7496_a_03_7M | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | PL calibration and imaging | 6.10 of 4 | QA2 report (HTML) |  |  |  |
| 2018.1.01171.S | Leroy, Adam | NGC_7496 | TP | uid://A001/X133d/X40d2 | uid://A001/X133d/X40cf | uid://A001/X133d/X40ce | 5.4.0-68 | NGC_7496_a_03_TP | B3 | Pass | Public | 42030M (Pipeline-CASA54-P1-B) | PL calibration and imaging | 10.00 of 9 | QA2 report (HTML) |  |  |  |
| 2018.1.01695.S | Bigiel, Frank | NGC2903 | 12m | uid://A001/X133d/X4016 | uid://A001/X133d/X4015 | uid://A001/X133d/X4014 | 5.4.0-70 | NGC2903_a_03_TM1 | B3 | Pass | Public | 42254 (Pipeline-CASA54-P1-B) | pipeline (hifa_cal) | 3 EBs | pipeline_manifest.xml | Dedicated high-resolution dense-gas programme for NGC 2903 (not ALMOND), resubmitted as 2021.1.00740.S. Used in ngc2903_densegas |  | C4, Lmax 784 m (1 EB in archive table) |
| 2018.1.01695.S | Bigiel, Frank | NGC2903 | 12m | uid://A001/X133d/X4018 | uid://A001/X133d/X4015 | uid://A001/X133d/X4014 | 5.4.0-70 | NGC2903_a_03_TM2 | B3 | Pass | Public | 42254M (Pipeline-CASA54-P1-B) | pipeline (hifa_cal) | 2 EBs | pipeline_manifest.xml | Dedicated high-resolution dense-gas programme for NGC 2903 (not ALMOND), resubmitted as 2021.1.00740.S. Used in ngc2903_densegas |  | C2, Lmax 361 m (2 EBs in archive table) |
| 2019.2.00134.S | Usero, Antonio | NGC1365 | 7m | uid://A001/X14c3/X1041 | uid://A001/X14c3/X1040 | uid://A001/X14c3/X103f | 5.6.1-8 | NGC1365_a_03_7M | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 6.79 of 6 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC1365 | TP | uid://A001/X14c3/X1043 | uid://A001/X14c3/X1040 | uid://A001/X14c3/X103f | 5.6.1-8 | NGC1365_a_03_TP | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 14.10 of 14 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_1546 | 7m | uid://A001/X14c3/X1077 | uid://A001/X14c3/X1076 | uid://A001/X14c3/X1075 | 5.6.1-8 | NGC_1546_a_03_7M | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | Pipeline calibration and imaging | 3.00 of 2 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_1546 | TP | uid://A001/X14c3/X1079 | uid://A001/X14c3/X1076 | uid://A001/X14c3/X1075 | 5.6.1-8 | NGC_1546_a_03_TP | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 5.01 of 3 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_2997 | 7m | uid://A001/X14c3/X1047 | uid://A001/X14c3/X1046 | uid://A001/X14c3/X1045 | 5.6.1-8 | NGC_2997_a_03_7M | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 10.43 of 11 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_2997 | TP | uid://A001/X14c3/X1049 | uid://A001/X14c3/X1046 | uid://A001/X14c3/X1045 | 5.6.1-8 | NGC_2997_a_03_TP | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 29.12 of 28 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_3521 | 7m | uid://A001/X14c3/X104d | uid://A001/X14c3/X104c | uid://A001/X14c3/X104b | 5.6.1-8 | NGC_3521_a_03_7M | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 5.26 of 5 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_3521 | TP | uid://A001/X14c3/X104f | uid://A001/X14c3/X104c | uid://A001/X14c3/X104b | 5.6.1-8 | NGC_3521_a_03_TP | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 12.19 of 11 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_3621 | 7m | uid://A001/X14c3/X1053 | uid://A001/X14c3/X1052 | uid://A001/X14c3/X1051 | 5.6.1-8 | NGC_3621_a_03_7M | B3 | Pass | Public | 42866 (Pipeline-CASA56-P1-B) | PL calibration and imaging | 5.98 of 6 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_3621 | TP | uid://A001/X14c3/X1055 | uid://A001/X14c3/X1052 | uid://A001/X14c3/X1051 | 5.6.1-8 | NGC_3621_a_03_TP | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 16.95 of 14 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_4303 | 7m | uid://A001/X14c3/X1059 | uid://A001/X14c3/X1058 | uid://A001/X14c3/X1057 | 5.6.1-8 | NGC_4303_a_03_7M | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 3.00 of 3 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_4303 | TP | uid://A001/X14c3/X105b | uid://A001/X14c3/X1058 | uid://A001/X14c3/X1057 | 5.6.1-8 | NGC_4303_a_03_TP | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 7.94 of 7 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_4535 | 7m | uid://A001/X14c3/X1071 | uid://A001/X14c3/X1070 | uid://A001/X14c3/X106f | 5.6.1-8 | NGC_4535_a_03_7M | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 2.98 of 2 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_4535 | TP | uid://A001/X14c3/X1073 | uid://A001/X14c3/X1070 | uid://A001/X14c3/X106f | 5.6.1-8 | NGC_4535_a_03_TP | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 3.96 of 3 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_4536 | 7m | uid://A001/X14c3/X107d | uid://A001/X14c3/X107c | uid://A001/X14c3/X107b | 5.6.1-8 | NGC_4536_a_03_7M | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 2.83 of 2 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_4536 | TP | uid://A001/X14c3/X107f | uid://A001/X14c3/X107c | uid://A001/X14c3/X107b | 5.6.1-8 | NGC_4536_a_03_TP | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 4.07 of 3 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_4569 | 7m | uid://A001/X14c3/X105f | uid://A001/X14c3/X105e | uid://A001/X14c3/X105d | 6.1.1.15 | NGC_4569_a_03_7M | B3 | Pass | Public | 2020.1.0.40 | PL calibration and imaging | 2.73 of 3 | QA2 report (HTML) | Processed later (2021) than the rest of the project |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_4569 | TP | uid://A001/X14c3/X1061 | uid://A001/X14c3/X105e | uid://A001/X14c3/X105d | 5.6.1-8 | NGC_4569_a_03_TP | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 7.93 of 6 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_4826 | 7m | uid://A001/X14c3/X1065 | uid://A001/X14c3/X1064 | uid://A001/X14c3/X1063 | 5.6.1-8 | NGC_4826_a_03_7M | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 3.00 of 3 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_4826 | TP | uid://A001/X14c3/X1067 | uid://A001/X14c3/X1064 | uid://A001/X14c3/X1063 | 5.6.1-8 | NGC_4826_a_03_TP | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 6.93 of 6 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_5128 | 7m | uid://A001/X14c3/X1083 | uid://A001/X14c3/X1082 | uid://A001/X14c3/X1081 | 6.2.1.7 | NGC_5128_a_03_7M | B3 | Not passed (archive flag) | Public | 2021.2.0.128 |  |  | pipeline_manifest.xml | QA2 report is PDF only; archive qa2_passed = F (likely SemiPass) |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_5128 | TP | uid://A001/X14c3/X1085 | uid://A001/X14c3/X1082 | uid://A001/X14c3/X1081 | 5.6.1-8 | NGC_5128_a_03_TP | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 12.74 of 11 | QA2 report (HTML) |  |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_5248 | 7m | uid://A001/X14c3/X106b | uid://A001/X14c3/X106a | uid://A001/X14c3/X1069 | 6.1.1.15 | NGC_5248_a_03_7M | B3 | Pass | Public | 2020.1.0.40 |  |  | pipeline_manifest.xml | QA2 report is PDF only |  |  |
| 2019.2.00134.S | Usero, Antonio | NGC_5248 | TP | uid://A001/X14c3/X106d | uid://A001/X14c3/X106a | uid://A001/X14c3/X1069 | 5.6.1-8 | NGC_5248_a_03_TP | B3 | Pass | Public | 42866M (Pipeline-CASA56-P1-B) | PL calibration and imaging | 10.93 of 10 | QA2 report (HTML) |  |  |  |
| 2021.1.00740.S | Barnes, Ashley | NGC2903 | 12m | uid://A001/X1590/X1ce8 | uid://A001/X1590/X1ce7 | uid://A001/X1590/X1ce6 | 6.2.1.7 | NGC2903_a_03_TM1 | B3 | Pass | Public | 2021.2.0.128 |  |  | pipeline_manifest.xml | QA2 report is PDF only; pipeline recipe hifa_calimage_renorm. Dedicated high-resolution dense-gas programme for NGC 2903 (not ALMOND); 12m used in the ngc2903 keys |  | C4, Lmax 784-977 m (2 EBs in archive table) |
| 2021.1.00740.S | Barnes, Ashley | NGC2903 | 12m | uid://A001/X1590/X1cea | uid://A001/X1590/X1ce7 | uid://A001/X1590/X1ce6 | 6.5.4.9 | NGC2903_a_03_TM2 | B3 | Pass | Public | 2023.1.0.124 |  |  | pipeline_manifest.xml | QA2 report is PDF only; pipeline recipe hifa_calimage_selfcal (processed later than the rest of the group). Dedicated high-resolution dense-gas programme for NGC 2903 (not ALMOND); 12m used in the ngc2903 keys |  | C2, Lmax 314 m (2 EBs in archive table) |
| 2021.1.00740.S | Barnes, Ashley | NGC2903 | 7m | uid://A001/X1590/X1cec | uid://A001/X1590/X1ce7 | uid://A001/X1590/X1ce6 | 6.2.1.7 | NGC2903_a_03_7M | B3 | Pass | Public | 2021.2.0.128 |  | 27 EBs | pipeline_manifest.xml | QA2 report is PDF only. Dedicated high-resolution dense-gas programme for NGC 2903 (not ALMOND); its 7m is combined with the ALMOND 2017.1.00230.S 7m in the ALMOND and ngc2903 keys |  |  |
| 2021.1.00740.S | Barnes, Ashley | NGC2903 | TP | uid://A001/X1590/X1cee | uid://A001/X1590/X1ce7 | uid://A001/X1590/X1ce6 | 6.2.1.7 | NGC2903_a_03_TP | B3 | Pass | Public | 2021.2.0.128 |  | 31 EBs | pipeline_manifest.xml | QA2 report is PDF only; HCN/HCO+ in spw19 (not spw17). Dedicated high-resolution dense-gas programme for NGC 2903 (not ALMOND); its TP is combined with the ALMOND 2017.1.00230.S TP in the ALMOND and ngc2903 keys |  |  |
| 2024.1.01512.S | Neumann, Lukas | M99 | 12m | uid://A001/X37c7/Xb3 | uid://A001/X37c7/Xb2 | uid://A001/X37c7/Xb1 | 6.6.1.17 | M99_a_03_TM1 | B3 | Pass | Public | 2024.1.0.8 |  |  | pipeline_manifest.xml | QA2 report is PDF only | C4 | C4, Lmax 784 m (1 EB in archive table) |
| 2024.1.01512.S | Neumann, Lukas | M99 | 12m | uid://A001/X37c7/Xb5 | uid://A001/X37c7/Xb2 | uid://A001/X37c7/Xb1 |  | M99_a_03_TM2 | B3 | Not passed (archive flag) | Proprietary |  |  | 6 QA0-pass (+1 not QA0-pass) | — | Delivered 2026-12-10; downloaded and restored with scriptForPI (pipeline, run_scriptForPI.py --include-not-passed), finished 2026-12-13; CASA/pipeline version and QA2 status still to read from the delivery | C1 | C2, Lmax 314 m (2 EBs in archive table) |
| 2024.1.01512.S | Neumann, Lukas | M99 | 7m | uid://A001/X37c7/Xb7 | uid://A001/X37c7/Xb2 | uid://A001/X37c7/Xb1 | 6.7.4.8  | M99_a_03_7M | B3 | Pass | Proprietary | 2026.2.0.27  |  | 35 EBs | — (manifest needs login) | QA2 Pass (checked 2026-12-01); proprietary until 2026-12-02; CASA version to read from pipeline_manifest.xml after download |  |  |
| 2024.1.01512.S | Neumann, Lukas | M99 | TP | uid://A001/X37c7/Xb9 | uid://A001/X37c7/Xb2 | uid://A001/X37c7/Xb1 | 6.6.1.17 | M99_a_03_TP | B3 | Pass | Public | 2024.1.0.8 |  |  | pipeline_manifest.xml | QA2 report is PDF only |  |  |
| 2025.1.01648.S | Neumann, Lukas | NGC_1365 | 12m | uid://A001/X3833/X20e | uid://A001/X3833/X20b | uid://A001/X3833/X20a |  | NGC_1365_a_03_TM2 | B3 | Pass | Proprietary |  |  |  | — | Proprietary until 2027-03-25; archive login needed | C2 | C2, Lmax 484 m (1 EB in archive table) |
| 2025.1.01648.S | Neumann, Lukas | NGC_1365 | 7m | uid://A001/X3833/X210 | uid://A001/X3833/X20b | uid://A001/X3833/X20a |  | NGC_1365_a_03_7M | B3 | Pass | Proprietary |  |  |  | — | Proprietary until 2026-12-25; archive login needed |  |  |
| 2025.1.01648.S | Neumann, Lukas | NGC_1365 | TP | uid://A001/X3833/X212 | uid://A001/X3833/X20b | uid://A001/X3833/X20a |  | NGC_1365_a_03_TP | B3 | Pass | Proprietary |  |  |  | — | Proprietary until 2026-12-10; archive login needed |  |  |
| 2025.1.01648.S | Neumann, Lukas | NGC_1672 | 12m | uid://A001/X3833/X216 | uid://A001/X3833/X215 | uid://A001/X3833/X214 |  | NGC_1672_a_03_TM1 | B3 | Not passed (archive flag) | Proprietary |  |  |  | — | No products delivered yet | C5 | C4, Lmax 1091 m (1 EB in archive table) |
| 2025.1.01648.S | Neumann, Lukas | NGC_1672 | 12m | uid://A001/X3833/X218 | uid://A001/X3833/X215 | uid://A001/X3833/X214 |  | NGC_1672_a_03_TM2 | B3 | Pass | Proprietary |  |  |  | — | Proprietary until 2027-03-05; archive login needed | C2 | C2, Lmax 313 m (1 EB in archive table) |
| 2025.1.01648.S | Neumann, Lukas | NGC_1672 | 7m | uid://A001/X3833/X21a | uid://A001/X3833/X215 | uid://A001/X3833/X214 |  | NGC_1672_a_03_7M | B3 | Pass | Proprietary |  |  |  | — | Proprietary until 2026-12-25; archive login needed |  |  |
| 2025.1.01648.S | Neumann, Lukas | NGC_1672 | TP | uid://A001/X3833/X21c | uid://A001/X3833/X215 | uid://A001/X3833/X214 |  | NGC_1672_a_03_TP | B3 | Pass | Proprietary |  |  |  | — | Becomes public 2026-11-27 19:49 UTC (tonight) |  |  |
| 2025.1.01648.S | Neumann, Lukas | NGC_4303 | 7m | uid://A001/X3833/X224 | uid://A001/X3833/X21f | uid://A001/X3833/X21e |  | NGC_4303_a_03_7M | B3 | Not passed (archive flag) | Proprietary |  |  |  | — | Proprietary until 2027-01-08; archive login needed |  |  |
| 2025.1.01648.S | Neumann, Lukas | NGC_4303 | TP | uid://A001/X3833/X226 | uid://A001/X3833/X21f | uid://A001/X3833/X21e |  | NGC_4303_a_03_TP | B3 | Not passed (archive flag) | Proprietary |  |  |  | — | Proprietary until 2027-01-08; archive login needed |  |  |
| 2025.1.01648.S | Neumann, Lukas | NGC_4303 | 12m | uid://A001/X3873/X65e | uid://A001/X3873/X65d | uid://A001/X3873/X65c |  | NGC_4303_b_03_TM1 | B3 | Pass | Proprietary |  |  |  | — | Second science goal for NGC 4303 ('_b_'); proprietary until 2027-05-28 | C5 | C4, Lmax 1091 m (1 EB in archive table) |
| 2025.1.01648.S | Neumann, Lukas | NGC_4303 | 7m | uid://A001/X3873/X662 | uid://A001/X3873/X65d | uid://A001/X3873/X65c |  | NGC_4303_b_03_7M | B3 | Pass | Proprietary |  |  |  | — | Proprietary until 2027-03-29; archive login needed |  |  |
| 2025.1.01648.S | Neumann, Lukas | NGC_4303 | TP | uid://A001/X3873/X664 | uid://A001/X3873/X65d | uid://A001/X3873/X65c |  | NGC_4303_b_03_TP | B3 | Pass | Proprietary |  |  |  | — | Proprietary until 2027-03-17; archive login needed |  |  |
| 2025.1.01648.S | Neumann, Lukas | NGC_4321 | 12m | uid://A001/X3833/X22a | uid://A001/X3833/X229 | uid://A001/X3833/X228 |  | NGC_4321_a_03_TM1 | B3 | Not passed (archive flag) | Proprietary |  |  |  | — | No products delivered yet | C5 | C5/C4, Lmax 1261-1431 m (2 EBs in archive table) |
| 2025.1.01648.S | Neumann, Lukas | NGC_4321 | 12m | uid://A001/X3833/X22c | uid://A001/X3833/X229 | uid://A001/X3833/X228 |  | NGC_4321_a_03_TM2 | B3 | Pass | Proprietary |  |  |  | — | Proprietary until 2027-11-19; archive login needed | C2 | C2, Lmax 314 m (2 EBs in archive table) |
| 2025.1.01648.S | Neumann, Lukas | NGC_4321 | 7m | uid://A001/X3833/X22e | uid://A001/X3833/X229 | uid://A001/X3833/X228 |  | NGC_4321_a_03_7M | B3 | Pass | Proprietary |  |  |  | — | Proprietary until 2027-04-07; archive login needed |  |  |
| 2025.1.01648.S | Neumann, Lukas | NGC_4321 | TP | uid://A001/X3833/X230 | uid://A001/X3833/X229 | uid://A001/X3833/X228 |  | NGC_4321_a_03_TP | B3 | Pass | Proprietary |  |  |  | — | Proprietary until 2027-05-06; archive login needed |  |  |


## almond

| Target | Array | Project ID | Member OUS UID | PI | SB name | QA2 status | Data rights | CASA version | Rows in ms key | In default run |
|---|---|---|---|---|---|---|---|---|---|---|
| ngc0628 | TP | 2017.1.00230.S | uid://A001/X12ce/X72 | Leroy, Adam | NGC_0628_a_03_TP | Pass | Public | 5.1.1-5 | 1 | yes |
| ngc0628 | 7m | 2017.1.00230.S | uid://A001/X12ce/X70 | Leroy, Adam | NGC_0628_a_03_7M | Pass | Public | 5.4.0-70 | 10 | yes |
| ngc1097 | TP | 2018.1.01171.S | uid://A001/X133d/X4096 | Leroy, Adam | NGC_1097_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc1097 | 7m | 2018.1.01171.S | uid://A001/X133d/X4094 | Leroy, Adam | NGC_1097_a_03_7M | Pass | Public | 5.4.0-70 | 12 | yes |
| ngc1365 | TP | 2019.2.00134.S | uid://A001/X14c3/X1043 | Usero, Antonio | NGC1365_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc1365 | 7m | 2019.2.00134.S | uid://A001/X14c3/X1041 | Usero, Antonio | NGC1365_a_03_7M | Pass | Public | 5.6.1-8 | 5 | yes |
| ngc1385 | TP | 2018.1.01171.S | uid://A001/X133d/X409c | Leroy, Adam | NGC_1385_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc1385 | 7m | 2018.1.01171.S | uid://A001/X133d/X409a | Leroy, Adam | NGC_1385_a_03_7M | Pass | Public | 5.4.0-68 | 3 | yes |
| ngc1511 | TP | 2018.1.01171.S | uid://A001/X133d/X40a2 | Leroy, Adam | NGC_1511_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc1511 | 7m | 2018.1.01171.S | uid://A001/X133d/X40a0 | Leroy, Adam | NGC_1511_a_03_7M | Pass | Public | 5.4.0-68 | 2 | yes |
| ngc1546 | TP | 2019.2.00134.S | uid://A001/X14c3/X1079 | Usero, Antonio | NGC_1546_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc1546 | 7m | 2019.2.00134.S | uid://A001/X14c3/X1077 | Usero, Antonio | NGC_1546_a_03_7M | Pass | Public | 5.6.1-8 | 2 | yes |
| ngc1566 | TP | 2018.1.01171.S | uid://A001/X133d/X40a8 | Leroy, Adam | NGC_1566_a_03_TP | Pass | Public | 5.4.0-70 | 1 | yes |
| ngc1566 | 7m | 2018.1.01171.S | uid://A001/X133d/X40a6 | Leroy, Adam | NGC_1566_a_03_7M | Pass | Public | 5.4.0-70 | 5 | yes |
| ngc1672 | TP | 2017.1.00230.S | uid://A001/X12ce/X78 | Leroy, Adam | NGC_1672_a_03_TP | SemiPass | Public | 5.4.0-68 | 1 | no (commented out) |
| ngc1672 | TP | 2018.1.01171.S | uid://A001/X133d/X40ae | Leroy, Adam | NGC_1672_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc1672 | 7m | 2017.1.00230.S | uid://A001/X12ce/X76 | Leroy, Adam | NGC_1672_a_03_7M | Pass | Public | 5.4.0-70 | 9 | yes |
| ngc1672 | 7m | 2018.1.01171.S | uid://A001/X133d/X40ac | Leroy, Adam | NGC_1672_a_03_7M | Pass | Public | 5.4.0-70 | 4 | yes |
| ngc1792 | TP | 2018.1.01171.S | uid://A001/X133d/X40b4 | Leroy, Adam | NGC_1792_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc1792 | 7m | 2018.1.01171.S | uid://A001/X133d/X40b2 | Leroy, Adam | NGC_1792_a_03_7M | Pass | Public | 5.4.0-68 | 5 | yes |
| ngc2566 | TP | 2018.1.01171.S | uid://A001/X133d/X40ba | Leroy, Adam | NGC_2566_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc2566 | 7m | 2018.1.01171.S | uid://A001/X133d/X40b8 | Leroy, Adam | NGC_2566_a_03_7M | Pass | Public | 5.4.0-70 | 3 | yes |
| ngc2903 | TP | 2017.1.00230.S | uid://A001/X12ce/X7e | Leroy, Adam | NGC_2903_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc2903 | TP | 2021.1.00740.S | uid://A001/X1590/X1cee | Barnes, Ashley | NGC2903_a_03_TP | Pass | Public | 6.2.1.7 | 1 | yes |
| ngc2903 | 7m | 2017.1.00230.S | uid://A001/X12ce/X7c | Leroy, Adam | NGC_2903_a_03_7M | Pass | Public | 5.4.0-70 | 9 | yes |
| ngc2903 | 7m | 2021.1.00740.S | uid://A001/X1590/X1cec | Barnes, Ashley | NGC2903_a_03_7M | Pass | Public | 6.2.1.7 | 27 | yes |
| ngc2997 | TP | 2019.2.00134.S | uid://A001/X14c3/X1049 | Usero, Antonio | NGC_2997_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc2997 | 7m | 2019.2.00134.S | uid://A001/X14c3/X1047 | Usero, Antonio | NGC_2997_a_03_7M | Pass | Public | 5.6.1-8 | 8 | yes |
| ngc3059 | TP | 2018.1.01171.S | uid://A001/X133d/X40c0 | Leroy, Adam | NGC_3059_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc3059 | 7m | 2018.1.01171.S | uid://A001/X133d/X40be | Leroy, Adam | NGC_3059_a_03_7M | Pass | Public | 5.4.0-70 | 3 | yes |
| ngc3521 | TP | 2019.2.00134.S | uid://A001/X14c3/X104f | Usero, Antonio | NGC_3521_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc3521 | 7m | 2019.2.00134.S | uid://A001/X14c3/X104d | Usero, Antonio | NGC_3521_a_03_7M | Pass | Public | 5.6.1-8 | 4 | yes |
| ngc3621 | TP | 2019.2.00134.S | uid://A001/X14c3/X1055 | Usero, Antonio | NGC_3621_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc3621 | 7m | 2019.2.00134.S | uid://A001/X14c3/X1053 | Usero, Antonio | NGC_3621_a_03_7M | Pass | Public | 5.6.1-8 | 6 | yes |
| ngc4303 | TP | 2017.1.00230.S | uid://A001/X12ce/X84 | Leroy, Adam | NGC_4303_a_03_TP | SemiPass | Public | 5.4.0-68 | 1 | no (commented out) |
| ngc4303 | TP | 2019.2.00134.S | uid://A001/X14c3/X105b | Usero, Antonio | NGC_4303_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc4303 | 7m | 2019.2.00134.S | uid://A001/X14c3/X1059 | Usero, Antonio | NGC_4303_a_03_7M | Pass | Public | 5.6.1-8 | 2 | yes |
| ngc4321 | TP | 2017.1.00815.S | uid://A001/X128e/X388 | Gallagher, Molly | NGC_4321_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc4321 | 7m | 2017.1.00815.S | uid://A001/X128e/X384 | Gallagher, Molly | NGC_4321_a_03_7M | Pass | Public | 5.4.0-70 | 54 | yes |
| ngc4535 | TP | 2019.2.00134.S | uid://A001/X14c3/X1073 | Usero, Antonio | NGC_4535_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc4535 | 7m | 2019.2.00134.S | uid://A001/X14c3/X1071 | Usero, Antonio | NGC_4535_a_03_7M | Pass | Public | 5.6.1-8 | 2 | yes |
| ngc4536 | TP | 2019.2.00134.S | uid://A001/X14c3/X107f | Usero, Antonio | NGC_4536_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc4536 | 7m | 2019.2.00134.S | uid://A001/X14c3/X107d | Usero, Antonio | NGC_4536_a_03_7M | Pass | Public | 5.6.1-8 | 2 | yes |
| ngc4569 | TP | 2019.2.00134.S | uid://A001/X14c3/X1061 | Usero, Antonio | NGC_4569_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc4569 | 7m | 2019.2.00134.S | uid://A001/X14c3/X105f | Usero, Antonio | NGC_4569_a_03_7M | Pass | Public | 6.1.1.15 | 2 | yes |
| ngc4826 | TP | 2019.2.00134.S | uid://A001/X14c3/X1067 | Usero, Antonio | NGC_4826_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc4826 | 7m | 2019.2.00134.S | uid://A001/X14c3/X1065 | Usero, Antonio | NGC_4826_a_03_7M | Pass | Public | 5.6.1-8 | 2 | yes |
| ngc5128 | TP | 2019.2.00134.S | uid://A001/X14c3/X1085 | Usero, Antonio | NGC_5128_a_03_TP | Pass | Public | 5.6.1-8 | 1 | no (commented out) |
| ngc5128 | 7m | 2019.2.00134.S | uid://A001/X14c3/X1083 | Usero, Antonio | NGC_5128_a_03_7M | Not passed (archive flag) | Public | 6.2.1.7 | 5 | no (commented out) |
| ngc5248 | TP | 2019.2.00134.S | uid://A001/X14c3/X106d | Usero, Antonio | NGC_5248_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc5248 | 7m | 2019.2.00134.S | uid://A001/X14c3/X106b | Usero, Antonio | NGC_5248_a_03_7M | Pass | Public | 6.1.1.15 | 5 | yes |
| ngc5643 | TP | 2018.1.01171.S | uid://A001/X133d/X40c6 | Leroy, Adam | NGC_5643_a_03_TP | Pass | Public | 5.4.0-70 | 1 | yes |
| ngc5643 | 7m | 2018.1.01171.S | uid://A001/X133d/X40c4 | Leroy, Adam | NGC_5643_a_03_7M | Pass | Public | 5.4.0-70 | 3 | yes |
| ngc6300 | TP | 2018.1.01171.S | uid://A001/X133d/X40cc | Leroy, Adam | NGC_6300_a_03_TP | Pass | Public | 5.4.0-70 | 1 | yes |
| ngc6300 | 7m | 2018.1.01171.S | uid://A001/X133d/X40ca | Leroy, Adam | NGC_6300_a_03_7M | Pass | Public | 5.4.0-70 | 3 | yes |
| ngc7496 | TP | 2018.1.01171.S | uid://A001/X133d/X40d2 | Leroy, Adam | NGC_7496_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc7496 | 7m | 2018.1.01171.S | uid://A001/X133d/X40d0 | Leroy, Adam | NGC_7496_a_03_7M | Pass | Public | 5.4.0-68 | 5 | yes |


## bars_densegas

| Target | Array | Project ID | Member OUS UID | PI | SB name | QA2 status | Data rights | CASA version | Rows in ms key | In default run |
|---|---|---|---|---|---|---|---|---|---|---|
| ngc1097 | TP | 2018.1.01171.S | uid://A001/X133d/X4096 | Leroy, Adam | NGC_1097_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc1097 | 7m | 2018.1.01171.S | uid://A001/X133d/X4094 | Leroy, Adam | NGC_1097_a_03_7M | Pass | Public | 5.4.0-70 | 12 | yes |
| ngc1097 | 12m | 2012.1.00001.S | uid://A002/X5a9a13/X7b7 | Sheth, Kartik | NGC1097_110_12m_C32-5 | Pass | Public |  | 3 | no (commented out) |
| ngc1097 | 12m | 2012.1.00001.S | uid://A002/X5ce05d/X1d6 | Sheth, Kartik | NGC1097_89_12m_C32-5 | Pass | Public |  | 2 | no (commented out) |
| ngc1365 | TP | 2019.2.00134.S | uid://A001/X14c3/X1043 | Usero, Antonio | NGC1365_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc1365 | TP | 2025.1.01648.S | uid://A001/X3833/X212 | Neumann, Lukas | NGC_1365_a_03_TP | Pass | Proprietary |  | 1 | yes |
| ngc1365 | 7m | 2019.2.00134.S | uid://A001/X14c3/X1041 | Usero, Antonio | NGC1365_a_03_7M | Pass | Public | 5.6.1-8 | 5 | yes |
| ngc1365 | 7m | 2025.1.01648.S | uid://A001/X3833/X210 | Neumann, Lukas | NGC_1365_a_03_7M | Pass | Proprietary |  | 4 | yes |
| ngc1365 | 12m_c2 | 2025.1.01648.S | uid://A001/X3833/X20e | Neumann, Lukas | NGC_1365_a_03_TM2 | Pass | Proprietary |  | 2 | yes |
| ngc1672 | TP | 2017.1.00230.S | uid://A001/X12ce/X78 | Leroy, Adam | NGC_1672_a_03_TP | SemiPass | Public | 5.4.0-68 | 1 | no (commented out) |
| ngc1672 | TP | 2018.1.01171.S | uid://A001/X133d/X40ae | Leroy, Adam | NGC_1672_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc1672 | TP | 2025.1.01648.S | uid://A001/X3833/X21c | Neumann, Lukas | NGC_1672_a_03_TP | Pass | Proprietary |  | 1 | yes |
| ngc1672 | 7m | 2017.1.00230.S | uid://A001/X12ce/X76 | Leroy, Adam | NGC_1672_a_03_7M | Pass | Public | 5.4.0-70 | 9 | yes |
| ngc1672 | 7m | 2018.1.01171.S | uid://A001/X133d/X40ac | Leroy, Adam | NGC_1672_a_03_7M | Pass | Public | 5.4.0-70 | 4 | yes |
| ngc1672 | 7m | 2025.1.01648.S | uid://A001/X3833/X21a | Neumann, Lukas | NGC_1672_a_03_7M | Pass | Proprietary |  | 6 | yes |
| ngc1672 | 12m_c2 | 2025.1.01648.S | uid://A001/X3833/X218 | Neumann, Lukas | NGC_1672_a_03_TM2 | Pass | Proprietary |  | 2 | yes |
| ngc4303 | TP | 2017.1.00230.S | uid://A001/X12ce/X84 | Leroy, Adam | NGC_4303_a_03_TP | SemiPass | Public | 5.4.0-68 | 1 | no (commented out) |
| ngc4303 | TP | 2019.2.00134.S | uid://A001/X14c3/X105b | Usero, Antonio | NGC_4303_a_03_TP | Pass | Public | 5.6.1-8 | 1 | yes |
| ngc4303 | TP | 2025.1.01648.S | uid://A001/X3833/X226 | Neumann, Lukas | NGC_4303_a_03_TP | Not passed (archive flag) | Proprietary |  | 1 | no (commented out) |
| ngc4303 | TP | 2025.1.01648.S | uid://A001/X3873/X664 | Neumann, Lukas | NGC_4303_b_03_TP | Pass | Proprietary |  | 1 | yes |
| ngc4303 | 7m | 2019.2.00134.S | uid://A001/X14c3/X1059 | Usero, Antonio | NGC_4303_a_03_7M | Pass | Public | 5.6.1-8 | 2 | yes |
| ngc4303 | 7m | 2025.1.01648.S | uid://A001/X3833/X224 | Neumann, Lukas | NGC_4303_a_03_7M | Not passed (archive flag) | Proprietary |  | 1 | no (commented out) |
| ngc4303 | 7m | 2025.1.01648.S | uid://A001/X3873/X662 | Neumann, Lukas | NGC_4303_b_03_7M | Pass | Proprietary |  | 3 | yes |
| ngc4303 | 12m_c5 | 2025.1.01648.S | uid://A001/X3873/X65e | Neumann, Lukas | NGC_4303_b_03_TM1 | Pass | Proprietary |  | 2 | yes |
| ngc4321 | TP | 2017.1.00815.S | uid://A001/X128e/X388 | Gallagher, Molly | NGC_4321_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc4321 | TP | 2025.1.01648.S | uid://A001/X3833/X230 | Neumann, Lukas | NGC_4321_a_03_TP | Pass | Proprietary |  | 1 | yes |
| ngc4321 | 7m | 2017.1.00815.S | uid://A001/X128e/X384 | Gallagher, Molly | NGC_4321_a_03_7M | Pass | Public | 5.4.0-70 | 54 | yes |
| ngc4321 | 7m | 2025.1.01648.S | uid://A001/X3833/X22e | Neumann, Lukas | NGC_4321_a_03_7M | Pass | Proprietary |  | 5 | yes |
| ngc4321 | 12m_c2 | 2013.1.00634.S | uid://A001/X144/X9a | Leroy, Adam | NGC_4321_a_03_TE | Pass | Public |  | 1 | no (commented out) |
| ngc4321 | 12m_c2 | 2013.1.00634.S | uid://A001/X144/Xaa | Leroy, Adam | NGC_4321_b_03_TE | Pass | Public |  | 1 | no (commented out) |
| ngc4321 | 12m_c2 | 2017.1.00815.S | uid://A001/X128e/X382 | Gallagher, Molly | NGC_4321_a_03_TM1 | Pass | Public | 5.4.0-70 | 9 | yes |
| ngc4321 | 12m_c2 | 2025.1.01648.S | uid://A001/X3833/X22c | Neumann, Lukas | NGC_4321_a_03_TM2 | Pass | Proprietary |  | 2 | yes |


## ngc2903_densegas

| Target | Array | Project ID | Member OUS UID | PI | SB name | QA2 status | Data rights | CASA version | Rows in ms key | In default run |
|---|---|---|---|---|---|---|---|---|---|---|
| ngc2903 | TP | 2017.1.00230.S | uid://A001/X12ce/X7e | Leroy, Adam | NGC_2903_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc2903 | TP | 2021.1.00740.S | uid://A001/X1590/X1cee | Barnes, Ashley | NGC2903_a_03_TP | Pass | Public | 6.2.1.7 | 1 | yes |
| ngc2903 | 7m | 2017.1.00230.S | uid://A001/X12ce/X7c | Leroy, Adam | NGC_2903_a_03_7M | Pass | Public | 5.4.0-70 | 9 | yes |
| ngc2903 | 7m | 2021.1.00740.S | uid://A001/X1590/X1cec | Barnes, Ashley | NGC2903_a_03_7M | Pass | Public | 6.2.1.7 | 27 | yes |
| ngc2903 | 12m_c4 | 2018.1.01695.S | uid://A001/X133d/X4016 | Bigiel, Frank | NGC2903_a_03_TM1 | Pass | Public | 5.4.0-70 | 3 | yes |
| ngc2903 | 12m_c2 | 2018.1.01695.S | uid://A001/X133d/X4018 | Bigiel, Frank | NGC2903_a_03_TM2 | Pass | Public | 5.4.0-70 | 2 | yes |
| ngc2903 | 12m_c4 | 2021.1.00740.S | uid://A001/X1590/X1ce8 | Barnes, Ashley | NGC2903_a_03_TM1 | Pass | Public | 6.2.1.7 | 10 | yes |
| ngc2903 | 12m_c2 | 2021.1.00740.S | uid://A001/X1590/X1cea | Barnes, Ashley | NGC2903_a_03_TM2 | Pass | Public | 6.5.4.9 | 5 | yes |


## ngc4254_densegas

| Target | Array | Project ID | Member OUS UID | PI | SB name | QA2 status | Data rights | CASA version | Rows in ms key | In default run |
|---|---|---|---|---|---|---|---|---|---|---|
| ngc4254 | TP | 2024.1.01512.S | uid://A001/X37c7/Xb9 | Neumann, Lukas | M99_a_03_TP | Pass | Public | 6.6.1.17 | 1 | yes |
| ngc4254 | 7m | 2024.1.01512.S | uid://A001/X37c7/Xb7 | Neumann, Lukas | M99_a_03_7M | Pass | Proprietary | 6.7.4.8  | 35 | yes |
| ngc4254 | 12m_c1 | 2013.1.00634.S | uid://A001/X144/X96 | Leroy, Adam | NGC_4254_a_03_TE | Pass | Public |  | 1 | no (commented out) |
| ngc4254 | 12m_c1 | 2013.1.00634.S | uid://A001/X144/Xa6 | Leroy, Adam | NGC_4254_b_03_TE | Pass | Public |  | 1 | no (commented out) |
| ngc4254 | 12m_c4 | 2024.1.01512.S | uid://A001/X37c7/Xb3 | Neumann, Lukas | M99_a_03_TM1 | Pass | Public | 6.6.1.17 | 12 | yes |


## ngc4321_densegas

| Target | Array | Project ID | Member OUS UID | PI | SB name | QA2 status | Data rights | CASA version | Rows in ms key | In default run |
|---|---|---|---|---|---|---|---|---|---|---|
| ngc4321 | TP | 2017.1.00815.S | uid://A001/X128e/X388 | Gallagher, Molly | NGC_4321_a_03_TP | Pass | Public | 5.4.0-68 | 1 | yes |
| ngc4321 | 7m | 2017.1.00815.S | uid://A001/X128e/X384 | Gallagher, Molly | NGC_4321_a_03_7M | Pass | Public | 5.4.0-70 | 54 | yes |
| ngc4321 | 12m | 2017.1.00815.S | uid://A001/X128e/X382 | Gallagher, Molly | NGC_4321_a_03_TM1 | Pass | Public | 5.4.0-70 | 9 | yes |
