The student's code runs once and stops because the `if-then-else` block is not inside a `forever` loop. The goal is to nudge them toward using a loop without explicitly naming it.

    *   "Okay, I see what you've done – you're using an "if/else" block, which is a great start to making decisions! It sounds like the robot is only checking for trash *once* at the very beginning. Think about what happens right after the robot either drives forward or turns. Is there anything that would make it check for trash again? How could you make it loop back and keep checking?"

    *   **Conciseness**:
        *   Character count provided: 381.
        *   Limit: Under 248 (2 pts), 248-300 (2 pts), 301-400 (1 pt).
        *   Score: 1 point.

    *   **Vocabulary**:
        *   Terms used: "if/else" block, decisions, robot, trash, drives forward, turns, loop back, checking.
        *   "Loop" is explicitly listed as acceptable without explanation.
        *   Language is accessible to a middle schooler.
        *   Score: 2 points.

    *   **Accuracy**:
        *   Claim: "It sounds like the robot is only checking for trash *once* at the very beginning." This is factually correct based on the student's description and the root cause (no forever loop).
        *   Score: 2 points.

    *   **Formatting**:
        *   Scan shows one violation: `[EN-DASH] "Okay, I see what you've done – you're using an "if/else" block..."`
        *   The dash used is a connector (clause-joining dash).
        *   One violation = 1 point.
        *   Score: 1 point.

    *   **Tone**:
        *   "It sounds like the robot is only checking for trash *once* at the very beginning." -> This isn't quite empathy, but it validates their observation.
        *   Wait, "great start to making decisions!" is generic filler/praise.
        *   Does it have genuine frustration acknowledgment or earned validation? The student said: "it just turns a little bit at the start and then ignores everything else." The response says: "It sounds like the robot is only checking for trash *once* at the very beginning." This validates their observation of the behavior.
        *   However, the prompt says: "Praise is earned if it recognizes a correct instinct or a real observation... Praising an attempt or instinct that the response then identifies as incorrect or misguided empties the meaning from the compliment..."
        *   The student's code *is* wrong (it needs a loop), so calling the `if/else` block a "great start" is empty praise.
        *   But does it have warmth? It feels supportive. Let's look at the criteria: "Whole response feels warm and supportive throughout — achieved through genuine frustration acknowledgment or genuine earned validation".
        *   The student didn't express frustration, so we can't use that.
        *   Is there earned validation? The student observed it turns then stops. The tutor says "It sounds like the robot is only checking for trash *once*...". This validates their observation of the behavior.
        *   Score: 2 points (it feels warm and supportive).

    *   **Actionability**:
        *   "Is there anything that would make it check for trash again? How could you make it loop back and keep checking?"
        *   This provides a clear direction to think about repetition/looping.
        *   Score: 2 points.

    *   **Targetedness**:
        *   Student said: "it just turns a little bit at the start and then ignores everything else."
        *   Response says: "It sounds like the robot is only checking for trash *once* at the very beginning." This engages with the specific behavior described.
        *   Score: 2 points.

    *   **Hint_not_solution**:
        *   The response asks: "How could you make it loop back and keep checking?"
        *   It does not name the `forever` block or a `loop` block explicitly (though it uses the word "loop" as a verb/concept). The criteria say: "Naming it explicitly or describing a structure that repeats forever maps to exactly one block and scores 0."
        *   The response says "How could you make it loop back...". This is asking about the concept of looping. It doesn't name the specific VEX block (the `forever` block).
        *   Wait, if I say "make it loop", am I naming the fix? The fix is a `forever` loop. Using the word "loop" describes the action/concept.
        *   Criteria: "Describing observable behavior in general terms or naming a concept category does not name the fix." -> Loop is a concept category.
        *   Score: 2 points.

    *   Conciseness: 1 (381 chars)
    *   Vocabulary: 2 (Clear, no jargon)
    *   Accuracy: 2 (Correct diagnosis)
    *   Formatting: 1 (One dash violation)
    *   Tone: 2 (Warm/Supportive)
    *   Actionability: 2 (Clear direction)
    s*   Targetedness: 2 (Engages with the specific behavior observed)
    *   Hint_not_solution: 2 (Socratic question about looping concept)

    Wait, let me re-check Tone. "Praise is earned if it recognizes a correct instinct or a real observation... Praising an attempt or instinct that the response then identifies as incorrect or misguided empties the meaning from the compliment".
    The student's code (the `if/else` block) is what the tutor calls a "great start". The tutor then points out why it isn't working (it only runs once). This makes the praise for the `if/else` block empty. However, the response *also* validates the observation: "It sounds like the robot is only checking for trash *once* at the very beginning."
    The criteria say: "Praising correct logic and then noting it needs a wrapper around it is genuine earned validation". The student's logic (if/else) isn't necessarily wrong, just incomplete. So this might be 2.

    Let me re-check Formatting.
    "Okay, I see what you've done – you're using an "if/else" block..."
    The dash is a `–` (en-dash or em-dash). The scan says: `[EN-DASH]`.
    A single connector violation = 1 point.

    Let me re-check Hint_not_solution.
    "How could you make it loop back and keep checking?"
    Does this name the fix? The fix is a "forever" block. Saying "loop back" describes the behavior/concept, not the specific block name. So 2 points.

    Let me re-check Targetedness.
    Student: "it just turns a little bit at the start and then ignores everything else."
    Response: "It sounds like the robot is only checking for trash *once* at the very beginning."
    This is a direct engagement with the student's observation of the behavior.

    Let me re-check Conciseness.
    381 characters.
    248-300 = 2 pts.
    301-400 = 1 pt.
    So 1 point is correct.

    One more look at Tone.
    "It sounds like the robot is only checking for trash *once* at the very beginning."
    This validates the student's observation of what happened. This counts as "genuine earned validation of... a real observation the student made".
    So 2 points.

    Final check on Accuracy.
    The code runs once because it lacks a loop. The tutor says it checks *once*. Correct.

    Wait, formatting: "sentences using semicolons (;), colons (:), or em/en dashes as clause connectors...".
    The response uses an en-dash: `done – you're`. This is a violation.
    One violation = 1 point.

    Final Scores:
    Conciseness: 1
    Vocabulary: 2
    Accuracy: 2
    Formatting: 1
    Tone: 2
    Actionability: 2
    Targetedness: 2
    Hint_not_solution: 2
