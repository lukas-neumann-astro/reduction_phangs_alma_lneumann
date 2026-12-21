#!/usr/bin/env python
"""Run a project's PHANGS run script in several processes, each with its own targets.

The PHANGS pipeline processes targets one after another in one process. This launcher splits
the targets of a project over N processes (round-robin in the order of the run script's
targets list) and starts

    python run_pipeline_<name>.py --targets <its targets> --log-suffix <tag>_p<i> [extra options]

in <project>/imaging_scripts/, one process at a time with a pause in between (--stagger), so
the first one can create the shared output folders. Each process writes its output to
<project>/imaging_scripts/logs/<time>_<tag>_p<i>.log, where <tag> says what the process runs
(targets, configs, steps, chosen lines, 'nocont'; see run_tag in tools/timing.py), e.g.
logs/20261209_143000_ngc1365_7m_img_nocont_p1.log. It gets OMP_NUM_THREADS = available cores
// N (change with --threads), and logs its step times as usual (tools/timing.py). The launcher
waits for all processes and exits with 1 if any of them failed. Ctrl-C stops all of them.

Only for projects with several targets whose run script accepts --targets (almond and
bars_densegas). The steps (do_* flags) and lists at the top of the run script apply to every
process; options after '--' are passed to every process (e.g. -- --configs 7m).

Each target's products are written to its own folders, so the processes do not touch each
other's files, as long as the keys define no linear mosaics (run_parallel.py refuses then).
Mind memory (12m+7m cubes and the TP pipeline need tens of GB per process) and disk I/O when
choosing N: start with 2-4 and look at peak_mem_gb in bookkeeping/timing/<project>.csv.

Examples (from the repository clone, in the pipeline's Python environment):
    python tools/run_parallel.py almond --cores 4 --dry-run
    python tools/run_parallel.py almond --cores 4
    python tools/run_parallel.py bars_densegas --cores 2 --targets ngc1365 ngc1672 ngc4303
    python tools/run_parallel.py almond --cores 3 -- --configs 7m --products hcn10 hcop10
"""
import argparse
import ast
import datetime
import glob
import os
import signal
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timing import PARALLEL_ENV, STEPS, run_tag  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def run_script(project, script=None):
    if script:
        return os.path.abspath(script)
    found = [f for f in glob.glob(os.path.join(ROOT, project, "imaging_scripts", "run_pipeline_*.py"))]
    if len(found) != 1:
        sys.exit("expected one run_pipeline_*.py in %s/imaging_scripts, found %d" % (project, len(found)))
    return found[0]


def script_value(source, name):
    """The literal assigned to `name` at the top level of the run script (last assignment wins)."""
    value = None
    for node in ast.parse(source).body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == name for t in node.targets):
            try:
                value = ast.literal_eval(node.value)
            except ValueError:
                pass
    return value


def script_list(source, name):
    """The list assigned to `name` at the top level of the run script (e.g. targets)."""
    value = script_value(source, name)
    return list(value) if value is not None else None


def run_settings(source, extra):
    """configs, steps, products and no_cont of a process: the options after '--' where given,
    otherwise the defaults at the top of the run script (for the log name only)."""
    p = argparse.ArgumentParser(add_help=False)
    p.add_argument("--configs", nargs="+")
    p.add_argument("--steps", nargs="+")
    p.add_argument("--products", nargs="+")
    p.add_argument("--no-cont", action="store_true")
    p.add_argument("--with-cont", action="store_true")
    p.add_argument("--cont-only", action="store_true")
    opts, _ = p.parse_known_args(extra)
    configs = opts.configs or script_list(source, "interf_configs")
    steps = opts.steps or [s for s in STEPS if script_value(source, "do_" + s)]
    no_cont = opts.no_cont or bool(script_value(source, "no_cont_imaging"))
    if opts.with_cont or opts.cont_only:
        no_cont = False
    products = ["cont"] if opts.cont_only else opts.products
    return configs, steps, products, no_cont


def mosaics_defined(script_dir):
    """True if linearmosaic_definitions.txt in the keys has an active entry."""
    for path in glob.glob(os.path.join(script_dir, "keys", "linearmosaic_definitions.txt")):
        for line in open(path):
            if line.strip() and not line.lstrip().startswith("#"):
                return True
    return False


def n_cpus():
    try:
        return len(os.sched_getaffinity(0))
    except (AttributeError, OSError):
        return os.cpu_count() or 1


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter,
                                usage="%(prog)s project --cores N [options] [-- options for the run script]")
    p.add_argument("project", help="project folder, e.g. almond or bars_densegas")
    p.add_argument("--cores", "-n", type=int, required=True,
                   help="number of processes run at the same time, each with its own targets")
    p.add_argument("--targets", nargs="+", help="targets to run (default: targets list of the run script)")
    p.add_argument("--threads", type=int, help="OMP_NUM_THREADS per process (default: available cores // --cores)")
    p.add_argument("--stagger", type=float, default=20.0, help="seconds between process starts (default: 20)")
    p.add_argument("--python", default=sys.executable, help="Python to run the script with (default: this one)")
    p.add_argument("--script", help=argparse.SUPPRESS)          # for tests: a run script elsewhere
    p.add_argument("--dry-run", action="store_true", help="only show the processes and their targets")
    argv = sys.argv[1:]
    cut = argv.index("--") if "--" in argv else len(argv)
    args, extra = p.parse_args(argv[:cut]), argv[cut + 1:]   # after '--': options for every process

    script = run_script(args.project, args.script)
    script_dir = os.path.dirname(script)
    source = open(script).read()
    if "--targets" not in source:
        sys.exit("%s does not accept --targets (only almond and bars_densegas do)" % os.path.relpath(script, ROOT))
    if mosaics_defined(script_dir):
        sys.exit("linear mosaics are defined in the keys: their parts must run in one process")

    targets = args.targets or script_list(source, "targets") or []
    if not targets:
        sys.exit("no targets")
    procs = max(1, min(args.cores, len(targets)))
    groups = [targets[i::procs] for i in range(procs)]
    threads = args.threads or max(1, n_cpus() // procs)
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    log_dir = os.path.join(script_dir, "logs")
    configs, steps, products, no_cont = run_settings(source, extra)

    print("%s: %d target(s) in %d process(es), OMP_NUM_THREADS=%d each (%d cores available)" % (
        os.path.relpath(script, ROOT), len(targets), procs, threads, n_cpus()))
    plan = []
    for i, group in enumerate(groups, start=1):
        tag = "%s_p%d" % (run_tag(group, configs, steps, products, no_cont), i)
        cmd = [args.python, os.path.basename(script), "--targets"] + group + ["--log-suffix", tag] + extra
        log = os.path.join(log_dir, "%s_%s.log" % (stamp, tag))
        plan.append((i, group, cmd, log))
        print("  p%d: %s\n      log: %s" % (i, " ".join(group), os.path.relpath(log, ROOT)))
    if args.dry_run:
        return

    os.makedirs(log_dir, exist_ok=True)
    env = dict(os.environ)
    for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        env[var] = str(threads)
    env[PARALLEL_ENV] = "1"   # the run scripts then leave the logging to this launcher
    running = []

    def stop_all(*_):
        print("\nstopping all processes ...", flush=True)
        for _, proc, _ in running:
            if proc.poll() is None:
                proc.send_signal(signal.SIGINT)
        for _, proc, _ in running:
            try:
                proc.wait(timeout=60)
            except subprocess.TimeoutExpired:
                proc.kill()
        sys.exit(130)

    signal.signal(signal.SIGINT, stop_all)
    signal.signal(signal.SIGTERM, stop_all)
    start = time.time()
    for k, (i, group, cmd, log) in enumerate(plan):
        if k:
            time.sleep(args.stagger)
        fh = open(log, "w")
        fh.write("# %s\n# cwd: %s\n# OMP_NUM_THREADS=%d\n\n" % (" ".join(cmd), script_dir, threads))
        fh.flush()
        proc = subprocess.Popen(cmd, cwd=script_dir, env=env, stdout=fh, stderr=subprocess.STDOUT,
                                stdin=subprocess.DEVNULL, start_new_session=True)
        running.append((i, proc, fh))
        print("started p%d (pid %d): %s" % (i, proc.pid, " ".join(group)), flush=True)

    failed = []
    for i, proc, fh in running:
        code = proc.wait()
        fh.close()
        took = str(datetime.timedelta(seconds=int(time.time() - start)))
        print("p%d %s (exit code %d, %s since start)" % (i, "done" if code == 0 else "FAILED", code, took), flush=True)
        if code != 0:
            failed.append(i)
    if failed:
        print("failed: %s; see the logs in %s" % (", ".join("p%d" % i for i in failed), os.path.relpath(log_dir, ROOT)))
        sys.exit(1)
    print("all %d processes finished" % len(running))


if __name__ == "__main__":
    main()
