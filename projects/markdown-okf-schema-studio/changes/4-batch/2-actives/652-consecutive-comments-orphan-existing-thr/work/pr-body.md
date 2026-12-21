## Summary

Commenting a passage and then a passage in the next block used to break the first comment: its thread moved to "Orphaned comments" with "the thread block is not valid", and Reply, Resolve and Delete answered "Fix the thread block in the Markdown source first.". Both comments now stay under their passages and keep working. A document already damaged this way reads correctly again when it is opened, with no message lost and nothing written to the file just because it was read.

## Deliverables

- A comment marker is never written on a line of a thread block, its closing `-->` included: the start marker then goes on a line of its own before the block, as it already does at the start of a document and after a code block.
- Before a new placement is accepted, every other thread is compared before and after (block text, messages and ids, order, text between its markers, resolved state, orphan reason). A placement that changes one is not used; with none left, the existing "The comment cannot be placed here." answer applies and nothing is written. This covers creating a comment, moving a thread's markers and moving threads from the comments file into the document.
- A thread block that shares its line with a following comment marker (`--><!-- COMMENT:<id>:start -->`) is read as valid when its HTML node is at the top level and holds comments only. Malformed, duplicate, nested, visible-text and in-element shapes stay refused.
- Deleting the created threads, in any order, gives back the original text, with no leftover blank line.

```mermaid
flowchart LR
  A[New comment] --> B[inlinePlaces: skip a thread-block line]
  B --> C[planNewThread: other threads unchanged?]
  C -- yes --> D[write markers]
  C -- no --> E[next place, else cannot be placed]
```

## Changes

- `src/core/comments/inFilePlacement.ts`, `inFileSameThreads.ts` (new): placement rule and the preservation check.
- `src/core/comments/inFileSource.ts`: tolerant reading of the shared line.
- `src/core/comments/inFileThreads.ts`, `threadOnlyChange.ts`: deletion without a leftover blank line.
- Requirements `SwRS-MDOKFSTUDIO-REVIEW-045`, `-046`, `-048`, the user guide, the writing skill and one clarifying sentence of the CFM 0.1 text (the marker rule keeps its meaning and no example result changes, so no new version).
- Tests: unit and session tests in LF and CRLF, and a real VS Code window test that plays the reproduction.
- `CHANGELOG.md`: one user-facing line under Unreleased.

## Impacts

No visual change: the rendered page and the highlight are the same; what changes is that earlier threads stay valid. No screenshot: the fix has nothing new to show beyond a thread staying under its passage.

## Blast radius

Grade: **2**. The placement and reading code is shared by the Studio canvas and the VS Code extension and runs for every new comment; the safety guards and the thread format are unchanged, and a plain revert restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code): 12 of 14 new unit tests and the window test fail on the previous core, verified at 600d3bf (carried to 4679902)
- [x] Requirements: SwRS 045, 046, 048 updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at 600d3bf: `just check` passes except `release-tests` (10 failures of the Copilot plugin publish tests, "Cannot open shim file", a local scoop shim, same on main); the later commit only adds the pull request to the changelog line
- [x] Review: approved at 4679902
- [x] CI green at 4679902 (pull request checks)

## Autonomous decisions

- The CFM 0.1 text gets a clarifying sentence and no new version, because no example result changes.

## Known gaps

- The Copilot canvas was not opened in a real window; both hosts share this code and the real-window check ran in a VS Code window.

## Internal references

CR-652 orphan-thread.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
