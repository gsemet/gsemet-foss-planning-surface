# Trial: a `Monitor`-like tool on an Antigravity agent in T3 Code (2026-12-01)

Asked by the owner during the grill. One delegated task on T3 Code, provider Antigravity, model Gemini 4 Neon (`gemini-4-neon`), Windows. It was asked to list its real tools and to try any that could do what `Monitor` does, with a command printing three lines 10 seconds apart.

## Observed

- No tool named `Monitor`, and no tool of its list that turns each output line of a background command into a wake.
- Its harness's own tools: `run_command` (backgrounds a command; notifies at its end with the exit code and the output; optional "still running" alert after a delay; `IsDaemon` for a long-lived process), `manage_task`, `schedule` (timer or cron).
- T3 Code's tools declared to it: `schedule_task` and its list, delete and run-now siblings, `delegate_task`, `t3_thread_wait`. It listed no `watch_pull_request`.
- Trial: `run_command`, then the agent ended its turn. No notification at the second line. It was woken after the turn ended, with the "still running after 12s" alert (no output in it) and the end notification (full output) delivered together, after the command had exited.

So on this provider the end of a background command wakes the agent; a line printed does not.

## Not proved

- Whether the "still running" alert wakes the agent while the command goes on.
- Whether an `IsDaemon` command survives a finished T3 Code turn.
- `schedule` and `schedule_task` were not run.

## On the Claude provider (seen in the Chief of Staff's own T3 Code thread, the same day)

- `Monitor` is offered by the Claude Code harness, not by the `t3-code` server. Not tried. Its description caps it at 30 minutes.
- The end of a background command wakes the thread (the watcher, several times).

## Not testable that day

Codex, Cursor, Grok, OpenCode and the other providers: disabled in this T3 Code.
