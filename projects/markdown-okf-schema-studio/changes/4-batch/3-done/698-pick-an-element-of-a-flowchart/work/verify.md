# CR-698 verification: VERIFIED
Head: 5eaabdfdb13352cd957579287d5526b18b3797dc
open: none
Base of the before and of the fail-on-base proof: 10012941 (origin/main).
For the description pass: the PR names no difference with the design mock (C15) and carries no screenshot yet; see "Wording" and `verifier/evidence/`.
Observations, not failed claims: O1 and O2 at the end.

All probes are in `verifier/`, logs of CI and of the base run in `scratch/`. `<wt>` is the CR worktree; `<reg>` is `--import file:///<wt>/scripts/register-myst-patches.mjs`.
State judged: `git -C <wt> rev-parse HEAD` = 5eaabdfdb13352cd957579287d5526b18b3797dc, `git -C <wt> status --short` empty before and after; build `npm run compile && npm run bundle && npm run bundle:web-host`: ok.

## Claims

C5 VERIFIED at 5eaabdf. `node <reg> verifier/host-probe.js <wt>` (exit 0, `verifier/host-probe.log`): a comment saved for a fence (box, labelled arrow, plain arrow, subgraph, subgraph without id), a directive with options, a colon fence, a list item, a note, a quote, the second of two diagrams of a block, CRLF; each with one edit, `onlyAdditions: true`, element found again. Followed after lines added above and after another line changed (`[[true,null]]`). Own text, id, either end of an arrow, retitled id-less subgraph, diagram removed: `"This passage changed while you were writing. Your text is kept."`, `edits 0`, document unchanged. The other refusal texts and "no render queued" are tests of `diagramCreate.test.js` and `threadChangeSession.test.js`, passed in job `static-unit` of run 52095817610 (`ℹ tests 8638, pass 8173, fail 0`).

C6 VERIFIED at 5eaabdf. Same probe, section "Messages": valid box, arrow (with and without label), subgraph (with and without id) `{"create":true,"retarget":true,"locate":true}`; box without id, unknown element, rank 0, arrow without `to`, no text, no start, column 0, rank as a string: `false` for all three. An arrow that also carries an id is accepted, by the read side's rule, unchanged from the base.

C7 VERIFIED at 5eaabdf. Real flow in Chromium, `node <reg> verifier/flow-checks.js <wt> after` (5/5 pass, `verifier/flow-checks.log`): box by button, arrow by Ctrl+Alt+M, labelled arrow, id-less subgraph, each `name="Add a comment on this element"`, `removed=[]`, added markers and `<target kind="diagram" ...>`, `SOURCE unchanged: true`; outline within 0.02 px for box, both arrows, subgraph (beside others and alone) and a `:width:` chart at three zoom states; Escape, click elsewhere, 12 px drag, comments hidden: nothing; a text selection shows only "Add a comment on the selected text"; reload brings "Typed before the reload" back on box B and Save writes box B; box id and label renamed while open: alert "This passage changed while you were writing. Your text is kept.", text kept, `changes=0`; a sequence diagram clicked at three points: nothing. Zoom percentages, order box/arrow/subgraph, failed diagram, diagram file, included content, comparison card, save in flight, copy and export, unread diagram: the 14 tests of `diagramPickInChromium` passed in job `visual` of run 52095817610 (`scratch/ci-visual.log`).

C10 VERIFIED at 5eaabdf. `flow-checks.log`: Set target from box B to C changes only the `<target>` line and its quoted text (`[Review]` to `[Merge]`), "A reply being typed" kept; not offered (`setTarget=0`) on a no-target paragraph+diagram or note with words+diagram, a picture thread, a code thread; offered on the control. `host-probe.log`, section "Set target": moves a found target, replaces a lost one, narrows a whole-diagram thread (`onlyTarget: true`, `edits 1`); code, picture, text thread, diagram outside the markers, mixed content, missing element, other positions, sequence diagram: `"The document changed meanwhile. Try again."`, `edits 0`. Refusal shown, missing answer ("No answer from the editor"), diagram thread around a note with code taking an element and no code passage: CI tests of `diagramPickInChromium` and `diagramComments` (runs above).

C14 VERIFIED at 5eaabdf. `gh run view 52095894346`: `headSha 5eaabdf..., completed, success`, every job that ran succeeded (integration 1 to 3, acceptance, perf, stress 1 and 2, visual 1 to 4, equality 1 to 4). Job `integration (2)` (161085274103): `passed: real-input/comment-diagram-pick (3081 ms)`. The scenario read at head (`test/integration/realInput/diagramPick.ts`) does each step of the claim: mouse pick and save, markers and unchanged source, undo, renamed label, deleted box with badge and line, Set target on another box.

C15 VERIFIED at 5eaabdf for the rendering. `test/visual/diagramPickScenarios.ts` holds v53 to v58 (hover, picked, Set target beside; light and dark), visual jobs passed. My 18 before/after images (`verifier/evidence/before-after.md`): after shows the dotted outline, Comment above the box, Set target left of it; before shows none of them. Differences from tabs A and B: dotted and theme focus colour, not dashed blue; button above the box, not over its corner; saved highlight in the search-match colours, not the orange fill; Set target not in the mock. The PR body does not name them yet: a description item, given below as `Wording`.

C17 VERIFIED at 5eaabdf. `git diff --word-diff 10012941..HEAD -- .../StRS-MDOKFSTUDIO-REVIEW-002.md`: the description and normative sentence gain "text, image frames or a diagram element" (the sentence is 60 words); the selections line and the option of REVIEW-091 in path S1 step 1 are word for word the specification's; otherwise only `approved_at`/`verified.at` (2026-12-27T07:49), `derived_by` and the generated links. `requirements-lint passed` in job `static` of run 52095817610. `grep -rlE "@implements_req|@tests_req"` counts source and test files above zero for 010, 012, 014, 015, 062, 063, 064, 076, 084, 085, 089, 091, 092, and every new scenario id has a test naming it. `requirements/tiers/log.md` has the 2026-12-27 entry. User guide, glossary "Set target" and one `feat:` line of the CHANGELOG read in the diff.

C18 VERIFIED at 5eaabdf. Handoff note "before first push at 5eaabdf: just check: pass"; `work/gates/check-5eaabdf.log`, first line `check: format passed (1.1 s)`, last `check: passed` (unit, contracts, security; 1432.8 s). `gh pr checks 842`: every job that ran passes; run 52095817610 and heavy run 52095894346: success at this SHA.

C19 VERIFIED at 5eaabdf. `flow-checks.log`: a pending pick (`outline 1, comment 1`) then edit mode: all zero; hover in edit mode: nothing; click on highlight C: its popover, no block editor; click on box A without thread: block editor 1, no Comment; `writes in edit mode: 0`.

C20 VERIFIED at 5eaabdf. `flow-checks.log`: click on a commented box B and C, arrow A-B, subgraph: its popover, `outline 0, comment 0, setTarget 0`, also with another popover open; box D inside the commented subgraph picks the box; a box in a diagram with a whole-diagram thread is picked (control line of C10). Resolved threads: the two "click on an element with a thread" tests (box and subgraph resolved, arrow open, and the reverse) passed in job `visual`.

C24: not a claim of this specification (it cites the read side's C24); the assertion it names changed as the specification says (`test/session/diagramComments.test.ts`: only a malformed diagram target is dropped, with the reason in a comment).

## New tests fail on the previous code

Detached worktree of 10012941 (mine, removed after), `just dev`, the head's test files checked out over it, `npm run compile` (one error: the base has no `diagramTargetOf`).
- `node --import ./scripts/register-myst-patches.mjs --test out/test/session/{diagramCreate,threadChangeSession,diagramComments}.test.js out/test/core/protocol/pageToHost.test.js out/test/core/preview/commentStyles.test.js out/test/page/runtimeCommentKeptText.test.js`: `tests 118, pass 105, fail 13` (`scratch/base-newtests.log`).
- With that one helper supplied at load (`--require verifier/base-shim.cjs`), `diagramCreate` and `threadChangeSession` fail on behaviour: `tests 65, pass 58, fail 7` (`scratch/base-newtests-shim.log`). The two new tests that only assert refusals pass on the base, which refuses everything.
- `out/test/page/diagramPickInChromium.test.js`: `tests 14, pass 0, fail 14` (`scratch/base-newtests-chromium.log`).
Not run on the base: the visual scenarios and the real VS Code scenario.

## Images

The 18 images of `verifier/evidence/` and `verifier/reply-1-picked.png`, `reply-2-moved.png` were each opened: synthetic content only, no login name, no home folder.

## Observations

O1. With a reply typed in an element thread's popover, a click on another box shows "Discard this reply?" next to the Set target offer, and the question is still there after the thread moved (`verifier/reply-2-moved.png`, `node <reg> verifier/reply-check.js <wt> after`). The reply is kept, as SwRS-092 asks; it is the existing press-outside rule (REVIEW-038).
O2. A non-flowchart diagram added by someone else before the picked one, inside the same note or list, while the box is open: Save is refused ("The document changed and this passage can no longer be found for sure. Your text is kept.") although the element did not change; a flowchart added there is followed (`node <reg> verifier/rank-probe.js <wt>`). Cause: `src/core/comments/diagramPassage.ts` `rankInBlock` counts flowcharts only, while the target's rank counts every diagram. Nothing is written and the text is kept; not one of C5's cases. With identical flowcharts in one block the same count could name the other copy (from reading, not run). Worth a follow-up.

## Wording

Wording: Impacts: "" -> "- Against the design mock: the outline is dotted, in the theme's focus colour (the mock: dashed blue); **Comment** sits above the element rather than over its corner; the saved highlight keeps the theme's search-match colours (the mock: a stronger orange fill and outline); **Set target** was not in the mock."
Wording: Changes: "a malformed one is dropped." -> "a malformed one is dropped. Until now every message with a diagram target was dropped, so the test that asserted it now asserts that only a malformed one is."
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code): at 5eaabdf, run on base 1001294, all 14 Chromium pick tests and 13 session, protocol, style and page tests fail"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green: pull request checks and the real VS Code run at 5eaabdf"
