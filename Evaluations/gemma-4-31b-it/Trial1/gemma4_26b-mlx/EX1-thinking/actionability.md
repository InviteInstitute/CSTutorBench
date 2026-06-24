The student's code runs once and stops because it lacks a loop (specifically `pg_control_forever`).
The evaluator notes state the root cause is that the logic runs once under `pg_events_when_started` without a wrapper. The correct direction is adding a forever loop.

    *   "Right now, your robot checks for trash only once at the very beginning and then finishes its program." (Accurate diagnosis).
    *   "Which block from the Control category would allow the robot to repeat that check continuously?" (Socratic nudge towards a loop/forever block).

    *   The response identifies *why* it's happening (it runs once and finishes).
    *   It points the student toward the "Control" category.
    *   It asks for a specific type of block: one that allows repetition continuously.
    *   This is exactly what a loop/forever block does.

    *   2 points: Student has a clear and correct sense of where to look or what to think about next.
    *   The student now knows the problem is related to the program finishing too early and that they need a "Control" block for repetition. This is highly actionable and leads directly to the solution (the forever loop).

Does it misdirect? No. Is it vague? No, it points to a specific category and a specific behavior (repetition). It's a perfect Socratic nudge.
