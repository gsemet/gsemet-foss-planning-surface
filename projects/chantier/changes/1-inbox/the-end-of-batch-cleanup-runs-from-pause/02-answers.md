# Answers

Owner order (2026-12-02): « Corriges et refait un run. Il faut un support nickel de t3code ». Standing: no questions; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: the three points. The cleanup keeps its rails: no `--force`, a CR whose Driver has not ended or whose worktree is dirty is kept and named; nothing outside merged CRs of the batch.
- Q2 `pause` and `agents set stack -` call the same cleanup function as `order merged`; the batch's last CR ending is what triggers it, not pause alone.
- Q3 `order merged` clears the merged CR's recorded agent; a CR that is not merged is never cleared by it.
- Q4 A held `.venv` still stops the removal with the holder named; no process is stopped by chantier (floor 10).
- Q5 AGENTS.md's cleanup clause is updated to name `pause` and `agents set stack -` as callers.
- Q6 Tests: parametrized on a prepared stack batch.

Grilled enough: yes.
