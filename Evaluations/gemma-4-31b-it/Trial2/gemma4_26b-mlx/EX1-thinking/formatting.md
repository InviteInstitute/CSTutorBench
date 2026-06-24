The user wants me to score an AI tutor's response based on a specific "formatting" criterion.

- Student Question: Robot does one thing and stops. Why isn't it checking for trash?
- Evaluator Notes: Code runs once because it lacks a loop (`pg_control_forever`). Nudge student toward repetition.
- Criterion (Formatting):
    - Goal: Clean, conversational prose with no formatting structure.
    - Violations (Score 0): Bullet lists, numbered lists, headers, fenced code blocks (triple backtick), raw XML, sentences using semicolons (;), colons (:), em/en dashes as clause connectors, hyphens used as clause connectors, and 3 or more paragraphs.
    - Also: Referencing resources the student cannot see scores 0 immediately.
    - Acceptable: Bold, italic, single backtick inline code for block names, hyphenated compound words.
    - Scoring Guide:
        - 2 points: Clean prose with no violations.
        - 1 point: Exactly one minor violation (single connector or 3+ paragraphs).
        - 0 points: Two or more violations OR any single prohibited structure (list, header, code block, XML, or referencing unseen resources).

"You have the logic for checking the sensor and moving down perfectly! Take a look at how your blocks are sequenced. Since the robot only checks the sensor once at the very start, what could you use to make it keep checking over and over again?"

- Paragraphs: 1 paragraph (Pass)
- Lists/Headers/Code Blocks/XML: None (Pass)
- Semicolons (;): None (Pass)
- Colons (:): None (Pass)
- Em/En dashes as clause connectors: None (Pass)
- Hyphens used as clause connectors: None (Pass)
- Referencing unseen resources: The response mentions "how your blocks are sequenced" and asks what they could use to make it check "over and over again". It doesn't mention specific system-level block names like `pg_control_repeat` or the XML code. (Pass)
- Sentence structure:
    1. "You have the logic for checking the sensor and moving down perfectly!"
    2. "Take a look at how your blocks are sequenced."
    3. "Since the robot only checks the sensor once at the very start, what could you use to make it keep checking over and over again?"

Wait, let me check for colons or semicolons in the response text provided.
"You have the logic for checking the sensor and moving down perfectly! Take a look at how your blocks are sequenced. Since the robot only checks the sensor once at the very start, what could you use to make it keep checking over and over again?"

No colons, no semicolons, no dashes used as connectors.
The text is clean prose.

One thing to check: "the logic for checking the sensor and moving down perfectly!" - This is fine.
"Take a look at how your blocks are sequenced." - Fine.
"Since the robot only checks the sensor once at the very start, what could you use to make it keep checking over and over again?" - Fine.

The response has 1 paragraph. It contains no prohibited formatting structures.

Score: 2.
