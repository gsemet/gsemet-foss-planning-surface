# CR-753 rebase onto origin/main (f14a3f469)

result: rebased, 2 of 2 commits, head 07cc6c228 (3e3bf59a6 below it); not pushed
tree: NOT clean: requirements/tiers/log.md modified, uncommitted (requirements_log: 1 blank line added)
gate: none run, no result at this head (the prompt forbids `just check` and tests)
open: none

## This rebase

- CHANGELOG.md (first commit): both sides kept, CR-753's line above main's two CR-755 lines.
- No other conflict; the second commit replayed with none.
- After the rebase: `uv run --no-sync --group requirements python scripts/requirements_log.py
  requirements/tiers/log.md`: "fixed 0 repeated dates, 0 moved, 1 blank lines". The blank line goes
  before the "No field on a drawing that is out of date" entry. Not staged, not committed.
- No install run, although main changed lock files.

## Earlier rebase off CR-751 onto main (dc84f3805), as recorded then

Conflicts, all in the first commit:

- CHANGELOG.md: CR-753's line above main's three. CR-751's line dropped: its commits left the branch.
- package.json, test/build/test_workflows.py: main's list, with the two diagramText files after diagramTypes.
- test/integration/realInput/run.ts, test/shared/realInputNames.ts: `comment-plantuml` (main), then
  `diagram-text-edit` (CR-753). Default scenarios: 112 (main 111, plus one).
- SwRS-MDOKFSTUDIO-REVIEW-091: main's PlantUML rows, plus CR-753's row on the open field and its test file.
- src/page/modules/diagramElements.ts: main's move of the drawing types and `areaOfAll` to
  diagramLayout.ts; CR-753's `rowsOf` kept.
- src/page/modules/diagramHit.ts: main's `elementsOf(source, kind)` and `diagramSourceText`; CR-753's
  `source` on a spot, `diagramUnder` and `diagramPlace`.

Adaptations to that main, in the first commit:

- diagramLayout.ts: `rows` on `DrawnElement`, which main moved to this file.
- diagramTextEdit.ts: a press starts an edit only where `hits.source()` gives a source (a Mermaid
  diagram written in the document). A PlantUML drawing is not laid out for it.
- Tests: no field on a PlantUML box or labelled arrow; the planner refuses each PlantUML element.
- Wording: SwRS-MDOKFSTUDIO-EDIT-142 S4 "PlantUML included"; docs/user/review-comments.md "a Mermaid diagram".
- requirements/tiers/log.md: a blank line the merge lost.
