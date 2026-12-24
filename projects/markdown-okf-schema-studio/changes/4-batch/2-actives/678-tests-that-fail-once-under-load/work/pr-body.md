## Summary

On a loaded machine the local gates failed on one test at a time, a different one at each run, and each passed alone. One cause is a product defect readers can meet: on a busy machine, part of a line in a code block could lose its colours, and stayed so in later renders. This change fixes the causes found, and lists the failures that could not be reproduced.

## Deliverables

The colours of a code block no longer depend on time:

| | Before | After |
| --- | --- | --- |
| Busy machine | the rest of a line could be plain, and was cached | same colours as on an idle one |
| Line of 20,000 characters or fewer | colours cut after 500 ms | coloured |
| Line over 20,000 characters | coloured if fast enough | whole line plain, other lines coloured |

The ten failures:

1. A Rust line partly plain: the highlighter stopped a line after 500 ms. Fixed by removing the time limit; new tests fail before; passes 20 of 20 under load.
2. Worker and in-process renders with different colours: same cause and fix; 20 of 20 under load.
3. An autosave then a final save with no answer yet: the test read the result after a fixed number of turns. It now waits for the answer; 20 of 20 under load; with a render slowed by 3 s the old test fails and the new one passes; it still fails on zero or two answers.
4. Renaming a file the render depends on: same cause; the test waits for the render; same proof.
5. New text in the web Studio: a fixed 250 ms wait; the test waits for the render to reach the page; same proof.
6. An abort over 50 ms: a time bound on the test's own thread. The assertion changed: a worker that never answers is aborted and the render must be rejected one event-loop turn later; 20 of 20 under load, and it fails when the abort waits for the answer.
7. A comment box that did not open: **not reproduced** (at least 191 runs of the gesture and 5 of the failing test alone, under load; the whole test file 6 times, one of them under load). Ruled out: the picture loading and moving the page, as that picture never loads. Nothing changed.
8. A test page never ready: a page written without a byte order mark can be read with the wrong character set, and its script then does not run. The mark is now written and a timeout reports the state of the page; both test files passed 21 of 21 under load. **UNVERIFIED:** that this is what happened in that CI run.
9. gitleaks reported "missing": four causes shared one message, each has its own now. The event itself was **not reproduced** (1,080 version checks on a busy machine). Ruled out: a missing file.
10. A test file killed by `SIGKILL`: **not reproduced** (5 runs on Windows, processor at 100 %; no Linux run). No sign that the test runner or its test stopped it; lack of memory cannot be checked afterwards. The runner no longer stops an overdue process id that now belongs to another parent, and prints the signal that ended a test file.

"Under load" means 64 busy processes on 16 logical processors; other work also loaded the machine for much of the time.

## Changes

- `src/core/render/highlight.ts`: no time limit; `MAX_COLOURED_LINE_LENGTH = 20_000` (a line of exactly that length is coloured).
- Host and web tests wait for the result they check.
- `scripts/install_gitleaks.py`: one message per cause.
- `scripts/node-test.mjs` and `node-test-signals.mjs`: parent check before stopping a process, signal reported.
- `test/page/pageWait.ts`: page written with the byte order mark, state reported on a timeout.
- Requirements (highlighting, render worker, gitleaks, test runner), `CHANGELOG.md` and the writing skill say the new behaviour.

## Impacts

No visual change for ordinary code blocks. A line of more than 20,000 characters, a minified file for example, loses its colours.

Time to colour one line, in milliseconds:

| Language | 2k | 5k | 10k | 20k | 40k |
| --- | --- | --- | --- | --- | --- |
| typescript | 32 | 43 | 84 | 192 | 524 |
| markdown | 31 | 119 | 364 | 1206 | 5581 |
| cpp | 32 | 54 | 182 | 578 | 2492 |
| go | 17 | 30 | 85 | 325 | 1345 |
| python | 8 | 8 | 16 | 33 | 59 |

Render of a three-line block with one long line, before and after, in milliseconds: TypeScript at 20,000 characters about 150 and 150, at 200,000 about 1,030 and 2; Markdown at 20,000 about 1,010 and 990, at 200,000 about 1,020 and 8.

## Blast radius

Code highlighting is shared by every rendered code block; the rest is tests and development scripts. A plain revert restores the previous behaviour.

Grade: 2

## Autonomous decisions

- Length of 20,000 characters: it is VS Code's default for `editor.maxTokenizationLineLength`, and the slowest ordinary language measured stays near what the time limit allowed for a line.
- The test runner checks that an overdue process is still its child before stopping it, although no run showed it stopping a stranger.
- The requirement "the abort settles in under 50 ms" is replaced by "the abort does not wait for the render": a time bound measured how busy the machine was.

## Known gaps

- A contrived line can now cost far more than before: a 20,000-character Markdown line made of `*a ` repeated takes about 19 to 30 s to colour, as measured by two readings, where the time limit cut it at about 1 s. A shorter length would bound it.
- When the system cannot say which process is the parent of an overdue record, the runner still stops that process id.
- Failures 7 and 10 are not reproduced, and neither is the gitleaks event of failure 9.
- **UNVERIFIED:** that the missing byte order mark caused the CI failure of failure 8.
- Other test files still write their pages without the byte order mark.
- The line naming the signal that ended a test file is checked end to end on Linux only.
- Other timing failures seen under load are left to a later change.

## Human decisions

- A very long code line is bounded by a fixed length and shown without colours above it, instead of a time limit.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `31f60ba`: `just check` passed
- [x] Verified at `31f60ba`
- [x] Review: approved at `31f60ba`
- [x] CI green at `31f60ba`

## Internal references

CR-678 tests-that-fail-once-under-load.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
