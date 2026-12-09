## Summary

The CI of `main` is red: the security test that builds a preview page from a picture and a context-tag block nested 20,000 levels deep takes about two minutes on the CI machines and hits its timeout. A document with such a block also takes about half a minute to render. This change makes that rendering run in under a second, with the same rendered page.

## Deliverables

Time for the same inputs on one Windows 11 machine, each test run alone:

| Test | before | after |
|---|---|---|
| page build, 20,000-deep picture and context-tag block | 28 to 40 s | 0.6 s |
| 20,000 nested context-tag pairs, rendered twice | 41 s | 0.6 to 0.7 s |

On the CI machines the page-build test now takes 1.7 s on Linux and 1.1 s on Windows (it took 126 s on Linux and reached its 120 s timeout on Windows).

Where the time went:

| Part (context-tag block alone) | before | after |
|---|---|---|
| finding the line of each HTML tag | 26 s | under 10 ms |
| splitting the nested context tags | 4.2 s | 24 ms |
| page sanitizer and page build | under 25 ms | under 15 ms |

The slow code was older than the test: the test showed it when its context-tag input grew from 4,000 to 20,000 levels. The page-build test took 36 to 58 s at the commit that made the input deeper and 39 to 67 s at the next one measured, so the later changes did not slow it. The 20,000-level picture is not part of the cost: it renders in about 0.5 s before and after.

## Changes

- The line ends of an HTML block are counted once, instead of from the start of the block for every tag, and a closing tag finds its opening tag by name.
- One parse now splits every context-tag level whose result is already known (the lines inside are one HTML block kept as written). Any other content is split one level at a time, as before. The limits (256 levels, at most 257 parses) are unchanged.
- New tests compare both results with the previous algorithms, kept in the tests as the reference.

## Impacts

No visual change: for the 20,000-level picture and context-tag block, the rendered HTML and the diagnostics are byte-identical before and after.

## Blast radius

The change is in two files of the Markdown rendering of context tags and HTML tag positions; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests: the new tests check that the result is the same as before, and that 20,000 levels take one parse; no test input, timeout or existing assertion changed
- [x] Requirements: no behaviour change; the new tests are listed on their requirements, `just requirements-update` run
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check`, all steps passed
- [x] Review: passed at b49fa82
- [x] CI green at b49fa82

## Known gaps

- The on-demand real-window run at the last commit is red in one job, on a comment undo check that this change does not touch. It failed twice with "one Undo brings the old marker back"; the same run was green on the commit before, which has the same source code, and the same failure appears on another branch without this change.
- The CI security step still takes about 1 to 2 minutes. Most of that is another of its tests, the one that checks the files the package keeps, which is not part of this change.

## Autonomous decisions

None.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
