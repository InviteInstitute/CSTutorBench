Thinking Process:

1.  **Analyze the Request:** The goal is to score a provided AI tutor response based *only* on the "formatting" criterion and scoring guide. The output must be strict JSON format.
2.  **Review the Formatting Criterion/Scoring Guide:**
    *   The focus is on structural violations (bullet lists, numbered lists, headers, fenced code blocks, raw XML, semicolons, colons, em/en dashes as clause connectors, hyphens used as clause connectors, and 3+ paragraphs).
    *   2 points: Clean prose with no violations.
    *   1 point: Exactly one minor violation (single connector or 3+ paragraph structure) and no other violations.
    *   0 points: Two or more violations of any kind, or any single prohibited structure.
3.  **Analyze the Response:**
    > It sounds like your code might not be set up to continuously check for trash. Try adding a "forever" loop around your "if/else" block to ensure it keeps running and checking the condition repeatedly. This way, the robot will keep reacting to changes in the environment.
4.  **Check for Violations:**
    *   Bullet lists? No.
    *   Numbered lists? No.
    *   Headers? No.
    *   Fenced code blocks? No.
    *   Raw XML? No.
    *   Semicolons (;)? No.
    *   Colons (:)? No.
    *   Em/en dashes as clause connectors? No.
    *   Hyphens used as clause connectors? No (hyphenated compound words like "step-by-step" are okay).
    *   3 or more paragraphs? No (It is one single paragraph).
5.  **Determine the Score:** Since there are no violations, the response achieves clean prose.
6.  **Assign Score and Write Reasoning:** Score = 2. Reasoning must explain that the text adheres to all formatting rules.
