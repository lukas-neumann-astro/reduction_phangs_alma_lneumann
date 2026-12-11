# NGC 2903 imaging run (12m + 7m + TP; HCN, HCO+, CS)

PHANGS imaging pipeline (github.com/akleroy/phangs_imaging_scripts) set up like
`ngc4254_densegas/imaging_scripts`, for the two dedicated programmes for high-resolution dense-gas
tracers in NGC 2903, **2021.1.00740.S** and the earlier **2018.1.01695.S** (identical tuning).
These are not part of ALMOND. They are combined with the ALMOND 7m/TP data of
**2017.1.00230.S**; the 2021.1.00740.S 7m/TP data are also used in the ALMOND keys. All use
the same Band 3 setup family as ALMOND and NGC 4254 (4 spectral windows, 976.56 kHz channels),
with HCN, HCO+ and CS(2-1) covered in all arrays.


## Progress

Reduction status is tracked in the `ngc2903_densegas` tab of `../../bookkeeping/densegas_imaging_progress.xlsx`
(open it in Google Sheets or Excel): one row per galaxy and array
configuration (TP, 7m, 12m, 12m+7m, then the +TP feathers), with one column per stage
(Download = raw + auxiliary data for singledish and single-array rows; Calibration = scriptForPI
for single arrays; Imaging per line, which is the TP pipeline for singledish rows and the
feathering for the +TP rows). Post-processing is not tracked yet. Values: `todo`, `running`, `done`,
`failed` (dropdown); grey = stage does not apply to that row. Rows only exist where the target has
data for every array in the configuration.

## Data (archive status 2026-11-27, see `../../bookkeeping/densegas_imaging_bookkeeping.xlsx`)

PIs: 2021.1.00740.S Ashley Barnes; 2018.1.01695.S Frank Bigiel (same programme title,
"Extragalactic Cloud Scale Observations of High Critical Density Tracers"); 2017.1.00230.S
(ALMOND) Adam Leroy.

| Project | Array | Member OUS | QA2 | CASA | EBs | Used |
|---|---|---|---|---|---|---|
| 2021.1.00740.S | 12m TM1, C4 (`12m_c4`) | uid://A001/X1590/X1ce8 | Pass | 6.2.1.7 | 10 | yes |
| 2021.1.00740.S | 12m TM2, C2 (`12m_c2`) | uid://A001/X1590/X1cea | Pass | 6.5.4.9 (selfcal recipe) | 5 | yes |
| 2021.1.00740.S | 7m | uid://A001/X1590/X1cec | Pass | 6.2.1.7 | 27 | yes (also in ALMOND keys) |
| 2021.1.00740.S | TP | uid://A001/X1590/X1cee | Pass | 6.2.1.7 | – | yes (also in ALMOND keys) |
| 2018.1.01695.S | 12m TM1, C4 (`12m_c4`) | uid://A001/X133d/X4016 | Pass | 5.4.0-70 | 3 | yes |
| 2018.1.01695.S | 12m TM2, C2 (`12m_c2`) | uid://A001/X133d/X4018 | Pass | 5.4.0-70 | 2 | yes |
| 2017.1.00230.S | 7m | uid://A001/X12ce/X7c | Pass | 5.4.0-70 | 9 | yes (as ALMOND) |
| 2017.1.00230.S | TP | uid://A001/X12ce/X7e | Pass | 5.4.0-68 | – | yes (as ALMOND) |

Totals: 20 12m (13 `12m_c4`, 7 `12m_c2`) and 36 7m measurement sets, 2 TP data sets.

The 12m data of both projects come in two configurations, TM1 and TM2, each with its own array
tag in `keys/ms_file_key.txt`: `12m_c4` (TM1, observed in C-4, longest baselines 0.78-0.98 km)
and `12m_c2` (TM2, C-2, 0.31-0.36 km), from the antenna pads in the archive; there is no
Observing Tool configuration on record for these projects. Configs `12m_c4` and `12m_c2` image
one configuration; `12m` and `12m+7m` combine both (`'requires':['12m_c4|12m_c2']`).

- All 12m EB lists match the archive QA0-pass lists. File names and science-goal folders follow
  Ashley Barnes' NGC 2903 key, which ran on the restored data on alcina (the 2021 TM2 data were
  restored as `*.ms.split.cal`).
- 2018.1.01695.S was used in Ashley's NGC 2903 run and has
  exactly the same spectral tuning as 2021.1.00740.S (same programme title,
  resubmitted: PI Bigiel in 2018, PI Barnes in 2021).
- The 2021 TM2 data were calibrated with the self-calibration recipe (`hifa_calimage_selfcal`);
  check whether the restored MSs carry the self-calibration before combining.
- TP: the 2017 data are shallower than the 2021 data; in 2021.1.00740.S HCN/HCO+ are in spw19
  (spw17 in the other projects). Both are processed together by the TP pipeline.

## Default run

- Target `ngc2903`: 09h32m10.1s +21d30m03s, 550 km/s, width 1000 km/s, 10.0 Mpc, window 50 km/s
  (PHANGS-ALMA keys).
- Line products (10 km/s channels): `hcn`, `hcop`, `cs`, plus `hnco` (HNCO 4-3), `sio` (SiO 2-1),
  `h13cn`, `h13cop`, `cch` (CCH 1-0), `so` (SO 2_3-1_2, 99.3 GHz) and `halpha` (H40α). Continuum
  fitting flags all known lines in the same spectral window. `so` needs
  the SO lines of phangsPipeline PR [PhangsTeam/phangs_imaging_scripts#442](https://github.com/PhangsTeam/phangs_imaging_scripts/pull/442) (see `../../README.md`).
- Continuum product `cont` (85.0-89.4 and 96.9-101.3 GHz, all lines flagged): staged, imaged and
  post-processed, but not used by the single-dish and derived steps.
- `interf_configs = ["12m+7m"]`, `feather_configs = ["12m+7m+tp"]`. The keys also define `12m`, `12m_c4`, `12m_c2`,
  `12m+tp` (to compare with NGC 4254) and `7m`, `7m+tp` (reproduces ALMOND); switch them on in
  `run_pipeline_ngc2903.py`.
- Imaging with the PHANGS-ALMA CO(2-1) clean mask `ngc2903_7m+tp_co21_strictmask.fits` and no
  single-scale mask, as for NGC 4254.
- Derived products: 150 pc, 1 kpc, 2.1 kpc for 12m+7m(+tp), 12m_c4 and 12m_c2; 2.1 kpc and 23" for 7m(+tp).

Clean scales (since 2026-12-11): 12m configs set them automatically (`clean_scales_auto`, factor 2.0, up to 0.5 x the largest recoverable scale): 0, the beam, then x2 per step, about 0, 1, 2, 4 beams for 12m alone and 0, 1, 2, 4, 8 beams combined with 7m (PHANGS-ALMA in beam units; before: 0, 2.5, 5, 10 arcsec); 7m 0, 15, 30 arcsec.

Still to tune: derived resolutions.

## Layout on scicomp1 and run

Mirror this folder to `/nfs/home/lneumann/reduction/alma_data_reduction/imaging/ngc2903_densegas/imaging_scripts/`;
`ms_root` is the shared `calibration/` tree (same as ALMOND), the clean mask goes to `cleanmasks/`.
Same environment as ALMOND and NGC 4254.

```bash
python check_inputs.py            # missing MSs / TP dirs / clean mask; exit 1 if anything is missing
python run_pipeline_ngc2903.py
```

The run script times every step (TP and derived products per target, staging per target and
config, imaging per target, config and product, ...) and appends one line per step to
`../../bookkeeping/timing/ngc2903_densegas.csv` (wall and CPU time, peak memory, result).
Commit the log and run `tools/timing_to_xlsx.py` to show the times in the `Timing` tab of the
progress workbook (see `../../tools/README.md`).
