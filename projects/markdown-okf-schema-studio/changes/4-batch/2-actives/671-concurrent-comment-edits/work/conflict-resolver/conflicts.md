# CR-671 restack on 7441aa37
result: rebased with no conflict (done before this role); amended to a81680c210d9d3a0f6c8b78d6ed835f66553d860, not pushed
gate: `just check` not run (the last run took about 40 min here, over a worker shell's 10 min foreground limit)
ran at a81680c2: requirements_log.py --check passed; `just check-no-merge-commits` passed; `just requirements-lint` exit 0
open: none

## requirements/tiers/log.md (union merge, no conflict marker)
The union merge dropped the blank line before "### A comment typed while the document changes is kept".
Choice: added that one line and amended CR-671's commit, as the launching order asked
(the card says never commit; the order's amend was followed).

## Checks on the amend
- Added and removed lines, and numstat, of 7441aa37..a81680c2 hash the same as those of 7d73b50f..9f63a429.
- `git range-diff`: only the context around the log.md entry differs (CR-675's entry now precedes it).
- No duplicate "###" heading and no duplicate "Reason: CR-" line in log.md; no conflict marker in tracked files.
