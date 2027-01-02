# CR-724 rebase onto CR-726's head 7589786f (`git rebase --onto 7589786f a847d01a`, started by the stack driver)
result: rebased, 3 commits, head 003f17cc05b5ffe42f7aa57532b774a687d7815f (was 74ed192a); not pushed; tree clean; no merge commit
gate: `just check` not run (excluded by the task: low memory); the checks asked for passed, listed below
open: none (the CR's open questions are untouched)

## CHANGELOG.md, "Unreleased" (commit 3, was 74ed192a)
- Base side: the two CR-726 entries. CR side: the two CR-724 entries. The CR-737 entry below was outside the hunk.
- Choice: kept all, text unchanged; CR-724 first (newest on top), then CR-726, then CR-737. No BOM, LF.

## Commits
- Messages unchanged. `git range-diff`: commits 1 and 2 identical (now 5feeac6a, 36e37a98); commit 3 differs only in hunk context (CHANGELOG.md, log.md hunk header).

## Checks at 003f17cc
- requirements/tiers/log.md (auto-merged): CR-726 under `## 2026-12-29`, CR-724 at the top of `## 2026-12-28`, blank lines around its headings; nothing to fix.
- `just check-limits`: passed (2219 files, 0 on the size baseline).
- `just requirements-lint`: exit 0, including `scripts/requirements_log.py --check`; 108 use cases, 184 paths tested and accepted, 0 waived, 3377 scenarios tested; warnings only. Output not kept (requirements-lint.log beside this file is from an earlier rebase).
- Not run: compile and tests.

# Earlier: rebase onto CR-737's head a847d01a (from 9fa7b3e0, head 74ed192a)

## CHANGELOG.md, "Unreleased" (commit 3, was 9fa7b3e0)
- Base side: the CR-737 entry. CR side: the two CR-724 entries. The CR-735 entry below was outside the hunk.
- Choice: kept all, text unchanged; CR-724 first, then CR-737, then CR-735. No BOM, LF.

## Commits
- Messages unchanged. `git range-diff`: commits 1 and 2 identical (now 1e269262, 8da7b240); commit 3 differs only in hunk context (CHANGELOG.md, CONTRIBUTING.md); per-file line counts of CHANGELOG.md, CONTRIBUTING.md, README.md and log.md equal the old commit's.

## Checks at 74ed192a
- requirements/tiers/log.md (auto-merged): CR-737 and CR-735 under `## 2026-12-29`, CR-724 at the top of `## 2026-12-28`, blank lines around every heading; nothing to fix.
- `npm run check:limits`: passed (2215 files, 0 on the size baseline).
- `just requirements-lint`: exit 0 (log: requirements-lint.log beside this file); 108 use cases, 184 paths tested and accepted, 0 waived, 3376 scenarios tested; 2 title-length warnings (EDIT-139, EDIT-140).
- Not run: compile and tests.

# Earlier: rebase onto CR-735's head 2308f566 (from 159a4a7c, head 9fa7b3e0)

## CHANGELOG.md, "Unreleased" (commit 3, was 159a4a7c)
- Base side: the CR-735 entry. CR side: the two CR-724 entries.
- Choice: kept all three, text unchanged; the CR-724 entries go first (newest on top), then CR-735. No BOM.

## Commits
- Messages unchanged. `git range-diff`: commits 1 and 2 identical (now c29eff3e, 0bb0ee1a); commit 3 differs only in the context of CHANGELOG.md, CONTRIBUTING.md, README.md or log.md hunks; its added and removed lines read the same in the output shown.

## Checks at 9fa7b3e0
- requirements/tiers/log.md (auto-merged): CR-735's entry is under `## 2026-12-29`, CR-724's at the top of `## 2026-12-28`, blank lines around the headings; nothing to fix.
- `npm run check:limits`: passed (2213 files, 0 on the size baseline).
- `just requirements-lint`: exit 0, including `scripts/requirements_log.py --check`; 108 use cases, 184 paths tested and accepted, 0 waived, 3374 scenarios tested; warnings only.
- Not run: compile and tests.

## Earlier rebase (onto CR-715's a006c707, from c83b8613, head 159a4a7c)
- CHANGELOG.md: kept every entry of both sides. log.md: union left a heading with no blank line before it; the CR-724 entry was moved, text unchanged, to the top of `## 2026-12-28`.
- Checks then: log check, check:limits, requirements-lint, compile passed; node-test on 5 files 75 pass; pytest on 2 files 117 passed.
