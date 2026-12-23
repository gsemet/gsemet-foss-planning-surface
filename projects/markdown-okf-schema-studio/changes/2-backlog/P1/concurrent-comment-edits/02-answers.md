
Held by the Griller thread mcp:9f841763-63c7-443a-8015-dc46ad453ae8 (2026-12-22): related items go to it, not to the batch.

Short name: `concurrent-comments`

## Series 1 (2026-12-22, answered 2026-12-23)

1. concurrent-comments-Q1: **Repeated passage.** A: follow the passage. When the outside changes did not touch it, Studio knows where it moved and accepts the comment, even when the same text exists elsewhere (one "Yes" cell among ten). On any doubt it refuses.
2. concurrent-comments-Q2: **Draft after a genuine conflict.** A: "Select again". The box says why and keeps the text; it folds, the writer selects the right passage, and the box opens again with the text in it. Mock: `prototypes/01-refused-comment-draft/index.html`, variant A.
3. concurrent-comments-Q3: **P3 item `comment-failure-messages-and-lost-drafts`.** A: folded whole into this CR: a plain message per action without the raw error or the file path, and a typed reply never lost silently.
4. concurrent-comments-Q4: **Copilot canvas, save within the second Copilot writes.** B: in this CR too (against the recommendation to file it apart): the canvas reads the file again and applies the writer's comment by itself.

## Series 2 (2026-12-23)

5. concurrent-comments-Q5: **Canvas, what is applied again.** B: every edit, not only comments (against the recommendation): a ticked task is applied again too when Copilot wrote elsewhere in the file.
6. concurrent-comments-Q6: **Thread removed while a reply is typed.** A: the popover stays open, says why, and offers "Select again"; the typed text becomes a new comment on the passage selected. Mock: `prototypes/02-reply-thread-gone/index.html`, variant A.
7. concurrent-comments-Q7: **Comments hidden with a typed text.** A: keep it. The popover closes and comes back with the text when comments are shown again.

## Defaults stated to the owner, not contested

- The same rule covers a comment on text, a whole block, a code passage or a picture. Moving the grips of an existing comment does not change.
- Canvas: when the writer and Copilot reply to the same thread within the same second, both replies are kept. When the writer's change cannot be applied again without doubt, today's behaviour stays: downloadable draft, automatic saving paused, nothing overwritten.
