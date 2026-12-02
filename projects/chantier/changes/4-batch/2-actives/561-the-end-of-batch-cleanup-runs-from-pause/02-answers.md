# Answers

Owner order (2026-12-02): « Corriges et refait un run. Il faut un support nickel de t3code ». Standing: no questions; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: the three points. The cleanup keeps its rails: no `--force`, a CR whose Driver has not ended or whose worktree is dirty is kept and named; nothing outside merged CRs of the batch.
- Q2 `pause` and `agents set stack -` call the same cleanup function as `order merged`; the batch's last CR ending is what triggers it, not pause alone.
- Q3 `order merged` clears the merged CR's recorded agent; a CR that is not merged is never cleared by it.
- Q4 A held `.venv` still stops the removal with the holder named; no process is stopped by chantier (floor 10).
- Q5 AGENTS.md's cleanup clause is updated to name `pause` and `agents set stack -` as callers.
- Q6 Tests: parametrized on a prepared stack batch.

Grilled enough: yes.
- Q7 (taken for the owner) `agents set stack -` runs only the cleanup, once every CR has ended; it does not pause and prints no retro line (`pause` stays the steering session's own act).
- Q8 (taken for the owner) `TaskStop` is added to the Verifier's tools in both hosts' wrappers (kept identical) and to `roles.yaml`'s rows for it; the claude-code row is reworded; T3 Code needs no wrapper change.
- Q9 (taken for the owner) The `not removed:` line carries git's text verbatim; `topics/cleanup.md` points the steering session at `host name-env-holders`; no new CLI code names a process.
- Q10 (taken for the owner) The Driver confirms with a test that `activity` and `cost` ignore an `agent` event with no id.
- Q11 (taken for the owner, from the critic) `order merged` clears a merged CR's agent only when the CR was handed back (its lease ended); otherwise the agent stays and the cleanup keeps the CR and names it (Q1's guard holds).
- Q12 `pause` follows `end_of_batch`'s order: check the blockers, clean outside the batch lock, re-check under the lock, then pause. Nothing is cleaned inside the lock.
- Q13 The holder of a worktree's `.venv` is named by `topics/cleanup.md` giving the same read inline for the worktree's path (the `name-env-holders` row stays as it is: it reads the plugin root's `.venv` only); no host file changes for it.
- Q14 The Copilot Verifier has no `TaskStop`: the change is the Claude wrapper and `roles.yaml` only; the Copilot row is reworded to name the Verifier and keeps `execute`. `test_roles_data.py` and `just roles` are in the evidence.
- Q15 A Verifier starts probes only as host background tasks, so `TaskStop` is the one way to stop them; a probe started another way is reported to its Driver with its PID in the verdict note, and the Verifier never stops a process by name or pattern.
- Q16 The Verifier's stop reduces the held-folder case and does not close it (a Coder's or Inspector's probe can still hold a `.venv`); the spec says so.
- Q17 One CR (no split). A second cleanup run (`agents set stack -` then `pause`) prints `already gone` for each merged CR. `agents set stack -` cleans only when every CR has ended, the batch is not paused and `end_blockers` are met; it does not pause and prints no retro line.
- Q-A13 (2026-12-02, Chief of Staff, for the owner) Round 4 granted for one scenario fix: order merged now clears a handed-back Driver's agent, so the scenario re-records agent-1 before its close --yes.
