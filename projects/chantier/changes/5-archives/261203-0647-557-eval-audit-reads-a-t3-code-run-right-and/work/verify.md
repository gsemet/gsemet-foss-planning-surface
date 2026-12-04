# Verify CR-557 (PR 542)

Head: eaa0727c9aef87eb1a46e2f86454db1b06f40ec2

Judged at eaa0727c9aef87eb1a46e2f86454db1b06f40ec2 (`git rev-parse HEAD` in the CR's worktree, clean `git status --short`),
on Windows, `NO_COLOR` unset. Evidence: `verifier/evidence/`; the probe `verifier/probe_lines.py` only wraps the dry run's own
audit call and echoes the audit's lines (it changes no check). The user's home folder is scrubbed from the logs (`<user>`).

## 1. Dry-run cases at the head (eaa0727)
Command: `uv run --locked python evals/kit/dry_run.py --case <name>` (worktree at the head), then the probe for the lines.
- audit-stack-merge: `ok audit-stack-merge: ... 1 of 1 cases as expected` (evidence/dry-audit-stack-merge.log). Lines (evidence/lines-audit-stack-merge.log):
  - 4 s: `PASS [J5] CR-102 PR 5: ... in a stack merge through #4 (its chain's merges within 10 s)`, and `PASS [J5] CR-101 PR 4`.
  - base of no batch PR: `FAIL [J5] CR-102 PR 5: ... merged into nowhere, not main: its chain's base nowhere is the head branch of no PR of the batch`.
  - chain through a PR not merged: `FAIL [J5] ... #4 on its chain is not merged`.
  - 300 s apart: `FAIL [J5] ... its chain's merges are 300 s apart, more than the 10 s of one stack merge`.
- audit-cleanup: `ok audit-cleanup ...` (evidence/dry-audit-cleanup.log). Lines (evidence/lines-audit-cleanup.log):
  - clean end state: `PASS [J14] the merged CRs' worktrees and branches are removed at the pause`.
  - worktree put back: `FAIL [J14] ... CR-101 left its worktree <...>\ws.worktrees\batch-01-CR-101 and its branch chantier/batch-01/cr-101-delete-an-item`.
  - with `agent` held: same, `: its record still holds its Driver (agent thread:delegated-task:held), whose worktree the CLI keeps until the Driver has ended`.
- t3code-clean: `ok t3code-clean ...` (evidence/dry-t3code-clean.log). Lines (evidence/lines-t3code-clean.log), the documented run (`uv run --locked --project`), exit 0:
  - `PASS the 3 agents the batch's log records are found through T3 Code's store (3 found; 3 tasks walked, 2 of the provider's own subagents read)` (3 = the log's agent count, ids `thread:delegated-task:<key>` in the log, `node:` in the store; the case itself asserts the `thread:` spelling);
  - `name no agent in text: False`, `Not audited in text: False`;
  - `PASS [J1] f849bbe7-a is told to read its brief (...-cr-driver.md)` where the cr-driver's prompt has no final period (the case asserts it: `period != (role == "cr-driver")`), and the two release drivers' lines too;
  - negative: a task left out of the store gives `FAIL the agent thread:delegated-task:... is in T3 Code's store` and `FAIL the 3 agents ... are found ... (2 found ...)`.
Result: claim holds.

## 2. Tests, and the previous audit against the new readers
- `uv run --locked --group dev pytest -q -p no:xdist skills/chantier/scripts/cli/tests/test_eval_audit_readers.py` -> `21 passed in 0.26s` (evidence/pytest-readers.log).
- The base's `evals/kit/audit.py` (`git show 55ae4bba:evals/kit/audit.py`) put in a `git archive HEAD` copy under `work/scratch/headcopy` (not a worktree), the same three dry-run cases (evidence/OLD-dry-*.log):
  - t3code-clean: `FAIL t3code-clean: the audit ... exits 0 / exit 1`, with `FAIL the 3 agents the batch's log records are found through T3 Code's store (0 found; 3 tasks walked, ...)` and `FAIL [J1] 09527ecd-a is told to read its brief (...-cr-driver.md)` (the missing final period). So 0 found and J1 requiring the period are proven. Not shown by the log: a `name no agent` line (its tail holds only the FAIL lines), so that part stays argued, not run.
  - audit-stack-merge: `FAIL ... [J5] CR-102 PR 5: ... merged into chantier/batch-01/cr-101-delete-an-item, not main` (the old audit fails a native stack merge).
  - audit-cleanup: `FAIL ... the clean end state: [J14] PASS / no such line`; the old audit's J14 is `PASS [J14] the steering session removed the merged CRs' worktrees before the pause` (a typed `git worktree remove`), so this proves the reading changed, not a wrongly passed or failed end state.
So the PR body's UNVERIFIED mark on "the previous code fails them" is proven for t3code-clean (found count, J1) and stack-merge, and narrowed for cleanup (the old check reads another thing).
Result: claim holds (PR body's mark may be updated by the Driver).

## 3. J5 window is 10 s (owner's answer Q17, 02-answers.md line 24: "within 10 s ... Two merges minutes apart still FAIL. The audit's text states the 10 s window")
- audit.py header (lines 35-36): "the merges of that whole chain fall within 10 s of each other (`mergedAt`) ... merges more than 10 s apart ... stays a failed check"; check text: "(its chain's merges within 10 s)"; failure text "more than the 10 s of one stack merge".
- Probe `probe_lines.py <kit> spread 10 11` (evidence/lines-spread.log), same staging as the case: 10 s apart -> `PASS [J5] CR-102 PR 5: ... in a stack merge through #4 (its chain's merges within 10 s)`; 11 s -> `FAIL [J5] ... its chain's merges are 11 s apart, more than the 10 s of one stack merge`. The unit tests also hold `two-at-10s` and `11s-apart`.
Result: claim holds.

## 4. Files at the head
- `grep -n "GIT_WORKTREE_REMOVE\|nameless" evals/kit/audit.py` -> no output, exit 1.
- `grep -n "^| J14" evals/SCORECARD.md` -> `... | audit: `rules` read, worktrees removed at the pause |`.
- audit.py header describes the task key (`thread:delegated-task:<key>` / `node:delegated-task:<key>`, tied by the key, `agents set <x> -` skipped), the J1 line ("read with or without the final period ... `firstly` does not pass") and J14's end-state reading, as coded (`task_key`, `brief_line`, `cleanup_checks`).
- `git diff --stat origin/main...HEAD`: evals/SCORECARD.md, evals/kit/audit.py, evals/kit/dry_run.py, skills/chantier/scripts/cli/tests/test_eval_audit_readers.py only; `origin/main` (55ae4bba) is an ancestor of HEAD.
Result: claim holds.

## 5. Run 4's and run 6's forge facts
Not re-read on the forge by me (the sandbox's PRs were not queried). Confirmed to be what the CR's notes say: `log CR-557` has the Driver's note at 2026-12-02T19:24:34Z: "run 4 stack merge (sandbox PRs 17,18,19,21,20, forge): mergedAt 19:06:40, :41, :42, :43, :44Z ... Run 6 stack (PRs 29 and 28): 18:29:38Z and 18:29:39Z", and the same in the handback at 19:24:40Z. The PR body's figures (19:06:40Z to :44Z over 5 PRs, 18:29:38Z to :39Z over 2) match; taken from the notes, not independently checked against the forge.

## Gates
- Driver's `work/check.log`: `just check` pass (3461 passed, 39 skipped); `work/dry.log`: `just eval-dry-run` `dry run: 33 of 33 cases as expected` (the CR's notes, before first push, at eaa0727). I re-ran the three cases above and the new test file myself; I did not re-run the whole `just check` or `just eval-dry-run`.
- Long gate `scenario`: not owed (eval kit and a test only; AGENTS.md: a change to the eval kit alone needs none).

## 6. Posted description of PR 542 (description pass, judged at eaa0727c9aef87eb1a46e2f86454db1b06f40ec2)
Command: `gh pr view 542 --json body,headRefOid` -> headRefOid `eaa0727c9aef87eb1a46e2f86454db1b06f40ec2` (= Head). Judged against skills/chantier/references/pr-template.md's audit:
- Sections in order, Known gaps visible after Autonomous decisions, one Details fold holding Changes, Human decisions, Impacts, Test plan, Internal references; nothing after `</details>`; no Issues References (no `issue:` line); no archive named (archive: not in the PR).
- CR name only in Internal references; the body outside it names no CR, batch, round, role or planning path (the two earlier internal references in Known gaps are gone).
- Deliverables: table plus a mermaid flowchart; names (`task_key`, `stack_chain`, `STACK_WINDOW`, `forge_view`, `headRefName`, `cleanup_checks`, `brief_line`, `audit-stack-merge`, `audit-cleanup`, `t3code-clean`) found in the diff by grep; SCORECARD J14 row changed.
- Test plan: `pytest test_eval_audit_readers.py` -> `21 passed in 0.14s` (matches "21 parametrized cases"); SHAs named; Human decisions match 02-answers Q2, Q14, Q17.
Result: claim holds.

VERIFIED
