"""Pre-flight check for a PHANGS pipeline run (no CASA needed).

Loads the master key with phangsPipeline.KeyHandler and reports, per target:
  - interferometric measurement sets (all array tags of all interf_configs in
    the config key) that are missing under ms_root
  - TP member directories that are missing, or lack the raw/, calibration/,
    script/, qa/ subdirectories the SingleDishHandler copies
  - clean masks listed in the cleanmask key that are missing (if one is used)
  - whether a TP output cube already exists for each line product

Usage (in the Python 3.12 env where phangsPipeline is installed):
    python check_inputs.py [path/to/master_key.txt]
Exit code is 1 if anything required for staging/imaging/TP is missing.
"""

import os
import sys

# phangsPipeline imports almahelpers_localcopy and analysisUtils at start-up, so the ALMA
# analysis_scripts folder must be on the Python path (as in the run script): set
#   export ANALYSIS_SCRIPTS=/path/to/analysis_scripts
au_path = os.environ.get("ANALYSIS_SCRIPTS", "")
if not os.path.isfile(os.path.join(au_path, "almahelpers_localcopy.py")):
    sys.exit(
        "analysis_scripts not found (ANALYSIS_SCRIPTS=%r). Set ANALYSIS_SCRIPTS to the folder "
        "that contains analysisUtils.py and almahelpers_localcopy.py." % au_path
    )
sys.path.append(au_path)

import phangsPipeline as ppl  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
master_key = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "keys", "master_key.txt")

ppl.setup_logger(level="ERROR", logfile=None)
kh = ppl.KeyHandler(master_key=master_key)

TP_SUBDIRS = ["raw", "calibration", "script", "qa"]
products = kh.get_line_products()
interf_configs = kh.get_interf_configs()
use_cleanmasks = kh._cleanmask_dict is not None and len(kh._cleanmask_dict) > 0
n_missing = 0
n_ms = {}
n_tp = 0

for target in kh.get_targets():
    problems = []

    seen = set()
    for config in interf_configs:
        for t, proj, arr, obs in kh.loop_over_input_ms(target=target, config=config):
            if (proj, arr, obs) in seen:
                continue
            seen.add((proj, arr, obs))
            n_ms[arr] = n_ms.get(arr, 0) + 1
            f = kh.get_file_for_input_ms(target=t, project=proj, array_tag=arr, obsnum=obs)
            if f is None or not os.path.isdir(f):
                problems.append(f"{arr} MS missing: {proj} obs {obs}")

    for t, proj, arr, obs in kh.loop_over_input_ms(target=target, config="tp"):
        n_tp += 1
        d = kh.get_file_for_input_ms(target=t, project=proj, array_tag=arr, obsnum=obs)
        if d is None or not os.path.isdir(d):
            problems.append(f"TP member dir missing: {proj} obs {obs}")
            continue
        lacking = [s for s in TP_SUBDIRS if not os.path.isdir(os.path.join(d, s))]
        if lacking:
            problems.append(f"TP {proj} obs {obs}: no {', '.join(lacking)}/ (untar the delivery incl. auxiliary tar)")

    if use_cleanmasks:
        for p in products:
            m = kh.get_cleanmask_filename(target=target, product=p)
            if m is None or not os.path.exists(m):
                problems.append(f"clean mask missing for {p}")

    sd_status = []
    for p in products:
        sd = kh.get_sd_filename(target=target, product=p, nocheck=True)
        sd_status.append(f"{p}:{'done' if sd and os.path.exists(sd) else '-'}")

    n_missing += len(problems)
    flag = "OK " if not problems else "!! "
    print(f"{flag}{target:9s} TP cubes [{' '.join(sd_status)}]")
    for pr in problems:
        print(f"      {pr}")

ms_summary = ", ".join(f"{v} {k} MSs" for k, v in sorted(n_ms.items())) or "0 MSs"
print(f"\n{len(kh.get_targets())} targets, {ms_summary}, {n_tp} TP member dirs, {n_missing} problems")
sys.exit(1 if n_missing else 0)
