# Creating a comment on a large document: no page reload, cheaper Save and compose box (release 1.18.0)

Owner's word (2026-12-19): the performance problems bother him; fix them before release 1.18.0, with a Fable advisor for the design. The advisor's design is `intake/perf-design.md` (read it whole; problems 1 and 2, options 1A, 1B, 2A; its evidence is one local launch per figure, prototypes were never run against the test suite).

Scope (CR 1 of the advisor's split):
- 1A: the host's wait for the page's answer to a thread change covers the page's apply: its own timeout started when the update is posted, value `CONTENT_PATCH_APPLY_TIMEOUT_MS` (30 s, `src/session/features/pageLoadState.ts:120`) instead of the 2 s of `CONTENT_PATCH_ACK_TIMEOUT_MS` (`threadChanges.ts:110-122`). SwRS-MDOKFSTUDIO-REVIEW-076 names "2 seconds" in its description and S6: update it and add the scenario "the page answers after 3 s: nothing is rendered or reloaded".
- 1B: the page reads the blocks once per plan (`src/page/modules/commentPlanMemory.ts` `blocks()`, `expected`, `begin`), same output; a cost test: whole-document queries per plan do not grow with the thread count (fails on today's code).
- 2A: "inside chrome" passed down the numbering of `RawCopyTree` (`src/core/mapping/rawCopyTree.ts`, shared with the raw copy EDIT-059); a cost test with a counting adapter that fails on today's code. If time is short, drop 2A (the advisor says so).
Out of scope: 1C, 2B, 2C, problem 4 (opening time), the thread journey scroll bug (CR 2), anything not listed.
Evidence the owner wants: full page assignments of the `comment` journey = 0, Save median, probe counter `threadChangeFallbacks` = 0 (add it to the journey's report), via `just perf-campaign --document 2m --journey comment --launches 3` then `500k`, on an idle machine (the Foreman holds the machine; one campaign run at a time). The release notes quote those medians, never the prototype figures.
