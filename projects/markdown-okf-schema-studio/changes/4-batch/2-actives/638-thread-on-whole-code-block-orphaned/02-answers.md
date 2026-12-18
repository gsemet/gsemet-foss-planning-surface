# Answers

1. Behaviour of a thread on a code block: option C, both (owner, 2026-12-17). A thread on the whole block highlights the whole block with its pin; a thread on lines highlights those lines; the CFM page states the difference and example 20 stops being a deviation.
2. The flaky test `hostBridgeInChromium` is fixed in the same CR (owner, 2026-12-17). A Debugger-style proof of the cause comes before any change; the test is not marked flaky or skipped without proof.
3. Destination: this batch, batch-15, at the end of the queue (owner, 2026-12-17). It waits for no other CR by design; the writer names any shared file with CR-633 or CR-629.
4. A real-Studio screenshot of the three cases (today's gap fixed, block thread, line thread) goes in the CR evidence and updates the CFM page example 20 and its screenshot; no username or home folder visible.

## CoS answers to the spec-writer's questions (2026-12-17)

5. "The pin": the existing badge. REVIEW-047 S3 and `docs/user/review-comments.md` already say a whole-block thread shows a badge, as diagrams and math blocks do today. The whole code block is highlighted AND shows that badge, consistent with them. No new kind of marker; the "pin" of the owner's mock is this badge.
6. "Thread on lines": the existing `<target kind="code">`, which highlights exactly the characters of the passage (example 21); nothing changes there. The page states the difference between the two cases.

## Spec-critic corrections and owner answers (2026-12-17)

Owner answers (AskUserQuestion):
7. Markers around a code block and text (a caption, or words beside the block in a note or list): the text and every code block between the markers are highlighted, as for text and pictures today (critic 3, option a).
8. A click in a highlighted whole code block opens the thread, as on a highlighted paragraph; selecting text by dragging never opens or closes it. `codeRetarget.ts` keeps the thread for "Set target" in that case (critic 4, option a).
9. All three cases stop being orphaned and get their place (the badge): a second whole-block thread on the same block, a code target whose rank no longer exists (REVIEW-060 S3), and a `literalinclude` alone between the markers (critic 5, option a).

CoS corrections (routine), to apply in the specification:
10. Answers 5 and 6 are decisions: highlight AND the existing badge. Remove both questions; require highlight and badge in the Page section, REVIEW-047, the assertion and the evidence (critic 1).
11. The layout rule "moves no block or text edge" is limited to the box of the code block; the badge takes its usual line below it (critic 2).
12. CFM display test: require `[data-okf-comment-thread="t_5e6f7a8b"]` on the code block for example 20, in `cfmCapture.ts`'s check (critic 6).
13. Shared files: add CR-635 (`docs/cfm/0.1/index.md`, `0.1.json`, `requirements/tiers/log.md`), CR-629 (`commentPlan.ts`, `commentPlacements.ts`), CR-633 (`commentPlacements.ts`, its memory of planned threads must cover the new place: the code block place follows CR-633's rule for planning threads again) (critic 7).
14. A changelog line under `## Unreleased` is required (`release-process.guidelines.md` step 2); only the release and its notes stay out of scope (critic 8).
15. HTML export: `exportContent.ts` must not export a highlighted code block as a button: add it and a test that the exported code block carries no comment or button attribute (critic 9).
16. Add `test/site/cfmSource.ts` (the `display` field), REVIEW-010 and REVIEW-027 (hiding comments removes the highlight; test of the highlighted block while comments are hidden) (critic 10).
