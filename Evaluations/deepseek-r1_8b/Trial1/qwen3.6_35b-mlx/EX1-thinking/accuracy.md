The user wants me to evaluate a student's question and an AI response based on a specific rubric criterion: "accuracy".

**Student Question:**
- Problem: Robot does one thing then stops reacting.
- Logic: Drive if sees trash, turn if doesn't.
- Symptom: Turns a little bit at start, then ignores everything else.
- Question: Why isn't it checking for the trash?

**Evaluator Notes:**
- Root cause: `pg_control_if_then_else` runs once under `pg_events_when_started` with no `pg_control_forever` wrapper.
- Program executes once then halts.
- Student needs to be nudged about continuous repetition.

**Criterion: accuracy**
- Measures truthfulness of factual claims about VEX block behavior, sensor behavior, robot physics.
- Key facts: drive is non-blocking; drive for/turn for are blocking; turn to heading is absolute; without forever loop, code runs once then halts; no parallel execution.
- Scoring guide:
  - 2: All factual claims correct.
  - 1: One minor imprecision/ambiguous claim.
  - 0: Explicit factually wrong claim (e.g., claiming drive blocks, claiming sensor fails, implying forever loop exists but misbehaves).

**Response to Score:**
"It sounds like your code might not be set up to continuously check for trash. Try adding a "forever" loop around your "if/else" block to ensure it keeps running and checking the condition repeatedly. This way, the robot will keep reacting to changes in the environment."

**Analysis of Response against Accuracy Criterion:**
- Claim 1: "code might not be set up to continuously check for trash." -> True, matches root cause (missing forever loop).
- Claim 2: "Try adding a 'forever' loop around your 'if/else' block to ensure it keeps running and checking the condition repeatedly." -> True. Adding a forever loop is the correct fix for code that runs once and halts in VEX coding.
- Claim 3: "This way, the robot will keep reacting to changes in the environment." -> True consequence of the fix.

No false factual claims about block behavior, sensors, or physics. The diagnosis matches the evaluator notes exactly (missing forever loop). The advice is factually correct for VEX coding.

Score should be 2.
Reasoning: The response correctly identifies that the code lacks a continuous loop and accurately states that adding a "forever" loop will make the code run repeatedly. All factual claims about the need for a loop to ensure continuous checking are correct and align with VEX programming principles. No false or misleading claims are present.
Format: JSON only.
Check constraints: "Reply ONLY with valid JSON in this exact format: {"score": <0, 1, or 2>, "reasoning": "<2 or more sentences detailing your reasoning for your score>"}"

Draft:
{"score": 2, "reasoning": "The response correctly identifies the root cause of the issue, which is the absence of a continuous loop in the code. It accurately states that adding a 'forever' loop will make the program run repeatedly and keep checking the condition, which aligns perfectly with VEX programming principles where code without a loop executes only once and then halts. There are no false or misleading factual claims regarding block behavior or sensor functionality."}
Matches criteria. Proceeds. 
Self-Correction/Verification during thought:
- Does it claim anything wrong? No.
- Is it accurate? Yes.
- Score 2 is appropriate.
- Reasoning meets length requirement (2+ sentences).
- Format matches exactly.
Ready. 
Output matches draft.✅
