## Summary

The published requirements site showed no test under "Tested by" for 13 of the 16 paths of the ten MyST use cases, and none under "Accepted by" for 15 of them. Each path now has a test that walks all of its steps, once on the in-memory bench and once in real VS Code. Writing these tests found four rendering bugs, fixed here.

## Deliverables

```mermaid
flowchart LR
  F[one fixture per path] --> B[bench walk: real host logic, built page in Chromium]
  F --> V[acceptance: real VS Code window]
  B --> T["Tested by"]
  V --> A["Accepted by"]
```

| Paths of the MyST use cases | Before | After |
| --- | --- | --- |
| with "Tested by" | 3 | 16 |
| with "Accepted by" | 1 | 16 |

The steps of the path "Read a captioned listing" are written: it had none.

## Changes

- `test/walks/myst.test.ts`: 16 bench walks; `test/walks/bench.ts` forwards a saved `conf.py` and counts document changes.
- `test/integration/acceptance/myst.acceptance.ts`: 14 acceptances; the two other paths are accepted by the completed `mystDiagnostics.test.ts` and by `mystBlocksWindow.ts`. The `acceptance` job runs the `myst` group.
- Tests and markers for the MyST scenarios that had none, and markers that named the wrong scenario moved.
- Product fixes, each with a test:
  - a grid card shows its header above its title, as a card on its own does;
  - a GitHub alert between context tags no longer hides itself or the text after it;
  - a `{csv-table}` with no `:header:` and no `:header-rows:` has no header row;
  - context tags with no blank line are drawn as a panel in a list item and in an included document, and a `+++` line in a panel of an included document no longer stops the preview.
- Two requirement rows that contradicted the product are corrected, the behaviour unchanged: emphasized lines are given by the displayed numbers, and an unregistered directive name shows the "not available outside a full build" block.

<details>
<summary>Tests added to the MyST scenarios, and markers corrected</summary>

"mystScenarios" and the other names are test files.

"marked": a marker on an existing test; "completed": that test also gained assertions; "written": new test.

| Scenario (SwRS MYST) | How | Test file |
| --- | --- | --- |
| 001 S2 | written | mystScenarios |
| 001 S4 | written | mystScenarios |
| 002 S3 | written | mystScenarios |
| 003 S2 | reworded to the product, completed | mystScenarios |
| 003 S7 | marked, written | mystFeatures, mystScenarios |
| 004 S1 | written | mystScenarios |
| 005 S5 | marked, completed | mystFeatures, mystScenarios |
| 005 S7 | written | mystScenarios |
| 006 S4 | marked | renderReq.myst.requirements |
| 009 S2 | written | mystScenarios |
| 009 S4 | marked | mystPaletteRendering |
| 009 S5 | completed | html-policy |
| 009 S6 | written | figureSizesInChromium |
| 010 S3 | completed | mystPaletteRendering |
| 010 S4 | marked | mystPaletteRendering |
| 011 S4 | marked | labelRename.test |
| 011 S9 | completed | labelRename.test, renderReq.labelRename |
| 011 S10 | completed | labelRename.test, renderReq.labelRename |
| 012 S5 | completed | session/renderReq.labelRename |
| 012 S6 | completed | pageToHost |
| 015 S1 | written | mystScenarios, scenarioDefinitions2 |
| 015 S6 | written | mystScenarios |
| 015 S7 | written | mystScenarios |
| 016 S6 | completed | confParser |
| 017 S2 | marked | mystSyntaxDetect |
| 017 S4 | marked | renderPipeline; warningBanner |
| 018 S1 | marked | mystDiagnostics.test |
| 018 S2 | written | session/mystDiagnostics.requirements |
| 018 S4 | marked | mystDiagnostics.test, session |
| 019 S3 | marked | previewStylesGutter |
| 019 S5 | marked | pageToHost, trustReq |
| 024 S4 | marked, written | cardsTabs, mystScenarios |

No scenario was removed.

| File | Change |
| --- | --- |
| confParser.test | 016 S3 -> S6 |
| renderReq.myst.requirements | 014 S1, S2 -> S3 |
| renderReq.labelRename (page) | 011 S1, S3 -> S10 |
| labelRename.test | 011 S1 -> S2; 011 S3 moved to the outside-edit-mode test |
| mystFeatures | 005 S1, S6 -> S5; removed 005 S3, 007 S1 (3), 003 S5, 004 S2, 009 S3; dropdown 003 S5 -> S7 |
| warningBanner.test | 017 S3, S5 -> S4; removed 019 S7 (2) |
| previewStylesGutter | 019 S1, S7 -> S3 |
| pageToHost | 019 S7, S8 -> S5; removed 012 S1, S3 |
| trustReq | added 019 S5 |
| mystBlocksWindow.ts | 024 S2 -> S1 |
| pageSettings.test | 002 S2 -> S1 |
| cardsTabs, alertTitle | removed wrong 003 S5 |
| cardsTabs | removed 024 S2 (4); 024 S2 -> S4 |
| alertBlockEditOpen | 005 S2 -> S1 |
| mystPaletteRendering | 006 S1 moved to the definition-list test; removed 010 S2 from the paragraph-label test |
| gridToctree.test | removed 014 S4 from the hidden-toctree test |
| scenarioDefinitions1 | removed two StRS MYST-002 S2 |
| scenarioDefinitions2 | v20/v21 -> MYST-006 S1, S2; v25/v26 -> 014 S1, S3, S4, S6; list-table 015 S1 |

</details>

<details>
<summary>Each bench walk fails when its path is broken (temporary breaks, not committed)</summary>

With all 16 breaks but confLocator: 0 pass, 16 fail. With confLocator alone: only walk 5 fails.

| Walk | Break | Failing assertion |
| --- | --- | --- |
| 001 S1 | highlight.ts: emphasis class renamed | "the second line is not emphasized" |
| 002 S1 | mystNormalize.ts: message drops the name | match `unknown-directive.md:3: Directive {autoclass}` |
| 002 S2 | mystUnclosedFences.ts: "Unterminated fence" | match `Unclosed fence` |
| 003 S1 | mathRenderer.ts: displayMode false | "the $$ block and the {math} directive are not both typeset" |
| 004 S1 | diagnostics.ts: drop `\|\| sink.has(document.id)`; alone, confLocator.ts: invalidate() keeps its caches | timeout "waiting for the warning to go from the preview and the problems" |
| 004 S2 | warningBanner.ts: " of conf.py" | banner text equality |
| 005 S1 | mystInlineTransforms.ts: empty anchor ids | timeout "waiting for the labelled paragraph to come into view" |
| 005 S2 | labelRename.ts: focus instead of select | "the field does not open with the name selected" |
| 006 S1 | mystGridToctree.ts: no first heading | link text 'headed' instead of the heading |
| 007 S1 | directives/admonition.ts: tip accent blue | "the tip has the colour of the note" |
| 007 S2 | mystContextTags.ts: title "context" | 'context' instead of '<context>' |
| 008 S1 | mystGridToctree.ts: repeat(1) | "the second card is on the row of the first" |
| 008 S2 | tabs.ts: never hides the other panel | both panels shown |
| 009 S1 | figureSizes.ts: no image width | "the image is half as wide as the column: 160, expected 402" |
| 009 S2 | html-sanitizer.ts: drops rowspan | timeout on `td[rowspan="2"]` |
| 010 S1 | contentBlockStyles.ts: no kbd border | "the key has no border" |

The bench walks post no page message, set no hook and call no controller or session. The acceptances act on the page and the editor as a writer does (clicks, keys, undo); their only test accessor reads which document is previewed.

</details>

<details>
<summary>Walk times (ms), local Windows run before the last review fixes</summary>

| Walk | Bench | Acceptance |
| --- | --- | --- |
| listing | 3761 (with browser start) | 6915 |
| unknown directive | 1234 | 1838 |
| unfinished fence | 1209 | 1750 |
| formulas | 1277 | 2136 |
| conf warning | 598 | mystDiagnostics |
| banner | 1196 | 2137 |
| label reference | 1255 | 2254 |
| rename | 1425 | 2669 |
| toctree | 1265 | 3391 |
| nested admonitions | 1254 | 1956 |
| context tag | 1272 | 1836 |
| grid | 1357 | 2457 |
| tabs | 1336 | mystBlocksWindow |
| figure | 1135 | 1930 |
| tables | 1276 | 1936 |
| definitions and roles | 1297 | 2091 |

</details>

## Impacts

The fixes change how some existing documents are drawn. The cards of a grid that have a header now show it first, a `{csv-table}` with no header option loses its header row, and text around alerts and context tags that was hidden now shows.

| Grid card, base (1b84627) | After (c85abb2) |
| --- | --- |
| ![title above header](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/61a55b4372417b985eaf9578ae16ca7ac7f271ca/grid-card-base.png) | ![header above title](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/61a55b4372417b985eaf9578ae16ca7ac7f271ca/grid-card-head.png) |

| Alert between context tags under a heading, base (1b84627) | After (c85abb2) |
| --- | --- |
| ![the alert and the text after it are missing](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/61a55b4372417b985eaf9578ae16ca7ac7f271ca/alert-in-context-base.png) | ![panel, note and following text](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/61a55b4372417b985eaf9578ae16ca7ac7f271ca/alert-in-context-head.png) |

## Blast radius

The rendering fixes touch the MyST tables, alerts, context tags and grid cards; a plain `git revert` restores the previous rendering.

Grade: 2

## Autonomous decisions

- Rendering bugs found while writing the tests are fixed here, with a test each, instead of being left for later.
- A GitHub alert now ends at a closing context tag written right under it, which differs from CommonMark; the alert requirement states it in a new sentence and scenario.
- The acceptance job keeps the time limits already measured on the base branch.

## Known gaps

- A `{code-cell}` block shows a stray `+++` line above its code, as on the base branch.
- The requirement scenario added for that alert rule is proposed, not yet reviewed.
- Some text that the base branch showed inside a block it drew wrongly can now be hidden: unquoted lines right under a footnote definition that nothing references; what follows a directive whose first body line is an unclosed `---`; lines right under a lone upper-case tag such as `<Foo>`; comments, targets and block break metadata after a closing context tag.
- As on the base branch: upper-case or dotted tags with no blank line around their content are dropped whole; an alert inside `<div>` or `<details>` with no blank line shows as literal `:::{note}`; context tags inside a directive container make no panel; a block of more than 512 context-tag lines that is not one exact pair is left as before; cards and grids in an included document show as unresolved directives.
- Context tags around a card that holds an alert show the card as an unresolved directive, with the alert's source and a stray `:::` block; the base branch showed neither the card nor the alert there.
- Context tags directly after paragraph text: the closing tag now shows as literal text.
- With `:lineno-start:`, `:emphasize-lines:` counts the displayed numbers, where Sphinx counts from the start of the block. Unchanged here.

## Test plan

- [x] New or changed tests (the tests of each fix fail on the previous code), at c85abb2
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`, at c85abb2
- [x] Changelog: user-facing lines under `## Unreleased` in `CHANGELOG.md`, at c85abb2
- [x] Local gates at c85abb2 (since then only requirement text and one unit test changed): `just check` passed; `npm run test:walks` 46 passed, 0 failed
- [x] Review: approved at c85abb2; the last requirement and test changes approved, committed as 31a7bca
- [x] CI green at 31a7bca, and the [run of the real VS Code jobs on the branch at c85abb2](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52189800891) green at its second attempt (one stress shard timed out once; what was added since is requirement text and one unit test). `acceptance (myst)` took 44 s; its job limits stay at 5 and 3 minutes. `visual-3`: 303 s on the base, 315 s at c85abb2, 288 s at 31a7bca
- [x] A search of the bench walks (`grep -nE "postMessage|Hook|controller|session\.|executeCommand|vscode\.|send\(" test/walks/myst.test.ts`) for posted messages, hooks and controller or session calls finds nothing, at c85abb2

## Internal references

CR-710 (walks-myst), batch-16.
