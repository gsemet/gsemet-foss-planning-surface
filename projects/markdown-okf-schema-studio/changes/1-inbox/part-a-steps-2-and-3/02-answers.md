# Answers

Owner answers (2026-12-16):

- **Part-A-Q1: how to run steps 2 and 3 tonight.** Without a measured campaign, on the counters. Both steps are done. The proof is the counters of the specification: page parses per keystroke and per frontmatter refresh are 0 in a document rendered by chunks; characters posted equal within 10 % at 250 and 1,000 blocks; elements added, removed or changed and elements whose geometry is read equal within 10 % at 250 and 1,000 blocks. Each counter test fails on the code before its step and the red output is kept in `evidence/`. The "rule for running a step" (run only when a journey misses its target) and the 20 % margins are NOT enforced here: `just perf-campaign` needs the owner's idle machine and is not run in this CR.
- **Part-A-Q2: where in the stack.** After CR-619 (part C), before CR-629 (move a text comment's edges).

CoS decisions (routine gaps):

- The changelog line makes no speed or memory claim: no figure was measured in this CR. It says what changed, with the pull request number. The campaign figures are a follow-up for the owner's machine slot.
- The CR states in its pull request body that the 20 % margins are unverified and lists the campaign command to run later.
- The stale `aria-owns` defect is a separate CR (`radio-aria-owns-stale`), not part of this one.
- Requirements: read against the new code `SwRS-MDOKFSTUDIO-LIFE-069`, `LIFE-119`, `REVIEW-223`, `REVIEW-224`, `TABLE-127` as the specification says. They have been renumbered or reworded by the requirements rework (CR-620 and the rewrites before this CR): look the identifiers up in the current `requirements/` tree, never from memory.
- Never at the same time as another Driver on `src/session/features/rendering.ts`, `contentMorph.ts` or `contentPatch.ts`: CR-619 and CR-629 come before and after it.

CoS decisions on the spec-writer's open questions (2026-12-16):

- **Q1 (characters posted):** count only the `previewContentPatch` messages. The source text of the document that the host also posts after each render is named as a known limit in the specification.
- **Q2 (red proof for "characters posted" in step 2):** the red proof is the edit that follows a thread-only change (it posts the whole content today). The plain one-word edit stays as a guard test.
- **Q3 (a page counter already equal before step 3):** the Driver reports the figures. The test of which threads are planned again is the red proof. A counter that is already green before the step is reported as such, never made red on purpose.
- **Q4 (beside the requirement rewrites):** keep the ban. This CR runs after CR-619, the radio fix (`radio-aria-owns-stale`), CR-622 and CR-630 (the rewrites of the requirements it reads: `TABLE-127`, `REVIEW-223`, `REVIEW-224`, `LIFE-069`), and before CR-629.
- **Q5:** yes, the CR closes the inbox item `make-a-page-patch-cost-follow-the-change` with a link to its pull request, as CR-614 said.

CoS decisions on the spec-critic's findings (2026-12-16). THE CR IS SPLIT IN TWO (critic 11, option a): this folder now holds STEP 2 ONLY (the host). Step 3 (the page) moves to `part-a-step-3-page-touches-only-chang`. Rewrite 03-change-spec.md for step 2 only: its own title, intent, counters and evidence; the step 3 rows go to the other folder; keep one commit per step.

- **Critic 1 (delta after a thread-only change refused by the page):** option (a). The next edit after a comment is created or deleted on whole blocks gets a delta the page accepts, proved in Chromium for create and delete, with no page load. Name the page file that fixes `hostElements` for the markers of `threadChange.ts`. This page fix belongs to this CR (step 2) because it is what lets the host send that delta.
- **Critic 2 (the `outdated` flag):** option (a). The record is brought to the new text with no render at the comment action (`REVIEW-076`: 0 renders per action). A recreated webview and a settings change still show the comment, each with a test. List `src/session/hostEvents.ts` and the three assertions of `threadChangeSession.test.ts` that change, with the reason of each.
- **Critic 3 (guard on the whole content):** option (a). When an unchanged part holds `nonce=` or `<script`, or the whole content exceeds 20 MiB, the page is still loaded, as `SwRS-MDOKFSTUDIO-WORK-016` S2 says; the check is kept per chunk and tested. Add `WORK-016` to the requirements to read.
- **Critic 4 (PlantUML JAR diagrams):** without a description the shells are compared by the parse, as today, and the delta is still sent when they are equal. Fix the sentence.
- **Critic 5 (the counter does not prove step 2):** add two rows, each red on the code before the step: whole-page texts built and full plans run per keystroke are 0; the baseline of a chunked document parses no whole page. State that the refresh counter's red run uses old code modified to count (an exception for the owner to accept in the pull request body).
- **Critic 6:** the order test calls the shipped decision, or the spec says that only the web host test and a named host test prove the order.
- **Critic 7 and 8:** belong to step 3 (the other folder).
- **Critic 9:** add `WORK-016`, `REVIEW-005`, `TRUST-022` to the requirements to read; `REVIEW-009`, `-046`, `-047` go to step 3.
- **Critic 10:** add the measured duration of the CI job that runs the counter test, against rule 11 of `ci.guidelines.md` (about 7 min 30 s of the 15 minutes).
- Order of the stack: after CR-619, the radio fix, CR-622, CR-630; before step 3 and CR-629.

CoS decisions on the spec-writer's last questions (2026-12-16):

- **Which change closes `make-a-page-patch-cost-follow-the-change`:** step 3 (`part-a-step-3-page-touches-only-chang`), as the item is about the cost of a page patch. Q5 above is superseded: this change does not close it.
- **`01-intent.md`:** cut down to step 2 by the CoS.
- **Fallback accepted:** if the update of a comment cannot be applied exactly to the record, the record stays marked outdated and today's paths apply. The comment cases of the evidence are not allowed to use it.
