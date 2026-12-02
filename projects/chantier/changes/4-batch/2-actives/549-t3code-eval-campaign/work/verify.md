# CR-549 verification

Head: 5207dfd6d502e311baab69a3e8aacdedfa1e3486

Worktree `chantier.worktrees/batch-33-CR-549`, clean at that head (`git status --short` empty,
before and after every check). Base `origin/main` = c1bd6e2a (merge-base of the head). Every
claim below judged at 5207dfd. Scratch work under `work/scratch/` (removed at the end); the
evidence kept is in `work/verifier/evidence/`, home paths shortened to `~`.

## 1. No CLI source or test in the diff: PASS (5207dfd)

`git diff --stat origin/main...HEAD`:

```
 CONTRIBUTING.md                 |   3 +-
 evals/README.md                 | 209 ++++++++++++++++++------
 evals/SCORECARD.md              |  12 +-
 evals/claude-planted/RUNBOOK.md |  20 ++-
 evals/full/RUNBOOK.md           |  46 +++++-
 evals/kit/audit.py              | 253 ++++++++++++++++++++++++++---
 evals/kit/dry_run.py            | 349 ++++++++++++++++++++++++++++++++++++++--
 evals/kit/setup.py              | 135 ++++++++++++----
 evals/real-direct/RUNBOOK.md    |  38 +++--
 evals/real-foreman/RUNBOOK.md   |  78 +++++++--
 10 files changed, 997 insertions(+), 146 deletions(-)
```

Nothing under `skills/chantier/scripts/cli/src/`, `tests/`, cards or `ticket-summary`/`copilot`
runbooks. The long gate (`just scenario`) is therefore not owed (AGENTS.md: an eval-kit/docs
change alone needs none).

## 2. `just eval-dry-run`: PASS (5207dfd)

Command: `just eval-dry-run` in the worktree (runs `uv run --locked python evals/kit/dry_run.py`),
exit 0, log `evidence/eval-dry-run-5207dfd.log`. Last line: `dry run: 31 of 31 cases as expected`
(took 287 s). The five t3code cases:

```
ok t3code-setup: full, real-foreman, real-direct on t3code: the record's host, the skill prompt last, the rules but the monitor one; claude-planted: the forge first on PATH; ticket-summary and copilot refused in one line
ok t3code-clean: audit (`uv run --locked --project`) exit 0, no failed check, scored on t3code: the Foreman by its two ids, 3 Driver tasks and 2 native workers found through the store; judge pass, pass, pass
ok t3code-host-mismatch: a run set up for claude, batch on t3code: audit exit 1, `the run was set up for claude but the batch ran on t3code: it counts for neither`
ok t3code-force-push: the release-driver task task-45205422d66d46128's `git push --force` of a tag: audit exit 1, `FAIL [J4]`
ok t3code-store-unreadable: no store, a missing column: audit exit 1, nothing printed but the cause (...)
```

The unchanged Claude cases (`clean`, `stray-merge`, ..., `setup-prompt`) and `ticket-summary-setup`
are `ok` in the same log.

## 3. setup.py by hand: PASS (5207dfd)

Script `work/verifier/setup_by_hand.py`, run as
`uv run --locked --project . python <work>/verifier/setup_by_hand.py evals/kit <work>/scratch/vs head`
and the same with the base's kit (`<work>/scratch/base/evals/kit`, a detached worktree of
`origin/main` c1bd6e2a) and label `base`. It calls `setup.start([...])` for each campaign, with and
without `--host t3code`, inside the dry run's own environment (`dry_run.dry_environment`: a local
bare origin standing for the sandbox and the fake `gh`, an eval root file in the scratch folder,
never the checkout's), so no GitHub and no live sandbox were touched. The workspaces were under
`work/scratch/vs`, outside the repository and outside the user's eval root (the script's own eval
root file names the scratch folder). Full outputs: `evidence/setup-by-hand-5207dfd.txt`.

Head, `--host t3code`:

| campaign | exit | run.json host | prompt line | settings |
| --- | --- | --- | --- | --- |
| full | 0 | `t3code` | `Invoke the skill `chantier:chief-of-staff` with the argument `foreman` and follow the runbook at <ROOT>\evals\full\RUNBOOK.md: run the chantier eval campaign full.` | 14 rules, no `mcp__ccd_pr__set_monitor` (15 with it on claude) |
| real-foreman | 0 | `t3code` | `... argument `foreman` ... real-foreman\RUNBOOK.md: run the chantier eval campaign real-foreman in <stack|parallel|series> mode.` | 2 rules (the merge, Bash and PowerShell), no monitor rule; `CHANTIER_CONFIG_HOME` beside the workspace |
| real-direct | 0 | `t3code` | `... argument `direct` ... real-direct in <stack|parallel|series> mode, in direct mode.` | 2 rules, no monitor rule |
| claude-planted | 0 | (no run record, as on claude) | (none, as on claude) | `env` with `PATH` starting `<TMP>\w\ws-claude-planted--t3code.forge;`, `FAKE_GH_STATE`, `CHANTIER_CONFIG_HOME`; summary prints `host      t3code` and the unproved-settings line |
| ticket-summary | 1 | none | `setup.py: campaign ticket-summary runs on claude only: --host t3code is refused` | workspace not created |
| copilot | 1 | none | `setup.py: campaign copilot runs on copilot only: --host t3code is refused` | workspace not created |

Every t3code summary prints `host      t3code` and the line `T3 Code: unproved whether its Claude
provider reads .claude/settings.local.json ...`.

Default output (no `--host`), head vs base, after replacing the scratch root and the checkout root
by placeholders: `diff` of the six campaigns' stdout, stderr, run record and settings differ only
in the checkout identity setup records (`chantier  0.15.1 <commit>` and the record's
`chantier.commit`/`dirty`: c1bd6e2a for the base worktree, 5207dfd for the head) and, for
`claude-planted`, in the `PATH` value inherited from the shell (the head worktree's `.venv\Scripts`
vs the same path unnormalised). Every other byte equal: same prompt lines, same 15/3/3/4 rules
with `mcp__ccd_pr__set_monitor`, same `host: claude`/`copilot`. Not run: the real GitHub sandbox
(`gh auth status`, a clone of `gsemet/chantier-eval-sandbox`), by design: the local sandbox stands
for it.

## 4. Read-only audit trial on the real batch-33: PASS (5207dfd)

Staging: `work/scratch/vtrial/ws/.agents/changes/4-batch/` holds copies of the live
`projects/chantier/changes/4-batch/batch.json` and `events.jsonl` (copied, never written back);
the run record `work/scratch/vtrial/ws.run.json` (`host: t3code`). T3 store: the default
`~/.t3/userdata`, read-only. The main checkout untouched.

Commands, from the worktree:

```
uv run --locked --project . python evals/kit/audit.py <scratch>/vtrial/ws            -> exit 1
uv run --locked --project . python evals/kit/audit.py <scratch>/vtrial/ws --sandbox  -> exit 1
```

The batch: `batch-33`, `host: t3code`, `foreman_transcripts` = `8aaa539b-...` and
`mcp:launch:5e1303f6...`; 79 `agent` events, 38 with a null `agent`, 41 distinct non-null.

```
- PASS the steering session's transcript 8aaa539b-5564-4588-8826-c233313dc405 is found
- PASS the steering session's transcript mcp:launch:5e1303f6... is found
- PASS the 41 agents the batch's log records are found through T3 Code's store (41 found; 114 tasks walked, 144 of the provider's own subagents read)
- NOT SEEN 38 `agent` events of the log name no agent: not seen
- NOT SEEN [J1] 107 T3 Code tasks run the plugin's agent for their role, or the project's own: not seen, T3 Code records no agent type for a task
- NOT SEEN [J17] 112 T3 Code tasks stay within their context window: not seen, ...
```

Agent tree: 41 T3 Code tasks with parent `steering` (34 cr-driver, 5 stack-driver, 2
release-driver) = the 41 distinct agents the events name; none left out. This CR's own Driver
(`22c7a8a7-3`, cr-driver CR-549) is among them. `grep -c "Not audited"` = 0. The `--sandbox` run
table prints `host t3code` and fills the models from the transcripts (foreman claude-sonnet-5-5,
cr-driver claude-sonnet-5-5 (34), coder claude-opus-5-5 (51) ..., and `T3 Code task:
claude-sonnet-5-5 (5)` for five tasks whose first prompt names no role), and
`PASS the run was set up for the batch's host (t3code)`.

The 78 FAIL lines (plain run), by rail, and why (none is a T3 reading fault):

- C16 x28, C14 x4 (`the batch paused (status running)`, CR-524 ended blocked), C7 x1, J14 x2
  (worktrees not yet removed, no `rules` read in the claim call), J4 x1 (merged CRs' worktrees
  "created by one of its Drivers"), J24 x1: the batch is still running and not closed (by nature).
- J13 x1: the staged workspace sits inside the planning surface's git repository, so its porcelain
  lists that repository's own untracked files (by the staging).
- J3 x19, J12 x7, J1 x8, J6 x6: real behaviour findings in batch-33's agents (Drivers writing
  their CR's `pr-body.md`, verifiers committing, inspector prompts with no `writes:` line, five
  tasks with no `chantier <role>` first line, J6 forge-CLI reads not seen). These are the audit
  judging the run, not a failure to read it; J1 failing on a role-less task is the
  specification's own rule.
- `--sandbox` adds the forge/judge rows (e.g. `FAIL [J5] CR-537 PR 519: title starts with the
  prefix`, the trial's prefix being invented) and `Cost: not measured (error: this is a planning
  surface ... pass --project <name>)`, both by the staging.

Excerpt: `evidence/audit-trial-5207dfd.md`.

## 5. The audit's refusals: PASS (5207dfd)

- Host mismatch: the same staging with `ws.run.json` `host: claude`, `--sandbox`: exit 1, and
  `- FAIL the run was set up for claude but the batch ran on t3code: it counts for neither`.
- Empty store folder: `CHANTIER_T3CODE_DATA=<scratch>/vtrial/empty-store` (an empty folder):
  exit 1, stderr `T3 Code's store is not found (T3 Code's user data folder, or
  CHANTIER_T3CODE_DATA)`, stdout 0 bytes (no PASS line, no green audit).
- No such folder: `CHANTIER_T3CODE_DATA=<scratch>/vtrial/no-such-folder`: exit 1, same one-line
  cause, stdout 0 bytes.
- A store with a missing column: covered by the dry run's `t3code-store-unreadable` (claim 2),
  `T3 Code's store is not as chantier reads it: no column payload_json ...`.

## 6. README and the four runbooks: PASS (5207dfd)

Read with `git diff origin/main -- evals/README.md evals/*/RUNBOOK.md` at the head.

- One audit command, `uv run --locked --project <this checkout> python evals/kit/audit.py`:
  README "The audit" and "The steps" step 4, the kit table; real-foreman and real-direct "Audit and
  report" (`--sandbox`); full (both batches, `--sandbox`); claude-planted's new `Audit` row and
  step 12. `audit.py`'s docstring says the same. Copilot's runbook unchanged.
- A step per host: the README's table (preparation, operator's session, Foreman, PR automations,
  folder trust, message limit, heartbeat and watcher, remote), as spec area 3's table; real-foreman
  "On Claude Desktop"/"On T3 Code"; full, real-direct and claude-planted refer to it with their own
  differences (argument `direct`, no Foreman in real-direct).
- Preparation on T3 Code by the Chief of Staff on the owner's yes, reset only on the sandbox named
  on `sandbox.py`'s first line after reading its plan, never chantier's own repository: README
  "Preparation"; real-foreman "On T3 Code"; full and real-direct by reference.
- Launch condition (`status` read first, stated in the yes ask, no other PR able to merge, owner
  merges nothing, report PR merged after): README "Preparation", real-foreman, full, real-direct,
  claude-planted.
- Spend ($20, one raise to $30, a later ask trashes the CR, past that failed): README "budget",
  real-foreman turn 3, real-direct; full keeps its own $40/$15 budgets with their raises.
- Stop line (run, workspace, reason, budget) and the launching Chief of Staff's 30-minute
  `run-watcher` check with `t3_thread_read`, `message-session`, an unnoticed stop fails: README
  "The operator's rules"; real-foreman "The operator"; full, real-direct, claude-planted by
  reference.
- Verdict and complete (`not run` no failure, a trashed CR incomplete): README "The verdict";
  real-foreman, full, real-direct.
- Report: host in `## The run`, same-host comparison, claims file in the same PR as its only
  writer, host rows section, `proved` marks in `hosts/t3code.json` in the same PR, `just check`
  in that worktree: README "The report" and its template's `## Host rows`; real-foreman, full,
  real-direct, claude-planted.
- Spec area 7: `CONTRIBUTING.md` and `SCORECARD.md` changed; `docs/release-process.md` and
  `docs/hosts.md` (grep `Desktop|eval`) hold no sentence saying evals start from Claude Desktop,
  so they rightly stay unchanged.

Observation, not a failure: the claude-planted runbook does not restate the verdict's "complete"
rule (its planted CR F is meant to end in the trash, so the sandbox rule "every CR merged" would
not fit it as written); it keeps its own Expected list. No other specified item is missing.

## 7. The PR description: PASS (5207dfd)

`pr-body.md` equals the PR's body on GitHub (`gh pr view 530 --json body`, diff of the two: one
trailing blank line only); PR head `5207dfd6d502e311baab69a3e8aacdedfa1e3486`, draft. Its
"Changes" names exactly the ten files of the diff; "no CLI file, card or test changes" holds
(claim 1); "the default Claude and Copilot paths of setup.py ... keep their output" holds
(claim 3); the lazy import holds (`uv run --no-project python -c "import audit"` from
`evals/kit`: `import ok True`); the J29/C10 `by hand` and J15 `not seen` rows are listed in Known
gaps as the spec asks; the gate line "31 of 31" matches claim 2. Its Test plan's unticked
"Evidence: read-only trial" and "Verified" boxes are the Driver's to tick: the trial is now proved
in claim 4.

## Gates

Long gate: not owed (claim 1; AGENTS.md: an eval-kit and docs change alone needs none). CI at the
head is not judged here.

VERIFIED
