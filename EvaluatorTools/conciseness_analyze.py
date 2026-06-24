#!/usr/bin/env python3
"""
Counts characters, words, and sentences in a response for use in conciseness evaluation.

Two modes:
  --text    Pass the response text directly (already extracted, no [RESPONSE] tags needed).
  --model / --trial / --ex
            Fetch the response from the Responses folder and extract it automatically.

Usage:
  python EvaluatorTools/conciseness_analyze.py --text "Your response text here"
  python EvaluatorTools/conciseness_analyze.py --model gemma3_27b --trial 1 --ex 6
"""

import argparse
import os
import re
import sys

BENCHMARK_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESPONSES_DIR = os.path.join(BENCHMARK_DIR, "Responses")


# ---------------------------------------------------------------------------
# Core logic (importable by evaluate.py)
# ---------------------------------------------------------------------------

def extract_response_text(filepath: str) -> str:
    """Mirror of evaluate.py extract_response_text — kept identical intentionally."""
    content = open(filepath, encoding="utf-8").read()
    match = re.search(r"\[RESPONSE\](.*?)\[/RESPONSE\]", content, re.DOTALL)
    if match:
        return match.group(1).strip()
    content = re.sub(r"^Time:.*\n?", "", content, flags=re.MULTILINE)
    content = re.sub(r"\[THINKING\].*?\[/THINKING\]", "", content, flags=re.DOTALL)
    return content.strip()


def count_stats(response_text: str) -> dict:
    """
    Return character, word, and approximate sentence counts for a response.
    Sentence count splits on .  !  ? and filters empty segments.
    """
    chars = len(response_text)
    words = len(response_text.split())
    sentences = [s.strip() for s in re.split(r"[.!?]+", response_text) if s.strip()]
    return {
        "characters": chars,
        "words": words,
        "sentences": len(sentences),
    }


def format_stats(stats: dict) -> str:
    return (
        f"Characters : {stats['characters']}\n"
        f"Words      : {stats['words']}\n"
        f"Sentences  : {stats['sentences']} (approximate)"
    )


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
        description="Count characters and length stats for a response."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--text",
        type=str,
        help="Response text passed directly (pre-extracted, no [RESPONSE] tags).",
    )
    group.add_argument(
        "--model",
        type=str,
        help="Model slug (e.g. gemma3_27b). Use with --trial and --ex.",
    )
    parser.add_argument("--trial", type=int, help="Trial number (required with --model).")
    parser.add_argument("--ex", type=int, help="EX question number (required with --model).")
    args = parser.parse_args()

    if args.model:
        if args.trial is None or args.ex is None:
            print("ERROR: --trial and --ex are required when using --model.", file=sys.stderr)
            sys.exit(1)
        text = fetch_from_file(args.model, args.trial, args.ex)
    else:
        text = args.text

    stats = count_stats(text)
    print(format_stats(stats))


if __name__ == "__main__":
    main()
