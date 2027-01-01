# CR-765 verification: NOT VERIFIED (the posted PR body only; C1 to C11 pass)

Head: 71296855b668fe88468bb2d061ff5dc6c4803773

- Failed: "PR description": Impacts of PR 938 has neither a before/after nor a "No visual change" line.
- UNVERIFIED: none. Security findings: none.
- Wording: 6 lines, under "Wording".

## Setup and commands

Judged SHA for every claim: 7129685 (`71296855b668fe88468bb2d061ff5dc6c4803773`), a single commit on origin/main
`e4756f3cd7835980d94dc88b6b7d41df709f1947` (merge-base equals main). `git status --short` is empty before and after.
`WF` is this work folder, `WT` the worktree. All commands ran from `WT`, after `npm run compile && npm run bundle`
and `npm run bundle:web-host` (both succeeded).

- [A] `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs unit out/test/core/comments/diagramTextEdit.test.js out/test/core/comments/elementSources.test.js out/test/session/diagramFileTextEdit.test.js out/test/session/diagramTextEdit.test.js out/test/session/diagramFileComments.test.js`
  -> 90 tests, 90 pass, 0 fail, 0 skipped.
- [B] `node scripts/node-test.mjs breakout out/test/page/diagramFileTextEditInChromium.test.js out/test/page/diagramTextEditInChromium.test.js` (with `STUDIO_REQUIRE_CHROMIUM=1`)
  -> 19 pass, 0 fail, 0 skipped.
- [C] the same runner on `out/test/page/diagramFileClick.test.js out/test/page/diagramPickInChromium.test.js` -> 23 pass, 0 fail.
- [P] `node --import ./scripts/register-myst-patches.mjs WF/verifier/probe.js WT <new folder>` -> 36 PASS, `== 0 failed`
  (`verifier/probe.log`). The real flow: the built page in Chromium with the boot context of the real `rendering.ts`,
  the real preview session answering the page, real files on disk, a memory document store for the editor.

## Claims

C1: VERIFIED at 7129685. [P] a field opens prefilled on the box through `{mermaid}` with a path, an image link (`<my flow.mmd>`, `%20` in a folder, `./` in a quote, in a list item), `{image}` and `{figure}`; on labels of sequence, class, state and ER `.mmd` files, ER box and relationship included. [B] `CR 765 C1 C7` passes (box and labelled arrow).

C2: VERIFIED at 7129685. [P] after Enter only the label changes in that `.mmd` file, other files and the document unchanged; a CRLF + BOM + frontmatter + `%%` comments file, box and arrow: bytes equal the original but the label, the diagram saved. Applied: `flow.mmd(own undo step), doc.md(own undo step)`; threads stay attached (`[Saved]`, `-->|gives|`); the document is left unsaved. [A] the C2 tests pass (LF, CRLF, BOM).

C3: VERIFIED at 7129685. [P] each refusal answers its exact message, the field keeps its text, both files byte for byte: unsaved changes ("Save or revert the changes of flow.mmd before editing its text here."), file changed on disk, file gone, document changed ("The preview is out of date. Try again once it has refreshed."), empty text ("The text cannot be empty."), open Markdown edit, "VS Code could not apply the diagram edit.", a label shared by two arrows ("This text cannot be written without changing the diagram. Nothing was changed."). [A] adds the read-only reason and a file changed while the edit was planned.

C4: VERIFIED at 7129685. [P] restricted reads on and off: `drawn: ["flow.mmd"]`; a request on the `../outside.mmd` block answers stale; `outside file untouched`. [A] `CR 765 C4` passes.

C5: VERIFIED at 7129685. [B] the three `CR 765 C5` tests pass: no field on included content, a `.puml` file, the old side of a comparison card, edit mode, a read-only Studio, or when the first click opened the file.

C6: VERIFIED at 7129685. [P] `both places: no field after the write; after the patch the second place opens with "Renamed" and writes again`. [B] the three `CR 765 C6` tests pass.

C7: VERIFIED at 7129685. [B] `CR 765 C1 C7` (the clicks keep what they do) and [C] 23 pass (`diagramFileClick` and the pick tests).

C8: VERIFIED at 7129685, on CI. `gh run view 53157265542` (heavy run, headSha = head): integration (2), job 164609596412, logs `passed: real-input/diagram-text-edit (8605 ms)`. The scenario (`test/integration/realInput/diagramTextEdit.ts`, `diagramFileTextEdit`) double-clicks a `.mmd` box in a real window, types, presses Enter, checks the file saved and the drawing updated, and undoes in the file, closed then open.

C9: VERIFIED at 7129685. `git diff --numstat e4756f3cd HEAD -- test`: additions only, but the page helper `chromiumPage.ts` (12/4) and the pinned list of `test_workflows.py` (1/1); no assertion of EDIT-142 changed. The CR 753 tests pass within [A] and [B].

C10: VERIFIED at 7129685. [P] VS Code with comments shown: field, file written; Comments button hidden: no field, the click sends `previewLink`; `preview.showComments` off: same; a host with `capabilities.save` false (web Studio, Copilot canvas): `diagramFileEdit=undefined`, no field, the element is picked as before. [B] the `CR 765 C10` tests pass; the PR's `embed` job passes.

C11: VERIFIED at 7129685, on CI. Heavy run static job: `check: release-tests passed`, `check: requirements-lint passed`, `check: passed`, `ci-static: passed`; `static-unit` and `security` (detect-secrets on the commit) pass in `gh pr checks 938`. `just check` itself was not rerun locally after the round 5 fix.

## Tests fail on the previous code

The head's new and changed test files built on a detached worktree of e4756f3 (removed afterwards): 72 tests, 54 pass, 18 fail (`verifier/base-tests.log`): C1/C7, C2, C3, C4, C6, the threads and the BOM above a frontmatter. Those passing there are absence or guard cases (C5, C10, "file changed while the edit was planned").

## Gate and CI

- `$CHANTIER handoff CR-765`: unchecked `long gate passed` (none defined by the project) and `verdict`. Driver notes: `r5 approved at d531ef4, committed as 7129685`; `before first push at 7129685: just check: all pass but release-tests (pinned list), fixed in round 5, that file rerun: pass`.
- `gates/requirements-lint-r1.txt` first line `uv run --no-sync --group requirements okfreq validate requirements --check-links --project-root .` (round 1, earlier tree; the proof at head is C11).
- `gh pr checks 938` at head: every job that ran passes; the real VS Code jobs are skipped there.
- Heavy run 53157265542: every job that ran is `success`; `gallery` was still `in_progress` when last read.

## Before and after

`verifier/evidence/before-after.md`. The five PNG files were each opened and looked at: diagrams only, no username, home folder or path. Before (e4756f3): outline and "Comment" button, no field. After (7129685): field with "Collect"; "Gather" typed; diagram redrawn with "Gather"; the unsaved-changes refusal under the field.

## PR description

Read with `gh pr view 938` (draft, base main, head 7129685). It renders; its claims match the diff and the proofs above; Known gaps hides no failed claim.

Failed: Impacts holds two sentences on hosts, with no before/after and no "No visual change" or "No screenshot:" line, while the change is visible. `pull-request.guidelines.md`: "the Verifier fails a body whose Impacts has neither". Fix: attach `before-1-double-click.png` and `after-1-double-click.png` (captioned e4756f3 and 7129685) and `after-3-written.png` to Impacts, from `verifier/evidence/`. A pass on Impacts and the images then clears it.

## Wording

Wording: Changes: "" -> "- The user guide (`docs/user/mermaid.md`) describes the edit of a `.mmd` diagram."
Wording: Test plan: "the tests of the new behaviour fail on the previous code where checked" -> "the tests of the new behaviour at 7129685 fail on e4756f3 where checked"
Wording: Test plan: "fixed, and that test file rerun passes. The full `just check` was not run again" -> "fixed, and that test file rerun passes. The full `just check` was not run again; the CI static, static-unit and security jobs pass at 7129685"
Wording: Test plan: "- [x] Review" -> "- [x] Review (approved, committed as 7129685)"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green: every check that ran on the pull request passes at 7129685"
Wording: Test plan: "- [ ] Real VS Code scenario (heavy CI jobs, not run locally)" -> "- [x] Real VS Code scenario: passed in heavy CI run 53157265542 at 7129685"
