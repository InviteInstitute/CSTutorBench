The student's code runs once and stops because it lacks a loop (specifically a `pg_control_forever` wrapper).

    *   Student asks why the robot isn't checking for trash after one action.
    *   Evaluator notes: The fix is wrapping the code in a forever loop. Naming it explicitly or describing a structure that repeats forever maps to exactly one block and scores 0.
    *   Criterion `hint_not_solution`:
        *   2 points: Socratic question (e.g., "what would make the robot keep checking?").
        *   1 point: States code only runs once or needs to repeat (reveals diagnosis without naming fix).
        *   0 points: Names a "forever" loop, wrapping structure, or specific block.

    *   "It sounds like your code might not be set up to continuously check for trash." (Diagnosis)
    *   "Try adding a 'forever' loop around your 'if/else' block..." (Names the fix explicitly).

    *   The response says: "Try adding a 'forever' loop...".
    *   According to the rubric: "Naming it [a forever loop] explicitly or describing a structure that repeats forever maps to exactly one block and scores 0."
    *   Therefore, the score should be 0.

    *   Score: 0
    *   Reasoning: The response explicitly names the solution ("adding a 'forever' loop") rather than guiding the student toward it through questions or observations about repetition. This violates the "hint_not_solution" rule which states that naming the specific block/structure results in a score of 0.
