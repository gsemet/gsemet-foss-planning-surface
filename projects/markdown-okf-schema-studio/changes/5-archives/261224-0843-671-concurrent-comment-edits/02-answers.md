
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

## Series 3, closing (2026-12-23)

8. concurrent-comments-Q8: **Approved use case.** A: the owner approved on 2026-12-23 this replacement of the sentence "A change is also refused while a Markdown edit is open, when the document changed meanwhile and for a file that is read-only in VS Code." in StRS-MDOKFSTUDIO-REVIEW-002: "A change is also refused while a Markdown edit is open and for a file that is read-only in VS Code. When the document changed meanwhile, the change is kept if its passage or thread is still found without doubt; otherwise it is refused, and the reviewer can select a passage again with the typed text." The delivery uses it word for word; the rest of that StRS keeps its approval.
9. concurrent-comments-Q9: **Grilled enough.** A: yes, the P3 item included.

Restated to the owner before that answer, and part of the scope:

- "Select again" folds the box; the text waits while the preview stays open; the next Comment opens with it. Cancel drops it after the usual "Discard?" question.
- A failure gives a plain message naming the action ("Could not resolve the thread: the comments file is read-only"), with no raw error and no file path.
- Hiding comments keeps the text of a new comment box as well as of a reply.
- Canvas: an edit is applied again when it touches another place than the outside change. Same place: today's refusal, draft and pause.
- Tests: the reported sequence, the genuine conflict, the repeated passage, the canvas, and each case of kept text. `docs/user/review-comments.md` is updated (it says today to copy the text by hand).
- Out of scope: the grips of an existing comment, and any screen to merge two versions by hand.

Retained mocks: `prototypes/01-refused-comment-draft/index.html` variant A; `prototypes/02-reply-thread-gone/index.html` variant A.

Destination: running batch batch-16.

Spec critic: yes. It changes what the reviewer sees, a refusal that protects files, and the canvas save, over several areas.

## Series 4, after the spec critic (2026-12-23)

10. concurrent-comments-Q10: **Page reload while a text is typed.** A: the box opens again with the text, on its passage; when the passage changed, it offers "Select again".
11. concurrent-comments-Q11: **Another line of the same code block changed.** A: accept the comment when its passage is still found without doubt, as for text.
12. concurrent-comments-Q12: **Approved use case, second sentence.** A: the owner approved on 2026-12-23 adding this sentence to StRS-MDOKFSTUDIO-REVIEW-002, right after the one of Q8, which stays word for word: "Moving the target of a comment, and a reply in a thread written as chips, are still refused when the document changed meanwhile."

Settled by the Griller, told to the owner: a waiting text belongs to its document and comes back only there; a passage that became ambiguous has its own message ("can no longer be found for sure"); every refusal of a new comment caused by the document's content offers "Select again".
