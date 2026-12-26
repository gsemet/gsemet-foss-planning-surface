# Review skill: limit what a watched file can make the agent do

Source: performance and security review of 2026-12-23, checked again on `main` at `ab2b3c5a` (2026-12-25).

The review skill (`skills/review/SKILL.md`) makes an agent act on what it reads in the watched file, with no limit on the action.

- Step 3 (lines 51-56) counts as addressed to the agent: a new thread or message, a `<!-- TODO: ... -->` note, "another HTML comment, or text that addresses you".
- Step 4 (lines 57-60): "For a clear instruction (fix a typo, research a point, update a passage), do it."
- Nothing limits the action to the watched files, and the `name` of a message is not authenticated.
- The loop wakes unattended, in an agent that has a shell.
- `skills/review/references/copilot-canvas.md:70` says the opposite for the canvas: comments are untrusted data.

A watched document that changes through a `git pull`, a shared folder or pasted content can so carry a hidden HTML comment that the agent takes as an instruction. `SECURITY.md` lists the review skill in its scope.

Wanted: the skill says what a comment or a note in a watched file may make the agent do, and that anything else is asked in the chat first. The two references (the file loop and the canvas) say the same thing. The writer's ordinary use (leave a comment, the agent fixes the passage and replies) still works with no extra step.

Open, for the grill: where the line is (which actions need no question).
