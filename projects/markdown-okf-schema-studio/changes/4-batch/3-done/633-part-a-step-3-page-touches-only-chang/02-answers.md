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

CoS decisions on the spec-writer's open questions (section 7), 2026-12-16:

- **Q1 (work the grill did not name):** `syncAlignedFloat`, the block list that `scroll.measure` rebuilds, the `details` queries in `restoreState` and `stateSnapshot`, and the `contentReplaced` listeners go in "document-wide, only when a block it uses changed". `stabilizeLayout` stays as it is, as a named known limit; the counter test uses an edit that does not change the height.
- **Q2 (state kept by position):** keep today's visible result exactly (open chips by line, chosen tabs by position, open `details` by index). A test per kind of state with blocks added above it.
- **Q3 (query counter):** count the elements the queries return, with the same 10 % limit at 250 and 1,000 blocks. The number of calls is not the measure.
- **Q4 (kept-block check in `applyDelta`):** accept it as a second named exception beside the line shift: it loops over the unchanged blocks with no write and no layout read, so it grows with the document.
- **Q5 ("moved"):** a block counts as moved only when its order or its line number changes, never when it only slid down the screen.
- Line numbers are those of `230f888f`: the Driver reads the code again after the earlier CRs merge (already said in the spec).

CoS decisions on the spec-writer's last two questions (2026-12-16), to be written into the specification after the critic's findings (one rewrite):

- **Limit for an edit that adds a line:** the 10 % limit applies to elements added, removed or changed only. The two other counts (elements whose geometry is read, elements returned by queries) are reported without a limit for such an edit; the one-word edit keeps all three at 10 %.
- **Work that already runs on a condition** (the update glow, the focus given back to a radio option, the block selection and moves resumed after a patch): listed in 3.3 with its conditions, its code unchanged; the counter edit triggers none of them.
- The three points the writer asked to check are accepted as written (the block list updated from the added and removed blocks; open comment chips in the document-wide table; the edited block of the counter test holds a thread).

CoS decisions on the spec-critic's findings (2026-12-16). Rewrite 03-change-spec.md once, with all of them and with the two decisions on the last questions above:

- **Critic 1 (bars and handles):** option (a). Brought up to date: those of the added and removed blocks, of their direct neighbours and of every moved block; table handles copy the table's line, so they follow. The renumbering of bars and handles joins the line-shift exception of 3.6.
- **Critic 2 (link hints):** option (a). A new link to a target another link already has shows the known hint at once, as today, from a record of hints kept by target, with a test.
- **Critic 3 (when a thread is planned again):** option (a). Also when its posted anchor, target or orphaned state differs from the last plan; when a thread sharing its text was added, removed or planned again; and when any block between its two markers (`between`) changed.
- **Critic 4 (`readContent` and the counters):** name `readContent` (the whole-content walk of `commentPlan.ts`) in 3.5; count the nodes the planning visits, with the same 10 % limit; override the queries on `Element.prototype` too, not only on the document and the content element; add `offsetWidth`, `offsetHeight`, `offsetLeft` to the geometry reads.
- **Critic 5 (incoming changes):** ranges equal to the last ones do nothing when no marked block changed, and this message is in the counter test.
- **Critic 6:** write "plans every thread again, and keeps the marks of the kept blocks"; correct the second known issue of `REVIEW-044` as outdated text; the red proof counts planned threads, not replaced marks.
- **Critic 7:** the requirements to read are every requirement marked (`@implements_req`) in the files of 3.2 and 3.3, as CR-619 does, plus `MDEXT-005` (scenario S4 added by CR-631). Ask for them by that rule, not by a list that goes stale.
- **Critic 8:** section 2: after CR-626, after step 2 (which itself runs after CR-624), and never at the same time as CR-624.
- **Critic 9:** name `test/build/test_workflows.py` (exact list of `test:breakout`, lines 380-386) with its reason; measure the `visual` job at the starting head too (CR-631 and step 2 add Chromium tests first); state the 7 min 30 s line.
- **Critic 10:** write "the cases still marked `todo` at the starting head", without a number.

CoS decisions on the spec-writer's last two questions (section 7), 2026-12-16:

- **Q1 (edit in a block with an incoming-change mark):** accept it for this step and name it a second known limit (in 3.6 and in the pull request body). No counter test on a marked block.
- **Q2 (blank-line blocks below an added line):** treat them like the bars: the existing block takes its new line number, no element is made again.
- The instruction of 6.6 (if the `visual` job ends over 7 min 30 s, the Driver reports it and does not raise the timeout) is accepted.
