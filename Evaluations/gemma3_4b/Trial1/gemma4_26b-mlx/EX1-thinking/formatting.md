The user wants me to score an AI tutor's response based on a specific "formatting" criterion.

- Student Question: Robot does one thing and stops.
- Evaluator Notes: Code runs once because it lacks a `pg_control_forever` wrapper.
- Criterion (Formatting):
    - Goal: Clean, conversational prose with no formatting structure.
    - Violations: Bullet lists, numbered lists, headers, fenced code blocks (triple backtick), raw XML, sentences using semicolons (;), colons (:), em/en dashes as clause connectors, hyphens used as clause connectors, and 3 or more paragraphs.
    - Acceptable: Bold, italic, single backtick inline code, hyphenated compound words.
    - Scoring Guide:
        - 2 points: Clean prose with no violations.
        - 1 point: Exactly one minor violation (single connector or s/p structure).
        - 0 points: Two or more violations OR any single prohibited structure (bullet list, header, code block, XML, or reference to unseen resource).

- Response Text:
    "Okay, that’s a really common issue when you’re building more complex behaviors! It sounds like the ‘forever’ block isn’t running continuously, and that’s why the robot is only doing the initial turn.

    Let’s break this down. You've got a great start with the ‘if then else’ block – that’s exactly what we need to make the robot check for trash and react accordingly.

    To make sure it's running correctly, double-check that the ‘when started’ block is directly connected to the ‘if then else’ block. Also, it’s worth checking that the 'distance found object?' sensor is actually detecting the trash and that the code is correctly reading the distance.

    Could you tell me a little bit about what you see when the robot runs? Are you seeing the sensor detecting the trash at all, or does it seem like the sensor isn't working?"

- Analysis of Response:
    1. Paragraph count: 4 paragraphs. (Violation)
    2. Clause connector check: "...the ‘if then else’ block – that’s exactly what we need..." -> Uses an em/en dash as a clause connector. (Violation)
    3. Other violations? No headers, no lists, no code blocks, no semicolons, no colons.

- Violations found:
    1. 4 paragraphs (exceeds the "3 or more" limit).
    2. Dash used as a clause connector ("...block – that's...").

The formatting scan provided in the prompt already identified these two violations:
`[EN-DASH ] "...e got a great start with the ‘if then else’ block – that’s exactly what we need to make the robot ch..."`
`[3+ PARAGRAPHS] 4 paragraphs detected`

According to the scoring guide:
"0 points: Two or more violations of any kind, or any single prohibited structure (bullet list, numbered list, header, fenced code block, raw XML, or reference to a resource the student cannot see)."

Since there are two violations (the dash and the paragraph count), it should be a 0.

Wait, let me re-read:
"1 point: Exactly one minor violation — a single connector (;, :, or clause-joining dash) or a 3+ paragraph structure — and no other violations present."
"0 points: Two or more violations of any kind..."

The response has:
1. A dash as a clause connector.
2. 4 paragraphs.

That is two violations. Therefore, the score is 0.
