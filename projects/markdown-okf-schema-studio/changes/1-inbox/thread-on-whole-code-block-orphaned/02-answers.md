# Answers

1. Behaviour of a thread on a code block: option C, both (owner, 2026-12-17). A thread on the whole block highlights the whole block with its pin; a thread on lines highlights those lines; the CFM page states the difference and example 20 stops being a deviation.
2. The flaky test `hostBridgeInChromium` is fixed in the same CR (owner, 2026-12-17). A Debugger-style proof of the cause comes before any change; the test is not marked flaky or skipped without proof.
3. Destination: this batch, batch-15, at the end of the queue (owner, 2026-12-17). It waits for no other CR by design; the writer names any shared file with CR-633 or CR-629.
4. A real-Studio screenshot of the three cases (today's gap fixed, block thread, line thread) goes in the CR evidence and updates the CFM page example 20 and its screenshot; no username or home folder visible.

## CoS answers to the spec-writer's questions (2026-12-17)

5. "The pin": the existing badge. REVIEW-047 S3 and `docs/user/review-comments.md` already say a whole-block thread shows a badge, as diagrams and math blocks do today. The whole code block is highlighted AND shows that badge, consistent with them. No new kind of marker; the "pin" of the owner's mock is this badge.
6. "Thread on lines": the existing `<target kind="code">`, which highlights exactly the characters of the passage (example 21); nothing changes there. The page states the difference between the two cases.
