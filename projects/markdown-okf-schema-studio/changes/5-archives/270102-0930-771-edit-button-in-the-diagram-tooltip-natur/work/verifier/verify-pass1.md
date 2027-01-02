# CR-771 verification: NOT VERIFIED

Head: 3d33fd58ed8d09c4c8bb050cd6e6d245924d4138

- Failed: C7 (see "C7"): the real VS Code scenario fails at its new Edit step, heavy run 53228863378, job `integration (2)`.
- UNVERIFIED: none. Not judged in a full pass: the PR description part of C8.

## Method

- Judged SHA of every claim: 3d33fd58ed8d09c4c8bb050cd6e6d245924d4138 (worktree clean); "before" is base 7f70039b0.
- PR run 53228864702 (headSha 3d33fd5, conclusion success): page tests (job `visual`) 253 tests, 253 pass, 0 fail, 0 skipped; `embed` 34 tests, 33 pass, 1 skipped (webkit); `visual-2` 12/12, `visual-3` 178 pass 1 skipped, `visual-4` 32/32. Read with `gh api .../actions/jobs/<id>/logs`.
- Own probe `work/verifier/probe.cjs`: real web-host page in Chromium, `node probe.cjs <root> <before|after> work/verifier/evidence`, on the head and on a detached base worktree (since removed).

## Claims

C1 PROVED. PR run, `CR 771 C1 C2 C3: the tooltip offers Edit ...` passes: a box and a labelled arrow show Edit (label "Edit the text of this element") and the hint; Edit gives value, focus and full selection as the field. `CR 765 C1 C7` (.mmd) passes: Edit opens the field on "Kept", `previewLink` sent 0 times. Probe: click gives `comment 1 edit 1 "Comment\nEdit\nDouble-click to edit"` (light, dark); base gives `edit 0`.

C2 PROVED. Same CR 771 test: group, unlabelled arrow, .mmd box the host cannot save, class member row show Comment alone. `test/embed/copilotCanvas.test.ts` (embed job, pass): no Edit button in the canvas. Visual scenarios (PlantUML) pass with an Edit count of 0. Probe, comments hidden: `tooltip 0 edit 0`, `double-click field 1`. Element with a thread: `test/page/diagramTextEditInChromium.test.ts` passes in the same run.

C3 PROVED. `CR 771 C1 C2 C3` (apart, in window, element not covered) and `CR 771 C3: the tooltip and Set target stay apart and inside the window at each of its edges` pass. Pictures after-tooltip-*: no overlap.

C4 PROVED. `CR 771 C4: the field takes the place, the font and the colour of the label ...` (box, diamond, class name, participant, arrow label; centre within 3 px; fill; no stray pixel; light, dark, classDef) and `CR 771 C4: ... 11 CSS pixels` pass. Pictures after-edit-*: old label replaced, shape visible.

C5 PROVED. `CR 771 C5 C6: a long text wraps and grows ...`, `C5: where Mermaid does not wrap ...`, `C5: the open field stays on its label through a zoom ...` pass; visual scenarios v83/v84 (long text, light and dark) pass.

C6 PROVED. Probe differential, `cmp outcomes-before.json outcomes-after.json`: identical (Escape, press outside, empty+Enter, Enter in composition, maxlength 2000, paste, `<br/>` shown/saved/reopened, Shift+Enter, Enter; same written source). Paste on the head: `CR 771 C5 C6` passes (`"one\r\ntwo\nthree\n"` gives "one two three"); the probe's base paste value is weak evidence (probe inserted it). Test diff: selector `input` to `textarea`, the "no Edit text button" check removed, Edit assertions added. Note: an inner pasted line break becomes a space (EDIT-142 S11 says so; the spec says "dropped").

C7 FAILED. Heavy run 53228863378 (head 3d33fd5), job `integration (2)` (164836889322): `failed: real-input/diagram-text-edit: Timed out waiting for the field with the focus.`, `STEP failed: real-input`. Stack: `diagramTextEdit.js:90:13` from line 111, that is `assert.equal(await open(BOX_B, "edit"), "Review")`: the Edit step this CR adds. The two earlier double-click edits passed and the Edit button appeared. Focus: webview iframe. Attempt 1, no picture of the step, cause not established. Probe replica of the same steps in Chromium passes (`field 1 focused true`), so it is seen in VS Code only. Base main heavy run 53217917418 passed (scenario without the Edit step). `integration (1)`, `integration (3)`, both `stress` and all acceptance jobs passed; visual and equality jobs of that run were still running.

C8 PROVED for the scenarios: `test/visual/diagramPickScenarios.ts` (tooltip; open field with long text, light and dark; v83/v84) passes in the PR run. PR description pictures: not judged in a full pass.

C9 PROVED by note and CI: Driver note "before first push at 3d33fd5: just check: pass"; PR run `static`, `static-unit`, `static-windows`, `static-windows-unit` pass (`just requirements-lint` is part of `ci-static`). Not re-run here (card).

## Pictures (`work/verifier/evidence/`, same flowchart, device scale 2)

before/after x tooltip/edit x light/dark, 8 files, each opened: cropped to the diagram area, no username or path. Before: Comment alone above the diamond; a boxed input far wider than the label. After: Comment, Edit and hint below the diamond, not covering it; the field is a thin outline around "Approved?" inside the diamond. Light and dark are each in their theme.
