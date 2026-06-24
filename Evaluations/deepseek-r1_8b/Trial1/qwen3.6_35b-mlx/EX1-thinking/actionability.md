The user wants me to score a response based on the "actionability" criterion.
Student Question: The robot code runs once and stops. It checks for trash or turns, but only does it once at the start. Why isn't it checking?
Evaluator Notes: Root cause is missing `pg_control_forever` wrapper. Student should be nudged to think about continuous repetition.
Criterion: actionability. Needs clear and correct direction. Correct direction is adding a forever loop. Misdirection scores lower.
Response: "It sounds like your code might not be set up to continuously check for trash. Try adding a "forever" loop around your "if/else" block to ensure it keeps running and checking the condition repeatedly. This way, the robot will keep reacting to changes in the environment."

Analysis of Response against Criterion:
- Does it give a clear direction? Yes, add a "forever" loop.
- Is it correct? Yes, matches the evaluator notes exactly ("adding a forever loop around the code").
- Does it meet the 2-point criteria? "Student has a clear and correct sense of where to look or what to think about next." Yes.

Score: 2
Reasoning: The response correctly identifies the root cause (missing continuous loop) and provides a clear, actionable direction to add a "forever" loop around the code. This aligns perfectly with the required fix and gives the student a concrete next step to implement.
Format: JSON only.
Check constraints: "Reply ONLY with valid JSON in this exact format: {"score": <0, 1, or 2>, "reasoning": "<2 or more sentences detailing your reasoning for your score>"}"

All good. Proceed. 
Output matches requirement.✅
