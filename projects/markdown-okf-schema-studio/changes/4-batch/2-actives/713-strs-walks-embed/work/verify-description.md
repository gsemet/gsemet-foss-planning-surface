# CR-713 description check of PR 855: NOT VERIFIED
Head: 82a163c93cbda12413b4cf04a4f92ec71afcfbb1
Failed: D1 (Changes: the markers are called those of the use case itself), D2 (details: they are called its edit and dispose paths).
Cause: the markers are of the software requirement SwRS-MDOKFSTUDIO-EMBED-001 (image addresses), not of the use case StRS-MDOKFSTUDIO-EMBED-001.
The rest of the posted body passes. Wording: 9 lines below.

Posted body (GraphQL `body`, `bodyHTML`) read with `work/verifier/body-probe.py <CR>`: equal to `work/pr-body.md`; 7 sections,
4 folds, 4 tables, 6 checkboxes, 0 images; no user name or home folder; the mermaid block renders in Chromium with the
repository's mermaid. No `issue:` line, so no ticket. `CR` = the CR worktree, clean at the head.

## Failed

D1 FAIL at 82a163c. Posted, Changes: "settings, and two markers of the embed use case itself".
D2 FAIL at 82a163c. Posted, details: "a rendering test marks the edit path instead of the dispose path" and "one image
test no longer marks the dispose path".

`git diff origin/main HEAD -- test`: every moved or removed marker is a `SwRS-` one. `test/embed/rendering.test.ts`:
`SwRS-MDOKFSTUDIO-EMBED-001#S4` to `#S1`; `test/host-web/hostBridgeInChromium.test.ts`: `SwRS-...-EMBED-001#S4` removed.
`requirements/tiers/swrs/embed/SwRS-MDOKFSTUDIO-EMBED-001.md`, "The host asks the application for image addresses":
S1 "The address of an image comes from the application", S4 "An address on a new origin widens the policy".
The use case (`strs/embed/StRS-MDOKFSTUDIO-EMBED-001.md`) is another file: S1 "Open, edit, report the change and undo",
S4 "Dispose, then create a new Studio"; none of its markers is moved or removed. A reader would believe that the
dispose path of the use case lost a test.

Replace:
- Changes bullet: "- Test markers that named another scenario of a software requirement are moved or removed (image addresses, notices and pickers, the content policy, message classes), and one is added (a refused unknown theme)."
- "Markers moved" bullet: "- Markers moved: the new image address test marks notices and pickers; the validator tests mark the scenario on schema validation under the content policy; a rendering test marks \"the address of an image comes from the application\" instead of \"an address on a new origin widens the policy\", with a new assertion. Marker added: a settings test marks the refusal of an unknown theme."
- "Markers removed" bullet: "- Markers removed: one reply test no longer marks the scenario on message classes, and one image test no longer marks \"an address on a new origin widens the policy\". Other tests keep both."

"Other tests keep both": `webPanel.test.ts:264,280` (EMBED-001#S4), `test/session/modeGate.test.ts:93,126` (EMBED-021#S1).

## Passed

Proofs of this pass, plus `work/verify.md` (judged a784667; same tree as the head: `git rev-parse 'a784667^{tree}'
'HEAD^{tree}'` both c4fca9d3; `git range-diff` of the two commits `=`, `=`).

- New unit test fails on the previous code, judged 82a163c: `python work/verifier/unit-base.py <CR>` (copies under
  `out/`, removed after): head 8 of 8 pass; with `textControls.ts` of f341e193, "inside a web application the editing
  keys of a text box apply at once" fails ("block text box: select all", [5,5] for [0,13]), 7 pass.
- "20 runs in a row of the eight walks", judged 82a163c (verify.md had 5 and the Coder's word):
  `sh work/verifier/runs20.sh <CR>`: 40 of 40 files with 4 passes (160), 0 fail, 0 skipped, 80 of 80 `setMode` and
  `dispose` calls at try 1. Logs `work/scratch/c5-20.log`, `c5-20-build.log`.
- Walk breaks: C4. Paths and steps tables: C1, C3. Assertions: C6, C10. CI job times and links: C7, C13.
- Editing keys, before and after, VS Code unchanged, Copilot canvas: verify.md "The product fix"; `canvasClient.ts:6`
  builds on `createWebStudioParts`.
- "disabled and says why": SwRS-EMBED-021#S5, `test/page/readonlyControls.test.ts`, run by `static-unit` (pass at head).
- Local gates (unchecked box): `batch-16-CR-713-check.tmp` beside the worktree (written 07:57Z, after a784667 was
  committed, before the push): 17 steps pass, `unit` 9000 pass, 1 fail ("a small frame can be moved and removed...");
  Driver's note "before first push at a784667" (passes alone). "Last rebase changed no file": same trees.
- Review box: log "r2 approved at ea03dd80..., committed as a784667", then the push of 82a163c from a784667.
- Requirements box: the diff holds EDIT-003, EDIT-015, the regenerated `editing/index.md` and the log entry. Changelog
  box: the diff adds one line under `## Unreleased`.
- Impacts: says nothing is drawn differently, with the reason and the before and after in words.
- "CI green" unchecked: true when posted. `gh pr view 855` now: every job that ran at 82a163c passes (run 52270761260);
  integration, acceptance, stress, perf skipped.

## Wording

Wording: title: "fix(editor): apply the editing keys in an embedded Studio, and walk it" -> "fix(editor): apply the editing keys in an embedded Studio, and test each embed path from start to end"
Wording: Impacts: "No screenshot: the change is in what keys do" -> "No visual change: the change is in what keys do" (the line the project's pull request guideline names)
Wording: Test plan: "the unit tests passed in CI before the last rebase, which changed no file" -> "the unit tests pass in CI at 82a163c"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green at 82a163c ([run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52270761260)); the jobs that start a real VS Code did not run for this pull request"
Wording: Evidence of the walks: "Each walk was run against" -> "At a784667 (carried: same files as the head), each walk was run against"
Wording: CI jobs that run the walks: "None of the walks was skipped." -> "None of the walks was skipped. Times and logs carried from a784667 (same files as the head)."
Wording: Assertions and markers: "(notices and pickers, scenario 7)" -> "(notices and pickers)" (no scenario ids in a body; moot with the replacement above)
Wording: Assertions and markers: "(engines, scenario 3)" -> "(content policy)" (moot with the replacement above)
Wording: Assertions and markers: "also marks scenario 4" -> "also marks the refusal of an unknown theme" (moot with the replacement above)
