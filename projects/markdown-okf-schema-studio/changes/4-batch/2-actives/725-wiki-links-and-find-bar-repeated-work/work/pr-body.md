## Summary

In a large workspace, coming back to the preview searched the whole workspace once for each wiki link in view. In a large document, the find bar read the whole page at each character typed. Both now keep what they already found. The links found and the matches shown stay the same.

## Deliverables

Medians on one machine, before (`68d0e10`) and after, measured before the branch was rebased on newer changes of `main`.

| Step | Before | After |
| --- | --- | --- |
| Return to the preview until the last answer: 20 wiki links, 10,001 files, real VS Code window, 7 runs | 170.5 ms | 37.6 ms |
| Find bar, first character: 2 MB document, headless Chromium, 9 runs | 123.9 ms | 104.6 ms |
| Find bar, each next character | 167.9 ms | 31.9 ms |
| Find bar, Enter | 7 ms | 8.6 ms (unchanged, within the spread) |
| Find bar, search after a one-paragraph edit | 161.5 ms | 47.8 ms |

```mermaid
flowchart LR
  focus[Focus: check the wiki links] --> kept{Result kept?}
  click[Click on a wiki link] --> search[Search the workspace]
  kept -- no --> search
  kept -- yes, paths still exist --> answer[Tooltip and warning icon]
  search --> answer
  events[Markdown file created or deleted, rename, workspace folders changed] -. drop all .-> kept
```

## Changes

- Wiki links: the result of a finished search is kept for the tooltip and warning icon check, up to a bounded number of names. A click always searches again, and a check that started before it does not replace its result. A result is kept only for a `.md` name, in a trusted workspace, when every searched folder is watched.
- Find bar: the page is read at the first search, then only the blocks a change touched are read again. Closing the bar drops everything. Next and Previous step through the matches of the last search, as before. When a comment highlight drawn with the bar open split the text, each match is placed again on its words.
- Requirements updated for both behaviours.

## Impacts

No visual change: only the time taken changes. The tooltip and warning icon of a wiki link can be one return to the preview late, for example when a new file is reported just after the return. A click still searches.

## Blast radius

Grade: 2. Wiki link resolution and the find bar are used by every preview; a revert restores the previous behaviour.

## Test plan

- [x] New or changed tests: kept wiki searches and the find bar's block reads fail without the change. The test of Replace after added lines also passes without it: it guards against old source lines.
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` at c104449 **failed** on this machine. Every other step passed. One release test of the review skill failed, and unit tests failed in diagram element picking and edit equality, in files this change does not touch. The diagram tests also fail when run alone here; their cause was not found.
- [x] Review: approved at 6c183e2 (carried over a clean rebase to c104449)
- [ ] CI green

## Autonomous decisions

- A file or folder renamed in VS Code also drops the kept searches: a renamed folder moves files that no file watcher reports.

## Human decisions

- The tooltip and warning icon of a wiki link may be one return late.
- The wiki link half ships only if the search of 20 links takes 100 ms or more in about 10,000 files. It took 170.5 ms.

## Known gaps

- A folder moved outside VS Code, without its files being reported, leaves a kept result old until the next Markdown file is created or deleted. A click searches again.
- Folders under `files.watcherExclude` or reached through a symbolic link were not checked: they may report no new file.
- **UNVERIFIED:** the local unit failures are assumed to come from this machine, since `main` CI was green at b554c89; the CI of this pull request decides.
- The find bar in a real VS Code window is tested only by the heavy CI jobs, which a pull request does not run.
- The gain on another machine or workspace is not shown: the tests count searches and blocks read, not time.

## Internal references

CR-725.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
