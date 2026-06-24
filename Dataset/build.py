#!/usr/bin/env python3
"""
Assembles benchmark.jsonl from YAML source files.

Sources:
  rubric_template.yaml   — shared broad_description + scoring_guide for all criteria
  EX*/question.yaml      — one per question: unique fields + entry_specific overrides

Output:
  benchmark.jsonl        — one JSON object per line (consumed by all benchmark scripts)

Usage:
  python Dataset/build.py
  # or from inside Dataset/:
  python build.py
"""

import json
import os
import re
import sys

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML is required.  Install with:")
    print("  pip install pyyaml --break-system-packages")
    sys.exit(1)

SCRIPT_DIR    = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_FILE = os.path.join(SCRIPT_DIR, "rubric_template.yaml")
OUTPUT_FILE   = os.path.join(SCRIPT_DIR, "benchmark.jsonl")

UNIVERSAL_ORDER = [
    "conciseness", "vocabulary", "accuracy", "formatting",
    "tone", "actionability", "targetedness",
]

TYPE_SPECIFIC_MAP = {
    "debugging":           "hint_not_solution",
    "debugging_iterative": "acknowledges_progression",
    "conceptual":          "conceptual_clarity",
    "optimization":        "builds_on_success",
}


def load_template():
    with open(TEMPLATE_FILE, encoding="utf-8") as f:
        return yaml.safe_load(f)


def build():
    template = load_template()

    # Collect EX* dirs that contain a question.yaml, sorted numerically
    dirs = sorted(
        [
            d for d in os.listdir(SCRIPT_DIR)
            if re.match(r"^EX\d+$", d)
            and os.path.isfile(os.path.join(SCRIPT_DIR, d, "question.yaml"))
        ],
        key=lambda d: int(d[2:]),
    )

    if not dirs:
        print("ERROR: No EX*/question.yaml files found.", file=sys.stderr)
        sys.exit(1)

    entries = []

    for d in dirs:
        q_path = os.path.join(SCRIPT_DIR, d, "question.yaml")
        with open(q_path, encoding="utf-8") as f:
            q = yaml.safe_load(f)

        entry_specific = q.get("entry_specific") or {}
        type_specific_name = TYPE_SPECIFIC_MAP[q["question_type"]]

        scoring_guide_overrides = q.get("scoring_guide_overrides") or {}

        rubric = []

        # 7 universal criteria
        for cname in UNIVERSAL_ORDER:
            t = template["universal"][cname]
            type_override = t.get("by_question_type", {}).get(q["question_type"])
            bd = type_override["broad_description"] if type_override else t["broad_description"]
            sg = (
                scoring_guide_overrides.get(cname)
                or (type_override.get("scoring_guide") if type_override else None)
                or t["scoring_guide"]
            )
            rubric.append({
                "criterion": cname,
                "broad_description": str(bd).strip(),
                "entry_specific": str(entry_specific[cname]).strip() if cname in entry_specific else None,
                "max_points": t["max_points"],
                "scoring_guide": {str(k): str(v).strip() for k, v in sg.items()},
            })

        # 1 type-specific criterion
        t = template["type_specific"][type_specific_name]
        sg = scoring_guide_overrides.get(type_specific_name) or t["scoring_guide"]
        rubric.append({
            "criterion": type_specific_name,
            "broad_description": str(t["broad_description"]).strip(),
            "entry_specific": str(entry_specific[type_specific_name]).strip() if type_specific_name in entry_specific else None,
            "max_points": t["max_points"],
            "scoring_guide": {str(k): str(v).strip() for k, v in sg.items()},
        })

        entries.append({
            "id": q["id"],
            "version": q["version"],
            "question_type": q["question_type"],
            "bug_category": q["bug_category"],
            "assignment": q["assignment"],
            "student_question": str(q["student_question"]).strip(),
            "rubric": rubric,
            "max_total_points": sum(c["max_points"] for c in rubric),
            "evaluator_notes": str(q["evaluator_notes"]).strip(),
            "code_xml_paths": q["code_xml_paths"],
        })

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for entry in entries:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    print(f"Built {len(entries)} entries → benchmark.jsonl")


if __name__ == "__main__":
    build()
