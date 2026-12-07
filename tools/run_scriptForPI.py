#!/usr/bin/env python
"""Restore the calibrated measurement sets of downloaded ALMA data with the delivered scriptForPI.

For every selected 12m / 7m member under <dest>/<project>/science_goal.*/group.*/member.*/
this runs, in the member's script/ folder,

    <casa of the delivery> [--pipeline] --nogui --nologger --log2term -c member.uid___..._scriptForPI.py

which writes the member's calibrated/ folder from raw/. TP data are skipped (the PHANGS TP
pipeline works from raw/ and calibration/ directly).

Members are selected like in download_alma_data.py: listed in the bookkeeping file, QA2 Pass,
and an active row in at least one */imaging_scripts/keys/ms_file_key.txt (override with the
--include-* options). Members that are not downloaded yet are listed and skipped.

CASA version per member, first match wins:
  1. <casaversion name=...> in the delivery's *pipeline_manifest.xml
  2. 'CASA version' column of the bookkeeping file (from the QA2 report)
  3. manual calibration: the version check in the delivered script/*.py, calibration scripts
     first: re.search('^4.2.2', casadef.casa_version), or its message
     'PLEASE USE THE SAME VERSION OF CASA ...: 4.2.2' (as read by the PHANGS pipeline)
The matching CASA is looked up in /nfs/home/lneumann/software/casa (change with --casa-root or
$CASA_ROOT): any subfolder (one or two levels down) whose name holds that version (e.g.
casa-pipeline-release-5.4.0-70.el7, casa-6.6.1-17-pipeline-2024.1.0.8) and has bin/casa.
Use --casa VERSION=/path/to/bin/casa to set one version explicitly, or --casa-exe
/path/to/bin/casa to use one executable for all selected members (a warning is printed where
it does not match the delivery's version). Pipeline-calibrated data (manifest or *piperestorescript.py present)
are restored with --pipeline, manually calibrated data without it.

A member counts as restored when all calibrated/*.ms paths that the ms_file_keys expect for it
exist; such members are skipped. scriptForPI refuses to run when calibrated/ already exists,
so a half-finished restore is reported; --redo renames that calibrated/ folder to
calibrated.old.<time> and runs again (nothing is deleted).

--fallback-casa [VERSION ...] retries a failed restore with other CASA versions in turn (default
list 4.2.2 4.3.1 4.5.3 4.7.2, as in the PHANGS pipeline: early-cycle deliveries sometimes report
the wrong version). Each failed calibrated/ is renamed to calibrated.failed_<version>.<time>.
Versions that are not installed are skipped. Off by default.

The output of each run goes to <member>/script/restore_scriptForPI.log. Each restored member
also gets a line in bookkeeping/timing/restore_calibrated.csv (wall time, CASA version, size of
raw/; CPU time only with --cores 1), for the Timing tab of the progress workbook
(tools/timing_to_xlsx.py). --no-timing switches this off.

Examples:
  # what would run, with which CASA
  python restore_calibrated.py 2018.1.01171.S --dest /path/to/calibration --dry-run
  # restore all ALMOND 7m data, two members at a time
  python restore_calibrated.py 2017.1.00230.S 2017.1.00815.S 2018.1.01171.S 2019.2.00134.S \\
      --array 7m --dest /path/to/calibration --cores 2
  # one member with a CASA of your choice
  python restore_calibrated.py 2018.1.01171.S --target NGC_1097 --dest /path/to/calibration \\
      --casa-exe /nfs/home/lneumann/software/casa/casa-pipeline-release-5.4.0-70.el7/bin/casa
"""

import argparse
import datetime
import glob
import os
import re
import shlex
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from download_alma_data import (DEFAULT_BOOKKEEPING, DEFAULT_KEYS, MEMBER_RE, dir_from_uid,  # noqa: E402
                                select_members, uid_from_dir)
from timing import StepTimer  # noqa: E402

LOG_NAME = "restore_scriptForPI.log"
DEFAULT_CASA_ROOT = "/nfs/home/lneumann/software/casa"   # CASA installations on scicomp
FALLBACK_CASA = ["4.2.2", "4.3.1", "4.5.3", "4.7.2"]   # as in phangsPipeline/handlerAlmaDownload.py
VERSION_RE = re.compile(r"(\d+)\.(\d+)\.(\d+)(?:[-.](\d+))?")


def version_tuple(text):
    """'5.4.0-70', '6.6.1.17', 'casa-6.6.1-17-pipeline-2024.1.0.8' -> (5, 4, 0, 70) etc."""
    m = VERSION_RE.search(text or "")
    return tuple(int(g) for g in m.groups() if g is not None) if m else None


def expected_paths(pattern):
    """member uid -> set of ms paths (relative to ms_root) in active ms_file_key rows."""
    paths = {}
    for fn in sorted(glob.glob(pattern)):
        for line in open(fn):
            fields = line.split()
            if len(fields) < 6 or fields[0].startswith("#") or not re.match(r"^(ngc|ic)\d", fields[0]):
                continue
            m = MEMBER_RE.search(fields[5])
            if m and "/calibrated/" in fields[5]:
                paths.setdefault(uid_from_dir(m.group(1)), set()).add(fields[5])
    return paths


def find_casas(roots, explicit):
    """List of (version tuple, path to bin/casa, folder name)."""
    found = []
    for spec in explicit or []:
        ver, _, exe = spec.partition("=")
        if not exe or not version_tuple(ver):
            sys.exit("--casa expects VERSION=/path/to/bin/casa, got %r" % spec)
        found.append((version_tuple(ver), exe, "--casa " + ver))
    for root in roots:
        for d in sorted(glob.glob(os.path.join(root, "*")) + glob.glob(os.path.join(root, "*", "*"))):
            exe = os.path.join(d, "bin", "casa")
            vt = version_tuple(os.path.basename(d))
            if vt and os.access(exe, os.X_OK):
                found.append((vt, exe, os.path.basename(d)))
    return found


def pick_casa(casas, version, pipeline):
    """CASA for the version; a version without build number (manual, e.g. 4.2.2) matches any build."""
    vt = version_tuple(version)
    hits = [c for c in casas if vt and c[0][:len(vt)] == vt]
    if not hits:
        return None
    explicit = [c for c in hits if c[2].startswith("--casa")]
    if explicit:
        return explicit[0]
    # pipeline data: prefer a pipeline build; manual data: prefer a plain release
    hits.sort(key=lambda c: (("pipeline" in c[2].lower()) != pipeline, c[2]))
    return hits[0]


def manifest_version(member_dir):
    for fn in glob.glob(os.path.join(member_dir, "*", "*pipeline_manifest.xml")):
        m = re.search(r'<casaversion\s+name="([^"]+)"', open(fn, errors="replace").read())
        if m:
            return m.group(1), os.path.relpath(fn, member_dir)
    return None, None


SCRIPT_VERSION_RES = [
    # the version check: if re.search('^4.2.2', casadef.casa_version) is None: ...
    re.compile(r"""re\.search\(\s*['"]\^?([\d.]+)['"]\s*,\s*casadef\.casa_version"""),
    # its error message: ... PLEASE USE THE SAME VERSION OF CASA THAT YOU USED ...: 4.2.2
    # (the pattern used by the PHANGS pipeline, phangsPipeline/handlerAlmaDownload.py)
    re.compile(r"PLEASE USE THE SAME VERSION OF CASA[^\n:]*:[ \t]*([0-9][0-9.]*[0-9])"),
]


def script_version(script_dir):
    """Version required by manually calibrated deliveries (checked inside their scripts).

    Calibration scripts (*.scriptForCalibration.py) are read first, then the other scripts.
    """
    files = sorted(glob.glob(os.path.join(script_dir, "*.py")),
                   key=lambda f: ("scriptforcalibration" not in f.lower(), f))
    for fn in files:
        text = open(fn, errors="replace").read()
        for rx in SCRIPT_VERSION_RES:
            m = rx.search(text)
            if m:
                return m.group(1).rstrip("."), os.path.basename(fn)
    return None, None


def plan_member(r, args, casas, expected):
    """Return a dict describing what to do for one bookkeeping row."""
    uid = r["Member OUS UID"]
    item = {"row": r, "uid": uid, "action": "skip", "why": "", "cmd": None}
    dirs = glob.glob(os.path.join(args.dest, r["Project ID"], "science_goal.*", "group.*",
                                  "member." + dir_from_uid(uid)))
    if not dirs:
        item["why"] = "not downloaded (no member folder)"
        return item
    mdir = item["member_dir"] = dirs[0]
    script_dir = os.path.join(mdir, "script")
    cal_dir = os.path.join(mdir, "calibrated")
    want = sorted(expected.get(uid, ()))
    item["expected"] = want
    have = [p for p in want if os.path.isdir(os.path.join(args.dest, p))]
    if want and len(have) == len(want):
        item["why"] = "already restored (%d MS)" % len(want)
        return item
    if os.path.exists(cal_dir) and not args.redo:
        item["action"] = "problem"
        item["why"] = "calibrated/ exists but only %d of %d expected MS: check %s, or rerun with --redo" % (
            len(have), len(want), os.path.join(script_dir, LOG_NAME))
        return item
    if not os.path.isdir(os.path.join(mdir, "raw")) or not glob.glob(os.path.join(mdir, "raw", "*")):
        item["action"] = "problem"
        item["why"] = "raw/ missing or empty"
        return item
    scripts = [s for s in glob.glob(os.path.join(script_dir, "*")) if s.lower().endswith("scriptforpi.py")]
    if len(scripts) != 1:
        item["action"] = "problem"
        item["why"] = "%d *scriptForPI.py in script/" % len(scripts)
        return item

    pipeline = bool(glob.glob(os.path.join(mdir, "*", "*pipeline_manifest.xml"))
                    or glob.glob(os.path.join(script_dir, "*piperestorescript.py"))
                    or re.search(r"pipeline|\bPL\b|hifa", r.get("Reduction mode", ""), re.I))
    version, source = manifest_version(mdir)
    book = r.get("CASA version", "")
    if version and book and version_tuple(book) != version_tuple(version):
        item["warn"] = "bookkeeping says CASA %s, %s says %s (using the latter)" % (book, source, version)
    if not version and book:
        version, source = book, "bookkeeping"
    if not version:
        version, source = script_version(script_dir)
    if not version:
        item["action"] = "problem"
        item["why"] = "CASA version unknown (no manifest, bookkeeping or script check): use --casa"
        return item
    if args.casa_exe:
        casa = (version_tuple(args.casa_exe), args.casa_exe, "--casa-exe")
        if casa[0] and casa[0][:len(version_tuple(version))] != version_tuple(version):
            item["warn"] = (item.get("warn", "") + "; " if item.get("warn") else "") + \
                "delivery needs CASA %s, but --casa-exe is %s" % (version, args.casa_exe)
    else:
        casa = pick_casa(casas, version, pipeline)
    if not casa:
        item["action"] = "problem"
        item["why"] = "no CASA %s found in %s (give it with --casa-exe /path/bin/casa or --casa %s=/path/bin/casa)" % (
            version, ", ".join(args.casa_root) or "--casa-root", version)
        return item
    script = os.path.basename(scripts[0])
    item.update(action="run", cmd=casa_cmd(args, casa[1], pipeline, script), casa_exe=casa[1],
                casa_name=casa[2], version=version, pipeline=pipeline, script=script,
                script_dir=script_dir, cal_dir=cal_dir,
                why="CASA %s (%s) -> %s%s" % (version, source, casa[2], ", pipeline" if pipeline else ", manual"))
    return item


def casa_cmd(args, exe, pipeline, script):
    return (["xvfb-run", "-a"] if args.xvfb else []) + [exe] + (["--pipeline"] if pipeline else []) \
        + shlex.split(args.casa_args) + ["-c", script]


def fallback_attempts(item, args, casas):
    """[(version, casa)] to try after the delivery's own version failed (--fallback-casa)."""
    out = []
    tried = version_tuple(item["version"])
    for v in args.fallback_casa or []:
        vt = version_tuple(v)
        if vt and tried and tried[:len(vt)] == vt:
            continue   # that is the version that just failed
        out.append((v, pick_casa(casas, v, item["pipeline"])))
    return out


PY_ENV_VARS = ("VIRTUAL_ENV", "PYTHONPATH", "PYTHONHOME", "PYTHONSTARTUP", "PYTHONUSERBASE", "PYTHONNOUSERSITE",
               "CONDA_PREFIX", "CONDA_DEFAULT_ENV", "CONDA_PYTHON_EXE", "CONDA_SHLVL", "CONDA_EXE", "PIPELINE_HOME",
               "CASAPATH", "LD_LIBRARY_PATH", "MPLBACKEND", "MPLCONFIGDIR")


def casa_env(casa_exe, casa_roots, lib_path=()):
    """Environment for CASA without the Python environment this script runs in.

    CASA brings its own Python (2.7 for CASA 5); a virtualenv / conda env / pyenv or PYTHONPATH
    inherited from the calling shell can make it fail at start-up. Their bin/ folders, and those of
    other CASA installations, are removed from PATH. Python output is unbuffered, so that messages
    reach the log even when CASA ends abruptly.
    """
    env = dict(os.environ)
    prefixes = [os.path.realpath(env[v]) for v in ("VIRTUAL_ENV", "CONDA_PREFIX", "PYENV_ROOT") if env.get(v)]
    if sys.prefix != sys.base_prefix:      # also when the venv's python is called without activating it
        prefixes.append(os.path.realpath(sys.prefix))
    prefixes += [os.path.realpath(r) for r in casa_roots]     # other CASA versions
    own = os.path.realpath(os.path.dirname(os.path.dirname(casa_exe)))
    removed = [v for v in PY_ENV_VARS + ("PYENV_VERSION",) if v in env]
    for v in removed:
        del env[v]
    keep, dropped = [], []
    for d in env.get("PATH", "").split(os.pathsep):
        if not d:
            continue
        rd = os.path.realpath(d)
        foreign = any(rd.startswith(pre + os.sep) for pre in prefixes) and not rd.startswith(own + os.sep)
        if foreign or "/.pyenv/" in rd + "/":
            dropped.append(d)
        else:
            keep.append(d)
    env["PATH"] = os.pathsep.join(keep)
    env["PYTHONUNBUFFERED"] = "1"
    if lib_path:   # system libraries CASA 5 (built for RHEL 7) misses on newer systems, e.g. libnsl.so.1
        env["LD_LIBRARY_PATH"] = os.pathsep.join(lib_path)
        # CASA 5's bin/casa deletes LD_LIBRARY_PATH and sets it from CASALD_LIBRARY_PATH instead
        env["CASALD_LIBRARY_PATH"] = os.pathsep.join(list(lib_path) + [d for d in env.get(
            "CASALD_LIBRARY_PATH", "").split(os.pathsep) if d and d not in lib_path])
    return env, removed + (["PATH: " + ", ".join(dropped)] if dropped else [])


def casa_log_tail(script_dir, since, n=40):
    """Newest casa-*.log written in script_dir since the run started, and its last n lines."""
    logs = [f for f in glob.glob(os.path.join(script_dir, "casa-*.log")) if os.path.getmtime(f) >= since]
    if not logs:
        return None, []
    newest = max(logs, key=os.path.getmtime)
    with open(newest, errors="replace") as fh:
        return newest, fh.readlines()[-n:]


def stamp():
    return datetime.datetime.now().strftime("%Y%m%d_%H%M%S")


def run_casa(item, args, exe, cmd, fh, title):
    """One scriptForPI run, written to the open log fh. Returns 'ok' or 'FAILED (...)'."""
    start = datetime.datetime.now()
    env, removed = casa_env(exe, args.casa_root, args.lib_path)
    if args.lib_path:
        removed.append("LD_LIBRARY_PATH and CASALD_LIBRARY_PATH set to " + env["CASALD_LIBRARY_PATH"])
    fh.write("# ===== %s\n# %s\n# cwd: %s\n# %s\n# environment: removed %s\n# PATH=%s\n\n" % (
        title, start.isoformat(timespec="seconds"), item["script_dir"], " ".join(shlex.quote(c) for c in cmd),
        "; ".join(removed) or "nothing", env["PATH"]))
    fh.flush()
    code = subprocess.call(cmd, cwd=item["script_dir"], stdout=fh, stderr=subprocess.STDOUT,
                           stdin=subprocess.DEVNULL, env=env)
    fh.write("\n# CASA exit code: %d\n" % code)
    missing = [p for p in item["expected"] if not os.path.isdir(os.path.join(args.dest, p))]
    if code != 0:
        result = "FAILED (exit code %d)" % code
    elif missing:
        result = "FAILED (%d of %d expected MS missing, e.g. %s)" % (len(missing), len(item["expected"]),
                                                                     os.path.basename(missing[0]))
    elif not item["expected"] and not glob.glob(os.path.join(item["cal_dir"], "*.ms*")):
        result = "FAILED (no MS in calibrated/)"
    else:
        result = "ok"
    if result != "ok":
        casa_log, tail = casa_log_tail(item["script_dir"], start.timestamp() - 1)
        if casa_log:
            fh.write("# last %d lines of %s:\n%s" % (len(tail), os.path.basename(casa_log), "".join(tail)))
        else:
            fh.write("# CASA wrote no casa-*.log in %s\n" % item["script_dir"])
    fh.write("# result: %s\n\n" % result)
    fh.flush()
    return result


def dir_size_gb(path):
    total = 0
    for root, _, files in os.walk(path):
        for f in files:
            try:
                total += os.lstat(os.path.join(root, f)).st_size
            except OSError:
                pass
    return total / 1e9


def child_cpu_seconds():
    t = os.times()
    return t.children_user + t.children_system


def run_member(item, args):
    r = item["row"]
    label = "%s %s %s %s" % (r["Project ID"], r["Target"], r["Array"], item["uid"])
    if os.path.exists(item["cal_dir"]):   # only with --redo
        old = item["cal_dir"] + ".old." + stamp()
        os.rename(item["cal_dir"], old)
        print("  %s: moved calibrated/ to %s" % (label, os.path.basename(old)), flush=True)
    log = os.path.join(item["script_dir"], LOG_NAME)
    print("  start %s" % label, flush=True)
    start, cpu0 = datetime.datetime.now(), child_cpu_seconds()
    with open(log, "w") as fh:
        result = run_casa(item, args, item["casa_exe"], item["cmd"], fh,
                          "CASA %s (%s)" % (item["version"], item["casa_name"]))
        used = item["version"]
        # --fallback-casa: early-cycle deliveries sometimes report the wrong CASA version
        for v, casa in fallback_attempts(item, args, args.casas) if result != "ok" else []:
            if not casa:
                fh.write("# ===== fallback CASA %s: not installed, skipped\n\n" % v)
                continue
            if os.path.exists(item["cal_dir"]):   # keep the failed attempt, out of scriptForPI's way
                os.rename(item["cal_dir"], "%s.failed_%s.%s" % (item["cal_dir"], used, stamp()))
            print("  %s: CASA %s %s, trying fallback CASA %s" % (label, used, result.lower(), v), flush=True)
            used = v
            result = run_casa(item, args, casa[1], casa_cmd(args, casa[1], item["pipeline"], item["script"]),
                              fh, "fallback CASA %s (%s)" % (v, casa[2]))
            if result == "ok":
                break
    end = datetime.datetime.now()
    took = str(end - start).split(".")[0]
    if result == "ok" and used != item["version"]:
        result = "ok with fallback CASA %s" % used
    if args.timer:   # CPU time of the CASA child only when it ran alone (--cores 1)
        args.timer.log("restore", start, end, (end - start).total_seconds(),
                       cpu_s=child_cpu_seconds() - cpu0 if args.cores <= 1 else None,
                       status="ok" if result.startswith("ok") else "failed",
                       note="CASA %s; raw %.1f GB; %s" % (used, dir_size_gb(os.path.join(item["member_dir"], "raw")), result),
                       project=r["Project ID"], target=r["Target"], config=r["Array"], member=item["uid"])
    print("  %-4s %s after %s%s  (log: %s)" % (
        "done" if result.startswith("ok") else "FAIL", label, took,
        " with fallback CASA %s" % used if used != item["version"] and result.startswith("ok") else "", log),
        flush=True)
    return item, result


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("projects", nargs="+", help="project ID(s), e.g. 2018.1.01171.S, or 'all'")
    p.add_argument("--dest", required=True, help="ms_root: folder that holds the <project>/ trees")
    p.add_argument("--casa-root", nargs="+",
                   default=[d for d in os.environ.get("CASA_ROOT", DEFAULT_CASA_ROOT).split(":") if d],
                   help="folder(s) holding the CASA installations (default: $CASA_ROOT if set, else %s)"
                   % DEFAULT_CASA_ROOT)
    p.add_argument("--casa-exe", metavar="PATH", help="use this CASA executable for all selected members, "
                   "whatever their version (e.g. /path/casa-6.6.1-17-pipeline-2024.1.0.8/bin/casa)")
    p.add_argument("--casa", nargs="+", metavar="VERSION=PATH", help="explicit CASA per version, e.g. "
                   "5.4.0-70=/opt/casa-pipeline-release-5.4.0-70.el7/bin/casa")
    p.add_argument("--target", nargs="+", help="only these targets (bookkeeping names, e.g. NGC_1097)")
    p.add_argument("--array", nargs="+", default=["12m", "7m"], help="arrays (default: 12m 7m; TP is never restored)")
    p.add_argument("--member", nargs="+", help="only these member OUS UIDs (uid://A001/...)")
    p.add_argument("--include-commented", action="store_true", help="also members only commented out in the keys")
    p.add_argument("--include-not-passed", action="store_true", help="also members whose QA2 is not 'Pass'")
    p.add_argument("--include-unused", action="store_true", help="also members not in any ms_file_key")
    p.add_argument("--cores", type=int, default=1,
                   help="members restored at the same time, one CASA process each (default 1)")
    p.add_argument("--redo", action="store_true", help="rename an existing incomplete calibrated/ and run again")
    p.add_argument("--casa-args", default="--nogui --nologger --log2term",
                   help="extra CASA options (default: '%(default)s')")
    p.add_argument("--xvfb", action="store_true", help="run CASA under xvfb-run (servers without a display)")
    p.add_argument("--lib-path", nargs="+", metavar="DIR", help="folder(s) with extra system libraries for CASA "
                   "(LD_LIBRARY_PATH), e.g. libnsl.so.1 for CASA 5 on RHEL 9 (default: <casa-root>/compat_libs "
                   "if it exists)")
    p.add_argument("--fallback-casa", nargs="*", metavar="VERSION",
                   help="if a restore fails, retry with these CASA versions in turn (the failed calibrated/ is "
                   "renamed, not deleted). Without versions: %s, as in the PHANGS pipeline, for early-cycle data "
                   "whose reported CASA version is wrong" % " ".join(FALLBACK_CASA))
    p.add_argument("--dry-run", action="store_true", help="only show what would run")
    p.add_argument("--no-timing", action="store_true",
                   help="do not log the restore times to bookkeeping/timing/restore_calibrated.csv")
    p.add_argument("--bookkeeping", default=DEFAULT_BOOKKEEPING, help="bookkeeping .xlsx (or .csv)")
    p.add_argument("--keys", default=DEFAULT_KEYS, help="glob for the ms_file_key.txt files")
    args = p.parse_args()
    if args.lib_path is None:
        args.lib_path = [d for d in (os.path.join(r, "compat_libs") for r in args.casa_root) if os.path.isdir(d)]
    for d in args.lib_path:
        if not os.path.isdir(d):
            sys.exit("--lib-path %s is not a folder" % d)
    if args.casa_exe and not os.access(args.casa_exe, os.X_OK):
        sys.exit("--casa-exe %s is not an executable file" % args.casa_exe)
    args.array = [a for a in args.array if a.lower() != "tp"]
    if not args.array:
        sys.exit("TP data need no restore.")
    if args.fallback_casa is not None and not args.fallback_casa:
        args.fallback_casa = list(FALLBACK_CASA)
    for v in args.fallback_casa or []:
        if not version_tuple(v):
            sys.exit("--fallback-casa: %r is not a CASA version" % v)

    chosen, skipped = select_members(args)
    casas = args.casas = find_casas(args.casa_root, args.casa)
    expected = expected_paths(args.keys)
    plan = [plan_member(r, args, casas, expected) for r, _ in chosen]

    print("CASA installations found: %s" % (", ".join(sorted({c[2] for c in casas})) or "none"))
    print("Extra libraries for CASA (LD_LIBRARY_PATH): %s" % (", ".join(args.lib_path) or "none"))
    if args.fallback_casa:
        print("Fallback CASA versions if a restore fails: %s" % ", ".join(
            "%s (%s)" % (v, (pick_casa(casas, v, False) or (0, 0, "not installed"))[2]) for v in args.fallback_casa))
    for r, why in skipped:
        print("  skip  %-15s %-9s %-4s %-24s %s" % (r["Project ID"], r["Target"], r["Array"], r["Member OUS UID"], why))
    for it in plan:
        r = it["row"]
        tag = {"run": "run ", "skip": "skip", "problem": "!   "}[it["action"]]
        print("  %s  %-15s %-9s %-4s %-24s %s" % (tag, r["Project ID"], r["Target"], r["Array"], it["uid"], it["why"]))
        if it.get("warn"):
            print("        ! %s" % it["warn"])
        if it["action"] == "run" and args.dry_run:
            print("        cd %s && %s" % (it["script_dir"], " ".join(shlex.quote(c) for c in it["cmd"])))
    todo = [it for it in plan if it["action"] == "run"]
    problems = [it for it in plan if it["action"] == "problem"]
    print("To run: %d member(s); problems: %d." % (len(todo), len(problems)))
    if args.dry_run or not todo:
        sys.exit(1 if problems else 0)

    args.timer = None if args.no_timing else StepTimer("restore_calibrated")
    print("\nRestoring (%d at a time):" % args.cores, flush=True)
    with ThreadPoolExecutor(max_workers=max(1, args.cores)) as pool:
        results = list(pool.map(lambda it: run_member(it, args), todo))

    failed = [(it, res) for it, res in results if not res.startswith("ok")]
    print("\nSummary: %d restored, %d failed, %d with problems before running." % (
        len(results) - len(failed), len(failed), len(problems)))
    for it, res in results:
        if res.startswith("ok with"):
            r = it["row"]
            print("  %s %s %s: %s (the delivery's CASA %s failed; note this in the bookkeeping)" % (
                r["Project ID"], r["Target"], r["Array"], res, it["version"]))
    for it, res in failed:
        r = it["row"]
        print("  %s %s %s: %s" % (r["Project ID"], r["Target"], r["Array"], res))
    if not failed:
        print("Next: run check_inputs.py of the project(s) that use these data.")
    sys.exit(1 if failed or problems else 0)


if __name__ == "__main__":
    main()
