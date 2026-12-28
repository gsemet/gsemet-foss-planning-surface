# CR-725 rebase on origin/main (c055fb2f)

- Result: rebase done, head ab7bbc4393006ee7ff67496ad4d16e6629d8f00c (commits 8f42c2f5, ab7bbc43), worktree clean, nothing pushed.
- Fast gate: `just check` -> FAILED (unit), exit 1; every other step passed. 9252 tests, 2 failures:
  - `test/session/eventFanOut.test.ts` "the link target search skips dependency and VCS folders...": `TypeError: Cannot read properties of undefined (reading 'watchesStemRoot')` (links.ts:238). Fails again alone. Not from the rebase (both files unchanged by it): needs a Coder fix.
  - `test/page/commentInContainerInChromium.test.ts` "the first word of a nested body...": "a GitHub alert: both grips show". Passes on a re-run of its file alone (22/22): seen once, under the gate's load.
- Gate log: work/gates/conflict-resolver-just-check-ab7bbc43.txt
- open: none

## CHANGELOG.md, "## Unreleased" (commit 2 of 2)

Both sides added one line at the top. Both kept: the CR-725 `perf:` line first, then main's CR-720 `feat:` line. No BOM, as before.

## Checked, no conflict

- `requirements/tiers/log.md`: `scripts/requirements_log.py` says unchanged; one `## 2026-12-28` heading; no line of main removed; the CR-725 entry is under that date.
- `git range-diff` across the rebase: commit 1 identical; commit 2 differs in context only, plus the CHANGELOG order.
- CR-720 (hidden comments) against the CR-725 find cache: main's change shows no file under `src/page/`, and the cache watches the page's content changes. Read only, no test of the two together.
