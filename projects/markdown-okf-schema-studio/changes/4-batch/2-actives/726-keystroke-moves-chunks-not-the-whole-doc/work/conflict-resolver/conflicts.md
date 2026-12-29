# CR-726 rebase of 2 commits onto a847d01a (CR-737), from 9f2810ef
result: rebased, not pushed; HEAD 7589786f (d990b4bc, 7589786f), no merge commit, tree clean
fast gate: `just check` NOT run (launch note: low memory)
ran instead, all pass: `just requirements-lint` (exit 0); `npm run compile`; `npm run check:limits`, `check:markers`,
`check:boundaries`, `check:exports`, `check:browser`; `node scripts/node-test.mjs unit <23 files>` 359/359
requirements-lint: no use case path or scenario refused (184 paths, 3377 scenarios); 2 title-length warnings, EDIT-139 and EDIT-140
open: none

## Commit 1, CHANGELOG.md, "Unreleased"
- Both sides add an entry at the top. Kept all: CR-726 first, then CR-737, CR-735, CR-731.

## Commit 1, test/node-services/renderWorker.test.ts, end of file
- Both sides append a test. Kept both: the base's WORK-004#S5 idle thread test, then CR-726 C5 (WORK-015#S21).

## Commit 2, CHANGELOG.md, "Unreleased"
- The commit rewords CR-726's perf line and adds its fix line. Took those two in place of commit 1's line;
  CR-737, CR-735, CR-731 kept below.

## requirements/tiers/log.md (auto-merged, no textual conflict)
- The blank line before CR-726's heading was lost; the lint refused it (line 42). Added it inside commit 1
  (second `rebase -i` on a847d01a, commit 1 marked edit, staged, `rebase --continue`).

Logs: requirements-lint.log, narrow-tests.log (this folder).
