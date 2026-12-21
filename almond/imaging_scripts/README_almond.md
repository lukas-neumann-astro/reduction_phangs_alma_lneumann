# ALMOND imaging run (7m + TP; HCN, HCO+, CS)

PHANGS imaging pipeline (github.com/akleroy/phangs_imaging_scripts) set up for the ALMOND
sample: ALMA ACA 7m + total power (TP) data, lines HCN(1-0), HCO+(1-0) and CS(2-1), for the
25 galaxies of Neumann et al. 2023, MNRAS 521, 3348 (Table 1).


## Progress

Reduction status is tracked in the `almond` tab of `../../bookkeeping/densegas_imaging_progress.xlsx`
(open it in Google Sheets or Excel): one row per galaxy and array
configuration (TP, 7m, 12m, 12m+7m, then the +TP feathers), with one column per stage
(Download = raw + auxiliary data for singledish and single-array rows; Calibration = scriptForPI
for single arrays; Imaging per line, which is the TP pipeline for singledish rows and the
feathering for the +TP rows). Post-processing is not tracked yet. Values: `todo`, `running`, `done`,
`failed` (dropdown); grey = stage does not apply to that row. Rows only exist where the target has
data for every array in the configuration.

## Sample and data

All projects share the same Band 3 setup: 4 spectral windows with 976.56 kHz channels
(~3.3 km/s). HCN + HCO+ sit at ~87-89 GHz (sky), isotopologues at ~85-87 GHz, CS at
~97-99 GHz, continuum at ~99-101 GHz. Only the 7m and TP data are used, even where 12m
data exist.

| Project | PI | Galaxies | Used |
|---|---|---|---|
| 2017.1.00230.S | Adam Leroy | NGC 0628, 1672, 2903, 4303 | 7m + TP (NGC 4303: TP only, SemiPass, off by default) |
| 2017.1.00815.S | Molly Gallagher | NGC 4321 | 7m + TP (12m TM1 exists, not used) |
| 2018.1.01171.S | Adam Leroy | NGC 1097, 1385, 1511, 1566, 1672, 1792, 2566, 3059, 5643, 6300, 7496 | 7m + TP |
| 2019.2.00134.S | Antonio Usero | NGC 1365, 1546, 2997, 3521, 3621, 4303, 4535, 4536, 4569, 4826, 5248 (+ NGC 5128, off) | 7m + TP |
| 2021.1.00740.S | Ashley Barnes | NGC 2903 | 7m + TP (12m TM1/TM2 exist, not used). Not an ALMOND project: dedicated high-resolution dense-gas programme for NGC 2903, whose 7m/TP are combined with the ALMOND 2017.1.00230.S data |

Per galaxy, as used in the default run (7m = number of QA0-pass execution blocks in `keys/ms_file_key.txt`):

| Galaxy | Project(s) | 7m EBs | TP data sets | Notes |
|---|---|---|---|---|
| NGC 0628 | 2017.1.00230.S | 10 | 1 | |
| NGC 1097 | 2018.1.01171.S | 12 | 1 | |
| NGC 1365 | 2019.2.00134.S | 5 | 1 | |
| NGC 1385 | 2018.1.01171.S | 3 | 1 | |
| NGC 1511 | 2018.1.01171.S | 2 | 1 | |
| NGC 1546 | 2019.2.00134.S | 2 | 1 | |
| NGC 1566 | 2018.1.01171.S | 5 | 1 | |
| NGC 1672 | 2017.1.00230.S + 2018.1.01171.S | 9 + 4 | 1 | 2017 TP is QA2 SemiPass, commented out |
| NGC 1792 | 2018.1.01171.S | 5 | 1 | |
| NGC 2566 | 2018.1.01171.S | 3 | 1 | |
| NGC 2903 | 2017.1.00230.S + 2021.1.00740.S | 9 + 27 | 2 | 2021 TP has HCN/HCO+ in spw19 (not spw17) |
| NGC 2997 | 2019.2.00134.S | 8 | 1 | |
| NGC 3059 | 2018.1.01171.S | 3 | 1 | |
| NGC 3521 | 2019.2.00134.S | 4 | 1 | |
| NGC 3621 | 2019.2.00134.S | 6 | 1 | |
| NGC 4303 | 2019.2.00134.S | 2 | 1 | 7m only in 2019.2; 2017 TP is QA2 SemiPass, commented out |
| NGC 4321 | 2017.1.00815.S | 54 | 1 | |
| NGC 4535 | 2019.2.00134.S | 2 | 1 | |
| NGC 4536 | 2019.2.00134.S | 2 | 1 | |
| NGC 4569 | 2019.2.00134.S | 2 | 1 | |
| NGC 4826 | 2019.2.00134.S | 2 | 1 | |
| NGC 5248 | 2019.2.00134.S | 5 | 1 | |
| NGC 5643 | 2018.1.01171.S | 3 | 1 | |
| NGC 6300 | 2018.1.01171.S | 3 | 1 | |
| NGC 7496 | 2018.1.01171.S | 5 | 1 | |

Totals for the default run: 25 galaxies, 197 7m measurement sets, 26 TP member directories.

### Excluded by default (entries kept, commented out)

- **NGC 5128** (2019.2.00134.S): not part of the published ALMOND sample, and its 7m member
  (uid://A001/X14c3/X1083) is QA2 *not passed* in the archive (QA2 PDF only). Its TP member
  (X1085) passed. To include it, uncomment the `ngc5128` lines in `target_definitions.txt`,
  `distance_key.txt`, `window_key.txt`, `ms_file_key.txt`, `singledish_key.txt` and the target
  list in `run_pipeline_almond.py`. Its TP spw-to-line mapping (spw17 = HCN+HCO+, spw21 = CS)
  is assumed, not checked.
- **QA2 SemiPass TP**: NGC 1672 (2017.1.00230.S, 14.1 of 20 EBs) and NGC 4303
  (2017.1.00230.S, 2 of 19 EBs). Uncomment their `tp` lines in `ms_file_key.txt` to include them.

Semipass execution blocks inside otherwise passed members are not listed at all (EB lists
are the QA0-pass "progenitor" ASDMs from the archive).

### Key choices

- One 7m mosaic per galaxy; centres, systemic velocities, velocity widths, distances and
  velocity windows are copied from the PHANGS-ALMA keys.
- Line products (10 km/s channels): `hcn10`, `hcop10`, `cs21`, plus `hnco43`, `sio21`, `h13cn10`,
  `h13cop10`, `cch10` (CCH 1-0), `so32` (SO 2_3-1_2, 99.3 GHz) and `h40alpha`. Continuum fitting flags
  all known lines in the same spectral window. `so32` needs the SO lines of phangsPipeline PR [PhangsTeam/phangs_imaging_scripts#442](https://github.com/PhangsTeam/phangs_imaging_scripts/pull/442).
  `run_pipeline_almond.py` lists all lines; the extra ones start commented out.
- Continuum product `cont` (85.0-89.4 and 96.9-101.3 GHz, all lines flagged). Off by default
  (`no_cont_imaging = True` in the run script); `--with-cont` adds it to a run, `--cont-only` runs
  it alone (e.g. `python run_pipeline_almond.py --targets ngc1672 --steps staging imaging postprocess --cont-only`).
  There is no TP continuum, so the 7m+tp feather skips it. Never used by the single-dish and derived steps.
- 7m multiscale clean scales [0, 15, 30] arcsec (~2.5x the PHANGS 1.3 mm 7m scales).
- Imaging uses the PHANGS-ALMA CO(2-1) clean masks `<galaxy>_7m+tp_co21_strictmask.fits`
  (`keys/cleanmask_key.txt`, all 25 galaxies, must be in `cleanmasks/`), with no single-scale
  mask, as in Ashley Barnes' ALMOND run and the other dense-gas projects (switched on 2026-12-08;
  before, the 7m imaging used no clean mask and the S/N-based single-scale mask).
- Derived products for `7m` and `7m+tp` at 2.1 kpc and 23"; moments strictmom0, strictmom1,
  broadmom0, broadtpeak. Shuffling and flat maps are off until CO(2-1) velocity fields are
  available.
- TP is re-reduced from the raw deliveries with the PHANGS TP pipeline (SingleDishHandler);
  the archive TP cubes are listed as comments in `singledish_key.txt`.
- The 7m data paths (science_goal/group/member) match Ashley Barnes' ALMOND key, which ran
  on the restored data on alcina.

Still to tune: channel width, clean scales and derived resolutions.

## Layout on scicomp1

Mirror this folder to `/nfs/home/lneumann/reduction/alma_data_reduction/imaging/almond/imaging_scripts/`:

```
imaging/almond/
  imaging_scripts/
    keys/                  master_key.txt + all keys
    run_pipeline_almond.py current pipeline
    check_inputs.py        pre-flight check, no CASA needed
  products/{imaging,postprocess,derived,release,singledish}/   created by the pipeline
calibration/               ms_root: <project>/science_goal.*/group.*/member.*/ (7m calibrated MSs + raw TP members)
cleanmasks/                cleanmask_root: <galaxy>_7m+tp_co21_strictmask.fits
```

## 1. Environment (current GitHub pipeline, Python 3.12, CASA >= 6.7.3 modular)

```bash
conda create -n phangs python=3.12 && conda activate phangs
git clone https://github.com/akleroy/phangs_imaging_scripts.git
pip install -e "phangs_imaging_scripts[casa]"   # pulls casatasks + the ALMA pipeline (needed for TP)
export ANALYSIS_SCRIPTS=/path/to/analysis_scripts   # folder with analysisUtils.py + almahelpers_localcopy.py
```

The ALMA `analysis_scripts` folder is not copied into these project folders. phangsPipeline
imports `almahelpers_localcopy` and `analysisUtils` at start-up, so every run script adds
`$ANALYSIS_SCRIPTS` to the Python path and stops with a clear message if the variable is not
set or the folder lacks `almahelpers_localcopy.py`. Put the `export` line in your shell profile
on scicomp1.

## 2. Data

- 7m: restored calibrated MSs in `calibration/`, with the same tree as Ashley's ALMOND run on alcina
  (copy over from alcina's `densegas_acatp/calibration/` if they are not on scicomp1 yet).
- TP: each `member.uid___*` directory listed with array tag `tp` in `ms_file_key.txt` must be
  untarred in full, including the auxiliary tar, so it contains `raw/`, `calibration/`, `script/` and `qa/`.

CASA versions used for calibration (needed when restoring with scriptForPI.py):

| Project | 7m | TP |
|---|---|---|
| 2017.1.00230.S | 5.4.0-70 | 5.1.1-5 (NGC 0628) or 5.4.0-68 |
| 2017.1.00815.S | 5.4.0-70 | 5.4.0-68 |
| 2018.1.01171.S | 5.4.0-68 / 5.4.0-70 (NGC 1566: unknown) | 5.4.0-68 / 5.4.0-70 |
| 2019.2.00134.S | mostly 5.6.1-8; NGC 4569 and NGC 5248: 6.1.1.15 | mostly 5.6.1-8 |
| 2021.1.00740.S | 6.2.1.7 | 6.2.1.7 |

## 3. Check, then run

```bash
python check_inputs.py            # lists missing 7m MSs / TP member dirs / subdirs; exit 1 if anything is missing
python run_pipeline_almond.py
```

The run script times every step (TP and derived products per target, staging per target and
config, imaging per target, config and product, ...) and appends one line per step to
`../../bookkeeping/timing/almond.csv` (wall and CPU time, peak memory, result).
Commit the log and run `tools/timing_to_xlsx.py` to show the times in the `Timing` tab of the
progress workbook (see `../../tools/README.md`).

To run several targets at once, use `python ../../tools/run_parallel.py almond --cores N`: it starts
N separate processes, each with its own targets, and splits the available cores between them via
`OMP_NUM_THREADS` (see `../../tools/README.md`). Start with `--cores 2`-`4`, since memory, not cores,
is usually the limit. The run script also takes `--targets`, `--configs` and `--products` to
override the lists at its top.

The TP step skips targets whose cubes already exist (`overwrite=False`). Switch individual steps
with the `do_*` flags at the top of `run_pipeline_almond.py`.
