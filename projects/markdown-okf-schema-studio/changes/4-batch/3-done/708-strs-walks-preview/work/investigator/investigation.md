# CR-708 investigation (read at HEAD 89d5c90c, nothing built or run)
Smallest change: tests, fixtures, the section 6 requirement text, docs and CI matrix/limits. No `src/` file, no new job or script.
Questions for the user: none. Risks:
R1 bench must announce setting changes itself; reopen needs a new tab
R2 PREVIEW-003 S1 real render failure is not verified on this head
R3 visual-3 time (540 s mark, no per-file limit for walks)
R4 acceptance limits and matrix are copied in other files
R5 walk and acceptance may disagree (stop condition)
R6 SwRS-008 old title and StRS-003 text copies
R7 marker block limit and baseline
R8 shared files with other batch-16 CRs
R9 export walk: memory file system and dialog
R10 C6 says four new shards; only three are new

## Files and entry points

Paths are relative to `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-708`.

Walks:
- `test/walks/bench.ts` (463 lines), `openWalk` (:168), for the 22 bench walks. To add:
  - settings that are seeded and changed (:264 returns defaults only), for 005 S2, 013 S2, 017 S1;
  - preview closed and reopened on the same workspace store (`preferences()` :141, loaded :410), for 005 S1, 008 S1, 009 S1, 010 S1;
  - a save dialog answer (:289), for 018 S1;
  - page size and reduced motion need only Playwright (004, 006, 007 S2).
- `test/walks/vscodeWindow.ts` (1017 lines, limit 1500), for 001 S1, 015 S1, 016 S1, 017 S1, 017 S2. One known lack: undo of the typing. `FakeTextDocument.editRange(offset, length, text, 1)` exists (`test/host/fakeVscode.ts:241`); the reason reaches the glow through `src/host-vscode/documents.ts:122`. The real-window proof is `test/integration/updateGlow.test.ts:136-142`.
- New `test/walks/preview*.test.ts`; `test:walks` takes every `out/test/walks/*.test.js`, so splitting needs no wiring. Copy the helpers and marker style of `test/walks/workspace.test.ts` (`press()` expands the toolbar first, collapsed in a new workspace).
- Fixtures: `test/integration/fixtures/acceptance/<group>/`, read by `fixtures(group, ...)` on the bench and `withFixturePreview` in the window (only `trust-security` has a folder today).

Acceptances (27):
- `test/integration/acceptance/rendering-core.acceptance.ts` exists (CR-700): add 001 S1, S2, 003 S1, S2.
- New `layout-width` (004-006, six), `theme-zoom` (007 S2, 008, 009), `toolbar-navigation` (010-018, eleven) files. `<group>.<kind>.acceptance.ts` is accepted if a file must be split (`test/shared/acceptanceCampaign.ts:23`).
- Completed tests: `test/integration/projectFeatures.test.ts` `run` (002 S1), `test/integration/realInput/previewWindow.ts` `scenarioToolbarState` :219 (007 S1; keep captures r02, r03 and the palette captures), `test/integration/scroll-sync-suite.ts` `runScrollSyncSuite` :286 (017 S1). 012 S1 is already accepted.
- The 005 S2 StRS marker leaves `test/visual/scenarioDefinitions2.ts` (~:1189) for a bench walk; its two SwRS markers stay.

Markers (section 4): counted on this head: 77 in-force preview SwRS, 421 scenarios (the spec says 418), 92 unmarked, the same list as the spec's table. StRS paths already marked match the spec.

Docs, CI: `.github/workflows/ci.yml` acceptance job (~:748), `docs/how-we-test.md:280`, `requirements/guidelines/project.guidelines.md` "Benches" (~:454), StRS-PREVIEW-003, SwRS-PREVIEW-008, the notes of SwRS 026-028, `requirements/tiers/log.md`.

## Risks

- R1. The session does not subscribe to settings: `src/host-vscode/activation.ts:195` calls `manager.events.onSettingsChanged`, so the bench must do the same. `stickyHeadingDepth` is read at page load, so 013 S2 goes through a new `panel.html` (the bench already navigates on it). `scrollPreviewWithEditor` defaults to true: 017 S1 starts from a seeded false. A reopen must use a new page: page state is kept in `sessionStorage` (`walk-state`), and reusing the tab would make the "kept after reopen" walks pass wrongly. Keep the additions optional so CR-703 and CR-700 walks do not change.
- R2. The spec's failing text (10,000 lines of `*a`, then ` b` and 10,000 `*`) was tried on a Windows build only. `out/` does not exist in the worktree, so I did not try it. It depends on stack size; the bench renders in process, VS Code in the render worker. Try both, on Windows and Linux, before writing the walks. 003 S1 must also remove the expected error from `host.errors`, or the walk fails at close.
- R3. 27 walks join `just ci-visual 3` (job limit 12 min). `walks` is not in `LIMITED_SUITES` (`scripts/node-test.mjs:29`), so a hung walk costs the whole job: keep bounded waits. Above 540 s, spread the walk files over the four visual jobs (justfile ~:626-655), then stop if still above.
- R4. Values derived: `timeout-minutes` 5 and test step 3 become 30 and 20 for the first heavy run, then about twice the slowest shard (all shards share it); its comment with the run id changes too. `test/build/test_workflows.py:936` asserts only the bounds (<= 30, <= 20), and :958 wants the matrix to equal the groups with files, in `GROUPS` order: `[rendering-core, layout-width, theme-zoom, toolbar-navigation, lifecycle-sync, trust-security]`. The group list is also written at `docs/how-we-test.md:280` (checked by `test/site/howWeTest.test.ts`) and `project.guidelines.md:454`. A file whose healthy time passes 7.5 min is split; `toolbar-navigation` is the likely one.
- R5. Least certain: glow and toolbar unroll under 1 s (watch before the action), 017 S2 typing in the window, reduced motion reaching the preview frame by `emulateMedia` on the workbench page (007 S2; stop if it does not), and the VS Code save dialog under Xvfb (018 S1: `files.simpleDialog.enable`, restored afterwards; `docs/demo-video/clips/export-html/` does this).
- R6. Old title in SwRS-PREVIEW-008 frontmatter and heading; `requirements-update` regenerates `swrs/preview/index.md` and the StRS-003 link line. `requirements/id-mapping-2026-12.md` keeps it. StRS-003 text changes at the four places of section 6 only.
- R7. At most 3 requirement IDs per marker block, and `scripts/marker-baseline.json` must not grow (`previewHistory.test.ts` 5, `test/core/protocol/pageStateMessages.test.ts` 5). The 061 S10, S11 tests are in the latter: mark inside the test or at the assertion.
- R8. `ci.yml`, `how-we-test.md`, `project.guidelines.md`, `log.md`, `vscodeWindow.ts` and the generated requirement pages are likely touched by CR-704 to 707 and 710: expect rebase conflicts; rerun `just requirements-update` instead of merging generated files. `vscodeWindow.ts` grows with each.
- R9. The bench `files` is a memory file system: the export would not find KaTeX under the bundle folder (`src/session/features/htmlExport.ts`), so keep math out of the 018 fixture or confirm it is read. Keep its images under allowed folders. The acceptance writes the exported file under `out/reports/` so the job uploads it (C9).
- R10. `rendering-core` is already in the matrix, so C6 will show three new shards plus `rendering-core` with new steps. Read "four" that way; no decision needed.

Not blocking, out of scope: the notes of StRS-PREVIEW-007 put the Theme button on the third toolbar row, StRS-010 on the second. A walk should find it by name.

## Work lots

Each path's walk and acceptance stay in one lot: they share a fixture, and a disagreement is a stop condition.

0. Foundation: bench additions, window undo, fixture folders, a shared preview walk helper. Probe the R2 text and the R5 unknowns first, so a stop comes early.
1. rendering-core: 001 S1, S2, 002 S1, 003 S1, S2, with the section 6 text of StRS-003 and SwRS-008.
2. layout-width: 004, 005, 006 (6 paths), new acceptance file, the 005 S2 marker move.
3. theme-zoom: 007 S1, S2, 008, 009, with the completed `scenarioToolbarState`.
4. toolbar reading: 010, 011, 012 (walk only), 013 S1, S2, 014 S1, S2 (acceptance only for S2).
5. links, panes, export: 015, 016 S1, S2, 017 S1, S2 (with the scroll suite step), 018.
6. The 92 markers and the marker repairs on the 77 SwRS, independent of lots 1-5: 6a SwRS 002-025, 072, 076, 077 (31); 6b 026-039 (24); 6c 042-049 (18); 6d 051-062 (19).
7. Closing: matrix, how-we-test, Benches, SwRS 026-028 notes, `requirements-update` and log, `just check`, C4 breaks, heavy run, limits from its times, `visual-3` times.

Lots 4 and 5 write one acceptance file: do them in order, or split it by `<kind>` from the start. Commit per lot.

## Evidence plan

Kind: tests, requirement text, docs and CI wiring. No visual change: the PR's Impacts says so in one line with that reason; no screenshot.

Before and after:
- C1, C14, C15, C16: counts of paths with each marker on the base and on the head, `just requirements-report`, `git diff --stat` against the base (no `src/`), the diff of StRS-003 and SwRS-008, and the built site's pages (C2).
- C3, C13: `test:walks` log (27 new, none skipped) on Windows and in `visual-3`, with the job time on the base and on the head and each walk's time.
- C4: a table, walk by walk, of the temporary break in `src/` and the failing assertion, reverted each time.
- C5, C17: the search for page messages, hooks, session calls and stubbed dialogs; the simulated inputs; each window addition with its real-window test.
- C6, C7, C8, C9, C10: a heavy run (`gh workflow run ci.yml --ref <branch> -f heavy=true`): link, shard logs and times, the reason shown by the failed render, the transition recorder with the preference off and on, the exported file, the captures still present.
- C11, C12: the table of the 92 and of the corrected markers; `just check`.

Cannot be shown on this Windows machine: the Linux behaviour (render failure, reduced motion, save dialog under Xvfb) and the CI times. They come from the CI runs only.
