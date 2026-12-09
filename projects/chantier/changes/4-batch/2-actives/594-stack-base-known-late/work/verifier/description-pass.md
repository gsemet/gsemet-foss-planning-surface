# CR-594 description pass

Head: a4b3388481960a92ef5f55206131c4626981ed3a (`git rev-parse HEAD` in the worktree; `gh pr view 603 --json headRefOid` gives the same)
Body read: `gh pr view 603 --json body`, at a4b3388. Checked against the audit in `references/pr-template.md` and `git diff --stat origin/main...HEAD` (14 files, +534 -46). The repository has no forge template of its own (no `pull_request_template.md` under the root, `docs/` or `.github/`), so this file's template applies.

1. English, written for an outside reader: pass. "worker" is a generic word. `[foreman→driver <cr>]` appears only as the literal line the CLI prints.
2. Sections: Issues References is left out, which is correct because the spec has no `issue:` line. **Known gaps reads "None."** The template says a section with nothing to say is left out ("no 'None'"). This is a wording fix and does not block.
3. Internal references: only under "Internal references" (CR-594 stack-base-known-late). Pass.
4. Ticket: no `issue:` line in the CR's files (`grep -n "^issue:"` printed nothing). Pass.
5. Deliverables, Changes and Impacts against the diff: pass.
   - `gate.py` prints `off_chain_now` at the start (in the log too) and at `_finish`.
   - `push.py` adds the line after `done`, only for the CR's own push (`args.unit is None`).
   - In `delivery.py`, `stack` returns `rebase_messages`.
   - `rebase_messages`, `chain_base_lines` and `NOT_PLACED` are in `chain_check.py`.
   - The cards are `cr-ship`, `retake-stack`, `stack-restack` and `topics.json`. The test files are `test_chain_lines.py` and `test_help_topics.py`.
   - The structural change has a visual (the mermaid chart).
   - Small imprecision: the printed line starts `send to the steering session: [foreman→driver <cr>] note rebase: stacked on <below>`, and the bullet drops that prefix. Not false, and not blocking.
6. Blast radius: grade 1, with what could break and how to roll back. Pass.
7. Decisions: Human decisions match `02-answers.md` (gate says it and runs; stack only; message printed at `stack <crs>`; "not placed yet"; rebase at the rebase step). Autonomous decisions are not contradicted by the notes. Pass.
8. Known gaps against the claims: no `**UNVERIFIED:**` claim. Every Test plan box matches the facts:
   - `just check` and `just eval-dry-run` passed before the first push at d8fba39.
   - The inspector approved at c839cba, carried over a clean rebase to a4b3388.
   - STATUS.md records `Verdict VERIFIED: a4b3388`.
   - CI: 9 checks pass at a4b3388.
   - The long gate passed at c839cba, carried.
   Pass.
9. Internal references is last and outside the fold. Pass.

No blocking finding.

VERIFIED
