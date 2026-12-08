# PHANGS-ALMA dense-gas imaging

Setups for the [PHANGS imaging pipeline](https://github.com/akleroy/phangs_imaging_scripts)
that image the ALMA Band 3 dense-gas lines in nearby galaxies: HCN(1-0), HCO+(1-0) and
CS(2-1), and also HNCO, SiO, H13CN, H13CO+, CCH, SO, H40α and the continuum where the keys
define them. Each project folder holds the pipeline keys, a run script and a pre-flight check.
The repository also holds tools to download and restore the ALMA data, and spreadsheets that
track the data and the reduction progress.

## Imaging projects

| Folder | Galaxies | Arrays | Main data |
|---|---|---|---|
| [`almond/`](almond/imaging_scripts/README_almond.md) | 25 ALMOND galaxies (Neumann et al. 2023) | 7m + TP | 2017.1.00230.S, 2017.1.00815.S, 2018.1.01171.S, 2019.2.00134.S, 2021.1.00740.S |
| [`bars_densegas/`](bars_densegas/imaging_scripts/README_dense_bars.md) | NGC 1097, 1365, 1672, 4303, 4321 | 12m + 7m + TP | 2025.1.01648.S plus the ALMOND data and archival 12m data of NGC 4321 |
| [`ngc2903_densegas/`](ngc2903_densegas/imaging_scripts/README_ngc2903.md) | NGC 2903 | 12m + 7m + TP | 2018.1.01695.S, 2021.1.00740.S, 2017.1.00230.S |
| [`ngc4254_densegas/`](ngc4254_densegas/imaging_scripts/README_ngc4254.md) | NGC 4254 (M99) | 12m + 7m + TP | 2024.1.01512.S |
| [`ngc4321_densegas/`](ngc4321_densegas/imaging_scripts/README_ngc4321.md) | NGC 4321 (M100) | 12m + 7m + TP | 2017.1.00815.S |

The project READMEs (linked above) list the data used, what is left out and why, and the
settings of the default run. Main configs:

- `12m+7m`, feathered with TP into `12m+7m+tp`.
- ALMOND uses `7m` and `7m+tp`.

Where the 12m data were taken in two array configurations, each configuration has its own array
tag, e.g. `12m_c5`/`12m_c2` or `12m_c4`/`12m_c1`. Each configuration can then be imaged on its
own; `12m` and `12m+7m` combine both.

## Layout

```
<project>/imaging_scripts/
  keys/                    PHANGS keys (master_key.txt, ms_file_key.txt, configs, targets, ...)
  run_pipeline_<name>.py   runs the pipeline; steps and configs are switched at the top
  check_inputs.py          pre-flight check of MSs, TP members and clean masks (no CASA needed)
  README_<name>.md         data, choices and run notes for this project
tools/                     download, restore and spreadsheet tools (see tools/README.md)
bookkeeping/               data bookkeeping and reduction progress (.xlsx + generated .md views),
                           timing/ step timing logs
```

The keys expect this layout on scicomp1. The imaging tree is a clone of this repository.

- **Imaging:** `/nfs/home/lneumann/reduction/alma_data_reduction/imaging/<project>/`
- **Calibrated data (`ms_root`):** `/nfs/home/lneumann/reduction/alma_data_reduction/calibration/<project ID>/science_goal.*/group.*/member.*/`
- **Clean masks (all projects, including ALMOND):** `/nfs/home/lneumann/reduction/alma_data_reduction/cleanmasks/`. These are the PHANGS-ALMA CO(2-1) masks, `<galaxy>_7m+tp_co21_strictmask.fits`.

## How to run

**1. Environment.** Python 3.12 with the current pipeline and modular CASA (≥ 6.7.3):

```bash
conda create -n phangs python=3.12 && conda activate phangs
git clone https://github.com/PhangsTeam/phangs_imaging_scripts.git
pip install -e "phangs_imaging_scripts[casa]"
export ANALYSIS_SCRIPTS=/path/to/analysis_scripts   # contains analysisUtils.py, almahelpers_localcopy.py
```

The `so` line products need the SO lines (`so3sigma21`, `so3sigma32`) in the pipeline's line
list, added in PR [PhangsTeam/phangs_imaging_scripts#442](https://github.com/PhangsTeam/phangs_imaging_scripts/pull/442). Until that PR is merged, install the pipeline from the PR
branch instead:

```bash
git -C phangs_imaging_scripts fetch https://github.com/lukas-neumann-astro/phangs_imaging_scripts.git add-so-line
git -C phangs_imaging_scripts switch -c add-so-line FETCH_HEAD
```

**2. Data.** Download the raw data with `tools/download_alma_data.py` (by project ID), or with
`tools/download_from_keys.py --keys <project>/imaging_scripts/keys` (everything a project's
keys use; by default into the key's `ms_root`). Then restore the 12m and 7m
measurement sets with `tools/restore_calibrated.py`, which runs each delivery's `scriptForPI.py`
with the right CASA version. TP members need no restore: the TP pipeline uses `raw/` and
`calibration/` directly. Run both tools from the imaging directory:

```bash
python tools/download_alma_data.py 2021.1.00740.S --dest /nfs/home/lneumann/reduction/alma_data_reduction/calibration --dry-run
python tools/restore_calibrated.py 2021.1.00740.S --dest /nfs/home/lneumann/reduction/alma_data_reduction/calibration --dry-run
```

Drop `--dry-run` to run them. Options and details are in [`tools/README.md`](tools/README.md).

**3. Check, then image.** Run these in the project's `imaging_scripts/` folder, for example:

```bash
cd ngc2903_densegas/imaging_scripts
python check_inputs.py              # exit 1 if any MS, TP member or clean mask is missing
python run_pipeline_ngc2903.py
```

Long runs are best started in `screen`. For almond and bars_densegas, `tools/run_parallel.py --cores N`
runs N targets at once, in separate processes. The run scripts and `restore_calibrated.py` log the time
of every step to `bookkeeping/timing/*.csv`; `tools/timing_to_xlsx.py` turns these logs into the
`Timing` tab of the progress workbook (see [`tools/README.md`](tools/README.md)).

## Bookkeeping

- [`bookkeeping/densegas_imaging_bookkeeping.xlsx`](bookkeeping/densegas_imaging_bookkeeping.md):
  every archive member per project, galaxy and array. Columns include QA2 status, CASA version,
  pipeline version and 12m configuration. The download and restore tools read it, and use
  only the members that are active in a project's `ms_file_key.txt`.
- [`bookkeeping/densegas_imaging_progress.xlsx`](bookkeeping/densegas_imaging_progress.md):
  reduction status per project, galaxy and config. Columns include the project IDs and the
  status of Download, Calibration and Imaging per line.

Edit the `.xlsx` files only. The `.md` views are generated by `tools/xlsx_to_markdown.py`.
To regenerate them on every commit, enable the pre-commit hook once per clone:

```bash
git config core.hooksPath .githooks
```

A GitHub Action checks that the views are up to date.
