## Summary

The published requirements site showed no test under "Tested by" for any path of the ten workspace use cases, and almost none under "Accepted by". This adds walks that go through every step of those paths, so the site tells the truth about what is proven. It also gives a test to every workspace scenario that no test marked.

One of those walks found a bug, fixed here: after a window reload, the side preview came back a few lines earlier than where you were reading when the editor's sticky scroll was on (the default).

## Deliverables

| Column | Where the walks run |
| --- | --- |
| "Tested by", 20 paths | the real host code of the Studio over an in-memory VS Code window, with the built page in Chromium (`visual-3`) |
| "Tested by", finding a Studio setting | a test reading the manifest of the packaged VSIX (`static`, `static-windows`) |
| "Accepted by" | real VS Code, in a new `lifecycle-sync` acceptance shard and in completed integration tests |

```mermaid
flowchart LR
  T[walk] -->|acts as a user| W[VS Code window in memory]
  W --> H[real extension, host and session code]
  H --> P[built page in Chromium]
```

## Changes

- New walk bench window `test/walks/vscodeWindow.ts`, the page server it shares with the existing bench, and `test/walks/workspace.test.ts`.
- New `test/integration/acceptance/lifecycle-sync.acceptance.ts`; existing integration tests completed.
- Fix: after a window reload, the restored reading line now wins when the editor differs from it only by its sticky lines (`activation.ts`, `scrollSync.ts`), with a unit test, two scenario rows and a changelog line.
- A test of the packaged manifest's settings in `test/security/installAndPackage.test.ts`.
- Scenario tests added or marked, and markers that named the wrong scenario corrected.
- CI: `lifecycle-sync` joins the acceptance matrix; the visual scope now holds `src/extension.ts`, `src/host-vscode/` and `test/host/`.
- Documentation: the window in memory and its rules (requirements guidelines, `docs/how-we-test.md`, glossary) and the restored reading line (`docs/scroll-anchoring.md`).

## Impacts

After a window reload the side preview comes back where you were reading. No other visible change. A pull request that changes only the extension host now also runs the visual and equality jobs.


The settings editor, as the acceptance reads it in real VS Code (run at 75e4e6b; the settings are unchanged since):

![The Studio settings groups in the VS Code settings editor](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/563bb5a8f584ff1917af4cde247fe534c6d04463/work-007-settings.png)

## Blast radius

Grade: 2. A small change of where a restored side preview opens, more tests and a CI acceptance shard; a plain revert restores the previous behaviour and pipeline.

## Human decisions

- Finding a Studio setting is "Tested by" a test that reads the packaged manifest, an exception limited to that path.
- A walk may run over a simulated VS Code window; only VS Code is simulated.

- A product bug found by a walk or an acceptance is fixed in this pull request with a small change and a test, although it was planned to change tests only.

## Autonomous decisions

- The window in memory keeps a text editor's visible line numbers when text is added above, as real VS Code does.
- The command check of the stock preview moved later in its test, away from a delayed render.

## Known gaps

- After a reload, an editor whose first visible line is above the saved line by no more than its sticky scroll lines is taken as unmoved, even if it was moved there without the preview following.
- A sticky scroll setting overridden for Markdown only is not read by that rule.
- The reload campaign's zoom check ("zoom survives closing and reopening") failed in some local runs, also before the fix; its cause is unknown.
- The `lifecycle-sync` acceptance shard runs on pushes to `main` or on demand, not on pull requests.
- The `stock-coexistence` integration step is flaky at its split-editor assertion, also on the unchanged test (seen locally and on earlier branches): a heavy `integration (1)` run can go red on it.

## Test plan

- [x] New or changed tests (each walk fails when its path is broken, table below)
- [x] Requirements: markers added and corrected, `just requirements-update`
- [x] Changelog: one line under `## Unreleased` for the reload fix
- [x] Local gates: `just check` passed at 89d5c90
- [x] Review at 89d5c90
- [x] CI green at 89d5c90, and [a heavy run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52150144559) of the real VS Code jobs (green after re-running once a Windows unit job that hit its time limit)

## Evidence tables

Judged at 89d5c90. Declared paths of the workspace use cases: 21, all with a "Tested by" and an "Accepted by".

<details>
<summary>Each walk fails when its path is broken (temporary breaks, not committed)</summary>

| Path | Break | Failure |
|---|---|---|
| 001#S1 | groupLock.ts `lockEditorGroup` does nothing | group column 2 !== 1 |
| 001#S2 | activation.ts `createSession` false to true | label 'Studio · first.md' != 'first.md' |
| 002#S1 | `onActiveEditorChanged` does nothing | timeout: page to show Second |
| 002#S2 | refresh command does nothing | timeout: new render after Refresh |
| 003#S1 | `documents.onDidChange` does nothing | timeout: "Typed now. Text." |
| 003#S2 | `settings.onDidChange` does nothing | timeout: line numbers |
| 004#S1 | pageLoadState.ts `PENDING_OVERLAY_DELAY_MS` 600000 | timeout: overlay |
| 004#S2 | dependencyWatch.ts no `setMissingSource` | timeout: "Preview source missing" |
| 005#S1 | `onVisibleRangesChanged` does nothing | timeout: preview follows |
| 005#S2 | anchorPolicy.ts `shiftLineForEdits` returns the line unshifted; also page scrollCore.ts `programmaticScroll` does nothing | timeout: paragraph 40 |
| 006#S1 | the reload fix removed (`activation.ts` does not keep the saved line) | timeout: waiting for the same place |
| 006#S2 | workspaceChoices.ts stores nothing | timeout: zoom |
| 008#S1 | previewManager.ts no `diagnostics.clear` | timeout: Problems |
| 008#S2 | `onFoldersChanged` does nothing | timeout: restricted reads |
| 009#S1 | openInStudioAtLine.ts line+9 | timeout: marked line |
| 009#S2 | studioAsText.ts position 0 | timeout: text line |
| 009#S3 | editorJumps.ts no `emitter.fire` | timeout: "Found words." |
| 009#S4 | activation.ts migration not run | timeout: associations |
| 010#S1 | sourceStudioPair.ts `makePair` swapped | layout text:b and studio:a |
| 010#S2 | sourceStudioPair.ts `anchorModeChanged` ignores linked | ['text:b.md','studio:b.md'] != ['text:b.md','studio:a.md'] |

</details>

<details>
<summary>Behaviours of the in-memory window and the real-window test showing each</summary>

| Behaviour | Real-window test that shows it |
|---|---|
| one object per group and tab, view column renumbered in place | sourceStudioPair.test.ts |
| focus first/second/third group | openAtLineProbe.test.ts, sourceStudioPair.test.ts |
| lock of the active group | realInput/previewWindow.ts `scenarioPreviewGroupLock` |
| a press in a webview focuses its group | same |
| a file opens in the unlocked group used last when the active one is locked | same |
| webview tab view type prefix (read by groupLock to unlock the preview's group) | same |
| unlock of a group; an empty group closes once unlocked | workspaceDisposal.test.ts |
| an empty group closes unless locked or the only one | workspaceDisposal.test.ts, sourceStudioPair.test.ts |
| hidden webview takes no message, catches up when shown | realInput/previewWindow.ts RI-T31b |
| hidden webview page is dropped, built again from html and saved state | realInput/pendingLink.ts |
| preview tab replaces the group's preview tab | sourceStudioPair.test.ts |
| split editor right; close a tab; close a group | sourceStudioPair.test.ts |
| editor association opens Studio | reverse-migration-suite.ts |
| selection of an opening lands a tick later, kind Command | openAtLineProbe.test.ts |
| a reveal moves the visible lines and reports them | sidePreviewJump.test.ts, scroll-sync-suite.ts |
| a line revealed at the top keeps the sticky lines above it | the reload campaign (`reloadReading.ts`) |
| typing in a text editor | acceptance/lifecycle-sync.acceptance.ts (003 S1) |
| an edit above leaves the editor's visible line numbers | acceptance/lifecycle-sync.acceptance.ts (005 S2) |
| file written on disk reaches watchers and a clean document | lifecycle.test.ts, incomingChanges.test.ts |
| deleted file keeps its tabs | acceptance/lifecycle-sync.acceptance.ts (004 S2) |
| settings change event | sourceStudioPair.test.ts |
| remove a workspace folder | workspaceDisposal.test.ts |
| Reload Window: tabs and locks return, serializer and editor provider called | reload-suite.ts, serializer.test.ts, reloadPair.ts |

Not workbench behaviours, so no test is named: the height of a text editor (a chosen size); file search, folder read, file delete, problems list and opening a link are stand-ins of the API.

</details>

<details>
<summary>No walk posts a page message, sets a hook or calls the activation, the manager or a session</summary>

`grep -nE "fromPage|postMessage|fireEvent|hook|recordForTests|activation|manager\b|\.manager|session" test/walks/workspace.test.ts` finds only the header comment and `sessionStorage`; the same search over `lifecycle-sync.acceptance.ts` finds nothing.

</details>

<details>
<summary>The scenarios that had no test</summary>

| Scenario | What, where |
|---|---|
| 001#S3 | marked security/lifeReq.requirements.test.ts; marked security/package-contract.test.ts |
| 002#S2 | marked host-memory/memoryHost.test.ts |
| 003#S1 | marked security/package-contract.test.ts |
| 003#S5 | written host/lifeReq.scenarios.requirements.test.ts |
| 003#S6 | written host/lifeReq.scenarios.requirements.test.ts |
| 003#S12 | completed host/lifeReq.requirements.test.ts |
| 003#S13 | written host/lifeReq.scenarios.requirements.test.ts |
| 003#S14 | written host/lifeReq.scenarios.requirements.test.ts |
| 003#S16 | completed host/lifeReq.requirements.test.ts |
| 005#S1 | marked security/package-contract.test.ts |
| 005#S2 | completed host/lifeReq.requirements.test.ts |
| 005#S3 | marked integration/stockCoexistence.test.ts |
| 005#S6 | marked host/lifeReq.requirements.test.ts |
| 006#S4 | written host/lifeReq.scenarios.requirements.test.ts |
| 007#S2 | marked integration/lifecycle.test.ts |
| 007#S6 | written host/lifeReq.scenarios.requirements.test.ts |
| 007#S9 | marked host/lifeReq.requirements.test.ts |
| 008#S4 | marked host/lifeReq.requirements.test.ts |
| 008#S6 | written page/runtimeScroll.test.ts |
| 009#S2 | marked host/lifeReq.requirements.test.ts |
| 011#S5 | marked host/lifeReq.requirements.test.ts |
| 012#S2 | written host/lifeReq.scenarios.requirements.test.ts |
| 012#S6 | completed page/lifeReq.requirements.test.ts |
| 012#S8 | completed page/lifeReq.requirements.test.ts |
| 013#S1 | written core/preview/previewStatus.test.ts |
| 013#S2 | written page/lifeReq.requirements.test.ts |
| 013#S3 | written core/preview/previewStatus.test.ts |
| 013#S4 | written core/preview/previewStatus.test.ts |
| 014#S2 | marked integration/serializer.test.ts |
| 014#S3 | marked host/lifeReq.requirements.test.ts |
| 015#S1 | completed host/lifeReq.scenarios.requirements.test.ts |
| 016#S3 | marked core/preview/contentPatch.test.ts |
| 016#S4 | marked core/preview/contentPatch.test.ts; written host/lifeReq.scenarios.requirements.test.ts |
| 017#S1 | written host/lifeReq.scenarios.requirements.test.ts |
| 017#S6 | marked page/modules/motion.test.ts; completed page/modules/motion.test.ts |
| 018#S6 | completed page/runtimeScroll.test.ts |
| 019#S4 | written page/runtimeScroll.test.ts |
| 019#S5 | completed host/diffPreview.requirements.test.ts |
| 019#S7 | marked session/lifeReq.requirements.test.ts |
| 020#S2 | marked core/scroll/anchorPolicy.test.ts |
| 020#S5 | completed core/scroll/anchorPolicy.test.ts; written host/lifeReq.scenarios.requirements.test.ts |
| 020#S6 | marked page/runtimeScroll.test.ts |
| 021#S1 | marked page/pageTimers.test.ts |
| 021#S2 | marked page/pageTimers.test.ts |
| 022#S3 | completed host/lifeReq.requirements.test.ts |
| 022#S6 | completed core/state/previewState.test.ts |
| 023#S4 | completed host/lifeReq.requirements.test.ts |
| 023#S6 | completed host/lifeReq.requirements.test.ts |
| 024#S1 | completed integration/stockCoexistence.test.ts |
| 024#S4 | marked integration/stockCoexistence.test.ts |
| 025#S3 | marked host-vscode/groupFocus.test.ts |
| 025#S5 | marked integration/realInput/previewWindow.ts |
| 026#S3 | written security/package-contract.test.ts |
| 026#S4 | marked core/configuration/settingsRegistry.test.ts |
| 027#S7 | marked core/protocol/pageStateMessages.test.ts; marked core/protocol/pageToHost.test.ts |
| 028#S1 | marked page/modules/commentsToggle.test.ts; marked page/modules/tocColumn.test.ts; marked page/runtimePageControls.test.ts |
| 035#S1 | marked visual/lineMarkerScenarios.ts |
| 038#S2 | marked core/navigation/jumpSignal.test.ts; written host/lifeReq.scenarios.requirements.test.ts; marked session/toolbarReq.requirements.test.ts |
| 040#S2 | marked session/toolbarReq.requirements.test.ts |
| 041#S1 | completed host/editorJumps.test.ts |
| 044#S2 | marked page/runtimeLineMarkerPlacement.test.ts |
| 056#S2 | completed security/trustReq.requirements.test.ts |
| 058#S2 | written host/lifeReq.scenarios.requirements.test.ts |

Misplaced markers corrected: 009#S1 to S2 (host lifeReq), 011#S3 to S5 (settings test; S3 stays on the folder test), 014#S5 moved, 014#S1 to S2 (serializer), 021#S4 to S1 (pageTimers).

</details>

<details>
<summary>Times</summary>

| CI job | before (runs 52094090274 and 52094088039, same tree as `main` at b2d72fc) | at 89d5c90 (pull request run) |
| --- | --- | --- |
| `visual-3` (mark 540 s) | 272 to 280 s | 325 s |
| `static` | 242 s | 192 s |
| `static-windows` | 298 s | 259 s |

Real VS Code, heavy run: `acceptance (lifecycle-sync)` 86 s, `acceptance (trust-security)` 106 s, `acceptance (rendering-core)` 115 s; the shards keep limits of 5 minutes for the job and 3 for the test step (about twice the slowest). `integration` 587, 520 and 263 s.

Walk times below are carried from the run at 75e4e6b, not re-read at 89d5c90.

| Walk | Time on `visual-3` |
| --- | --- |
| WORK-001 S1 | 2.2 s |
| WORK-001 S2 | 1.9 s |
| WORK-002 S1 | 1.3 s |
| WORK-002 S2 | 1.6 s |
| WORK-003 S1 | 1.6 s |
| WORK-003 S2 | 3.4 s |
| WORK-004 S1 | 4.1 s |
| WORK-004 S2 | 0.9 s |
| WORK-005 S1 | 0.8 s |
| WORK-005 S2 | 1.0 s |
| WORK-006 S1 | 1.7 s |
| WORK-006 S2 | 1.0 s |
| WORK-008 S1 | 4.3 s |
| WORK-008 S2 | 0.9 s |
| WORK-009 S1 | 1.3 s |
| WORK-009 S2 | 2.6 s |
| WORK-009 S3 | 1.5 s |
| WORK-009 S4 | 1.0 s |
| WORK-010 S1 | 2.5 s |
| WORK-010 S2 | 4.8 s |

</details>
