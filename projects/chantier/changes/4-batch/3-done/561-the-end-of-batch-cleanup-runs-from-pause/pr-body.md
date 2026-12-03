## Summary

When the last change request of a batch ends, chantier removes the worktrees and branches of the
merged ones. On a stack batch run from T3 Code none was removed: the last merge only printed `not
paused: stack driver ...`, the steering session then cleared the stack agent and ran `pause`, and
`pause` never cleaned. The merged change requests also still recorded the agent that had driven
them, so the cleanup that did run answered `kept: agent ... still held` for a Driver that had
already handed back. Five worktrees were removed by hand with `--force`. This change makes the
cleanup run from every route that ends a batch, and stops keeping a merged change request for a
Driver that has ended.

## Deliverables

The cleanup is now reached by three routes instead of one, and `order merged` no longer leaves an
ended Driver's agent behind:

```mermaid
flowchart LR
    A[order merged<br/>handback released<br/>cancel, order drop, order abandon] --> C[tidy.clean_merged]
    P["pause --epoch"] --> C
    S["agents set stack -"] --> C
    C --> W[git worktree remove, git branch -D<br/>never --force]
    M[order merged] -->|handed back| G[clears the CR's agent]
    G --> C
```

| | Before | After |
|---|---|---|
| `agents set stack -` once every CR has ended | one line | the `cleanup:` lines and the `kept:` line; the batch is not paused |
| `pause --epoch <n>` | pauses, cleans nothing | refusals checked, merged CRs cleaned outside the batch lock, refusals checked again, then pauses |
| a second run of the cleanup | n/a | `cleanup: <cr> worktree and branch already gone` for each merged CR |
| `order merged` on a CR whose Driver handed back | the agent stays recorded, the cleanup keeps the CR | the agent is cleared (an `agent` event with no id is logged), the cleanup removes it |
| a Verifier's probe app | nothing says to stop it | its card says to stop it as its host's `stop-own-background-task` row says, and to confirm it ended, before the verdict |

Choices:

- The removal is the same function for every route (`commands/tidy.py`, moved out of
  `endpause.py`, which `closing.py` cannot import); `git worktree remove` and `git branch -D`, never
  `--force`. A dirty worktree, a Driver still held, or a `.venv` a process still holds keeps its
  worktree and is named.
- `pause` keeps its own refusals and their text. Cleanup lines printed before a refusal that
  appears while cleaning are kept in front of the refusal.
- `agents set stack -` cleans only; it never pauses, so `pause` is still typed next.
- No process is ever stopped by chantier. `topics/cleanup.md` gives the steering session a
  read-only command that names the processes running from a worktree's `.venv`.

## Blast radius

Grade: 2. The batch's end path, `order merged`'s record write and a role's card, wrapper and host
rows change; the removal itself is unchanged (`git worktree remove`, `git branch -D`, no `--force`).
A `git revert` restores the previous behaviour; a worktree already removed by the new routes is not
brought back.

## Autonomous decisions

- `agents set stack -` cleans whenever every CR has ended, the batch is not paused and nothing else
  keeps it open, whatever the stack agent was before; the call is idempotent (`already gone`).
- `agents` joins the commands whose output is never cut at ten lines: the cleanup prints one line
  per merged CR.
- A change request with no lease record counts as not handed back, so its agent stays.
- The Verifier's brief limit in `test_brief_bytes.py` rises from 5,700 to 6,400 bytes (6,378
  measured with the new card line and host row, on top of CR-560's raised limits).
- The scenario's check after `pause` finds the `paused` line instead of the first line, since
  `pause` now prints `cleanup:` lines first.
- The eval kit and the scenario harness remove a merged request's branch only when it still exists,
  since the CLI now removes it itself. The eval audit's J14 needs no change here: CR-560's
  `cleanup_checks` reads the end state (worktree and branch gone, a held Driver named), so the
  CLI's cleanup passes it as well as a `git worktree remove` by the steering session; the
  SCORECARD's J14 row now says "by the steering session or the CLI".
- The scenario's direct unit records the first request's Driver agent again before its `close
  --yes` that expects a running Driver, since `order merged` now clears a handed-back Driver's agent.

## Known gaps

- A real Verifier on T3 Code or Claude Code stopping a real probe server, and the folder then
  being removed, is not shown: the host rows are marked `untested` and it needs a live host run.
- A `.venv` still held open by a probe a Coder or an Inspector started, or one a Verifier could not
  stop, still keeps its worktree (on Windows); the Verifier's stop reduces that case and does not
  close it.
- The Copilot Verifier has no `TaskStop`: its row is reworded and keeps `execute`.

<details>
<summary>Details</summary>

## Changes

- `commands/tidy.py` (new): `_cleanup`, `clean_merged(repo, d)` and the one `kept:` line, shared by
  `endpause.end_of_batch`, `closing.pause` and `agents.agents`.
- `commands/closing.py`: `pause` follows the end-of-batch order (check, clean outside the lock,
  check again, pause) with one shared refusal helper.
- `commands/agents.py`: `agents set stack -` cleans once every CR has ended; `cli.py`: `agents` is
  printed in full.
- `rails_release.merge_done`: clears the agent of a merged change request whose lease has ended and
  logs the `agent` event; a release request's `order merged` keeps its agent.
- Verifier: `references/verifier.md` (one paragraph), `agents/verifier.md` and `roles.yaml`
  (`TaskStop`, the `stop-own-background-task` row), the three host files' row.
- `AGENTS.md` (the batch-end clause), `references/topics/cleanup.md` (the three routes, `kept:`,
  `already gone`, the read that names a `.venv`'s holders).
- Tests: `test_batch_end.py` (rewritten held-agent case), `test_batch_end_routes.py` (new),
  `test_brief_bytes.py`.
- Harnesses that removed merged worktrees by hand: `scenario/run_scenario.py` (the check after
  `pause`, `remove_merged`, the direct unit's `hold_agent`), `evals/kit/dry_run.py` (`finish()` removes a branch only when it
  still exists) and `evals/SCORECARD.md` (the J14 row's wording).

## Human decisions

- The cleanup keeps its rails: no `--force`, nothing outside the batch's merged requests, a Driver
  still held or a dirty worktree is kept and named.
- `pause` and `agents set stack -` call the same cleanup as `order merged`; `pause` follows the
  end-of-batch order and cleans nothing inside the batch lock.
- `order merged` clears the agent only of a request that handed back; the agent stays otherwise.
- `agents set stack -` cleans and does not pause, and prints no retro line.
- A held `.venv` still stops the removal, with the holder named by a read-only command in the topic
  and no process stopped by chantier.
- A Verifier starts probes only as host background tasks and stops them before its verdict; the
  Copilot Verifier gets no `TaskStop`.

## Impacts

Users of a stack batch no longer clean merged worktrees by hand with `--force`; `pause` and
`agents set stack -` print `cleanup:` lines. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_batch_end_routes.py` (new), the rewritten held-agent case in `test_batch_end.py`
- [x] Local gates at `4fd8da4`: `just check` pass (3590 passed, 39 skipped), `just eval-dry-run` pass (33 of 33), the `scenario` long gate pass (6 units; earlier runs at `a4fdd58`: two failed only on `surface-board`'s "seat take ends A's watcher" check, a load-dependent race in code this change does not touch, then passed)
- [x] Evidence: before at `a9707e0` (the base), after at `4fd8da4`: text captures in the Verifier's `work/verifier/evidence/` (the new tests fail on the base and pass at the head; the stack flow, `pause` refusals, `order merged`, the Verifier brief rows)
- [x] Review: rounds 1 to 4 approved at `e3954e6` and `a4fdd58`; the move `a4fdd58..4fd8da4` (conflict, the rebase onto CR-560) approved at `4fd8da4`
- [x] Verified at `4fd8da4`
- [x] CI green at `4fd8da4`: `gh pr checks 546`: just check macOS, Ubuntu, Windows, eval-dry-run, scenario (Ubuntu) pass

## Internal references

CR-561 end-of-batch-cleanup-runs-from-pause-and-clears-merged-crs-agents (batch-33).

</details>
