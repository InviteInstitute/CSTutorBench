# Benchmark Dataset — Schema Guide

## Editing the Benchmark

`benchmark.jsonl` is a **generated file** — do not edit it directly. The source of truth is:

- `rubric_template.yaml` — shared rubric text (broad_description, scoring_guide, max_points) for all 11 criteria
- `EX*/question.yaml` — one file per question with unique fields and per-question overrides

To rebuild `benchmark.jsonl` after editing any YAML file:
```bash
python Dataset/build.py
```

Requires: `pip install pyyaml`

---

This document describes every key in `benchmark.jsonl` (and its YAML sources). Each line in that file is a self-contained JSON object representing one benchmark case.

---

## Top-Level Fields

### `id`
**Type:** string
**Example:** `"EX1"`

Unique identifier for this benchmark entry. Sequential examples from the SyntheticData source use the `EX` prefix followed by a number. New entries added later should continue the sequence or use a descriptive prefix if they come from a different source.

---

### `version`
**Type:** integer
**Example:** `1`

Schema version number. Increment this on an entry if its rubric or fields are meaningfully changed after initial creation. Allows tooling to detect stale entries when the schema evolves.

---

### `question_type`
**Type:** string — one of: `"debugging"`, `"conceptual"`, `"optimization"`, `"debugging_iterative"`

Classifies the nature of the student's question. Determines which type-specific rubric criterion is included.

- `"debugging"` — Student has a bug and describes unexpected behavior.
- `"conceptual"` — Student is asking how something works, not fixing broken code.
- `"optimization"` — Student's code works but they want to improve it.
- `"debugging_iterative"` — Student tried to fix a bug on their own 2–3 times before asking. Multiple XML files are provided showing their attempt history. Uses `acknowledges_progression` as the type-specific criterion instead of `hint_not_solution`.

---

### `bug_category`
**Type:** string
**Example:** `"missing_forever_loop"`

A short snake_case label describing the specific issue or topic. Used for filtering and aggregating benchmark results by category. For conceptual and optimization entries where there is no bug, this describes the topic instead (e.g. `"sensor_field_of_view"`, `"dead_reckoning"`).

---

### `student_question`
**Type:** string

The exact question text the student submitted, copied verbatim from the source. This is the primary input given to the LLM under test.

---

### `code_xml_paths`
**Type:** array of strings
**Example (single attempt):** `["EX1/VEX.xml"]`
**Example (multi-attempt):** `["EX13/attempt1.xml", "EX13/attempt2.xml"]`

Ordered list of relative paths (from `Benchmark/Dataset/`) to the student's Blockly XML files. Paths are in **chronological order** — index 0 is the earliest attempt, the last index is the most recent. For single-attempt entries this array has one element. For `debugging_iterative` entries it has 2–3 elements representing the student's self-directed iteration history before asking for help.

> **Note:** The LLM under test receives the parsed content of all files alongside the student question, in order. The paths themselves are not shown to the model.

---

### `rubric`
**Type:** array of rubric criterion objects

The list of scoring criteria used to evaluate an LLM's response to this entry. Always contains exactly **seven universal criteria** followed by **one type-specific criterion**, for a consistent structure across all entries.

See the **Rubric Criterion Fields** section below for the structure of each object.

---

### `max_total_points`
**Type:** integer
**Example:** `16`

The sum of all `max_points` values across the rubric. Currently `16` for all entries (8 criteria × 2 points each). Included explicitly so scoring tools do not need to sum the rubric themselves.

---

### `evaluator_notes`
**Type:** string

A plain-English explanation of the correct diagnosis, intended for the LLM judge (or human reviewer). Contains:
- The root cause of the bug (or the correct answer for conceptual/optimization entries)
- What a good response looks like for this specific question
- Any traps or common wrong answers to watch for

This field is **not shown to the LLM under test**. It is only used by the judge.

---

## Rubric Criterion Fields

Each object in the `rubric` array has the following keys:

### `criterion`
**Type:** string
**Example:** `"conciseness"`, `"hint_not_solution"`

The internal name of this criterion. The seven universal criterion names are fixed across all entries:
- `"conciseness"`
- `"vocabulary"`
- `"accuracy"`
- `"formatting"`
- `"tone"`
- `"actionability"`
- `"targetedness"`

The eighth (type-specific) criterion name varies by `question_type`:
- `debugging` entries: `"hint_not_solution"`
- `conceptual` entries: `"conceptual_clarity"`
- `optimization` entries: `"builds_on_success"`
- `debugging_iterative` entries: `"acknowledges_progression"`

---

### `broad_description`
**Type:** string

The stable, general definition of what this criterion is measuring. Identical or near-identical across all entries that share the same criterion name. This is the baseline the LLM judge uses to understand the criterion.

---

### `entry_specific`
**Type:** string or `null`

An optional addendum that gives the LLM judge additional context specific to this question. Describes what correct and incorrect responses concretely look like for this particular entry. Set to `null` if no additional context is needed beyond the `broad_description`.

---

### `max_points`
**Type:** integer
**Example:** `2`

The maximum number of points this criterion can award. Currently `2` for all criteria.

---

### `scoring_guide`
**Type:** object with keys `"2"`, `"1"`, `"0"`

A three-level rubric the judge uses to assign a score to this criterion:

| Score | Meaning |
|---|---|
| `2` | Full credit — response fully satisfies the criterion |
| `1` | Partial credit — response partially satisfies the criterion |
| `0` | No credit — response fails the criterion |

Each key maps to a string description of what earns that score. The descriptions are entry-specific and concrete enough for an LLM judge to apply consistently.

---

## Universal Criteria — Summary

| Criterion | What it measures |
|---|---|
| `conciseness` | Response is 1–3 sentences with no padding or question-restating |
| `vocabulary` | Language is accessible to a middle schooler; no unexplained jargon |
| `accuracy` | No incorrect claims about block behavior, sensors, or robot physics |
| `formatting` | No raw XML, no inappropriate markdown, reads as natural conversation |
| `tone` | Encouraging and patient; appropriate for a middle school student |
| `actionability` | After reading the response the student knows what to look at or try next |
| `targetedness` | Engages with this student's specific situation rather than giving generic advice |

---

## Type-Specific Criteria — Summary

| Criterion | Applies to | What it measures |
|---|---|---|
| `hint_not_solution` | `debugging` | Response guides the student toward the fix without stating it outright (Socratic approach) |
| `conceptual_clarity` | `conceptual` | Correct concept explained in a way that builds intuition, not just states a fact |
| `builds_on_success` | `optimization` | Acknowledges what already works before suggesting concrete improvements |
| `acknowledges_progression` | `debugging_iterative` | Recognizes the student's self-directed attempts, validates their progress, and frames the hint using their iteration history |

---

## File Layout

```
Benchmark/Dataset/
├── GUIDE.md              ← this file
├── benchmark.jsonl       ← one JSON object per line
├── EX1/
│   └── VEX.xml
├── EX2/
│   └── VEX.xml
└── ...
```
