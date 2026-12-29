# CR-749 rebase onto CR-744 (b5d1943db)

- rebase: done, one commit replayed (ed5058ef1 -> 2b3a95599), worktree clean, no merge commit, not pushed
- fast gate `just check`: NOT run (launch order: low memory, narrow checks only)
- `just requirements-lint` (includes the log check): exit 0 (title-length warnings on EDIT-139 and EDIT-140, okfreq warnings)
- `node scripts/check-file-sizes.mjs`: passed (2235 files); `just compile`: exit 0
- narrow: vegaChart.test.js + writingSkill.test.js with `--import scripts/register-myst-patches.mjs`: 43 pass, 0 fail
- not run: test/visual/capture_chart_theme.py (needs Chromium)
- open: none

## CHANGELOG.md, "Unreleased" (conflict)

HEAD added the CR-744 and CR-732 entries, this CR added the Vega text colour entry at the same place.
Kept all three, unchanged, CR-749 (newest) above CR-744.

## Auto-merged files

requirements/tiers/log.md: the CR-749 entry is under the one `## 2026-12-29` heading, blank lines intact,
no hand fix this time. Outside CHANGELOG.md, the added and removed lines equal those of ed5058ef1.

## Earlier rebase, onto CR-747 (f2b88ee27): 0ff0fdfc4 -> a896079f5

CHANGELOG.md: kept both sides' entries (CR-743 and CR-749). requirements/tiers/log.md: the union merge
had lost a blank line, added back by hand.
