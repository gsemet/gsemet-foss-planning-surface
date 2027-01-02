# CR-703 investigation (base 788afd91)
Smallest change: `test/walks/vscodeWindow.ts` + `workspace.test.ts`, `lifecycle-sync.acceptance.ts`, 8 completed tests, the VSIX manifest test, 63 markers, scope list, acceptance matrix, docs. Nothing under `src/`.
Section 6: the `test:walks` half is done; the scope-list entries and the acceptance shard are not.
Counts: unchanged for workspace (10 StRS, 21 paths, 21/19 missing, 63 unmarked); scenarios 270 -> 273.
Questions for the user: open: none
Risk R1: the specification misses `test/build/test_visual_scope.py`, which asserts `src/extension.ts` and `src/host-vscode/` are out of scope.
Risk R2: a "reload" in one Node process keeps module state, so WORK-006 S1 could pass falsely.
Risk R3: the page server and panel live inside `openWalk`; sharing them touches the bench of the trust and delivery walks.
Risk R4: extending the fake `vscode` can change what `test/host/` sees.
Risk R5: the packaged settings carry `markdownDescription`, never `description`.

## Section 6: done and left

Done (by CR-697 and CR-700):
- `package.json` `test:walks` (`node scripts/node-test.mjs walks "out/test/walks/*.test.js"`); walks not in `test:breakout`.
- `justfile` `ci-visual` part 3 runs it with `STUDIO_REQUIRE_CHROMIUM=1`, with its comment; `ci.yml` needs nothing.
- `test/build/test_workflows.py`: `PART_3_CALLS`, the exact `test:walks` script, the breakout file list.
- `test/build/visualScope.test.ts` bundles every `test/walks/*.test.ts`; `test/walks/` is in `scripts/visual-scope-paths.txt`.
- Docs for `test:walks` (section 7's "where this change makes it" bullet): DELIV-035 S5 row, `docs/how-we-test.md`, `CONTRIBUTING.md`, `ci.guidelines.md`, glossary "Walk bench", `project.guidelines.md` "Benches".

Left:
- Scope list: add `src/extension.ts`, `src/host-vscode/`, `test/host/`; correct its header comment.
- `test/build/visualScope.test.ts`: the "leaves out" test names `src/extension.ts`; the `EXCLUDED_BUILDS` comment says the list leaves both out.
- `test/build/test_visual_scope.py` lines 186-187 and 347 (R1; in `just check`'s build tests).
- `ci.yml` `acceptance`: matrix `[rendering-core, trust-security]` gains `lifecycle-sync` last but one by group order, i.e. `[rendering-core, lifecycle-sync, trust-security]`. Timeouts are still 5/3: set 30/20 for the first heavy run, then from its measures.
- Section 7 rest: window in memory and WORK-007 S1 in guidelines, how-we-test (line 273 gains `lifecycle-sync`) and glossary; SwRS notes; log.

## Counts, against "State at c1884361"

`count.py <ref>` (beside this file) reads the committed files of a ref.

| | c1884361 | 788afd91 |
| --- | --- | --- |
| workspace StRS / paths | 10 / 21 | 10 / 21 |
| workspace paths without Tested by / Accepted by | 21 / 19 | 21 / 19 |
| workspace SwRS / scenarios / unmarked | 62 / 270 / 63 | 62 / 273 / 63 |
| all scopes, paths without Tested by / Accepted by | 177 / 150 | 158 / 143 |

The 63 unmarked are the same list; the 3 new scenarios (WORK-015 S18 to S20) are marked. C1's target on this base: all scopes 137 and 124. No marker names a missing scenario.

CI on the base head (runs 52094090274, 52094088039): `visual-3` 280 s and 272 s (mark 540), `visual` 376 s, `static` 242 s, `static-windows` 298 s, `integration` 553/577/227 s (limit 30 min), `acceptance` 105 s and 87 s.

## Files and entry points

- `test/walks/bench.ts` (504 lines): `openWalk` builds server, panel, `acquireVsCodeApi` and a `PreviewManager` inline. Follow CR-700's `delivery.test.ts`: one `@tests_req` above each test, steps as comments, `t.diagnostic` for counts and time, `walk.close()`.
- `test/host/fakeVscode.ts` (859 lines, limit 1500): `createFakeVscode` has one workspace folder; `registerCustomEditorProvider` and `registerWebviewPanelSerializer` discard the provider; `asWebviewUri` is identity; `findFiles` returns nothing. The window needs all four changed, plus tabs, groups, locks and associations.
- `test/host/hostHarness.ts`: the `Module._load` hook that injects the fake, the pattern for the window.
- `src/extension.ts`, `src/host-vscode/activation.ts` (`StudioActivation.start(context)`), `groupLock.ts`, `editorJumps.ts`, `studioAsText.ts`, `sourceStudioPair.ts` (C4's break files).
- `test/integration/acceptanceRunner.ts` picks `acceptance/<group>.acceptance.ts` by name; `acceptance/support.ts` for the waits.
- Completed tests: `realInput/previewWindow.ts:453`, `reload-suite.ts:119`, `openAtLineStudio.test.ts`, `openAtLine.test.ts` (~line 103), `reverse-migration-suite.ts:81` (`checkReverseMigration`), `run-tests.ts:157` (no debugging port today), `reloadPair.ts:133`.
- WORK-007 S1: `test/security/installAndPackage.test.ts`. The VSIX is in the module variable `writtenVsix` and removed by `after()`, so the new test goes in that file. The 21-setting list moves from `package-contract.test.ts` into `packageChecks.ts` (importing a test file would register its tests twice). Head `package.json`: groups 1-5 with 12, 1, 5, 1, 2 settings, all with a default.

## Risks

- R1. Adding the three entries reddens `test_visual_scope.py` and `visualScope.test.ts` until edited. Edit both; keep `src/host-vscode/x.ts` out of the "not in scope" cases.
- R2. Module-level state (activation registry in `testHooks`, render worker, caches) survives `deactivate` in one process. A real reload starts a new host: the window should drop the `out/src/` modules from `require.cache` before reactivating, and C4 should break the restore once.
- R3. Extract the server/panel part of `openWalk` into a shared function; the trust and delivery walks must stay green unchanged.
- R4. Make new fake behaviour additive or opt-in (`FakeVscodeOptions`); `test/host/` must pass with no edit.
- R5. "a description that is not empty" (C14) means `markdownDescription`; `package-contract.test.ts` forbids `description`.
- R6. C5: each window behaviour needs a real-window test showing it. Candidates: `previewWindow.ts` (lock), `openAtLine*.test.ts` and `openAtLineProbe` (associations, jump kinds), `sidePreviewJump`, `workspaceDisposal`, `serializer`/`reload-suite`, `sourceStudioPair`. A behaviour with none is a stop (spec).
- R7. Runtime growth in the reload campaign (3 min deadline, `test/shared/hangWatchdog.ts`), in `visual-3` (260 s of margin under 540) and in the acceptance shard.
- R8. `SwRS-...-DELIV-035` S5 points at the scope list file, not its entries: no text change needed for the new entries.

## Evidence plan

Kind: tests, CI wiring and requirement markers; the product does not change. Two things can be seen: the requirement pages (C2) and the settings editor (C8). No UI before/after.

| Check | Before (base) | After (head) | How |
| --- | --- | --- | --- |
| C1, C10, C13 | table above, saved `count.py` output | same script on the head; `git diff --stat <base> -- src/`; no `acceptance_exemption` | text |
| C2 | the ten pages show no "Tested by" | every path shows both | `just requirements-chunks`, then the ten pages built locally; one screenshot of one use case page before and after, the ten checked by a text read |
| C3, C15 | walk names on the base | 20 walks, none skipped | `npm run test:walks` log locally (Windows) and `visual-3` log; `test_workflows.py` |
| C4 | - | one failing assertion per walk, a break in each of the five files | temporary breaks, not committed; table in the PR |
| C5, C6 | - | behaviour table; search for posted messages, render hooks, `*ForTests`, activation and manager calls in walks and acceptances | text, `Grep` |
| C7 | no `lifecycle-sync` shard | green shard and three integration parts, 19 acceptances named, times, limits | `gh workflow run ci.yml --ref <branch> -f heavy=true` |
| C8 | - | settings editor with the Studio groups, no user name or home folder | capture from the Linux CI artifact of that run (the acceptance writes it) |
| C9 | captures `r04`, `r16`-`r18` | still produced; earlier assertions unchanged in the diff | artifacts and diff |
| C11, C12 | job times above | `just check`, green PR CI, times of `visual-3`, `static`, `static-windows`, per walk | logs |
| C14 | - | VSIX path, groups, count; prepared broken copies fail | `just security` output |

Cannot be shown before a push: the search view, settings editor and reloads under Xvfb, and the CI times. Screenshots go in the PR as `.agents/guidelines/pull-request.guidelines.md` "Screenshots in the PR" says.

`just dev` ran in the worktree (exit 0, tree clean). No test or gate was run.
