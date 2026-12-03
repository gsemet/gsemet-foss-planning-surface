# Eval setup and runbooks fit a T3 Code run

## Goal

Eval run 6 (T3 Code, 2026-12-02, report PR 536) showed places where the eval kit does not fit a
T3 Code run. The owner's order (2026-12-02): "Corriges et refait un run. Il faut un support
nickel de t3code". This CR fixes three of them, so the next T3 Code run starts, is audited and
is priced with no step the operator must improvise:

1. The audit's `## Cost` section and its start command no longer go through `uv run --locked`,
   which tries to rebuild the checkout's venv and fails (os error 32) when the venv's
   `chantier.exe` is held.
2. Setup refreshes uvx's cached build of this checkout, so a code change with no version bump
   does not give `unknown field commands` at the operator's start.
3. The T3 Code budget in the campaigns' runbook text is the one run 6 proved: opening $30, one
   raise to $45.

A fourth place, the sandbox's `ci` workflow and a head that GitHub Actions never gave a check
(the incident of run 6), is not in this CR (Q13): it is its own inbox item. Here the runbooks
only say what the operator does about such a head: wait.

This CR is the second half of `eval-audit-reads-a-t3-code-run-right-and` (CR-557), split after
its spec-critic. That CR keeps the audit's readers (store ids, J5, J14, J1); none of them is
touched here (Q1). The CR changes the kit (`evals/kit/`) and the eval READMEs and runbooks
(`evals/`). It changes no role card, no CLI source under `skills/chantier/scripts/cli/src/`, no
file of `evals/kit/sandbox/`, no `sandbox.json` and no version.

## What changes

### 1. The audit's `## Cost` section and its start command (Q2, Q3, Q9, Q14)

**`evals/kit/audit.py`, `cost_run`** (today `subprocess.run(["uv", "run", "--locked",
"--project", ROOT, "chantier", "cost", "--batch", batch, *flags], cwd=ws, …)`, line 1080).
It takes the batch's recorded host (the audit reads it as `data["host"]`, line 1394, in the
scope that calls `real_cost`, line 1439; `real_cost` passes it on) and has one host branch:

```
claude, t3code:  [sys.executable, "-m", "chantier", "cost", "--batch", <batch>, *flags]   # cwd = the workspace
copilot:         ["uv", "run", "--locked", "--project", ROOT, "chantier", "cost", "--batch", <batch>, *flags]   # today's call, unchanged
```

The first form is a child process of the audit's own interpreter: no `uv`, so no rebuild of the
venv and no `chantier.exe` involved; no state shared with the audit but the environment it was
started in. The second is a batch recorded on Copilot, which keeps its exact call today: its
output and its `not measured (…)` text do not change (Q9). `cost_run` keeps its contract in
both: a failure (non-zero exit, `OSError`, timeout) keeps its exact text (stderr then stdout,
or the exception's text) and `real_cost` prints `not measured (<first line>)`; no figure is made
up. The 300 s timeout is kept.

The module docstring (lines 4 to 10) names the two new commands and keeps its sentence that a
batch run on Copilot keeps `uv run --no-project python evals/kit/audit.py …`; it does not say
that a Copilot audit has no `chantier` for its cost. The message of `load_t3_agents`'
`ImportError` (near `audit.py:596`, which names `uv run --locked --project …`) names the new
two-command start and still says `--no-project` is refused for a T3 Code batch; the comment
above it (line 592) no longer says that a Claude audit runs with no package.

**The start command, everywhere it is written** (`evals/README.md` "The audit" step of the
sandbox campaign (line 265), the staged campaign's audit step (line 402) and the `kit/audit.py`
table row (line 549); `evals/real-foreman/RUNBOOK.md` "Audit and report" (line 136);
`evals/real-direct/RUNBOOK.md` (line 95); `evals/full/RUNBOOK.md` end of batch 2 (line 120);
`evals/claude-planted/RUNBOOK.md` table row "Audit" (line 62); the docstring of `audit.py`):
two commands, in this order, replacing `uv run --locked --project <this checkout> python
evals/kit/audit.py …`:

```bash
uv sync --locked --check --project <this checkout>
uv run --no-sync --project <this checkout> python evals/kit/audit.py <workspace> --sandbox
```

The first must exit 0. A non-zero exit means the checkout's venv is outdated: it is a stop, and
the operator says so (the report's note names the exit and the text uv printed). Who syncs, and
when, is left to AGENTS.md's rule (the launcher's `--sync` at the moments the cards name). The
README and the runbooks never say "sync it once before the run" (Q3). `evals/copilot/RUNBOOK.md`
keeps its `--no-project` line.

Other kit recipe lines are read and left alone unless they say `uv run --locked --project`
(Q7). Those that do, and change to `uv run --no-sync --project <checkout>`:

- `evals/kit/setup.py`, the summary's `CHANTIER = uv run --locked --project "<ROOT>" chantier`
  line (line 477), the operator's own CLI call: it hits the same rebuild and the same lock; the
  `$CHANTIER` sentences of `evals/README.md` (lines 203 and 390) follow it;
- `evals/kit/setup.py`, its own `chantier init` call in the workspace (line 449):
  `uv run --no-sync --project <ROOT> chantier init`.

`quiz.py`, `judge.py`, `dry_run.py`'s docstring (but for its `t3code-clean` line, below) and the
`just` recipes keep `uv run --locked python …` (no `--project`): not touched.

The README's and the runbooks' other words on the audit ("in the root project's environment",
"on the machine that holds the run's T3 Code threads") stay; only the command changes.

### 2. The stale uvx build (Q4, Q12, Q16, Q17)

uvx caches the checkout's build by version, so a code change with no version bump gives
`unknown field commands` at the operator's start. **`evals/kit/setup.py`**'s `start` (line 203)
runs, once per setup, after the host and eval-root checks and before it calls `main` or
`sandbox_main` (so before anything is created), the checkout's refresh:

```bash
uvx --refresh --from <ROOT> chantier --version
```

`<ROOT>` is the checkout (the plugin's root, where `pyproject.toml` is, as `chantier_state`
reads it). It runs from a neutral folder, never changes a file of the main checkout (uvx's
cache is outside it) and prints nothing of its own to the operator but one line: `uvx build
refreshed (chantier <version>)`. It runs for every campaign except `copilot` and
`ticket-summary`, which call no `uvx`; it runs for `claude-planted` too, because Q12 says every
campaign, not because it is proved for that campaign (Q17: the Driver's proof below covers the
cache's behaviour only). For the four sandbox campaigns the line comes before the `CHANTIER =`
line `sandbox_main` prints; `claude-planted` has no `CHANTIER =` line, so its line stands alone
before that campaign's own summary. A non-zero exit stops setup with uvx's text, no workspace
created (setup's existing rule), nothing retried.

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

### 3. The T3 Code budget in the campaigns' text (Q5, Q11, Q15)

Run 6 needed $30 for five CRs; run 4 spent $9.88. On T3 Code the rule of `real-foreman` and
`real-direct` becomes: opening budget $30, one raise to $45 on the first `budget:` ask
(`$CHANTIER order budget --note 45`), a second ask drops the CR that asked to the trash (`order
drop CR-<n> --note trash`), and the run is then incomplete, as on the other hosts. Other hosts'
figures ($20, $30, then the trash; `full`'s $40, $15, $60, $23; `claude-planted`'s $25) are
unchanged. The whole list (Q15):

- **`evals/README.md`**, "A `budget:` ask" (near line 257): the sentence "For a quick campaign
  that is an opening budget of $20, one raise to $30, then the trash" gets the T3 Code figures
  beside it ("on T3 Code, $30, one raise to $45, then the trash"). The rule that the raise is
  the opening budget × 1.5, rounded up to whole dollars, is kept (30 × 1.5 = 45). The budget
  cells of the table rows for `real-foreman` (line 58) and `real-direct` (line 59) name the T3
  Code figure beside the existing one.
- **`evals/real-foreman/RUNBOOK.md`**: the table's rows "Open" (line 17, `--budget 20`) and
  "Cost and time" (line 20, the budget caps the cost at $20) and the "A question, a stuck CR or
  a `budget:` ask" step (lines 103 and 104, raise to `$30`) each name the T3 Code figure next to
  the existing one, with run 6's and run 4's costs as the reason on the "Cost and time" row.
- **`evals/real-direct/RUNBOOK.md`**: the "Open" row (line 14, `--budget 20`) and the `budget:`
  paragraph (line 65, the $20 and `$30`) follow the same way: T3 Code $30, one raise to $45.
- **`evals/kit/setup.py`**: `open_lines` (line 397) prints `--budget 30` for `real-foreman` and
  for `real-direct` (`--budget 30 --direct`) on `--host t3code`; on `claude` both stay `--budget
  20`. `open_lines` takes the host, since it today reads `batch["budget"]` (20) from the campaign
  spec for every host. This keeps the runbooks' "setup prints it" true. `full`'s and
  `claude-planted`'s `open` lines do not change.

### 4. A sandbox head with no check (Q13)

The sandbox's `ci` workflow is not changed, and no dispatch is run (Q13: `reset` cannot take a
new base, `check_is_sandbox` requires `main` to hold the recorded base; the point is its own
inbox item). The README ("A sandbox campaign") and the three runbooks that merge on the sandbox
(`full`, `real-foreman`, `real-direct`) gain one rule: for a PR head with no check after a
GitHub Actions incident, the operator waits and says so in the report (head, time); past one
hour with no check, it stops the run and tells the owner. It dispatches nothing and never runs
`gh workflow run`.

## Decisions of the grill, one by one

- **Q1, scope.** The points of the intent but the sandbox dispatch (Q13); the audit's readers
  are CR-557's.
- **Q2, cost call.** The audit's `## Cost` section calls the CLI with a child process,
  `sys.executable -m chantier cost`, run from the workspace: no uv, no global state shared with
  the audit (point 1). Its Copilot clause is folded into Q9.
- **Q3, start command.** `uv run --no-sync --project <checkout> python evals/kit/audit.py …`
  after `uv sync --locked --check --project <checkout>` (exit 0); an outdated venv is a stop,
  said so; who syncs is left to AGENTS.md; no "sync it once before the run" (point 1).
- **Q4, stale uvx build.** Setup runs `uvx --refresh --from <checkout> chantier --version`,
  never touching the main checkout; the Driver proves on this machine that a code change with
  no version bump is picked up after it, else the CR stops and says so; the runbook does not
  claim to detect a stale build by comparing printed lines; `unknown field commands` at the
  first CLI call stops the run (point 2).
- **Q5, budget.** T3 Code: opening $30, one raise to $45 on the first `budget:` ask, a second
  drops the CR; in the real-foreman runbook table and the README's quick-campaign sentence;
  other hosts' figures unchanged (point 3).
- **Q6, sandbox dispatch.** Moved out with Q13: the `workflow_dispatch` plan (`gh workflow run
  ci --ref <head branch>` once per head, the dispatch proof, a head cut from an older base)
  is not in this CR (point 4).
- **Q7, overlaps.** `2-backlog/P1/evals-rework` and `415-eval-operator-from-phone` touch the
  same README, RUNBOOK and `setup.py` lines: this CR's lines win, those items rebase after.
  The kit's other recipe lines (`quiz.py`, `judge.py`, `dry_run.py`) are read and left alone
  unless they say `uv run --locked --project`.
- **Q8, tests.** `just eval-dry-run`, and a few parametrized tests in the kit's own style; the
  dry-run case that holds the venv's executable open runs the audit with `--no-sync` in an
  environment the case stages itself (Evidence).
- **Q9, Copilot's cost line.** A batch recorded on Copilot keeps today's path for the audit's
  cost line exactly: its `uv run --locked --project` call is not touched; the child-process
  `python -m chantier cost` is used for the other hosts. One host branch in `cost_run`, no
  change of Copilot's output. (Folds Q2's Copilot clause: Q2 said Copilot keeps today's
  `not measured`/`uv run --no-project` path, and the branch above is what keeps it.)
- **Q10, sandbox reset.** Moved out with Q13: no reset is asked and none is run by this CR; the
  sandbox is unchanged.
- **Q11, `real-direct` and the printed budget.** `real-direct`'s two budget lines and the `open`
  line setup prints on T3 Code follow the README: $30, one raise to $45 (point 3).
- **Q12, which setups refresh.** Every `setup.py` campaign runs the uvx refresh before it
  creates anything, except `copilot` and `ticket-summary`; `just eval-dry-run` uses a `uvx` shim
  on `PATH`; the real call is proved by the Driver on this machine (point 2).
- **Q13, sandbox dispatch dropped.** Point 2 of the intent (sandbox `workflow_dispatch`,
  `build --record`, the dispatch proof, `reset --yes`) is dropped from this CR: `reset` cannot
  take a new base (`check_is_sandbox` requires `main` to hold the recorded base), so the plan of
  Q6 and Q10 fails at its first step. It is filed as its own inbox item (the incident of run 6
  was a one-off). Q6 and Q10 move with it. The runbooks say, for a head with no check after a
  GitHub Actions incident, to wait, say so in the report and, past one hour, stop the run and
  tell the owner; no dispatch (point 4).
- **Q14, Copilot branch.** Q9 stands: one host branch in `cost_run` that keeps a Copilot-recorded
  batch's exact `uv run --locked --project` call; the audit's docstring and its `ImportError`
  text do not claim Copilot has no `chantier`; a dry-run assertion shows a Copilot-recorded
  batch still makes the `uv` call (point 1, Evidence).
- **Q15, `real-direct`'s whole list.** Q11 stands with its whole list: `real-direct`'s runbook
  lines (`--budget 20` and the $20/$30 text), the README table cells for both campaigns,
  `open_lines` for `real-direct` on t3code (`--budget 30 --direct`) and on claude
  (`--budget 20`), the text check and the setup-case assertion extended to `real-direct --host
  t3code` (point 3, Evidence).
- **Q16, where the refresh runs.** Q12 stands, with its places stated: the refresh runs in
  `start` before `main` and `sandbox_main` create anything and prints a `uvx build refreshed`
  line, for `claude-planted` too (which has no `CHANTIER =` line: the line prints in its own
  summary); `copilot` and `ticket-summary` call no `uvx`, asserted in the dry run; the `uvx`
  shim is staged on `PATH` in the setup cases (point 2, Evidence).
- **Q17, `claude-planted`.** The refresh is applied to `claude-planted` because Q12 says so, not
  stated as proved for that campaign; the Driver's on-machine proof covers the cache behaviour
  only (point 2).

## Evidence

`just eval-dry-run` is owed (a change under `evals/kit/`, AGENTS.md); `just check` before the
first push, at the rebased head. Nothing here touches the CLI's `src/`, the cards, `hooks/` or
`types/`, so `just scenario` and `just mod` are not owed by this CR's files; a docs-and-kit-only
PR owes no long gate. The Driver's own proofs on this machine go in the PR's Deliverables.

**In `dry_run.py`** (the kit's own case style; each check reads the shipped file at the head
under test, not a copy):

- **A new case** (`audit-cost-no-uv`, listed in `CASES` at line 92, its docstring line added at
  the top of the file). It stages its own environment: a batch the audit's `--sandbox` path
  reads, a folder holding a staged "venv executable" that the case keeps open for the whole run
  (the held `chantier.exe` of run 6, as far as a platform lets a file be held), and a `uv` shim
  first on `PATH` that records any call and exits 1. It runs the audit as the runbooks now say:
  `[sys.executable, audit.py, …]` (in this process's interpreter, `audit_t3_process`'s way)
  after a `uv sync --locked --check` that the case asserts exits 0 in the checkout. It asserts,
  for a batch recorded on T3 Code (and one on Claude): the `## Cost` section is printed with a
  figure (not `not measured`) and the `uv` shim recorded no call; with a planted failure of the
  child (the staged environment lacking `chantier`) it prints `not measured (…)` with the
  child's exact first line, and the exit code is the audit's own. It asserts too, for a batch
  recorded on Copilot, that the shim recorded exactly the call `run --locked --project <ROOT>
  chantier cost --batch …` (today's call, Q14) and the section reads `not measured (…)` with
  the shim's text. On Linux a held file does not block uv, so the "no `uv` call" assertion is
  the guard that holds on every platform; the os error 32 itself is proved only by the Driver
  on this machine (below).
- **`audit_documented`** (`dry_run.py:2060`, its docstring too) runs the two documented
  commands (the sync check, then `uv run --no-sync --project …`), and the `t3code-clean` return
  line (`dry_run.py:2167`) and its case summary (line 38) name them; the case still finds every
  Driver task, scores green and prints no `Not audited`.
- **Setup cases** (`t3code-setup`, `case_setup_prompt` and the other cases that call
  `setup.sandbox_main`; they call `setup.start` where they assert the refresh, since it lives
  there, and stage a `uvx` shim first on `PATH` that records its call and exits 0): they assert
  the `uvx build refreshed` line comes before the `CHANTIER =` line, that the shim recorded
  `--refresh --from <ROOT> chantier --version` once, that the `CHANTIER =` line and the
  `chantier init` call read `uv run --no-sync --project`, and, for `real-foreman` and
  `real-direct --host t3code`, that the `open` line carries `--budget 30` (`--budget 30
  --direct` for `real-direct`) and `--budget 20` on `claude`. `claude-planted --host t3code`
  prints the refresh line and creates its workspace after it. `copilot` and `ticket-summary`
  record no `uvx` call. A failing refresh (a shim exiting non-zero) creates no workspace and no
  `.run.json`.
- **Text checks** (one parametrized check over the README and the runbooks, reading the files
  at the head): none still contains `uv run --locked --project <this checkout> python
  evals/kit/audit.py`; the four runbooks that name the audit contain `uv sync --locked --check
  --project <this checkout>` and `uv run --no-sync --project <this checkout> python
  evals/kit/audit.py`; the README, the real-foreman runbook and the real-direct runbook name the
  T3 Code budget ($30, $45); the README and the three sandbox runbooks name the wait rule for a
  head with no check (`one hour`) and none contains `gh workflow run`.

**By the Driver, on this machine** (Windows; recorded in the PR's Deliverables, with the
commands and their output):

- the audit run as documented, on a batch whose venv `chantier.exe` is held open by another
  process, prints a `## Cost` figure (the figure itself is the proof; run 6's os error 32 does
  not appear);
- `uv sync --locked --check --project <checkout>` exits 0 on a synced checkout and non-zero on
  one the Driver makes outdated (a lock change in a scratch worktree), proving the flag
  combination exists in this machine's uv and the stop is real;
- the uvx refresh, three outputs as in point 2.

**Matrix.** Host:

| | Claude Desktop | T3 Code | Copilot |
| --- | --- | --- | --- |
| Audit's cost call | `python -m chantier cost` | `python -m chantier cost` | unchanged (`uv run --locked --project … chantier cost`) |
| Audit's start | sync check, `uv run --no-sync` | sync check, `uv run --no-sync` | unchanged (`--no-project`) |
| `real-foreman`, `real-direct` budget | $20, raise $30 | $30, raise $45 | $20, raise $30 (unchanged) |
| uvx refresh in setup | yes | yes | no (`copilot` calls no `uvx`) |
| Head with no check | wait, past one hour stop | wait, past one hour stop | wait, past one hour stop |

## Out of scope

- The audit's readers (store ids, J5, J14, J1): CR-557.
- The sandbox's `ci` workflow, its `workflow_dispatch` trigger, `gh workflow run`, `sandbox.py
  build --record`, `sandbox.json` and `reset`: its own inbox item (Q13), filed by the Chief of
  Staff.
- Any change to `chantier cost`, `chantier.costs.t3code`, the launcher or any CLI source.
- Any change to `sandbox.py`, to `merge_refusal` or `checks_pending`, or to `evals/kit/sandbox/`.
- A detection of a stale uvx build by comparing printed lines (Q4).
- A version bump, a release, a new host row.
- `2-backlog/P1/evals-rework` and `415-eval-operator-from-phone`: they rebase on this CR (Q7).
- The `full` and `claude-planted` campaigns' budgets and the other hosts' budgets.
- `quiz.py`, `judge.py` and the `just` recipes' `uv run --locked python …` lines.
- `evals/copilot/RUNBOOK.md`'s audit line.

## Questions for the Chief of Staff

None: every point is decided in `02-answers.md` (Q1 to Q17).
