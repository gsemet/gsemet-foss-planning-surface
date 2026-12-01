# On T3 Code, run the watcher streaming through Monitor

## The owner's words (2026-12-01), verbatim

« Ah donc il faut une cr pour dire que dans t3 code il faut utilisé ce tool au lieu de tuer le Watcher à chaque événement »

("ce tool": the `Monitor` tool.)

Then, the same day: « Et oui il faut une tâche planifiée dans t3 comme le /loop dans Claude code »

## What is asked

- On T3 Code, the watcher runs through `Monitor`, streaming, so that it keeps running after it tells an event, instead of ending at each one.
- On T3 Code, a scheduled task plays the part `/loop` plays on Claude Code: it wakes the session at intervals, so that a watcher the host stopped does not stay dead. (The Foreman's heartbeat there already is a scheduled task, `topics/host-heartbeat-t3code.md`; nothing keeps the Chief of Staff's watcher.)

## Looked up (2026-12-01, `b600ec4f`)

- Claude Code host: `references/hosts/claude-code.json`, row `run-watcher`, runs the printed command through `Monitor`, "with no timeout", ending in `--stream` (marked untested).
- T3 Code host: `references/hosts/t3code.json`, row `run-watcher`, runs it "verbatim in a background shell (no `--stream`: it exits after each event block so completion wakes the session)", plus `watch --once` at each user message until reactive wake is confirmed (marked untested).
- `hub/autostart.py`: `STREAM_HOSTS = {"claude"}`, so on `t3code` the CLI prints the plain form.

## Observed in a T3 Code thread on the Claude provider, 2026-12-01

- A `Monitor` tool is offered. Each output line wakes the thread. It was not tried here.
- It expires: its description says at most 30 minutes, then it must be armed again. The Claude Code row's "with no timeout" does not match that.
- A background shell is stopped after at most 2 hours: the Chief of Staff's watcher was killed that way during a quiet period.

## To settle

- Providers other than Claude on T3 Code (whether they offer such a tool: not checked).
- The expiry: re-arming every 30 minutes, against one restart per event today.

## Related, not merged

- `1-inbox/watcher-ends-after-2-h-with-no-event-don`
- `1-inbox/a-batch-s-host-cannot-change-claude-desk`
