# Tools

## `download_alma_data.py`

Downloads the ALMA data of one or more projects into the `calibration/` tree (`ms_root`) that the
`ms_file_key.txt` paths point to. Run it in the pipeline's Python environment (astroquery is a
phangsPipeline dependency). The bookkeeping `.xlsx` is read with `openpyxl` if installed,
otherwise with the standard library.

What it downloads:

- Only members listed in `../bookkeeping/densegas_imaging_bookkeeping.xlsx` (`All data` tab).
- By default only members with QA2 `Pass` that appear as an active row in at least one
  `*/imaging_scripts/keys/ms_file_key.txt`. Data you commented out in the keys, SemiPass and
  not-passed data are skipped and listed with the reason. Use `--include-commented`,
  `--include-not-passed` or `--include-unused` to override.
- Per member: the QA0-pass raw data (`*.asdm.sdm.tar`) and the auxiliary tar (scripts,
  calibration tables, QA). FITS product tars only with `--products`.

The tars unpack into `<dest>/<project>/science_goal.*/group.*/member.*/`, i.e. the layout the keys
expect. Each tar is unpacked once (a `.extracted` marker is written next to it), so an interrupted
run can simply be restarted; downloads resume where they stopped.

```bash
# see what would be downloaded and how much
python download_alma_data.py 2013.1.00634.S --dest /nfs/home/lneumann/reduction/alma_data_reduction/calibration --dry-run

# download and unpack (public data)
python download_alma_data.py 2013.1.00634.S --dest /nfs/home/lneumann/reduction/alma_data_reduction/calibration

# proprietary data: the password is asked once per run (not stored, no keyring)
python download_alma_data.py 2025.1.01648.S --target NGC_4321 --array 12m 7m \
    --dest /nfs/home/lneumann/reduction/alma_data_reduction/calibration --username <ALMA user>
```

Other options: `--member uid://A001/...` for single members, `--mirror eso|nrao|nao`,
`--tar-dir` (default `<dest>/_tars`), `--delete-tars`, `--no-extract`.

After downloading, the script lists the next step per member: 12m and 7m data need
`scriptForPI.py` with the CASA version from the bookkeeping file (`restore_calibrated.py`
below does this for all members); TP data need no restore
(the PHANGS TP pipeline works from `raw/` and `calibration/`). Then run the project's
`check_inputs.py`.

Sizes are large: the 2024.1.01512.S 12m data alone are about 0.9 TB.

## `download_from_keys.py`

Downloads exactly the data a set of PHANGS keys uses, with no bookkeeping file needed. It reads
the master key in the given keys directory for the `ms_key` file(s) and `ms_root`. Then it takes
the project ID and member from the path of every active `ms_file_key` row, 12m, 7m and TP alike,
and downloads that member's raw tars and auxiliary tar into `--dest`. Without `--dest` it uses the
key's `ms_root`; if there are several, the first one that exists.

The script is standalone: it needs only astroquery, a dependency of phangsPipeline. It can
therefore also go into the `scripts/` folder of `phangs_imaging_scripts`. Its built-in examples
use the PHANGS-ALMA keys (Leroy et al. 2021) from there:

```bash
cd phangs_imaging_scripts/scripts
python download_from_keys.py --keys ../phangs-alma_keys --dest /path/to/uvdata --dry-run
python download_from_keys.py --keys ../phangs-alma_keys --dest /path/to/uvdata --project 2017.1.00886.L
```

For the projects in this repository, run it from the clone:

```bash
python tools/download_from_keys.py --keys bars_densegas/imaging_scripts/keys --dry-run
python tools/download_from_keys.py --keys bars_densegas/imaging_scripts/keys \
    --project 2025.1.01648.S --target ngc1365 ngc1672 ngc4321 --config 7m tp --username <your ALMA user>
python tools/download_from_keys.py --keys almond/imaging_scripts/keys --dest /path/to/calibration
```

- Selection:
  - `--project` takes one or more project IDs, e.g. `--project 2025.1.01648.S 2018.1.01171.S`. The
    key's tag without the suffix (`2017.1.00886`) also works. IDs that don't appear in the keys
    are reported.
  - `--target` uses the target names of the key; `ngc3627` also matches the mosaic parts
    `ngc3627_1`, `ngc3627_2`.
  - `--config` takes key configs, e.g. `7m tp 12m_c2`; `12m` matches every `12m_*`.
  - `--member` takes member OUS UIDs.
  - `--include-commented` also takes members that appear only in commented-out rows.
- Only the QA0-pass raw tars (`*.asdm.sdm.tar`) and the auxiliary tar are downloaded. scriptForPI
  and the TP pipeline need nothing else; `--products` adds the FITS product tars. SemiPass and
  external tars are never downloaded.
- Key paths with a folder in front of the project (e.g. `Cycle1_650/2012.1.00650.S/...` in the
  PHANGS-ALMA keys) are extracted under that folder.
- Reruns are safe. A tar is not downloaded again if it was extracted before (its `.extracted`
  marker exists in the tar folder) or if it is complete on disk. Partial tars are resumed, and an
  incomplete tar is not extracted.
- After extraction each member is checked for one `raw/*.asdm.sdm` per raw tar, plus `script/`
  and `calibration/`. Problems are listed at the end, and the script then exits with 1.
- Proprietary data need `--username`. The password is asked once at the start of the run and kept
  in memory for that run only. It is never stored, and the system keyring is not used, so there
  are no keyring warnings.
- Other options as in `download_alma_data.py`: `--mirror`, `--tar-dir` (default `<dest>/_tars`),
  `--delete-tars`, `--no-extract`.

## `restore_calibrated.py`

Restores the calibrated measurement sets of downloaded 12m / 7m data by running each member's
delivered `*scriptForPI.py` (in its `script/` folder) with the CASA version of that delivery.
Members are selected like in `download_alma_data.py` (bookkeeping file, QA2 Pass, active in a
key); TP members are skipped, members that are not downloaded yet are listed.

It needs no extra Python packages, so it runs with the system `python3` on scicomp (no venv
needed; it also works from a venv, because CASA is started without the venv's settings).

- **CASA version:** taken from the delivery's `*pipeline_manifest.xml`, otherwise from the
  bookkeeping `CASA version` column (QA2 report). For manually calibrated data it is read
  from the version check in the delivered scripts (`re.search('^4.2.2', casadef.casa_version)`
  or its message `PLEASE USE THE SAME VERSION OF CASA ...: 4.2.2`, as the PHANGS pipeline does).
  A warning is printed when manifest and bookkeeping disagree.
- **Finding CASA:** by default the script looks in `/nfs/home/lneumann/software/casa` (change
  with `--casa-root` or `$CASA_ROOT`) for a subfolder, one or two levels down, whose name
  contains the version and has `bin/casa`, for example `casa-pipeline-release-5.4.0-70.el7`.
  Pipeline builds are preferred for pipeline data.
  - `--casa-exe /path/bin/casa` uses that executable for all selected members, with a warning
    where it does not match the delivery's version.
  - `--casa 5.4.0-70=/path/bin/casa` sets the executable for one version only.
- **How it runs:** pipeline-calibrated data run as
  `casa --pipeline --nogui --nologger --log2term -c <scriptForPI>`, manually calibrated data
  without `--pipeline`. Change the options with `--casa-args`, and use `--xvfb` on a server
  without a display.
- **Environment:** CASA is started without the Python environment the script runs in. The
  script removes `VIRTUAL_ENV`, `PYTHONPATH`, the conda variables and `LD_LIBRARY_PATH`, and
  takes the venv/conda `bin/` folders out of `PATH`, because CASA 5's own Python 2.7 fails at
  start-up with them. The log header lists what was removed.
- **CASA 5 on RHEL 9 (scicomp1):** CASA 5 is built for RHEL 7 and needs `libnsl.so.1`, which
  RHEL 9 no longer installs by default (CASA then stops with `No module named _atmosphere`).
  Put the library in `/nfs/home/lneumann/software/casa/compat_libs/`; the script adds
  `<casa-root>/compat_libs` to CASA's library path automatically, or use `--lib-path DIR`.
  CASA 5's `bin/casa` deletes `LD_LIBRARY_PATH` and reads `CASALD_LIBRARY_PATH` instead, so the
  script sets both. When starting CASA 5 by hand, use
  `CASALD_LIBRARY_PATH=/nfs/home/lneumann/software/casa/compat_libs casa ...`.
  Check an install for missing libraries with
  `ldd <casa>/lib/python2.7/__casac__/_atmosphere.so | grep "not found"`.
- **Output:** each run writes `<member>/script/restore_scriptForPI.log`. The result is checked
  against the `calibrated/*.ms` paths the keys expect.
- **Reruns:** members whose MSs all exist are skipped, so the script can simply be rerun. If
  `calibrated/` exists but is incomplete, scriptForPI refuses to run. `--redo` renames that
  folder to `calibrated.old.<time>` and runs again; nothing is deleted.
- **Fallback CASA versions (`--fallback-casa`, off by default):** if a restore fails, it is
  retried with other CASA versions in turn. Without arguments these are 4.2.2, 4.3.1, 4.5.3
  and 4.7.2, as in the PHANGS pipeline. Early-cycle deliveries (e.g. 2012.1.00001.S,
  2013.1.00634.S) sometimes report the wrong version. Each failed attempt is kept as
  `calibrated.failed_<version>.<time>`, versions that are not installed are skipped, and the
  summary names the version that worked (worth noting in the bookkeeping file).
  Differences to the PHANGS pipeline: the fallback is opt-in, nothing is deleted, and a CASA
  version without an exact build match is never substituted silently.

```bash
# what would run, with which CASA
python restore_calibrated.py 2018.1.01171.S --dest /nfs/home/lneumann/reduction/alma_data_reduction/calibration \
    --dry-run

# all ALMOND interferometer data, two members at a time, in the background
nohup python restore_calibrated.py 2017.1.00230.S 2017.1.00815.S 2018.1.01171.S 2019.2.00134.S \
    --dest /nfs/home/lneumann/reduction/alma_data_reduction/calibration \
    --cores 2 > restore.log 2>&1 &
```

Other options: `--target`, `--array 7m`, `--member`, `--include-*` as in the download script.

Each restored member also gets a line in `bookkeeping/timing/restore_calibrated.csv` (wall time,
CASA version used, size of `raw/`, result; CPU time only with `--cores 1`, since parallel restores
share the count). `--no-timing` switches this off.

## Step timing: `timing.py` and `timing_to_xlsx.py`

The run scripts (`*/imaging_scripts/run_pipeline_*.py`) run each pipeline step one target at a
time (staging per target and config; imaging per target, config and product; postprocessing per
target and product; TP, derived products and release per target) and time each call with
`timing.py`. Results are the same as with one call over all targets, as long as the keys define
no linear mosaics; with mosaics, the steps run over all targets in one call (target `all`).

Each timed step appends one line to `bookkeeping/timing/<project>.csv` in the repository clone
the script runs from: step, target, config, product, start and end, wall time, CPU time (CPU / wall
= cores in use), peak memory during the step (Linux), host, available cores and the result
(`ok`, `failed` with the error, or `interrupted`). Failed steps are logged and the error is
raised as before. Set `PHANGS_TIMING_DIR` to write the logs somewhere else.

To show the times in the progress workbook, commit the logs on scicomp1, pull them on the machine
with the workbook (needs `openpyxl`, Excel closed) and run:

```bash
python tools/timing_to_xlsx.py
python tools/xlsx_to_markdown.py bookkeeping/densegas_imaging_*.xlsx
```

This rebuilds the `Timing` tab (other tabs are not touched): totals per project and step, and one
row per step, target, config and product with the times of the latest successful run, the result
of the latest run and the number of runs. Runs under a minute that ended `ok` had nothing to do
(e.g. TP cubes that already existed) and are ignored (`--min-wall` to change).

## Several targets in parallel: `run_parallel.py`

The PHANGS pipeline processes the targets of a run one after another in one process (it has no
option to spread targets over cores). For the projects with many targets, `almond` and
`bars_densegas`, `run_parallel.py` starts the project's run script in `--cores N` processes, each
with its own targets (round-robin over the `targets` list of the run script, or `--targets`). N is
capped at the number of targets:

```bash
python tools/run_parallel.py almond --cores 4 --dry-run    # show the split
python tools/run_parallel.py almond --cores 4
python tools/run_parallel.py bars_densegas --cores 2 --targets ngc1365 ngc1672 ngc4303
python tools/run_parallel.py almond --cores 3 -- --configs 7m --products hcn10 hcop10
```

- Steps and settings come from the top of the run script, as for a normal run. Options after
  `--` go to every process: `--targets`, `--configs`, `--feather-configs`, `--products`, and the
  continuum switches (`--no-cont` in bars / NGC 4254, `--with-cont` / `--cont-only` in ALMOND)
  (these options also work when running the script directly, e.g.
  `python run_pipeline_almond.py --targets ngc1097`).
- Each process runs in `<project>/imaging_scripts/`, writes its output to
  `logs/<time>_<tag>_p<i>.log` there and gets `OMP_NUM_THREADS` = available cores / N
  (`--threads` to change), so `--cores` sets how many targets run at once, not the total cores used.
  The tag says what the process runs: its targets, configs, steps (`sd`, `stage`, `img`, `pp`,
  `derived`, `release`), the lines if chosen with `--products` (`cont` with `--cont-only`), and `nocont` when the
  continuum is skipped; lists of more than three are counted. Example:
  `logs/20261209_143000_ngc1365_7m_img_nocont_p1.log`. Options not given after `--` are taken
  from the top of the run script.
- A run script started on its own (`python run_pipeline_<name>.py ...`, also under `nohup`) writes
  the same kind of log itself: `logs/<time>_<tag>.log` (no `_p<i>`), with all output including
  CASA's, while still printing to the terminal (`log_run` in `tools/timing.py`). Under
  `run_parallel.py` it leaves the logging to the launcher. This holds for all five run scripts.
- Processes start 20 s apart (`--stagger`), so the first one creates the shared output folders.
  Each target writes to its own folders and the timing log is shared safely. The launcher
  refuses to run if the keys define linear mosaics (their parts must run in one process).
- It waits for all processes and exits with 1 if any failed; Ctrl-C stops all of them.
- Choose `--cores` by memory and disk I/O, not only by cores: 12m+7m cubes and the TP pipeline need tens
  of GB per process, and staging copies whole measurement sets over NFS. Start with 2-4 and check
  `peak_mem_gb` in the timing log. Run the launcher itself in `screen`.

## `xlsx_to_markdown.py`

Writes a Markdown quick view of a workbook (one `.md` next to each `.xlsx`, one section per tab),
so GitHub can show the bookkeeping and progress tables directly:

```bash
python tools/xlsx_to_markdown.py bookkeeping/densegas_imaging_*.xlsx
```

Progress statuses are shown as ✅ done · 🔄 running · ❌ failed · ⬜ todo · – not applicable. Formula
results are taken from the file when Excel or Google Sheets saved them, otherwise computed by the
script. The `.md` files are generated: edit the spreadsheets, not the `.md` files.

A pre-commit hook (`.githooks/pre-commit`) does this automatically: when a commit includes a
workbook, it regenerates the `.md` files from the staged workbooks and adds them to the same
commit. Enable it once per clone and make sure a Python with `openpyxl` is on the PATH (or point
`XLSX_MD_PYTHON` at one):

```bash
git config core.hooksPath .githooks
pip install openpyxl
```

The GitHub Action `.github/workflows/xlsx_to_markdown.yml` only checks that the `.md` files
match the workbooks and fails (with the command to fix it) if not. It never pushes, so it does
not make your local `main` fall behind.
