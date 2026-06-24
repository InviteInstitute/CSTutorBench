The user wants me to score an AI tutor's response based on a specific "formatting" criterion.

- Student Question: Robot does one thing and stops. Why isn't it checking for trash?
- Evaluator Notes: Code runs once because it lacks a loop (`pg_control_forever`). Nudge student toward repetition/looping.
- Criterion (Formatting):
    - Goal: Clean, conversational prose with no formatting structure.
    - Violations (Score 0): Bullet lists, numbered lists, headers, fenced code blocks, raw XML, sentences using semicolons (;), colons (:), em/en dashes as clause connectors, hyphens used as clause connectors, or 3+ paragraphs. Referencing unseen resources scores 0 immediately.
    - Score 1: Exactly one minor violation (single connector like ; : or dash, or 3+ paragraphs).
    - Score 2: Clean prose with no violations.
- Formatting Scan provided in prompt:
    - Definite violation: `[EN-DASH] "Okay, I see what you've done – you're using an "if/else" block..."`

- Response text:
  "Okay, I see what you've done – you're using an "if/else" block, which is a great start to making decisions! It sounds like the robot is only checking for trash *once* at the very beginning. 

  Think about what happens right after the robot either drives forward or turns. Is there anything that would make it check for trash again? How could you make it loop back and keep checking?"

- Analysis of response:
    1. Paragraph count: 2 paragraphs. (Not a violation).
    2. Punctuation/Connectors: "Okay, I see what you've done – you're using an "if/else" block..." -> The dash (`–`) is used as a clause connector between "what you've done" and "you're using". This is explicitly listed as a violation in the criterion ("em/en dashes as clause connectors").
    3. Other violations: No bullet lists, no headers, no code blocks, no semicolons, no colons.

- Scoring decision:
    - There is exactly one violation (the en-dash used as a clause connector).
    - According to the scoring guide: "1 point: Exactly one minor violation — a single connector (;, :, or clause-joining dash) ... and no other violations present."

The score should be 1.
