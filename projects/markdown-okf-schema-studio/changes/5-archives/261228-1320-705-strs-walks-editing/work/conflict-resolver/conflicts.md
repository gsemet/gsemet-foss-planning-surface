# CR-705 rebase onto CR-704 (6d50673c, holds main ef8600c1)

- Result: `git rebase --onto 6d50673c dc467904` finished: 4 commits (`3a838623`, `ef84ccdc`, `9079e3be`, `aae4aef3`), head `aae4aef3`, messages unchanged, no merge commit, clean tree. Not pushed.
- Gate (the one the order names): `npm run compile && node --test out/test/site/howWeTest.test.js`: pass (13 of 13).
- Requirements log: `requirements_log.py --check requirements/tiers/log.md`: passed.
- Not run: `just check`, `just requirements-lint`, walks, other tests, so UNVERIFIED on this head.
- open: none

## Commit 2 (`4fe7ede6`, now `ef84ccdc`): docs/how-we-test.md

- Conflict: main added the embed walks paragraph just before "The walks of the use case paths"; this CR added "or two for a long one (...)" to that sentence. Kept both: main's embed paragraph, then this CR's sentence.
- The "Groups with acceptance files:" line is one line with the eight groups of `ci.yml`'s matrix (no conflict on it this time).
- `git range-diff`: the other three commits are identical.

# Earlier records

- Onto CR-704 `dc467904` (head `ade5c2fd`): one conflict, the groups line of `how-we-test.md`, kept on one line with eight groups; gate passed 13 of 13.
- Onto CR-704 `b1ebb33d` (head `f4e8ea80`): `tsc --noEmit`, the log check and `just requirements-lint` passed; no tests run. CHANGELOG.md, `bench.ts`, `ci.yml` (eight shards), `test_workflows.py`, `how-we-test.md`, `project.guidelines.md` and `log.md` resolved keeping both sides.
- On origin/main `1b846272` (head `e35a284d`): `just check` passed on the second run (first: one `commentRestyle` failure, then 3 of 3 alone).
