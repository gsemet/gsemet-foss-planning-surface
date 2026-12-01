# CR-526 before and after

Before: f2035acc62817e1493614558232ac25e625118bc. After: 051ad381e35cfb28befa8cd6fa4b84b5fd3ce231.
Windows, 2026-12-01. Commands and reading: `../../verify.md`.

| What | Before | After | Files |
| --- | --- | --- | --- |
| T3 Code `host run-watcher` | 2 means, background shell only | 4 means and 2 ways, all untested | `host-run-watcher-base-head.txt` |
| Claude Code `host run-watcher` | `Monitor`, no timeout; restart at once on the 2 h line | 30 minutes; re-armed at expiry while a batch runs or is paused | same |
| Other rows, Copilot | | unchanged (50 rows per host; only `run-watcher` of t3code and claude differs) | `host-rows-compare.log` |
| A streaming watcher's restart lines, t3code and copilot | no `--stream` | `--stream` | `watch-lines-base.log`, `watch-lines-head.log`, `watch-lines-diff.log` |
| Plain watcher lines, all hosts; Claude Code lines | | unchanged | same, `ways-briefs-lines.log` |
