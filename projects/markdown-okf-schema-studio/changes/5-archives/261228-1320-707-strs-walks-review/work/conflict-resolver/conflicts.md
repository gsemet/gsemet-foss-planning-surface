# CR-707 rebase onto CR-706 (adc47a6e)

result: done, 4 commits, messages unchanged, no merge commit, tree clean, head ffbc3e8d026ef79ede1b1a7afc5aa35818beb777, not pushed
fast gate: `just check` NOT RUN (the order said not to run it or tests)
checks run at the head: `npx tsc --noEmit` exit 0; `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md` passed; no conflict markers; no duplicate log or CHANGELOG entries
not verified: no test ran on the merged walk helpers (test/walks/bench.ts, vscodeWindow.ts) nor test/site/howWeTest.test.ts
now stale: the verdict, CI and PR body taken at 3c92ed2
open: none

## Replay
The first pass left `requirements/tiers/log.md` (`merge=union`) without the blank line before CR-707's two headings. I returned the branch to 3c92ed25 (`git reset --keep`, clean tree), replayed the same rebase with the same resolutions, and ran `requirements_log.py` at the two stops that add those entries.

## f7c4db19 -> d75e9299
- CHANGELOG.md: kept both; CR-707's two fixes above CR-705's and CR-704's.

## 182c7be4 -> e69f6334
- ci.yml matrix: union, review-annotations after table-editing (order of test/shared/e2eGroups.ts).
- ci.yml limits: at this commit review-annotations alone gets the ceilings (30 / 20); diagrams keeps 12 / 7, others 5 / 3.
- ci.yml steps: kept the diagrams package cache and `just dev-ci plantuml` steps.
- docs/how-we-test.md: both paragraphs (PlantUML JAR walk, REVIEW-008 S1 unit walk; other shards, review-annotations); one "Groups with acceptance files" line with all groups.
- requirements/guidelines/project.guidelines.md: union of the group list.
- test/walks/bench.ts header: both (undo and save in the text editor; changeFile, changeSettings, withheld).
- test/walks/bench.ts Walk: all members of both; `typeInEditor(text, line?)` takes CR-707's optional line; `saveInEditor` added.
- test/walks/bench.ts undo: one history kept, the base's (CR-705: per-document undo steps, joined writes are one step). CR-707's `past` history dropped; its `undoInEditor` intent (undo announced as an undo, minimal edit) is what the base's does.
- test/walks/vscodeWindow.ts: merged by git, type-checks.
- requirements/tiers/log.md: one blank line added.

## a4506808 -> 2c03f6cd
- ci.yml limits: review-annotations ceilings removed as this commit intends; diagrams 12 / 7, others 5 / 3.
- ci.yml comment: both sides' measured durations; "with the review-annotations shard" for run 52194850498 is my reading of the two commits' comments, not checked on the run.

## 3c92ed25 -> ffbc3e8d
- CHANGELOG.md: kept both; CR-707's test-only line stays under its two fixes.
- requirements/tiers/log.md: one blank line added.
