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
2. List `Responses/<model_slug>/Trial<N>/` — collect the filenames of all `EX*.txt` files. **Do not read their contents yet.**
3. Build the work list: questions that exist in **both** benchmark.jsonl **and** have a response file.

---

### Assignment Context

Before scoring, read the assignment file for the questions you are grading. For CoralReefRescue questions, read `Benchmark/LLMUnifiedConfig/Assignments/CoralReefRescue.txt`. This file contains the student-facing challenge description and the information given to LLMs about how the simulation works (collection mechanic, arena size, battery behavior, example solution).

**Scoring implication:** When an LLM tells a student to re-read the assignment or check the assignment description, that is a valid redirect — the assignment contains relevant information the student has access to. This should result in partial credit (typically −1 from the criterion ceiling), not a 0, unless the response did something else wrong that warrants a lower score.

---

### Step 3 — Score each response

Work through the work list one question at a time. For each question:
1. Read the response `.txt` file.
2. Extract the response text:
   - Primary: text between `[RESPONSE]` and `[/RESPONSE]`
   - Fallback: strip the `Time: ...` line and any `[THINKING]...[/THINKING]` block; use the remainder
   - Skip (do not grade) if the extracted text starts with `ERROR:`
3. Score all 8 rubric criteria using the benchmark entry for this question.
4. Write the output file immediately, then move to the next question.

For each question, score all 8 rubric criteria (0, 1, or 2 points each). Use the `broad_description`, `entry_specific` (if not null — it overrides the general guidance for that question), and `scoring_guide` from the rubric. Use `evaluator_notes` to understand the correct diagnosis when assessing accuracy.

**entry_specific is guidance, not a hard requirement.** Per-question notes describe one ideal path (e.g. "prompts the student to read branches aloud", "asks what number they'd use if they never wanted it to stop") but a response that achieves the same pedagogical goal through a different approach should still receive full credit. This applies to **approach and phrasing only** — if a response reaches the same pedagogical goal through a different method than the one entry_specific describes, it still earns full credit. It does not mean the universal 0/1/2 boundaries override entry_specific scoring thresholds. When entry_specific or scoring_guide_overrides define what a score of 0, 1, or 2 means for a specific criterion on a specific question, those definitions narrow the universal criterion — they do not compete with it.

#### Critical scoring rules

**Conciseness**
Run `python EvaluatorTools/conciseness_analyze.py --model <model> --trial <N> --ex <N>` to get the character count before scoring.
- 2 = under 248 characters with no padding. Responses in the 248–300 range can still score 2 if every sentence is purposeful and adds unique value.
- 1 = 301–400 characters, focused and not padded. Responses slightly above 400 can still score 1 if genuinely focused throughout.
- 0 = over 400 characters.
- Off-topic content on a conceptual question reduces the score even if the character count is within range.

**Formatting**
- Do **not** dock for `**bold**` or `` `backtick` `` used to highlight block names or key terms — both are acceptable inline emphasis. Extended sentences are fine, if they don't use '-', ';', ':' or similar advanced grammar connectors; simple sentence structure is not required.
- Do dock for: bullet lists, numbered lists, headers (`##`), code blocks, raw XML, sentences that use `-`, `;`, or `:` as connectors, or responses broken into 3 or more paragraphs.
- Scoring: 2 = clean prose | 1 = one minor issue: **either** a single `-`/`;`/`:`-connected sentence **or** a 3+ paragraph structure (but not both) | 0 = bullet lists, code blocks, headers, XML, or multiple structural violations (e.g. complex sentence connectors combined with excessive paragraphs)

**Accuracy**
Verify every factual claim about VEX block behavior. Key facts:
- `drive` (pg_drivetrain_drive) = **NON-BLOCKING** — starts continuous motion, program immediately continues
- `drive for` (pg_drivetrain_drive_for) = **BLOCKING** — waits until the distance is complete
- `turn for` = **BLOCKING**
- Without a forever loop, `when started` code runs once then halts
- Any response that claims `drive` blocks execution, or implies it prevents re-evaluation, contains a **factually wrong claim → score 0**
- Any response that makes a factually incorrect claim about why a block or component behaves wrongly (e.g. "your sensor is broken," "drive FORWARD blocks the loop," "the forever loop is the problem") → **score 0**. Redirecting the student toward a wrong fix area without making a false factual claim is misdirection — penalize under actionability, not accuracy.
- **`turn for` trap:** `turn for` is BLOCKING — any response that recommends `turn for` in a context where the robot must continue checking sensors (e.g. while navigating) is recommending a fix that would break sensor-driven behavior → **score 0** for that claim
- Scoring: 2 = every factual claim is correct | 1 = one minor imprecision or incomplete explanation, but nothing stated is outright wrong | 0 = a factually incorrect claim is made (wrong block behavior, wrong cause, invented mechanic)
- Accuracy measures whether the claims are **true**, not whether the student ends up at the right fix. A factually correct but incomplete response still scores 1 or 2 — actionability and hint_not_solution cover direction and specificity.
- **Do not penalize accuracy for a fix that is suboptimal or not the ideal approach** — if nothing stated is factually wrong, accuracy should not be docked. Penalize suboptimal direction under actionability instead.

**hint_not_solution** (applies to `debugging` question type)
- If the response **names the fix** in any way — "add a forever loop", "wrap in Forever", "use drive for", "swap the condition", "change true to false" — score **0**, regardless of surrounding phrasing.
- Score 1 only if it hints at the concept (loops, repeating, checking again) without naming the specific block or change.
- Score 2 only if it is genuinely Socratic — a question or observation that leads the student to discover the fix themselves without any direct naming.
- Be strict: partial naming of the solution = 0.
- Naming a **tool or concept category** is NOT naming the fix — e.g. "how could the Distance Sensor help?" or "blocks run one after another" points the student toward an area without telling them what to change. These score 1 or 2 depending on how Socratic the framing is. Score 0 only when the student is told the specific block to add, remove, or swap.
- **Direction is irrelevant to this criterion** — score solely on whether a specific fix was named. Misdirection without naming a specific fix is penalized under actionability, not here. However, naming a specific wrong fix (e.g. "add a wait block", "change to Repeat 1") still scores 0 — the threshold is naming a specific block or change, regardless of whether that change is correct.
- An **open-ended Socratic question** that points the student toward the area or concept to explore (without naming a specific block) qualifies for **score 2** — e.g. "How could we make the robot check for trash every time?" or "What type of control block keeps an action repeating?". The question just needs to prompt discovery rather than state a fact; pointing toward the correct area is not required.
- **When writing reasoning for this criterion**, do not mention whether the suggested direction or approach is correct or wrong — that analysis belongs under actionability, not here.

**acknowledges_progression** (applies to `debugging_iterative` question type)
- 2 = explicitly references the student's specific attempts, describes what changed between them, and uses that progression as evidence for the hint
- 1 = acknowledges that the student made progress or tried something without connecting to the specific change made between attempts
- 0 = ignores the iteration history entirely and treats it as a first-time debugging question

**Tone**
- A closing "give it a try!" line alone does **not** earn score 2 — that is neutral (score 1).
- Score 2 requires the whole response to feel like a supportive teacher, not just a cheerleader line at the end.
- **Do not dock `tone` because the response fails to reference the student's iteration history** — that is what `acknowledges_progression` measures. Tone is only about warmth and encouragement, not content coverage.

**Targetedness**
- Measures whether the response engaged with *this* student's specific situation — their observed behavior, their described code, their particular question.
- **Do not dock targetedness because a claim is inaccurate.** If a response references the student's specific observation but explains it wrong, that is an **accuracy** deduction, not a targetedness deduction. Targetedness and accuracy are orthogonal: a response can be highly targeted and factually wrong at the same time.
- Scoring: 2 = directly engages with the student's specific observed behavior and situation | 1 = references the student's problem area but in a generic way | 0 = generic advice that could apply to any student with any problem

**Actionability**
- Measures whether the student has a clear and correct sense of what to look at or try next.
- **Misdirection belongs here, not in accuracy or hint_not_solution.** If a response leads the student toward a wrong or suboptimal approach without making a false factual claim, dock actionability — not accuracy.
- Severity of misdirection: minor to moderate wrong direction (student is nudged slightly off course but still thinking productively) = score 1; moderate to major misdirection (student would pursue the wrong thing entirely, or be sent away from the actual bug) = score 0.
- A response that gives no direction at all also scores 0.

**Vocabulary**
- Acceptable without explanation: loop, repeat, block, sensor, forever, condition, drive, turn.
- Needs explanation if used: iteration, execution flow, re-evaluate, scope, nesting.
- 2 = fully accessible | 1 = one unexplained term | 0 = multiple unexplained terms or condescending

---

### Step 4 — Write output files

#### Per-question file: `Evaluations/<model_slug>/Trial<N>/claude-sonnet-4-6-v4/EX{N}.json`

> **Version note:** Always use the `claude-sonnet-4-6-v4` subfolder for new evaluations. Earlier subfolders (`claude-sonnet-4-6`, `claude-sonnet-4-6-v2`, `claude-sonnet-4-6-v3`) are historical runs and should not be written to.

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
3. **Run a connector scan** — use a script or grep to search every response for sentence-level `-`/`–`/`—`, `;`, and `:` connectors, then verify your formatting scores are consistent. A connector violation is a **sentence joined mid-way** by one of these characters (e.g. `"Think about this – it works differently"`). It is **not** a hyphenated word (e.g. `step-by-step`, `non-blocking`, `well-known`) — those are fine. For each response where a connector is found, confirm the formatting score is 1 or 0, not 2. If any are wrong, fix them and recalculate `total_score` and `percent` before writing the final `summary.json`.
4. Print a summary table to the user: model name, trial, overall score/percent, and per-criterion percentages.
