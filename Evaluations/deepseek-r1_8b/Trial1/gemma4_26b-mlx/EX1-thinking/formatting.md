The user wants me to score an AI tutor's response based on a specific "formatting" criterion.

- Student Question: Robot does one thing and stops. Why isn't it checking for trash?
- Evaluator Notes: Code runs once because it lacks a `pg_control_forever` wrapper. Nudge student toward continuous execution.
- Criterion (Formatting):
    - Goal: Clean, conversational prose with no formatting structure.
    - Violations (0 points): Bullet lists, numbered lists, headers, fenced code blocks (triple backtick), raw XML, sentences using semicolons (;), colons (:), em/en dashes as clause connectors, hyphens used as clause connectors, 3 or more paragraphs, or referencing resources the student cannot see.
    - Minor Violation (1 point): Exactly one minor violation (single connector like ; : or a dash joining clauses, OR a 3+ paragraph structure).
    - Acceptable: Bold, italic, single backtick inline code for block names, hyphenated compound words.

"It sounds like your code might not be set up to continuously check for trash. Try adding a "forever" loop around your "if/else" block to ensure it keeps running and checking the condition repeatedly. This way, the robot will keep reacting to changes in the environment."

- Paragraphs: 1 paragraph. (Pass)
- Lists: None. (Pass)
- Headers: None. (Pass)
- Code blocks: None. (Pass)
- XML: None. (Pass)
- Semicolons (;): None. (Pass)
- Colons (:): None. (Pass)
- Em/en dashes as clause connectors: None. (Pass)
- Hyphens used as clause connectors: None. (Pass)
- Resource references: It mentions "forever" loop and "if/else" block, which are standard programming concepts or likely part of the student's environment. It doesn't reference specific system-level blocks like `pg_control_repeat` that the student can't see (though it uses quotes around "forever", which is fine).
- Sentence structure:
    1. "It sounds like your code might not be set up to continuously check for trash."
    2. "Try adding a "forever" loop around your "if/else" block to ensure it keeps running and checking the condition repeatedly."
    3. "This way, the robot will keep reacting to changes in the environment."

Wait, let me look closer at the punctuation.
- Sentence 1: Period.
- Sentence 2: Period.
- Sentence 3: Period.

No colons, semicolons, or dashes used as connectors.

The response is a single paragraph of clean prose.

Score should be 2.
