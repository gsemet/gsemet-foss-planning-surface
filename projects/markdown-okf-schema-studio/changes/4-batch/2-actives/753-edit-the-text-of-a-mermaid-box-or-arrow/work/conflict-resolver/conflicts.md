# CR-753 rebase off CR-751 onto origin/main (dc84f3805)

result: rebased, 2 of 2 commits, head 852e973ec (681289f32 below it); tree clean; not pushed
gate: `just check` NOT RUN (the prompt forbids it); no result for it at this head
FAIL: `just requirements-ids-check`, one line: EDIT-142 "is also added by" origin's copy of this same
branch (old head, 4365cb058). No other ref collides, main included. To run again after the push.
pass: `just compile`, `just requirements-update` (0 changes), `just requirements-lint`, requirements_log
(unchanged), check:limits, check:boundaries, check:exports, check:markers
pass: 9 core/protocol files (225 tests), 9 session files (70), test_workflows.py -k "visual or breakout" (18)
pass in Chromium: diagramTextEdit (9), diagramText (1), diagramPick (19), diagramElements (4),
diagramTypes (5), flowchartElements (2), plantUmlPick (8), plantUmlTies (9), plantUmlDrawnByHost (3)
not run: the real VS Code scenario `diagram-text-edit`
CR-751 files needed: none
open: none

## Conflicts, all in the first commit; the second replayed with none

- CHANGELOG.md: CR-753's line above main's three. CR-751's line is dropped: its commits left the branch.
- package.json, test/build/test_workflows.py: main's list, with the two diagramText files after diagramTypes.
- test/integration/realInput/run.ts, test/shared/realInputNames.ts: `comment-plantuml` (main), then
  `diagram-text-edit` (CR-753). The count of default scenarios is 112 (main 111, plus one).
- SwRS-MDOKFSTUDIO-REVIEW-091: main's PlantUML rows, plus CR-753's row on the open field and its test file.
- src/page/modules/diagramElements.ts: main's move of the drawing types and `areaOfAll` to
  diagramLayout.ts; CR-753's `rowsOf` kept.
- src/page/modules/diagramHit.ts: main's `elementsOf(source, kind)` and `diagramSourceText`; CR-753's
  `source` on a spot, `diagramUnder` and `diagramPlace`.

## Adaptations to the new main, in the first commit (681289f32)

- src/page/modules/diagramLayout.ts: `rows` on `DrawnElement`, which main moved to this file.
- src/page/modules/diagramTextEdit.ts: a press starts an edit only where `hits.source()` gives a source,
  so only on a Mermaid diagram written in the document. A PlantUML drawing is not laid out for it.
- Tests: a double-click on a PlantUML box and labelled arrow opens no field and still picks the element
  (diagramTextEditInChromium); the planner refuses each element of a PlantUML diagram (core diagramTextEdit).
- Wording: SwRS-MDOKFSTUDIO-EDIT-142 S4 says "PlantUML included"; docs/user/review-comments.md says
  "a Mermaid diagram".
- requirements/tiers/log.md: the blank line the merge lost between two entries.
