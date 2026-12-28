# NGC 4254 (M99) imaging run (12m + 7m + TP; HCN, HCO+, CS)

PHANGS imaging pipeline (github.com/akleroy/phangs_imaging_scripts) set up for NGC 4254,
project **2024.1.01512.S** (SB names `M99_a_03_*`). The spectral setup is the same as for
ALMOND: Band 3, 4 spectral windows with 976.56 kHz channels (~3.3 km/s), HCN + HCO+ at
~86.9-88.8 GHz and CS(2-1) at ~96.9-98.8 GHz (sky frequencies at 2407 km/s).


## Progress

Reduction status is tracked in the `ngc4254_densegas` tab of `../../bookkeeping/densegas_imaging_progress.xlsx`
(open it in Google Sheets or Excel): one row per galaxy and array
configuration (TP, 7m, 12m, 12m+7m, then the +TP feathers), with one column per stage
(Download = raw + auxiliary data for singledish and single-array rows; Calibration = scriptForPI
for single arrays; Imaging per line, which is the TP pipeline for singledish rows and the
feathering for the +TP rows). Post-processing is not tracked yet. Values: `todo`, `running`, `done`,
`failed` (dropdown); grey = stage does not apply to that row. Rows only exist where the target has
data for every array in the configuration.

## Data (archive status 2026-11-27, 7m updated 2026-12-01, see `../../bookkeeping/densegas_imaging_bookkeeping.xlsx`)

Main project 2024.1.01512.S, PI Lukas Neumann ("A Deep, Full-Galaxy Dense Gas Map of M99").
The archive also lists 2026.1.00823.S (a resubmission of this project, discontinued in favour of
2024.1.01512.S): ignored.
Listed but commented out: 2013.1.00634.S, PI Adam Leroy ("Does the Dense Gas Fraction Control SF/H2?").

| Array | Member OUS | QA2 | Data rights | CASA / pipeline | Used |
|---|---|---|---|---|---|
| 12m TM1, C4 (`12m_c4`) | uid://A001/X37c7/Xb3 | Pass | Public | 6.6.1.17 / 2024.1.0.8 | yes, 12 EBs |
| 12m TM2, C1 (`12m_c1`) | uid://A001/X37c7/Xb5 | delivered (archive 2026-12-10), restored 2026-12-13 | Proprietary | pipeline (version not read yet) | yes, 6 EBs (QA0-pass; X1430c9d_X38f07 is not QA0-pass, commented out) |
| 7m | uid://A001/X37c7/Xb7 | Pass | Proprietary until 2026-12-02 | not read yet (pipeline manifest needs the archive login) | yes, 35 EBs (all QA0-pass EBs) |
| TP | uid://A001/X37c7/Xb9 | Pass | Public | 6.6.1.17 / 2024.1.0.8 | yes, re-reduced with the PHANGS TP pipeline |
| 12m TE `_a_` (2013.1.00634.S) | uid://A001/X144/X96 | Pass | Public | manual (version not read) | no (commented out: adds little to the imaging), 1 EB; HCN/HCO+/CS, single pointing (~2') |
| 12m TE `_b_` (2013.1.00634.S) | uid://A001/X144/Xa6 | Pass | Public | manual (version not read) | no (commented out: adds little to the imaging), 1 EB; CS only, single pointing (~2') |

All 2024.1.01512.S members share group uid://A001/X37c7/Xb2. The science-goal folders (`Xb1`,
and `X94`/`Xa4` for 2013.1.00634.S) in `keys/ms_file_key.txt` are inferred as group UID − 1,
as for ALMOND. The 12 listed 12m EBs and 35 listed
7m EBs match the archive's QA0-pass EB lists for members Xb3 and Xb7. The
Cycle 2 data (2013.1.00634.S) are assumed to restore as `*.ms.split.cal`.

## Default run

- Targets: `ngc4254` (position, velocity 2407 km/s and width 700 km/s, distance 13.1 Mpc,
  window 60 km/s, all from the PHANGS-ALMA keys).
- Line products (10 km/s channels): `hcn`, `hcop`, `cs`, plus `hnco` (HNCO 4-3), `sio` (SiO 2-1),
  `h13cn`, `h13cop`, `cch` (CCH 1-0), `so` (SO 2_3-1_2, 99.3 GHz) and `halpha` (H40α). Continuum
  fitting flags all known lines in the same spectral window. `so` needs
  the SO lines of phangsPipeline PR [PhangsTeam/phangs_imaging_scripts#442](https://github.com/PhangsTeam/phangs_imaging_scripts/pull/442) (see `../../README.md`).
- Continuum product `cont` (85.0-89.4 and 96.9-101.3 GHz, all lines flagged): staged, imaged and
  post-processed, but not used by the single-dish and derived steps.
- 12m configurations: TM1 and TM2 are delivered and reducible independently, so they have their
  own array tags named after the Observing Tool configuration: `12m_c4` (TM1, C-4; longest
  baselines 0.78 km in the archive) and `12m_c1` (TM2, C-1; observed with 0.31 km baselines,
  6 EBs in the key since 2026-12-10). The commented-out 2013.1.00634.S rows are also tagged
  `12m_c1` (compact, 0.35 km); give them their own tag if they are ever re-enabled. `12m` and
  `12m+7m` combine both, with `'requires':['12m_c4|12m_c1']`; they include C-1 (restored 2026-12-13).
- Interferometric config `12m+7m` (automatic clean scales, about 0, 1, 2, 4, 8 beams); feather config `12m+7m+tp`.
  Also defined for optional runs (`run_pipeline_ngc4254.py`): `12m` / `12m+tp` (the earlier run),
  `12m_c4` and `12m_c1` (one configuration each), and `7m` (clean scales 0, 15, 30 arcsec) / `7m+tp`.
- Imaging uses the PHANGS-ALMA CO(2-1) clean mask `ngc4254_7m+tp_co21_strictmask.fits`
  (`keys/cleanmask_key.txt`, must be in `cleanmasks/`), with no single-scale mask, as in the
  Dec 2025 run. `keys/cube_mosaic.clean` keeps the earlier cyclefactor 1. pblimit is 0.25 for cubes
  and continuum since 2026-12-09 (all dense-gas projects, as in the original ALMOND delivery;
  before: 0.2 cubes, 0.5 continuum).
- Derived products for `12m+7m` and `12m+7m+tp` (also `12m`, `12m+tp`, `12m_c4`, `12m_c1`) at 150 pc, 1 kpc and 2.1 kpc
  (ALMOND comparison scale); `7m` and `7m+tp` at 2.1 kpc and 23"; moments strictmom0, strictmom1,
  broadmom0, broadtpeak.

Clean scales (since 2026-12-11): 12m configs set them automatically (`clean_scales_auto`, factor 2.0, up to 0.5 x the largest recoverable scale): 0, the beam, then x2 per step, about 0, 1, 2, 4 beams for 12m alone and 0, 1, 2, 4, 8 beams combined with 7m (PHANGS-ALMA in beam units; before: 0, 2.5, 5, 10 arcsec); 7m 0, 15, 30 arcsec.

sdintimaging test (prepared 2026-12-28, not run yet): with `imaging_method = "sdintimaging"` the run script switches to
`keys/master_key_sdint.txt`, which writes to `products/sdint/` so that the tclean + feather cubes are kept. The extra
parameters it needs are in `keys/cube_sdint_extra.clean` (`sdgain` = TP weight, 1.0), added by
`keys/imaging_recipes_sdint.txt`. Staging is off: link the staged `ngc4254_12m+7m_hcn.ms` from `products/imaging/ngc4254/`
into `products/sdint/imaging/ngc4254/` first. For normal runs set `imaging_method = "tclean"` and `do_staging = True`.

Still to tune: derived resolutions.

## Layout on scicomp1

Mirror this folder to `/nfs/home/lneumann/reduction/alma_data_reduction/imaging/ngc4254_densegas/imaging_scripts/`:

```
imaging/ngc4254_densegas/
  imaging_scripts/
    keys/                   master_key.txt + all keys
    run_pipeline_ngc4254.py current pipeline (use this)
    run_casa_pipeline.py    legacy script of the Dec 2025 alcina run (old pipeline copy, CASA 6.7.2)
    check_inputs.py         pre-flight check, no CASA needed
  products/{imaging,postprocess,derived,release,singledish}/   created by the pipeline
calibration/                ms_root: 2024.1.01512.S/science_goal.*/group.*/member.*/
cleanmasks/                 ngc4254_7m+tp_co21_strictmask.fits
```

## Run

Same environment as ALMOND (Python 3.12, `pip install -e "phangs_imaging_scripts[casa]"`).
The 12m and 7m data must be restored with scriptForPI.py (12m calibrated with CASA 6.6.1.17; check
the 7m version in its `pipeline_manifest.xml` after download); the TP member
must be untarred in full, including the auxiliary tar (`raw/`, `calibration/`, `script/`, `qa/`).

```bash
python check_inputs.py            # missing MSs / TP dirs / clean mask; exit 1 if anything is missing
python run_pipeline_ngc4254.py
```

The configs, products and steps at the top of the run script apply by default (currently
staging, imaging and post-processing of `7m` and `12m_c4`, the only 12m data so far). `--configs`, `--feather-configs` and
`--products` override the lists, `--steps` picks steps and `--no-cont` leaves out the continuum,
so configs can run in separate processes at the same time. Each run copies all its output to
`logs/` with a name saying what it does:

```bash
python run_pipeline_ngc4254.py --configs 7m --no-cont      # -> logs/<time>_ngc4254_7m_stage-img-pp_nocont.log
python run_pipeline_ngc4254.py --configs 12m_c4            # -> logs/<time>_ngc4254_12m_c4_stage-img-pp.log
```

`12m_c4` has no feather config, so post-processing skips the feather with TP for it (the
`12m+tp` feather belongs to `12m`, which combines both configurations once C-1 is delivered).

The run script times every step (TP and derived products per target, staging per target and
config, imaging per target, config and product, ...) and appends one line per step to
`../../bookkeeping/timing/ngc4254_densegas.csv` (wall and CPU time, peak memory, result).
Commit the log and run `tools/timing_to_xlsx.py` to show the times in the `Timing` tab of the
progress workbook (see `../../tools/README.md`).

Product names differ from the ALMOND keys (`hcn`/`hcop`/`cs` here, `hcn10`/`hcop10`/`cs21` there),
following the earlier NGC 4254 run.
