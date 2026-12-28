# CR-712 evidence: walks, breaks, counts

All runs on Windows 11, in the worktree (base 31a7bcad). Figures are from round 1, on the
uncommitted tree, unless a line says round 2 or round 3 (head 6d15ea31 plus the round's uncommitted
changes).

## C1: paths

Count of declared StRS paths that no test file names (script over `requirements/tiers/strs/` and the
`@tests_req` / `@accepts_req` markers).

| | base | head |
| --- | --- | --- |
| All scopes, paths without "Tested by" (of 183) | 123 | 112 (11 fewer) |
| All scopes, paths without "Accepted by" | 108 | 98 (10 fewer) |
| Frontmatter paths (11) with a `@tests_req` in `test/walks/` | 0 | 11 |
| Frontmatter paths (11) with an `@accepts_req` | 1 | 11 |

C2 (the built site) is left to CI: `just site` was not run here.

## C3 and C14: times

`STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks`: 58 tests, 58 pass, 0 skipped, 40.5 s.

| Walk | Time (s) |
| --- | --- |
| FM-001 S1 | 2.2 |
| FM-001 S2 | 3.5 |
| FM-002 S1 | 2.2 |
| FM-002 S2 | 1.1 |
| FM-003 S1 | 1.2 |
| FM-004 S1 | 1.5 |
| FM-004 S2 | 1.1 |
| FM-005 S1 | 1.4 |
| FM-006 S1 | 1.3 |
| FM-006 S2 | 1.3 |
| FM-007 S1 | 1.3 |
| Restricted Mode (generic table) | 1.2 |

Round 2: `test/walks/frontmatter.test.ts` alone, 13 tests (one added: the YAML box of a field without
a schema, FM-025 S6, 1.6 s), 13 pass, 0 skipped, 47.9 s.

`npm run test:acceptance -- --group frontmatter-schema`: passed (trusted) in 30 s; steps
`fm-001-s1-properties` 7.4 s, `fm-001-s2-changed-value` 4.1 s, `fm-002-s1-nearest-schema` 3.3 s,
`fm-002-s2-no-type` 2.0 s.

Round 3: `STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks`: 61 tests, 61 pass, 0 skipped, 88.5 s.
`test/walks/frontmatter.test.ts` has two more tests, both checks of FM-016 and not walks of a path:
the focused link across a table update and a body edit (S7), and a link out of view focused with the
keyboard (S7, S8).

`visual-3` before: 282 s on main (limit 540 s). After: to read from the pull request CI.

## C6: render identity, both FM-001 S2 walks

    FM-001 S2 on the bench: render 1 before the edit and 1 when the new value appeared, then 2
    FM-001 S2 in VS Code: render 2 before the edit and 2 when the new value appeared, then 3

## C4 and C6: temporary breaks (none committed)

Each break was applied to one file, built, run against its walk alone, then the file was restored
byte for byte. After the last one `git diff --stat -- src` held only the product fix.

| Walk | File | Break | Failed assertion |
| --- | --- | --- | --- |
| FM-001 S1 | `src/page/features/pageInput.ts` | the collapsed attribute is always `"false"` | `waiting for locator('table.okf-properties') to be hidden` |
| FM-001 S2 (C6) | `src/session/features/frontmatter.ts` | the 300 ms analysis delay is 600 s | `the table changed before the document was rendered again` (`'2' !== '1'`) |
| FM-002 S1 | `src/core/frontmatter/schemaRegistry.ts` | a cached schema is never reloaded | waiting for the description cell to read `What the task ships.` |
| FM-002 S2 | `src/core/frontmatter/propertiesTable.ts` | column `Names` renamed `Name` | column titles `['Name', 'Values']` instead of `['Names', 'Values']` |
| FM-003 S1 | `src/page/features/pageInput.ts` | the badge ignores error rows | waiting for the value of the first problem row to have the focus, in view |
| FM-004 S1 | `src/session/features/links.ts` | the marker line is dropped | opened `line: undefined` instead of `line: 1` |
| FM-004 S2 | `src/session/features/frontmatter.ts` | `analyzeWithLinks` does not inspect the links | waiting for the row to say the file is missing |
| FM-005 S1 | `src/page/features/frontmatterValueEditor.ts` | Enter does not save | waiting for the render of the save |
| FM-006 S1 | `src/page/features/frontmatterEditor.ts` | Enter does not save the key | waiting for the table to show the new name |
| FM-006 S2 | `src/page/features/frontmatterEditor.ts` | the added field is not remembered | waiting for the editor of `depends_on` to be visible |
| FM-007 S1 | `src/core/edits/frontmatterEdit.ts` | the edit eats one more byte | document differs: `\n` where `\r\n` was |
| Restricted Mode | `src/session/features/frontmatter.ts` | schemas resolved when restricted | column titles `['Name', 'Value', 'Description']` instead of `['Names', 'Values']` |

A first FM-004 S2 break on `analyzeLink` (the resolution of one clicked link) left the walk green, as
that path is not the one that fills the table.

Round 3, the regression tests of the three product and test fixes (each break restored):

| Test | File | Break | Failed assertion |
| --- | --- | --- | --- |
| focused link across a table update | `src/page/features/linkTooltip.ts` | `keepFocus` restores nothing | `after a frontmatter edit, the link has the focus` |
| link out of view | `src/page/features/linkTooltip.ts` | a focus scroll closes the tooltip, as before | `the tooltip is still there` (`0 !== 1`) |
| FM-010 S4 (`page/runtimeScroll.test.ts`) | `src/page/features/pageInput.ts` | the badge selector also matches `.okf-info-row` | the page scrolled (`0 !== 900`) |
| `okf-schema-table`, `okf-schema-dark` | `test/visual/scenarioAssertions.ts` | the grey test cannot pass (test-side break) | both scenarios fail on the header background |

## C5: no walk posts a message, sets a hook, or calls a controller or a session

Rerun in round 2. First the two new files:

    grep -nE "postMessage|handlePageMessage|ForTests|controller|manager\.|previewSession|PreviewManager|__walkPost|dispatchEvent|executeCommand" \
      test/walks/frontmatter.test.ts test/integration/acceptance/frontmatter-schema.acceptance.ts

No match (exit 1). The `page.evaluate` calls of the two files only read the page (render identity,
focus, scroll position, a mark, a `MutationObserver`). The acceptance file edits the document and the
schema through the `vscode` API, as the text editor does. The bench (`test/walks/bench.ts`) connects
the page to the host; the walks do not use that connection themselves.

Then the bodies of the seven other tests that carry `@accepts_req` for the frontmatter paths (the six
completed ones and `scenarioAddFieldPositionAndEscape`), with the same pattern plus
`scrollTo|applyEdit|\.update\(` and the names of the shared wait and open helpers
(`work/scratch/c5_search.py`). No body posts a page message, sets a hook, or calls a controller, a
session or a preview manager. What it does find:

| Found | Where | What it is |
| --- | --- | --- |
| `vscode.workspace.applyEdit` | `stepImplementationLink`, `stepSchemaOrderAndBadge` | an edit of the document, as the text editor makes it |
| `configuration.update` | `stepSchemaOrderAndBadge` | a setting turned on, then put back |
| `getActivePreviewForTests` | `stepSchemaOrderAndBadge`, and inside `waitForRender`, `waitForCurrentPreview`, `previewFrame`, `currentContext` | a test export that is only read, to know when the host's render is on screen; it starts and changes nothing |
| `executeCommand` | inside `openSidePreview` (and `acceptance/support.ts`, which closes the side bars) | the command a user runs from the palette, and workbench layout |
| `window.scrollTo(0, 1500)` | `scenarioReadableLinkDiagnostics` | a scripted scroll before the badge click; it was there before this change, and the path's own steps (the row says "File not found", the badge counts one error) are asserted before it |

No step needed a change.

## C10 and C11: the completed tests in a real window

Integration part 2 (local): exit 0, `preview-editing`, `real-input/frontmatter-rename`,
`frontmatter-title`, `readable-link-diagnostics`, `field-blur-minimal-diff` passed. Captures
`frontmatter-editing/r02` to `r05` and `r14`, and the `frontmatter-schema/r01` to `r16` of
`previewEditing.test.ts`, were produced. The heavy CI run of C10 is still to do.

| Completed test | Path | What was added (all earlier assertions stay) |
| --- | --- | --- |
| `previewEditing.test.ts`, `stepImplementationLink` (part of the former `stepLinksOpen`) | FM-004 S1 | link states `valid, pending, valid`; reached with Tab; tooltip names the file; opens at line 2 |
| `previewEditingSchemaSteps.ts`, `stepSchemaOrderAndBadge` | FM-003 S1 | column titles; an undeclared key, warned and listed last; the error row and its reason; badge errors then warnings; the badge leads to the value of the first problem row, focused and in view |
| `realInput/frontmatterFields.ts`, `scenarioReadableLinkDiagnostics` | FM-004 S2 | the badge counts 1 error, 0 warnings, `✖ 1` |
| `realInput/textEditing.ts`, `scenarioFrontmatterStructuralMinimalPatch` | FM-006 S1 | a key with a comment above and at the end of its line; both kept; the table shows the new name |
| `realInput/textEditing.ts`, `scenarioEnterCommitsTextField` | FM-005 S1 | a scrolled page; the cell shows the new title; the table moves 3 px at most |
| `realInput/qa210Replays.ts`, `scenarioFieldBlurMinimalDiff` | FM-007 S1 | the whole document compared byte for byte, then the same on a CRLF document |

Shared fixtures moved to `test/shared/frontmatterDocuments.ts`, used by the walks and these tests.

Round 2: `scenarioSchemalessNumberCommits` now presses Enter in the YAML box before the save (the
input of FM-024 S4). `STUDIO_REAL_INPUT_SCENARIO=qa210-replays`, `--trusted-only`, in a real window:
exit 0, `passed: real-input/qa210-replays`.

Round 3, `stepImplementationLink` now waits for the resolved link of the current table before Tab. In
a real window:

- `preview-editing` of part 2, with the `real-input` step skipped by a temporary edit (restored):
  passed in 85 s, `FM-004 S1 in VS Code: link states valid, pending, valid; opened
  ...implementation.py at line 2`.
- The whole part 2 did not pass locally: two runs stopped inside `real-input`, before
  `preview-editing` (run 1, `paragraph-blur-commit`: timed out waiting for the page to set its edit
  mode; run 2, `enter-continues-list`: the window was closed). The CI heavy run has to show the part.
- `scenarioReadableLinkDiagnostics` alone (temporary entry in `realInput/run.ts`, restored):
  `passed: real-input/r3-links`.

## Visual scenarios

Of the 9 visual scenarios changed in round 1, 8 pass locally.
`theme-zoom/v06-forced-cream-paragraph-editor-cream-900` fails locally
(`paragraph editor caret is not at the clicked word (selectionStart=63, clicked_word=None)`). Round 2
ran it on the base (`git archive HEAD` of 31a7bcad in an ignored folder, removed after): it fails there
with the same message and the same figures, so the failure is not from this change.

Round 2 added assertions and one scenario: v22 (properties hidden), v08 and v09
(`schema-validation-error-dark` and `-light`) and the new
`frontmatter-schema/v36-schema-compile-error-cream-900` pass locally.

Round 3: the header cells must now be grey, not only translucent. `okf-schema-table` and
`okf-schema-dark` pass locally. `--scenario edit-paragraph-forced-cream` fails only on the caret
message above, which fails on the base too.
