# CR-749 rebase onto cr-747 (f2b88ee27)

- rebase: done, one commit replayed (0ff0fdfc4 -> a896079f5), worktree clean, no merge commit
- gate: `just requirements-lint` -> exit 0 (2 title-length warnings, EDIT-139 and EDIT-140)
- fast gate `just check`: NOT run (launch order: machine memory very low, lint and narrow checks only)
- narrow: tsc on the two tests and their imports exit 0; vegaChart.test.js + writingSkill.test.js: 43 pass, 0 fail
- open: none

## CHANGELOG.md, "Unreleased" (conflict)

HEAD added the CR-743 refused-drop entry, this CR added the Vega text colour entry at the same place.
Kept both, unchanged, CR-749 (newest) above CR-743.

## requirements/tiers/log.md (merged by `merge=union`, fixed by hand)

All entries of both sides are there, under one `## 2026-12-29` heading. The union merge lost the blank
line between the "Faster first preview" entry and the CR-749 `###` heading: added it back.
`scripts/requirements_log.py` afterwards: unchanged.

The lint ran on the resolved content just before `git rebase --continue`, which committed it as is.
No code or test file of this CR was changed by the base since 802e38f3.
