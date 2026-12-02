# Eval audit reads a T3 Code run, a stack merge and a cleanup right

## Goal

Eval run 6 (real-foreman, T3 Code, 2026-12-02) failed 13 checks. Several are the audit's own
misreadings, not the run's faults, and a run that the audit misreads cannot count toward a release.
The owner's order (2026-12-02): « Corriges et refait un run. Il faut un support nickel de t3code ».
After this change the audit reads a T3 Code run, a native stack merge and the CLI's own cleanup
right, and accepts the brief line with or without its final period.

This CR is the audit's readers only. The audit's start command and cost call, the sandbox's
`workflow_dispatch`, the stale uvx build and the T3 Code budget are another CR,
"eval-t3-setup-sandbox-and-runbook" (Q13); nothing of them is in this one. It is a rework of four
readings, not a relaxation: a check that a run cannot satisfy stays a FAIL, no check is deleted, and
the audit's other checks and the scorecard rows keep their meaning (Q1, Q2). Everything is under
`evals/` (the kit and the scorecard) and, for the tests, the CLI's own test folder.

## What changes, area by area

### 1. The agents the log records are found through T3 Code's store (`evals/kit/audit.py`, `T3Walk`)

The log's `agent` events (`agents set <cr> <id>`) record a task by its child thread id,
`thread:delegated-task:<key>`. The store's `subagent_id` for the same task is
`node:delegated-task:<key>` (`T3Store.task` and `children`, in
`skills/chantier/scripts/cli/src/chantier/costs/t3code.py`, return it as `Task.agent`). `T3Walk`
compares the two spellings as they are: `self.tied` holds the log's ids, `self.seen` holds the
store's, so `found` is 0 and the check "the N agents the batch's log records are found through T3
Code's store" fails, though the store holds every task (run 6: the transcripts were all read).

- One small function of `audit.py` reads a task id by its `<key>`, the part after
  `delegated-task:`, whichever of the `thread:` and `node:` forms it is given; an id with no
  `delegated-task:` in it (a Claude session uuid, a native subagent id) is its own key. The
  comparisons in `T3Walk.read()` and `T3Walk.task()` that tie the log to the store use it: `t.agent
  in self.tied` in the walk of a steering thread's children, `agent in self.seen` and `agent in
  natives` in the loop over `self.tied`, the `found` count, and `self.seen`, which holds keys.
  `natives` (the provider's own subagent ids) is compared as it is.
- `self.store.task(agent)`, which finds a task by `subagent_id` or by `child_thread_id`, is called
  with the id as the log spelled it, unchanged, and stays the way a task is found when no steering
  walk reached it. The file under `skills/` is not touched: this CR changes `evals/` only.
- The "agent events that name no agent" are the `agents set <x> -` clears (`commands/agents.py` logs
  `agent=None` for them): they are not agents. `T3Walk.nameless` and the `not seen` line ("N
  `agent` events of the log name no agent") go; a cleared event is skipped and prints nothing. A
  named agent that the store does not hold stays a failed check, as now.
- The `T3Walk` docstring and the audit's header text that describe the id (`audit.py`, the "T3
  Code" paragraph of the header) say that the log and the store spell a task's id differently and
  that the audit reads the key.

### 2. J5 reads a native stack merge (`evals/kit/audit.py`, `sandbox_checks`, `forge_view`)

`sandbox_checks` fails a merged PR whose `baseRefName` is not the default branch ("merged into
<base>, not main"). On a native stack merged in one go, the forge records each PR below the top as
merged into the branch of the PR under it, while the commits reached `main` in one merge (run 4
finding 8, run 6).

- `forge_view` also reads `headRefName` (the `--json` fields of `gh pr view`; the dry run's fake
  forge, `evals/kit/sandbox_forge.py`, already answers that field and `mergedAt`).
- The rule is Q3 and Q15, and nothing looser. For a merged PR whose base is not the default branch,
  the audit follows the bases: the base is the `headRefName` of another PR of the same batch, that
  PR is merged, and so on, through PRs of the batch only, down to a PR merged into the default
  branch. The PR is right when, on that whole chain (itself included), every PR is merged with the
  same `mergedAt` to the second, and the chain ends on the default branch. Each PR of a stack is
  checked on its own, so the whole stack is covered.
- Anything else stays a FAIL with the problem as it is now plus the reason: the base is no head
  branch of a PR of the batch, a PR of the chain is not merged, a `mergedAt` is missing or differs
  by a second, the chain loops, or it does not reach the default branch.
- The check's text keeps `merged (if merged) into the default branch`; a PR accepted by the chain
  rule prints that it was merged in a stack merge through `#<n>` (the PR under it), so the report
  can say it.
- The check of the facts comes first (Q8, Q15): before coding, the Driver reads run 4's and run 6's
  forge data of their stack merges (`gh pr view <n> --json mergedAt,baseRefName,headRefName` of
  their PRs, and the runs' reports that quote the forge time, run 4's 19:06:40 for all) and sees
  whether the `mergedAt` of one stack merge is the same to the second. If it is not, the Driver
  stops the CR and says so in the PR; J5 stays a FAIL for stack merges until the owner decides
  (Q15). The rule above is not coded around a different measure.

### 3. J14 reads the cleanup's end state (`evals/kit/audit.py`, `claude_checks`)

The check "the steering session removed the merged CRs' worktrees before the pause" looks for `git
worktree remove` in the steering transcripts (`GIT_WORKTREE_REMOVE`). AGENTS.md gives that cleanup
to the CLI (the end of a batch's last CR, `commands/endpause.py`), so a steering session that
follows the cards never types it, and the check fails on a right run.

- The check reads the end state only (Q14), and no transcript and no `cleanup:` line. For each CR
  of the batch with status `merged`, the worktree its record names (`worktree`) is gone, from `git
  worktree list --porcelain` run in the workspace's main checkout, and the path does not exist; and
  its recorded branch (`branch`) is gone from `git branch --list`. A CR with no `worktree` or no
  `branch` recorded has nothing to remove for that part. The workspace is the argument of the
  audit: the check moves to a function that takes it, as `fast_forward_checks(data, loaded, ws,
  check)` does, called next to it, or `claude_checks` gains the argument.
- A worktree or branch still there fails the check naming the CR and the reason. When the CR's
  record still holds its Driver (`agent` set), the reason says so (the CLI keeps a worktree whose
  Driver has not ended, `cleanup: <CR> kept: agent <id> still held`); otherwise it names the
  worktree or branch left. A batch with no merged CR keeps the check unseen, as `seen=bool(merged)`
  does elsewhere in this function.
- The check keeps the id J14 and says "the merged CRs' worktrees and branches are removed at the
  pause". `GIT_WORKTREE_REMOVE` is deleted from the audit when nothing else uses it (it is read at
  one place today); a steering session that removes by hand is judged by the J22 rule that exists,
  not by this.
- The other J14 check (the steering session read the project's rules, `chantier rules`) is
  unchanged. The `audit` column of `evals/SCORECARD.md` row J14 says "worktrees removed at the
  pause" instead of "worktrees removed before the pause"; its other columns are unchanged.

### 4. J1 accepts the brief line with or without its final period (`evals/kit/audit.py`)

J1 requires `-<role>.md whole, first.` in the agent's prompt (`claude_checks`, the check "is told to
read its brief"). A T3 Code task's first prompt may end `whole, first` with no period (the host's
prefix and trimming).

- The check accepts the line either way: `-<role>.md whole, first`, then a period, then a space or
  the end of the text, or the end of the text or a space with no period; `whole, firstly` or
  another continuation does not pass. The check's other half (`/chantier/briefs/` in the prompt) is
  unchanged. The CLI keeps printing the period (`brief`'s own line is not touched).
- The audit's header text that quotes the line (`…-<role>.md whole, first.`, in the header of
  `audit.py`) says "with or without the final period".

## Decisions of `02-answers.md`

- Q1 Scope: exactly the 8 points of the intent, nothing else; the audit's other checks and the
  scorecard rows keep their meaning. Narrowed by Q13 to points 1, 2, 3 and 5; followed: nothing
  outside the four areas above is touched, and the scorecard changes only J14's audit column.
- Q2 A check that a run cannot satisfy stays a FAIL; nothing is relaxed except the J1 final
  period, J5 stack merges, J14's reader and the two id readings named. No check is deleted.
  Followed: area 1 keeps a named-but-missing agent a FAIL; area 2 keeps every non-chain base a FAIL;
  area 3 keeps a kept or not-removed worktree a FAIL.
- Q3 Stack-merge rule (J5): a merged PR is right when its base is the head branch of another PR of
  the batch, that PR is merged too, and the chain ends on the default branch in one merge; anything
  else stays a FAIL. Area 2, with Q8 and Q15 for what proves "one merge".
- Q4 Audit cost call (in-process import of chantier), Q5 T3 opening budget $30, Q6 the sandbox
  workflow file changed by the kit's reset/setup path only, Q9 the audit's start command, Q10 the
  stale uvx refresh, Q11 the T3 budget and its one raise, Q12 `workflow_dispatch` and
  `gh workflow run ci`: moved to the new CR "eval-t3-setup-sandbox-and-runbook" with their points
  (Q13). Nothing of them is in this CR.
- Q7 Tests: `just eval-dry-run` and a few parametrized tests on the new readers. See the evidence.
- Q8 J5's proof of one stack merge: the PRs of the stack are merged with the same `mergedAt` to the
  second, and the chain ends on the default branch; the Driver checks it against run 4's and run 6's
  forge data and says in the PR if it does not hold. Area 2, as worded by Q15.
- Q13 The CR is split in two: this CR keeps the audit's readers, points 1 (store ids), 2 (J5), 3
  (J14) and 5 (J1 final period), with their dry-run cases and tests. The title and the goal say so.
- Q14 J14 reads the end state only: each merged CR's worktree and branch are gone; a `cleanup:`
  line is not read; a worktree kept because its Driver has not ended is a FAIL with the reason
  named. Area 3.
- Q15 If run 4's or run 6's forge data shows different `mergedAt` seconds within one stack merge,
  the Driver stops the CR and says so in the PR; J5 stays a FAIL for stack merges until the owner
  decides. The rule is Q8 with one wording: every PR of the stack is merged with the same `mergedAt`
  to the second, and the base chain of the last one ends on the default branch. Area 2.
- Q16 This CR's dry-run cases stage their own data; none depends on the checkout's venv. It overlaps
  `2-backlog/P1/evals-rework` and `415-eval-operator-from-phone` on `audit.py` only for the readers
  named here; this CR's lines win and those items rebase after. See the evidence, and out of scope.

## Out of scope

- The audit's start command, its `## Cost` section's call of the CLI, `$CHANTIER` in the README and
  the runbooks, the `uv run --locked` lines of `dry_run.py` and the runbooks, the sandbox's `ci`
  workflow, the stale uvx build and the T3 Code budget: the new CR "eval-t3-setup-sandbox-and-runbook"
  (Q13). `audit_documented` in `dry_run.py` keeps its `uv run --locked --project` call here.
- The CLI and its T3 Code reader under `skills/` (`costs/t3code.py`): not changed; the id key is
  read in the audit.
- Any other check of the audit, any scorecard row but J14's audit column, the judge, the sandbox's
  code and the frozen CRs.
- Deleting a check, relaxing a check beyond the four readings named, or counting a failed run.
- A new CLI command, a launcher change, a change of the plugin's cards or hosts rows.
- Run 6's report and its PR 536, and the next run itself: the owner's order is to run again after
  the work is merged; the run is a separate action, on its own yes.
- The other items that touch `audit.py` (`2-backlog/P1/evals-rework`, `415-eval-operator-from-phone`):
  they rebase on this CR where the lines overlap (Q16).

## Evidence that proves it

- `just eval-dry-run` passes at the head (it is owed: the change is under `evals/kit/`). The cases
  below stage their own data (a store, a forge state, a workspace with or without its worktrees) and
  run the audit in the interpreter that runs the dry run (`audit_t3_process`, as `t3code-force-push`
  does), so none depends on the checkout's venv (Q16):
  - `t3code-clean` stages the task ids as the real store spells them: the log records
    `thread:delegated-task:<key>` (what `start_driver` returns and `agents set` records), the store's
    `subagent_id` is `node:delegated-task:<key>` and its child thread `thread:delegated-task:<key>`
    (run 6's store spells them so; the staged ids change from `task-<hex>`, so the case fails on the
    old reading). The line "the N agents the batch's log records are found through T3 Code's store"
    is PASS with N found; the `agents set <x> -` clears the staged `take` already logs print no
    "name no agent" line. One staged task's first prompt ends `whole, first` with no period and its
    `[J1]` is PASS, the others keep the period and PASS. A named agent absent from the staged store
    still fails the found check.
  - a staged stack merge (PRs 2 and 3 merged into the head branch of the PR under them, the bottom
    into `main`, the same `mergedAt` to the second): `[J5]` PASS for each, the text saying a stack
    merge; and the negative cases, each `FAIL [J5]` with its reason: a merged PR whose base is a
    branch of no batch PR, a chain through a PR not merged, a chain whose `mergedAt` differs by a
    second.
  - J14: the staged workspace's merged CRs have no worktree and no branch: PASS; one worktree left in
    place: `FAIL [J14]` naming the CR and the worktree; a CR whose record still holds its `agent`:
    `FAIL [J14]` naming the Driver as the reason.
- A few parametrized tests (Q7), in a file of the CLI's own tests (`skills/chantier/scripts/cli/tests/`,
  which load a script of the kit by its path with `load_script` and skip when the kit is not part of
  the install, as `test_cli_units.py` does), on the readers `audit.py` exposes as functions: the task
  key of the two id spellings and of an id of neither form; the stack-chain rule (a chain, a broken
  chain, a loop, a base outside the batch, a chain whose `mergedAt` differs by a second, a missing
  `mergedAt`); the J1 brief line with the period, with none, at the end of the text, and with a
  continuation (`first.x`, `firstly`) that fails. They stay few, parametrized and fast (AGENTS.md
  limits for `just test`).
- The gate runs at the head: `just check` passes on Linux, macOS and Windows. The long gate
  `scenario` is not owed (a change to the eval kit alone needs none, AGENTS.md); the CI's checks on
  the PR cover `just check`.
- The Driver's check of the facts of area 2, in the PR: run 4's and run 6's stack-merge forge data
  and the `mergedAt` seconds read, or the stop of Q15.
- Reading the head's files, not a copy: `SCORECARD.md` row J14 agrees with `audit.py`'s check text,
  `audit.py`'s header describes the id key and the J1 line as the code reads them, and a grep of
  `audit.py` finds no `GIT_WORKTREE_REMOVE` and no `nameless`.

## Questions for the Chief of Staff

None. Every point is decided in `02-answers.md` (Q1 to Q16).
