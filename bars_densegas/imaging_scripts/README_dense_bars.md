# DENSE_BARS imaging run (12m + 7m + TP; HCN, HCO+, CS)

PHANGS imaging pipeline (github.com/akleroy/phangs_imaging_scripts) set up like
`ngc4321_densegas/imaging_scripts`, for project **2025.1.01648.S** (our own project, so its
proprietary data are accessible): HCN(1-0), HCO+(1-0) and CS(2-1) in NGC 1097, NGC 1365,
NGC 1672, NGC 4303 and NGC 4321. NGC 1097 has not been observed in 2025.1.01648.S yet
(2026-11-27); until then it uses ALMOND data only. To improve sensitivity, the ALMOND 7m/TP data
and the 2017.1.00815.S 12m data (NGC 4321) are added as well.

2025.1.01648.S has the same Band 3 setup as ALMOND and NGC 4254 (4 spectral windows, 976.56 kHz
channels). Some added data sets cover only HCN/HCO+ or only CS. Staging runs with
`require_full_line_coverage=True`, so each data set is only used for the lines it covers.


## Progress

Reduction status is tracked in the `bars_densegas` tab of `../../bookkeeping/densegas_imaging_progress.xlsx`
(open it in Google Sheets or Excel): one row per galaxy and array
configuration (TP, 7m, 12m, 12m+7m, then the +TP feathers), with one column per stage
(Download = raw + auxiliary data for singledish and single-array rows; Calibration = scriptForPI
for single arrays; Imaging per line, which is the TP pipeline for singledish rows and the
feathering for the +TP rows). Post-processing is not tracked yet. Values: `todo`, `running`, `done`,
`failed` (dropdown); grey = stage does not apply to that row. Rows only exist where the target has
data for every array in the configuration.

## Data used by default

PIs: 2025.1.01648.S Lukas Neumann; 2017.1.00230.S, 2018.1.01171.S Adam Leroy;
2019.2.00134.S Antonio Usero; 2017.1.00815.S Molly Gallagher. Off by default: 2012.1.00001.S
Kartik Sheth, 2013.1.00634.S Adam Leroy. Full list with titles in `keys/ms_file_key.txt`.

EB counts are QA0-pass execution blocks ("progenitor" ASDMs in the archive).

| Galaxy | Project | 12m | 7m | TP | Lines | Note |
|---|---|---|---|---|---|---|
| NGC 1097 | 2025.1.01648.S | – | – | – | – | not observed yet |
| | 2018.1.01171.S | – | 12 | 1 | all | ALMOND |
| NGC 1365 | 2025.1.01648.S | C2 (TM2): 2 | 4 | 1 | all | own project |
| | 2019.2.00134.S | – | 5 | 1 | all | ALMOND |
| NGC 1672 | 2025.1.01648.S | C2 (TM2): 2 | 6 | 1 | all | own project |
| | 2017.1.00230.S | – | 9 | (off) | all | ALMOND; TP SemiPass |
| | 2018.1.01171.S | – | 4 | 1 | all | ALMOND |
| NGC 4303 | 2025.1.01648.S `_b_` | C5 (TM1): 2 | 3 | 1 | all | own project |
| | 2019.2.00134.S | – | 2 | 1 | all | ALMOND |
| NGC 4321 | 2025.1.01648.S | C2 (TM2): 2 | 5 | 1 | all | own project |
| | 2017.1.00815.S | C2 (TM1): 9 | 54 | 1 | all | as `ngc4321_densegas/` |

Totals: 17 12m (2 C5, 15 C2) and 104 7m measurement sets, 9 TP data sets.

### 12m configurations

The 12m data of 2025.1.01648.S come in two configurations per galaxy (TM1 and TM2 in the
Observing Tool), delivered and reducible independently. They have their own array tags in
`keys/ms_file_key.txt`, named after the Observing Tool configuration:

| Array tag | Data | Longest baselines (archive) |
|---|---|---|
| `12m_c5` | 2025.1.01648.S TM1 (C-5) | 1.1-1.4 km |
| `12m_c2` | 2025.1.01648.S TM2 (C-2); 2017.1.00815.S TM1 of NGC 4321 | 0.31-0.48 km; 0.36 km |

The older NGC 4321 12m data have no Observing Tool configuration on record; they were observed
in compact configurations (from the archive pad lists) and are grouped with C2. This also holds
for the commented-out 2013.1.00634.S TE data (longest baseline 0.35 km).

Configs in `keys/configs.txt`: `12m_c5` and `12m_c2` image one configuration; `12m` and
`12m+7m` combine both, with `'requires':['12m_c5|12m_c2']` so a galaxy with only one
configuration delivered so far (currently all of them) is still imaged.

## Kept but commented out in `keys/ms_file_key.txt`

- **QA2 not passed / SemiPass:** 2025.1.01648.S NGC 4303 `_a_` 7m (X3833/X224, 1 EB) and TP
  (X3833/X226); ALMOND 2017.1.00230.S TP of NGC 1672 and NGC 4303 (SemiPass).
- **NGC 1097, 2012.1.00001.S** (Cycle 1, public, QA2 Pass): 12m `NGC1097_89` (2 EBs, HCN/HCO+ at
  0.8 km/s, 1.3") and `NGC1097_110` (3 EBs, CS at 0.8 km/s, 0.9"). Off for now because their
  small mosaics (~3' field) may not match the field of view of the other data.
- **NGC 4321, 2013.1.00634.S** (Cycle 2, public, QA2 Pass): 12m TE `_a_` (X144/X9a, 1 EB,
  HCN/HCO+/CS at 3.8 km/s) and `_b_` (X144/Xaa, 1 EB, CS only), tagged `12m_c2`. Skipped for
  now (2026-12-08): downloaded but not restored. To use them, uncomment both rows and restore
  with the CASA of the delivery (manual calibration, `tools/run_scriptForPI.py`).

Not listed: 2025.1.01648.S NGC 1672 TM1 (X3833/X216) and NGC 4321 TM1 (X3833/X22a), which are
QA2 not passed with no data delivered; add them as `12m_c5`. Not in the archive yet: NGC 1365
TM1 (`12m_c5`) and NGC 4303 TM2 (`12m_c2`).

## Checks still needed after restoring the data

- The science-goal folder names of the new entries are inferred as group UID − 1, as for ALMOND
  (verified there; the PHANGS-ALMA keys follow the same rule for Cycle 1 data).
- The Cycle 1-2 data (2012.1.00001.S, 2013.1.00634.S) are assumed to restore as `*.ms.split.cal`,
  as in the PHANGS-ALMA keys for those cycles.
- `check_inputs.py` reports any path that does not match the restored tree.

## Default run

- Targets: centres, velocities, widths, distances and windows from the PHANGS-ALMA keys.
- Line products (10 km/s channels): `hcn`, `hcop`, `cs`, plus `hnco` (HNCO 4-3), `sio` (SiO 2-1),
  `h13cn`, `h13cop`, `cch` (CCH 1-0), `so` (SO 2_3-1_2, 99.3 GHz) and `halpha` (H40α). Continuum
  fitting flags all known lines in the same spectral window. `so` needs
  the SO lines of phangsPipeline PR [PhangsTeam/phangs_imaging_scripts#442](https://github.com/PhangsTeam/phangs_imaging_scripts/pull/442) (see `../../README.md`).
- Continuum product `cont` (85.0-89.4 and 96.9-101.3 GHz, all lines flagged): staged, imaged and
  post-processed, but not used by the single-dish and derived steps.
- `interf_configs = ["12m+7m"]`, `feather_configs = ["12m+7m+tp"]`; `12m`, `12m_c5`, `12m_c2`,
  `12m+tp`, `7m` and `7m+tp` are also defined.
- Imaging with the PHANGS-ALMA CO(2-1) clean masks `<galaxy>_7m+tp_co21_strictmask.fits` (all five
  must be in `cleanmasks/`) and no single-scale mask, as for NGC 4254 and NGC 4321.
- Derived products: 150 pc, 1 kpc, 2.1 kpc for 12m+7m(+tp), 12m_c5 and 12m_c2; 2.1 kpc and 23" for 7m(+tp).

Clean scales (since 2026-12-11): 12m configs set them automatically (`clean_scales_auto`, factor 2.0, up to 0.5 x the largest recoverable scale): 0, the beam, then x2 per step, about 0, 1, 2, 4 beams for 12m alone and 0, 1, 2, 4, 8 beams combined with 7m (PHANGS-ALMA in beam units; before: 0, 2.5, 5, 10 arcsec); 7m 0, 15, 30 arcsec.

Still to tune: derived resolutions. Until
2025.1.01648.S observes NGC 1097, its `12m+7m` products contain 7m data only.

## Layout on scicomp1 and run

Mirror this folder to `/nfs/home/lneumann/reduction/alma_data_reduction/imaging/bars_densegas/imaging_scripts/`;
`ms_root` is the shared `calibration/` tree. Same environment as ALMOND (`ANALYSIS_SCRIPTS`
must point to the analysis_scripts folder).

```bash
python check_inputs.py              # missing MSs / TP dirs / clean masks; exit 1 if anything is missing
python run_pipeline_dense_bars.py
```

The run script times every step (TP and derived products per target, staging per target and
config, imaging per target, config and product, ...) and appends one line per step to
`../../bookkeeping/timing/bars_densegas.csv` (wall and CPU time, peak memory, result).
Commit the log and run `tools/timing_to_xlsx.py` to show the times in the `Timing` tab of the
progress workbook (see `../../tools/README.md`).

To run several targets at once, use `python ../../tools/run_parallel.py bars_densegas --cores N`: it starts
N separate processes, each with its own targets, and splits the available cores between them via
`OMP_NUM_THREADS` (see `../../tools/README.md`). Start with `--cores 2`-`4`, since memory, not cores,
is usually the limit. The run script also takes `--targets`, `--configs` and `--products` to
override the lists at its top, and `--steps` (any of `singledish staging imaging postprocess
derived release`) to override the `do_*` flags. This lets steps run side by side without editing
the script, e.g. the 7m imaging while the TP pipeline runs:

```bash
python ../../tools/run_parallel.py bars_densegas --cores 3 -- --steps staging imaging --configs 7m
```

Post-processing of `7m` feathers with TP (`7m+tp`), so run it only once the TP cubes exist.
