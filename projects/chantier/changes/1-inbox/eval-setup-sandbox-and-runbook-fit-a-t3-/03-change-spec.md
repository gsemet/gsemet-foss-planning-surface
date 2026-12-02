# Eval setup, sandbox and runbooks fit a T3 Code run

## Goal

Eval run 6 (T3 Code, 2026-12-02, report PR 536) showed four places where the eval kit does not
fit a T3 Code run. The owner's order (2026-12-02): "Corriges et refait un run. Il faut un
support nickel de t3code". This CR fixes the four, so the next T3 Code run starts, runs, is
audited and is priced with no step the operator must improvise:

1. The audit's `## Cost` section and its start command no longer go through `uv run --locked`,
   which tries to rebuild the checkout's venv and fails (os error 32) when the venv's
   `chantier.exe` is held.
2. The sandbox's `ci` workflow can be started by hand, for a PR head that GitHub Actions never
   gave a check (the incident of run 6).
3. Setup refreshes uvx's cached build of this checkout, so a code change with no version bump
   does not give `unknown field commands` at the operator's start.
4. The T3 Code budget in the quick campaigns' runbook text is the one run 6 proved: opening
   $30, one raise to $45.

This CR is the second half of `eval-audit-reads-a-t3-code-run-right-and` (CR-557), split after
its spec-critic. That CR keeps the audit's readers (store ids, J5, J14, J1); none of them is
touched here (Q1). The CR changes the kit (`evals/kit/`), the eval READMEs and runbooks
(`evals/`) and the sandbox project the kit builds (`evals/kit/sandbox/`). It changes no role
card, no CLI source under `skills/chantier/scripts/cli/src/` and no version.

## What changes

### 1. The audit's `## Cost` section and its start command (Q2, Q3)

**`evals/kit/audit.py`, `cost_run`** (today `subprocess.run(["uv", "run", "--locked",
"--project", ROOT, "chantier", "cost", "--batch", batch, *flags], cwd=ws, …)`). It calls the
CLI as a child process of the audit's own interpreter:

```
[sys.executable, "-m", "chantier", "cost", "--batch", <batch>, *flags]   # cwd = the workspace
```

No `uv`, so no rebuild of the venv and no `chantier.exe` involved; no state shared with the
audit but the environment the audit was started in. `cost_run` keeps its contract: a failure
(non-zero exit, `OSError`, timeout) keeps its exact text (stderr then stdout, or the exception's
text) and `real_cost` prints `not measured (<first line>)`; no figure is made up. The 300 s
timeout is kept.

The path covers a batch recorded on T3 Code or on Claude Desktop. A batch recorded on Copilot
keeps today's path for cost: its audit starts with `uv run --no-project`, which has no
`chantier` package, so `python -m chantier` fails with its own message and the line reads
`not measured (…)` (see the question 1 below on this reading). No host branch is added to the
code for it.

The module docstring (lines 4 to 10) and the message of `load_t3_agents`' `ImportError` (the
line that names `uv run --locked --project …`, near `audit.py:596`) name the new command.

**The start command, everywhere it is written** (`evals/README.md` "The audit" step of the
sandbox campaign and the `kit/audit.py` table row; `evals/real-foreman/RUNBOOK.md` "Audit and
report"; `evals/real-direct/RUNBOOK.md` "Audit and report"; `evals/full/RUNBOOK.md` end of
batch 2; `evals/claude-planted/RUNBOOK.md` table row "Audit"; the docstring of `audit.py`): two
commands, in this order, replacing `uv run --locked --project <this checkout> python
evals/kit/audit.py …`:

```bash
uv sync --locked --check --project <this checkout>
uv run --no-sync --project <this checkout> python evals/kit/audit.py <workspace> --sandbox
```

The first must exit 0. A non-zero exit means the checkout's venv is outdated: it is a stop, and
the operator says so (the report's note names the exit and the text uv printed). Who syncs, and
when, is left to AGENTS.md's rule (the launcher's `--sync` at the moments the cards name). The
README and the runbooks never say "sync it once before the run".

Other kit recipe lines are read and left alone unless they say `uv run --locked --project`
(Q7). Those that do, and change to `uv run --no-sync --project <checkout>`:

- `evals/kit/setup.py`, the summary's `CHANTIER = uv run --locked --project "<ROOT>" chantier`
  line (near `setup.py:477`), the operator's own CLI call: it hits the same rebuild and the
  same lock;
- `evals/kit/setup.py`, its own `chantier init` call in the workspace (near `setup.py:449`):
  `uv run --no-sync --project <ROOT> chantier init`.

`quiz.py`, `judge.py`, `dry_run.py`'s docstring and the `just` recipes keep `uv run --locked
python …` (no `--project`): not touched.

The README's and the runbooks' other words on the audit ("in the root project's
environment", "on the machine that holds the run's T3 Code threads") stay; only the command
changes.

### 2. The sandbox's `ci` workflow gets a `workflow_dispatch` trigger (Q6)

**`evals/kit/sandbox/.github/workflows/ci.yml`**: the `on:` block gains `workflow_dispatch:`
next to `push` (branch `main`) and `pull_request`. Nothing else of the file changes.

**`evals/kit/sandbox.json`**: its `base` is the SHA-1 `sandbox.py build` computes from
`evals/kit/sandbox/`; a changed `ci.yml` changes it. The CR's PR carries the new base, written
by `uv run --no-project python evals/kit/sandbox.py build --record` (never by hand). `build`
with no `--record` then prints no mismatch.

**The sandbox repository itself** takes the new base through `sandbox.py reset --yes`, on the
owner's yes. The owner's order of this run ("Corriges et refait un run") covers the reset. Its
plan is read first, as the README already says, and it runs only on the sandbox the first line
names. The Driver does not run it without that yes (see question 2 on when it runs).

**Operator's rule** (README "A sandbox campaign" and the three runbooks that merge on the
sandbox, `full`, `real-foreman` and `real-direct`): for a PR head that has no check after 5
minutes, the operator runs, once per head:

```bash
gh workflow run ci --ref <head branch>
```

Sandbox only, never on chantier's own repository; the report records each dispatch as a
finding (head, time, result). The README also says: a head branch cut from a base older than
the new `ci.yml` has no `workflow_dispatch` trigger, so after this CR the operator resets first
(`sandbox.py reset`, its plan read, then `--yes`) before setting up a run.

**What the dispatch must prove** (the Driver's proof, below): a dispatched run's check appears
in the PR head's `statusCheckRollup` that `sandbox.py merge_refusal` and `checks_pending` read,
so `sandbox.py merge` accepts the PR when it is green. If it does not appear there, the CR
stops and says so; the CR then changes nothing in `sandbox.py`.

**CI job added or changed (the sandbox's `ci`).** Its environment is the sandbox repository's
GitHub Actions on `ubuntu-latest`, with `astral-sh/setup-uv@v6` (cache on) and the job's one
command `uv run --locked pytest -q`. What the local machine has and the job does not: the
operator's Windows `uv` cache and venv, the network state of the machine, `gh`'s login. What
only the first real run can prove: that `gh workflow run ci --ref <branch>` finds the workflow
(GitHub lists a dispatch trigger only from the default branch's file, so the sandbox's `main`
must carry it, hence the reset), that the run is bound to the head's SHA and shows in its
rollup, and that the token's `workflow` scope (already needed by `sandbox.py`'s precondition)
suffices for `gh workflow run`.

### 3. The stale uvx build (Q4)

uvx caches the checkout's build by version, so a code change with no version bump gives
`unknown field commands` at the operator's start. **`evals/kit/setup.py`** runs, once per
setup and before it creates anything, the checkout's refresh:

```bash
uvx --refresh --from <ROOT> chantier --version
```

`<ROOT>` is the checkout (the plugin's root, where `pyproject.toml` is, as `chantier_state`
reads it). It runs from a neutral folder, never changes a file of the main checkout (uvx's
cache is outside it) and prints nothing but its own line: setup prints
`uvx build  refreshed (chantier <version>)` among the summary lines (before the `CHANTIER =`
line). A non-zero exit stops setup with uvx's text, no workspace created (setup's existing
cleanup rule), nothing retried.

The README (the step list before the setup step, and the `kit/setup.py` row) and the three
sandbox runbooks' "Setup" row say that setup refreshes the uvx build. They do not claim that a
stale build can be detected by comparing a printed line with the setup line: both print the
same version. The first CLI call that fails with `unknown field commands` stops the run, as
today.

**The Driver proves on this machine** that the refresh works: in its own worktree (never the
main checkout; no file of it touched), with a code change that does not bump the version, it
runs `uvx --from <worktree> chantier <a read-only call whose output the change alters>` (old
build served), then `uvx --refresh --from <worktree> chantier --version`, then the same call
again (new build served). The three outputs go in the PR's Deliverables. If the second call
still shows the old build, the CR stops and says so.

### 4. The T3 Code budget in the quick campaigns' text (Q5)

Run 6 needed $30 for five CRs; run 4 spent $9.88. On T3 Code the quick campaigns' rule becomes:
opening budget $30, one raise to $45 on the first `budget:` ask (`$CHANTIER order budget
--note 45`), a second ask drops the CR that asked to the trash (`order drop CR-<n> --note
trash`), and the run is then incomplete, as on the other hosts. Other hosts' figures
($20, $30, then the trash; `full`'s $40, $15, $60, $23) are unchanged.

- **`evals/README.md`**, "A `budget:` ask" (lines near 251 to 258): the sentence "For a quick
  campaign that is an opening budget of $20, one raise to $30, then the trash" gets the T3 Code
  figures beside it ("on T3 Code, $30, one raise to $45, then the trash"). The rule that the
  raise is the opening budget × 1.5, rounded up to whole dollars, is kept (30 × 1.5 = 45).
- **`evals/real-foreman/RUNBOOK.md`**: the table's rows "Open" (`--budget 20`) and "Cost and
  time" (the budget caps the cost at $20) and the "A question, a stuck CR or a `budget:` ask"
  step (raise to `$30`) each name the T3 Code figure next to the existing one, with run 6's
  and run 4's costs as the reason on the "Cost and time" row.
- **`evals/kit/setup.py`**: the `open` line it prints for `real-foreman` on `--host t3code`
  carries `--budget 30` (today `open_lines` reads `batch["budget"]`, 20, from the campaign
  spec); on `claude` it stays `--budget 20`. This keeps the runbook's "setup prints it" true.
  See question 3 for `real-direct`.

## Decisions of the grill, one by one

- **Q1, scope.** Exactly the four points above; the audit's readers are CR-557's.
- **Q2, cost call.** `sys.executable -m chantier cost` as a child process from the workspace;
  Copilot keeps today's path; this CR changes the T3 Code and Claude Desktop path only (point 1).
- **Q3, start command.** `uv run --no-sync --project <checkout> python evals/kit/audit.py …`
  after `uv sync --locked --check --project <checkout>` (exit 0); an outdated venv is a stop,
  said so; who syncs is left to AGENTS.md; no "sync it once before the run" (point 1).
- **Q4, stale uvx build.** Setup runs `uvx --refresh --from <checkout> chantier --version`,
  never touching the main checkout; the Driver proves on this machine that it refreshes, else
  the CR stops and says so; the runbook does not claim to detect a stale build by comparing
  printed lines; `unknown field commands` at the first CLI call stops the run (point 3).
- **Q5, budget.** T3 Code: opening $30, one raise to $45 on the first `budget:` ask, a second
  drops the CR; in the real-foreman runbook table and the README's quick-campaign sentence;
  other hosts unchanged (point 4).
- **Q6, sandbox.** `workflow_dispatch` on `ci`; `gh workflow run ci --ref <head branch>` once per
  head with no check after 5 minutes, sandbox only; `build --record` and `reset --yes` on the
  owner's yes (covered by this run's order); the Driver proves on the sandbox that a dispatched
  run shows in the `statusCheckRollup` that `merge_refusal` reads, else the CR stops and says
  so; a head cut from an older base has no trigger, the runbook says to reset first (point 2).
- **Q7, overlaps.** `2-backlog/P1/evals-rework` and `415-eval-operator-from-phone` touch the
  same README, RUNBOOK and `setup.py` lines: this CR's lines win, those items rebase after.
  The kit's other recipe lines (`quiz.py`, `judge.py`, `dry_run.py`) are read and left alone
  unless they say `uv run --locked --project`.
- **Q8, tests.** `just eval-dry-run`, and a few parametrized tests in the kit's own style; the
  dry-run case that holds the venv's executable open runs the audit with `--no-sync` in an
  environment the case stages itself.

## Evidence

`just eval-dry-run` is owed (a change under `evals/kit/`, AGENTS.md); `just check` before the
first push, at the rebased head. Nothing here touches the CLI's `src/`, the cards, `hooks/` or
`types/`, so `just scenario` and `just mod` are not owed by this CR's files; a docs-and-kit-only
PR owes no long gate. The Driver's own proofs on this machine and on the real sandbox (below)
go in the PR's Deliverables.

**In `dry_run.py`** (the kit's own case style; each check reads the shipped file at the head
under test, not a copy):

- **A new case** (`audit-cost-no-uv`, listed in `CASES`, its docstring line added at the top
  of the file). It stages its own environment: a batch the audit's `--sandbox` path reads, a
  folder holding a staged "venv executable" that the case keeps open for the whole run (the
  held `chantier.exe` of run 6, as far as a platform lets a file be held), and a `uv` shim first
  on `PATH` that records any call and exits 1. It runs the audit as the runbooks now say:
  `[sys.executable, audit.py, …]` after a `uv sync --locked --check` that the case asserts
  exits 0 in the checkout, with `--no-sync` (as the case reaches it in-process, the audit is
  started in this process's interpreter, `audit_t3_process`'s way). It asserts: the `## Cost`
  section is printed with a figure (not `not measured`), the `uv` shim recorded no call, and a
  planted failure of the child (the staged environment lacking `chantier`) prints
  `not measured (…)` with the child's exact first line, and the exit code is the audit's own.
  On Linux a held file does not block uv, so the "no `uv` call" assertion is the guard that holds
  on every platform; the os error 32 itself is proved only by the Driver on this machine
  (below).
- **`audit_documented`** (`dry_run.py:2060`) runs the two documented commands (sync check, then
  `uv run --no-sync --project …`), and the `t3code-clean` return line (`dry_run.py:2167`) and
  case summary (line 38) name them; the case still finds every Driver task, scores green and
  prints no `Not audited`.
- **Setup cases** (`t3code-setup`, `case_setup_prompt` and the other cases that call
  `setup.sandbox_main`): they assert the new `uvx build  refreshed` line comes before the
  `CHANTIER =` line, that the `CHANTIER =` line reads `uv run --no-sync --project`, and, for
  `real-foreman --host t3code`, that the `open` line carries `--budget 30` (and `--budget 20`
  on `claude`). A failing refresh (a stub exiting non-zero) creates no workspace and no
  `.run.json`.
- **Sandbox checks** (one parametrized check): `evals/kit/sandbox/.github/workflows/ci.yml`
  holds `workflow_dispatch` under `on:`; `sandbox.py build` run in the checkout reports the
  SHA-1 equal to `sandbox.json`'s `base` (so a `ci.yml` change with no `--record` fails
  `just eval-dry-run`).
- **Text checks** (one parametrized check over the README and the runbooks, reading the files
  at the head): none still contains `uv run --locked --project <this checkout> python
  evals/kit/audit.py`; the four runbooks that name the audit contain
  `uv sync --locked --check --project <this checkout>` and `uv run --no-sync --project <this
  checkout> python evals/kit/audit.py`; the README and the real-foreman runbook name the
  T3 Code budget ($30, $45); the README and the sandbox runbooks name
  `gh workflow run ci --ref`.

**By the Driver, on this machine** (Windows; recorded in the PR's Deliverables, with the
commands and their output):

- the audit run as documented, on a batch whose venv `chantier.exe` is held open by another
  process, prints a `## Cost` figure (the figure itself is the proof; run 6's os error 32 does
  not appear);
- `uv sync --locked --check --project <checkout>` exits 0 on a synced checkout and non-zero on
  one the Driver makes outdated (a lock change in a scratch worktree), proving the flag
  combination exists in this machine's uv and the stop is real;
- the uvx refresh, three outputs as in point 3.

**By the Driver, on the real eval sandbox** (never chantier's own repository; the reset's plan
read first, `--yes` only on the owner's yes):

- `sandbox.py build` reports the recorded base; after the reset, `gh workflow run ci --ref
  <a PR head branch>` starts a run, which appears in `gh pr view <n> --json statusCheckRollup`
  of that PR, and `sandbox.py`'s `merge_refusal` and `checks_pending`, fed with that view,
  say the PR is mergeable once the run is green (the Driver feeds the view in-process and does
  not merge). If the check does not appear in the rollup, the CR stops and says so.

**Matrix.** Host:

| | Claude Desktop | T3 Code | Copilot |
| --- | --- | --- | --- |
| Audit's cost call | `python -m chantier cost` | `python -m chantier cost` | unchanged (`not measured` under `--no-project`) |
| Audit's start | sync check, `uv run --no-sync` | sync check, `uv run --no-sync` | unchanged |
| Quick campaigns' budget | $20, raise $30 | $30, raise $45 | $20, raise $30 |
| uvx refresh in setup | yes | yes | see question 4 |
| Sandbox `workflow_dispatch` | all sandbox campaigns | all sandbox campaigns | all sandbox campaigns |

## Out of scope

- The audit's readers (store ids, J5, J14, J1): CR-557.
- Any change to `chantier cost`, `chantier.costs.t3code`, the launcher or any CLI source.
- Any change to `sandbox.py`'s merge or reset code, to `merge_refusal` or `checks_pending`
  (unless the Driver's proof shows they need one, in which case the CR stops).
- A detection of a stale uvx build by comparing printed lines (Q4).
- A version bump, a release, a new host row.
- `2-backlog/P1/evals-rework` and `415-eval-operator-from-phone`: they rebase on this CR (Q7).
- The `full` campaign's budgets and the other hosts' budgets.
- `quiz.py`, `judge.py` and the `just` recipes' `uv run --locked python …` lines.

## Questions for the Chief of Staff

1. **Copilot's cost line.** Q2 says Copilot "keeps today's path (`not measured`/`uv run
   --no-project`)". Read here: the Copilot audit is started with `--no-project`, so `python -m
   chantier` cannot import the package and prints `not measured (…)`, with no host branch in the
   code. Is that the reading (a Copilot run's cost line is `not measured`), or must a batch
   recorded on Copilot keep calling the CLI through `uv run --locked --project` inside
   `cost_run` as it does today?
2. **When the sandbox reset runs.** The proof of point 2 needs `ci.yml` with its trigger on the
   sandbox's `main`, so the new base must be applied by `reset --yes` before the PR merges.
   Does the Driver ask for that yes at its proof (the sandbox then sits at an unmerged base
   until the PR lands), or does the Chief of Staff run the reset on the owner's order once the
   PR's `sandbox.json` is final? A reset ends any other run on the sandbox, so none can be
   running then.
3. **`real-direct` and the setup's printed budget.** The README's quick-campaign sentence covers
   `real-foreman` and `real-direct` alike, and `real-direct`'s runbook repeats `$20`/`$30` in its
   table and its `budget:` paragraph. Answer Q5 names only `real-foreman`'s runbook and the
   README. Default taken: `real-direct`'s two lines and its `open` line follow the README (T3
   Code: $30, raise $45), as one text must not contradict the other. Confirm, or restrict the
   change to `real-foreman`.
4. **Which setups run the uvx refresh, and in the dry run.** Q4 says "the setup step". Default
   taken: every `setup.py` campaign, before anything is created, since each starts the CLI
   through `uvx --from <checkout>`. In `just eval-dry-run` a real `uvx --refresh` needs uv's
   cache and network and runs once per setup case; the proposal is that the dry run stages a
   `uvx` shim on `PATH` (the cases already stage their own environment), and that the real call
   is proved only by the Driver's on-machine proof. Confirm both, or name the campaigns that
   skip it (`copilot`, `ticket-summary`).
