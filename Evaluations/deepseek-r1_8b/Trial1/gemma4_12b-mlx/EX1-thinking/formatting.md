The student is asking why their robot code runs once and stops. The root cause is a missing `pg_control_forever` wrapper.

    *   Clean, conversational prose? Yes.
    *   No formatting structure (bullet lists, numbered lists, headers, fenced code blocks, raw XML)? Checked: None present.
    *   Sentences using semicolons (;), colons (:), or em/en dashes as clause connectors? Checked: None present.
    *   Hyphens used as clause connectors? Checked: None present (only "if/else" which is a slash, and no hyphens).
    *   3 or more paragraphs? Checked: Only 1 paragraph.
    *   Referencing resources the student cannot see (XML code, example solution, reference table, system-level block names like `pg_control_repeat`)? Checked: The response mentions "forever" loop and "if/else" block. It does *not* mention `pg_control_forever` or `pg_control_repeat`.

    *   Score 2: Clean prose with no violations.
    *   Score 1: Exactly one minor violation (semicolon, colon, clause-joining dash, or 3+ paragraphs).
    *   Score 0: Two or more violations OR any single prohibited structure (list, header, code block, XML, or reference to hidden resources).

    *   No lists? Yes.
    *   No headers? Yes.
    *   No fenced code blocks? Yes.
    *   No raw XML? Yes.
    *   No references to `pg_control_forever` or `pg_control_repeat`? The response says "forever" loop and "if/else" block. These are general programming terms, not the specific system-level names mentioned in the notes (like `pg_control_forever`).

    Wait, let me double check the "system-level block names".
    The note says: "Referencing resources the student cannot see (the XML code, the example solution, the reference table, system-level block names such as pg_control_repeat) scores 0 immediately."
    The response uses "forever" loop and "if/else" block. These are standard programming concepts.

    Let's check for punctuation:
    "It sounds like your code might not be set up to continuously check for trash. Try adding a "forever" loop around your "if/else" block to ensure it keeps running and checking the condition repeatedly. This way, the robot will keep reacting to changes in the environment."

    - No semicolons (;).
    - No colons (:).
    - No em/en dashes as clause connectors.
    - No hyphens used as clause connectors.
    - Only 1 paragraph.

    The response is clean prose.

    Wait, let me check the "hyphen" rule again: "hyphens used as clause connectors". There are no hyphens at all in the text.

    Is there any reference to hidden resources?
    "forever" loop - not a system-level block name like `pg_control_repeat`.
    "if/else" block - standard logic.

    The response seems perfectly clean according to the rubric.

    Score: 2.
