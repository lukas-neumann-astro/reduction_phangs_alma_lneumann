"""Step timing for the imaging runs and tools: one CSV line per timed step.

Usage in a run script:

    from timing import StepTimer
    timer = StepTimer.for_script(__file__)          # project = folder above imaging_scripts/
    with timer.step("imaging", target="ngc2903", config="12m+7m", product="hcn"):
        im_handler.loop_imaging(...)

Each step appends one line to bookkeeping/timing/<project>.csv in this repository (the file and
folder are created when needed; several processes can write at the same time). A step that
raises is logged with status 'failed' (or 'interrupted' for Ctrl-C) and the error is re-raised.
tools/timing_to_xlsx.py turns the logs into the 'Timing' tab of the progress workbook.

Columns: see FIELDS. wall_h is the elapsed time, cpu_h the CPU time of this process and its
finished child processes (cpu_h / wall_h ~ number of cores in use), peak_mem_gb the largest
resident memory of this process sampled every few seconds during the step (Linux only).
"""
import contextlib
import csv
import datetime
import os
import socket
import subprocess
import sys
import threading
import time

try:
    import fcntl
except ImportError:          # not on Windows
    fcntl = None

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# PHANGS_TIMING_DIR overrides the folder (e.g. for tests or a run outside the repository clone)
TIMING_DIR = os.environ.get("PHANGS_TIMING_DIR") or os.path.join(ROOT, "bookkeeping", "timing")
FIELDS = ["run_id", "project", "step", "target", "config", "product", "member", "start", "end",
          "wall_h", "cpu_h", "peak_mem_gb", "host", "ncpu", "status", "note"]


def n_cpus():
    """Cores this process may use (affinity / batch limits), else all cores."""
    try:
        return len(os.sched_getaffinity(0))
    except (AttributeError, OSError):
        return os.cpu_count()


def _rss_gb():
    """Current resident memory of this process in GB (None if unknown)."""
    try:
        with open("/proc/self/statm") as f:
            return int(f.read().split()[1]) * os.sysconf("SC_PAGE_SIZE") / 1e9
    except (OSError, ValueError, IndexError):
        return None


class _PeakMemory(threading.Thread):
    """Background sampler of the resident memory while a step runs."""

    def __init__(self, interval=5.0):
        super().__init__(daemon=True)
        self.interval, self.peak, self._stop_event = interval, _rss_gb(), threading.Event()

    def run(self):
        while not self._stop_event.wait(self.interval):
            rss = _rss_gb()
            if rss is not None and (self.peak is None or rss > self.peak):
                self.peak = rss

    def stop(self):
        self._stop_event.set()
        rss = _rss_gb()
        if rss is not None and (self.peak is None or rss > self.peak):
            self.peak = rss
        return self.peak


def _cpu_seconds():
    t = os.times()
    return t.user + t.system + t.children_user + t.children_system


def append_row(path, row):
    """Append one row (dict with FIELDS keys) to a timing CSV, writing the header if new."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", newline="") as f:
        if fcntl:
            fcntl.flock(f, fcntl.LOCK_EX)
        try:
            if f.tell() == 0:
                csv.writer(f).writerow(FIELDS)
            csv.writer(f).writerow([row.get(k, "") for k in FIELDS])
            f.flush()
        finally:
            if fcntl:
                fcntl.flock(f, fcntl.LOCK_UN)


def _fmt(x, nd):
    return "" if x is None else ("%.*f" % (nd, x))


class StepTimer:
    """Times steps and logs them to bookkeeping/timing/<project>.csv."""

    def __init__(self, project, path=None, run_id=None, enabled=True):
        self.project = project
        self.path = path or os.path.join(TIMING_DIR, "%s.csv" % project)
        self.host = socket.gethostname().split(".")[0]
        self.run_id = run_id or "%s_%s_%d" % (datetime.datetime.now().strftime("%Y%m%d_%H%M%S"),
                                               self.host, os.getpid())
        self.enabled = enabled

    @classmethod
    def for_script(cls, script_file, **kw):
        """Timer for a run script in <project>/imaging_scripts/ (project = that folder name)."""
        here = os.path.dirname(os.path.abspath(script_file))
        project = os.path.basename(os.path.dirname(here)) if os.path.basename(here) == "imaging_scripts" \
            else os.path.basename(here)
        return cls(project, **kw)

    def log(self, step, start, end, wall_s, cpu_s=None, peak_gb=None, status="ok", note="",
            target="", config="", product="", member="", ncpu=None, project=None):
        """Write one timing line (for steps timed elsewhere, e.g. in worker threads).
        project overrides the project column (not the file), e.g. the ALMA project ID."""
        if not self.enabled:
            return
        append_row(self.path, {
            "run_id": self.run_id, "project": project or self.project, "step": step, "target": target or "",
            "config": config or "", "product": product or "", "member": member or "",
            "start": start.isoformat(timespec="seconds"), "end": end.isoformat(timespec="seconds"),
            "wall_h": _fmt(wall_s / 3600.0, 4), "cpu_h": _fmt(None if cpu_s is None else cpu_s / 3600.0, 4),
            "peak_mem_gb": _fmt(peak_gb, 2), "host": self.host, "ncpu": ncpu or n_cpus(),
            "status": status, "note": str(note).replace("\n", " ")[:300],
        })

    @contextlib.contextmanager
    def step(self, step, target="", config="", product="", member="", note=""):
        """Context manager timing the enclosed block (wall, CPU, peak memory)."""
        start, t0, c0 = datetime.datetime.now(), time.monotonic(), _cpu_seconds()
        mem = _PeakMemory()
        mem.start()
        status, msg = "ok", note
        try:
            yield
        except KeyboardInterrupt:
            status = "interrupted"
            raise
        except BaseException as exc:
            status, msg = "failed", ("%s: %s" % (type(exc).__name__, exc))
            raise
        finally:
            peak = mem.stop()
            try:
                self.log(step, start, datetime.datetime.now(), time.monotonic() - t0,
                         cpu_s=_cpu_seconds() - c0, peak_gb=peak, status=status, note=msg,
                         target=target, config=config, product=product, member=member)
            except OSError as exc:   # never let the log break a run
                print("timing: could not write %s: %s" % (self.path, exc), file=sys.stderr)


# ---- helpers for the PHANGS run scripts ------------------------------------------------------

def products_for(key_handler, line_products, no_cont):
    """(name, is_continuum) for the line products of the run and, unless no_cont, the
    continuum products defined in the keys."""
    out = [(p, False) for p in line_products]
    if not no_cont:
        out += [(c, True) for c in (key_handler.get_continuum_products() or [])]
    return out


def select_product(handler, product, is_cont):
    """Restrict a PHANGS handler to one line or continuum product."""
    if is_cont:
        handler.set_no_line_products(True)
        handler.set_no_cont_products(False)
        handler.set_cont_products(only=[product])
    else:
        handler.set_no_line_products(False)
        handler.set_no_cont_products(True)
        handler.set_line_products(only=[product])


_STEP_ABBREV = {"singledish": "sd", "staging": "stage", "imaging": "img", "postprocess": "pp",
                "derived": "derived", "release": "release"}


def run_tag(targets=None, configs=None, steps=None, products=None, no_cont=False, max_items=3):
    """Short label of what a run does, for log file names, e.g.
    'ngc1365-ngc1672_7m_img_nocont' or 'ngc4254_7m_stage-img-pp_hcn-hcop'.
    Lists longer than max_items are counted ('5targets'); None or empty parts are left out
    (steps in the order of the pipeline, products only when chosen on the command line)."""
    def part(items, what):
        items = [str(i) for i in (items or [])]
        if not items:
            return ""
        return "-".join(items) if len(items) <= max_items else "%d%s" % (len(items), what)

    order = list(_STEP_ABBREV)
    step_list = [_STEP_ABBREV[s] for s in sorted(set(steps or []), key=order.index) if s in _STEP_ABBREV]
    parts = [part(targets, "targets"), part(configs, "configs"), "-".join(step_list),
             part(products, "lines"), "nocont" if no_cont else ""]
    tag = "_".join(p for p in parts if p)
    return "".join(c if c.isalnum() or c in "+-._" else "-" for c in tag) or "run"


# Set by tools/run_parallel.py for its processes, which it already logs to logs/<time>_<tag>_p<i>.log.
PARALLEL_ENV = "PHANGS_RUN_PARALLEL"
STEPS = ["singledish", "staging", "imaging", "postprocess", "derived", "release"]


def log_run(script_file, targets=None, configs=None, steps=None, products=None, no_cont=False):
    """Copy everything the run prints (pipeline and CASA messages) to
    <imaging_scripts>/logs/<time>_<tag>.log, named as by tools/run_parallel.py, e.g.
    logs/20261209_153000_ngc1365_12m_c2_stage-img_nocont.log. The output still goes to the
    terminal (or to nohup's file) as before. Does nothing when started by run_parallel.py,
    which writes its own log. Returns the log path or None."""
    if os.environ.get(PARALLEL_ENV):
        return None
    log_dir = os.path.join(os.path.dirname(os.path.abspath(script_file)), "logs")
    os.makedirs(log_dir, exist_ok=True)
    tag = run_tag(targets, configs, steps, products, no_cont)
    path = os.path.join(log_dir, "%s_%s.log" % (datetime.datetime.now().strftime("%Y%m%d_%H%M%S"), tag))
    with open(path, "w") as fh:
        fh.write("# %s\n# cwd: %s\n# OMP_NUM_THREADS=%s\n\n" % (
            " ".join([sys.executable] + sys.argv), os.getcwd(), os.environ.get("OMP_NUM_THREADS", "not set")))
    print("logging to %s" % path, flush=True)
    sys.stdout.flush()
    sys.stderr.flush()
    # tee on the process's own stdout/stderr file descriptors, so the output of CASA's C++ code
    # is copied too; its own session keeps it alive on Ctrl-C until the last lines are written
    tee = subprocess.Popen(["tee", "-a", path], stdin=subprocess.PIPE, start_new_session=True)
    os.dup2(tee.stdin.fileno(), 1)
    os.dup2(tee.stdin.fileno(), 2)
    tee.stdin.close()
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(line_buffering=True)
        except (AttributeError, ValueError):
            pass
    return path


def split_per_target(key_handler):
    """Running steps one target at a time is safe unless linear mosaics are defined (the
    mosaic needs all its parts in the same call)."""
    return not key_handler.get_all_mosaic_targets()
