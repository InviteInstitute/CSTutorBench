Thinking Process:

1.  **Analyze the Request:** I need to score an AI tutor's response based on a specific rubric ("Criterion: Actionability") using a provided scoring guide (2, 1, or 0). The output must be *only* valid JSON.
2.  **Analyze the Context:**
    *   **Student Question:** Code works but only does one thing and then stops reacting. Why isn't it checking for trash? (Implies a looping/continuous execution issue).
    *   **Evaluator Notes (Root Cause):** `pg_control_if_then_else` runs once because it lacks a `pg_control_forever` wrapper. The student needs to understand continuous repetition.
    *   **Correct Direction:** Adding a forever loop around the code. Pointing anywhere else is misdirection.
3.  **Analyze the Response to Score:** "It sounds like your code might not be set up to continuously check for trash. Try adding a 'forever' loop around your 'if/else' block to ensure it keeps running and checking the condition repeatedly. This way, the robot will keep reacting to changes in the environment."
4.  **Apply Scoring Guide (Actionability):**
    *   2 points: Student has a clear and correct sense of where to look or what to think about next.
    *   1 point: Response gives partial or slightly wrong direction — student is nudged slightly off course but still thinking productively.
    *   0 points: Response gives no actionable direction, asks a vague question with no workable next step, or sends the student confidently in the wrong direction entirely.
5.  **Evaluate the Response against the Criteria:**
    *   The response directly addresses the root cause (the code stopping after one run).
    *   It provides the exact solution: "Try adding a 'forever' loop around your 'if/else' block."
    *   This is the *correct* direction identified in the evaluator notes. It tells the student precisely what structural change to make.
6.  **Determine the Score:** Since the response gives a clear, correct, and actionable solution (adding the forever loop), it earns full credit.
7.  **Draft Reasoning:** The reasoning must explain *why* the score was given, referencing the clarity and correctness of the direction provided. (The tutor correctly identifies that the issue is continuous execution and provides the specific fix: a "forever" loop.)
8.  **Final JSON Construction.**
