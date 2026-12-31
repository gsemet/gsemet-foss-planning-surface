# CR-753 verification: NOT VERIFIED (the PR description only)

Head: e82ba900747dd07999dd107979a1718a1d316fa7

Claims C1 to C14: all VERIFIED. UNVERIFIED: none.
Failed: "PR description" (below): the Review box names e82ba90, and no note records an approved pass at that SHA.
No code change and no new render is needed: a Driver's note, or a body edit, closes it.
Wording: 9 lines, in "PR description".

## Scope of the run

- Fourth pass. PR 914, draft, mergeable, head `e82ba900747dd07999dd107979a1718a1d316fa7`, base `main` at
  `f14a3f469e56a3bf2b0335653e224a49756afa5c`. `git status` clean before and after.
- Delta since e247771 (`git diff --stat e247771..e82ba90`): 20 files, all under `docs/` (the clip folder and
  two lines of `docs/user/mermaid.md`). One commit, `e82ba9007`.
- Run here: the clip kit `check` step on a copy of the clip folder, one limits probe, image looks and reads
  of the forge. No test suite, no take, no render. No background task.
- Logs and probe: `work/scratch/verifier4/`. Previous report kept there as `verify-e247771.md`.

## Claims

"Carried" below: `carried from e247771: only docs/ changed since`.

C1 VERIFIED, carried from e247771: only docs/ changed since. Core `diagramTextEdit` 9/9 then, with the "every written form" tests; the nine-type probe from b6c4dc6, planner unchanged.

C2 VERIFIED, carried from e247771: only docs/ changed since. Core "CR 753 C2" tests; CI visual `CR 753 C2 C13`; 92-text probe (2277 drawn, 0 wrong) from b6c4dc6.

C3 VERIFIED, carried from e247771: only docs/ changed since. Core "CR 753 C3: what cannot be written leaves the document as it is".

C4 VERIFIED, carried from e247771: only docs/ changed since. Page `diagramTextEditInChromium` 9/9: bare label, Enter, Escape, press outside, refusals, out-of-date drawing, readable reason.

C5 VERIFIED, carried from e247771: only docs/ changed since. The five "CR 753 C5" page tests and the PlantUML probe (no field, comment as before).

C6 VERIFIED, carried from e247771: only docs/ changed since. `test/session/diagramTextEdit.test.ts` in CI `static-unit`; `static-unit` passes again at e82ba90.

C7 VERIFIED, carried from e247771: only docs/ changed since. Run 52963627496, job 163982268468: `passed: real-input/diagram-text-edit (3731 ms)`.

C8 VERIFIED (e82ba90).
- `gh pr checks 914`, run 52973532020: `checks`, `static`, `static-unit`, `static-windows`,
  `static-windows-unit`, `security`, `embed`, `equality (1)` to `(4)`, `visual` to `visual-4`,
  `viewer-graph`, `report` pass; the other jobs are skipped.
- `just check` passed at this SHA: `work/check.log` (first line `check: format passed (0.5 s)`, last
  `check: passed`, `requirements-lint` included) and the Driver's note `before first push at e82ba90`.
- Real VS Code jobs ran on the branch at e247771 (run 52963627496), carried: only docs/ changed since.
  Two jobs of that run are red, judged not this CR's (below).

C9 VERIFIED (e82ba90).
- `node docs/demo-video/clip-kit/clip.mjs <copy of the clip folder> check` (what `just clip
  edit-mermaid-text check` runs, on a copy so the worktree stays clean): exit 0, every line ok
  (`clip-check.log`): 18.000 s, 1280x720, 15 fps, MP4 h264 0.28 MB, WebM 0.22 MB, GIF 960 px 0.85 MB,
  SSIM 0.99713, `scenario verify passed true`. The `check.json` it writes equals the committed one.
- The take's `verify.json`: `passed: true`, reading mode. The Markdown file of the filmed workspace against
  `stage/order.md`: two lines differ, `pay[Check and pay]` split into `stock[Check stock] --> pay[Pay]`,
  and `notify[Notify buyer]` now `notify[Email the tracking link]`. Nothing else of the diagram changed.
- `clip.md`: "**The agent is scripted.** No real AI agent runs in the take".

C10 VERIFIED (e82ba90).
- `contact-sheet.png` and the key frames: the three beats in order (the whole diagram readable; the comment,
  then the split box; the direct edit, then the redrawn text), one window, all in view.
- Storyboard approval: `02-answers.md`, "Clip storyboard approved (2026-12-31)", before the take.
  `clip.md` keeps the approved length, texts, badges and beat times.
- "Watches the cut in the pull request" is the maintainer's act: the PR shows the GIF. It has no MP4 or
  WebM link yet (Wording line below).

C11 VERIFIED, carried from e247771: only docs/ changed since. Page test `CR 753 C11 C12` (shown, thread, covering popover, hidden, off).

C12 VERIFIED, carried from e247771: only docs/ changed since. Same test; no "Edit text" in `src`.

C13 VERIFIED, carried from e247771: only docs/ changed since. Core `CR 753 C1 C13`, page `CR 753 C4 C13`, CI visual `CR 753 C2 C13`.

C14 VERIFIED, carried from e247771: only docs/ changed since. Core "CR 753 C14" tests; session "one write, its own undo step".

## PR description

Read from the forge at head e82ba90. NOT VERIFIED on one point.

**Failed: the Review box.** The Test plan has `- [x] Review: inspected, last at e82ba90`. `chantier log
CR-753` holds no approved pass at e82ba90: the last one is `r5 inspector approved at e247771 (uncommitted
clip diff)`, and no `committed as e82ba90` note follows it (the earlier heads each have theirs). To close,
with no code change: if no file changed between the r5 review and the commit, the Driver records that
note (`r5 approved at e247771, committed as e82ba90 (no file changed after the review)`) and the body
stands. Otherwise the box says what was inspected, or the delta is inspected.

What holds:
- It renders (sections, sequence diagram, table). The six image URLs answer 200, and their blobs equal the
  local evidence files and the committed GIF. No STALE mark, no internal reference, no ticket owed.
- It matches the diff: one new SwRS (EDIT-142) and four amended; the guide link from the review comments
  guide; one CHANGELOG line under `## Unreleased`.
- Impacts limits, probe `limits.cjs` on the compiled core (exit 0): a label over two lines gives no field;
  a participant with a space and no alias is refused, "This text cannot be written without changing the
  diagram. Nothing was changed."; the 2000 limit is `src/page/modules/diagramTextEdit.ts:129`.
- "they fail on the previous code": by construction, not run on the base. At f14a3f469 the planner, the
  page module, the session handler and the `previewDiagramTextEdit` message do not exist
  (`git cat-file -e`, `git grep`), and the `before-*.png` images show no field.
- Screenshots captured at b6c4dc6 still show the behaviour: since then the page module changed by two lines
  (no field outside a Mermaid diagram).

Fixes that leave the verdict:

Wording: Deliverables: "" -> "Watch the [MP4](URL) or the [WebM](URL); Git LFS keeps GitHub from playing the clip from the head, so its files are on the assets branch." (The feature clip guideline, section 6, asks for both links. Only the GIF is on the `-assets` branch: push the MP4 and the WebM there first.)

Wording: Impacts: "A double-click on a box or a labelled arrow of a diagram opens a text field." -> "In reading mode, a double-click on a box or a labelled arrow of a Mermaid diagram written in the document opens a text field."

Wording: Impacts: "before (base 9108e58) and after (b6c4dc6):" -> "before (base 9108e58) and after (b6c4dc6, carried to e82ba90: the field on a Mermaid diagram is unchanged):"

Wording: Impacts: "A refused text keeps the field open with its reason (b6c4dc6):" -> "A refused text keeps the field open with its reason (b6c4dc6, carried to e82ba90: unchanged):"

Wording: Test plan: "New or changed tests (they fail on the previous code): planner, session, page and protocol tests; a real VS Code scenario" -> "New or changed tests (they fail on the previous code): planner, session, page and protocol tests, passed at e82ba90; a real VS Code scenario, passed at e247771 (carried from e247771: documentation only since)"

Wording: Test plan: "Requirements: SwRS added and amended, markers in code and tests, `just requirements-update`" -> "Requirements: SwRS added and amended, markers in code and tests, `just requirements-update`, checked at e82ba90"

Wording: Test plan: "Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`" -> "Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`, at e82ba90"

Wording: Test plan: "- [ ] CI green" -> "- [x] CI green at e82ba90"

Wording: Known gaps: "" -> "No field opens on a diagram kept in a `.mmd` file, on a PlantUML diagram or in edit mode, and there is no keyboard way to open it."

## The two red jobs of the heavy run (e247771)

Carried. Both are judged timing faults from the logs, not proven; neither was re-run.
- `integration (1)` (163982268459): `comment-anchors`, "Timed out waiting for the document to be saved".
  Its document has no diagram. The inbox item `fix-two-flaky-integration-tests` should add this save wait.
- `stress (1)` (163982268389): `find-in-preview`, `Frame was detached`, the same error seen before this CR
  (run 52566495965). Not part of the required `checks` job, and not yet in that inbox item.

## Images

Opened at this pass, once each, under `docs/demo-video/clips/edit-mermaid-text/`: `contact-sheet.png`,
`first-last.png`, the poster, the GIF (first frame), and in `frames/` `loaded`, `comment-typed`,
`commented`, `split`, `field`, `reworded`, `redrawn`, `01-selected`, `02-pasted`. Made-up document; the
window title is `order.md - workspace - Visual Studio Code`; no user name, no home folder. The before and
after images are those of the earlier passes and were not opened again.

## Security

No security finding. PR `security` job (164015066917) passed at e82ba90. `check.json` holds no path and
no user name.
