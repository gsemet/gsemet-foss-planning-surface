# CR-553 description pass

Head: 8a74b971e81b734c7c6433ba4d70b800b6f12614 (`gh pr view 535 --json headRefOid`; worktree `git rev-parse HEAD` the same).
Base: chantier/batch-33/cr-552-a-held-cr-reads-that-its-release-does-no = 022626fa0dae255a3346b16ed67932465bf08ce6.
Diff: `git diff --stat base..HEAD`: 18 files, one commit 8a74b971.

## Claims that hold (judged at 8a74b97)

- Title and Summary: match the diff (stack_due threshold, step_lines note, status_lines overdue/state, _grown judge item).
- Deliverables table: rows 1-2 unchanged rule (FORMING = 2, `needed` = 2 with none standing); row 3 base `stack_due` needed 2 while
  base `next_step` returned `take stack` for `stacked and waiting` (`git show 022626fa:.../stack_shape.py`); row 4 `unnoted`/`ready: <ids>`;
  row 5 `OVERDUE_MIN = 30`, format `stack overdue: {_named} ready since {local_hhmm}`; row 6 `_grown` in status/due.py. Carried from
  8a74b97 evidence (work/verifier/evidence/c1..c6) for the printed outputs.
- Mermaid: every edge is an import in the diff: stack_upkeep imports stacks (chain, forming, needed, stack_due, standing);
  stack_shape imports stacks (stack_due, standing); due.py imports grown, mergeable, step_lines; judge.py imports step_lines;
  batch_status.py imports status_lines. Function names in the nodes exist (`grep -n "^def "`).
- Impactful choices, Autonomous decisions (standing/needed stay in stacks.py; `_named` uses `shown_pr()` joined with ", "): in the code.
- Changes list: the 6 source files and 5 topics are the diff's; scenario README/run_scenario in the diff ("the scenario's stack section").
- Test plan: local gates: check-8a74b971.log ends `3498 passed, 39 skipped`; eval-dry-run-8a74b971.log ends `dry run: 31 of 31 cases as expected`.
  Review box: inspector approved at 022626fa (brief notes), the uncommitted round tree committed as 8a74b97. Long gate: brief's last
  gate log 20261202-191733.log `result: pass at 8a74b971...`. CI: `gh pr checks 535`: just check macos/ubuntu/windows pass,
  just eval-dry-run (ubuntu) pass, just scenario (ubuntu) pass.
- Internal references: only "CR-553 stack-upkeep"; no CR or batch id elsewhere in the body. Known gaps: three, true to the diff
  (no wake code; state_line is record-only, says so; no real Foreman run).

## Claim that fails

Blast radius: "The one visible behaviour change in a paused stack batch is that the shape line says `parallel until 2 ready with a
PR` where it said `take stack`." That is only the no-stack-standing case (evidence c7). With a stack standing and a ready CR with a
PR not stacked, the paused shape line also changes:
- base 022626fa `next_step` (`git show 022626fa:skills/chantier/scripts/cli/src/chantier/stack_shape.py`): `if stacked and waiting:
  return "take stack"` (no status check);
- head 8a74b97: `stack_due` is [] for a paused batch, then `if standing(b_data): return "take stack at the next ready CR or merge"`.
  In-process at head, CR-1 ready stacked + CR-2 ready with PR, status paused: `paused -> take stack at the next ready CR or merge`
  (running: `take stack`).
So in a paused stack batch the line changes in two cases, not one.

Fix: "In a paused stack batch the shape line no longer says `take stack`: it says `parallel until 2 ready with a PR` with no stack
standing, and `take stack at the next ready CR or merge` beside a standing stack."

Optional: the Test plan's first box lists the changed tests without `test_next_advice.py` (changed: STACK/LATER_STACK now carry the PRs).

NOT VERIFIED
