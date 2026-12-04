#!/usr/bin/env python
"""Write a Markdown quick view of the bookkeeping / progress workbooks (one .md per .xlsx).

GitHub renders the .md files as tables, so the spreadsheets can be browsed in the repo.
Each tab becomes a section. Header rows are recognised by their fill colour; a merged
group label above the header (e.g. 'Imaging') is shown as a note above the table.
Progress statuses are shown as symbols (done, running, failed, todo, not applicable).

Formulas: if the file holds saved results (it was last saved by Excel or Google Sheets),
those are used. Otherwise the formulas used in these workbooks (COUNTIF, COUNTIFS,
SUMIFS, COUNTA, SUMPRODUCT(1/COUNTIF), IF, IFERROR/INDEX/MATCH) are evaluated here.

Usage (needs openpyxl):
    python xlsx_to_markdown.py ../bookkeeping/densegas_imaging_progress.xlsx ../bookkeeping/densegas_imaging_bookkeeping.xlsx
Writes ../bookkeeping/densegas_imaging_progress.md etc. next to each workbook. Rerun after editing.
"""
import datetime
import fnmatch
import os
import re
import sys

from openpyxl import load_workbook
from openpyxl.utils import range_boundaries

HEADER_FILL = "1F3864"
GREY_FILL = "D9D9D9"
STATUS = {"done": "✅", "running": "🔄", "failed": "❌", "todo": "⬜"}


def fill_rgb(cell):
    rgb = cell.fill.fgColor.rgb if cell.fill and cell.fill.fill_type == "solid" else None
    return rgb[-6:].upper() if isinstance(rgb, str) else None


class Evaluator:
    """Evaluate the small set of formulas used in these workbooks."""

    def __init__(self, wb, wb_values):
        self.wb, self.wbv, self.cache = wb, wb_values, {}

    def values(self, ref, default_sheet):
        m = re.match(r"(?:'([^']+)'|(\w+))?!?\$?([A-Z]+)\$?(\d+):\$?([A-Z]+)\$?(\d+)$", ref.strip())
        sheet = m.group(1) or m.group(2) or default_sheet
        rng = f"{m.group(3)}{m.group(4)}:{m.group(5)}{m.group(6)}"
        c1, r1, c2, r2 = range_boundaries(rng)
        return [self.cell(sheet, r, c) for r in range(r1, r2 + 1) for c in range(c1, c2 + 1)]

    def cell(self, sheet, row, col):
        key = (sheet, row, col)
        if key not in self.cache:
            v = self.wb[sheet].cell(row, col).value
            if isinstance(v, str) and v.startswith("="):
                saved = self.wbv[sheet].cell(row, col).value
                v = saved if saved is not None else self.formula(v[1:], sheet)
            self.cache[key] = v
        return self.cache[key]

    def ref(self, text, sheet):
        m = re.match(r"\$?([A-Z]+)\$?(\d+)$", text.strip())
        if m:
            c1, r1, _, _ = range_boundaries(f"{m.group(1)}{m.group(2)}")
            return self.cell(sheet, r1, c1)
        return text.strip().strip('"')

    @staticmethod
    def match(v, crit):
        if crit == "?*":
            return isinstance(v, str) and v != ""
        if isinstance(crit, str) and ("*" in crit or "?" in crit):   # Excel wildcards
            return isinstance(v, str) and fnmatch.fnmatchcase(v.lower(), crit.lower())
        return v is not None and str(v) == str(crit)

    def formula(self, f, sheet):
        f = f.strip()
        m = re.match(r'SUMPRODUCT\(1/COUNTIF\(([^,]+),([^)]+)\)\)$', f)
        if m:
            return len({v for v in self.values(m.group(1), sheet) if v not in (None, "")})
        m = re.match(r'COUNTIFS\((.+)\)$', f)
        if m:
            parts = split_args(m.group(1))
            pairs = [(self.values(parts[i], sheet), self.ref(parts[i + 1], sheet)) for i in range(0, len(parts), 2)]
            return sum(all(self.match(vals[k], crit) for vals, crit in pairs) for k in range(len(pairs[0][0])))
        m = re.match(r'COUNTIF\((.+)\)$', f)
        if m:
            rng, crit = split_args(m.group(1))
            crit = self.ref(crit, sheet)
            return sum(self.match(v, crit) for v in self.values(rng, sheet))
        m = re.match(r'SUMIFS\((.+)\)$', f)
        if m:
            parts = split_args(m.group(1))
            total = self.values(parts[0], sheet)
            pairs = [(self.values(parts[i], sheet), self.ref(parts[i + 1], sheet)) for i in range(1, len(parts), 2)]
            return sum(float(total[k] or 0) for k in range(len(total)) if all(self.match(v[k], c) for v, c in pairs))
        m = re.match(r'COUNTA\((.+)\)$', f)
        if m:
            return sum(v not in (None, "") for v in self.values(m.group(1), sheet))
        m = re.match(r'IF\((\$?[A-Z]+\$?\d+)=0,0,(\$?[A-Z]+\$?\d+)/(\$?[A-Z]+\$?\d+)\)$', f)
        if m:
            den = self.ref(m.group(1), sheet)
            return 0 if not den else (self.ref(m.group(2), sheet) or 0) / den
        m = re.match(r'IFERROR\(INDEX\((.+?),MATCH\((.+?),(.+?),0\)\)&"",""\)$', f)
        if m:
            vals, key, keys = self.values(m.group(1), sheet), self.ref(m.group(2), sheet), self.values(m.group(3), sheet)
            return "" if key not in keys else ("" if vals[keys.index(key)] is None else str(vals[keys.index(key)]))
        return "=" + f   # unknown formula: show it as text


def split_args(s):
    out, depth, cur, quoted = [], 0, "", False
    for ch in s:
        if ch == '"':
            quoted = not quoted
        if ch == "," and depth == 0 and not quoted:
            out.append(cur); cur = ""; continue
        depth += (ch == "(") - (ch == ")") if not quoted else 0
        cur += ch
    out.append(cur)
    return out


def fmt(cell, value):
    if value is None or value == "":
        return "–" if fill_rgb(cell) == GREY_FILL else ""
    if isinstance(value, (int, float)) and not isinstance(value, bool) and "%" in (cell.number_format or ""):
        # Excel saves 0% as the integer 0; format it like the computed float
        return f"{value * 100:.1f}%"
    if isinstance(value, datetime.datetime):
        return f"{value:%Y-%m-%d}" if value.time() == datetime.time() else f"{value:%Y-%m-%d %H:%M}"
    m = re.match(r"^0\.(0+)$", cell.number_format or "")
    if m and isinstance(value, float):
        value = round(value, len(m.group(1)))   # as the cell shows it (0.0 / 0.00 formats)
    if isinstance(value, float) and abs(value - round(value)) < 1e-9:
        value = int(round(value))   # also hides float noise such as 5.0000000000000036
    text = STATUS.get(value, value) if isinstance(value, str) else value
    return str(text).replace("|", "\\|").replace("\n", " ")


def is_header_row(ws, r, ncol):
    cells = [ws.cell(r, c) for c in range(1, ncol + 1)]
    return any(c.value is not None for c in cells) and all(fill_rgb(c) == HEADER_FILL for c in cells if c.value is not None)


def sheet_to_md(ws, ev):
    ncol, nrow = ws.max_column, ws.max_row
    groups = {}
    for m in ws.merged_cells.ranges:
        groups[(m.min_row, m.min_col)] = (ws.cell(m.min_row, m.min_col).value, m.min_col, m.max_col)
    out, r = [], 1
    while r <= nrow:
        row_vals = [ws.cell(r, c).value for c in range(1, ncol + 1)]
        if all(v is None for v in row_vals):
            r += 1; continue
        if is_header_row(ws, r, ncol):
            hrows = [r]
            while r + 1 <= nrow and is_header_row(ws, r + 1, ncol):
                r += 1; hrows.append(r)
            last = hrows[-1]
            width = max(c for c in range(1, ncol + 1) if ws.cell(last, c).value is not None)
            names = [str(ws.cell(last, c).value or "") for c in range(1, width + 1)]
            for hr in hrows[:-1]:
                for (gr, gc), (label, c1, c2) in groups.items():
                    if gr == hr and label:
                        out.append(f"_{label}: {', '.join(names[c1 - 1:c2])}_\n")
            out.append("| " + " | ".join(names) + " |")
            out.append("|" + "---|" * width)
            r += 1
            while r <= nrow and any(ws.cell(r, c).value is not None for c in range(1, width + 1)):
                if is_header_row(ws, r, ncol):
                    break
                out.append("| " + " | ".join(fmt(ws.cell(r, c), ev.cell(ws.title, r, c)) for c in range(1, width + 1)) + " |")
                r += 1
            out.append("")
            continue
        text = " ".join(str(fmt(ws.cell(r, c), ev.cell(ws.title, r, c))) for c in range(1, ncol + 1) if row_vals[c - 1] is not None)
        bold = ws.cell(r, 1).font and ws.cell(r, 1).font.bold
        out.append(f"**{text}**\n" if bold else f"{text}\n")
        r += 1
    return "\n".join(out)


def convert(path):
    wb, wbv = load_workbook(path), load_workbook(path, data_only=True)
    ev = Evaluator(wb, wbv)
    base = os.path.splitext(os.path.basename(path))[0]
    # date of the workbook's last save (not today), so rerunning on an unchanged file gives the same .md
    saved = wb.properties.modified or datetime.datetime.fromtimestamp(os.path.getmtime(path))
    lines = [f"# {base}", "",
             f"Quick view generated from `{os.path.basename(path)}` (saved {saved:%Y-%m-%d %H:%M}) by "
             f"`tools/xlsx_to_markdown.py`. Edit the spreadsheet, not this file; the GitHub Action "
             f"regenerates this view on every push.", ""]
    if any(v in STATUS for ws in wb.worksheets for row in ws.iter_rows(values_only=True) for v in row):
        lines += ["Status: ✅ done · 🔄 running · ❌ failed · ⬜ todo · – not applicable", ""]
    lines += ["Tabs: " + " · ".join(f"[{ws.title}](#{ws.title.lower().replace(' ', '-')})" for ws in wb.worksheets), ""]
    for ws in wb.worksheets:
        lines += [f"## {ws.title}", "", sheet_to_md(ws, ev), ""]
    out = os.path.splitext(path)[0] + ".md"
    open(out, "w").write("\n".join(lines).rstrip() + "\n")
    unknown = sum(1 for v in ev.cache.values() if isinstance(v, str) and v.startswith("="))
    print(f"wrote {out}" + (f" ({unknown} formula(s) shown as text)" if unknown else ""))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for p in sys.argv[1:]:
        convert(p)
