## Summary

The published requirements site showed no test under "Tested by" for 14 of the 15 paths of the review use cases, and none under "Accepted by" for 11 of them. This adds walks that go through every step of those paths, so the site tells the truth about what is proven. It also gives a test to every review scenario that no test marked.

The walks and the scenario tests found two bugs, fixed here: a thread of a comments file could keep the wrong line after typing or removing lines just before it, and a thread around a whole block also highlighted buttons of edit mode.

## Deliverables

| Column | Where the walks run |
| --- | --- |
| "Tested by", 10 paths | the built page in Chromium over the real host logic, files in memory (`visual-3`) |
| "Tested by", rename and comparison with Git, 4 paths | the real host code over an in-memory VS Code window and a real Git repository (`visual-3`) |
| "Tested by", the review with an agent | the shipped review skill's own commands (unit tests) |
| "Accepted by" | real VS Code, in a new `review-annotations` acceptance shard and in completed integration tests |

```mermaid
flowchart LR
  T[walk] -->|acts as a user| P[built page in Chromium]
  P --> H[real host and session code]
  H --> F[files in memory, or a window in memory with Git]
  R[review walk] -->|runs commands of SKILL.md| W[watcher and comment CLI]
```

## Changes

- `test/walks/review.test.ts`; the walk bench gains undo and save, the window in memory gains a file rename and the built-in Git extension.
- `test/integration/acceptance/review-annotations.acceptance.ts`; existing integration tests completed.
- The review-with-an-agent walks take their commands from `skills/review/SKILL.md` and fail when the skill no longer gives one.
- Fix: lines typed at the start of a comments-file thread's line, or a whole line removed just above, move the stored line (`anchoring.ts`), with a test.
- Fix: edit-mode insert buttons are never highlighted by a thread around a block (`commentPlan.ts`), with a test.
- Scenario tests added or marked, and markers that named the wrong scenario corrected.
- CI: `review-annotations` joins the acceptance matrix.
- Documentation: requirements guidelines and `docs/how-we-test.md`.

## Impacts

The two fixes above are the only changes a user notices. No screenshot: both are behaviours that the tests show.

## Blast radius

Grade: 2. Two small fixes in comment placement and highlighting, more tests and a CI acceptance shard; a plain revert restores the previous behaviour and pipeline.

## Human decisions

- In the review-with-an-agent path only, the test plays the agent by running the commands of the shipped review skill.
- A walk may run over a simulated VS Code window; only VS Code is simulated.
- A product bug found by a walk or an acceptance is fixed in this pull request with a small change and a test, although it was planned to change tests only.

## Known gaps

- A resolved thread's entry in the orphaned comments box says ", resolved" but has no style of its own.
- One scenario row expects the message "the comment is empty or too long" for an invalid anchor, which is dropped with no answer today; its test covers the other rows.
- In edit mode the marker of removed lines is still drawn, although one scenario says it is not.
- The walk of the review with an agent cannot show that a real agent asks in the chat before doing anything other than editing or replying.
- The `review-annotations` acceptance shard runs on pushes to `main` or on demand, not on pull requests.

## Test plan

- [ ] New or changed tests (each walk fails when its path is broken)
- [ ] Requirements: markers added and corrected, `just requirements-update`
- [ ] Changelog: one line under `## Unreleased` for each fix
- [ ] Local gates:
- [ ] Review
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
