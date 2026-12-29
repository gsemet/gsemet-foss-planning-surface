## Summary

In a large workspace, coming back to the preview searched the whole workspace once for each wiki link in view. In a large document, the find bar read the whole page at each character typed. Both now keep what they already found. The links found and the matches shown stay the same.

## Deliverables

Medians on one machine, before (`68d0e10`) and after (an earlier version of this branch, before its last fixes and the rebase on newer changes of `main`). A second run at c104449, against `c83b861`, on a slower run of the machine: each next character about 220 ms -> 65 ms, search after an edit about 223 ms -> 97 ms, first character about 203 ms -> 190 ms.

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
  kept -- no --> search[Search the workspace]
  kept -- yes, paths still exist --> answer[Tooltip and warning icon]
  search --> answer
  click[Click on a wiki link] --> fresh[Search again, open the file]
  events[Markdown file created or deleted, rename, workspace folders changed] -. drop all .-> kept
```

## Changes

- Wiki links: the result of a finished search is kept for the tooltip and warning icon check, up to a bounded number of names. A click always searches again, and a check that started before it does not replace its result. A result is kept only for a `.md` name, for a document inside a trusted workspace, when every searched folder is watched.
- Find bar: the page is read at the first search, then only the blocks a change touched are read again. Closing the bar drops everything. Next and Previous step through the matches of the last search, as before. When a comment highlight drawn with the bar open split the text, each match is placed again on its words.
- Requirements updated for both behaviours. The row "a request after the search ended: a new search runs" is now true of a click only; its test keeps its assertions.

## Impacts

No visual change: only the time taken changes. The tooltip and warning icon of a wiki link can be one return to the preview late, for example when a new file is reported just after the return. A click still searches.

## Blast radius

Grade: 2. Wiki link resolution and the find bar are used by every preview; a revert restores the previous behaviour.

## Test plan

- [x] New or changed tests: kept wiki searches and the find bar's block reads fail without the change. The test of Replace after added lines also passes without it: it guards against old source lines.
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` **failed** on this machine at c104449, before the rebase, and was not run again. Every other step passed; one release test of the review skill and 17 unit tests of diagram element picking failed, in files this change does not touch. They also failed when run alone there; their cause was not found. The pull request CI is green at 5eb9a89.
- [x] Review: approved at c104449; the rebase onto CR-730 approved at 5eb9a89
- [x] CI green: pull request checks at 5eb9a89. The real VS Code jobs ran at c104449, before the rebase

## Autonomous decisions

- A file or folder renamed in VS Code also drops the kept searches: a renamed folder moves files that no file watcher reports.
- The wiki link half ships only if the search of 20 links takes 100 ms or more in about 10,000 files. It took 170.5 ms.

## Human decisions

- The tooltip and warning icon of a wiki link may be one return late.

## Known gaps

- A folder moved outside VS Code, without its files being reported, leaves a kept result old until the next Markdown file is created or deleted. A click searches again.
- Folders under `files.watcherExclude` or reached through a symbolic link were not checked: they may report no new file.
- **UNVERIFIED:** `just check` has not passed as one run on this machine; the pull request checks pass in CI at 5eb9a89.
- The gain on another machine or workspace is not shown: the tests count searches and blocks read, not time.

## Internal references

CR-725.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
