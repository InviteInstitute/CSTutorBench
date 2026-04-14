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
# --model <model to be evaluated> --trail<N> --judge <model used as a judge>
python evaluate.py --model <model_slug> --trial <N> --judge <judge_model>
```

Evaluation results are saved to `Evaluations/<model>/Trial<N>/<judge>/EX*.json` and `summary.json`.
EX*.json contains the individual trial evaluation
summary.json contains the results of each EX*.json organized into a json report
---
## Human Readable Sheet
```bash
# this will create a .xlsx file that can be viewed in sheets/excel
# this is the human readable version of the benchmark from the state when the phython program was ran
python make_grading_sheet.py
```
---
## Repository Structure

```
CSTutorBench/
├── README.md
├── Dataset/
│   ├── GUIDE.md              # Full schema documentation
│   ├── benchmark.jsonl       # 17 benchmark entries (one per line)
│   ├── EX1/VEX.xml           # Student code for each question
│   ├── EX2/VEX.xml
│   └── ...
├── LLMUnifiedConfig/
│   ├── SystemPrompt.txt      # System prompt template for the tutor LLM
│   ├── VEXVRReferenceTable.txt
│   └── Assignments/
│       └── CoralReefRescue.txt
├── run_benchmark.py          # Collect responses from a local Ollama model
├── run_benchmark_aistudio.py # Collect responses from Google AI Studio
├── evaluate.py               # Score responses with an LLM judge
└── make_grading_sheet.py     # Generate an XLSX sheet for human grading
```

---

## Dependencies

- Python 3.8+
- [Ollama](https://ollama.com) (for `run_benchmark.py`)
- `openpyxl` — for `make_grading_sheet.py` only (`pip install openpyxl`)
- No additional dependencies for `run_benchmark_aistudio.py` or `evaluate.py`
