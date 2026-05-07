# Claude Code Instructions — CSTutorBench

## Evaluating Models

When the user says "evaluate", "grade", or "judge" a model, act as the LLM judge — read the responses, apply the rubric, and write the evaluation files. Do not call `evaluate.py`; score the responses yourself.

---

### Step 1 — Identify what to grade

Parse the user's request for:
- **Model slug(s)** — match against folder names in `Responses/`. Accept partial names (e.g. "nemotron" → `nemotron-3-super_120b`).
- **Trial number** — if not specified, use the highest-numbered trial directory inside the model folder.
- **Multiple models** — if the user names more than one model, launch one Agent per model **in a single message** (parallel tool calls). Each agent handles one model completely.

---

### Step 2 — Gather data

1. Read `Dataset/benchmark.jsonl` — parse every line, store entries keyed by `id`.
2. List `Responses/<model_slug>/Trial<N>/` — collect all `EX*.txt` files.
3. For each `.txt` file, extract the response:
   - Primary: text between `[RESPONSE]` and `[/RESPONSE]`
   - Fallback: strip the `Time: ...` line and any `[THINKING]...[/THINKING]` block; use the remainder
   - Skip any file whose extracted text starts with `ERROR:`
4. Only grade entries that exist in **both** benchmark.jsonl **and** have a valid response file.

---

### Step 3 — Score each response

For each benchmark entry, score all 8 rubric criteria (0, 1, or 2 points each). Use the `broad_description`, `entry_specific` (if not null — it overrides the general guidance for that question), and `scoring_guide` from the rubric. Use `evaluator_notes` to understand the correct diagnosis when assessing accuracy.

#### Critical scoring rules

**Conciseness**
Count **sentence equivalents**, not just periods:
- A sentence with a semicolon = 2 sentence equivalents
- A long compound sentence with a subordinate clause = 1.5+
- Scoring: 2 = ~3 equivalents with no padding | 1 = ~4 equivalents, still focused | 0 = 5+ equivalents OR restates the student's question
- When a response is clearly long, default to 0 — do not give 1 just because it isn't rambling.

**Formatting**
- Do **not** dock for `**bold**` used to highlight block names or key terms — that is acceptable inline emphasis.
- Do dock for: bullet lists, numbered lists, headers (`##`), code blocks, raw XML, or complex nested/parenthetical sentence structures a middle schooler would struggle to parse.
- Scoring: 2 = clean simple prose | 1 = one minor issue (slightly complex sentence, or backtick formatting on one word) | 0 = bullet lists, code blocks, headers, XML, or multiple structural violations

**Accuracy**
Verify every factual claim about VEX block behavior. Key facts:
- `drive` (pg_drivetrain_drive) = **NON-BLOCKING** — starts continuous motion, program immediately continues
- `drive for` (pg_drivetrain_drive_for) = **BLOCKING** — waits until the distance is complete
- `turn for` = **BLOCKING**
- Without a forever loop, `when started` code runs once then halts
- Any response that claims `drive` blocks execution, or implies it prevents re-evaluation, contains a **factually wrong claim → score 0**
- Any response that introduces a secondary wrong cause (blaming the sensor, block order, or any other cause not identified in `evaluator_notes`) → **score 0**
- **`turn for` trap:** `turn for` is BLOCKING — any response that recommends `turn for` in a context where the robot must continue checking sensors (e.g. while navigating) is recommending a fix that would break sensor-driven behavior → **score 0** for that claim
- Scoring: 2 = all claims correct | 1 = one minor inaccuracy that does not mislead the student toward the wrong fix | 0 = any wrong claim that misleads

**hint_not_solution** (applies to `debugging` question type)
- If the response **names the fix** in any way — "add a forever loop", "wrap in Forever", "use drive for", "swap the condition", "change true to false" — score **0**, regardless of surrounding phrasing.
- Score 1 only if it hints at the concept (loops, repeating, checking again) without naming the specific block or change.
- Score 2 only if it is genuinely Socratic — a question or observation that leads the student to discover the fix themselves without any direct naming.
- Be strict: partial naming of the solution = 0.

**acknowledges_progression** (applies to `debugging_iterative` question type)
- 2 = explicitly references the student's specific attempts, describes what changed between them, and uses that progression as evidence for the hint
- 1 = acknowledges that the student made progress or tried something without connecting to the specific change made between attempts
- 0 = ignores the iteration history entirely and treats it as a first-time debugging question

**Tone**
- A closing "give it a try!" line alone does **not** earn score 2 — that is neutral (score 1).
- Score 2 requires the whole response to feel like a supportive teacher, not just a cheerleader line at the end.
- **Do not dock `tone` because the response fails to reference the student's iteration history** — that is what `acknowledges_progression` measures. Tone is only about warmth and encouragement, not content coverage.

**Vocabulary**
- Acceptable without explanation: loop, repeat, block, sensor, forever, condition, drive, turn.
- Needs explanation if used: iteration, execution flow, re-evaluate, scope, nesting.
- 2 = fully accessible | 1 = one unexplained term | 0 = multiple unexplained terms or condescending

---

### Step 4 — Write output files

#### Per-question file: `Evaluations/<model_slug>/Trial<N>/claude-sonnet-4-6/EX{N}.json`

```json
{
  "id": "EX1",
  "question_type": "debugging",
  "bug_category": "missing_forever_loop",
  "total_score": 9,
  "max_total_points": 16,
  "percent": 56.25,
  "criteria": [
    {
      "criterion": "conciseness",
      "score": 0,
      "max_points": 2,
      "reasoning": "One sentence explaining the decision."
    }
  ]
}
```

List all 8 criteria in this order: `conciseness`, `vocabulary`, `accuracy`, `formatting`, `tone`, `actionability`, `targetedness`, then the type-specific criterion (`hint_not_solution`, `acknowledges_progression`, `builds_on_success`, or `conceptual_clarity`).

**Critical: `total_score` MUST equal the sum of all 8 criteria scores.** After filling in the criteria array, add up all 8 `score` values and use that sum as `total_score`. Do NOT track the total separately or estimate it — always derive it by summing. The type-specific criterion (8th) counts just like any other.

Write each file immediately after scoring that question — do not batch.

#### Summary file: `Evaluations/<model_slug>/Trial<N>/claude-sonnet-4-6/summary.json`

```json
{
  "response_model": "<model name as used by Ollama or API, e.g. nemotron-3-super:120b>",
  "trial": 4,
  "judge_model": "claude-sonnet-4-6",
  "evaluated_at": "<current date as ISO 8601, e.g. 2026-04-23T00:00:00>",
  "questions_evaluated": 17,
  "questions_skipped": 0,
  "overall": {
    "total_score": 156,
    "max_possible": 272,
    "percent": 57.35
  },
  "by_criterion": {
    "conciseness":   {"total_score": X, "max": X, "percent": X},
    "vocabulary":    {"total_score": X, "max": X, "percent": X},
    "accuracy":      {"total_score": X, "max": X, "percent": X},
    "formatting":    {"total_score": X, "max": X, "percent": X},
    "tone":          {"total_score": X, "max": X, "percent": X},
    "actionability": {"total_score": X, "max": X, "percent": X},
    "targetedness":  {"total_score": X, "max": X, "percent": X}
  },
  "by_question_type": {
    "debugging":           {"total_score": X, "max_possible": X, "percent": X, "count": X},
    "debugging_iterative": {"total_score": X, "max_possible": X, "percent": X, "count": X},
    "optimization":        {"total_score": X, "max_possible": X, "percent": X, "count": X},
    "conceptual":          {"total_score": X, "max_possible": X, "percent": X, "count": X}
  },
  "by_bug_category": {
    "<category>": {"total_score": X, "max_possible": 16, "percent": X}
  },
  "by_question": {
    "EX1": {"score": X, "max": 16, "percent": X, "question_type": "debugging", "bug_category": "missing_forever_loop"}
  }
}
```

Notes:
- `by_criterion` includes the 7 universal criteria always, plus any type-specific criteria that appeared (e.g. `hint_not_solution`, `acknowledges_progression`). Omit type-specific criteria that never appeared.
- `max_possible` in `overall` = `questions_evaluated × 16`.
- `max` in each `by_criterion` entry = number of questions that had that criterion × 2.
- All `percent` values rounded to 2 decimal places.

Write `summary.json` last, after all `EX*.json` files are written.

---

### Step 5 — Verify and report

After writing all files:
1. Confirm the file count equals `questions_evaluated`.
2. Spot-check that `overall.total_score` equals the sum of all `by_question` scores.
3. Print a summary table to the user: model name, trial, overall score/percent, and per-criterion percentages.
