# Keep review comments editable while an agent changes the same Markdown

A writer sends a first comment to Copilot from Studio, then starts composing a second comment. Copilot replies to the first thread and saves the same Markdown while the second comment box is still open. Studio can then reject the second comment with “The document changed meanwhile. Try again.” This makes back-and-forth review difficult: a reply to one thread should not prevent a new comment on an unchanged, unambiguous passage.

- Reproduce the sequence with Studio and an external write to the same Markdown, as when an agent adds a reply.
- Accept the second comment on the intended passage when that passage still has a safe, unique match, including when unrelated changes move it. Preserve both the agent's reply and the pending comment.
- If the annotated passage itself changed, disappeared, or became ambiguous, do not guess or overwrite. Explain the conflict and keep the draft available so the writer can reselect the passage.
- Cover both the independent-update case and the genuine-conflict case in regression tests. Do not solve this by removing the existing stale-write checks.
