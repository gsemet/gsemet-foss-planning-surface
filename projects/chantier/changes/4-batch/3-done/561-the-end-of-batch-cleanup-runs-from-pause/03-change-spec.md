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
`order merged`; `order merged` clears the recorded agent of a merged CR whose Driver has handed
back, so such a CR is not kept for a Driver that has ended; and a Verifier stops the probe app it
started, as its host's `stop-own-background-task` row says, before it records its verdict. A
`.venv` that a probe still holds (one a Coder or an Inspector started, or one a Verifier could not
stop) still keeps its worktree: the Verifier's stop reduces that case and does not close it
(decision Q16).

## What changes

### 1. The cleanup's callers (`skills/chantier/scripts/cli/src/chantier/commands/`)

The per-CR removal is `endpause._cleanup` (a worktree and a branch, no `--force`, a line per CR,
`kept:`/`not removed:` when something is left); the end of the batch is `endpause.end_of_batch`
(check the blockers, clean outside the batch lock, re-check under the lock, then pause through
`closing.record_pause`). Today only the end of a CR calls it (`order merged`, `handback released`,
`cancel`, `order drop`, `order abandon`, `order done`). Two callers join, both using that same
`_cleanup` (decision Q2), with the same `cleanup:` lines and the same closing `kept:` line (the
`kept:` line `end_of_batch` prints when something stayed). The function is shared, not copied: the
per-CR removal and the lines move to one place both callers import (the Driver picks the module;
`endpause` imports `closing`, so `closing` cannot import `endpause`).

- `pause --epoch <n>` (`closing.pause`) follows `end_of_batch`'s order (decision Q12):
  1. under the batch lock, check the epoch, `already paused` and the refusals as today (nothing
     live, queued, not merged, no order pending, no stack driver), then release the lock;
  2. clean the batch's merged CRs outside the lock, nothing cleaned inside it;
  3. take the lock again and re-check the epoch, `already paused` and the refusals; when they now
     refuse, the refusal's text is unchanged and the lines already printed for what was removed
     are not lost (as `end_of_batch` prints its `cleanup:` lines before the `not paused:` line);
  4. record the pause as today.

  It prints the `cleanup:` lines (and the `kept:` line when something stayed) before its
  `paused <batch>` lines. A refusal at step 1 cleans nothing and prints no `cleanup:` line. A batch
  with no merged CR prints no `cleanup:` line. Its output otherwise does not change; it does not
  print the retro `next:` line (that stays the end-of-batch's). `pause` stays the steering
  session's own act: no other command pauses on its behalf but `end_of_batch`.
- `agents set stack -` (`agents.agents`), decisions Q7 and Q17: when the stack agent is cleared and
  every CR of the batch has ended (`rails.all_merged`), the batch is not paused and
  `end_blockers` is empty (no order the CLI did not apply in full; the stack agent just cleared),
  it runs only the cleanup, after the record write and outside the batch lock, and prints the
  `cleanup:` lines and the closing `kept:` line after its own line. It does not pause and prints no
  retro `next:` line: `pause` is typed next, as today. In every other case (a CR not ended, the
  batch already paused, `end_blockers` not met) it prints nothing more than today; it must not
  print `left_open`'s line on every clear in a running batch. `agents set <cr> -` and `agents set
  O-k -` are unchanged.
- A second run of the cleanup on the same batch (`agents set stack -` then `pause`, or `pause`
  after an `order merged` cleanup) prints `cleanup: <cr> worktree and branch already gone` for each
  merged CR, `_cleanup`'s existing answer for a CR already cleaned (decision Q17); it is not an
  error and removes nothing twice.

The rails are unchanged (decisions Q1, Q4): the removal is `git worktree remove` then `git branch
-D`, never `--force`; only the batch's merged CRs are touched (never a cancelled, abandoned,
dropped or trashed CR, a CR moved to the backlog or `3-ready`, or anything outside the batch); a CR
whose Driver has not ended (its agent still recorded) or whose worktree is dirty is kept and named,
as the `kept:` and `not removed:` lines do now. A `.venv` held open (a probe server, on Windows)
still stops the removal; chantier stops no process (floor 10). The `not removed:` line carries git's
refusal text verbatim and no CLI code names a process (decision Q9); naming the holder is the
steering session's, by the read `topics/cleanup.md` gives (section 4, decision Q13).

### 2. `order merged` clears a handed-back CR's agent (`orders_apply._merged`, `rails_release.merge_done`)

When `order merged` marks a change CR merged and the CR was handed back (its lease ended: the
hand-back ended it), its recorded `agent` is cleared in the same record write (decisions Q3, Q11),
with the `agent` event `agents set <cr> -` writes (`b.log("agent", <cr>, agent=None)`), so the
batch's history (`activity`, `cost`) keeps who ran the CR: both read the earlier `agent` events that
carry an id, not the record's field (decision Q10; the test is in Evidence). Consequences, all
intended: the cleanup no longer answers `kept: agent ... still held` for such a change CR, and
`close`'s check of held agents (`rails_idle`) no longer counts it.

Nothing else is cleared:

- A merged change CR whose lease has not ended (not handed back) keeps its agent; the cleanup then
  keeps the CR and names it (`kept: agent ... still held`, decision Q1's guard), and the Driver's
  end is the steering session's `agents set <cr> -` as before.
- A release CR's `order merged` (the release PR merged, the procedure goes on with a new Release
  driver; `rails_release.release_merged`) keeps its agent.
- A CR already merged that `order merged` answers `already merged` for is not touched.

No card line is needed (the intake's point 2).

### 3. The Verifier stops its probe app (card, wrappers, roles, host rows)

- `skills/chantier/references/verifier.md`: one line before the `verdict` step. The Verifier starts a
  probe app, server or other background task only as a host background task, so the host's stop
  (the `stop-own-background-task` row of its brief) is the one way to end it (decision Q15). Before
  `verdict` it stops each one it started and confirms it ended (its port no longer answers, or its
  PID is gone). A probe started another way, or a stop that does not happen, is reported to the
  Driver with the exact text, the address and the PID, in the verdict note, and nothing is killed
  by name or pattern (floors 9 and 10; the same rule as `topics/verifier-scratch.md`'s board).
- `agents/verifier.md` (Claude Code wrapper): `tools:` gains `TaskStop` (decision Q8): `Bash,
  PowerShell, Read, Write, Grep, Glob, TaskStop`. `skills/chantier/roles.yaml`: the `verifier` entry's
  `hosts.claude.tools` gains `TaskStop` and its `rows` gains `stop-own-background-task`, so
  `chantier brief verifier` prints the row whole on every host (a worker's brief carries its rows
  whole). The Copilot wrapper (`com.github.copilot/agents/chantier-verifier.agent.md`, tools
  `execute, read, edit, search`) has no `TaskStop` and does not change (decision Q14): `execute`
  already covers the host's stop of a background shell. A T3 Code child needs no wrapper change
  (decision Q8). The two wrappers' bodies stay identical; only the Claude front matter's tool list
  moves.
- `skills/chantier/references/hosts/t3code.json`: the `stop-own-background-task` row lists
  `verifier` among its `roles` and says how, in the row's `means` (2 to 4 lines, 160 characters at
  most each, no history word, as `tests/test_host_rows.py` checks): a child whose provider is Claude
  stops a background `Bash` or `PowerShell` task, or a `Monitor`, with `TaskStop` and the id the
  start returned; on another provider, that provider's own background-task stop tool; the Verifier
  does it for the probe app before its verdict, a Driver for its CI watch before its hand-back. The
  row's mark stays as the proofs file has it (`docs/proofs/t3code.md` keeps its story).
- `claude-code.json`: the same row lists `verifier` in its `roles` and its second line reads that
  the Driver agents and the Verifier list `TaskStop` in their tools for it (it is true for the
  Verifier after the wrapper change above). `copilot.json`: the row lists `verifier` in its `roles`
  and its second line names the Verifier (its probe app before its verdict) beside the Driver's CI
  watch, and keeps `execute` as the means (decision Q14). The three host files keep the same
  capabilities (`KNOWN = 54`); only a `roles` list and means lines change.
- `tests/test_roles_data.py` and `just roles` check the rows, tools and wrappers against each other
  and are part of the evidence.

### 4. Cards, topic and AGENTS.md

- `AGENTS.md` (decision Q5), the CLI-scope clause on the batch's end: the list of callers reads
  `order merged`, `handback released`, `cancel`, `order drop`, `order abandon`, and, once every CR
  of the batch has ended, `pause` and `agents set stack -` (the second one cleans and does not
  pause); and it says that `order merged` clears the recorded agent of a merged CR that was handed
  back. Nothing else of that long clause changes.
- `skills/chantier/references/topics/cleanup.md`: "At the last CR" names the three routes (the last
  CR's end, `pause`, `agents set stack -`), says a handed-back merged CR's agent is cleared by `order
  merged`, so `kept:` now means a release CR or another CR still holding an agent, or a worktree
  git refused to remove; and says a second run prints `already gone`. For a worktree git or the OS
  refused to remove, it gives the steering session the read that names the holders of the
  worktree's `.venv` (decision Q13): on Windows, `Get-CimInstance Win32_Process` filtered on an
  `ExecutablePath` under `<worktree>\.venv\`, showing PIDs and `CommandLine`; on macOS and Linux,
  `ps -eo pid,ppid,args | grep -F "<worktree>/.venv/"` without the grep line; read-only, never stop
  or kill a holder (floor 10), the user decides. The `name-env-holders` host row stays as it is: it
  reads the plugin root's `.venv` only, and no host file changes for this read.
- `docs/` pages that name the cleanup stay true (check `docs/batch-lifecycle-texts.md`, the
  tutorials).

## Decisions of `02-answers.md`

- Q1 Scope: the three points. The cleanup keeps its rails: no `--force`; a CR whose Driver has not
  ended or whose worktree is dirty is kept and named; nothing outside the batch's merged CRs
  (section 1).
- Q2 `pause` and `agents set stack -` call the same cleanup function as `order merged`; the batch's
  last CR ending is what triggers it, not `pause` alone (section 1).
- Q3 `order merged` clears the merged CR's recorded agent; a CR that is not merged is never cleared
  by it (section 2).
- Q4 A held `.venv` still stops the removal with the holder named; no process is stopped by
  chantier, floor 10 (sections 1 and 4).
- Q5 `AGENTS.md`'s cleanup clause names `pause` and `agents set stack -` as callers (section 4).
- Q6 Tests are parametrized on a prepared stack batch (Evidence).
- Q7 `agents set stack -` runs only the cleanup, once every CR has ended; it does not pause and
  prints no retro line (section 1).
- Q8 `TaskStop` is added to the Verifier's tools in the Claude wrapper (the Copilot wrapper has
  none, Q14) and to `roles.yaml`'s rows for it; the Claude Code row is reworded; T3 Code needs no
  wrapper change (section 3).
- Q9 The `not removed:` line carries git's text verbatim; no new CLI code names a process; the
  topic points the steering session at the read for the holder (sections 1 and 4, refined by Q13).
- Q10 The Driver confirms with a test that `activity` and `cost` ignore an `agent` event with no
  id (section 2, Evidence 4).
- Q11 `order merged` clears a merged CR's agent only when the CR was handed back (its lease ended);
  otherwise the agent stays and the cleanup keeps the CR and names it (section 2).
- Q12 `pause` follows `end_of_batch`'s order: check the blockers, clean outside the batch lock,
  re-check under the lock, then pause; nothing is cleaned inside the lock (section 1).
- Q13 The holder of a worktree's `.venv` is named by `topics/cleanup.md` giving the same read inline
  for the worktree's path; the `name-env-holders` row stays as it is and no host file changes for
  it (section 4).
- Q14 The Copilot Verifier has no `TaskStop`: the change is the Claude wrapper and `roles.yaml`
  only; the Copilot row is reworded to name the Verifier and keeps `execute`; `test_roles_data.py`
  and `just roles` are in the evidence (section 3).
- Q15 A Verifier starts probes only as host background tasks, so `TaskStop` is the one way to stop
  them; a probe started another way is reported to its Driver with its PID in the verdict note, and
  the Verifier never stops a process by name or pattern (section 3).
- Q16 The Verifier's stop reduces the held-folder case and does not close it (a Coder's or
  Inspector's probe can still hold a `.venv`) (Goal; section 3).
- Q17 One CR, no split. A second cleanup run prints `already gone` for each merged CR. `agents set
  stack -` cleans only when every CR has ended, the batch is not paused and `end_blockers` are met;
  it does not pause and prints no retro line (section 1).

## Out of scope

- A `--force` removal, ever; stopping or killing a process; a holder-killing or holder-naming
  helper in the CLI.
- Cleaning a cancelled, abandoned, dropped, trashed or moved-out CR (they keep their worktrees for
  `close`, as `topics/cleanup.md` says), or a batch's non-merged CRs.
- A re-run of the cleanup on an already paused batch (`pause` still refuses `already paused`; what a
  paused batch kept is removed by hand or at `close`).
- Pausing from `agents set stack -`, and a retro `next:` line from `pause` or from it.
- Clearing the agent of a release CR at `handback released`, of a merged CR not handed back, of a CR
  ended any other way, or on any `agents set <cr> -` route: unchanged.
- The Verifier's other cards and rows; the other workers' (Coder, Inspector, Investigator) start of
  background apps; a `TaskStop` for the Copilot Verifier.
- A new CLI command, a change to the `name-env-holders` row, and any change to `close`.

## Evidence

All on a prepared stack batch (`tests/stack_world.py`, `tests/test_batch_end.py`'s `started`
helper), parametrized, in-process, a few cases:

1. Stack batch, stack agent recorded, every CR's last `order merged` run: the output has `not
   paused: stack driver ...` and no CR is cleaned. Then `agents set stack - --epoch 1`: the
   `cleanup: <cr> worktree ... and branch ... removed` line for each merged CR, no `still held` line,
   the worktrees and branches gone, the batch still running (not paused), no retro `next:` line.
   Then `pause --epoch 1`: `cleanup: <cr> worktree and branch already gone` for each merged CR, then
   `paused ...` (Q7, Q17).
2. `pause --epoch 1` on a prepared batch whose CRs are all merged but not yet cleaned (record written
   directly, so no end-of-batch trigger fired): the `cleanup:` lines print before `paused ...`, the
   worktrees and branches are gone, the batch is paused, no retro line. The cleanup runs outside the
   batch lock and the refusals are re-checked after it (Q12): a case where an order is added
   between the two checks refuses with the refusal's text and does not lose the cleanup lines.
3. `pause --epoch 1` refused (a CR not merged, an order pending, a stack driver recorded): nothing
   is cleaned, no `cleanup:` line.
4. `order merged` on a handed-back change CR with an agent recorded: the record's `agent` is cleared
   and an `agent` event with no agent is logged; `activity` and `cost` on the batch still show who
   ran the CR (the event with no id is ignored, Q10). On a change CR not handed back (its lease not
   ended) the agent stays and the cleanup keeps it with `kept: agent ... still held`; on a release
   CR (its `order merged`) the agent stays (Q3, Q11).
5. The rails hold: a merged CR with a dirty worktree is kept with `not removed:` and git's text, and
   the others are removed (the batch still pauses); on Windows a file held open in the worktree keeps
   it, the existing `test_a_worktree_with_a_file_held_open_is_kept_and_the_batch_is_paused`. The
   existing `test_a_merged_cr_whose_driver_is_still_held_is_kept_and_the_batch_is_paused` is
   rewritten: its change CR is no longer kept for an agent when it was handed back; a change CR not
   handed back and the release CR's `last` still are.
6. `agents set stack -` in a running batch with a CR not merged prints the same one line as today;
   so does it when `end_blockers` are not met (a pending order) and on a paused batch.
7. The card, wrappers and rows: `chantier brief verifier` on `t3code` prints the
   `stop-own-background-task` row with its means; `agents/verifier.md` lists `TaskStop`, the Copilot
   wrapper does not change, and the two wrappers' bodies stay identical; `tests/test_host_rows.py`
   passes on the three hosts; `tests/test_roles_data.py` and `just roles` pass; `verifier.md` names
   the row, the confirmation and the Driver report.
8. `just check` passes on Linux, macOS and Windows. The change is under the CLI's `src/`, so the
   Driver also runs `just eval-dry-run`, and the long gate `scenario` is owed (AGENTS.md).

## Questions for the Chief of Staff

None: every point is decided in `02-answers.md` (Q1 to Q17).
