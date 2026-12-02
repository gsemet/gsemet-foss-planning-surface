# End-of-batch cleanup runs from pause and clears merged CRs' agents

## Goal

When a batch's last CR has ended, its merged CRs' worktrees and branches are removed, whatever
route the steering session takes to the pause. In eval run 6 (a stack batch on T3 Code) none was:
after the last `order merged` the batch printed `not paused: stack driver ...`, the steering
session cleared the stack agent and ran `pause`, and `pause` never calls the cleanup; every merged
CR also still recorded its `agent`, so the cleanup that did run answered `kept: agent ... still
held`. The Foreman removed the five worktrees by hand with `--force`. Two folders stayed
undeletable even then: probe servers (`python -m shelf`) that Verifiers started and never stopped
held the worktree's `.venv\Scripts\python.exe` on Windows.

After this change: the cleanup runs from `pause` and from `agents set stack -` as it does from
`order merged`; `order merged` clears the merged CR's recorded agent, so a merged CR is not kept for
a Driver that has ended; and a Verifier stops the probe app it started, as its host's
`stop-own-background-task` row says, before it records its verdict.

## What changes

### 1. The cleanup's callers (`skills/chantier/scripts/cli/src/chantier/commands/`)

The per-CR removal is `endpause._cleanup` (a worktree and a branch, no `--force`, a line per CR,
`kept:`/`not removed:` when something is left); the end of the batch is `endpause.end_of_batch`
(clean, then pause through `closing.record_pause`). Today only the end of a CR calls it
(`order merged`, `handback released`, `cancel`, `order drop`, `order abandon`, `order done`). Two
callers join, both using that same code (decision Q2), with the same `cleanup:` lines and the same
closing `kept:` line:

- `pause --epoch <n>` (`closing.pause`): once its refusals have passed (nothing live, queued, not
  merged, no order pending, no stack driver) and before the pause is recorded, it cleans the batch's
  merged CRs, prints the `cleanup:` lines (and the `kept:` line when something stayed) before its
  `paused <batch>` lines, then pauses as today. A refusal cleans nothing. A batch with no merged CR
  prints no `cleanup:` line. Its output otherwise does not change; it does not print the retro
  `next:` line (that stays the end-of-batch's).
- `agents set stack -` (`agents.agents`): when the stack agent is cleared and every CR of the batch
  has ended (`rails.all_merged`), it calls `end_of_batch` (see open question 1). When a CR has not
  ended it prints nothing more than today; it must not print `left_open`'s line on every clear in a
  running batch.

The rails are unchanged (decisions Q1, Q4): the removal is `git worktree remove` then `git branch
-D`, never `--force`; only the batch's merged CRs are touched (never a cancelled, abandoned,
dropped or trashed CR, a CR moved to the backlog or `3-ready`, or anything outside the batch); a
dirty worktree, or one git or the OS refuses to remove, is kept and named with git's text, as the
`not removed:` line does now. A `.venv` held open (a probe server, on Windows) still stops the
removal; chantier stops no process (floor 10). Naming the holder: open question 3.

### 2. `order merged` clears the merged CR's agent (`orders_apply._merged`, `rails_release.merge_done`)

When `order merged` marks a change CR merged, its recorded `agent` is cleared in the same record
write (decision Q3), with the `agent` event `agents set <cr> -` writes, so the batch's history
(`activity`, `cost`) keeps who ran the CR: they read the `agent` events, not the record's field.
The CR's lease was ended by its hand-back, so nothing else changes. Consequences, all intended: the
cleanup no longer answers `kept: agent ... still held` for a merged change CR, and `close`'s check
of held agents (`rails_idle`) no longer counts it. A CR that is not merged is never cleared by
`order merged`: a release CR's `order merged` (the release PR merged, the procedure goes on with a
new Release driver; `rails_release.release_merged`) keeps its agent, and so does a CR already merged
that `order merged` answers `already merged` for. No card line is needed (the intake's point 2).

### 3. The Verifier stops its probe app (card, roles, host rows)

- `skills/chantier/references/verifier.md`: one line before the `verdict` step: the probe app,
  server or other background task the Verifier started is stopped as the `stop-own-background-task`
  row of its brief says, and confirmed ended (its port no longer answers, or its PID is gone), before
  `verdict` is run. A stop that does not happen is reported to the Driver with the exact text, the
  address and the PID, and nothing is killed by name or pattern (floor 9 and 10; the same rule as
  `topics/verifier-scratch.md`'s board).
- `skills/chantier/roles.yaml`: the `verifier` entry's `rows` gains `stop-own-background-task`, so
  `chantier brief verifier` prints the row whole on every host (a worker's brief carries its rows
  whole).
- `skills/chantier/references/hosts/t3code.json`: the `stop-own-background-task` row lists
  `verifier` among its `roles` and says how, in the row's `means` (2 to 4 lines, 160 characters at
  most each, no history word, as `tests/test_host_rows.py` checks): a child whose provider is Claude
  stops a background `Bash` or `PowerShell` task, or a `Monitor`, with `TaskStop` and the id the
  start returned; on another provider, that provider's own background-task stop tool; the Verifier
  does it for the probe app before its verdict, a Driver for its CI watch before its hand-back. The
  row's mark stays as the proofs file has it (`docs/proofs/t3code.md` keeps its story).
- `claude-code.json` and `copilot.json`: the same row names the Verifier and stays true for it
  (open question 2). The three host files keep the same capabilities (`KNOWN = 54`).

### 4. Cards, topic and AGENTS.md

- `AGENTS.md` (decision Q5), the CLI-scope clause on the batch's end: the list of callers reads
  `order merged`, `handback released`, `cancel`, `order drop`, `order abandon`, and, once every CR
  of the batch has ended, `pause` and `agents set stack -`; and it says that `order merged` clears
  the merged CR's recorded agent. Nothing else of that long clause changes.
- `skills/chantier/references/topics/cleanup.md`: "At the last CR" names the three routes (the
  last CR's end, `pause`, `agents set stack -`) and says a merged CR's agent is cleared by `order
  merged`, so `kept:` now means a release CR or another CR still holding an agent, or a worktree
  git refused to remove.
- `docs/` pages that name the cleanup stay true (check `docs/batch-lifecycle-texts.md`, the
  tutorials).

## Decisions of `02-answers.md`

- Q1 Scope: the three points. The cleanup keeps its rails: no `--force`; a CR whose Driver has not
  ended or whose worktree is dirty is kept and named; nothing outside the batch's merged CRs
  (section 1).
- Q2 `pause` and `agents set stack -` call the same cleanup function as `order merged`; the batch's
  last CR ending is what triggers it, not `pause` alone (section 1: `pause` and `agents set stack -`
  only once every CR has ended).
- Q3 `order merged` clears the merged CR's recorded agent; a CR that is not merged is never cleared
  by it (section 2).
- Q4 A held `.venv` still stops the removal with the holder named; chantier stops no process
  (floor 10) (section 1; open question 3).
- Q5 `AGENTS.md`'s cleanup clause names `pause` and `agents set stack -` as callers (section 4).
- Q6 Tests are parametrized on a prepared stack batch (Evidence).

## Out of scope

- A `--force` removal, ever; stopping or killing a process; a holder-killing helper in the CLI.
- Cleaning a cancelled, abandoned, dropped, trashed or moved-out CR (they keep their worktrees for
  `close`, as `topics/cleanup.md` says), or a batch's non-merged CRs.
- A re-run of the cleanup on an already paused batch (`pause` still refuses `already paused`; what a
  paused batch kept is removed by hand or at `close`).
- Clearing the agent of a release CR at `handback released`, of a CR ended any other way, or on any
  `agents set <cr> -` route: unchanged.
- The Verifier's other cards and rows; the other workers' (Coder, Inspector, Investigator) start of
  background apps.
- A new CLI command, and any change to `close`.

## Evidence

All on a prepared stack batch (`tests/stack_world.py`, `tests/test_batch_end.py`'s `started`
helper), parametrized, in-process, a few cases:

1. Stack batch, stack agent recorded, every CR's last `order merged` run: the output has `not
   paused: stack driver ...` and no CR is cleaned. Then `agents set stack - --epoch 1`: the
   `cleanup: <cr> worktree ... and branch ... removed` line for each merged CR, no `still held` line,
   the worktrees and branches gone, the batch paused (per open question 1).
2. `pause --epoch 1` on a prepared batch whose CRs are all merged but not yet cleaned (record written
   directly, so no end-of-batch trigger fired): the `cleanup:` lines print before
   `paused ...`, the worktrees and branches are gone, the batch is paused.
3. `pause --epoch 1` refused (a CR not merged, an order pending, a stack driver recorded): nothing is
   cleaned, no `cleanup:` line.
4. `order merged` on a change CR with an agent recorded: the record's `agent` is cleared and an
   `agent` event with no agent is logged; on a release CR (its `order merged`) the agent stays.
5. The rails hold: a merged CR with a dirty worktree is kept with `not removed:` and git's text, and
   the others are removed (the batch still pauses); on Windows a file held open in the worktree keeps
   it, the existing `test_a_worktree_with_a_file_held_open_...`. The existing
   `test_a_merged_cr_whose_driver_is_still_held_is_kept_...` is rewritten: its change CR is no longer
   kept for an agent; the release CR's `last` still is.
6. `agents set stack -` in a running batch with a CR not merged prints the same one line as today.
7. The card and rows: `chantier brief verifier` on `t3code` prints the `stop-own-background-task`
   row with its means; `tests/test_host_rows.py` passes on the three hosts; `verifier.md` names the
   row and the confirmation; `just roles` passes.
8. `just check` passes on Linux, macOS and Windows. The change is under the CLI's `src/`, so the
   Driver also runs `just eval-dry-run`, and the long gate `scenario` is owed (AGENTS.md).

## Questions for the Chief of Staff

1. Does `agents set stack -` clean and pause (the whole `end_of_batch`, the one end-of-batch routine,
   with its retro `next:` line), or only clean and leave the pause to the following `pause`? The
   answers say only that it calls "the same cleanup function". Proposed: the whole `end_of_batch`,
   since the batch is then at its end and `order merged` does the same; the `pause` the steering
   session types next then refuses `already paused`, as it already does after any other end. If it
   cleans only, the specification adds that the batch stays running and unpaused until `pause`.
2. The Claude Code Verifier lists no `TaskStop` (`agents/verifier.md`: `Bash, PowerShell, Read,
   Write, Grep, Glob`), and `claude-code.json`'s row says "The Driver agents list `TaskStop` in their
   tools". Since a worker's brief prints its rows whole, the Verifier on Claude Code would be told to
   use a tool it does not have. Proposed: add `TaskStop` to the Verifier's tools (both host wrappers,
   bodies identical, and `roles.yaml`'s `tools`) and word that row for it; the other choice is to
   keep the row off the Claude Code Verifier, which `roles.yaml`'s per-role (not per-host) `rows`
   cannot do. The T3 Code child needs no wrapper change.
3. "The holder named" (Q4): the CLI names none today, and the intake and answers add no process
   reading to it (the host row `name-env-holders` is read by the steering session). Proposed: the
   `not removed:` line carries git's refusal text verbatim, and `topics/cleanup.md` tells the steering
   session to name the holders with `$CHANTIER host name-env-holders`. If the user wants the line
   itself to name the process, that is new CLI code (a read of the process list, outside the
   measured-cost rule), to decide.
4. Does a cleared `agent` event (an `agent` event with no id, as `agents set <cr> -` writes) fit
   with `activity`/`cost`? Read of the code: both read only events that carry an agent id, so the
   history is kept; the Driver should confirm it with a test (Evidence 4) before relying on it.
