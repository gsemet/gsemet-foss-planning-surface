# CR-705 verification

Result: VERIFIED
Head: aae4aef319be7570c68c69ba0e35bbc8cf3bf98c
open: none

## Claims

Delta pass after two restacks: last pass at `8b1b9ce0` (base `1b846272`), now `aae4aef3` (base `6d50673c`). Judged SHA of every claim: `aae4aef3` unless the line says `carried from`. PR 847 head is the judged SHA (`gh pr view 847`). My logs are in `work/verifier/`, CI logs in `work/scratch/vf/`.

Interdiff: `verifier/range-diff-aae4aef.txt` (`git range-diff 1b846272..8b1b9ce0 6d50673c..aae4aef3`). The four `src/` files of the CR, its StRS, its acceptance files and its completed tests carry the same patch. Conflicts were resolved in `ci.yml`, `how-we-test.md`, `project.guidelines.md`, `test/walks/bench.ts` and, for one renamed bench call (`changeSetting` to `changeSettings`), `test/walks/editing.test.ts`. No conflict marker left (`git grep`).

C1 PASS. `just requirements-report` at head: exit 0, 753 requirements, 0 errors (`verifier/reqreport-aae4aef.log`). Base traced from `git archive 6d50673c` with `okfreq trace`; both counted by `verifier/c1-aae4aef.py` (output `verifier/c1-aae4aef.txt`).
- base, editing: 19 use cases, 33 paths, Tested by 0, Accepted by 4; all scopes (184 paths): without Tested by 111, without Accepted by 101, waivers 0.
- head, editing: 33 paths, 33 Tested by (markers outside `test/integration/`), 33 Accepted by; all scopes: without Tested by 78 (33 fewer), without Accepted by 72 (29 fewer), waivers 0.

C2 PASS. `just requirements-chunks` at head: exit 0; `verifier/c2.py` (output `verifier/c2-aae4aef.txt`): pages 19, paths 33, problems none, every path "Tested by 1" and "Accepted by 1", no empty column.

C3 PASS. CI job `visual-3` at head (PR run 52282816658, job 161692628275, log `scratch/vf/aae4aef/visual-3.log`): `test:walks` tests 85, pass 85, fail 0, skipped 0. `verifier/walktitles.py` on that log: `editing.test.ts` 19 walk titles, 19 passed; `editing-palette.test.ts` 14, 14 passed. Windows run of all walks: carried from 8b1b9ce: the walks' assertions are unchanged and CI runs them on the merged bench; three of them were also run here on Windows at head (C4).

C4 PASS. The sample of 9 breaks: carried from 8b1b9ce: no walk assertion changed. The bench was merged, so three were replayed at head in a scratch copy of the compiled head (`verifier/c4_compiled.py`, output `verifier/c4-aae4aef.txt`), each walk first unbroken (tests 1, pass 1), then broken (fail 1):
- 001-S1: "the source to hold [x] for the task, and nothing else to change"
- 004-S2, no flush on a document switch: "the typed text to be saved in the document left for another one"
- 009-S1: "one undo to restore every byte"

C5 PASS. carried from 8b1b9ce: heavy run 52189338438 (success; 29 paths named; limits). No heavy run at `aae4aef3`, and none was made here. Why the move does not change it: the acceptance and completed test files carry the same patch; the CR's `src/` files too; what the base brought to `src/page` for editing keys (`textControls.ts`) acts only in an embedded page (`isEmbeddedPage`), `editCommandKey.ts` changed a comment only, the rest is diagrams and theme; `realInput/common.ts` gained an optional argument with an empty default. `ci.yml` against the new base only adds the two groups: their limits stay 5 and 3 min.

C6 PASS. `grep -E "ForTests|showOpenDialog|TestHook|__test|_test"` over every added line of `git diff 6d50673c HEAD -- test/walks test/integration`: the same two hooks as before, `previewGroupUnlocksSettledForTests` (waits for a lock) and `getActivePreviewForTests` (reads render counters). Neither acts for the writer.

C7 PASS. carried from 8b1b9ce: the image and the test that takes it are unchanged.

C8 PASS. The CRLF walk passes in `visual-3` at head, and failed here with the join removed (C4). Real VS Code byte comparison: carried from 8b1b9ce: `typing-undo-grouping` and the four `src/` files carry the same patch.

C9 PASS. carried from 8b1b9ce: the patch of every completed test file is identical before and after the move (checked file by file, removed and added lines).

C10 retired by the specification ("its id is not reused"): nothing to prove.

C11 PASS. `gh pr checks 847` at head: every check passes (skipped: the heavy and release jobs), `static`, `static-unit` and `security` among them. `git diff --name-only 6d50673c HEAD` holds no baseline file.

C12 PASS. `gh pr checks 847` at head: all pass, `visual-4` and the four `equality` shards included. `visual-3`, the only job that runs walks: 6 min 10 s (370 s), under 540 s. The times the PR gives (before, after, each walk): carried from 8b1b9ce: they state the runs they were measured on.

C13 PASS (as amended: the small product fix is allowed). `git diff --name-only 6d50673c HEAD`: under `src/`, `host-api/documentStore.ts`, `host-vscode/documents.ts`, `session/features/blockEditState.ts`, `session/features/blockEdits.ts`; under `strs/`, EDIT-002 and the generated `editing/index.md`. Added `acceptance_exemption` lines: 0 (waivers 0 in C1).

C14 PASS. `grep` in `StRS-MDOKFSTUDIO-EDIT-002.md` at head: "last chosen" only in the constraint (line 61) and the diagram (line 70); no "remembered per workspace", no "last in edit mode"; `req_lifecycle: proposed`, paths S1 and S2.

C15 PASS. `justfile` `ci-visual` runs `test:walks` for part 3 only; the `test:breakout` line of `package.json` lists no `out/test/walks` file (count 0); `ci.yml` against the base: one line, the two groups in the `acceptance` matrix; no new job, no trigger.

## Departures from the specification

As at `8b1b9ce0`, with new SHAs: four commits instead of two (`3a838623`, `ef84ccdc`, `9079e3be`, `aae4aef3`). The intermediate commits were not run after the restack; the head is checked by CI. The bench does not merge plain edits that follow one another, as VS Code keeps them apart.

## Images

None new or changed: none opened in this pass.
