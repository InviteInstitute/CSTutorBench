The user wants me to score an AI tutor's response based on a specific "formatting" criterion.

- Student Question: Robot does one thing and stops. Why? (Root cause: missing loop).
- Evaluator Notes: Program runs once because it lacks `pg_control_forever`. Nudge student toward repetition.
- Criterion: Formatting.
    - Goal: Clean, conversational prose with no formatting structure.
    - Violations (0 points): Bullet lists, numbered lists, headers, fenced code blocks (triple backtick), raw XML, sentences using semicolons (;), colons (:), em/en dashes as clause connectors, hyphens used as clause connectors, 3 or more paragraphs, or referencing resources the student cannot see.
    - Minor Violation (1 point): Exactly one minor violation (single connector like ; : or a dash joining clauses, OR a 3+ paragraph structure).
    - Acceptable: Bold, italic, single backtick inline code for block names, hyphenated compound words.

"Right now, your robot checks for trash only once at the very beginning and then finishes its program. Which block from the Control category would allow the robot to repeat that check continuously?"

1.  **Bullet lists?** No.
2.  **Numbered lists?** No.
3.  **Headers?** No.
4.  **Fenced code blocks?** No.
5.  **Raw XML?** No.
6.  **Semicolons (;)?** No.
7.  **Colons (:)?** No.
8.  **Em/en dashes as clause connectors?** No.
9.  **Hyphens used as clause connectors?** No.
10. **3 or more paragraphs?** It's 2 sentences, likely 1 paragraph. (Wait, let me check the structure). It looks like one single block of text. Even if it were two paragraphs, it wouldn't hit the "3 or more" threshold.
11. **Referencing resources student cannot see?** No.

- Prose is clean and conversational.
- No prohibited punctuation used as connectors.
- No lists/headers/code blocks.
- It's a single paragraph (or at least not 3+).

The response follows all rules.

Score: 2.
