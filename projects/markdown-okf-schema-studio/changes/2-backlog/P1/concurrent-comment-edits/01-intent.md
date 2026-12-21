# Keep review comments editable during concurrent changes

Let a writer finish and save a second comment while Copilot's reply to the first comment modifies the same Markdown file. Keep both changes when the second comment's passage still has a safe, unique match, even if its lines moved. When there is a real conflict, explain it and preserve the draft rather than placing the comment on a guess or overwriting the agent's reply.

See the [reported sequence and expected regression coverage](intake/request.md).
