# Tools

## `download_alma_data.py`

Downloads the ALMA data of one or more projects into the `calibration/` tree (`ms_root`) that the
`ms_file_key.txt` paths point to. Run it in the pipeline's Python environment (astroquery is a
phangsPipeline dependency; reading the bookkeeping `.xlsx` needs `openpyxl`, `pip install openpyxl`
if missing).

What it downloads:

- Only members listed in `../densegas_imaging_bookkeeping.xlsx` (`All data` tab).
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

# proprietary data: astroquery asks for the password (or reads it from the keyring)
python download_alma_data.py 2025.1.01648.S --target NGC_4321 --array 12m 7m \
    --dest /nfs/home/lneumann/reduction/alma_data_reduction/calibration --username <ALMA user>
```

Other options: `--member uid://A001/...` for single members, `--mirror eso|nrao|nao`,
`--tar-dir` (default `<dest>/_tars`), `--delete-tars`, `--no-extract`.

After downloading, the script lists the next step per member: 12m and 7m data need
`scriptForPI.py` with the CASA version from the bookkeeping file; TP data need no restore
(the PHANGS TP pipeline works from `raw/` and `calibration/`). Then run the project's
`check_inputs.py`.

Sizes are large: the 2024.1.01512.S 12m data alone are about 0.9 TB.

## `xlsx_to_markdown.py`

Writes a Markdown quick view of a workbook (one `.md` next to each `.xlsx`, one section per tab),
so GitHub can show the bookkeeping and progress tables directly:

```bash
python tools/xlsx_to_markdown.py densegas_imaging_progress.xlsx densegas_imaging_bookkeeping.xlsx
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
