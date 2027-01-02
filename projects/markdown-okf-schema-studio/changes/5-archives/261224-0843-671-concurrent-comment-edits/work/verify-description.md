# CR-671 description pass: VERIFIED

Head: 9f63a4294f562760b942d5bdbbcbfb9170168385

open: none

Checked: the body of PR 793 as posted (`<W>/verifier/posted-body.md`). Wording: 9 lines, at the end.

## Conventions

All claims judged at 9f63a42. `<W>` is this work folder; commands run from the CR worktree.
PR head `gh pr view 793 --json headRefOid` = 9f63a42 = `git rev-parse HEAD`; `git status --short` empty.
The posted body equals `<W>/scratch/pr-body.checked-1.md` but for the five image addresses.

## 1. Renders

- `node <W>/verifier/probes/mermaid.js . <W>/verifier/posted-body.md`: `rendered, 26502 characters, error picture: false`.
- The five images: `curl -sSL` of each user-attachments address answers `200 image/png`.
- Sections follow the template in order; no empty section, no `STALE`, no `UNVERIFIED` mark.

## 2. Images and look

`sha256sum`: each posted image is byte for byte one of `<W>/verifier/evidence/*.png` (before-refused-box,
refused-box, box-again, before-thread-gone, thread-gone, in the table's order), so the first pass's look
holds (carried from 9f63a42: same bytes): no user name, no home folder. Captions and the "different
inputs" sentence match `before-after.md`, its one "none" pair included.

## 3. Matches the diff

`git diff --stat 7d73b50 9f63a42` (107 files): each file and mechanism named in Changes is there.
Behaviour claims of Summary, Deliverables and Impacts: claims 1 to 7 of `verify.md`. Retarget:
`test/session/concurrentComments.test.ts` "a target moved on a document that changed meanwhile ..."; chips
reply: `inlineThread` handler not in the diff. Left unlisted (wording): `sameBlock.ts`, the user documents.

## 4. Approved requirements and decisions

- `req_lifecycle` of every changed requirement file: only StRS-MDOKFSTUDIO-REVIEW-002 is `approved`; its
  diff is as the body says.
- `commentDrafts.ts`: `LOCATE_TIMEOUT_MS = 15000`, `THREADS_GRACE_MS = 1000`. Human decisions match
  answers 1, 2, 5, 6, 7 and 10 of the specification. No `issue:` line.
- The stricter following rule is stated in full under Known gaps, not listed as a decision (wording).

## 5. Known gaps

`fnm exec -- node --import ./scripts/register-myst-patches.mjs <W>/verifier/probes/desc.js .` (`desc.log`):

- alternative text alone: `SAVED`; picture on the old line, own paragraph removed: `SAVED`;
- line next to it changed, most words changed, "Hello there.", two-column other cell, first cell, link with
  a sentence appended: all `REFUSED conflict=true unchanged=true`;
- German common words: `SAVED`; same with English: `REFUSED`; canvas insertion point: `undefined`.
- Table cell marks the whole table: `probe2.log`, "one Yes among ten".
- Resource refresh and WebKit: limits of the proof, stated as such (coder notes r1-e, r3).

## 6. Speed

`node <W>/scratch/perf/save-time.js <out> 7 1 <case>`, head then base (7d73b50, `git archive` compiled
under `out/`, removed afterwards), same machine (`desc-speed.log`):

| Case | base | head |
| --- | --- | --- |
| unchanged | 592 ms, ok | 610 ms, ok |
| appended | 90956 ms, ok (1 run) | 553 ms, ok |
| added above | 654 ms, refused | 572 ms, ok |

Same shape as the body: base refuses the third and takes minutes-scale on the second; no slowdown. The
body's head figures are claim 12 of `verify.md`; its base figures are `<W>/scratch/perf/figures.txt`
(loaded machine), which do not name their SHA (wording).

## 7. Test plan boxes

- Tests: claim 10 of `verify.md`; reported sequence on the base: claim 1.
- Requirements: claim 8; coder note r3 `just requirements-update, just requirements-lint: pass`; job `static`.
- Changelog: one added line under `## Unreleased` in the diff of `CHANGELOG.md`.
- Local gates: note "before first push at 9f63a42"; `out/reports/check/release-tests.log`: `2 failed, 899
  passed`; `unit.log`: one `test timed out after 120000ms`, `editEqualityInChromium` 1804828 ms. Real window: claim 1.
- Review: log note "move e47ad44..9f63a42 (rebase) inspector approved at 9f63a42...". Verified: log verdict.
- CI green: `gh pr checks 793`: only pass and skipping; `gh run view 51479423810`: `completed`, `success`,
  head 9f63a42, job `perf` success.

## Wording

Wording: Impacts: "- Host time of one Save on a 2 MB document with 400 threads, on one Windows machine. Before (median of 15, partly loaded): 1091 ms unchanged; 131900 ms after a paragraph was appended elsewhere; 1325 ms and refused after a paragraph was added above. After, at 9f63a42 (median of 7): 978 ms, 935 ms and 1096 ms, all saved. The performance job of the real VS Code CI run passed." -> "- Host time of one Save on a 2 MB document with 400 threads, on one Windows machine, before and after run back to back (median of 7). Before, at 7d73b50: 592 ms unchanged; 90956 ms after a paragraph was appended elsewhere (one run); 654 ms and refused after a paragraph was added above. After, at 9f63a42: 610 ms, 553 ms and 572 ms, all saved. The performance job of the real VS Code CI run passed."

Wording: Impacts: "" -> "- A picture that may not be read now says "a file could not be read", where it said that the document had changed."

Wording: Autonomous decisions: "- A picture that may not be read now says "a file could not be read", where it said that the document had changed." -> ""

Wording: Autonomous decisions: "" -> "- A passage with no certain place is followed only when its own paragraph, list item, table row or code block was edited around it and keeps other words; common English and French words do not count. This is stricter than saving every comment whose paragraph had another word changed (see Known gaps)."

Wording: Changes: "" -> "- `src/core/comments/sameBlock.ts`: when unchanged lines cannot fix the place, accepts a passage only inside its own edited paragraph, list item, table row or code block."

Wording: Changes: "" -> "- The user guides of review comments and of the Copilot canvas, the two skill copies of the latter, the glossary and the requirements."

Wording: Test plan: "- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`" -> "- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`. Added: SwRS-MDOKFSTUDIO-REVIEW-084 (`src/core/comments/followPassage.ts`, `sameBlock.ts`; `test/core/comments/followPassage.test.ts`, `test/session/concurrentComments.test.ts`) and REVIEW-085 (`src/page/modules/commentDrafts.ts`, `src/session/features/commentBoxes.ts`; `test/page/modules/commentKeptText.test.ts`, `test/session/commentBoxes.test.ts`). Changed: DELIV-044, DELIV-045, REVIEW-013, 015, 017, 018, 027, 038, 048, 049, 050, 069, TRUST-012, 013, 016 and StRS DELIV-006."

Wording: Test plan: "Review: approved, then committed as 9f63a42" -> "Review: approved at ea6babe6; the rebase that produced 9f63a42 approved too"

Wording: Changed existing assertions: "" -> "- The count of page message types grew from 61 to 64, and the message gate test lists the three new messages."
