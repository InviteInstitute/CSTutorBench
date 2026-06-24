The user wants me to score an AI tutor's response based on a specific criterion: "conciseness".

Student is asking why their robot code runs once and stops. The root cause is that the logic isn't inside a loop (it needs `pg_control_forever`).

"Response should be under 248 characters. No padding, no over-explaining... Response character count: 454".
    *   Score 2: < 248 chars (or 248-300 if purposeful).
    *   Score 1: 301-400 chars (focused) or slightly above 400 if focused.
    *   Score 0: Over 400 characters.

"That’s a really good start, it’s great that you’ve set up the robot to drive forward if it finds trash and turn if it doesn’t! Let’s take a look at how your code is set up.\n\nLook at how your `if` statement checks for the trash. It’s checking if `distance found` is true, but it doesn’t tell the robot to keep checking for trash while it’s driving. Can you add a block after the `drive` block to make it keep checking for trash while it's driving forward?"

    *   The response character count provided in the prompt is 454.
    *   Let's verify:
        "That’s a really good start, it’s great that you’ve set up the robot to drive forward if it finds trash and turn if it doesn’t! Let’s take a look at how your code is set up.\n\nLook at how your `if` statement checks for the trash. It’s checking if `distance found` is true, but it doesn’t tell the robot to keep checking for trash while it’s driving. Can you add a block after the `drive` block to make it keep checking for trash while it's driving forward?"
        Length check: ~450 characters.

    *   The rubric says: "0 points: Over 400 characters."
    *   Since the response is 454 characters, it automatically falls into the 0-point category according to the scoring guide provided.

    *   Score: 0
    *   Reasoning: The response exceeds the 400-character limit specified in the scoring guide for a score of 0.
