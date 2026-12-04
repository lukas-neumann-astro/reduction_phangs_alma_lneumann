#!/usr/bin/env python
"""Download the ALMA data that a ms_file_key uses, straight from the keys.

    python download_from_keys.py --keys <project>/imaging_scripts/keys [--dest <ms_root>]

Reads master_key.txt in the keys directory for the ms_key file name(s) (default
ms_file_key.txt) and ms_root, collects the member of every active (not commented-out) row and
downloads per member the QA0-pass raw data ('#progenitor' *.asdm.sdm.tar) and the auxiliary
tar (script/, calibration/, qa/), which is all that scriptForPI and the PHANGS TP pipeline
need. The tars unpack into <dest>/<project>/science_goal.*/group.*/member.*/, the layout the
key paths expect. --dest defaults to ms_root of the master key.

Examples (in the Python environment with astroquery, e.g. the phangs env):
    python tools/download_from_keys.py --keys bars_densegas/imaging_scripts/keys --dry-run
    python tools/download_from_keys.py --keys bars_densegas/imaging_scripts/keys \\
        --target ngc1365 ngc1672 --config 7m tp --username <your ALMA user>
    python tools/download_from_keys.py --keys almond/imaging_scripts/keys --dest /scratch/calibration

Proprietary data need --username; astroquery asks for the password itself (and can keep it in
the system keyring with --store-password).
"""
import argparse
import collections
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from download_alma_data import MEMBER_RE, MIRRORS, extract, human, list_files, uid_from_dir  # noqa: E402

PROJECT_RE = re.compile(r"^(\d{4}\.\d\.\d{5}\.[A-Z])/")


def read_master_key(keys_dir, name):
    """{key: [values]} of master_key.txt (keys may repeat, e.g. several ms_key files)."""
    path = os.path.join(keys_dir, name)
    if not os.path.isfile(path):
        sys.exit("no %s in %s" % (name, keys_dir))
    out = collections.defaultdict(list)
    for line in open(path):
        line = line.split("#", 1)[0].strip()
        if line:
            fields = line.split()
            if len(fields) >= 2:
                out[fields[0]].append(fields[1])
    return out


def read_ms_keys(keys_dir, names, include_commented):
    """member uid -> info dict from the ms_file_key rows (active only, unless include_commented)."""
    members = collections.OrderedDict()
    for name in names:
        path = os.path.join(keys_dir, name)
        if not os.path.isfile(path):
            sys.exit("ms_key %s not found in %s" % (name, keys_dir))
        for n, line in enumerate(open(path), start=1):
            stripped = line.strip()
            commented = stripped.startswith("#")
            if commented and not include_commented:
                continue
            fields = stripped.lstrip("#").split()
            if len(fields) < 6:
                continue                     # blank lines, prose comments
            target, _, _, config, _, ms_path = fields[:6]
            m, p = MEMBER_RE.search(ms_path), PROJECT_RE.match(ms_path)
            if not (m and p):
                if not commented:
                    print("  ! %s:%d: no project/member in path %s" % (name, n, ms_path))
                continue
            uid = uid_from_dir(m.group(1))
            info = members.setdefault(uid, {"uid": uid, "project": p.group(1), "targets": set(),
                                            "configs": set(), "member_path": None, "active": False})
            info["targets"].add(target)
            info["configs"].add(config)
            info["active"] |= not commented
            info["member_path"] = ms_path[:m.end()]
    return members


def member_check(dest, member_path, n_raw):
    """Problems of an extracted member folder ([] = looks complete)."""
    mdir = os.path.join(dest, member_path)
    if not os.path.isdir(mdir):
        found = glob.glob(os.path.join(dest, member_path.split("/")[0], "science_goal.*", "group.*",
                                       os.path.basename(member_path)))
        return ["member folder not found" + (" (found %s: other science goal/group than the key)"
                                             % os.path.relpath(found[0], dest) if found else "")]
    problems = []
    asdms = glob.glob(os.path.join(mdir, "raw", "*.asdm.sdm"))
    if n_raw and len(asdms) < n_raw:
        problems.append("raw/ has %d of %d ASDMs" % (len(asdms), n_raw))
    for sub in ("script", "calibration"):
        if not os.path.isdir(os.path.join(mdir, sub)):
            problems.append("no %s/" % sub)
    return problems


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--keys", required=True, help="keys directory of a project (holds master_key.txt)")
    p.add_argument("--dest", help="ms_root to download into (default: ms_root of the master key)")
    p.add_argument("--master-key", default="master_key.txt", help="master key file name (default: %(default)s)")
    p.add_argument("--target", nargs="+", help="only these targets (as in the key, e.g. ngc4321)")
    p.add_argument("--config", nargs="+", help="only these key configs (e.g. 7m tp 12m_c2; '12m' matches 12m_*)")
    p.add_argument("--member", nargs="+", help="only these member OUS UIDs (uid://A001/...)")
    p.add_argument("--include-commented", action="store_true", help="also members only in commented-out rows")
    p.add_argument("--products", action="store_true", help="also download the FITS product tars")
    p.add_argument("--tar-dir", help="where to keep the downloaded tars (default: <dest>/_tars)")
    p.add_argument("--no-extract", action="store_true", help="download only, do not untar")
    p.add_argument("--delete-tars", action="store_true", help="delete each tar after a successful extraction")
    p.add_argument("--username", help="ALMA archive user, needed for proprietary data")
    p.add_argument("--store-password", action="store_true", help="let astroquery keep the password in the keyring")
    p.add_argument("--mirror", choices=sorted(MIRRORS), default="eso", help="archive mirror (default: eso)")
    p.add_argument("--dry-run", action="store_true", help="only list what would be downloaded")
    args = p.parse_args()

    keys_dir = os.path.abspath(os.path.expanduser(args.keys))
    master = read_master_key(keys_dir, args.master_key)
    if args.dest:
        dest = args.dest
    elif master.get("ms_root"):
        dest = master["ms_root"][0]
        if len(master["ms_root"]) > 1:
            print("several ms_root in %s; using the first: %s" % (args.master_key, dest))
    else:
        sys.exit("no ms_root in %s: give --dest" % os.path.join(keys_dir, args.master_key))
    dest = os.path.abspath(os.path.expanduser(dest))
    ms_keys = master.get("ms_key") or ["ms_file_key.txt"]

    members = read_ms_keys(keys_dir, ms_keys, args.include_commented)
    targets = {t.lower() for t in args.target} if args.target else None
    configs = {c.lower() for c in args.config} if args.config else None

    def wanted(info):
        if args.member and info["uid"] not in args.member:
            return False
        if targets and not targets & {t.lower() for t in info["targets"]}:
            return False
        if configs and not any(c.lower() in configs or c.lower().split("_")[0] in configs
                               for c in info["configs"]):
            return False
        return True

    chosen = [m for m in members.values() if wanted(m)]
    print("Keys: %s (%s)\nDestination (ms_root): %s\n%d member(s) in the key(s), %d selected." % (
        keys_dir, ", ".join(ms_keys), dest, len(members), len(chosen)))
    if not chosen:
        return

    from astroquery.alma import Alma
    alma = Alma()
    try:
        alma.archive_url = MIRRORS[args.mirror]
    except Exception:
        pass
    if args.username:
        alma.login(args.username, store_password=args.store_password)

    tar_dir = os.path.abspath(args.tar_dir or os.path.join(dest, "_tars"))
    plan, total = [], 0
    for info in chosen:
        files = list_files(alma, info["uid"], args.products)
        todo = []
        for url, size, kind in files:
            tar = os.path.join(tar_dir, url.rsplit("/", 1)[-1])
            if os.path.exists(tar + ".extracted"):
                state = "extracted"
            elif os.path.isfile(tar) and size and os.path.getsize(tar) == size:
                state = "on disk"
            else:
                state = "partial" if os.path.isfile(tar) else "get"
                total += size - (os.path.getsize(tar) if os.path.isfile(tar) else 0)
            todo.append((url, size, kind, tar, state))
        plan.append((info, todo))
        n_raw = sum(1 for f in todo if f[2] == "raw")
        n_get = sum(1 for f in todo if f[4] in ("get", "partial"))
        print("  %-15s %-24s %-22s %-14s %2d raw + %d other tar(s), %9s; %d to download" % (
            info["project"], info["uid"], ",".join(sorted(info["targets"])),
            ",".join(sorted(info["configs"])), n_raw, len(todo) - n_raw,
            human(sum(f[1] for f in todo)), n_get))
        if not todo:
            print("        ! no files listed: proprietary data need --username, or the member is not in the archive")
    print("Total to download: %s" % human(total))
    if args.dry_run:
        return

    os.makedirs(tar_dir, exist_ok=True)
    failed = []
    for info, todo in plan:
        print("\n== %s %s (%s)" % (info["project"], info["uid"], ",".join(sorted(info["targets"]))))
        urls = [f[0] for f in todo if f[4] in ("get", "partial")]
        got = []
        if urls:
            got = [g for g in (alma.download_files(urls, savedir=tar_dir, cache=False, continuation=True,
                                                   skip_unauthorized=True) or []) if g]
            names = {os.path.basename(g) for g in got}
            missing = [u.rsplit("/", 1)[-1] for u in urls if u.rsplit("/", 1)[-1] not in names]
            if missing:
                failed.append((info, "not downloaded (unauthorized or failed): %s" % ", ".join(missing)))
                print("  ! not downloaded: %s" % ", ".join(missing))
        if not args.no_extract:
            for url, size, kind, tar, state in todo:
                if state == "extracted" or not os.path.isfile(tar):
                    continue
                if size and os.path.getsize(tar) != size:
                    failed.append((info, "%s incomplete (%s of %s)" % (
                        os.path.basename(tar), human(os.path.getsize(tar)), human(size))))
                    print("  ! %s incomplete; run again to resume" % os.path.basename(tar))
                    continue
                try:
                    status = extract(tar, dest)
                    print("  %s: %s" % (os.path.basename(tar), status))
                    if args.delete_tars and status == "extracted":
                        os.remove(tar)
                except Exception as e:    # keep going with the other tars
                    failed.append((info, "extracting %s: %s" % (os.path.basename(tar), e)))
                    print("  ! %s: %s" % (os.path.basename(tar), e))
            problems = member_check(dest, info["member_path"], sum(1 for f in todo if f[2] == "raw"))
            for prob in problems:
                print("  ! %s" % prob)
            if problems:
                failed.append((info, "; ".join(problems)))
            else:
                print("  member complete: %s" % info["member_path"])

    print("\nNext steps:")
    for info, _ in plan:
        tp = all(c.lower() == "tp" for c in info["configs"])
        print("  %-15s %-24s %s" % (info["project"], info["uid"], "TP: no restore needed" if tp
                                    else "restore with restore_calibrated.py"))
    print("Then run check_inputs.py in the project's imaging_scripts/.")
    if failed:
        print("\nProblems (%d):" % len(failed))
        for info, why in failed:
            print("  %-15s %-24s %s" % (info["project"], info["uid"], why))
        sys.exit(1)


if __name__ == "__main__":
    main()
