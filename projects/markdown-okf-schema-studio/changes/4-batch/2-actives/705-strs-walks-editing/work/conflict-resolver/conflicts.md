# CR-705 rebase onto CR-704 (b1ebb33d)

- Result: `git rebase --onto b1ebb33d 1b846272`: 4 commits (`a7ef607e`, `8deddbad`, `644c3c98`, `f4e8ea80`), head `f4e8ea80`, messages unchanged, no merge commit, clean tree. Not pushed.
- Gate: not run, the order forbids `just check` and tests. Walks, unit tests and `test_workflows.py` are UNVERIFIED on this head.
- Run instead: `tsc --noEmit -p .` exit 0; `requirements_log.py --check` passed (each log state); `just requirements-lint` exit 0; no conflict marker, no duplicate entry.
- open: none

## Commit 1 (`dea2ff0c`): CHANGELOG.md, "Unreleased"

This CR's one-Undo line first, then CR-704's two lines, then CR-703's.

## Commit 2 (`e35a284d`): test/walks/bench.ts

- CR-705's structure kept (one page per preview, `reopen`, edit keys, Undo history, file dialog, round trip); CR-704's additions moved into it (`violations`, `workers`, policy listener, `replaceInEditor`, `changeFile`, `withheld`, `realPrograms`).
- One settings method: CR-704's `changeSettings`. CR-705's `changeSetting` is removed and its two calls in `test/walks/editing.test.ts` now use `changeSettings` (edit outside the markers).
- One subscription to the settings changes (`configured`); the duplicate (`settingsHeard`) and the second `settings` declarations are removed.

## Commit 2: the other files

- `ci.yml`, job `acceptance`: the eight shards in `e2eGroups.ts` order; `diagrams` 12/7, `block-editing` and `palette-slash` 30/20, the others 5/3; comments of both sides.
- `test_workflows.py`: CR-705's per-shard evaluation (`_run_if`); CR-704's `_shard_minutes` dropped, it cannot read the combined expression.
- `docs/how-we-test.md`: both acceptance paragraphs; one "Groups with acceptance files" line naming the eight.
- `project.guidelines.md`, "Benches": CR-705's wider list of what the bench stands for, with CR-704's save-key sentences; one list of simulated inputs holding both; the shard sentence names the eight.
- `requirements/tiers/log.md` (no marker): the union merge dropped the blank line before this CR's entry; added.

## Commit 4 (`8b1b9ce0`): ci.yml and test_workflows.py

The commit gives the two new shards the usual limits and takes back this CR's test change. So: the limits, comments and `test_workflows.py` are exactly CR-704's (`diagrams` 12/7, every other shard 5/3); only the matrix line differs from the base.

Commit 3 (`adffcdf7`): no conflict.

# Earlier record: rebase on origin/main (`1b846272`, head then `e35a284d`)

`just check` passed there on the second run (first run: one `commentRestyle` failure, then 3 of 3 alone). Conflicts were CHANGELOG.md, `ci.yml`, `bench.ts`, `project.guidelines.md` and `how-we-test.md`, all resolved keeping both sides.
