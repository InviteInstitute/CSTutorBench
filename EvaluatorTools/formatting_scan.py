#!/usr/bin/env python3
"""
Scan a response for formatting violations.

Two tiers of output:
  Definite violations — semicolons, colons, em/en dashes, markdown headers,
                        bullet lists, numbered lists, code blocks, 3+ paragraphs
  Possible violations — hyphens that could be clause connectors or compound-word
                        hyphens; evaluator makes the final call

Usage:
  python EvaluatorTools/formatting_scan.py --text "Your response text here"
  python EvaluatorTools/formatting_scan.py --model gemma3_27b --trial 1 --ex 6
"""

import argparse
import os
import re
import sys

SCRIPT_DIR    = os.path.dirname(os.path.abspath(__file__))
BENCHMARK_DIR = os.path.dirname(SCRIPT_DIR)
RESPONSES_DIR = os.path.join(BENCHMARK_DIR, "Responses")

sys.path.insert(0, SCRIPT_DIR)
from conciseness_analyze import extract_response_text  # noqa: E402


# ---------------------------------------------------------------------------
# Core logic (importable by evaluate.py)
# ---------------------------------------------------------------------------

def _get_context(text, pos, window=50):
    lo   = max(0, pos - window)
    hi   = min(len(text), pos + window)
    snip = text[lo:hi].replace('\n', '↵')
    if lo > 0:         snip = "..." + snip
    if hi < len(text): snip = snip + "..."
    return snip


def scan_formatting(text: str) -> dict:
    """
    Returns:
    {
        "definite":        [{"type": str, "position": int, "context": str}, ...],
        "possible":        [{"type": str, "position": int, "context": str}, ...],
        "paragraph_count": int,
        "definite_count":  int,
        "possible_count":  int,
    }
    """
    definite = []
    possible = []

    # ── Character-level definite violations ──────────────────────────────────

    for m in re.finditer(r';', text):
        definite.append({"type": "SEMICOLON",
                         "position": m.start(),
                         "context": _get_context(text, m.start())})

    for m in re.finditer(r':', text):
        definite.append({"type": "COLON",
                         "position": m.start(),
                         "context": _get_context(text, m.start())})

    for m in re.finditer(r'[—–]', text):
        dash_type = "EM-DASH" if m.group() == '—' else "EN-DASH"
        definite.append({"type": dash_type,
                         "position": m.start(),
                         "context": _get_context(text, m.start())})

    # Code blocks: pair up ``` occurrences, report each pair as one flag
    tick_positions = [m.start() for m in re.finditer(r'```', text)]
    for i in range(0, len(tick_positions), 2):
        pos = tick_positions[i]
        definite.append({"type": "CODE BLOCK",
                         "position": pos,
                         "context": _get_context(text, pos)})

    # ── Line-level definite violations ───────────────────────────────────────

    pos = 0
    for line in text.split('\n'):
        stripped = line.lstrip()
        if re.match(r'#+\s', stripped):
            definite.append({"type": "HEADER",
                             "position": pos,
                             "context": line[:80]})
        elif re.match(r'[-*+] ', stripped):
            definite.append({"type": "BULLET",
                             "position": pos,
                             "context": line[:80]})
        elif re.match(r'\d+\. ', stripped):
            definite.append({"type": "NUMBERED LIST",
                             "position": pos,
                             "context": line[:80]})
        pos += len(line) + 1  # +1 for the stripped \n

    # ── Paragraph count ───────────────────────────────────────────────────────

    paragraphs  = [p.strip() for p in re.split(r'\n{2,}', text) if p.strip()]
    para_count  = len(paragraphs)
    if para_count >= 3:
        definite.append({"type": "3+ PARAGRAPHS",
                         "position": -1,
                         "context": f"{para_count} paragraphs detected"})

    # ── Possible violations: mid-sentence hyphen connector ───────────────────
    # Pattern: space before dash, space or newline after.
    # Skip if the dash is the first non-whitespace character on its line
    # (those are already caught as BULLET above).

    for m in re.finditer(r'(?<= )-(?=[ \n])', text):
        line_start    = text.rfind('\n', 0, m.start()) + 1
        before_on_line = text[line_start:m.start()]
        if before_on_line.strip() == '':
            continue  # line-starting bullet — already a BULLET definite flag
        possible.append({"type": "DASH",
                         "position": m.start(),
                         "context": _get_context(text, m.start())})

    # Sort by position; -1 (3+ PARAGRAPHS) goes last
    definite.sort(key=lambda x: x["position"] if x["position"] >= 0 else float('inf'))

    return {
        "definite":        definite,
        "possible":        possible,
        "paragraph_count": para_count,
        "definite_count":  len(definite),
        "possible_count":  len(possible),
    }


def format_scan_results(result: dict) -> str:
    lines = []

    d_count = result["definite_count"]
    lines.append(f"=== Definite violations ({d_count}) ===")
    if d_count == 0:
        lines.append("  (none)")
    else:
        for item in result["definite"]:
            if item["position"] == -1:
                lines.append(f"  [{item['type']}]  {item['context']}")
            else:
                lines.append(f"  [{item['type']:<14}]  \"{item['context']}\"")

    lines.append("")

    p_count = result["possible_count"]
    lines.append(f"=== Possible violations — may be hyphens ({p_count}) ===")
    if p_count == 0:
        lines.append("  (none)")
    else:
        for item in result["possible"]:
            lines.append(f"  [{item['type']:<14}]  \"{item['context']}\"")

    lines.append("")
    lines.append(f"Summary: {d_count} definite, {p_count} possible")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def fetch_from_file(model: str, trial: int, ex: int) -> str:
    path = os.path.join(RESPONSES_DIR, model, f"Trial{trial}", f"EX{ex}.txt")
    if not os.path.isfile(path):
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        sys.exit(1)
    return extract_response_text(path)


def main():
    parser = argparse.ArgumentParser(
        description="Scan a response for formatting violations."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--text",  type=str,
                       help="Response text passed directly.")
    group.add_argument("--model", type=str,
                       help="Model slug. Use with --trial and --ex.")
    parser.add_argument("--trial", type=int)
    parser.add_argument("--ex",    type=int)
    args = parser.parse_args()

    if args.model:
        if args.trial is None or args.ex is None:
            print("ERROR: --trial and --ex are required with --model.", file=sys.stderr)
            sys.exit(1)
        text = fetch_from_file(args.model, args.trial, args.ex)
    else:
        text = args.text

    result = scan_formatting(text)
    print(format_scan_results(result))


if __name__ == "__main__":
    main()
