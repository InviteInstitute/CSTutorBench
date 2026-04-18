#!/usr/bin/env python3
"""
Question Builder server — serves the authoring UI and handles API calls.

Usage:
  python question_builder/server.py          # default port 8765
  python question_builder/server.py --port 9000

Endpoints:
  GET  /                  → index.html
  GET  /blocks.js         → Blockly block definitions
  GET  /VEXBlockly.xml    → Blockly toolbox definition
  GET  /api/config        → {"next_id": "EX18", "system_prompt": "..."}
  GET  /api/assignments   → {"assignments": ["CoralReefRescue", ...]}
  POST /api/test          → proxy to Ollama, return response
  POST /api/save          → write question.yaml + XML, run build.py
"""

import argparse
import http.server
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

try:
    import yaml
except ImportError:
    print("ERROR: PyYAML is required.  Install with:")
    print("  pip install pyyaml --break-system-packages")
    sys.exit(1)

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

TOOL_DIR      = os.path.dirname(os.path.abspath(__file__))
BENCHMARK_DIR = os.path.dirname(TOOL_DIR)
DATASET_DIR   = os.path.join(BENCHMARK_DIR, "Dataset")
BUILD_SCRIPT  = os.path.join(DATASET_DIR, "build.py")

SYSTEM_PROMPT_TEMPLATE = os.path.join(BENCHMARK_DIR, "LLMUnifiedConfig", "SystemPrompt.txt")
REFERENCE_TABLE        = os.path.join(BENCHMARK_DIR, "LLMUnifiedConfig", "VEXVRReferenceTable.txt")
ASSIGNMENTS_DIR        = os.path.join(BENCHMARK_DIR, "LLMUnifiedConfig", "Assignments")

OLLAMA_BASE = "http://localhost:11434"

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

# ---------------------------------------------------------------------------
# YAML helpers (match existing question.yaml style: >- folded block scalars)
# ---------------------------------------------------------------------------

class _Folded(str):
    pass

def _folded_representer(dumper, data):
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style=">")

yaml.add_representer(_Folded, _folded_representer)

def _fold(text):
    """Wrap a string as a folded block scalar if it's non-trivial."""
    s = str(text).strip()
    return _Folded(s) if s else s

# ---------------------------------------------------------------------------
# Business logic helpers
# ---------------------------------------------------------------------------

def next_ex_id():
    """Return the next available EX id string, e.g. 'EX18'."""
    if not os.path.isdir(DATASET_DIR):
        return "EX1"
    nums = [
        int(d[2:]) for d in os.listdir(DATASET_DIR)
        if re.match(r"^EX\d+$", d) and os.path.isdir(os.path.join(DATASET_DIR, d))
    ]
    return f"EX{max(nums) + 1}" if nums else "EX1"


def list_assignments():
    """Return sorted list of assignment names (filenames without .txt)."""
    return sorted(
        os.path.splitext(f)[0]
        for f in os.listdir(ASSIGNMENTS_DIR)
        if f.endswith(".txt")
    )


def build_system_prompt(assignment_name):
    assignment_path = os.path.join(ASSIGNMENTS_DIR, f"{assignment_name}.txt")
    template   = open(SYSTEM_PROMPT_TEMPLATE, encoding="utf-8").read()
    reference  = open(REFERENCE_TABLE,         encoding="utf-8").read()
    assignment = open(assignment_path,          encoding="utf-8").read()
    return template.replace("{VEX_VR_REFERENCE}", reference).replace("{CORAL_REEF}", assignment)


def build_user_message(student_question, xml_blocks):
    if len(xml_blocks) == 1:
        code_section = xml_blocks[0]
    else:
        parts = [f"[Attempt {i}]\n{x}" for i, x in enumerate(xml_blocks, 1)]
        code_section = "\n\n".join(parts)
    return f"{student_question}\n\n--- Code ---\n{code_section}"


def call_ollama(model, system_prompt, user_message, think="default"):
    url  = f"{OLLAMA_BASE}/api/chat"
    body = {
        "model":  model,
        "stream": False,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_message},
        ],
    }
    if think == "disabled":
        body["think"] = False
    # "default" → omit key entirely so Ollama uses the model's own default

    data = json.dumps(body).encode("utf-8")
    req  = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))


def save_question(payload):
    """
    Write Dataset/EX{N}/ directory with XML file(s) and question.yaml.
    Returns (saved_dir, build_output).
    """
    next_id    = payload["next_id"]        # e.g. "EX18"
    ex_num     = next_id[2:]               # "18"
    xml_blocks = payload["xml_blocks"]     # list of XML strings
    q_type     = payload["question_type"]
    entry_dir  = os.path.join(DATASET_DIR, next_id)
    os.makedirs(entry_dir, exist_ok=True)

    # Write XML file(s)
    if len(xml_blocks) == 1:
        xml_filenames = ["VEX.xml"]
    else:
        xml_filenames = [f"attempt{i}.xml" for i in range(1, len(xml_blocks) + 1)]

    for fname, xml_text in zip(xml_filenames, xml_blocks):
        fpath = os.path.join(entry_dir, fname)
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(xml_text)

    code_xml_paths = [f"{next_id}/{fname}" for fname in xml_filenames]

    # Build entry_specific (only non-empty criteria)
    raw_entry_specific = payload.get("entry_specific") or {}
    entry_specific = {k: _fold(v) for k, v in raw_entry_specific.items() if v and str(v).strip()}

    # Build scoring_guide_overrides (only criteria with all 3 levels filled)
    raw_overrides = payload.get("scoring_guide_overrides") or {}
    scoring_guide_overrides = {}
    for cname, levels in raw_overrides.items():
        v2 = str(levels.get("2", "")).strip()
        v1 = str(levels.get("1", "")).strip()
        v0 = str(levels.get("0", "")).strip()
        if v2 and v1 and v0:
            scoring_guide_overrides[cname] = {
                "2": _fold(v2),
                "1": _fold(v1),
                "0": _fold(v0),
            }

    # Assemble question dict
    q = {
        "id":               next_id,
        "version":          1,
        "question_type":    q_type,
        "bug_category":     payload["bug_category"],
        "assignment":       payload["assignment"],
        "code_xml_paths":   code_xml_paths,
        "student_question": _fold(payload["student_question"]),
        "evaluator_notes":  _fold(payload["evaluator_notes"]),
    }
    if entry_specific:
        q["entry_specific"] = entry_specific
    if scoring_guide_overrides:
        q["scoring_guide_overrides"] = scoring_guide_overrides

    yaml_path = os.path.join(entry_dir, "question.yaml")
    with open(yaml_path, "w", encoding="utf-8") as f:
        yaml.dump(q, f, allow_unicode=True, default_flow_style=False, sort_keys=False)

    # Rebuild benchmark.jsonl
    result = subprocess.run(
        [sys.executable, BUILD_SCRIPT],
        capture_output=True, text=True
    )
    build_output = (result.stdout + result.stderr).strip()

    return entry_dir, build_output


# ---------------------------------------------------------------------------
# HTTP handler
# ---------------------------------------------------------------------------

MIME = {
    ".html": "text/html; charset=utf-8",
    ".js":   "application/javascript; charset=utf-8",
    ".xml":  "application/xml; charset=utf-8",
    ".json": "application/json; charset=utf-8",
}

def _serve_file(path, handler):
    ext  = os.path.splitext(path)[1].lower()
    mime = MIME.get(ext, "application/octet-stream")
    with open(path, "rb") as f:
        data = f.read()
    handler.send_response(200)
    handler.send_header("Content-Type", mime)
    handler.send_header("Content-Length", str(len(data)))
    handler.end_headers()
    handler.wfile.write(data)


def _send_json(handler, obj, status=200):
    data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(data)))
    handler.end_headers()
    handler.wfile.write(data)


def _read_body(handler):
    length = int(handler.headers.get("Content-Length", 0))
    return json.loads(handler.rfile.read(length).decode("utf-8")) if length else {}


class Handler(http.server.BaseHTTPRequestHandler):

    def log_message(self, fmt, *args):
        # Quieter logging
        print(f"  {self.command} {self.path}", flush=True)

    def do_GET(self):
        path = self.path.split("?")[0]

        if path in ("/", "/index.html"):
            _serve_file(os.path.join(TOOL_DIR, "index.html"), self)

        elif path == "/blocks.js":
            _serve_file(os.path.join(TOOL_DIR, "blocks.js"), self)

        elif path == "/VEXBlockly.xml":
            _serve_file(os.path.join(TOOL_DIR, "VEXBlockly.xml"), self)

        elif path == "/api/config":
            assignments = list_assignments()
            default_assignment = assignments[0] if assignments else ""
            try:
                sp = build_system_prompt(default_assignment) if default_assignment else ""
            except FileNotFoundError as e:
                _send_json(self, {"error": str(e)}, 500)
                return
            _send_json(self, {
                "next_id":            next_ex_id(),
                "system_prompt":      sp,
                "assignments":        assignments,
                "default_assignment": default_assignment,
            })

        elif path == "/api/assignments":
            _send_json(self, {"assignments": list_assignments()})

        elif path == "/api/models":
            try:
                req  = urllib.request.Request(f"{OLLAMA_BASE}/api/tags")
                with urllib.request.urlopen(req, timeout=5) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                models = [m["name"] for m in data.get("models", [])]
            except Exception as e:
                _send_json(self, {"error": str(e), "models": []})
                return
            _send_json(self, {"models": models})

        else:
            self.send_error(404)

    def do_POST(self):
        path = self.path.split("?")[0]

        if path == "/api/test":
            body = _read_body(self)
            assignment = body.get("assignment", "") or (list_assignments() or [""])[0]
            try:
                sp = build_system_prompt(assignment)
            except FileNotFoundError as e:
                _send_json(self, {"error": str(e)}, 500)
                return

            user_msg = build_user_message(
                body.get("student_question", ""),
                body.get("xml_blocks", [""]),
            )
            t0 = time.monotonic()
            try:
                result = call_ollama(
                    body.get("model", "qwen2.5:32b"),
                    sp,
                    user_msg,
                    think=body.get("think", "default"),
                )
            except Exception as e:
                _send_json(self, {"error": str(e)}, 502)
                return

            elapsed  = time.monotonic() - t0
            msg      = result.get("message", {})
            response = msg.get("content", "")
            thinking = msg.get("thinking") or ""
            _send_json(self, {
                "response_text": response,
                "thinking_text": thinking,
                "elapsed_s":     round(elapsed, 2),
            })

        elif path == "/api/save":
            body = _read_body(self)
            try:
                saved_dir, build_out = save_question(body)
            except Exception as e:
                _send_json(self, {"error": str(e)}, 500)
                return
            _send_json(self, {
                "saved_path":   saved_dir,
                "build_output": build_out,
            })

        else:
            self.send_error(404)

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Question Builder server")
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()

    addr = ("", args.port)
    httpd = http.server.HTTPServer(addr, Handler)
    print(f"Question Builder running at http://localhost:{args.port}")
    print(f"  Dataset: {DATASET_DIR}")
    print(f"  Next ID: {next_ex_id()}")
    print("  Press Ctrl+C to stop.\n")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
