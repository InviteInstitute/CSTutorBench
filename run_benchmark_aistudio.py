#!/usr/bin/env python3
"""
Benchmark runner: sends each benchmark entry to a Google AI Studio model and saves responses.

Usage:
  python run_benchmark_aistudio.py --model <model_name> [--questions ...] [--api-key <key>]

  --model:   AI Studio model ID (e.g. gemini-2.0-flash, gemma-3-27b-it)
  --api-key: AI Studio API key (or set AISTUDIO_API_KEY env variable)

--questions selection rules (same as run_benchmark.py):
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
import time
import urllib.error
import urllib.request


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

BENCHMARK_JSONL = os.path.join(SCRIPT_DIR, "Dataset", "benchmark.jsonl")
DATASET_DIR     = os.path.join(SCRIPT_DIR, "Dataset")
RESPONSES_DIR   = os.path.join(SCRIPT_DIR, "Responses")

SYSTEM_PROMPT_TEMPLATE = os.path.join(SCRIPT_DIR, "LLMUnifiedConfig", "SystemPrompt.txt")
REFERENCE_TABLE        = os.path.join(SCRIPT_DIR, "LLMUnifiedConfig", "VEXVRReferenceTable.txt")
ASSIGNMENTS_DIR        = os.path.join(SCRIPT_DIR, "LLMUnifiedConfig", "Assignments")

AISTUDIO_BASE = "https://generativelanguage.googleapis.com/v1beta/models"


# ---------------------------------------------------------------------------
# Argument parsing
# ---------------------------------------------------------------------------

def parse_args():
    parser = argparse.ArgumentParser(
        description="Run benchmark entries through a Google AI Studio model."
    )
    parser.add_argument("--model",   required=True, help="AI Studio model ID (e.g. gemini-2.0-flash)")
    parser.add_argument("--api-key", default=None,  help="AI Studio API key (or set AISTUDIO_API_KEY env var)")
    parser.add_argument(
        "--questions",
        nargs="+",
        type=int,
        metavar="N",
        help="Question IDs: single int, two ints (range), or 3+ ints (explicit list)",
    )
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
# System prompt assembly
# ---------------------------------------------------------------------------

_prompt_cache = {}

def build_system_prompt(assignment_name):
    if assignment_name in _prompt_cache:
        return _prompt_cache[assignment_name]
    assignment_path = os.path.join(ASSIGNMENTS_DIR, f"{assignment_name}.txt")
    try:
        template   = open(SYSTEM_PROMPT_TEMPLATE, encoding="utf-8").read()
        reference  = open(REFERENCE_TABLE,         encoding="utf-8").read()
        assignment = open(assignment_path,          encoding="utf-8").read()
    except FileNotFoundError as e:
        print(f"ERROR: Could not read LLMUnifiedConfig file: {e}", file=sys.stderr)
        sys.exit(1)
    prompt = template.replace("{VEX_VR_REFERENCE}", reference).replace("{CORAL_REEF}", assignment)
    _prompt_cache[assignment_name] = prompt
    return prompt


# ---------------------------------------------------------------------------
# User message construction
# ---------------------------------------------------------------------------

def build_user_message(entry):
    question = entry["student_question"]
    paths    = entry["code_xml_paths"]

    xml_contents = []
    for path in paths:
        full_path = os.path.join(DATASET_DIR, path)
        if not os.path.exists(full_path):
            raise FileNotFoundError(f"XML file not found: {full_path}")
        xml_contents.append(open(full_path, encoding="utf-8").read())

    if len(xml_contents) == 1:
        code_section = xml_contents[0]
    else:
        parts = [f"[Attempt {i}]\n{c}" for i, c in enumerate(xml_contents, 1)]
        code_section = "\n\n".join(parts)

    return f"{question}\n\n--- Code ---\n{code_section}"


# ---------------------------------------------------------------------------
# AI Studio API call (with rate-limit retry)
# ---------------------------------------------------------------------------

RETRY_WAIT_DEFAULT = 60   # seconds to wait on 429 if no Retry-After header
MAX_RETRIES        = 5


def call_aistudio(api_key, model_id, system_prompt, user_message):
    url = f"{AISTUDIO_BASE}/{model_id}:generateContent?key={api_key}"

    body = {
        "system_instruction": {
            "parts": [{"text": system_prompt}]
        },
        "contents": [
            {"role": "user", "parts": [{"text": user_message}]}
        ],
        "generationConfig": {
            "temperature": 0,
        },
    }

    data = json.dumps(body).encode("utf-8")

    for attempt in range(1, MAX_RETRIES + 1):
        req = urllib.request.Request(
            url, data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req) as resp:
                raw = resp.read().decode("utf-8")
            return json.loads(raw)

        except urllib.error.HTTPError as e:
            if e.code == 429:
                wait = int(e.headers.get("Retry-After", RETRY_WAIT_DEFAULT))
                print(f"    Rate limit hit — waiting {wait}s (attempt {attempt}/{MAX_RETRIES})...")
                time.sleep(wait)
                if attempt == MAX_RETRIES:
                    raise RuntimeError(f"Rate limit persisted after {MAX_RETRIES} retries.") from e
            else:
                body_text = e.read().decode("utf-8", errors="replace")
                raise RuntimeError(f"HTTP {e.code}: {body_text}") from e

        except urllib.error.URLError as e:
            raise ConnectionError(f"Could not reach AI Studio: {e.reason}") from e


def extract_parts(api_response):
    """
    Return (thinking_text, response_text) from a Gemini response.

    Thinking models return multiple parts: parts with "thought": true are
    internal reasoning; the remaining parts are the actual response.
    Non-thinking models return a single part with no "thought" key.
    """
    try:
        parts = api_response["candidates"][0]["content"]["parts"]
    except (KeyError, IndexError) as e:
        raise RuntimeError(f"Unexpected API response shape: {api_response}") from e

    thinking_parts = [p["text"] for p in parts if p.get("thought")]
    response_parts = [p["text"] for p in parts if not p.get("thought")]

    thinking_text = "\n\n".join(thinking_parts).strip()
    response_text = "\n\n".join(response_parts).strip()

    if not response_text:
        raise RuntimeError("API returned no response text (only thinking tokens or empty parts).")

    return thinking_text, response_text


# ---------------------------------------------------------------------------
# Response file formatting
# ---------------------------------------------------------------------------

def format_response_file(elapsed_s, thinking, response):
    lines = [f"Time: {elapsed_s:.2f}s"]
    if thinking:
        lines += ["", "[THINKING]", thinking, "[/THINKING]"]
    lines += ["", "[RESPONSE]", response, "[/RESPONSE]"]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Trial directory helpers
# ---------------------------------------------------------------------------

def model_slug(model_name):
    return re.sub(r"[:/\\]", "_", model_name)


def next_trial_dir(model_dir):
    os.makedirs(model_dir, exist_ok=True)
    existing = [
        d for d in os.listdir(model_dir)
        if re.match(r"^Trial\d+$", d) and os.path.isdir(os.path.join(model_dir, d))
    ]
    if not existing:
        return os.path.join(model_dir, "Trial1"), 1
    nums = [int(re.search(r"\d+", d).group()) for d in existing]
    n    = max(nums) + 1
    return os.path.join(model_dir, f"Trial{n}"), n


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    args = parse_args()

    api_key = args.api_key or os.environ.get("AISTUDIO_API_KEY")
    if not api_key:
        print(
            "ERROR: No API key provided. Pass --api-key or set AISTUDIO_API_KEY.",
            file=sys.stderr,
        )
        sys.exit(1)

    selected_ids = resolve_question_ids(args.questions)

    # Load benchmark entries
    entries = []
    with open(BENCHMARK_JSONL, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                entries.append(json.loads(line))

    if selected_ids is not None:
        id_set  = set(selected_ids)
        entries = [e for e in entries if e["id"] in id_set]
        missing = id_set - {e["id"] for e in entries}
        if missing:
            print(f"WARNING: IDs not found in benchmark: {sorted(missing)}", file=sys.stderr)

    if not entries:
        print("No matching entries found. Exiting.", file=sys.stderr)
        sys.exit(1)

    # Verify API key
    try:
        req = urllib.request.Request(
            f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
        )
        with urllib.request.urlopen(req):
            pass
    except urllib.error.HTTPError as e:
        body_text = e.read().decode("utf-8", errors="replace")
        print(f"\nERROR: AI Studio API key check failed (HTTP {e.code}):\n  {body_text}", file=sys.stderr)
        sys.exit(1)
    except urllib.error.URLError as e:
        print(f"\nERROR: Cannot reach AI Studio: {e.reason}", file=sys.stderr)
        sys.exit(1)

    slug      = model_slug(args.model)
    model_dir = os.path.join(RESPONSES_DIR, slug)
    trial_dir, trial_num = next_trial_dir(model_dir)
    os.makedirs(trial_dir, exist_ok=True)

    print(f"Model: {args.model} | Trial: {trial_num} | Questions: {len(entries)}")
    print(f"Output: {trial_dir}")

    # Save system prompt snapshot for reproducibility
    prompt_snap = build_system_prompt(entries[0].get("assignment", "CoralReefRescue"))
    with open(os.path.join(trial_dir, "system_prompt.txt"), "w", encoding="utf-8") as f:
        f.write(prompt_snap)

    total_time = 0.0
    saved      = 0

    for entry in entries:
        eid      = entry["id"]
        out_path = os.path.join(trial_dir, f"{eid}.txt")

        # Build system prompt for this entry's assignment
        system_prompt = build_system_prompt(entry.get("assignment", "CoralReefRescue"))

        try:
            user_message = build_user_message(entry)
        except FileNotFoundError as e:
            print(f"  ✗ {eid} — SKIPPED: {e}")
            continue

        json_path = os.path.join(trial_dir, f"{eid}.json")

        t0 = time.monotonic()
        try:
            api_response            = call_aistudio(api_key, args.model, system_prompt, user_message)
            thinking_text, response_text = extract_parts(api_response)
        except ConnectionError as e:
            print(f"\nERROR: {e}", file=sys.stderr)
            sys.exit(1)
        except RuntimeError as e:
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(f"ERROR: {e}\n")
            print(f"  ✗ {eid} — API error (saved): {e}")
            continue

        elapsed_s   = time.monotonic() - t0
        total_time += elapsed_s

        # Save formatted .txt
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(format_response_file(elapsed_s, thinking_text, response_text))

        # Save raw API JSON
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(api_response, f, indent=2)

        saved += 1
        think_note = " (with thinking)" if thinking_text else ""
        print(f"  ✓ {eid} ({elapsed_s:.2f}s){think_note}")

    print(f"\nDone. {saved}/{len(entries)} response(s) saved to {trial_dir}")
    print(f"Total time: {total_time:.1f}s")


if __name__ == "__main__":
    main()
