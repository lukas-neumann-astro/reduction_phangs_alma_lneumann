#!/usr/bin/env python
"""Download the ALMA data of one or more projects into the ms_root tree used by the keys.

Only members listed in ../bookkeeping/densegas_imaging_bookkeeping.xlsx ('All data' tab) are considered. By default a
member is downloaded when
  - its QA2 status in the bookkeeping file is 'Pass', and
  - it appears as an active (not commented-out) row in at least one
    */imaging_scripts/keys/ms_file_key.txt.
So data you excluded in the keys (commented out, SemiPass, not passed) are skipped
unless you ask for them.

Per member it downloads the QA0-pass raw data ('#progenitor' *.asdm.sdm.tar) and the
auxiliary tar (scripts, calibration tables, QA). The FITS product tars are skipped
unless --products is given. The tars unpack into
  <dest>/<project>/science_goal.*/group.*/member.*/{raw,calibration,script,qa,...}
which is the layout the ms_file_key paths expect. 12m/7m data then still need
scriptForPI (CASA version listed at the end); TP data are used raw by the PHANGS TP
pipeline.

Examples (run in the Python environment with astroquery, e.g. the phangs env):
  python download_alma_data.py 2013.1.00634.S --dest /path/to/calibration --dry-run
  python download_alma_data.py 2013.1.00634.S --dest /path/to/calibration
  python download_alma_data.py 2025.1.01648.S --target NGC_4321 --array 12m 7m \\
      --dest /path/to/calibration --username <your ALMA user>

Proprietary data need --username. The password is asked once at the start of a run and kept
in memory for that run only: it is not stored, and the system keyring is not used.
"""

import argparse
import csv
import getpass
import glob
import os
import re
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEFAULT_BOOKKEEPING = os.path.join(ROOT, "bookkeeping", "densegas_imaging_bookkeeping.xlsx")
DEFAULT_KEYS = os.path.join(ROOT, "*", "imaging_scripts", "keys", "ms_file_key.txt")
MIRRORS = {
    "eso": "https://almascience.eso.org",
    "nrao": "https://almascience.nrao.edu",
    "nao": "https://almascience.nao.ac.jp",
}
MEMBER_RE = re.compile(r"member\.(uid___A00\d_X[0-9a-f]+_X[0-9a-f]+)")


def uid_from_dir(name):
    """uid___A001_X144_X96 -> uid://A001/X144/X96"""
    return "uid://" + name[len("uid___"):].replace("_", "/")


def dir_from_uid(uid):
    """uid://A001/X144/X96 -> uid___A001_X144_X96 ('' stays '')"""
    return uid.replace("uid://", "uid___").replace("/", "_")


def norm_target(name):
    return re.sub(r"[^0-9a-z]", "", name.lower())


def key_usage(pattern):
    """member uid -> {'active': set(key sets), 'commented': set(key sets)}"""
    usage = {}
    for fn in sorted(glob.glob(pattern)):
        keyset = fn.split(os.sep)[-4]
        for line in open(fn):
            stripped = line.strip()
            if not stripped:
                continue
            commented = stripped.startswith("#")
            body = stripped.lstrip("#").strip()
            fields = body.split()
            if len(fields) < 6 or not re.match(r"^(ngc|ic)\d", fields[0]):
                continue  # prose comments, headers
            m = MEMBER_RE.search(fields[5])
            if not m:
                continue
            u = usage.setdefault(uid_from_dir(m.group(1)), {"active": set(), "commented": set()})
            u["commented" if commented else "active"].add(keyset)
    return usage


def xlsx_rows(path, sheet):
    """Cell values of one sheet as lists of strings, using only the standard library.

    Fallback for Pythons without openpyxl (e.g. the system Python on scicomp). Reads the
    values Excel saved; formula cells without a saved result come back empty.
    """
    import zipfile
    import xml.etree.ElementTree as ET
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
          "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
          "p": "http://schemas.openxmlformats.org/package/2006/relationships"}
    with zipfile.ZipFile(path) as z:
        wb = ET.fromstring(z.read("xl/workbook.xml"))
        rid = next((s.get("{%s}id" % ns["r"]) for s in wb.iterfind("m:sheets/m:sheet", ns)
                    if s.get("name") == sheet), None)
        if rid is None:
            sys.exit("No tab %r in %s" % (sheet, path))
        rels = ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))
        target = next(r.get("Target") for r in rels.iterfind("p:Relationship", ns) if r.get("Id") == rid)
        target = target.lstrip("/") if target.startswith("/") else "xl/" + target
        shared = []
        if "xl/sharedStrings.xml" in z.namelist():
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iterfind("m:si", ns):
                shared.append("".join(t.text or "" for t in si.iter("{%s}t" % ns["m"])))
        rows = []
        for row in ET.fromstring(z.read(target)).iterfind("m:sheetData/m:row", ns):
            vals = {}
            for c in row.iterfind("m:c", ns):
                col = 0
                for ch in re.match(r"[A-Z]+", c.get("r")).group(0):
                    col = col * 26 + ord(ch) - 64
                kind, v = c.get("t"), c.find("m:v", ns)
                if kind == "inlineStr":
                    text = "".join(t.text or "" for t in c.iter("{%s}t" % ns["m"]))
                elif v is None or v.text is None:
                    text = ""
                elif kind == "s":
                    text = shared[int(v.text)]
                elif kind == "b":
                    text = "TRUE" if v.text == "1" else "FALSE"
                elif kind in ("str", "e"):
                    text = v.text
                else:   # number: show integers without '.0', like openpyxl + str()
                    num = float(v.text)
                    text = str(int(num)) if num.is_integer() and "." not in v.text and "E" not in v.text.upper() \
                        else str(num)
                vals[col] = text
            if vals:
                rows.append([vals.get(i, "") for i in range(1, max(vals) + 1)])
        return rows


def read_bookkeeping(path):
    """Rows of the bookkeeping table as dicts (from the 'All data' tab of the .xlsx, or a .csv)."""
    if path.endswith(".csv"):
        return list(csv.DictReader(open(path, encoding="utf-8-sig")))
    try:
        from openpyxl import load_workbook
    except ImportError:   # no openpyxl: read the file with the standard library
        rows = xlsx_rows(path, "All data")
        hdr = rows[0]
        return [dict(zip(hdr, r + [""] * (len(hdr) - len(r)))) for r in rows[1:] if r and r[0]]
    ws = load_workbook(path, read_only=True, data_only=True)["All data"]
    it = ws.iter_rows(values_only=True)
    hdr = [str(h) for h in next(it)]
    return [dict(zip(hdr, ["" if v is None else str(v) for v in row])) for row in it if row and row[0]]


def select_members(args):
    rows = read_bookkeeping(args.bookkeeping)
    usage = key_usage(args.keys)
    projects = None if args.projects == ["all"] else set(args.projects)
    unknown = (projects or set()) - {r["Project ID"] for r in rows}
    if unknown:
        sys.exit("Not in the bookkeeping file: %s" % ", ".join(sorted(unknown)))
    targets = {norm_target(t) for t in args.target} if args.target else None
    arrays = {a.lower() for a in args.array} if args.array else None

    chosen, skipped = [], []
    for r in rows:
        if projects and r["Project ID"] not in projects:
            continue
        if args.member and r["Member OUS UID"] not in args.member:
            continue
        if targets and norm_target(r["Target"]) not in targets:
            continue
        if arrays and r["Array"].lower() not in arrays:
            continue
        u = usage.get(r["Member OUS UID"], {"active": set(), "commented": set()})
        why = []
        if r["QA2 status"] != "Pass" and not args.include_not_passed:
            why.append("QA2 %s" % (r["QA2 status"] or "unknown"))
        if not u["active"]:
            if u["commented"] and not args.include_commented:
                why.append("commented out in %s" % ", ".join(sorted(u["commented"])))
            elif not u["commented"] and not args.include_unused:
                why.append("not in any ms_file_key")
        r["_keysets"] = ", ".join(sorted(u["active"] | u["commented"])) or "-"
        (skipped if why else chosen).append((r, "; ".join(why)))
    return chosen, skipped


def list_files(alma, member, with_products):
    """Return [(url, size, kind)] for the files to download for one member."""
    table = alma.get_data_info(member, expand_tarfiles=False)
    files = []
    for row in table:
        url = str(row["access_url"])
        sem = str(row["semantics"]).strip()
        if not url.startswith("http") or not url.endswith(".tar"):
            continue
        name = url.rsplit("/", 1)[-1]
        if sem == "#progenitor" and name.endswith(".asdm.sdm.tar"):
            kind = "raw"
        elif sem == "#auxiliary":
            kind = "auxiliary"
        elif sem == "#this" and with_products and "_of_" in name:
            kind = "product"
        else:
            continue  # '#package' = non-QA0-pass or externally contributed data
        size = row["content_length"]
        files.append((url, int(size) if str(size).isdigit() else 0, kind))
    return files


def connect(mirror, username=None):
    """astroquery ALMA query object, logged in if a username is given.

    astroquery looks up the password in the system keyring at the login and again for every
    download_files() call, and asks for it when there is no keyring (with warnings). Here the
    password is asked once and kept in memory for this run only; the keyring is never used.
    """
    from astroquery.alma import AlmaClass

    class _Alma(AlmaClass):
        _password = None

        def _get_auth_info(self, username, *, store_password=False, reenter_password=False):
            if self._password is None:
                self._password = getpass.getpass("ALMA archive password for %s: " % username)
            return username, self._password

    alma = _Alma()
    try:
        alma.archive_url = MIRRORS[mirror]
    except Exception:
        pass
    if username:
        try:
            alma.login(username)
        except Exception as exc:
            sys.exit("ALMA login as %s failed: %s" % (username, exc))
        print("Logged in to the ALMA archive as %s." % username)
    return alma


def human(nbytes):
    for unit in ["B", "kB", "MB", "GB", "TB"]:
        if nbytes < 1024 or unit == "TB":
            return "%.1f %s" % (nbytes, unit)
        nbytes /= 1024.0


def extract(tar_path, dest):
    marker = tar_path + ".extracted"
    if os.path.exists(marker):
        return "already extracted"
    with tarfile.open(tar_path) as tf:
        try:
            tf.extractall(dest, filter="data")  # Python >= 3.12: refuses unsafe paths
        except TypeError:
            for m in tf.getmembers():  # older Python: refuse absolute / parent paths
                if m.name.startswith("/") or ".." in m.name.split("/"):
                    raise RuntimeError("unsafe path in %s: %s" % (tar_path, m.name))
            tf.extractall(dest)
    open(marker, "w").close()
    return "extracted"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("projects", nargs="+", help="project ID(s), e.g. 2013.1.00634.S, or 'all'")
    p.add_argument("--dest", required=True, help="ms_root: folder that holds the <project>/ trees")
    p.add_argument("--tar-dir", help="where to keep the downloaded tars (default: <dest>/_tars)")
    p.add_argument("--target", nargs="+", help="only these targets (bookkeeping names, e.g. NGC_4321)")
    p.add_argument("--array", nargs="+", help="only these arrays: 12m 7m TP")
    p.add_argument("--member", nargs="+", help="only these member OUS UIDs (uid://A001/...)")
    p.add_argument("--include-commented", action="store_true", help="also members only commented out in the keys")
    p.add_argument("--include-not-passed", action="store_true", help="also members whose QA2 is not 'Pass'")
    p.add_argument("--include-unused", action="store_true", help="also members not in any ms_file_key")
    p.add_argument("--products", action="store_true", help="also download the FITS product tars")
    p.add_argument("--dry-run", action="store_true", help="only list what would be downloaded")
    p.add_argument("--no-extract", action="store_true", help="download only, do not untar")
    p.add_argument("--delete-tars", action="store_true", help="delete each tar after a successful extraction")
    p.add_argument("--username", help="ALMA archive user, needed for proprietary data (password asked once per run)")
    p.add_argument("--mirror", choices=sorted(MIRRORS), default="eso", help="archive mirror (default: eso)")
    p.add_argument("--bookkeeping", default=DEFAULT_BOOKKEEPING, help="bookkeeping .xlsx (or .csv)")
    p.add_argument("--keys", default=DEFAULT_KEYS, help="glob for the ms_file_key.txt files")
    args = p.parse_args()

    chosen, skipped = select_members(args)
    print("Selected %d member(s); skipped %d." % (len(chosen), len(skipped)))
    for r, why in skipped:
        print("  skip  %-15s %-9s %-4s %-24s %s" % (r["Project ID"], r["Target"], r["Array"], r["Member OUS UID"], why))
    if not chosen:
        return

    alma = connect(args.mirror, args.username)

    plan, total = [], 0
    for r, _ in chosen:
        files = list_files(alma, r["Member OUS UID"], args.products)
        size = sum(f[1] for f in files)
        total += size
        plan.append((r, files))
        n_raw = sum(1 for f in files if f[2] == "raw")
        rights = r["Data rights"] or "?"
        print("  get   %-15s %-9s %-4s %-24s %2d raw + %d other tar(s), %9s  [%s; keys: %s]" % (
            r["Project ID"], r["Target"], r["Array"], r["Member OUS UID"], n_raw,
            len(files) - n_raw, human(size), rights, r["_keysets"]))
        if rights == "Proprietary" and not args.username:
            print("        ! proprietary: add --username to download")
    print("Total download: %s" % human(total))
    if args.dry_run:
        return

    tar_dir = args.tar_dir or os.path.join(args.dest, "_tars")
    os.makedirs(tar_dir, exist_ok=True)
    failed = []
    for r, files in plan:
        urls = [f[0] for f in files]
        print("\n== %s %s %s %s" % (r["Project ID"], r["Target"], r["Array"], r["Member OUS UID"]))
        got = alma.download_files(urls, savedir=tar_dir, cache=False, continuation=True,
                                  skip_unauthorized=True) or []
        got = [g for g in got if g]
        missing = [u for u in urls if not any(os.path.basename(g) == u.rsplit("/", 1)[-1] for g in got)]
        if missing:
            failed.append((r, "%d file(s) not downloaded (unauthorized or failed)" % len(missing)))
            print("  ! not downloaded: %s" % ", ".join(u.rsplit("/", 1)[-1] for u in missing))
        if args.no_extract:
            continue
        for path in got:
            try:
                status = extract(path, args.dest)
                print("  %s: %s" % (os.path.basename(path), status))
                if args.delete_tars and status == "extracted":
                    os.remove(path)
            except Exception as e:  # keep going with the other tars
                failed.append((r, "extracting %s: %s" % (os.path.basename(path), e)))
                print("  ! %s: %s" % (os.path.basename(path), e))
        member_dirs = glob.glob(os.path.join(args.dest, r["Project ID"], "science_goal.*", "group.*",
                                             "member." + dir_from_uid(r["Member OUS UID"])))
        sg = dir_from_uid(r["Science goal OUS UID"])
        if member_dirs and sg and sg not in member_dirs[0]:
            print("  ! science goal folder differs from the bookkeeping (%s): %s" % (sg, member_dirs[0]))
        elif not member_dirs and not args.no_extract:
            print("  ! member folder not found under %s" % args.dest)

    print("\nNext steps:")
    for r, _ in plan:
        if r["Array"].upper() == "TP":
            what = "no restore needed (PHANGS TP pipeline uses raw/ + calibration/)"
        else:
            casa = r["CASA version"] or "see QA2 report / scriptForPI"
            what = "restore with restore_calibrated.py (CASA %s)" % casa
        print("  %-15s %-9s %-4s %s" % (r["Project ID"], r["Target"], r["Array"], what))
    print("Then run check_inputs.py of the project(s) that use these data.")
    if failed:
        print("\nProblems:")
        for r, msg in failed:
            print("  %s %s %s: %s" % (r["Project ID"], r["Target"], r["Array"], msg))
        sys.exit(1)


if __name__ == "__main__":
    main()
