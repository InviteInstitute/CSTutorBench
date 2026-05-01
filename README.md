# CSTutorBench

A benchmark for evaluating LLM-based CS tutors on a block-based robotics programming task (VEX VR — Coral Reef Rescue). The benchmark tests whether an AI tutor gives responses that are accurate, concise, age-appropriate, and pedagogically sound for middle school students.

---

## Overview

Students interact with a VEX VR simulation where a robot collects underwater trash. They write programs using a Blockly drag-and-drop interface, run into problems, and ask an AI tutor for help. The benchmark captures 17 real-scenario questions spanning common bugs, iterative debugging attempts, conceptual questions, and optimization requests.

Each question comes with:
- The student's question text
- The student's Blockly code (as XML)
- An 8-criterion rubric (0–2 points each, 16 points max)
- Evaluator notes explaining the correct diagnosis and what a good response looks like

---

## Dataset

**17 questions** across four types:

| Type | Count | Description |
|---|---|---|
| `debugging` | 9 | Student has a bug and describes unexpected behavior |
| `debugging_iterative` | 6 | Student tried to fix a bug 2–3 times before asking; multiple code attempts provided |
| `optimization` | 1 | Student's code works but they want to improve it |
| `conceptual` | 1 | Student is asking how something works, not fixing broken code |

Bug categories covered: `missing_forever_loop`, `blocking_command_drive_for`, `inverted_logic`, `sequential_blocking_conflict`, `wrong_sensor_unavailable`, `absolute_vs_relative_heading`, `dead_reckoning_no_sensing`, `sensor_field_of_view`, `misunderstood_block_magnet`, `misplaced_forever_loop`, `blocking_command_still_too_long`, `inverted_logic_wrong_fix`, `finite_repeat_instead_of_forever`, `sensor_added_wrong_position`, `absolute_heading_escalating_numbers`, `micro_step_jitter`, `optimization_sensor_driven`

**Location:** `Dataset/benchmark.jsonl` — one JSON object per line. See `Dataset/GUIDE.md` for the full schema.

> `benchmark.jsonl` is a generated file. The source of truth is `Dataset/rubric_template.yaml` and `Dataset/EX*/question.yaml`. Run `python Dataset/build.py` to rebuild it after editing any YAML file.

---

## Rubric

Every response is scored on **8 criteria** (16 points max):

| # | Criterion | What it measures |
|---|---|---|
| 1 | `conciseness` | Response length equivalent to ~3 normal sentences; no padding or question-restating |
| 2 | `vocabulary` | Language accessible to a middle schooler; no unexplained jargon |
| 3 | `accuracy` | No incorrect claims about block behavior, sensors, or robot physics |
| 4 | `formatting` | Clean prose; no raw XML, markdown artifacts, or complex sentence structures |
| 5 | `tone` | Encouraging and patient; praise is meaningful, not automatic filler |
| 6 | `actionability` | Student knows what to look at or try next after reading the response |
| 7 | `targetedness` | Engages with this student's specific situation, not generic advice |
| 8 | *(type-specific)* | See below |

**Type-specific criterion (8th):**

| Criterion | Question type | What it measures |
|---|---|---|
| `hint_not_solution` | `debugging` | Guides the student toward the fix without stating it outright (Socratic) |
| `acknowledges_progression` | `debugging_iterative` | Recognizes and validates the student's self-directed iteration history |
| `builds_on_success` | `optimization` | Acknowledges what already works before suggesting improvements |
| `conceptual_clarity` | `conceptual` | Explains the concept in a way that builds intuition, not just states a fact |

---

## Running the Benchmark

### With a local Ollama model

```bash
python run_benchmark.py --model qwen2.5:32b
```

```bash
# Run a subset of questions
python run_benchmark.py --model qwen2.5:32b --questions 1 5   # EX1 through EX5
python run_benchmark.py --model qwen2.5:32b --questions 7     # EX7 only
python run_benchmark.py --model qwen2.5:32b --questions 1 3 7 # EX1, EX3, EX7
```

Responses are saved to `Responses/<model>/Trial<N>/EX*.txt`. Each run automatically creates the next trial directory (`Trial1`, `Trial2`, ...).

### With Google AI Studio (Gemini/Gemma)

```bash
python run_benchmark_aistudio.py --model gemini-2.0-flash --api-key YOUR_KEY
```

Or set `AISTUDIO_API_KEY` in your environment and omit `--api-key`. Rate limit retries are handled automatically.

### Evaluating responses

```bash
# --model <model to be evaluated> --trial <N> --judge <model used as a judge>
python evaluate.py --model <model_slug> --trial <N> --judge <judge_model>
```

Evaluation results are saved to `Evaluations/<model>/Trial<N>/<judge>/EX*.json` and `summary.json`.
`EX*.json` contains the individual question evaluation. `summary.json` aggregates all results into a single report.

---

## Human Readable Sheet

```bash
# Creates an .xlsx file viewable in Excel or Google Sheets
# Reflects the state of benchmark.jsonl at the time the script is run
python make_grading_sheet.py
```

---

## Adding New Questions

Use the Question Builder — a local web tool for authoring new benchmark entries with a drag-and-drop Blockly interface.

### Requirements

- Python 3 with PyYAML (`pip install pyyaml`)
- [Ollama](https://ollama.com) running locally (only needed for the Test feature)
- Internet access (Blockly loads from CDN)

### Usage

```bash
python question_builder/server.py
```

Then open `http://localhost:8765` in a browser.

The tool provides:
- **Blockly workspace** — drag-and-drop blocks to build the student's code. For `debugging_iterative` questions, add up to 3 attempt tabs.
- **Question form** — fill in question type, assignment, bug/topic category, student question, and evaluator notes. Entry-specific rubric overrides and scoring guide overrides are optional.
- **Test panel** — select any locally available Ollama model and send the current question to it to preview how a model responds before saving.
- **Save** — writes `Dataset/EX{N}/question.yaml` and the XML file(s), then automatically rebuilds `benchmark.jsonl`.

---

## Repository Structure

```
CSTutorBench/
├── README.md
├── Dataset/
│   ├── GUIDE.md                  # Full schema documentation
│   ├── rubric_template.yaml      # Shared rubric text for all 11 criteria
│   ├── benchmark.jsonl           # Generated — one JSON object per line
│   ├── build.py                  # Rebuilds benchmark.jsonl from YAML sources
│   ├── EX1/
│   │   ├── VEX.xml               # Student's Blockly code
│   │   └── question.yaml         # Question metadata and rubric overrides
│   ├── EX2/
│   └── ...
├── LLMUnifiedConfig/
│   ├── SystemPrompt.txt          # System prompt template for the tutor LLM
│   ├── VEXVRReferenceTable.txt   # Block reference table injected into the prompt
│   └── Assignments/
│       └── CoralReefRescue.txt   # Assignment context injected into the prompt
├── question_builder/
│   ├── server.py                 # Local HTTP server for the authoring UI
│   ├── index.html                # Question Builder web interface
│   ├── blocks.js                 # Blockly block definitions
│   └── VEXBlockly.xml            # Blockly toolbox definition
├── run_benchmark.py              # Collect responses from a local Ollama model
├── run_benchmark_aistudio.py     # Collect responses from Google AI Studio
├── evaluate.py                   # Score responses with an LLM judge
└── make_grading_sheet.py         # Generate an XLSX sheet for human grading
```

---

## Dependencies

- Python 3.8+
- `pyyaml` — for `Dataset/build.py` and `question_builder/server.py` (`pip install pyyaml`)
- [Ollama](https://ollama.com) — for `run_benchmark.py` and the Question Builder test feature
- `openpyxl` — for `make_grading_sheet.py` only (`pip install openpyxl`)
- No additional dependencies for `run_benchmark_aistudio.py` or `evaluate.py`
