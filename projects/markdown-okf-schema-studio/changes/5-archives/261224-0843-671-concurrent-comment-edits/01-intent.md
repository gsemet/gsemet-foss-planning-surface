# Keep review comments editable during concurrent changes

Let a writer finish and save a second comment while Copilot's reply to the first comment modifies the same Markdown file. Keep both changes when the second comment's passage still has a safe, unique match, even if its lines moved. When there is a real conflict, explain it and preserve the draft rather than placing the comment on a guess or overwriting the agent's reply.

See the [reported sequence and expected regression coverage](intake/request.md).

Also in this change, on the owner's word of 2026-12-23: the item
[comment failure messages and lost drafts](intake/folded-comment-failure-messages-and-lost-drafts.md)
(plain failure messages, a typed text never lost silently), and the Copilot canvas, which applies
the writer's edit again when Copilot wrote just before the save. See [the answers](02-answers.md).
