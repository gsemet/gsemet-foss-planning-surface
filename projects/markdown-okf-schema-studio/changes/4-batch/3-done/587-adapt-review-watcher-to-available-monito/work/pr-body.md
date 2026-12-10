## Summary

The `review` skill waits for comments in Markdown files with a small watcher script. It ended after
each change, so an agent had to restart it between two comments, even when the agent has a tool that
can listen to a running command. A saved comment also took 10 s of quiet before it reached the agent.

An agent with such a tool now keeps one watcher running and receives each change as it is saved,
after 3 s of quiet.

## Deliverables

The skill tells the agent to choose by the tools it has, not by the name of its host:

```mermaid
flowchart TD
    start[Wait for a comment] --> tool{A tool wakes the agent on each output line?}
    tool -- yes --> stream["Stream wait: watch.py --stream, keeps running"]
    tool -- no --> oneshot["One-shot wait: watch.py as a blocking shell call"]
    stream -- each report --> act[Agent reads the change and acts]
    stream -- ended by the tool --> restart[Start it again without --fresh]
    restart --> stream
    oneshot -- one report, exit --> act
    act -- stream still running --> stream
    act -->|"start again without --fresh"| oneshot
```

A stream report is the same text as a one-shot report:

```text
changed: /path/to/doc.md
--- ...
+++ ...
@@ ... @@
```

## Changes

- `skills/review/scripts/watch.py`: new `--stream` option. Each report is flushed, then recorded as
  what was last reported, so a stream killed at any time loses no change. With `--stream` there is no
  timeout unless `--timeout` is passed (counted from the start and again from each report), and a file
  that cannot be read at the start is also said on stdout. The default quiet delay is 3 s.
- `skills/review/SKILL.md`: the order of choice between the two waits, restarting an ended stream
  without `--fresh`, and stopping the stream when leaving the review.
- Tests of the shipped scripts and the matching requirements.

## Impacts

No visual change: only the agent skill and its watcher script change. A comment reaches the agent
after 3 s of quiet instead of 10 s. Without `--stream`, the watcher behaves as before apart from that
delay.

Tried by hand in a Claude Code session: the watcher run under `Monitor` with `--stream` reported two comments
saved a minute apart, each 3 to 4 s after its save, from the same process, the second diff taken against the
first report. The first report arrived in two notifications. The session then stopped the monitor. The skill's
`/markdown-okf-schema-studio:review` command itself was not invoked.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour. Only the `review`
  skill and its watcher are touched, not the extension.

Grade: 1

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just preflight` (on Windows: static checks and security scan; CI runs the rest) and
      `just check` (6259 unit tests, none failed; 732 release tests passed) passed before the rebase onto
      `main`, which applied without conflict
- [x] Review: approved before the change was committed; the last commit only adds this pull request's
      number to the changelog
- [ ] CI green at 244bf2c (the visual jobs are skipped: no path of theirs
      changed; the real-window jobs do not run on a pull request)

## Human decisions

- A `--stream` option, picked when the agent has a tool that wakes it on each output line; otherwise a
  blocking shell call, never a background one.
- A quiet delay of 3 s.
- No marker line ends a report: each file's part starts at a `changed:` or `deleted:` line.
- With `--stream` there is no timeout by default, and a passed `--timeout` applies.
- A file that cannot be read is also said on stdout in the stream wait.

## Autonomous decisions

Taken without the user:

- In the stream wait, a passed `--timeout` counts from the start, then again from each report.
- No manual run on a host without a monitor tool is required for this pull request.

## Known gaps

- In the stream wait, a deleted file re-created empty is reported as `changed:` with the line
  "(only the line endings changed)".
- If a host kills only the `uv` launcher of a stream and keeps its output open without reading it, the
  watcher lives on and records a later save as reported. Stopping the monitor in Claude Code left no such
  process.
- A manual run on a host with no monitor tool (for example Copilot) was not done: the one-shot wait is
  covered by the tests.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
