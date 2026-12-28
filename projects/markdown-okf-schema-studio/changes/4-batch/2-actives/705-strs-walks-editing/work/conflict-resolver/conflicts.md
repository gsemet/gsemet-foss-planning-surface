# CR-705 rebase onto CR-704 (dc467904)

- Result: `git rebase --onto dc467904 b1ebb33d` finished: 4 commits (`f0ff1e99`, `4fe7ede6`, `ba84b35a`, `ade5c2fd`), head `ade5c2fd`, messages unchanged, no merge commit, clean tree. Not pushed.
- Gate (the one the order names): `npm run compile && node --test out/test/site/howWeTest.test.js`: pass (13 of 13).
- Not run: `just check`, walks, other tests (the order excludes them), so UNVERIFIED on this head.
- open: none

## Commit 2 (`8deddbad`, now `4fe7ede6`): docs/how-we-test.md

- Conflict: CR-704 put "Groups with acceptance files:" back on one line. Kept this CR's list, on one line, with the eight groups (`block-editing` and `palette-slash` added).
- `git range-diff`: the other three commits are identical; this one differs only in the line it replaces.

# Earlier record: rebase onto CR-704 (b1ebb33d, head then `f4e8ea80`)

`tsc --noEmit`, `requirements_log.py --check` and `just requirements-lint` passed there; no tests run.

- Commit 1, CHANGELOG.md "Unreleased": this CR's one-Undo line first, then CR-704's two lines, then CR-703's.
- Commit 2, `test/walks/bench.ts`: CR-705's structure kept (one page per preview, `reopen`, edit keys, Undo history, file dialog, round trip), CR-704's additions moved into it. One settings method (`changeSettings`; the two calls in `editing.test.ts` use it) and one settings subscription.
- Commit 2, `ci.yml` job `acceptance`: eight shards in `e2eGroups.ts` order. `test_workflows.py`: per-shard evaluation (`_run_if`), CR-704's `_shard_minutes` dropped.
- Commit 2, `how-we-test.md`: both acceptance paragraphs, one groups line. `project.guidelines.md` "Benches": both sides' lists joined. `log.md`: missing blank line added.
- Commit 4: limits, comments and `test_workflows.py` as CR-704's; only the matrix line differs from the base.

# Earlier record: rebase on origin/main (`1b846272`, head then `e35a284d`)

`just check` passed there on the second run (first run: one `commentRestyle` failure, then 3 of 3 alone). Conflicts were CHANGELOG.md, `ci.yml`, `bench.ts`, `project.guidelines.md` and `how-we-test.md`, all resolved keeping both sides.
