#!/usr/bin/env python3
"""
Benchmark evaluator (all-at-once variant): scores all 8 rubric criteria in a single Ollama call per question.

Compared to evaluate.py (one call per criterion), this is faster and gives the judge full rubric context
at once. Output format is identical. Results are written to a separate "<judge>-aao" subfolder so both
variants can coexist for comparison.

Usage:
  python evaluate_all_at_once.py --model <response_model> --trial <N> --judge <judge_model> [--questions ...] [--host <url>]
  python evaluate_all_at_once.py --all-models --judge <judge_model> [--host <url>]

--questions selection rules:
  omitted             → all available questions
  --questions 5       → only EX5
  --questions 3 7     → EX3 through EX7 inclusive
  --questions 1 3 5 7 → exactly EX1, EX3, EX5, EX7
"""

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

BENCHMARK_JSONL = os.path.join(SCRIPT_DIR, "Dataset", "benchmark.jsonl")
RESPONSES_DIR = os.path.join(SCRIPT_DIR, "Responses")
EVALUATIONS_DIR = os.path.join(SCRIPT_DIR, "Evaluations")

sys.path.insert(0, os.path.join(SCRIPT_DIR, "EvaluatorTools"))
from conciseness_analyze import count_stats
from formatting_scan import scan_formatting, format_scan_results
from perf_tracker import update_performance

JUDGE_SYSTEM_PROMPT = (
    "You are an expert evaluator scoring AI tutoring responses. "
    "Score the response on ALL criteria listed. "
    "Reply ONLY with valid JSON where each key is a criterion name and the value has this shape: "
    '{"score": <0, 1, or 2>, "reasoning": "<2 or more sentences detailing your reasoning for your score>"}'
)


# ---------------------------------------------------------------------------
# Argument parsing
# ---------------------------------------------------------------------------

def parse_args():
    parser = argparse.ArgumentParser(description="Score benchmark responses using a single all-criteria Ollama call per question.")
    parser.add_argument("--model", default=None, help="Response model name (as stored in Responses/)")
    parser.add_argument("--trial", default=None, type=int, help="Trial number to evaluate (e.g. 1)")
    parser.add_argument("--judge", required=True, help="Ollama judge model name (e.g. phi4:latest)")
    parser.add_argument("--all-models", action="store_true", help="Evaluate all models and trials found in Responses/")
    parser.add_argument(
        "--exclude",
        nargs=2,
        action="append",
        metavar=("MODEL", "TRIAL"),
        help="Skip a model/trial pair in --all-models mode (repeatable): --exclude deepseek-r1_8b 1",
    )
    parser.add_argument(
        "--questions",
        nargs="+",
        type=int,
        metavar="N",
        help="Question IDs: single int, two ints (range), or 3+ ints (explicit list)",
    )
    parser.add_argument("--host", default="http://localhost:11434", help="Ollama base URL")
    return parser.parse_args()


def resolve_question_ids(questions_arg):
    if questions_arg is None:
        return None
    if len(questions_arg) == 1:
        return [f"EX{questions_arg[0]}"]
    if len(questions_arg) == 2:
        lo, hi = questions_arg
        return [f"EX{n}" for n in range(lo, hi + 1)]
    return [f"EX{n}" for n in questions_arg]


# ---------------------------------------------------------------------------
# Slug helper
# ---------------------------------------------------------------------------

def model_slug(model_name):
    return re.sub(r"[:/\\]", "_", model_name)


# ---------------------------------------------------------------------------
# Response file parsing
# ---------------------------------------------------------------------------

def extract_response_text(filepath):
    content = open(filepath, encoding="utf-8").read()
    match = re.search(r"\[RESPONSE\](.*?)\[/RESPONSE\]", content, re.DOTALL)
    if match:
        return match.group(1).strip()
    content = re.sub(r"^Time:.*\n?", "", content, flags=re.MULTILINE)
    content = re.sub(r"\[THINKING\].*?\[/THINKING\]", "", content, flags=re.DOTALL)
    return content.strip()


# ---------------------------------------------------------------------------
# Judge prompt construction (all criteria in one message)
# ---------------------------------------------------------------------------

def build_judge_message_all(entry, response_text):
    student_question = entry["student_question"]
    evaluator_notes = entry.get("evaluator_notes", "")

    criteria_sections = []
    for criterion_obj in entry["rubric"]:
        criterion = criterion_obj["criterion"]
        broad_desc = criterion_obj["broad_description"]
        entry_specific = criterion_obj.get("entry_specific")
        guide = criterion_obj["scoring_guide"]

        entry_specific_section = ""
        if entry_specific:
            entry_specific_section = f"\nAdditional context for this specific question:\n{entry_specific}\n"

        tool_output_section = ""
        if criterion == "conciseness":
            stats = count_stats(response_text)
            tool_output_section = f"\nResponse character count: {stats['characters']}\n"
        elif criterion == "formatting":
            scan_result = scan_formatting(response_text)
            tool_output_section = f"\nFormatting scan:\n{format_scan_results(scan_result)}\n"

        criteria_sections.append(
            f"### {criterion}\n{broad_desc}{entry_specific_section}{tool_output_section}\n"
            f"Scoring guide:\n"
            f"  2 points: {guide['2']}\n"
            f"  1 point:  {guide['1']}\n"
            f"  0 points: {guide['0']}\n"
        )

    criteria_block = "\n".join(criteria_sections)
    criterion_names = [c["criterion"] for c in entry["rubric"]]
    json_template = (
        "{" +
        ", ".join(f'"{c}": {{"score": 0/1/2, "reasoning": "..."}}' for c in criterion_names) +
        "}"
    )

    return (
        f"## Student Question\n{student_question}\n\n"
        f"## Evaluator Notes (background context — not shown to student)\n{evaluator_notes}\n\n"
        f"## Criteria\n\n{criteria_block}\n"
        f"## Response to Score\n{response_text}\n\n"
        f"Score the response on all {len(criterion_names)} criteria above. Reply with JSON only:\n{json_template}"
    )


# ---------------------------------------------------------------------------
# Ollama API call
# ---------------------------------------------------------------------------

def call_ollama(host, model, system_prompt, user_message):
    url = f"{host.rstrip('/')}/api/chat"
    body = {
        "model": model,
        "stream": False,
        "options": {"temperature": 0},
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
    }
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})

    try:
        with urllib.request.urlopen(req, timeout=300) as resp:
            raw = resp.read().decode("utf-8")
    except urllib.error.URLError as e:
        raise ConnectionError(f"Could not reach Ollama at {host}: {e.reason}") from e
    except urllib.error.HTTPError as e:
        body_text = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {e.code}: {body_text}") from e

    return json.loads(raw)


# ---------------------------------------------------------------------------
# Judge output parsing (all criteria at once)
# ---------------------------------------------------------------------------

CRITERION_ALIASES = {
    "concisenized": "conciseness",
    "concisness":   "conciseness",
    "consiseness":  "conciseness",
    "concisenness": "conciseness",
}


def normalize_criterion_key(key):
    return CRITERION_ALIASES.get(key.lower(), key)


def parse_judge_output_all(raw_content, criterion_names):
    """
    Parse all criteria from a single judge response.
    Returns dict: {criterion_name: (score_or_None, reasoning_str, thinking_str)}
    Missing or invalid criteria get (None, "PARSE_ERROR", "").
    """
    parsed = {}

    def extract_from_obj(obj):
        if not isinstance(obj, dict):
            return
        normalized = {normalize_criterion_key(k): v for k, v in obj.items()}
        for cname in criterion_names:
            if cname in parsed:
                continue
            cv = normalized.get(cname)
            if isinstance(cv, dict):
                score = cv.get("score")
                reasoning = cv.get("reasoning", "")
                thinking = cv.get("thinking", "")
                if score in (0, 1, 2):
                    parsed[cname] = (score, str(reasoning), str(thinking))

    # Attempt 1: direct JSON parse
    try:
        obj = json.loads(raw_content.strip())
        extract_from_obj(obj)
        if len(parsed) == len(criterion_names):
            return parsed
    except (json.JSONDecodeError, AttributeError):
        pass

    # Attempt 2: find outermost {...} and re-parse
    match = re.search(r'\{.*\}', raw_content, re.DOTALL)
    if match:
        try:
            obj = json.loads(match.group())
            extract_from_obj(obj)
        except json.JSONDecodeError:
            pass

    # Fill any still-missing criteria
    for cname in criterion_names:
        if cname not in parsed:
            parsed[cname] = (None, "PARSE_ERROR", "")

    return parsed


# ---------------------------------------------------------------------------
# Summary computation
# ---------------------------------------------------------------------------

def compute_summary(response_model, trial, judge_model, results):
    def pct(score, max_val):
        if max_val == 0:
            return None
        return round(score / max_val * 100, 2)

    overall_score = 0
    overall_max = 0
    by_criterion = {}
    by_question_type = {}
    by_bug_category = {}
    by_question = {}

    for r in results:
        qid = r["id"]
        qtype = r["question_type"]
        bcat = r["bug_category"]
        q_score = 0
        q_max = 0

        for c in r["criteria"]:
            crit = c["criterion"]
            score = c["score"]
            max_pts = c["max_points"]
            if crit not in by_criterion:
                by_criterion[crit] = {"total_score": 0, "max": 0}
            if score is not None:
                q_score += score
                q_max += max_pts
                overall_score += score
                overall_max += max_pts
                by_criterion[crit]["total_score"] += score
                by_criterion[crit]["max"] += max_pts

        if qtype not in by_question_type:
            by_question_type[qtype] = {"total_score": 0, "max_possible": 0, "count": 0}
        by_question_type[qtype]["total_score"] += q_score
        by_question_type[qtype]["max_possible"] += q_max
        by_question_type[qtype]["count"] += 1

        if bcat not in by_bug_category:
            by_bug_category[bcat] = {"total_score": 0, "max_possible": 0}
        by_bug_category[bcat]["total_score"] += q_score
        by_bug_category[bcat]["max_possible"] += q_max

        by_question[qid] = {
            "score": q_score,
            "max": q_max,
            "percent": pct(q_score, q_max),
            "question_type": qtype,
            "bug_category": bcat,
        }

    for v in by_criterion.values():
        v["percent"] = pct(v["total_score"], v["max"])
    for v in by_question_type.values():
        v["percent"] = pct(v["total_score"], v["max_possible"])
    for v in by_bug_category.values():
        v["percent"] = pct(v["total_score"], v["max_possible"])

    return {
        "response_model": response_model,
        "trial": trial,
        "judge_model": judge_model,
        "evaluated_at": datetime.now().isoformat(timespec="seconds"),
        "questions_evaluated": len(results),
        "questions_skipped": 0,
        "overall": {
            "total_score": overall_score,
            "max_possible": overall_max,
            "percent": pct(overall_score, overall_max),
        },
        "by_criterion": by_criterion,
        "by_question_type": by_question_type,
        "by_bug_category": by_bug_category,
        "by_question": by_question,
    }


# ---------------------------------------------------------------------------
# Console summary printer
# ---------------------------------------------------------------------------

def print_summary(summary):
    print("\n" + "=" * 60)
    print(f"  EVALUATION SUMMARY (all-at-once)")
    print(f"  Model:   {summary['response_model']}  Trial {summary['trial']}")
    print(f"  Judge:   {summary['judge_model']}")
    print(f"  Date:    {summary['evaluated_at']}")
    print("=" * 60)
    o = summary["overall"]
    print(f"  Overall: {o['total_score']}/{o['max_possible']}  ({o['percent']}%)")
    print(f"  Evaluated: {summary['questions_evaluated']} question(s)  Skipped: {summary['questions_skipped']}")

    print("\n  --- By Criterion ---")
    for crit, v in summary["by_criterion"].items():
        bar = _bar(v["percent"])
        print(f"  {crit:<28} {v['total_score']:>3}/{v['max']:<3}  {(v['percent'] or 0.0):>5.1f}%  {bar}")

    print("\n  --- By Question Type ---")
    for qtype, v in summary["by_question_type"].items():
        print(f"  {qtype:<24} {v['total_score']:>4}/{v['max_possible']:<4}  {(v['percent'] or 0.0):>5.1f}%  (n={v['count']})")

    print("\n  --- By Question ---")
    for qid, v in summary["by_question"].items():
        flag = "✓" if (v["percent"] or 0) >= 75 else "✗"
        print(f"  {flag} {qid:<5}  {v['score']:>2}/{v['max']:<2}  {(v['percent'] or 0):>5.1f}%  [{v['bug_category']}]")

    print("=" * 60)


def _bar(pct, width=10):
    if pct is None:
        return ""
    filled = round((pct / 100) * width)
    return "[" + "█" * filled + "░" * (width - filled) + "]"


# ---------------------------------------------------------------------------
# Model/trial discovery (for --all-models)
# ---------------------------------------------------------------------------

def discover_model_trials():
    pairs = []
    if not os.path.isdir(RESPONSES_DIR):
        return pairs
    for slug in sorted(os.listdir(RESPONSES_DIR)):
        slug_path = os.path.join(RESPONSES_DIR, slug)
        if not os.path.isdir(slug_path):
            continue
        for trial_dir in sorted(os.listdir(slug_path)):
            if not re.match(r"^Trial\d+$", trial_dir):
                continue
            trial_path = os.path.join(slug_path, trial_dir)
            has_responses = any(
                re.match(r"^EX\d+\.txt$", fname)
                for fname in os.listdir(trial_path)
                if os.path.isfile(os.path.join(trial_path, fname))
            )
            if has_responses:
                pairs.append((slug, int(trial_dir[5:])))
    return pairs


# ---------------------------------------------------------------------------
# Per-(model, trial) evaluation
# ---------------------------------------------------------------------------

def evaluate_one(model_name, trial_num, judge, host, all_entries, selected_ids):
    resp_slug = model_slug(model_name)
    judge_slug = model_slug(judge) + "-aao"
    trial_responses_dir = os.path.join(RESPONSES_DIR, resp_slug, f"Trial{trial_num}")
    eval_dir = os.path.join(EVALUATIONS_DIR, resp_slug, f"Trial{trial_num}", judge_slug)
    os.makedirs(eval_dir, exist_ok=True)

    entries = all_entries
    if selected_ids is not None:
        id_set = set(selected_ids)
        entries = [e for e in all_entries if e["id"] in id_set]
        missing = id_set - {e["id"] for e in entries}
        if missing:
            print(f"WARNING: IDs not found in benchmark: {sorted(missing)}", file=sys.stderr)

    if not entries:
        print(f"  No matching entries for {model_name} Trial{trial_num}. Skipping.")
        return None

    print(f"\nEvaluating: {model_name} Trial{trial_num} | Judge: {judge} (all-at-once) | Questions: {len(entries)}")
    print(f"Output: {eval_dir}")

    results = []
    skipped = 0
    calls_made = 0
    total_input_tokens = 0
    total_output_tokens = 0
    total_time_s = 0.0
    tps_samples = []

    for entry in entries:
        eid = entry["id"]
        response_file = os.path.join(trial_responses_dir, f"{eid}.txt")

        if not os.path.exists(response_file):
            print(f"  ✗ {eid} — SKIPPED: response file not found at {response_file}")
            skipped += 1
            continue

        response_text = extract_response_text(response_file)
        criterion_names = [c["criterion"] for c in entry["rubric"]]
        user_message = build_judge_message_all(entry, response_text)

        print(f"    [{datetime.now().strftime('%H:%M:%S')}] Calling judge for {eid} (all criteria)...", flush=True)

        native_thinking = ""
        try:
            result = call_ollama(host, judge, JUDGE_SYSTEM_PROMPT, user_message)
            print(f"    [{datetime.now().strftime('%H:%M:%S')}] Got response for {eid}", flush=True)
        except ConnectionError as e:
            all_scores = {cname: (None, f"CONNECTION_ERROR: {e}", "") for cname in criterion_names}
            print(f"    [{datetime.now().strftime('%H:%M:%S')}] {eid}: TIMEOUT/CONNECTION ERROR", flush=True)
        except RuntimeError as e:
            all_scores = {cname: (None, f"API_ERROR: {e}", "") for cname in criterion_names}
            print(f"    {eid}: ERROR")
        else:
            msg = result.get("message", {})
            raw_content = msg.get("content", "")
            native_thinking = msg.get("thinking", "")
            all_scores = parse_judge_output_all(raw_content, criterion_names)
            calls_made += 1
            total_input_tokens += result.get("prompt_eval_count", 0)
            total_output_tokens += result.get("eval_count", 0)
            total_time_s += result.get("total_duration", 0) / 1e9
            tps_samples.append((result.get("eval_count", 0), result.get("eval_duration", 0)))
            if any(score is None for score, _, _ in all_scores.values()):
                error_path = os.path.join(eval_dir, f"error-{eid}.txt")
                with open(error_path, "w", encoding="utf-8") as ef:
                    ef.write(raw_content)
                print(f"    Raw judge output saved to {error_path}")

        criteria_results = []
        entry_total = 0
        entry_max = 0
        thinking_sections = []

        for criterion_obj in entry["rubric"]:
            crit_name = criterion_obj["criterion"]
            max_pts = criterion_obj["max_points"]
            score, reasoning, thinking = all_scores[crit_name]

            criteria_results.append({
                "criterion": crit_name,
                "score": score,
                "max_points": max_pts,
                "reasoning": reasoning,
            })

            if thinking:
                thinking_sections.append(f"## {crit_name}\n{thinking}")

            score_display = str(score) if score is not None else "?"
            print(f"    {crit_name:<28} {score_display}/2  — {reasoning[:60]}")

            if score is not None:
                entry_total += score
                entry_max += max_pts

        if thinking_sections:
            thinking_path = os.path.join(eval_dir, f"{eid}-thinking.md")
            with open(thinking_path, "w", encoding="utf-8") as tf:
                tf.write("\n\n".join(thinking_sections) + "\n")
        elif native_thinking:
            thinking_path = os.path.join(eval_dir, f"{eid}-thinking.md")
            with open(thinking_path, "w", encoding="utf-8") as tf:
                tf.write(native_thinking + "\n")

        percent = round(entry_total / entry_max * 100, 2) if entry_max > 0 else None

        question_result = {
            "id": eid,
            "question_type": entry["question_type"],
            "bug_category": entry["bug_category"],
            "total_score": entry_total,
            "max_total_points": entry_max,
            "percent": percent,
            "criteria": criteria_results,
        }

        out_path = os.path.join(eval_dir, f"{eid}.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(question_result, f, indent=2)

        pct_str = f"{percent:.2f}%" if percent is not None else "n/a"
        print(f"  ✓ {eid} — {entry_total}/{entry_max} ({pct_str})")
        results.append(question_result)

    summary = compute_summary(model_name, trial_num, judge, results)
    summary["questions_skipped"] = skipped

    summary_path = os.path.join(eval_dir, "summary.json")
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print_summary(summary)
    print(f"\nSummary saved to {summary_path}")

    update_performance(
        judge, "all-at-once", model_name, trial_num,
        len(results), calls_made, total_input_tokens,
        total_output_tokens, total_time_s, tps_samples,
    )
    return summary


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    args = parse_args()

    if args.all_models and (args.model or args.trial is not None):
        print("ERROR: --all-models cannot be combined with --model or --trial", file=sys.stderr)
        sys.exit(1)
    if not args.all_models and (not args.model or args.trial is None):
        print("ERROR: --model and --trial are required unless --all-models is set", file=sys.stderr)
        sys.exit(1)

    all_entries = []
    with open(BENCHMARK_JSONL, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                all_entries.append(json.loads(line))

    try:
        req = urllib.request.Request(f"{args.host.rstrip('/')}/api/tags")
        with urllib.request.urlopen(req):
            pass
    except Exception as e:
        print(f"\nERROR: Cannot reach Ollama at {args.host}\n  {e}", file=sys.stderr)
        sys.exit(1)

    selected_ids = resolve_question_ids(args.questions)

    if args.all_models:
        pairs = discover_model_trials()
        if not pairs:
            print("ERROR: No model/trial pairs found in Responses/", file=sys.stderr)
            sys.exit(1)
        if args.exclude:
            excluded = {(m, int(t)) for m, t in args.exclude}
            pairs = [(s, n) for s, n in pairs if (s, n) not in excluded]
            print(f"Excluding: {sorted(excluded)}")
        print(f"Discovered {len(pairs)} model/trial pair(s) to evaluate.")
        for slug, trial_num in pairs:
            evaluate_one(slug, trial_num, args.judge, args.host, all_entries, selected_ids)
    else:
        evaluate_one(args.model, args.trial, args.judge, args.host, all_entries, selected_ids)


if __name__ == "__main__":
    main()
