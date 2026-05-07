#!/usr/bin/env python3
"""
Recalculates total_score and percent in every EX*.json from the criteria array,
then rebuilds summary.json — for all trials of a given model/judge pair.

Usage:
  python fix_scores.py --model <model_slug> --judge <judge_slug>

Examples:
  python fix_scores.py --model nemotron-3-super_120b --judge claude-sonnet-4-6
  python fix_scores.py --model gemma-4-31b-it       --judge claude-sonnet-4-6
"""

import argparse
import json
import os
import re
import sys
from datetime import datetime


SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
EVALUATIONS_DIR = os.path.join(SCRIPT_DIR, "Evaluations")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Fix total_score/percent in EX*.json files and rebuild summary.json."
    )
    parser.add_argument("--model", required=True, help="Model slug (folder name under Evaluations/)")
    parser.add_argument("--judge", required=True, help="Judge slug (e.g. claude-sonnet-4-6)")
    return parser.parse_args()


def fix_trial(judge_path, response_model, trial_num):
    ex_files = sorted(
        [f for f in os.listdir(judge_path) if re.match(r"^EX\d+\.json$", f)],
        key=lambda f: int(re.search(r"\d+", f).group()),
    )

    if not ex_files:
        print(f"  No EX*.json files found in {judge_path}")
        return

    by_criterion = {}
    by_question_type = {}
    by_bug_category = {}
    by_question = {}
    total_score_sum = 0
    questions_skipped = 0

    for ex_file in ex_files:
        ex_path = os.path.join(judge_path, ex_file)
        with open(ex_path, encoding="utf-8") as f:
            data = json.load(f)

        # Recalculate total from criteria
        criteria_sum = sum(c["score"] for c in data["criteria"])
        max_pts = data.get("max_total_points", 16)
        new_percent = round(criteria_sum / max_pts * 100, 2) if max_pts else 0

        old_total = data.get("total_score")
        changed = old_total != criteria_sum or data.get("percent") != new_percent

        data["total_score"] = criteria_sum
        data["percent"] = new_percent

        if changed:
            with open(ex_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
            marker = f"  ✓ fixed {ex_file}: total_score {old_total} → {criteria_sum} ({new_percent}%)"
        else:
            marker = f"  · ok    {ex_file}: {criteria_sum}/{max_pts} ({new_percent}%)"
        print(marker)

        # Accumulate summary stats
        total_score_sum += criteria_sum
        qtype = data["question_type"]
        bcat  = data["bug_category"]
        eid   = data["id"]

        for c in data["criteria"]:
            cname = c["criterion"]
            if cname not in by_criterion:
                by_criterion[cname] = {"total_score": 0, "max": 0}
            by_criterion[cname]["total_score"] += c["score"]
            by_criterion[cname]["max"]         += c["max_points"]

        if qtype not in by_question_type:
            by_question_type[qtype] = {"total_score": 0, "max_possible": 0, "count": 0}
        by_question_type[qtype]["total_score"]  += criteria_sum
        by_question_type[qtype]["max_possible"] += max_pts
        by_question_type[qtype]["count"]        += 1

        if bcat not in by_bug_category:
            by_bug_category[bcat] = {"total_score": 0, "max_possible": 0}
        by_bug_category[bcat]["total_score"]  += criteria_sum
        by_bug_category[bcat]["max_possible"] += max_pts

        by_question[eid] = {
            "score":         criteria_sum,
            "max":           max_pts,
            "percent":       new_percent,
            "question_type": qtype,
            "bug_category":  bcat,
        }

    questions_evaluated = len(ex_files)
    max_possible = questions_evaluated * 16
    overall_percent = round(total_score_sum / max_possible * 100, 2) if max_possible else 0

    # Compute per-group percents
    for v in by_criterion.values():
        v["percent"] = round(v["total_score"] / v["max"] * 100, 2) if v["max"] else 0
    for v in by_question_type.values():
        v["percent"] = round(v["total_score"] / v["max_possible"] * 100, 2) if v["max_possible"] else 0
    for v in by_bug_category.values():
        v["percent"] = round(v["total_score"] / v["max_possible"] * 100, 2) if v["max_possible"] else 0

    # Preserve fields from existing summary that we don't recompute
    summary_path = os.path.join(judge_path, "summary.json")
    old_summary = {}
    if os.path.exists(summary_path):
        with open(summary_path, encoding="utf-8") as f:
            old_summary = json.load(f)

    judge_slug = os.path.basename(judge_path)

    new_summary = {
        "response_model":     old_summary.get("response_model", response_model),
        "trial":              old_summary.get("trial", trial_num),
        "judge_model":        judge_slug,
        "evaluated_at":       old_summary.get("evaluated_at", datetime.now().strftime("%Y-%m-%dT%H:%M:%S")),
        "questions_evaluated": questions_evaluated,
        "questions_skipped":  old_summary.get("questions_skipped", questions_skipped),
        "overall": {
            "total_score": total_score_sum,
            "max_possible": max_possible,
            "percent": overall_percent,
        },
        "by_criterion":     by_criterion,
        "by_question_type": by_question_type,
        "by_bug_category":  by_bug_category,
        "by_question":      by_question,
    }

    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(new_summary, f, indent=2)

    print(f"  → summary: {total_score_sum}/{max_possible} ({overall_percent}%)\n")
    return total_score_sum, max_possible, overall_percent


def main():
    args = parse_args()

    model_path = os.path.join(EVALUATIONS_DIR, args.model)
    if not os.path.isdir(model_path):
        print(f"ERROR: Model directory not found: {model_path}", file=sys.stderr)
        sys.exit(1)

    trial_dirs = sorted(
        [d for d in os.listdir(model_path)
         if re.match(r"^Trial\d+$", d) and os.path.isdir(os.path.join(model_path, d))],
        key=lambda d: int(re.search(r"\d+", d).group()),
    )

    if not trial_dirs:
        print(f"ERROR: No Trial* directories found under {model_path}", file=sys.stderr)
        sys.exit(1)

    any_found = False
    for trial_dir in trial_dirs:
        trial_num  = int(re.search(r"\d+", trial_dir).group())
        judge_path = os.path.join(model_path, trial_dir, args.judge)

        if not os.path.isdir(judge_path):
            print(f"  Skipping {trial_dir} — no '{args.judge}' subdirectory")
            continue

        any_found = True
        print(f"=== {args.model} / {trial_dir} / {args.judge} ===")
        fix_trial(judge_path, args.model, trial_num)

    if not any_found:
        print(f"ERROR: No '{args.judge}' directories found under any trial for '{args.model}'", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
