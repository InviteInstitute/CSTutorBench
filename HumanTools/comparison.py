#!/usr/bin/env python3
"""
Generate an XLSX comparison of two evaluator runs side-by-side.

Each sheet shows Primary score, Secondary score, Net (primary − secondary),
and Abs (sum of |primary − secondary|) per criterion.

Primary controls inclusion: if primary has no data for a given EX or model/trial,
that entry is excluded entirely.

Usage:
  python HumanTools/comparison.py --primary <judge1> --secondary <judge2>
  python HumanTools/comparison.py --primary <judge1> --secondary <judge2> --output my.xlsx
"""

import argparse
import json
import os
import re
import sys

try:
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment
except ImportError:
    print("ERROR: openpyxl is required.  pip install openpyxl", file=sys.stderr)
    sys.exit(1)

SCRIPT_DIR      = os.path.dirname(os.path.abspath(__file__))
BENCHMARK_DIR   = os.path.dirname(SCRIPT_DIR)
EVALUATIONS_DIR = os.path.join(BENCHMARK_DIR, "Evaluations")

UNIVERSAL_CRITERIA = [
    "conciseness", "vocabulary", "accuracy", "formatting",
    "tone", "actionability", "targetedness",
]
TYPE_SPECIFIC_CRITERIA = [
    "hint_not_solution", "acknowledges_progression",
    "conceptual_clarity", "builds_on_success",
]
SKIP_NAMES = {"Icon", ".DS_Store", "review-analysis.md"}

# Colour palette
C_TITLE_BG     = "2E4057"
C_TITLE_FG     = "FFFFFF"
C_SECTION_BG   = "4A6FA5"
C_SECTION_FG   = "FFFFFF"
C_COL_HDR_BG   = "2E4057"
C_COL_HDR_FG   = "FFFFFF"
C_PRIMARY_BG   = "DCE9F5"
C_SECONDARY_BG = "FFF0DC"
C_NET_POS_BG   = "D4EDDA"
C_NET_NEG_BG   = "F8D7DA"
C_ABS_BG       = "FFF9C4"
C_TOTAL_CRIT   = "1B3A4B"
C_TOTAL_PRI    = "C5D8E8"
C_TOTAL_SEC    = "FFE0B2"
C_ALT_BG       = "F7F7F7"
NCOLS          = 5


# ── openpyxl helpers ───────────────────────────────────────────────────────────

def _fill(hex_color):
    return PatternFill("solid", fgColor=hex_color)

def _font(bold=False, color="000000", size=11):
    return Font(bold=bold, color=color, size=size)

def _align(h="center", v="center", wrap=False):
    return Alignment(horizontal=h, vertical=v, wrap_text=wrap)


# ── CLI ────────────────────────────────────────────────────────────────────────

def parse_args():
    p = argparse.ArgumentParser(description="Compare two evaluator runs side-by-side in XLSX.")
    p.add_argument("--primary",   required=True, help="Primary evaluator subfolder name")
    p.add_argument("--secondary", required=True, help="Secondary evaluator subfolder name")
    p.add_argument("--output", default=None,
                   help="Output filename (default: HumanTools/comparison_<pri>_vs_<sec>.xlsx)")
    return p.parse_args()


# ── Data loading ───────────────────────────────────────────────────────────────

def build_criteria_map(ex_data):
    if ex_data is None:
        return None
    return {c["criterion"]: c["score"] for c in ex_data.get("criteria", [])}


def collect_data(primary, secondary):
    """
    Returns:
      combos      — sorted list of (model_slug, trial_num); primary-controlled
      ex_ids      — sorted list of EX IDs (numerically) found under primary
      data        — dict {(model, trial, eid): {"primary": {crit:score}, "secondary": map|None}}
      ex_criteria — dict {eid: [criterion names in rubric order, from primary]}
    """
    data = {}
    combos_set = set()
    ex_criteria = {}

    for model_slug in sorted(os.listdir(EVALUATIONS_DIR)):
        if model_slug in SKIP_NAMES:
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
            primary_dir = os.path.join(model_path, trial_dir, primary)
            if not os.path.isdir(primary_dir):
                continue

            ex_files = sorted(
                [f for f in os.listdir(primary_dir) if re.match(r"^EX\d+\.json$", f)],
                key=lambda f: int(re.search(r"\d+", f).group()),
            )
            if not ex_files:
                continue

            combos_set.add((model_slug, trial_num))

            for fname in ex_files:
                eid = fname[:-5]

                with open(os.path.join(primary_dir, fname), encoding="utf-8") as f:
                    p_raw = json.load(f)

                sec_path = os.path.join(model_path, trial_dir, secondary, fname)
                s_raw = None
                if os.path.exists(sec_path):
                    with open(sec_path, encoding="utf-8") as f:
                        s_raw = json.load(f)

                data[(model_slug, trial_num, eid)] = {
                    "primary":   build_criteria_map(p_raw),
                    "secondary": build_criteria_map(s_raw),
                }

                if eid not in ex_criteria and p_raw:
                    ex_criteria[eid] = [c["criterion"] for c in p_raw.get("criteria", [])]

    combos = sorted(combos_set, key=lambda x: (x[0], x[1]))
    ex_ids = sorted({eid for (_, _, eid) in data}, key=lambda eid: int(eid[2:]))
    return combos, ex_ids, data, ex_criteria


# ── Criteria ordering ──────────────────────────────────────────────────────────

def ordered_criteria(crits_seen):
    result = [c for c in UNIVERSAL_CRITERIA if c in crits_seen]
    for c in TYPE_SPECIFIC_CRITERIA:
        if c in crits_seen:
            result.append(c)
    return result


def criteria_for_ex(eid, ex_criteria):
    return ordered_criteria(set(ex_criteria.get(eid, [])))


def criteria_for_summary(ex_criteria):
    all_seen = set()
    for crits in ex_criteria.values():
        all_seen.update(crits)
    return ordered_criteria(all_seen)


# ── Stats computation ──────────────────────────────────────────────────────────

def compute_stats(criteria, keys, data):
    """
    Aggregate per-criterion stats over a collection of data keys.

    Primary sum: counts all entries where primary score is non-None.
    Secondary / Net / Abs: only counted where BOTH primary and secondary are non-None.

    Returns list of (crit, p_sum, s_sum, net, abs_val) rows, followed by a TOTAL row.
    Any value is None when no data was available for that column.
    """
    p_sums   = {c: 0 for c in criteria}
    s_sums   = {c: 0 for c in criteria}
    n_sums   = {c: 0 for c in criteria}
    a_sums   = {c: 0 for c in criteria}
    p_seen   = {c: False for c in criteria}
    b_seen   = {c: False for c in criteria}

    for key in keys:
        entry = data.get(key)
        if not entry:
            continue
        p_map = entry["primary"]  or {}
        s_map = entry["secondary"] or {}
        for crit in criteria:
            p = p_map.get(crit)
            s = s_map.get(crit)
            if p is not None:
                p_sums[crit] += p
                p_seen[crit]  = True
            if p is not None and s is not None:
                s_sums[crit] += s
                n_sums[crit] += p - s
                a_sums[crit] += abs(p - s)
                b_seen[crit]  = True

    rows = []
    t_p = t_s = t_n = t_a = 0
    any_p = any_b = False

    for crit in criteria:
        p = p_sums[crit] if p_seen[crit] else None
        s = s_sums[crit] if b_seen[crit]  else None
        n = n_sums[crit] if b_seen[crit]  else None
        a = a_sums[crit] if b_seen[crit]  else None
        rows.append((crit, p, s, n, a))
        if p is not None: t_p += p; any_p = True
        if s is not None: t_s += s; any_b = True
        if n is not None: t_n += n
        if a is not None: t_a += a

    rows.append(("TOTAL",
                 t_p if any_p else None,
                 t_s if any_b else None,
                 t_n if any_b else None,
                 t_a if any_b else None))
    return rows


# ── Sheet writing ──────────────────────────────────────────────────────────────

def write_title(ws, row, text):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=NCOLS)
    cell = ws.cell(row=row, column=1, value=text)
    cell.font      = _font(bold=True, color=C_TITLE_FG, size=13)
    cell.fill      = _fill(C_TITLE_BG)
    cell.alignment = _align(h="left")
    return row + 1


def write_section_hdr(ws, row, text):
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=NCOLS)
    cell = ws.cell(row=row, column=1, value=text)
    cell.font      = _font(bold=True, color=C_SECTION_FG, size=11)
    cell.fill      = _fill(C_SECTION_BG)
    cell.alignment = _align(h="left")
    return row + 1


def write_col_hdrs(ws, row):
    for ci, label in enumerate(["Criterion", "Primary", "Secondary", "Net", "Abs"], 1):
        cell = ws.cell(row=row, column=ci, value=label)
        cell.font      = _font(bold=True, color=C_COL_HDR_FG)
        cell.fill      = _fill(C_COL_HDR_BG)
        cell.alignment = _align(h="left" if ci == 1 else "center")
    return row + 1


def fmt_net(val):
    if val is None:
        return None
    return f"+{val}" if val > 0 else str(val)


def write_rows(ws, start_row, stat_rows):
    for i, (crit, p, s, n, a) in enumerate(stat_rows):
        row       = start_row + i
        is_total  = (crit == "TOTAL")
        alt       = (i % 2 == 1) and not is_total

        label = "TOTAL" if is_total else crit.replace("_", " ").title()

        c1 = ws.cell(row=row, column=1, value=label)
        c1.font      = _font(bold=is_total,
                             color=C_TITLE_FG if is_total else "000000")
        c1.fill      = _fill(C_TOTAL_CRIT if is_total else (C_ALT_BG if alt else "FFFFFF"))
        c1.alignment = _align(h="left")

        c2 = ws.cell(row=row, column=2, value=p)
        c2.font      = _font(bold=is_total)
        c2.fill      = _fill(C_TOTAL_PRI if is_total else C_PRIMARY_BG)
        c2.alignment = _align()

        c3 = ws.cell(row=row, column=3, value=s)
        c3.font      = _font(bold=is_total)
        c3.fill      = _fill(C_TOTAL_SEC if is_total else C_SECONDARY_BG)
        c3.alignment = _align()

        net_str = fmt_net(n)
        c4 = ws.cell(row=row, column=4, value=net_str)
        c4.font      = _font(bold=is_total)
        c4.fill      = _fill(
            C_NET_POS_BG if n is not None and n > 0 else
            C_NET_NEG_BG if n is not None and n < 0 else
            "FFFFFF"
        )
        c4.alignment = _align()

        c5 = ws.cell(row=row, column=5, value=a)
        c5.font      = _font(bold=is_total)
        c5.fill      = _fill(C_ABS_BG)
        c5.alignment = _align()

    return start_row + len(stat_rows)


def apply_col_widths(ws):
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 12
    ws.column_dimensions["C"].width = 12
    ws.column_dimensions["D"].width = 12
    ws.column_dimensions["E"].width = 12


# ── Sheet assembly ─────────────────────────────────────────────────────────────

def build_sheet(ws, title_text, criteria, combos, data, eid_filter=None):
    """
    eid_filter: a specific EX ID for per-EX sheets; None for the Summary sheet.
    """
    combos_set = set(combos)

    def keys_for_combo(model, trial):
        if eid_filter is not None:
            k = (model, trial, eid_filter)
            return [k] if k in data else []
        return [(m, t, e) for (m, t, e) in data if m == model and t == trial]

    def all_keys():
        if eid_filter is not None:
            return [(m, t, eid_filter) for (m, t) in combos if (m, t, eid_filter) in data]
        return [(m, t, e) for (m, t, e) in data if (m, t) in combos_set]

    n_with_data = sum(1 for (m, t) in combos if keys_for_combo(m, t))

    row = 1
    row = write_title(ws, row, title_text)
    row += 1  # blank

    row = write_section_hdr(ws, row, f"Combined — {n_with_data} model/trial combo(s)")
    row = write_col_hdrs(ws, row)
    row = write_rows(ws, row, compute_stats(criteria, all_keys(), data))
    row += 1  # blank

    for (model, trial) in combos:
        ks = keys_for_combo(model, trial)
        if not ks:
            continue
        row = write_section_hdr(ws, row, f"{model} — Trial {trial}")
        row = write_col_hdrs(ws, row)
        row = write_rows(ws, row, compute_stats(criteria, ks, data))
        row += 1  # blank

    apply_col_widths(ws)
    ws.freeze_panes = "B4"


# ── Main ───────────────────────────────────────────────────────────────────────

def main():
    args = parse_args()
    output = args.output or os.path.join(
        SCRIPT_DIR, f"comparison_{args.primary}_vs_{args.secondary}.xlsx"
    )

    print(f"Primary:   {args.primary}")
    print(f"Secondary: {args.secondary}")

    combos, ex_ids, data, ex_criteria = collect_data(args.primary, args.secondary)

    if not combos:
        print(f"ERROR: No primary data found for '{args.primary}'", file=sys.stderr)
        sys.exit(1)

    print(f"Found {len(combos)} model/trial combo(s), {len(ex_ids)} EX(s)")
    sec_count = sum(1 for v in data.values() if v["secondary"] is not None)
    print(f"Secondary coverage: {sec_count}/{len(data)} entries")

    wb = openpyxl.Workbook()

    ws = wb.active
    ws.title = "Summary"
    build_sheet(
        ws,
        f"Summary: {args.primary} vs {args.secondary}",
        criteria_for_summary(ex_criteria),
        combos, data,
        eid_filter=None,
    )
    print("  Built Summary")

    for eid in ex_ids:
        ws = wb.create_sheet(title=eid)
        build_sheet(
            ws,
            f"{eid} Comparison: {args.primary} vs {args.secondary}",
            criteria_for_ex(eid, ex_criteria),
            combos, data,
            eid_filter=eid,
        )
        print(f"  Built {eid}")

    wb.save(output)
    print(f"\nSaved → {output}")


if __name__ == "__main__":
    main()
