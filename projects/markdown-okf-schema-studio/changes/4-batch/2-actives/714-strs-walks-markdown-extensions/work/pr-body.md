## Summary

The requirements site showed no whole-path test for the two use cases of the Studio's own Markdown additions: bold alert markers with coloured spans, and radio choices. Neither had anything under "Tested by", and the first had nothing under "Accepted by" and no written steps. Each path now has a walk (a test that goes through the whole path and checks what the reader sees) in both columns. The requirement scenarios of this area that no test marked now have one, and markers that named the wrong scenario are moved.

No file under `src/` changes.

## Deliverables

| Path | Tested by (the Studio's host over files in memory, in Chromium) | Accepted by (real VS Code) |
| --- | --- | --- |
| Bold alert markers and coloured spans | `test/walks/markdown-extensions.test.ts` | `gfm.acceptance.ts` |
| Choose a radio option | `test/walks/markdown-extensions.test.ts` | `radioChoice.test.ts` (two requirement markers added, assertions unchanged) |

Both columns of the first path read the result through the same assertions (`test/shared/markdownExtensionsReading.ts`): text, computed colours, position and the second span's remaining style.

## Approved requirements changed

`StRS-MDOKFSTUDIO-MDEXT-001`, "Main paths". Please review this text.

Before: the section was empty.

After:

```markdown
#### Path S1: Legacy bold alert markers and coloured spans

1. A document holds a block quote that starts with a bold Note, Important or Warning marker alone on its line, and a coloured span
   - SwRS-MDOKFSTUDIO-MDEXT-001: the page shows the block quote as an admonition of the marker's type, with the quoted lines as its body
   - Option SwRS-MDOKFSTUDIO-MDEXT-001 (refusal): a marker followed by more text on its line stays in a plain block quote
2. The block quote is shown as an admonition
   - SwRS-MDOKFSTUDIO-MDEXT-004: the page gives the span its safe colours and nothing else of its style
   - Option SwRS-MDOKFSTUDIO-MDEXT-004 (refusal): a span with no safe colour keeps its text, uncoloured
3. The coloured text is shown in its safe colours only
```

The owner agreed to this text, word for word, on 2026-12-26.

## Changes

- Two walks, one acceptance step in real VS Code for the alerts and spans, and two fixtures.
- The test setup the walks run on (the Studio's host over files in memory) now lets a test read the changes the host made to the document.
- Scenarios without a test are marked, completed or written, and markers that named the wrong scenario are moved or removed.
- A test shows that a bold marker works in any letter case.
- The verification notes of five requirements name the right tests.

## Impacts

No visual change: only tests, requirement files and one addition to the test setup.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1. Tests and requirement files.

## Human decisions

- The steps of the first path, an approved requirement, are written with the text above (2026-12-26).

## Test plan

- [x] New or changed tests: each walk failed with its path broken in `src/`, on the content committed as 3902dd0 (carried from 6e39056: same files) (breaks not committed).

  | Break | Walk | Assertion that failed |
  | --- | --- | --- |
  | `Important` no longer a bold marker (`mystGithubAlerts.ts`) | Alerts and spans | the third panel never appears |
  | A `background` declaration kept (`html-sanitizer.ts`) | Alerts and spans | the second span keeps more than its safe colour |
  | Only the text colour applied (`page/modules/spanColors.ts`) | Alerts and spans | the first span has not the colour and background written |
  | The first option posted on a click (`page/features/checkboxes.ts`) | Radio choice | the document never holds the new choice |
  | No own undo step asked (`session/features/sourceEdits.ts`) | Radio choice | the change was not asked as its own undo step |

- [x] No walk posts a page message, uses a test hook, or calls a controller or a session: at 3902dd0 (carried from 6e39056: same files), `grep -nE "postMessage|__[A-Za-z]|testHook|test-hook|dispatch(Event)?\(|\.handle\(|controller|session|executeCommand|sendRequest|fake"` over the new walk, reading and acceptance files finds only Node's `__dirname`.
- [x] Real VS Code, at 6e1d577, before the last rebases ([run with the real VS Code jobs](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52287026757), green): `acceptance (gfm)` and the three `integration` jobs passed, the radio choice step included. The screenshot of the three panels and the two coloured spans was checked on the run at fbb2a7e ([run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52267279861)).
- [x] Walks in CI, at 7f437c1 ([PR run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52303470047)): the walk job's 159 tests pass; the new walks take 0.9 s and 0.4 s. `visual-3`, the CI job that runs the walks, took 379 s here and 400 s on `main` (db8e520), under the 540 s threshold.
- [x] Requirements site built at fbb2a7e: both use case pages list a file under "Tested by" and under "Accepted by".
- [x] Requirements, at fbb2a7e: markers added and moved, `just requirements-update`, dated log entry. Every scenario of the area has a test marker.
- [x] Changelog: No user-facing change
- [x] Local gates: at fbb2a7e, before the later rebases, every `just check` step passed except `unit`, where one browser test timed out under load; `just unit` then passed (9001 pass, 0 fail). `just ci-viewer-graph` passed again at 6e1d577. `just integration` on Windows, on 3902dd0 content, was stopped by its launch time limit after the checkbox and radio choice tests had passed.
- [x] Review: approved; carried to 7f437c1 across rebases (same own changes, plus one blank line in the requirements log, also reviewed).
- [x] CI green at 7f437c1 (the pull request jobs)

## Known gaps

- The real VS Code jobs last ran at 6e1d577. The head sits on a newer `main`, with product changes in `src/` that these jobs have not run with this change; they run again on the push to `main`.
- In real VS Code, the check that the page requests nothing from another site is proved with a request made from the VS Code window, not from inside the preview.

## Internal references

<details>
<summary>Scenarios that had no test, and the markers corrected</summary>

| Scenario (MDEXT-) | Test | Verdict |
| --- | --- | --- |
| 002 S2 | `checkboxMarkers.test.ts`, `checkboxRendering.test.ts` (CRLF documents) | completed (CRLF task list rows), marked |
| 002 S3 | `checkboxMarkers.test.ts`, `checkboxRendering.test.ts` (literal markers) | completed (directive argument), marked |
| 002 S4 | `checkboxRendering.test.ts` | written (rendered link and checkbox) |
| 002 S5 | `checkboxRendering.test.ts` (sanitizer) | marked |
| 004 S3 | `html-policy.test.ts` | marked |

Also written: the letter case of the bold marker (001 S1, `alertTitle.test.ts`). No scenario was removed.

Markers corrected, by test file (old to new):

- `checkboxMarkers.test.ts`: 002 S1 to S3; S1 goes to the first test of `checkboxRendering.test.ts`.
- `documents.test.ts`: 003 S1 removed (S1 goes to `checkboxToggle.test.ts`), 006 S3 to S1.
- `mystFeatures.test.ts` and `mystPaletteRendering.test.ts`: 004 S4/S5 to S1, S2 and S3 as each test checks them.
- `html-policy.test.ts`: 004 S2 and S3 added; 005 S1 removed from the test of a mapped block that keeps its `tabindex`.
- `core/security/spanColors.test.ts`: 004 S4 to S1 and S2. `page/modules/spanColors.test.ts`: 004 S2 to S4.
- `radioGroups.test.ts`: 005 S1 and S3 to S2 where the test checks which items form a group.
- `radioSelect.test.ts`: the test that moves the `x` now marks 006 S1 only, and the test with two selected options 006 S2 only.
- `radioGroups.test.ts` also: 005 S2 marked on the marker detection test, moved here from `radioSelect.test.ts`.
- `runtimeRadioGroups.test.ts`: 005 S1 removed, 006 S1 and S2 moved to the tests that check them.
- `session/radioChoice.test.ts`: 006 S3 to S1, and S1/S3 to S2.
- `integration/radioChoice.test.ts`: 006 S1 and S2 added.

</details>
