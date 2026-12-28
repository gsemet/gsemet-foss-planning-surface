# CR-705 description check, PR 847 as posted

Result: VERIFIED
Head: 8b1b9ce08979895dfac65c97b627a048ca82d1ca
open: none
Wording: 7 (below), none changes the verdict.

## Checks

All judged at `8b1b9ce0` against the text returned by `gh pr view 847` (same as `work/pr-body.md`, `diff` shows a final empty line only).

- Renders: PASS. GraphQL `bodyHTML`: nine `h2` sections, 4 tables, 3 folds, no stray pipe, no image. Both Mermaid blocks render with the worktree's `mermaid` in Chromium (`verifier/mermaid_check.js`: flowchart and sequence diagram rendered).
- Matches the diff: PASS. `git diff 1b846272 HEAD` (44 files): the `undoGroup` fix and its workspace-edit fallback (`src/`, four files), bench, two walk files, completed tests, two acceptance files, the `ci.yml` matrix line, EDIT-002, SwRS, CHANGELOG. The bench adds undo, key bindings, reopen, settings, file dialog; clipboard permissions are granted by the two walk files. Unit tests and the two documentation files are named by no bullet: Wording 3.
- Facts, C1, C2: 33 paths, "Tested by" 0 to 33, "Accepted by" 4 to 33: `verify.md`.
- Facts, job times: `gh run view` of 52189338438 and 52189118795 (both head `8b1b9ce0`, success): visual-3 336 s and 287 s, block-editing 71 s, palette-slash 91 s, stress 495 and 516 s. Limits in `ci.yml`: visual-3 12 min, acceptance 5 min.
- Fact "294 s on main before": `gh run view 52118579560` (push on `main`, head `056bb573`, success): visual-3 294 s.
- Fact, the break table: 9 rows re-run by me (`verify.md`, C4). Every row, the two extra ones included, has a recorded failing run with the assertion named: `work/scratch/c4.jsonl.log` and `r2-breaks.jsonl.log` (last entry of each id is `pass 0 fail 1`; the breaks that first broke nothing were corrected).
- Fact, walk times: `verify.md`, C12.
- Fact, existing tests: `verify.md`, C9; diff of `editorWidgets.ts`, `rawCopy.ts`, `textEditing.ts` read again. Wording 7.
- Checked boxes: tests (above, and `verifier/evidence/before-after.md` for the CRLF undo failing on the base). Requirements (`work/requpdate.log`; `requirements-lint` and `check-markers` passed in `work/gates/r3-check-rest.log`). Changelog (line in the diff). Local gates: `verifier/check-dea2ff0c.log`; at `8b1b9ce`, `work/gates/r3-*.log`: 16 steps, security, unit in three parts (3447 + 1823 + 3532 pass, 0 fail). Review: CR log, "r3 inspector approved at e35a284..., committed as 8b1b9ce...". CI: `gh pr checks 847`, no failure.
- Gaps: PASS. No `UNVERIFIED` claim, no failed claim, no screenshot pair owed (no visual change). The limits of the fix are under "Known gaps".
- Decisions: PASS. The one departure taken in the work (bench does not merge plain edits) is listed. The product fix in a walk change follows the owner's standing rule (batch events, ask A-45). The intent has no `issue:` line.
- No stale mark; the PR head is `8b1b9ce0`; no image, no user name or home path in the text.

## Wording

Wording: Impacts: "In VS Code, one Undo now reverts everything typed during one block editor session." -> "In VS Code, when a text editor shows the document, one Undo now reverts everything typed during one block editor session."
Wording: Changes: "When the text editor's edit fails, the save falls back to a workspace edit, so typed text is not lost." -> "When the text editor does not apply a write of a session and the document is unchanged, the save goes through a workspace edit, so typed text is not lost."
Wording: Changes: "" -> "- Unit tests of the fix (`test/host-vscode/documents.test.ts`, `test/session/blockReq.requirements.test.ts`); `docs/how-we-test.md` and the requirements guidelines describe the two walk files, the two acceptance groups and the inputs a walk simulates."
Wording: Evidence: "294 s on main before" -> "294 s on main at 056bb57, run 52118579560"
Wording: Evidence: "(breaks made locally, never committed)" -> "(breaks made locally at earlier states of this branch, 9 of them again at 8b1b9ce, never committed)"
Wording: Evidence: "| Walk | Temporary break (file) | Failing assertion |" -> "| Use case and path (ids of `requirements/`) | Temporary break (file) | Failing assertion |"
Wording: Evidence: "(no earlier assertion or capture removed)" -> "(no capture removed; a closing Escape and the `undo` command are replaced, as listed)"
