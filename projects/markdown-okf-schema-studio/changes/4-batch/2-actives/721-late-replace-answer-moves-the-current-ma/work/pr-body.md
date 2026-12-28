## Summary

In the find bar, you replace a match, see the new content and press Enter to go on. If the answer to the replacement arrived after that, the current match jumped back to the one before. The match you move to now stays current.

## Deliverables

Four matches, the first or second one replaced, the new content shown, then Enter, then the late answer:

| Replaced match | After the content | After Enter | After the answer, before | After the answer, now |
| --- | --- | --- | --- | --- |
| First | 1 of 3 | 2 of 3 | 1 of 3 | **2 of 3** |
| Second | 2 of 3 | 3 of 3 | 2 of 3 | **3 of 3** |

The same holds for Shift+Enter, F3 and the arrows. The late answer now writes its note and moves neither the current match nor the page.

## Changes

- `src/page/modules/findBar.ts`: a move made among the matches of the new content drops the pending selection of the replacement.
- In that case the accepted answer also asks which matches cannot be replaced, when that check fell due while the replacement was in flight. Without this, the number of matches that cannot be replaced would stay missing until the next search.

## Impacts

No visual change: only which match stays current after a late answer differs; the find bar and the highlights look the same.

## Blast radius

Grade: 1

The change is local to the find bar's handling of one replacement; a plain `git revert` restores the previous behaviour.

## Test plan

- [x] New tests: 5 of the 8 fail on the previous code; the other 3 pin behaviour that does not change
- [x] Requirements: two SwRS updated, markers in the new tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 3c6f3e2
- [x] Review: approved, committed as 3c6f3e2
- [x] CI green: the pull request checks passed at 3c6f3e2; the real VS Code jobs do not run on pull requests

🤖 Generated with [Claude Code](https://claude.com/claude-code)
