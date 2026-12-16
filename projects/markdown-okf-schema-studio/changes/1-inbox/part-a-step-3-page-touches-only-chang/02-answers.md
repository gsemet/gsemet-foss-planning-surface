# Answers

Owner answers (2026-12-16), from `part-a-steps-2-and-3`:

- **Q1: how to run it tonight.** Without a measured campaign, on the counters: elements added, removed or changed (`MutationObserver`) and elements whose geometry is read, for a one-word edit, at 250 and at 1,000 blocks: equal within 10 %. Each counter test fails on the code before the step; the red output is kept in `evidence/`. The 20 % margin on `commitToRender` and `just perf-campaign` are not run here (they need the owner's idle machine). The changelog makes no speed claim.
- **Q2: where in the stack.** After step 2 (`part-a-steps-2-and-3`), after CR-619, the radio fix, CR-622 and CR-630, and before CR-629.

CoS decisions (2026-12-16):

- A counter already equal before the step is reported with its figures, never made red on purpose; the test of which threads are planned again is then the red proof.
- Closes the inbox item `make-a-page-patch-cost-follow-the-change` with a link to its pull request.
- Critic 7: after each patch, `onReady` clears `comments.posted` and schedules the comments (`rendering.ts:653-655`) and the page plans every thread again (`commentPlacements.ts:348`). The rule "a thread is planned again only when its block changed, was not placed, or a changed block holds or held its quote" applies to the thread list posted after the patch too, and the counter test counts both passes.
- Critic 8: each of `chipToggle.apply`, `sideBySide.apply`, `codeCopy.refresh`, `linkNavigation.rescan`, `warningBanner.update`, `firstClearance.update`, the description and frontmatter visibility and the scans of `details` and links before the patch goes into the "treated for the added and removed blocks only" list or the "document-wide, only when a block it uses changed" list; `chipToggle` and `linkNavigation` query the whole document, so the geometry-and-query counters count queries too. Nothing is left in neither list.
- Critic 9 (to read): `REVIEW-009`, `REVIEW-046`, `REVIEW-047` (`commentPlan.ts`), with the requirements of the other CR's list that this step also changes.
- Critic 10: add the measured duration of the CI job that runs the counter test, against rule 11 of `ci.guidelines.md`.
