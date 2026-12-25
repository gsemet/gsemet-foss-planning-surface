## Summary

On a loaded machine the local gates failed on one test at a time, a different one at each run, and each passed alone. One cause is a product defect readers can meet: on a busy machine, part of a line in a code block could lose its colours, and stayed so in later renders. This change fixes the causes found, and lists the failures that could not be reproduced.

## Deliverables

The colours of a code block no longer depend on time:

| | Before | After |
| --- | --- | --- |
| Busy machine | the rest of a line could be plain, and was cached | same colours as on an idle one |
| Line within the coloured length | colours cut after 500 ms | coloured |
| Line over it | coloured if fast enough | whole line plain, other lines coloured |

The coloured length of one line, in characters:

| Code block | Coloured up to |
| --- | --- |
| Markdown and Haml, under every label, and a block of any language but JSON with a `<<~HAML` heredoc | 1,000 |
| JSON | 20,000 |
| Every other language | 3,000 |

The ten failures:

1. A Rust line partly plain: the highlighter stopped a line after 500 ms. Fixed by removing the time limit and bounding the line length instead; new tests fail before; passes 20 of 20 under load.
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

- `src/core/render/highlight.ts`: no time limit; a coloured length per grammar, 3,000 by default (a line of exactly that length is coloured).
- Host and web tests wait for the result they check.
- `scripts/install_gitleaks.py`: one message per cause.
- `scripts/node-test.mjs` and `node-test-signals.mjs`: parent check before stopping a process (the read is not cut short on a busy machine), signal reported.
- `test/page/pageWait.ts`: page written with the byte order mark, state reported on a timeout.
- Requirements (highlighting, render worker, gitleaks, test runner), `CHANGELOG.md` and the writing skill say the new behaviour.

## Impacts

No visual change for ordinary code blocks. A longer line than the table above allows, a minified file for example, loses its colours. This includes lines of 3,001 to 20,000 characters in every language but JSON (in Markdown and Haml, every line over 1,000).

The length is there for lines that are very slow to colour. One line of 20,000 characters, in milliseconds, on one machine, several readings, with other work running (processor 71 to 100 %):

| Line | Before this change (500 ms limit) | Time limit removed, length 20,000 | Now |
| --- | --- | --- | --- |
| Markdown, `*a ` repeated | 16,471 to 17,974 | 17,438 to 18,207 | 0 (plain) |
| Markdown, `*.log ` repeated | 3,782 to 4,075 | 4,035 to 5,139 | 0 (plain) |
| C++, `enum ` repeated | 1,011 to 1,026 (cut) | 30,201 to 33,536 | 0 (plain) |

On `main`, that `*a ` line takes about 17 s on this machine (about 16 to 27 s across readings, depending on load); it is now plain in under 0.2 s.

The time limit never bounded the first line: it is only checked between two pattern searches, and the first search of that line alone takes seconds.

Lines found that are still coloured, at their length: Markdown `~~<**` 833 to 1,081 ms (before: 929 to 984), HTML `<script>{[` 1,066 to 1,175 ms, C++ `enum ` 673 to 846 ms. Some Markdown shapes take about 3 s on a loaded machine, as before this change. The length does not bound the time C# takes, see Known gaps.

## Blast radius

Code highlighting is shared by every rendered code block; the rest is tests and development scripts. A plain revert restores the previous behaviour.

Grade: 2

## Autonomous decisions

- The test runner checks that an overdue process is still its child before stopping it, although no run showed it stopping a stranger.
- The requirement "the abort settles in under 50 ms" is replaced by "the abort does not wait for the render": a time bound measured how busy the machine was.

## Known gaps

- C# lines can still be very slow to colour: a line such as `f(var .var .` takes about a minute at 140 characters, the same before this change, and no length above about 100 characters avoids it. The 3,000 length applies to C# but does not bound its time; this is tracked as a separate item.
- The search for slow lines is by generated shapes, not a proof: apart from C#, the slowest found take about 3 s on a loaded machine, and a block with many such lines adds them up.
- When the system cannot say which process is the parent of an overdue record, the runner still stops that process id. The read has no time limit, so one that never answers holds the run.
- An older test of the runner's file limit keeps a 120 s give-up that a very loaded machine can reach. The parent check added here reads processes with PowerShell on Windows, which brings it closer.
- The test reporter added here makes every suite run print a `MaxListenersExceededWarning`.
- Failures 7 and 10 are not reproduced, and neither is the gitleaks event of failure 9.
- **UNVERIFIED:** that the missing byte order mark caused the CI failure of failure 8.
- Other test files still write their pages without the byte order mark.
- The line naming the signal that ended a test file is checked end to end on Linux only.
- Other timing failures seen under load are left to a later change.

## Human decisions

- A very long code line is bounded by a fixed length and shown without colours above it, instead of a time limit.
- Coloured characters per line: 1,000 for Markdown, Haml and blocks with a HAML heredoc, 20,000 for JSON (no slow shape found, long one-line files are common), 3,000 for every other language (several took 3 to 30 s on a contrived 20,000-character line).
- C# lines can stay very slow to colour in this change; a fix is a separate item.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `ca3b8c0`: `just check` passed; the unit step ran 8448 tests, 0 failed
- [x] Verified at `ca3b8c0`
- [x] Review: approved, committed as `ca3b8c0`
- [x] CI green at `ca3b8c0`

## Internal references

CR-678 tests-that-fail-once-under-load.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
