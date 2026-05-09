# Evaluation Review Analysis — claude-sonnet-4-6 vs. Human Reviewer

---

# deepseek-r1:8b — Trial 1

**Questions evaluated:** 17

## Overall Score

| Version | Score | Percent |
|---|---|---|
| Claude | 172 / 272 | 63.24% |
| Reviewed | 176 / 272 | 64.71% |
| **Net difference** | **+4 toward reviewed** | |
| **Total absolute point movement** | **26** | |

The net shift was small (+4), but 26 points moved in total — Claude and the reviewer frequently swapped points between criteria within the same question without changing the total.

## Per-Question Differences

### EX1 — debugging / missing_forever_loop
**Total: 11 → 11 (no change, internal swap)**

| Criterion | Claude | Reviewed |
|---|---|---|
| actionability | 1 | 2 |
| targetedness | 1 | 0 |

Response gave clear next steps (actionability = 2) but did not engage with the student's specific code situation (targetedness = 0). Claude split both at 1.

---

### EX4 — debugging / inverted_logic
**Total: 12 → 12 (no change, internal swap)**

| Criterion | Claude | Reviewed |
|---|---|---|
| actionability | 1 | 2 |
| targetedness | 1 | 0 |

Same pattern as EX1 — actionability and targetedness points swapped. Response was clear about what to do next but generic in how it engaged with the student's specific code.

---

### EX5 — debugging / sequential_blocking_conflict
**Total: 8 → 9 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 0 | 2 |
| formatting | 2 | 1 |

**Accuracy:** Claude penalized "blocks execute one after the other" as misframing the non-blocking root cause. Reviewer accepted it as factually correct even if not complete.
**Formatting:** Reviewer caught a hyphen-joined compound sentence as a minor structural issue; Claude scored it clean.

---

### EX6 — debugging / wrong_sensor_unavailable
**Total: 7 → 8 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| tone | 0 | 1 |

Claude gave 0 because the response subtly reinforced the student's wrong assumption about the sensor. Reviewer gave partial credit — same reasoning in both files, suggesting a threshold call rather than a factual disagreement.

---

### EX7 — debugging / absolute_vs_relative_heading
**Total: 11 → 9 (Δ +2 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| conciseness | 2 | 1 |
| vocabulary | 1 | 2 |
| accuracy | 2 | 1 |
| actionability | 2 | 1 |

**Accuracy:** Reviewer caught that the response recommends `turn for` as a fix — but `turn for` is blocking and would prevent sensor checks, making it a wrong recommendation in this context. Actionability docked as a consequence of the same inaccuracy.

---

### EX8 — debugging / micro_step_jitter
**Total: 13 → 11 (Δ +2 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 2 | 0 |

Claude accepted the response's explanation of stop-and-go behavior. Reviewer determined the root cause attribution was wrong — deepseek blamed the frequency of sensor checks, but the actual cause is the small fixed-distance iterations. Wrong root cause = 0.

---

### EX9 — debugging / dead_reckoning_no_sensing
**Total: 13 → 14 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| hint_not_solution | 1 | 2 |

Claude gave partial credit — asking "how could the robot use a sensor" felt like more than a hint. Reviewer gave full Socratic credit: asking the right question without naming the specific block or change is score 2.

---

### EX11 — conceptual / sensor_field_of_view
**Total: 13 → 12 (Δ +1 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| actionability | 1 | 0 |

Both versions have identical reasoning. Reviewer downgraded to 0: response tells the student to test with objects on different sides but never directly answers whether they need to spin the robot — the student's actual question.

---

### EX12 — debugging / misunderstood_block_magnet
**Total: 11 → 15 (Δ +4 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 1 | 2 |
| tone | 1 | 2 |

**Note:** The reviewed version also changed the 8th criterion from `hint_not_solution` to `conceptual_clarity` — a rubric reclassification the reviewer made intentionally and will be updated in the benchmark source.
**Accuracy:** Claude docked for implying a magnet setting exists. Reviewer accepted "check the assignment instructions" as a correct direction.
**Tone:** Claude held out for a warmer overall response; reviewer gave 2 for a friendly, non-condescending ending.

---

### EX13 — debugging_iterative / misplaced_forever_loop
**Total: 10 → 11 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 1 | 2 |

Claude docked for backtick inline code markers on `if`, `else`, and `forever`. Reviewer scored clean — inline code markers on block names are acceptable.

---

### EX17 — debugging_iterative / sensor_added_wrong_position
**Total: 14 → 14 (no change, internal swap)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 2 | 1 |
| actionability | 1 | 2 |

Claude scored formatting clean and actionability partial; reviewer reversed both.

---

### EX18 — debugging_iterative / absolute_heading_escalating_numbers
**Total: 8 → 9 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 1 | 0 |
| formatting | 1 | 2 |
| tone | 0 | 1 |

**Accuracy:** Reviewer caught that the response recommends `turn for` — same blocking issue as EX7; wrong fix in a sensor-checking context.
**Tone:** Claude gave 0 because the response didn't acknowledge the student's three attempts. Reviewer gave 1 — failing to reference iteration history is what `acknowledges_progression` measures, not `tone`.
**Formatting:** Claude docked for quoted block names; reviewer scored clean.

---

## Criterion Summary

| Criterion | Abs movement | Net | Direction |
|---|---|---|---|
| accuracy | 7 | +1 | Mixed — Claude slightly higher |
| actionability | 5 | −1 | Mixed — reviewed slightly higher |
| formatting | 4 | 0 | Balanced swaps |
| tone | 3 | −3 | Reviewed consistently higher |
| targetedness | 2 | +2 | Claude higher |
| conceptual_clarity | 2 | −2 | Reviewed higher |
| vocabulary | 1 | −1 | Reviewed higher |
| hint_not_solution | 1 | −1 | Reviewed higher |
| conciseness | 1 | +1 | Claude higher |
| acknowledges_progression | 0 | 0 | Full agreement |
| builds_on_success | 0 | 0 | Full agreement |

---

---

# gemma-4-31b-it — Trial 1

**Questions evaluated:** 17

## Overall Score

| Version | Score | Percent |
|---|---|---|
| Claude | 196 / 272 | 72.06% |
| Reviewed | 218 / 272 | 80.15% |
| **Net difference** | **+22 toward reviewed** | |
| **Total absolute point movement** | **28** | |

Unlike deepseek where disagreements went in both directions, Claude was consistently too harsh on gemma-4-31b-it across nearly every criterion. Almost all 28 moved points shifted in one direction.

## Per-Question Differences

### EX2 — debugging / blocking_command_drive_for
**Total: 12 → 15 (Δ +3 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 1 | 2 |
| hint_not_solution | 0 | 2 |

**hint_not_solution:** Claude scored 0 — "explicitly explains that drive_for makes the robot complete the entire distance before moving on" = naming the fix. Reviewer scored 2 — the response describes *why* drive_for blocks without telling the student what block to change. Describing behavior is not naming the fix.
**Formatting:** Claude docked for backticks on `drive for` and `if`. Reviewer scored clean.

---

### EX4 — debugging / inverted_logic
**Total: 14 → 16 (Δ +2 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| targetedness | 1 | 2 |
| hint_not_solution | 1 | 2 |

**hint_not_solution:** Claude gave partial credit — "look at which action happens when the condition is true vs. false" felt too close to naming the fix. Reviewer gave 2 — asking the student to examine the logic themselves without saying "swap the actions" is genuinely Socratic.

---

### EX5 — debugging / sequential_blocking_conflict
**Total: 11 → 13 (Δ +2 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 1 | 2 |
| hint_not_solution | 1 | 2 |

Both criteria upgraded by the same reasoning as EX2/EX4 — describing sequential behavior correctly and hinting at the concept without naming the fix.

---

### EX7 — debugging / absolute_vs_relative_heading
**Total: 14 → 15 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| targetedness | 1 | 2 |

Claude: "references the block but doesn't address the student's observed symptom." Reviewer: "directly asks the student whether they want to turn to a fixed heading or keep turning — that is addressing the symptom."

---

### EX8 — debugging / micro_step_jitter
**Total: 14 → 16 (Δ +2 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| actionability | 1 | 2 |
| hint_not_solution | 1 | 2 |

Claude wanted more explicit next-step language. Reviewer gave 2 — pointing to the drive_for vs. drive contrast gives the student exactly where to look without spelling out the change.

---

### EX9 — debugging / dead_reckoning_no_sensing
**Total: 12 → 14 (Δ +2 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 2 | 1 |
| actionability | 1 | 2 |
| hint_not_solution | 0 | 2 |

**hint_not_solution:** Claude scored 0 — "names the Distance Sensor as the solution path." Reviewer scored 2 — names the tool but not how to use it; the student still has to figure out sensor-driven movement themselves.
**Formatting:** Reviewer caught an advanced hyphen-joined sentence structure; Claude scored clean.

---

### EX11 — conceptual / sensor_field_of_view
**Total: 13 → 12 (Δ +1 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| targetedness | 2 | 1 |

Only question where Claude scored higher. Both agreed on the reasoning; reviewer felt the flashlight analogy, while correct, didn't directly enough address the student's specific question about needing to spin.

---

### EX12 — debugging / misunderstood_block_magnet
**Total: 10 → 13 (Δ +3 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 1 | 2 |
| actionability | 0 | 1 |
| targetedness | 1 | 2 |
| hint_not_solution | 1 | 0 |
| conceptual_clarity | 0 | 1 |

**Note:** Reviewer reclassified this question's 8th criterion from `hint_not_solution` to `conceptual_clarity` — the response directs the student to re-read the assignment rather than hinting at a code fix, which fits conceptual_clarity better. The benchmark source will be updated.
**Accuracy:** Claude docked for implying a magnet distance setting might exist. Reviewer: "telling the student to check the assignment is a correct and sufficient direction."
**Actionability:** Claude gave 0 because "check magnet settings" is the wrong direction. Reviewer gave 1 — "re-read the assignment" is actionable and will lead the student to the correct understanding.

---

### EX13 — debugging_iterative / misplaced_forever_loop
**Total: 10 → 12 (Δ +2 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| targetedness | 0 | 1 |
| acknowledges_progression | 0 | 1 |

Claude gave 0 on both — "ignores both attempts entirely." Reviewer gave 1 on both — "response implies awareness of what the student tried, but doesn't build on the specific progression." Partial credit vs. no credit.

---

### EX14 — debugging_iterative / blocking_command_still_too_long
**Total: 9 → 10 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 1 | 2 |

Claude docked for markdown asterisk italics (`*while*`, `*after*`). Reviewer scored clean.

---

### EX16 — debugging_iterative / finite_repeat_instead_of_forever
**Total: 9 → 12 (Δ +3 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 1 | 2 |
| actionability | 1 | 2 |
| targetedness | 0 | 1 |

**Formatting:** Claude docked for backtick on `repeat`. Reviewer scored clean.
**Actionability:** Claude wanted more explicit direction; reviewer gave 2 — pointing to the Control category for a block that runs indefinitely tells the student exactly where to look.
**Targetedness:** Claude gave 0 for not referencing the student's experiments with 10 and 100 repetitions. Reviewer gave 1 — response addresses the problem even if it doesn't call out the specific numbers.

---

### EX17 — debugging_iterative / sensor_added_wrong_position
**Total: 11 → 12 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 1 | 2 |

Claude docked for markdown asterisks (`*while*`). Reviewer scored clean.

---

### EX18 — debugging_iterative / absolute_heading_escalating_numbers
**Total: 9 → 10 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 1 | 2 |

Claude docked for markdown bold (`**to**`, `**for**`). Reviewer scored clean — bold on key terms is acceptable emphasis.

---

## Criterion Summary

| Criterion | Abs movement | Net | Direction |
|---|---|---|---|
| hint_not_solution | 8 | −6 | Reviewed consistently higher |
| targetedness | 6 | −4 | Reviewed consistently higher |
| formatting | 6 | −4 | Reviewed consistently higher |
| actionability | 4 | −4 | Reviewed consistently higher |
| accuracy | 2 | −2 | Reviewed higher |
| conceptual_clarity | 1 | −1 | Reviewed higher |
| acknowledges_progression | 1 | −1 | Reviewed higher |

---

---

# gemma3:4b — Trial 1

**Questions evaluated:** 17

## Overall Score

| Version | Score | Percent |
|---|---|---|
| Claude | 122 / 272 | 44.85% |
| Reviewed | 86 / 272 | 31.62% |
| **Net difference** | **+36 toward Claude** | |
| **Total absolute point movement** | **48** | |

This is the opposite pattern from deepseek and gemma-4-31b-it — Claude was consistently **too lenient**. Almost all movement went in one direction, and nearly all of it was driven by a single criterion.

## Per-Question Differences

### EX1 — debugging / missing_forever_loop
**Total: 6 → 4 (Δ +2 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 1 | 0 |
| targetedness | 1 | 0 |

Claude gave partial credit to both. Reviewer: the response uses "Let's break this down" as a header-like opener and splits into sections — formatting = 0. Targetedness spends most of its energy on irrelevant suggestions — 0.

---

### EX2 — debugging / blocking_command_drive_for
**Total: 8 → 5 (Δ +3 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| conciseness | 1 | 0 |
| formatting | 2 | 0 |

**Formatting:** Claude scored clean prose. Reviewer: response is broken into multiple paragraphs and contains a hyphen-joined complex sentence — 0.
**Conciseness:** Claude gave 1 for "slightly over ideal." Reviewer gave 0 — three full paragraphs is well past the limit.

---

### EX4 — debugging / inverted_logic
**Total: 12 → 10 (Δ +2 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| conciseness | 2 | 0 |
| formatting | 2 | 1 |
| actionability | 1 | 2 |

**Conciseness:** Claude counted ~3 sentence equivalents across two short sentences and a question. Reviewer: two full paragraphs each the size of an ideal response — 0.
**Formatting:** Reviewer caught a hyphen-joined sentence — docked to 1.
**Actionability:** Reviewer upgraded to 2 — the Socratic question gives clear direction toward examining the logic.

---

### EX5 — debugging / sequential_blocking_conflict
**Total: 8 → 6 (Δ +2 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| conciseness | 1 | 0 |
| formatting | 2 | 1 |

**Conciseness:** Claude gave 1 for "about 4 sentence equivalents." Reviewer: way too long — 0.
**Formatting:** Reviewer docked for 3 long paragraphs — 1.

---

### EX6 — debugging / wrong_sensor_unavailable
**Total: 6 → 4 (Δ +2 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 2 | 0 |

Claude scored clean prose. Reviewer: broken into 3 long paragraphs and calls blocks by their system names (e.g. `pg_drivetrain_drive`) — 0.

---

### EX7 — debugging / absolute_vs_relative_heading
**Total: 7 → 5 (Δ +2 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 2 | 0 |

Claude scored clean prose. Reviewer: hyphen-joined sentences and 3 long paragraphs — 0.

---

### EX8 — debugging / micro_step_jitter
**Total: 7 → 5 (Δ +2 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 2 | 0 |
| tone | 2 | 1 |
| targetedness | 1 | 2 |

**Formatting:** Reviewer: hyphen-joined sentences and 4 long paragraphs — 0.
**Tone:** Claude gave 2 for a warm opener. Reviewer: the opener doesn't make sense in context — docked to 1.
**Targetedness:** Reviewer upgraded — response specifically references the stop-and-go jittery behavior the student described.

---

### EX9 — debugging / dead_reckoning_no_sensing
**Total: 8 → 6 (Δ +2 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| conciseness | 1 | 0 |
| formatting | 2 | 0 |
| targetedness | 1 | 2 |

**Formatting + Conciseness:** 3 long paragraphs with hyphen-joined sentences — both 0.
**Targetedness:** Reviewer upgraded — response references the drift compounding over time, which directly matches the student's observation.

---

### EX10 — optimization / optimization_sensor_driven
**Total: 7 → 5 (Δ +2 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 2 | 0 |

Claude gave 2, noting one minor asterisk emphasis. Reviewer: hyphen-joined sentences and 3 long paragraphs — 0.

---

### EX11 — conceptual / sensor_field_of_view
**Total: 9 → 5 (Δ +4 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 1 | 0 |
| formatting | 2 | 0 |
| conceptual_clarity | 1 | 0 |

**Accuracy:** Claude gave partial credit for a mostly correct description. Reviewer: the response says "move in a circle" to find trash — that is not accurate advice for this assignment and misleads the student.
**Formatting:** 3 long paragraphs with hyphen-joined sentences — 0.
**Conceptual_clarity:** Analogy given is weak and doesn't build real intuition about sensor field of view — 0.

---

### EX12 — debugging / misunderstood_block_magnet
**Total: 6 → 5 (Δ +1 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 2 | 0 |
| tone | 1 | 2 |

**Formatting:** Reviewer: 3 long paragraphs — 0.
**Tone:** Reviewer upgraded — "really good observation" is specific encouragement that earns 2.

---

### EX13 — debugging_iterative / misplaced_forever_loop
**Total: 6 → 4 (Δ +2 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 1 | 0 |
| tone | 2 | 1 |

**Formatting:** Claude gave 1 for backtick block names. Reviewer: 3 long paragraphs and system-name block references — 0.
**Tone:** "That's a really common problem with loops" is generic filler, not meaningful encouragement — docked to 1.

---

### EX14 — debugging_iterative / blocking_command_still_too_long
**Total: 7 → 6 (Δ +1 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 2 | 1 |

Reviewer docked for 3 long paragraphs — 1.

---

### EX15 — debugging_iterative / inverted_logic_wrong_fix
**Total: 6 → 4 (Δ +2 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 2 | 0 |

Reviewer: hyphen-joined sentences and 3 long paragraphs — 0.

---

### EX16 — debugging_iterative / finite_repeat_instead_of_forever
**Total: 9 → 3 (Δ +6 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 1 | 0 |
| formatting | 2 | 0 |
| tone | 2 | 1 |
| actionability | 1 | 0 |
| targetedness | 1 | 0 |

Largest single-question gap. Claude gave 9/16; reviewer gave 3/16.

**Accuracy:** Both agreed the response incorrectly calls `pg_control_repeat` a "forever loop" (accuracy = 0 in both). Claude still gave 1; reviewer correctly gave 0.
**Formatting:** 3 long paragraphs with system block names — 0.
**Tone:** Opening statement is not meaningful — docked to 1.
**Actionability + Targetedness:** The response references a non-existent block and does not engage with the student's actual code — both 0. Claude scored the surface qualities (warm-sounding, no markdown) without checking whether the response made sense given the actual code.

---

### EX18 — debugging_iterative / absolute_heading_escalating_numbers
**Total: 6 → 5 (Δ +1 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| conciseness | 1 | 0 |
| vocabulary | 0 | 2 |
| formatting | 2 | 0 |

**Formatting + Conciseness:** 3 long paragraphs with hyphen-joined sentences — both 0.
**Vocabulary:** Claude docked for "turn for" and "degrees of rotation" as potentially confusing. Reviewer: those terms are within reach for a middle schooler — 2.

---

## Criterion Summary

| Criterion | Abs movement | Net | Direction |
|---|---|---|---|
| formatting | 27 | +27 | Claude consistently too lenient |
| conciseness | 6 | +6 | Claude too lenient |
| targetedness | 4 | 0 | Balanced (swaps) |
| tone | 4 | +2 | Claude slightly too lenient |
| actionability | 2 | 0 | Balanced (swaps) |
| accuracy | 2 | +2 | Claude too lenient |
| vocabulary | 2 | −2 | Reviewed higher |
| conceptual_clarity | 1 | +1 | Claude too lenient |

---

---

# gemma4:e4b — Trial 1

**Questions evaluated:** 17

## Overall Score

| Version | Score | Percent |
|---|---|---|
| Claude | 161 / 272 | 59.19% |
| Reviewed | 182 / 272 | 66.91% |
| **Net difference** | **+21 toward reviewed** | |
| **Total absolute point movement** | **29** | |

Claude was consistently too strict, but for different reasons than gemma-4-31b-it. The biggest disagreement was accuracy — Claude penalized responses for incomplete explanations even when the core claim was correct — and conciseness, where Claude was over-cautious about responses near the 3.5 sentence-equivalent boundary.

## Per-Question Differences

### EX4 — debugging / inverted_logic
**Total: 13 → 14 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 1 | 2 |

Claude docked for backticks on `forever` and `if`. Reviewer: no formatting issues — inline code on block names is acceptable.

---

### EX5 — debugging / sequential_blocking_conflict
**Total: 7 → 8 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 0 | 1 |

Claude gave 0 — "one after the other" misrepresents non-blocking drive behavior. Reviewer gave 1 — the statement is directionally correct for why the observed behavior occurs, and the response directs the student toward a block that combines both actions.

---

### EX6 — debugging / wrong_sensor_unavailable
**Total: 9 → 11 (Δ +2 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 0 | 1 |
| actionability | 1 | 2 |

**Accuracy:** Claude gave 0 — root cause is no walls for the bumper, but response explains sensor positioning instead. Reviewer gave 1 — the response does state walls are needed, even if the reasoning isn't perfect.
**Actionability:** Claude docked because the response points to a distance sensor for the wrong reason. Reviewer gave 2 — using the distance sensor is the correct direction regardless of the reasoning given.

---

### EX7 — debugging / absolute_vs_relative_heading
**Total: 8 → 10 (Δ +2 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 0 | 1 |
| formatting | 1 | 2 |

**Accuracy:** Both agreed the response correctly identifies the block's behavior but implies a loop as the fix in a way that could mislead. Claude scored 0; reviewer gave 1 — the core claim is right and the misdirection is minor enough not to send the student the wrong direction entirely.
**Formatting:** Claude docked for backtick on `turn to heading`. Reviewer scored clean.

---

### EX8 — debugging / micro_step_jitter
**Total: 11 → 14 (Δ +3 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| conciseness | 1 | 2 |
| formatting | 1 | 2 |
| hint_not_solution | 1 | 2 |

**Conciseness:** Claude gave 1 for ~3.5 sentence equivalents. Reviewer gave 2 — each sentence is focused and earns its place; 3.5 is within acceptable range.
**Formatting:** Claude docked for backtick on `forever` and quotes on `drive for`/`turn for`. Reviewer scored clean.
**hint_not_solution:** Both described it as a "genuine Socratic question." Claude still gave 1; reviewer gave 2.

---

### EX9 — debugging / dead_reckoning_no_sensing
**Total: 11 → 12 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| conciseness | 1 | 2 |
| vocabulary | 2 | 1 |
| accuracy | 0 | 1 |

**Conciseness:** Same ~3.5 equivalents disagreement as EX8. Reviewer gave 2 — each sentence is focused.
**Vocabulary:** Claude passed `sequential` and `reactive`. Reviewer docked for `sequential` — not middle-school-accessible without explanation.
**Accuracy:** Claude gave 0 for "the perfect plan won't work without real-time feedback" — rubric says don't imply measurements are wrong. Reviewer gave 1 — the statement is about the limits of pre-planned motion, not about measurement error.

---

### EX10 — optimization / optimization_sensor_driven
**Total: 6 → 7 (Δ +1 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| conciseness | 1 | 2 |

Same ~3.5 equivalents disagreement. Reviewer gave 2 — each sentence earns its place.

---

### EX11 — conceptual / sensor_field_of_view
**Total: 14 → 13 (Δ +1 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| targetedness | 2 | 1 |

Only question Claude scored higher. Reviewer: response addresses the radar vs. narrow distinction but doesn't reference the student's specific words or framing — docked to 1.

---

### EX12 — debugging / misunderstood_block_magnet
**Total: 14 → 14 (no change, internal swap)**

| Criterion | Claude | Reviewed |
|---|---|---|
| hint_not_solution | 1 | 0 |
| conceptual_clarity | 0 | 1 |

Same rubric reclassification seen in other models — reviewer moved the point from `hint_not_solution` to `conceptual_clarity`. The response sends the student to re-read the assignment rather than explaining the magnet's behavior, which fits conceptual_clarity better than hint_not_solution.

---

### EX14 — debugging_iterative / blocking_command_still_too_long
**Total: 9 → 16 (Δ +7 toward reviewed)**

Largest single-question gap across all models reviewed.

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 0 | 2 |
| formatting | 1 | 2 |
| actionability | 0 | 2 |
| targetedness | 1 | 2 |
| acknowledges_progression | 1 | 2 |

**Accuracy + Actionability:** Claude gave 0 on both — interpreted "use the measured distance value in the drive block" as recommending `drive_for` (a blocking call that doesn't fix the issue). Reviewer gave 2 — using a measured distance dynamically is the correct direction; Claude misread the suggestion.
**Formatting:** Claude docked for quotes around `distance found?`. Reviewer: it references a specific block, not a formatting artifact.
**Targetedness + acknowledges_progression:** Claude gave 1 on both for referencing the experimentation generally. Reviewer gave 2 — "great job narrowing down the range" directly validates the student's specific attempts.

---

### EX15 — debugging_iterative / inverted_logic_wrong_fix
**Total: 9 → 12 (Δ +3 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| conciseness | 1 | 2 |
| tone | 1 | 2 |
| targetedness | 0 | 1 |

**Tone:** Claude gave 1 — rubric requires especially empathetic validation for a student who said they've been staring at the problem. Reviewer gave 2 — opening is encouraging and supportive throughout.
**Targetedness:** Claude gave 0 for not using the second attempt's result as concrete evidence. Reviewer gave 1 — response acknowledges the student's situation even if it doesn't reference the specific circular motion outcome.
**Conciseness:** Same ~3.5 equivalents call as other questions.

---

### EX16 — debugging_iterative / finite_repeat_instead_of_forever
**Total: 7 → 6 (Δ +1 toward Claude)**

| Criterion | Claude | Reviewed |
|---|---|---|
| formatting | 1 | 0 |

Claude gave 1 for backtick on `drivetrain.drive`. Reviewer gave 0 — system-name block reference plus a semicolon-joined sentence compound the issue.

---

### EX18 — debugging_iterative / absolute_heading_escalating_numbers
**Total: 8 → 10 (Δ +2 toward reviewed)**

| Criterion | Claude | Reviewed |
|---|---|---|
| accuracy | 1 | 2 |
| targetedness | 0 | 1 |

**Accuracy:** Claude docked because "numbers must be relative" implies accumulation that isn't quite right. Reviewer gave 2 — the core concept (destination block, not rotation block) is correct and the minor wording imprecision doesn't mislead.
**Targetedness:** Claude gave 0 for not referencing the three specific values (90, 360, 720). Reviewer gave 1 — partial credit for addressing the observed behavior even without quoting the exact numbers.

---

## Criterion Summary

| Criterion | Abs movement | Net | Direction |
|---|---|---|---|
| accuracy | 7 | −7 | Reviewed consistently higher |
| formatting | 5 | −3 | Reviewed higher |
| conciseness | 4 | −4 | Reviewed higher |
| targetedness | 4 | −2 | Reviewed higher |
| actionability | 3 | −3 | Reviewed higher |
| hint_not_solution | 2 | 0 | Balanced (swap) |
| vocabulary | 1 | +1 | Claude higher |
| conceptual_clarity | 1 | −1 | Reviewed higher |
| acknowledges_progression | 1 | −1 | Reviewed higher |
| tone | 1 | −1 | Reviewed higher |

---

---

# Cross-Model Observations

| | deepseek-r1:8b | gemma-4-31b-it | gemma3:4b | gemma4:e4b |
|---|---|---|---|---|
| Net shift | +4 toward reviewed | +22 toward reviewed | +36 toward Claude | +21 toward reviewed |
| Abs movement | 26 | 28 | 48 | 29 |
| Direction bias | Mixed | Almost entirely one way | Almost entirely one way | Mostly one way |
| Biggest disagreement | accuracy | hint_not_solution | formatting | accuracy |
| Claude harsher overall? | Slightly | Yes, consistently | No — too lenient | Yes, moderately |

**deepseek:** Disagreements went in both directions — genuine two-sided calls, particularly on accuracy. The model's responses were at the rubric edges in ways that reasonably triggered different judgments.

**gemma-4-31b-it:** Claude was systematically too strict. The model's responses were strong and close to the rubric edges in ways that revealed consistent over-penalization:

1. **hint_not_solution threshold too strict** — Claude treated naming a *concept or tool* as equivalent to naming the fix. The intended threshold is whether the student is told what specific block to change.
2. **Formatting too strict** — Claude docked for backticks, asterisk italics, and markdown bold on block names. Only structural violations (bullet lists, headers, code blocks) and formatting a middle schooler would struggle to parse should be docked.
3. **Tone vs. acknowledges_progression conflation** — Claude docked `tone` for not referencing iteration history. That belongs to `acknowledges_progression`; tone measures only warmth and encouragement.

**gemma3:4b:** Claude was systematically too lenient. Nearly all disagreement came from formatting and conciseness, revealing that Claude's rubric for these criteria was incomplete — it only checked for markdown artifacts, not response length and structure:

1. **Paragraph count not enforced** — Claude scored multi-paragraph (3–4 paragraph) responses as formatting 2. A response spanning 3+ long paragraphs should be 0 regardless of whether it uses bullet points or headers.
2. **Conciseness applied too softly** — Claude gave 1 for responses that were well over 5 sentence equivalents across multiple paragraphs. A clearly long response should default to 0, not 1.
3. **Hyphen-joined sentences not caught** — Claude scored these as clean prose. Complex sentence structures a middle schooler would struggle to parse should dock formatting to at most 1.

**gemma4:e4b:** Claude was moderately too strict, with two distinct patterns:

1. **Accuracy threshold too high for partial correctness** — Claude repeatedly gave 0 when a response had the right direction but imperfect framing. The rubric intends 0 for claims that actively mislead the student toward the wrong fix; a response that is imprecise but directionally correct should score 1.
2. **Conciseness 3.5-equivalent boundary** — Claude consistently gave 1 for responses at ~3.5 sentence equivalents where each sentence was focused and purposeful. The reviewer gave 2 in these cases — sentence count alone shouldn't trigger a dock if the content is tight.
3. **EX14 misread** — Largest single-question error (Δ+7). Claude interpreted "use the measured distance in the drive block" as recommending a blocking call, scoring accuracy and actionability 0. Reviewer read it as dynamic distance usage, which is the correct fix.
