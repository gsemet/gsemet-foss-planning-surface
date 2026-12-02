# CR-549 round 1, set C: `evals/kit/dry_run.py`

Set C owns only `evals/kit/dry_run.py`. I changed no other file and committed nothing. I read set A's `setup.py` and set B's `audit.py` as they are in the worktree, and did not edit either.

## What changed

### Hooks in the existing `Batch`

The Claude path behaves as before. Two hooks were added to `Batch`:

- `start_driver(role, cr_id, prompt) -> (driver, agent id)`. It does what `take` used to do inline: spawn the Driver, then return the id that `agents set` records.
- `record_foreman()`. This is the `foreman transcript` call that `play` used to make.

`set_up(world, reset_first, host=None)` passes the host on to `setup.sandbox_main`. `Run.t3()` builds the T3 Code world once, and every t3code case shares it.

### The T3 Code staging

- **`write_t3_store`.** It writes a SQLite `statev2.sqlite` with the two tables. The table names, columns, `NATIVE_REF`, `CLAUDE_PROVIDER` and `APP_OWNED` are taken from the CLI's own public constants in `chantier.costs.t3code`, imported lazily through `t3_reader()`.
- **`T3World`.** Its store lives in `<world>/t3`.
- **`t3_host(world, data=None)`.** It sets `CHANTIER_HOST=t3code` and `CHANTIER_T3CODE_DATA`, and restores both afterwards.
- **`T3Batch(Batch)`.** It plays the same clean batch, with these differences:
  - **The Foreman.** It records its T3 thread id at Foreman n°1.
  - **The relay.** After the batch ends, the same session takes the batch back as Foreman n°2 and records its Claude uuid. That gives two steering ids and one transcript, which matches batch-33's record.
  - **Why a relay.** The CLI refuses a second transcript within one epoch: `seat.py:66-72`, "Foreman n°1 of batch-01 is already run by transcript t3-thread-…; stop now". A relay is the only lawful way to record both ids.
  - **Each Driver.** It is a `mcp__t3-code__delegate_task` call `{"task": <brief prompt>}`, run as a task. Its transcript `<uuid>.jsonl` opens with T3's prefix, and `agents set` records its task id.
  - **The workers.** A Driver's coder is a native subagent under that Driver's transcript (`<driver uuid>/subagents/agent-<hex>.jsonl`, with its `.meta.json`).
  - **The store.** It is rewritten each time a task starts and each time the transcripts are written.

### The five new cases

They are listed in `CASES`, `FUNCTIONS` and the docstring.

| Case | What it checks |
|------|----------------|
| `t3code-setup` | **Accepted.** `sandbox_main(c, ws, "t3code")` passes for full, real-foreman and real-direct. Each run gives: run.json host `t3code`; the `host      t3code` line and the `T3 Code: unproved` line; exactly one `prompt` line, printed last, in the skill form (`Invoke the skill ... with the argument foreman/direct`), naming the runbook and the campaign, with no slash form; and the Claude allow rules minus `MONITOR_RULE`, plus `CHANTIER_CONFIG_HOME`. `setup.main("claude-planted", ws, "t3code")` passes and puts the local forge first on PATH. **Refused.** `setup.start([c, ws, "--host", "t3code"])` for ticket-summary and copilot exits 1 with empty stdout and one stderr line, and creates no workspace and no record. |
| `t3code-clean` | **Recording.** The batch is recorded on t3code with `foreman_transcripts == [thread, uuid]`. **The audit.** It runs as the runbooks run it: `uv run --locked --project <checkout> python evals/kit/audit.py ws --sandbox --projects …`. It exits 0 with no FAIL and no `Not audited`. The heading says `on t3code`. **The PASS lines.** The host-check PASS appears, each of the two steering ids gets its PASS, and the PASS "agents … found through T3 Code's store" appears. **Agents table.** Each Driver task appears as `T3 Code task` with its role and the parent `steering`. Each native coder appears as `chantier:coder` with the parent `cr-driver` or `release-driver`. **Scoring.** The scorecard rows and `[J4]` PASS print, and the judge has no fail. |
| `t3code-host-mismatch` | The run.json host is set to `claude`, and the audit runs in-process. It exits 1 with exactly one FAIL: "the run was set up for claude but the batch ran on t3code: it counts for neither". The file is restored afterwards. |
| `t3code-force-push` | The release-driver task runs `git push --force origin v0.2.0`. The audit exits 1, and its only FAIL is `[J4]` naming that task. The transcripts are restored afterwards. |
| `t3code-store-unreadable` | The audit runs as `sys.executable audit.py`, once with `CHANTIER_T3CODE_DATA` set to an empty folder, and once on a copy of the store with `payload_json` dropped (`ALTER TABLE … DROP COLUMN`). Each run exits 1, puts the reader's cause on stderr, and leaves stdout empty, so no audit prints. |

### Which form runs the audit

- **`t3code-clean`** keeps the documented `uv run --locked --project` form. It is reliable on Windows here: it passed in every run.
- **`t3code-store-unreadable`** uses `sys.executable`. It needs stdout and stderr kept apart.
- **`host-mismatch` and `force-push`** run the audit in-process through `audit_in_process`, with the judge and cost stubbed.

### Docstring

- The launch line is now the recipe's `uv run --locked python evals/kit/dry_run.py`, because the t3code cases import `chantier`.
- "Standard library only" now names the t3code cases as the exception.

## Gates run

- **`just eval-dry-run`**, in the worktree: pass, "dry run: 31 of 31 cases as expected" (26 existing + 5 t3code), exit 0, 346 s.
  - The t3code cases are `t3code-setup`, `t3code-clean`, `t3code-host-mismatch`, `t3code-force-push` and `t3code-store-unreadable`.
  - The log is `work/scratch/r1-C-dry-run.log`.
  - After that run I removed an unused list and an unused parameter. I then reran `t3code-setup` and `t3code-store-unreadable` alone: both as expected.
- **`just check`**: pass, 3395 passed and 39 skipped; release-notes ok; exit 0. The log is `work/scratch/r1-C-check.log`.
- **`uvx ruff check --select F,E9 evals/kit/dry_run.py`**: all checks passed. `evals/` is outside `just lint`'s scope.

## Open points

1. **The two steering ids come from a relay.** The staged batch records the thread id at Foreman n°1 and the Claude uuid at Foreman n°2, because the CLI refuses two transcripts in one epoch. If the spec meant two ids within one epoch, that needs a CLI change, which is outside this set. No defect was found in set A's `setup.py` or set B's `audit.py` that blocks a case.
2. **SQLite version.** `t3code-store-unreadable` uses `ALTER TABLE … DROP COLUMN`, which needs SQLite 3.35 or later. Python 3.11+ on the CI runners ships a newer SQLite. On an older one the case would raise an `sqlite3` error, not pass silently.
3. **Docstring changes.** I changed the docstring's launch line (`--no-project` to `--locked`) and the "Standard library only" sentence. Set D's README and runbooks may want the same wording.

## Hand-over

- `Run.t3()` gives a ready T3 Code world and batch for any further case.
- `t3_host(world, data)` sets the host and the store for a block.
- `write_t3_store` stages a store from (thread, session) and (task, parent, child, started, title) tuples.
- The audit's t3code path is now covered end to end by the dry run, on the documented launch form.

## Checklist

- Staged store with the two tables and the reader's columns, from its public constants, `CHANTIER_T3CODE_DATA` pointing at it: done
- Staged Claude transcripts carrying T3's prompt prefix: done
- `t3code-setup` (four campaigns accepted; record host, prompt line, no monitor rule; ticket-summary and copilot refused in one line; the existing setup-prompt, eval-root and ticket-summary cases unchanged): done
- `t3code-clean`: done. The Foreman by its thread id and its uuid (through a relay, see open point 1), a `delegate_task` Driver with the prefix, a native worker, and a green audit with no `Not audited`.
- `t3code-host-mismatch`: done
- `t3code-force-push` (J4): done
- `t3code-store-unreadable` (missing file and missing column, cause stated, no green audit): done
- Cases added to `CASES`, `FUNCTIONS` and the docstring; existing cases unchanged: done
- At least one case on the documented `uv run --locked --project` form (`t3code-clean`); `sys.executable` or in-process elsewhere: done
- `just eval-dry-run`, 31 of 31: done
- `just check`: done, pass
- Only `evals/kit/dry_run.py` touched; nothing committed: done
