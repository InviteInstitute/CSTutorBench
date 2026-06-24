#!/usr/bin/env python3
"""
Generate an XLSX analysis of conciseness scores vs. character/word/sentence counts.

Usage:
  python HumanTools/conciseness_buckets.py --judge hybrid-claude-sonnet-4-6-v4
  python HumanTools/conciseness_buckets.py --judge hybrid-claude-sonnet-4-6-v4 --output my.xlsx
"""

import argparse
import json
import os
import re
import sys
from collections import defaultdict

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.utils import get_column_letter
except ImportError:
    print("ERROR: openpyxl is required.  pip install openpyxl", file=sys.stderr)
    sys.exit(1)

SCRIPT_DIR      = os.path.dirname(os.path.abspath(__file__))
BENCHMARK_DIR   = os.path.dirname(SCRIPT_DIR)
RESPONSES_DIR   = os.path.join(BENCHMARK_DIR, "Responses")
EVALUATIONS_DIR = os.path.join(BENCHMARK_DIR, "Evaluations")

sys.path.insert(0, os.path.join(BENCHMARK_DIR, "EvaluatorTools"))
from conciseness_analyze import count_stats, extract_response_text  # noqa: E402


# ---------------------------------------------------------------------------
# Bucket boundaries — edit these to adjust ranges
# ---------------------------------------------------------------------------

CHAR_BUCKETS = [0, 248, 301, 401, float("inf")] #5-5.5 chars per word
WORD_BUCKETS = [0, 46, 61, 81, float("inf")]
SENT_BUCKETS = [0, 3, 4, 5, float("inf")]

BUCKET_COLORS = ["D9EAD3", "FCE5CD", "FFF2CC", "CFE2F3"]  # green, orange, yellow, blue
SCORE_COLORS  = {2: "B6D7A8", 1: "FFE599", 0: "EA9999"}    # green, yellow, red

# ---------------------------------------------------------------------------
# Color palette constants
# ---------------------------------------------------------------------------

C_EX_HEADER_BG  = "2E4057"
C_EX_HEADER_FG  = "FFFFFF"
C_COL_HEADER_BG = "4A6FA5"
C_COL_HEADER_FG = "FFFFFF"
C_METRIC_BG     = "1B3A4B"
C_METRIC_FG     = "FFFFFF"


# ---------------------------------------------------------------------------
# openpyxl helpers
# ---------------------------------------------------------------------------

def _fill(hex_color):
    return PatternFill("solid", fgColor=hex_color)

def _font(bold=False, color="000000", size=11):
    return Font(bold=bold, color=color, size=size)

def _align(h="center", v="center", wrap=False):
    return Alignment(horizontal=h, vertical=v, wrap_text=wrap)


# ---------------------------------------------------------------------------
# Bucket helpers
# ---------------------------------------------------------------------------

def get_bucket_index(value, boundaries):
    for i in range(len(boundaries) - 1):
        if value < boundaries[i + 1]:
            return i
    return len(boundaries) - 2


def bucket_label(boundaries, i):
    lo = boundaries[i]
    hi = boundaries[i + 1]
    if lo == 0:
        return f"0-{int(hi) - 1}"
    if hi == float("inf"):
        return f"{int(lo)}+"
    if hi - lo == 1:
        return str(int(lo))
    return f"{int(lo)}-{int(hi) - 1}"


# ---------------------------------------------------------------------------
# Data collection
# ---------------------------------------------------------------------------

def collect_data(judge):
    rows = []
    skip = {"Icon", ".DS_Store", "review-analysis.md"}
    for model_slug in sorted(os.listdir(EVALUATIONS_DIR)):
        if model_slug in skip:
            continue
        model_path = os.path.join(EVALUATIONS_DIR, model_slug)
        if not os.path.isdir(model_path):
            continue
        trial_dirs = sorted(
            [d for d in os.listdir(model_path)
             if re.match(r"^Trial\d+$", d) and os.path.isdir(os.path.join(model_path, d))],
            key=lambda d: int(re.search(r"\d+", d).group()),
        )
        for trial_dir in trial_dirs:
            trial_num = int(re.search(r"\d+", trial_dir).group())
            judge_dir = os.path.join(model_path, trial_dir, judge)
            if not os.path.isdir(judge_dir):
                continue
            for fname in sorted(os.listdir(judge_dir)):
                m = re.match(r"^(EX(\d+))\.json$", fname)
                if not m:
                    continue
                ex_id  = m.group(1)
                ex_num = int(m.group(2))
                eval_path = os.path.join(judge_dir, fname)
                resp_path = os.path.join(RESPONSES_DIR, model_slug, trial_dir, f"{ex_id}.txt")
                if not os.path.isfile(resp_path):
                    continue
                with open(eval_path, encoding="utf-8") as f:
                    eval_data = json.load(f)
                score = next(
                    (c["score"] for c in eval_data.get("criteria", [])
                     if c["criterion"] == "conciseness"),
                    None,
                )
                if score is None:
                    continue
                text  = extract_response_text(resp_path)
                stats = count_stats(text)
                rows.append({
                    "model":       model_slug,
                    "trial":       trial_num,
                    "ex_id":       ex_id,
                    "ex_num":      ex_num,
                    "score":       score,
                    "chars":       stats["characters"],
                    "words":       stats["words"],
                    "sentences":   stats["sentences"],
                    "char_bucket": get_bucket_index(stats["characters"], CHAR_BUCKETS),
                    "word_bucket": get_bucket_index(stats["words"],      WORD_BUCKETS),
                    "sent_bucket": get_bucket_index(stats["sentences"],  SENT_BUCKETS),
                })
    return rows


# ---------------------------------------------------------------------------
# Sheet 1: Per EX
# ---------------------------------------------------------------------------

def build_per_ex_sheet(ws, rows):
    col_headers = ["Model", "Trial", "Score", "Chars", "Words", "Sentences"]
    by_ex = defaultdict(list)
    for row in rows:
        by_ex[row["ex_num"]].append(row)

    current_row = 1
    for ex_num in sorted(by_ex.keys()):
        section_rows = sorted(by_ex[ex_num], key=lambda r: r["words"])

        # EX header (merged A:F)
        ws.merge_cells(
            start_row=current_row, start_column=1,
            end_row=current_row, end_column=6,
        )
        cell = ws.cell(row=current_row, column=1, value=f"EX{ex_num}")
        cell.font      = _font(bold=True, color=C_EX_HEADER_FG, size=12)
        cell.fill      = _fill(C_EX_HEADER_BG)
        cell.alignment = _align(h="center")
        current_row += 1

        # Column headers
        for ci, hdr in enumerate(col_headers, 1):
            cell = ws.cell(row=current_row, column=ci, value=hdr)
            cell.font      = _font(bold=True, color=C_COL_HEADER_FG)
            cell.fill      = _fill(C_COL_HEADER_BG)
            cell.alignment = _align(wrap=True)
        current_row += 1

        # Data rows
        for r in section_rows:
            ws.cell(row=current_row, column=1, value=r["model"]).alignment = _align(h="left")
            ws.cell(row=current_row, column=2, value=r["trial"]).alignment = _align()

            sc = ws.cell(row=current_row, column=3, value=r["score"])
            sc.fill      = _fill(SCORE_COLORS[r["score"]])
            sc.alignment = _align()

            ch = ws.cell(row=current_row, column=4, value=r["chars"])
            ch.fill      = _fill(BUCKET_COLORS[r["char_bucket"]])
            ch.alignment = _align()

            wo = ws.cell(row=current_row, column=5, value=r["words"])
            wo.fill      = _fill(BUCKET_COLORS[r["word_bucket"]])
            wo.alignment = _align()

            se = ws.cell(row=current_row, column=6, value=r["sentences"])
            se.fill      = _fill(BUCKET_COLORS[r["sent_bucket"]])
            se.alignment = _align()

            current_row += 1

        current_row += 1  # blank gap between EX sections

    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 6
    ws.column_dimensions["C"].width = 8
    ws.column_dimensions["D"].width = 10
    ws.column_dimensions["E"].width = 10
    ws.column_dimensions["F"].width = 12
    ws.freeze_panes = "A3"


# ---------------------------------------------------------------------------
# Sheet 2: Distribution
# ---------------------------------------------------------------------------

def build_distribution_sheet(ws, rows):
    metrics = [
        ("CHARS",     "char_bucket", CHAR_BUCKETS),
        ("WORDS",     "word_bucket", WORD_BUCKETS),
        ("SENTENCES", "sent_bucket", SENT_BUCKETS),
    ]
    num_buckets = 4

    current_row = 1
    for metric_label, bucket_key, boundaries in metrics:
        # Metric header row
        cell = ws.cell(row=current_row, column=1, value=metric_label)
        cell.font      = _font(bold=True, color=C_METRIC_FG, size=12)
        cell.fill      = _fill(C_METRIC_BG)
        cell.alignment = _align(h="left")

        for bi in range(num_buckets):
            cell = ws.cell(row=current_row, column=2 + bi,
                           value=bucket_label(boundaries, bi))
            cell.font      = _font(bold=True, color=C_METRIC_FG)
            cell.fill      = _fill(BUCKET_COLORS[bi])
            cell.alignment = _align()
        current_row += 1

        # Score rows
        for score_val in [2, 1, 0]:
            hdr = ws.cell(row=current_row, column=1, value=f"Score {score_val}")
            hdr.font      = _font(bold=True, color="000000")
            hdr.fill      = _fill(SCORE_COLORS[score_val])
            hdr.alignment = _align(h="left")

            for bi in range(num_buckets):
                count = sum(
                    1 for r in rows
                    if r["score"] == score_val and r[bucket_key] == bi
                )
                cell = ws.cell(row=current_row, column=2 + bi, value=count)
                cell.fill      = _fill(BUCKET_COLORS[bi])
                cell.alignment = _align()
                if count > 0:
                    cell.font = _font(bold=True)
            current_row += 1

        current_row += 1  # blank gap between metric sections

    ws.column_dimensions["A"].width = 14
    for ci in range(2, 2 + num_buckets):
        ws.column_dimensions[get_column_letter(ci)].width = 12


# ---------------------------------------------------------------------------
# XLSX assembly
# ---------------------------------------------------------------------------

def build_xlsx(rows, output_path):
    wb = openpyxl.Workbook()

    ws1 = wb.active
    ws1.title = "Per EX"
    build_per_ex_sheet(ws1, rows)

    ws2 = wb.create_sheet(title="Distribution")
    build_distribution_sheet(ws2, rows)

    by_ex = defaultdict(list)
    for row in rows:
        by_ex[row["ex_num"]].append(row)
    for ex_num in sorted(by_ex.keys()):
        ws = wb.create_sheet(title=f"EX{ex_num} Dist")
        build_distribution_sheet(ws, by_ex[ex_num])

    wb.save(output_path)
    print(f"Saved → {output_path}")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args():
    p = argparse.ArgumentParser(
        description="Analyze conciseness scores vs. response length metrics."
    )
    p.add_argument(
        "--judge", required=True,
        help="Judge subfolder name (e.g. hybrid-claude-sonnet-4-6-v4)",
    )
    p.add_argument(
        "--output", default=None,
        help="Output filename (default: HumanTools/conciseness_analysis_<judge>.xlsx)",
    )
    return p.parse_args()


def main():
    args   = parse_args()
    output = args.output or os.path.join(
        SCRIPT_DIR, f"conciseness_analysis_{args.judge}.xlsx"
    )
    print(f"Judge: {args.judge}")
    rows = collect_data(args.judge)
    if not rows:
        print(f"ERROR: No data found for judge '{args.judge}'", file=sys.stderr)
        sys.exit(1)
    ex_set = set(r["ex_num"] for r in rows)
    print(f"Loaded {len(rows)} response/eval pairs across {len(ex_set)} EX numbers")
    print(f"Building {output} ...")
    build_xlsx(rows, output)
    print("Done.")


if __name__ == "__main__":
    main()
