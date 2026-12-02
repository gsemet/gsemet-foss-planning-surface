# Eval audit reads a T3 Code run right and runs without a venv rebuild

## Goal

Eval run 6 (real-foreman, T3 Code, 2026-12-02) failed 13 checks. Several are the kit's own
misreadings, not the run's faults, and a run that the audit misreads cannot count toward a release.
The owner's order (2026-12-02): « Corriges et refait un run. Il faut un support nickel de t3code ».
After this change the audit reads a T3 Code run and a native stack merge right, calls the CLI
without rebuilding the checkout's venv, accepts the brief line as the CLI prints it, and the
sandbox and runbooks carry what run 6 learned (a CI that can be started by hand, a stale uvx build,
the T3 Code budget). Everything is under `evals/` (the kit, the README, the RUNBOOKs, the sandbox).

This CR is a rework of the kit's readings, not a relaxation: a check that a run cannot satisfy
stays a FAIL. Only the readings named below change; no check is deleted, and the audit's other
checks and the scorecard rows keep their meaning (Q1, Q2).

## What changes, area by area

### 1. The agents the log records are found through T3 Code's store (`evals/kit/audit.py`, `T3Walk`)

The log's `agent` events (`agents set <cr> <id>`) record a task by its child thread id,
`thread:delegated-task:<key>`. The store's `subagent_id` for the same task is
`node:delegated-task:<key>` (`T3Store.task` and `children` return it as `Task.agent`). `T3Walk`
compares the two spellings as they are: `self.tied` holds the log's ids, `self.seen` holds the
store's, so `found` is 0 and the check "the N agents the batch's log records are found through T3
Code's store" fails, though the store holds every task (run 6: the transcripts were all read).

- `T3Walk` reads a task id by its `<key>` (the part after `delegated-task:`), whichever of the
  `thread:` and `node:` forms it is given. The comparisons in `read()` that tie the log to the
  store (`t.agent in self.tied` in the walk of a steering thread's children, `agent in self.seen`
  and `agent in natives` in the loop over `self.tied`, and the `found` count) use that key; the
  store's `T3Store.task(agent)`, which already finds a task by `subagent_id` or by
  `child_thread_id`, is unchanged and stays the way a task is found when no steering walk reached
  it (the file under `skills/` is not touched: this CR changes `evals/` only).
- An id that is neither form (a Claude session uuid, a native subagent id) keeps its own spelling:
  the `natives` comparison is unchanged.
- The "agent events that name no agent" are the `agents set <x> -` clears (`commands/agents.py`
  logs `agent=None` for them): they are not agents. `T3Walk.nameless` and its
  `not seen` line ("N `agent` events of the log name no agent") go; a cleared event is skipped
  and prints nothing. A named agent that the store does not hold stays a failed check.
- The `T3Walk` docstring and the audit's header text that describe the id (`audit.py` lines 40 to
  70) say that the log and the store spell a task's id differently and the audit reads the key.

### 2. J5 reads a native stack merge (`evals/kit/audit.py`, `sandbox_checks`, `forge_view`)

`sandbox_checks` fails a merged PR whose `baseRefName` is not the default branch ("merged into
<base>, not main"). On a native stack merged in one go, the forge records each PR below the top as
merged into the branch of the PR under it, while the commits reached `main` in one merge (run 4
finding 8, run 6).

- `forge_view` also reads `headRefName` (the `--json` fields of `gh pr view`).
- The decision of Q3 is the rule, and nothing looser: a merged PR whose base is not the default
  branch is right when its base is the `headRefName` of another PR of the same batch, that PR is
  merged too, and following the bases from PR to PR ends, through PRs of the batch only, on a PR
  merged into the default branch. A PR whose base is not the default branch and fails any of
  these (the PR it names is not of the batch, is not merged, the chain loops or does not reach the
  default branch) stays a FAIL with the problem as it is now, plus the reason.
- The check's text keeps `merged (if merged) into the default branch`; a PR accepted by the chain
  rule prints that it was merged in a stack merge through `<PR>`, so the report can say it.
- The decision of what proves "in one merge" is open question 1 below.

### 3. J14 reads the cleanup the CLI does (`evals/kit/audit.py`, `claude_checks`)

The check "the steering session removed the merged CRs' worktrees before the pause" looks for
`git worktree remove` in the steering transcripts (`GIT_WORKTREE_REMOVE`). AGENTS.md gives that
cleanup to the CLI (the end of a batch's last CR prints `cleanup: <CR> worktree and branch
removed`, `commands/endpause.py`), so a steering session that follows the cards never types it,
and the check fails on a right run.

- The check is the end state, and no transcript: for each CR of the batch with status `merged`,
  the worktree the record names (`worktree`) is gone, from `git worktree list` run in the
  workspace's main checkout, and its recorded branch is gone from `git branch --list`. A CR that
  `cleanup:` says was `kept` or `not removed` fails, naming it. A batch with no merged CR keeps
  the check unseen, as `seen=bool(merged)` does elsewhere in this function.
- The check keeps the id J14 and the words "the merged CRs' worktrees and branches are removed at
  the pause"; `GIT_WORKTREE_REMOVE` is deleted from the audit when nothing else uses it (a
  steering session that removes by hand is judged by the J22 rule that exists, not by this).
- The other J14 check (the steering session read the project's rules, `chantier rules`) is
  unchanged. `evals/SCORECARD.md` row J14 says "worktrees removed at the pause" instead of
  "removed before the pause" in its check column; its other columns are unchanged.

### 4. The audit's `## Cost` calls the CLI in-process (`evals/kit/audit.py`, `cost_run`; README, RUNBOOKs)

`cost_run` runs `uv run --locked --project <checkout> chantier cost …`. `--locked` makes uv
rebuild the checkout's venv, which fails (os error 32) when the venv's `chantier.exe` is held by
a running process: the audit then prints `not measured` for the spend and the steering share.

- `cost_run` calls the CLI's own entry point in the audit's process (`chantier.cli.main`, with
  `cost --batch <id> [flags]`, run from the workspace, its stdout and stderr captured, its exit
  code returned). No `uv run` is started. The audit already imports `chantier` on a T3 Code
  audit; it now imports it on every audit it prints a cost for, and a package that cannot be
  imported stops the audit with the cause (no fallback to another way of calling it: Q4, floor
  4). A failure keeps its exact text, as `cost_run` does now: no figure is made up.
- The command that starts the audit has the same fault, because `uv run --locked` is the one
  that rebuilds the venv. The audit command becomes `uv run --no-sync --project <this checkout>
  python evals/kit/audit.py <workspace> [--sandbox]` in `evals/README.md` (the two blocks and the
  prose that names `uv run --locked`; "$CHANTIER" there too), in
  `evals/real-foreman/RUNBOOK.md`, `evals/real-direct/RUNBOOK.md`, `evals/full/RUNBOOK.md` and
  `evals/claude-planted/RUNBOOK.md`, and in the audit's own usage lines (`audit.py` header and the
  `SystemExit` text of `load_t3_agents`). A checkout whose venv is not synced makes
  `--no-sync` fail with uv's own text: the runbooks say to sync it once before the run, as the
  setup step does (`uv sync --locked`, with the CLI's launcher in the dev mode: AGENTS.md says
  when). Question 2 asks whether the CoS wants this wider reading.
- `$CHANTIER` in the README's operator paragraph and in the staged campaign's steps (README lines
  203 and 390), and the line `setup.py` prints (`CHANTIER = uv run --locked --project …`),
  become `uv run --no-sync --project "<this checkout>" chantier`, for the same reason: the
  operator's own CLI calls hit the same os error 32. `dry_run.py` calls the audit and the CLI as
  the runbooks do, so its lines (`audit_t3`, line 2062, and the case summary at 2167) follow.

### 5. J1 accepts the brief line with or without its final period (`evals/kit/audit.py`)

J1 requires `-<role>.md whole, first.` in the agent's prompt. A T3 Code task's first prompt may
end `whole, first` with no period (the host's prefix and trimming). The check accepts the line
either way: `-<role>.md whole, first` followed by a period or the end of the line. The check's
other half (`/chantier/briefs/` in the prompt) is unchanged. The audit's header text that quotes
the line (`audit.py` line 44) says "with or without the final period".

### 6. The sandbox's `ci` workflow can be started by hand (`evals/kit/sandbox/.github/workflows/ci.yml`)

On run 6 a PR head had no check after a GitHub Actions incident, and nothing in the kit could
start one. `ci.yml` gets a `workflow_dispatch:` trigger next to `push` and `pull_request`.

- The change is a change of `kit/sandbox/`, so the sandbox's recorded base moves: the PR runs
  `uv run --no-project python evals/kit/sandbox.py build --record` and commits the new
  `evals/kit/sandbox.json` (or `just check` is red, as the README says). The maintainer's
  sandbox repository is brought to that base by `sandbox.py reset --yes`, the existing path and
  the owner's yes, never by an edit on the forge (Q6). The report of the run that follows says
  the base it started from.
- `evals/README.md` "The sandbox" says: a run can be started on a head that has no check with the
  workflow's `workflow_dispatch` (`gh workflow run ci --ref <the PR's head branch>`, by the
  operator, only on a PR of the run's prefix), recorded as a finding; the operator never edits a
  PR's head to make a check appear. `sandbox.py merge` still refuses a PR whose checks are not
  green, and a check that never appeared stays refused: the dispatch is how a missing check is
  made, not a way past a red one.
- `dry_run.py` carries the case that proves the workflow file holds the trigger (a structure
  need on the built sandbox), so the base's change is checked.

### 7. The setup step names the stale uvx build (`evals/real-foreman/RUNBOOK.md`, README, `evals/kit/setup.py`)

uvx caches the checkout's plugin-mode build by version (AGENTS.md): after a code change with no
version bump, the cached build is the old one, and the operator's first CLI call fails with
`unknown field commands` (run 6).

- The runbooks' setup text (`real-foreman`, and the README's setup paragraph, which `real-direct`,
  `full` and `claude-planted` read) says that, before the operator starts, the Chief of Staff
  refreshes the build of the checkout under test, and how: `uvx --refresh --from <this checkout>
  chantier --version` run from the workspace (uv's own `--refresh`, the cache of this build
  only), which prints the version and the commit it ran; the setup output's `chantier` line
  (version, commit, `dirty tree`) is compared with it, and a difference stops the run before the
  operator starts. The step touches no file of the main checkout (floor of the evals: the main
  checkout does not change during an eval).
- `setup.py` prints one line after its `chantier` line, naming that command with the checkout's
  path filled in, in the platform's spelling, next to the `CHANTIER =` line. It prints it; it does
  not run it.
- Question 3 asks about the exact refresh command.

### 8. The T3 Code budget of the real-foreman runbook (`evals/real-foreman/RUNBOOK.md`, `setup.py`)

Run 6 needed $30 for 5 CRs (run 4: $9.88). On T3 Code the opening budget of the real-foreman
campaign is $30 (Q5); the row `Open` and the row `Cost and time` of the runbook's table say so,
with the two runs' figures (run 4 on Claude Desktop, run 6 on T3 Code: the report's number is
filled by the PR that writes the report of run 6, not guessed here).

- The campaign's budget depends on the host: Claude Desktop stays at $20 and its one raise to
  `$30`; T3 Code opens at `$30` and its one raise is the opening × 1.5 rounded up, `$45`, as the
  README's "A `budget:` ask" paragraph already computes it. `setup.py`'s `QUICK` batches take the
  host's budget (`--budget 20` or `--budget 30`) in the `open` line it prints, and the runbook's
  step 3 of "The user's turns" and the README paragraph say the T3 Code figures.
- The other campaigns' budgets are unchanged (Q5): `real-direct` keeps its line, `full`, `copilot`
  and `claude-planted` too.

## Decisions of `02-answers.md`

- Q1 Scope: exactly the 8 points of the intent, nothing else; the audit's other checks and the
  scorecard rows keep their meaning. Followed: nothing outside the 8 areas above is touched, and
  the scorecard changes only J14's check column.
- Q2 A check that a run cannot satisfy stays a FAIL; nothing is relaxed except the J1 final
  period, J5 stack merges, J14's reader and the two id readings named. No check is deleted.
  Followed: area 1 keeps a named-but-missing agent a FAIL; area 2 keeps every non-chain base a
  FAIL; area 3 keeps a kept or not-removed worktree a FAIL.
- Q3 Stack-merge rule (J5): a merged PR is right when its base is the head branch of another PR
  of the batch, that PR is merged too, and the chain ends on the default branch in one merge
  commit set; anything else stays a FAIL. Area 2, with what proves "one merge" in question 1.
- Q4 Audit cost call: in-process import of chantier (the audit already imports it), falling back
  to nothing (no fallback: a CLI that cannot run is a stop). Area 4.
- Q5 T3 opening budget $30 in the real-foreman runbook table; other campaigns' budgets
  unchanged. Area 8.
- Q6 The sandbox repository's workflow file is changed by the eval kit's reset/setup path only,
  never by hand on the forge. Area 6: `kit/sandbox/` edited, `build --record`, `reset --yes`.
- Q7 Tests: `just eval-dry-run` and a few parametrized tests on the new readers. See the
  evidence.

## Out of scope

- The CLI and its T3 Code reader under `skills/` (`t3code.py`): not changed; the id key is read in
  the audit.
- Any other check of the audit, any scorecard row but J14's check column, the judge, the sandbox's
  code (`shelf`) and the frozen CRs.
- Deleting a check, relaxing a check beyond the five readings named, or counting a failed run.
- A new CLI command, a launcher change, a change of the plugin's cards or hosts rows.
- Run 6's report and its PR 536, and the next run itself: the owner's order is to run again after
  this CR is merged; the run is a separate action, on its own yes.
- Any edit of the maintainer's sandbox repository on the forge except `sandbox.py reset --yes`.

## Evidence that proves it

- `just eval-dry-run` passes at the head (it is owed: the change is under `evals/kit/`), with the
  `t3code-clean` case running the audit as the runbooks now write it
  (`uv run --no-sync --project`), green, with no `Not audited` and no failed check, and with:
  - the staged T3 store giving the log's `thread:delegated-task:<key>` ids and the store's
    `node:delegated-task:<key>` ids, as the real store does (run 6's store spells them so; the
    case's staged ids are changed to that spelling, so the case fails on the old reading);
  - `agents set <x> -` clears in the staged log, and no `name no agent` line in the output;
  - a staged stack merge (PRs 2 and 3 merged into the head branch of the PR under them, the
    bottom into `main`): `[J5]` PASS for each; and a negative case, a merged PR whose base is a
    branch of no batch PR: `FAIL [J5]`;
  - J14: the staged workspace's merged CRs have no worktree: PASS; one left in place: `FAIL [J14]`;
  - the `## Cost` section printing a figure with the venv's CLI executable held open (a test holds
    the file; the audit runs with `--no-sync`), and `not measured` only with a real cause text;
  - the brief line with and without its final period: `[J1]` PASS on both.
- A few parametrized tests (Q7) in the kit's own tests (the dry run's module, or `tests/` if the
  readers are importable there, as `just test` runs them) for the new readers: the task key of the
  two id spellings, the stack-chain rule (a chain, a broken chain, a loop, a base outside the
  batch), the J1 line with and without a period. They stay few, parametrized and fast (AGENTS.md
  limits for `just test`).
- `sandbox.py build` returns the recorded base after `--record` and `just check` is green with the
  workflow trigger in `ci.yml`; `just check` passes on Linux, macOS and Windows.
- The long gate `scenario` is not owed (a change to the eval kit alone needs none, AGENTS.md); the
  CI's checks on the PR cover `just check`.
- Reading the head's files, not a copy: the README, the four RUNBOOKs, `setup.py`'s printed lines
  and `SCORECARD.md` row J14 agree with `audit.py`, and a grep of `evals/` for `uv run --locked
  --project` finds the dry run's and runbooks' audit and `$CHANTIER` lines changed, and only the
  recipes that run a repository's own `uv run --locked pytest` left.

## Questions for the Chief of Staff

1. What proves "one merge" in J5 (Q3)? The record has the forge's `mergedAt` of each PR and the
   log's `order merged` events. Proposal: every PR of the chain has the same `mergedAt`
   to the second, and the chain's bottom PR's merge commit is on the default branch; if the forge
   gives different seconds for one native stack merge, the proposal is wrong. The facts needed:
   run 4's and run 6's `mergedAt` for their stack merges (the run 4 report quotes the forge time
   19:06:40 for all). Decide before the Driver codes it.
2. Does the audit's own start command also move to `uv run --no-sync --project` (area 4)? The
   intent says only that "the audit command in the README and the RUNBOOKs says so" for the cost
   call, and that a venv rebuild fails while `chantier.exe` is held. I read it as the audit
   command too, since `uv run --locked` is the rebuild itself, but `--no-sync` needs a synced
   venv and fails with uv's text on a fresh checkout; the answers do not say whether that is
   accepted, or whether the CLI called by the operator (`$CHANTIER`) moves with it.
3. What is the exact command that refreshes the stale uvx build (area 7)? I propose `uvx
   --refresh --from <this checkout> chantier --version`, which I have not run here (AGENTS.md
   says the plugin-mode build is cached by version and changes at each bump; the way to force it
   without a bump is a fact for the Driver to prove on a real uv before the runbook states it).
   Say if a different command is wanted, or if the runbook should say "bump the version in a
   worktree" instead.
4. T3 Code's raise (area 8): the README computes the one raise as the opening × 1.5 rounded up,
   so $45 on T3 Code. Q5 says only the opening ($30). Keep the formula, or name another raise?
5. Is a checked-in `workflow_dispatch` plus the operator's `gh workflow run ci` the whole of what
   run 6's incident asks for (area 6)? The operator running `gh workflow run` is a write on the
   forge's PR head branch (a run, no commit); the runbooks' "only the sandbox and the run's PRs"
   covers it, but the dispatch needs a head branch, not a PR, so a stack's PRs need one per head.
