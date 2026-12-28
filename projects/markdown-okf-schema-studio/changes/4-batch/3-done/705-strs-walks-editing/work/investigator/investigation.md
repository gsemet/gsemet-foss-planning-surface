# CR-705 investigation (before round 1, base origin/main 3c4322ff)
- Smallest change: the spec as written: extend `test/walks/bench.ts`, add 2 walk files, complete 14 tests, add 2 acceptance files, 2 CI shards, EDIT-002 text. No `src/` change unless a walk fails.
- R1 (Risk R1): the bench lacks most spec additions; the second preview is a refactor of `openWalk`.
- R2 (Risk R2): undo and edit keys on the bench are a model; only the real window proves them.
- R3 (Risk R3): a capture of VS Code's file dialog shows the folder path, hence possibly the home folder.
- R4 (Risk R4): clipboard HTML, file dialog and the new shards are first proven by the heavy CI run.
- R5 (Risk R5): added steps in existing scenarios run 11 times in stress; no unit test sees the added time.
- R6 (Risk R6): two existing helpers would silently weaken a walk (command undo, CRLF normalised).
- Questions for the user: none.

## Files and entry points

| File | What happens there |
| --- | --- |
| `test/walks/bench.ts` (505 lines; `openWalk` l.185) | the additions below |
| `test/walks/editing.test.ts`, `editing-palette.test.ts` (new) | 33 walks; style: `test/walks/trust.test.ts` |
| `test/integration/realInput/`, `checkboxToggle.test.ts` | 14 tests to complete and mark (spec section 3) |
| `test/integration/acceptance/block-editing.acceptance.ts`, `palette-slash.acceptance.ts` (new) | 13 acceptances; helpers in `acceptance/support.ts` |
| `test/integration/fixtures/acceptance/block-editing/`, `palette-slash/` (new) | walk documents; already in the visual scope |
| `.github/workflows/ci.yml` l.748-785 | `acceptance` matrix (l.761) becomes rendering-core, block-editing, palette-slash, trust-security; timeouts l.756, l.785 |
| `requirements/guidelines/project.guidelines.md` "Benches" | l.415-416 (one file per scope), l.423-425 (bench stands for the save key only), l.438-439 (groups) all become untrue |
| `docs/how-we-test.md` l.273 | groups with acceptance files |
| `requirements/tiers/strs/editing/StRS-MDOKFSTUDIO-EDIT-002.md`, `tiers/log.md` | text correction (spec section 4); frontmatter key is `req_lifecycle: proposed` |

### Spec bench additions against `bench.ts` today

| Addition | In bench.ts? | Entry point |
| --- | --- | --- |
| Page saved state | yes (sessionStorage, l.439-440) | none |
| Clipboards | host half only (`record.clipboard`, l.331-332) | grant `clipboard-read/write` on the context (l.237), as `test/embed/editing.test.ts` l.130 |
| Undo history | no (memory store, l.257) | record in the `documents` wrapper (l.265, override `applyEdits`, honour `ownUndoStep`); report reason `undo` at l.452; model `src/host-web/webDocumentStore.ts` (no merging there) |
| VS Code's edit keys | no (only the save chord, l.125, l.428-445; `setPreviewEditing` no-op, l.330) | read `contributes.keybindings`; call `manager.runEditCommand` as `activation.ts` l.166 |
| Second preview, same workspace memory | no (`preferences()` l.158, one panel and page per `openWalk`) | `walk.reopen()` on the same manager |
| Settings that change | no (l.302, `never.event`) | mutable map and event wired to `manager.events.onSettingsChanged`, as `activation.ts` l.195 |
| File dialog | no (`pickFile` answers undefined, l.326) | the walk names the file; host code keeps checking it |

`npm run test:walks` in job `visual-3` already exists. CR-700 added `Uint8Array` files and recorded diagnostics.

### Recount on 3c4322ff
- Editing: 19 StRS, 33 paths, 0 Tested by, 4 Accepted by (EDIT-004 S2, 005 S1, 006 S1, 016 S1): 33 walks and 29 acceptances to add, as the spec says. No editing StRS or e2e group changed since the spec's base.
- All scopes (108 StRS, none retired): 184 paths, 158 without Tested by, 143 without Accepted by; after the CR: 125 and 114.
- Counted from the markers by a throwaway script, not by `just requirements-report`.

## Risks

### R1: most bench additions are missing
Only saved state and half of the clipboards exist. `panel`, `page`, the message queue and the session are single closures of `openWalk`; `reopen()` (EDIT-002 S2, EDIT-011 S1) must rebuild them without changing the delivery and trust walks. Do the bench first and rerun `test:walks` before writing walks. Time is not a worry: job `visual-3` took 294 s on main (run 52118579560) against the 540 s mark; the 10 walks today take 11.2 s.

### R2: the bench's undo is a model
In VS Code, undo merging belongs to the editor (`src/host-vscode/documents.ts` l.135-154) and the preview's keys reach the page through a host command that runs `execCommand("undo")` (`src/page/features/textControls.ts` l.157-189). A walk can pass on the bench and fail in the real window: the spec then says stop and report. Checked: Alert writes and then lists types, Admonition lists types and then writes, so each path's "one undo" holds in the code.

### R3: the file dialog capture and the floor
Fixtures are created inside the checkout (`test/integration/realInput/harness.ts` l.28, l.78), and VS Code's own dialog shows the current folder. A local capture would show the user's home folder, a CI one the runner's. Crop or mask the path field, or give that one walk a neutral folder; never publish the raw shot.

### R4: proven late
HTML on VS Code's clipboard and driving its file dialog under Xvfb cannot be shown before the heavy run (`gh workflow run ci.yml --ref <branch> -f heavy=true`); run it after commit 1, not only at the end. The `acceptance` job limits are 5 min (job) and 3 min (step); two shards today take 115 s each. The spec's 30/20 for the first run, then tightened, covers it.

### R5: stress time
`test/build/hangWatchdog.test.ts` (about l.353-374) estimates the stress deadline as scenario count x 3.96 s, so longer palette, slash menu and checkbox scenarios do not move it. Jobs `stress` took 487 s and 602 s with a 25 min step: there is margin; read the times of the heavy run.

### R6: helpers that weaken a walk
`scenarioTypingUndoGrouping` undoes with `executeCommand("undo")` (`textEditing.ts` l.361): the added CRLF round needs a real key press. `withFixturePreview` turns CRLF into LF (`acceptance/support.ts` l.103-104): EDIT-009 S1 needs its own set-up.

## Questions for the user
None. A product bug found by a walk follows the standing rule: small `src/` change with a test inside the CR, a large or behaviour-changing one becomes a question.

## Evidence plan

Kind of change: tests, CI and one requirement text; no visible product change (PR Impacts: "No visual change", with the reason). Technique: the test and e2e environments (`npm run test:walks`, the real VS Code acceptance window, the heavy CI run).

| What | Before | After |
| --- | --- | --- |
| Editing paths / Tested by / Accepted by (C1, C2) | 33 / 0 / 4 | 33 / 33 / 33, from `just requirements-report` and the built site |
| All-scope paths without Tested by / Accepted by | 158 / 143 | 125 / 114 |
| Walks run (C3) | 10, 11.2 s | 43, none skipped, on Windows and in CI, each time listed |
| Each walk can fail (C4) | none exists | one temporary break per walk (two for EDIT-002 S2), named in the PR, never committed |
| Acceptance shards (C5) | rendering-core 115 s, trust-security 115 s | four shards green, heavy run link, times and limits; integration and stress green |
| CI times (C12) | visual-3 294 s | under 540 s |
| No hook, no faked page or host answer (C6); no `src/` file, no other StRS text, no exemption (C13, C14) | - | greps and `git diff --stat` |
| CRLF kept (C8) | - | byte comparison in both columns of EDIT-009 S1 |
| Existing tests only gain steps (C9) | 14 tests | same assertions and captures; additions listed |
| VS Code's own file dialog is what was driven (C7) | - | one capture from the EDIT-013 S1 acceptance, path field cropped or masked (R3) |
| Gates (C11, C15) | - | `just check` green, no baseline growth; each walk file in exactly one visual job |

A product fix, if one is needed, adds its own before/after: the walk failing on the base, passing at the head.

Cannot be shown: VS Code's undo merging on the bench; the macOS keys in CI; HTML clipboard and the file dialog of real VS Code on a Windows CI runner.
