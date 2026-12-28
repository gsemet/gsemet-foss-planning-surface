## Summary

The requirements site showed no whole-path test for the two use cases of the Studio's own Markdown additions: bold alert markers with coloured spans, and radio choices. Neither had anything under "Tested by", and the first had nothing under "Accepted by" and no written steps. Each path now has a walk (a test that goes through the whole path and checks what the reader sees) in both columns. The requirement scenarios of this area that no test marked now have one, and markers that named the wrong scenario are moved.

No file under `src/` changes.

## Deliverables

| Path | Tested by (the Studio's host over files in memory, in Chromium) | Accepted by (real VS Code) |
| --- | --- | --- |
| Bold alert markers and coloured spans | `test/walks/markdown-extensions.test.ts` | `gfm.acceptance.ts` |
| Choose a radio option | `test/walks/markdown-extensions.test.ts` | `radioChoice.test.ts` (unchanged) |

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
- The walk bench gives a reading of the changes the host made to the document.
- Scenarios without a test are marked, completed or written, and markers that named the wrong scenario are moved or removed.
- A test shows that a bold marker works in any letter case.
- The verification notes of two requirements name the right tests.

## Impacts

No visual change: tests, requirement files and one test-bench reading only.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1. Tests and requirement files.

## Human decisions

- The steps of the first path, an approved requirement, are written with the text above (2026-12-26).

## Test plan

- [ ] New or changed tests: each walk fails with its path broken in `src/` (breaks not committed).

  | Break | Walk | Assertion that failed |
  | --- | --- | --- |
  | `Important` no longer a bold marker (`mystGithubAlerts.ts`) | Alerts and spans | the third panel never appears |
  | A `background` declaration kept (`html-sanitizer.ts`) | Alerts and spans | the second span keeps more than its safe colour |
  | Only the text colour applied (`page/modules/spanColors.ts`) | Alerts and spans | the first span has not the colour and background written |
  | The first option posted on a click (`page/features/checkboxes.ts`) | Radio choice | the document never holds the new choice |
  | No own undo step asked (`session/features/sourceEdits.ts`) | Radio choice | the change was not asked as its own undo step |

- [ ] No walk posts a page message, uses a test hook, or calls a controller or a session.
- [ ] Real VS Code
- [ ] Walks in CI
- [ ] Requirements: markers added and moved, `just requirements-update`, dated log entry. Every scenario of the area has a test marker.
- [ ] Changelog: No user-facing change
- [ ] Local gates
- [ ] Review
- [ ] CI green
