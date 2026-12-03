# NGC 4321 (M100) imaging run (12m + 7m + TP; HCN, HCO+, CS)

PHANGS imaging pipeline (github.com/akleroy/phangs_imaging_scripts) set up like
`ngc4254_densegas/imaging_scripts`, for the dedicated NGC 4321 project **2017.1.00815.S**. Its 7m and TP
members are also the ALMOND NGC 4321 data, so the 12m data combine directly with them.
Same Band 3 setup as ALMOND and NGC 4254 (4 spectral windows, 976.56 kHz channels), with
HCN, HCO+ and CS(2-1) covered in all arrays.


## Progress

Reduction status is tracked in the `ngc4321_densegas` tab of `../../bookkeeping/densegas_imaging_progress.xlsx`
(open it in Google Sheets or Excel): one row per galaxy and array
configuration (TP, 7m, 12m, 12m+7m, then the +TP feathers), with one column per stage
(Download = raw + auxiliary data for singledish and single-array rows; Calibration = scriptForPI
for single arrays; Imaging per line, which is the TP pipeline for singledish rows and the
feathering for the +TP rows). Post-processing is not tracked yet. Values: `todo`, `running`, `done`,
`failed` (dropdown); grey = stage does not apply to that row. Rows only exist where the target has
data for every array in the configuration.

## Data (archive status 2026-11-27, see `../../bookkeeping/densegas_imaging_bookkeeping.xlsx`)

PIs: 2017.1.00815.S Molly Gallagher; 2013.1.00634.S Adam Leroy; 2025.1.01648.S Lukas Neumann.

| Project | Array | Member OUS | QA2 | CASA | EBs | Used |
|---|---|---|---|---|---|---|
| 2017.1.00815.S | 12m TM1 | uid://A001/X128e/X382 | Pass | 5.4.0-70 (PL calibration, manual imaging) | 9 | yes |
| 2017.1.00815.S | 7m | uid://A001/X128e/X384 | Pass | 5.4.0-70 | 54 | yes (as ALMOND) |
| 2017.1.00815.S | TP | uid://A001/X128e/X388 | Pass | 5.4.0-68 | – | yes (as ALMOND) |
| 2017.1.00815.S | TP | uid://A001/X128e/X386 | – | – | – | no science data in the archive |
| 2013.1.00634.S | 12m TE `_a_` | uid://A001/X144/X9a | Pass | manual (version not read) | 1 | yes; HCN/HCO+/CS, single pointing (~2') |
| 2013.1.00634.S | 12m TE `_b_` | uid://A001/X144/Xaa | Pass | manual (version not read) | 1 | yes; CS only, single pointing (~2') |
| 2025.1.01648.S | 12m TM2 / 7m / TP | X3833/X22c, X22e, X230 | Pass | – | – | not in these keys; own project, used in `bars_densegas/` |
| 2025.1.01648.S | 12m TM1 | X3833/X22a | Not passed | – | – | no |

- 12m EB list matches the archive QA0-pass list; file names (`*.ms.split.cal`) and the
  science-goal folder (`X128e_X380`) follow Ashley Barnes' NGC 4321 key, which ran on the
  restored data on alcina.
- 7m and TP entries are copied from the ALMOND `ms_file_key.txt`.
- 2013.1.00634.S (Cycle 2): science-goal folders inferred as group UID − 1 and `*.ms.split.cal`
  file names assumed; same rows as in `bars_densegas/`.

## Default run

- Target `ngc4321`: 12h22m54.8s +15d49m19s, 1571 km/s, width 700 km/s, 15.21 Mpc, window 50 km/s
  (PHANGS-ALMA keys).
- Line products (10 km/s channels): `hcn`, `hcop`, `cs`, plus `hnco` (HNCO 4-3), `sio` (SiO 2-1),
  `h13cn`, `h13cop`, `cch` (CCH 1-0), `so` (SO 2_3-1_2, 99.3 GHz) and `halpha` (H40α). Continuum
  fitting flags all known lines in the same spectral window. `so` needs
  `patches/utilsLines_add_so.patch` applied to phangsPipeline (SO is not in its line list).
- Continuum product `cont` (85.0-89.4 and 96.9-101.3 GHz, all lines flagged): staged, imaged and
  post-processed, but not used by the single-dish and derived steps.
  (Ashley's earlier NGC 4321 run used 5 km/s for HCN/HCO+.)
- `interf_configs = ["12m+7m"]`, `feather_configs = ["12m+7m+tp"]`. The keys also define `12m`,
  `12m+tp` (to compare with NGC 4254) and `7m`, `7m+tp` (reproduces ALMOND); switch them on in
  `run_pipeline_ngc4321.py`.
- Imaging with the PHANGS-ALMA CO(2-1) clean mask `ngc4321_7m+tp_co21_strictmask.fits` and no
  single-scale mask, as for NGC 4254.
- Derived products: 150 pc, 1 kpc, 2.1 kpc for 12m+7m(+tp); 2.1 kpc and 23" for 7m(+tp).

Still to tune: clean scales (12m+7m uses [0, 2.5, 5, 10] arcsec, as NGC 4254), derived resolutions.

## Layout on scicomp1 and run

Mirror this folder to `/nfs/home/lneumann/reduction/alma_data_reduction/imaging/ngc4321_densegas/imaging_scripts/`;
`ms_root` is the shared `calibration/` tree (same as ALMOND), the clean mask goes to `cleanmasks/`.
Same environment as ALMOND and NGC 4254.

```bash
python check_inputs.py            # missing MSs / TP dirs / clean mask; exit 1 if anything is missing
python run_pipeline_ngc4321.py
```

The run script times every step (TP and derived products per target, staging per target and
config, imaging per target, config and product, ...) and appends one line per step to
`../../bookkeeping/timing/ngc4321_densegas.csv` (wall and CPU time, peak memory, result).
Commit the log and run `tools/timing_to_xlsx.py` to show the times in the `Timing` tab of the
progress workbook (see `../../tools/README.md`).
