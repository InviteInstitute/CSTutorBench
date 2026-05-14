#!/usr/bin/env python3
"""
Generate an XLSX summary of all benchmark evaluations for a given judge.

Steps:
  1. Run fix_scores.py on every model/trial that has the judge (ensures totals are correct).
  2. Read all summary.json files for that judge.
  3. Write an XLSX with:
       - Results table (model × criteria), sorted A-Z by model then descending trial.
       - Leaderboard section ranked by each criterion.

Usage:
  python make_xlsx.py --judge claude-sonnet-4-6-v4
  python make_xlsx.py --judge claude-sonnet-4-6-v4 --output my_results.xlsx
  python make_xlsx.py --judge claude-sonnet-4-6-v4 --no-fix
"""

import argparse
import json
import os
import re
import subprocess
import sys

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
except ImportError:
    print("ERROR: openpyxl is required.  pip install openpyxl", file=sys.stderr)
    sys.exit(1)

SCRIPT_DIR      = os.path.dirname(os.path.abspath(__file__))
EVALUATIONS_DIR = os.path.join(SCRIPT_DIR, "Evaluations")

CRITERION_ORDER = [
    "conciseness",
    "vocabulary",
    "accuracy",
    "formatting",
    "tone",
    "actionability",
    "targetedness",
    "hint_not_solution",
    "acknowledges_progression",
    "builds_on_success",
    "conceptual_clarity",
]


# ── CLI ──────────────────────────────────────────────────────────────────────

def parse_args():
    p = argparse.ArgumentParser(description="Export benchmark evaluation results to XLSX.")
    p.add_argument("--judge",   required=True, help="Judge subfolder name (e.g. claude-sonnet-4-6-v4)")
    p.add_argument("--output",  default=None,  help="Output filename (default: results_<judge>.xlsx)")
    p.add_argument("--no-fix",  action="store_true", help="Skip fix_scores.py step")
    return p.parse_args()


# ── Data collection ──────────────────────────────────────────────────────────

def collect_results(judge):
    """Return list of dicts sorted A-Z by model, descending by trial within each model."""
    rows = []
    skip = {"Icon", ".DS_Store", "review-analysis.md"}
    for model_slug in sorted(os.listdir(EVALUATIONS_DIR)):
        if model_slug in skip or not os.path.isdir(os.path.join(EVALUATIONS_DIR, model_slug)):
            continue
        model_path = os.path.join(EVALUATIONS_DIR, model_slug)
        trial_dirs = sorted(
            [d for d in os.listdir(model_path)
             if re.match(r"^Trial\d+$", d) and os.path.isdir(os.path.join(model_path, d))],
            key=lambda d: int(re.search(r"\d+", d).group()),
            reverse=True,  # descending trial number
        )
        for trial_dir in trial_dirs:
            trial_num    = int(re.search(r"\d+", trial_dir).group())
            summary_path = os.path.join(model_path, trial_dir, judge, "summary.json")
            if not os.path.exists(summary_path):
                continue
            with open(summary_path, encoding="utf-8") as f:
                summary = json.load(f)
            rows.append({"model": model_slug, "trial": trial_num, "summary": summary})
    return rows


# ── fix_scores step ──────────────────────────────────────────────────────────

def run_fix_scores(judge, results):
    fix_script = os.path.join(SCRIPT_DIR, "fix_scores.py")
    seen = set()
    for r in results:
        model = r["model"]
        if model in seen:
            continue
        seen.add(model)
        print(f"  fix_scores → {model} / {judge}")
        proc = subprocess.run(
            [sys.executable, fix_script, "--model", model, "--judge", judge],
            capture_output=True, text=True,
        )
        if proc.returncode != 0:
            print(f"    WARNING: fix_scores returned {proc.returncode} for {model}")
            if proc.stderr:
                print(f"    {proc.stderr.strip()}")


# ── XLSX builder ─────────────────────────────────────────────────────────────

# Colour palette
C_HEADER_BG   = "2E4057"   # dark navy
C_HEADER_FG   = "FFFFFF"
C_ALT_BG      = "EEF3F7"   # light blue-grey
C_LB_BG       = "1B3A4B"   # dark teal
C_LB_FG       = "FFFFFF"
C_GOLD        = "FFD700"
C_SILVER      = "C0C0C0"
C_BRONZE      = "CD7F32"
C_SEPARATOR   = "B0BEC5"


def _fill(hex_color):
    return PatternFill("solid", fgColor=hex_color)

def _font(bold=False, color="000000", size=11):
    return Font(bold=bold, color=color, size=size)

def _align(h="center", v="center", wrap=False):
    return Alignment(horizontal=h, vertical=v, wrap_text=wrap)


def pct_value(val):
    """Convert a 0-100 float to a 0-1 Excel percentage, or None."""
    return val / 100.0 if val is not None else None


def build_xlsx(results, judge, output_path):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Results"

    all_criteria = CRITERION_ORDER  # canonical column order

    # ── Column headers (row 1) ────────────────────────────────────────────────
    col_headers = (
        ["Model", "Trial", "Overall"]
        + [c.replace("_", " ").title() for c in all_criteria]
    )
    for ci, h in enumerate(col_headers, 1):
        cell = ws.cell(row=1, column=ci, value=h)
        cell.font    = _font(bold=True, color=C_HEADER_FG)
        cell.fill    = _fill(C_HEADER_BG)
        cell.alignment = _align(wrap=True)

    # ── Data rows ─────────────────────────────────────────────────────────────
    for ri, r in enumerate(results, 2):
        summary   = r["summary"]
        overall   = summary.get("overall", {}).get("percent")
        by_crit   = summary.get("by_criterion", {})
        use_alt   = (ri % 2 == 0)

        def write(col, value, fmt=None):
            cell = ws.cell(row=ri, column=col, value=value)
            cell.alignment = _align(h="center" if col > 1 else "left")
            if use_alt:
                cell.fill = _fill(C_ALT_BG)
            if fmt:
                cell.number_format = fmt
            return cell

        write(1, r["model"])
        write(2, r["trial"])
        write(3, pct_value(overall), "0.00%")

        for offset, cname in enumerate(all_criteria):
            cdata = by_crit.get(cname)
            pct   = cdata.get("percent") if cdata else None
            write(4 + offset, pct_value(pct), "0.00%")

    data_end = len(results) + 1

    # ── Spacer + section title ────────────────────────────────────────────────
    lb_title_row = data_end + 2
    lb_head_row  = lb_title_row + 1
    lb_data_row  = lb_head_row + 1

    title_cell = ws.cell(row=lb_title_row, column=1, value="LEADERBOARD")
    title_cell.font      = _font(bold=True, size=13, color=C_LB_BG)
    title_cell.alignment = _align(h="left")

    # ── Leaderboard column headers ────────────────────────────────────────────
    lb_cols = ["Overall"] + [c.replace("_", " ").title() for c in all_criteria]
    for ci, h in enumerate(lb_cols, 1):
        cell = ws.cell(row=lb_head_row, column=ci, value=h)
        cell.font      = _font(bold=True, color=C_LB_FG)
        cell.fill      = _fill(C_LB_BG)
        cell.alignment = _align(wrap=True)

    # ── Build ranked lists per column ─────────────────────────────────────────
    def ranked(key_fn):
        items = []
        for r in results:
            v = key_fn(r)
            if v is not None:
                items.append((v, r["model"], r["trial"]))
        items.sort(key=lambda x: -x[0])
        return items

    overall_ranked = ranked(lambda r: r["summary"].get("overall", {}).get("percent"))
    crit_ranked    = {c: ranked(lambda r, c=c: r["summary"].get("by_criterion", {}).get(c, {}).get("percent"))
                     for c in all_criteria}
    all_ranked     = [overall_ranked] + [crit_ranked[c] for c in all_criteria]

    medal_fills = [_fill(C_GOLD), _fill(C_SILVER), _fill(C_BRONZE)]
    max_rank     = max((len(lst) for lst in all_ranked), default=0)

    for rank_i in range(max_rank):
        rnum = lb_data_row + rank_i
        for ci, lst in enumerate(all_ranked, 1):
            if rank_i >= len(lst):
                continue
            pct, model, trial = lst[rank_i]
            cell = ws.cell(row=rnum, column=ci,
                           value=f"{model}  T{trial}  {pct:.1f}%")
            cell.alignment = _align(h="left")
            if rank_i < 3:
                cell.fill = medal_fills[rank_i]
                cell.font = _font(bold=(rank_i == 0))

    # ── Column widths ──────────────────────────────────────────────────────────
    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 6
    ws.column_dimensions["C"].width = 10
    for ci in range(4, 4 + len(all_criteria)):
        ws.column_dimensions[get_column_letter(ci)].width = 23

    # Freeze panes: keep header + model/trial columns visible
    ws.freeze_panes = "D2"

    wb.save(output_path)
    print(f"Saved → {output_path}")


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    args   = parse_args()
    output = args.output or f"results_{args.judge}.xlsx"
    output_path = os.path.join(SCRIPT_DIR, output)

    print(f"Judge: {args.judge}")
    results = collect_results(args.judge)
    if not results:
        print(f"ERROR: No summary.json files found for judge '{args.judge}'", file=sys.stderr)
        sys.exit(1)
    print(f"Found {len(results)} model/trial(s)")

    if not args.no_fix:
        print("\nRunning fix_scores.py for each model...")
        run_fix_scores(args.judge, results)
        results = collect_results(args.judge)  # reload after fixes

    print(f"\nBuilding {output_path} ...")
    build_xlsx(results, args.judge, output_path)
    print(f"Done.  {len(results)} rows + leaderboard written.")


if __name__ == "__main__":
    main()
