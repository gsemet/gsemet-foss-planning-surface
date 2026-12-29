# CR-703: before and after

Before: base `27bee4ccf92d50af5f7550b81d59b09606ae1270` (`before-27bee4c.txt`). After: pushed head `8a783c2c4e3ba159ba10bf9b8d74b1089d465e90` (`after-8a783c2.txt`).
Same scratch project and same commands on both sides: a Claude Code batch, claimed by a Claude
Code Foreman, then resumed from a T3 Code thread. Every id is made up.

| Pair (lines to look for) | Before | After | What it shows |
| --- | --- | --- | --- |
| Before the claim: `host start-foreman`, `brief foreman` from the T3 Code session | `host: claude (batch-01)`; `brief foreman --offered` refused, exit 2 | `host: t3code (this session)`; brief with `=== host rows: t3code`, t3 team and timing; `batch.json` sha256 unchanged | the new Foreman is started the calling session's way, read-only |
| `foreman set` from the T3 Code session | no `host:` line; record stays `claude`, 40 min, `claude-coder` | `host: batch-01 moved from claude to t3code`, the warning, the `next:` addition; record `t3code`, 20 min, `t3-coder`, one `host` event | the batch moves |
| `host start-driver` after the claim | Claude Code's `Agent` row | T3 Code's `delegate_task` row | the new host's rows |
| `foreman transcript <a Claude id>` in the T3 Code session | records the typed id | records the thread id and says so | the watcher's key is the thread |
| `status` in the T3 Code Foreman's session | `watch: not running: for the Chief of Staff` (the session is not seen as Foreman) | `watch: not running: for the Foreman, start in the background: <CLI> watch --after 1` | the Foreman is seen as Foreman |

Reproduce, from the CR's worktree, with `<src>` the `skills/chantier/scripts/cli/src` folder of the
base (a detached worktree of the base) or of the head, and `<scratch>` an empty folder:

    .venv/Scripts/python.exe <work folder>/verifier/probe_full.py flow <src> <scratch> <out> base|head

No screenshot: the change is uncoloured command text and record data.
