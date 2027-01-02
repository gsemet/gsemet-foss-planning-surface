# CR-749 rebase onto CR-746 (c1fcadab8)

- rebase: done, two commits replayed (850046a84 -> 3dd5cd106, 38601f693 -> 647c55afc), worktree clean, no merge commit, not pushed
- fast gate `just check`: NOT run (launch order: low memory, narrow checks only)
- `just requirements-lint`: exit 0 (756 requirements, 0 errors, 44 warnings)
- log check `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`: passed
- `node scripts/check-file-sizes.mjs`: passed (2237 files); `just compile`: exit 0
- narrow: `node --import ./scripts/register-myst-patches.mjs --test out/test/page/modules/vegaChart.test.js out/test/core/render/writingSkill.test.js`: 43 pass, 0 fail
- not run: test/visual/capture_chart_theme.py (needs Chromium)
- open: none

## CHANGELOG.md, "Unreleased" (conflict)

HEAD added the two CR-746 entries, this CR added the Vega text colour entry at the same place.
Kept all three, text unchanged, CR-749 (newest) above CR-746.

## Auto-merged files

requirements/tiers/log.md: the union merge had lost the blank line before the CR-749 heading; added back by hand,
in the first commit. The entry is under the one `## 2026-12-29` heading.
docs/user/charts.md: the four added lines of this CR, sound, no change.
Second commit: no conflict, same patch as before (range-diff `=`).

## Earlier rebases

Onto CR-744 (b5d1943db), ed5058ef1 -> 2b3a95599: CHANGELOG.md, kept all entries, CR-749 above CR-744.
Onto CR-747 (f2b88ee27), 0ff0fdfc4 -> a896079f5: CHANGELOG.md, kept CR-743 and CR-749; a blank line
lost by the union merge in requirements/tiers/log.md was added back by hand.
