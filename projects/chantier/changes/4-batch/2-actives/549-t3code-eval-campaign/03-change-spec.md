# Run the eval campaigns from T3 Code, real-foreman stack first

Short name: `t3-eval`.

## Goal

The owner holds the v0.16.0 release (CR-524) until an eval has run. Today the eval kit starts a
campaign only from a Claude Desktop Code session (or the Copilot app), and a Foreman campaign only
at the desk. The owner wants the Chief of Staff to launch and run a campaign from T3 Code, remotely
included, with no one at a Claude Desktop desk, and a T3 Code run to be worth the same as a Claude
Desktop run (answer 1: « Il faut effectivement porter le kit d'éval sur t3code »).

This CR ports the eval kit and four campaigns' runbooks (`real-foreman`, `real-direct`, `full`,
`claude-planted`) to T3 Code, both hosts staying supported (answers 7, 8, 17). It is one CR, kept
whole on purpose (answer 18). It does not run the campaign: the proving run (`real-foreman`, stack
mode) is a separate act after this CR is merged (see "The proving run"). No look-alike run and no
workaround: a run that cannot follow its runbook on T3 Code fails (AGENTS.md "No fallback").

## What was found (read at `origin/main` c1bd6e2a, 2026-12-02)

The main checkout is 34 commits behind `origin/main`; CR-537 (cost on T3 Code) is in `origin/main`
and not in the checkout's `HEAD`. The implementer works from `origin/main`.

- `evals/kit/setup.py`: `CAMPAIGNS` fixes each campaign's `host` (`claude`, `copilot` for
  `copilot`); `write_settings` (`.claude/settings.local.json`: allow rules, `CHANTIER_CONFIG_HOME`,
  `mcp__ccd_pr__set_monitor`) and the `PATH` env of `claude-planted` run for `claude` only; the
  `prompt` line starts with `/chantier:chief-of-staff foreman …`; the run record `<workspace>.run.json`
  holds the host.
- `evals/kit/audit.py`: `main()` runs `load_agents`, `claude_checks`, `fast_forward_checks`, the
  scorecard (`Checks(scored=…)`) and `models_lines` only when `data["host"] == "claude"`; on any other
  host it prints `Not audited: the <host> transcript checks are not written yet.` and marks no rail.
  `load_agents` finds the steering transcript as `~/.claude/projects/*/<uuid>.jsonl` and the agents as
  `subagents/agent-*.jsonl` under it, parents by the `tool_use` id in `<agent>.meta.json`. It is run
  today as `uv run --no-project python evals/kit/audit.py …` (runbooks, README line 194 and 295).
- The kit's other tools already run in the root project's environment: `just eval-dry-run` is
  `uv run --locked python evals/kit/dry_run.py` (`justfile`, `run-cli`), `quiz.py` is `uv run --locked
  python evals/kit/quiz.py …`.
- On T3 Code the batch records a T3 thread id as the steering transcript, and a Driver started by
  `delegate_task` is a thread of its own, not a subagent of the steering transcript. T3's store ties
  them: `skills/chantier/scripts/cli/src/chantier/costs/t3code.py` (CR-537) reads, read-only,
  `orchestration_v2_projection_provider_threads` (T3 thread → provider and Claude session uuid) and
  `orchestration_v2_projection_subagents` (`delegate_task` task → child thread; `children(thread)`,
  `task(agent)`), under `CHANTIER_T3CODE_DATA` else `~/.t3/userdata`. That module already exposes
  what the audit needs as public names: `T3Store`, `open_store`, `StoreError`, `Part`, `Task`,
  `store_dir`. A `claudeAgent` thread has the same JSONL transcript under
  `~/.claude/projects/<slug>/<uuid>.jsonl`, with a `subagents/` folder for the provider's own
  subagents. `$CHANTIER cost` reads a T3 Code batch through that reader.
- A Driver's first user record on T3 Code is `[T3 Code: the agent in T3 thread "<id>" sent this
  message, not the user.]`, a blank line, `Act as the <…> sub-agent for this task.`, a blank line, then
  `chantier <role> for <what>…`. The audit's `PROMPT`/`QA_PROMPT` expressions anchor on `^chantier`
  and so match no T3 Code agent as it stands.
- A T3 thread needs a T3 project for its folder: `t3_project_create` (`workspaceRoot`), then
  `t3_thread_launch` (`projectId`, `workspaceStrategy: {"type": "root"}`, `message`, `runtimeMode`).
- `judge.py`, `sandbox.py` (`reset`, `merge`), `sandbox_forge.py` and the forge reads of `audit.py`
  (`gh`, `git ls-remote`) do not depend on the host.
- T3 Code host rows (`skills/chantier/references/hosts/t3code.json`): `start-foreman`, `heartbeat`,
  `run-watcher`, `message-session`, `message-limit`, `workspace-trust`, `allow-rules`, `message-driver`,
  `stop-driver` and others are `untested`; `start-driver`, `model-ran-on`, `list-sessions`,
  `own-session-id` are `proved`.
- AGENTS.md: "During an eval the main checkout does not change, neither its files nor its branch: any
  other work goes in a worktree." It also says an eval's workspace is outside the repository and
  gets the plugin from the user's own install.
- `ticket-summary` is the one campaign this CR leaves alone: the owner's answers of 2026-11-15 in the
  P1 `evals-rework` delete it with its kit and setup case, and it is the only campaign no release
  needs (answer 17).
- On this machine `evals/kit/eval-root.local.json` exists, `evals/kit/sandbox.local.json` does not
  (the maintainer's sandbox `evals/kit/sandbox.json` is used), `gh` has the `workflow` scope, and
  `evals/results/claims-v0.16.0.md` does not exist.

## What changes, area by area

This CR changes nothing under the CLI's `src/` (`skills/chantier/scripts/cli/src/`), nothing of CR-524's
folder and no `ticket-summary` file (answers 16, 17, 19). The Driver may work the areas below in
parallel through its workers (answer 18).

### 1. `evals/kit/setup.py`: a host for the campaign

- `setup.py <campaign> <workspace> [--host claude|t3code]`. The host defaults to the campaign's
  (`claude`; `copilot` for `copilot`, which accepts no other). The campaigns that accept `t3code` are
  `full`, `real-foreman`, `real-direct` and `claude-planted` (answers 7, 17). `ticket-summary` and
  `copilot` refuse `--host t3code` with one line naming the campaign; `ticket-summary` keeps its
  setup case untouched.
- The host goes in `<workspace>.run.json` (`host`), in the printed summary and in the `prompt` line.
- On `t3code`, setup writes what the host reads from the workspace as it does on `claude`: the same
  allow rules and `CHANTIER_CONFIG_HOME`, in the workspace's `.claude/settings.local.json`, if T3
  Code's Claude provider reads it. **Not known** (host rows `allow-rules`, `workspace-trust`: untested).
  The operator's first act, before `preflight`, is to show that `CHANTIER_CONFIG_HOME` is set in its
  shell and that the rules apply; if not, the run stops and is failed, setup is fixed. Nothing is
  worked around (no profile edit, no variable typed by hand).
- `claude-planted` on `t3code` puts the local forge first on `PATH` through the same settings `env`;
  the same first act shows `gh` is the forge's.
- `mcp__ccd_pr__set_monitor` is a Claude Desktop tool: on `t3code` setup allows no rule for it.
- The `prompt` line on `t3code` is the runbook's words in the form T3 Code's Claude provider takes to
  start a skill (a Griller started on T3 Code is told to invoke the skill `chantier:griller`; the
  operator's is told to invoke `chantier:chief-of-staff` with the argument `foreman` or `direct`, and the
  runbook named by its absolute path). The slash form `/chantier:chief-of-staff …` stays `claude`'s.
  The exact form is the one the proving run shows working; the report records it.
- The workspace stays inside the eval root, which T3 Code may trust or not: the operator's report says
  what T3 Code asked, if anything (row `workspace-trust`).

### 2. `evals/kit/audit.py`: the T3 Code run read like the Claude one (answers 1, 11, 19)

The audit marks, on a `t3code` batch, the same checks, rails and scorecard as on `claude`
(`Checks(scored=True)`), the judge and the cost; "Not audited" no longer prints for `t3code`.

- **Finding the sessions.** From `batch.json`'s steering session id(s) (`foreman_transcripts` /
  `foreman_transcript`), through T3's store (`T3Store.parts`, a `claudeAgent` part → Claude session
  uuid → the transcript file): the steering session. Its Drivers and workers: the `agent` events of the
  batch's log and `T3Store.task`/`children` give each task's child thread, and each child's own
  transcript; its provider-native subagents (`subagents/agent-*.jsonl`) are read as on Claude. An
  agent's parent is the thread whose `children()` holds it (a delegated task), or the `toolUseId`
  of its `.meta.json` (a native subagent). Only what the batch did counts, from the batch's `created`,
  as on Claude; agents of a reused session are counted apart.
- **One reader, reached by the root project's environment (answers 11, 19).** The audit carries no
  second copy of T3 Code's store reading: it imports the one in `chantier/costs/t3code.py`, through the
  names that module already has public (`T3Store`, `open_store`, `StoreError`, `Part`, `Task`,
  `store_dir`). To reach it, the audit runs in the root project's environment, as `quiz.py` and the dry
  run do: the audit's command line, in the module's docstring (lines 4 and 5), in `evals/README.md`
  (lines 194 and 295) and in the runbooks of `real-direct` (line 80) and `real-foreman` (line 89),
  becomes `uv run --project <this checkout> python evals/kit/audit.py …` in place of `uv run
  --no-project python evals/kit/audit.py …`. The runbooks of `full` and `claude-planted` name `audit.py
  <workspace>` without the `uv` line: they gain the same line where they say how to run it, so every
  runbook of the four gives the one command that works. The `copilot` runbook is unchanged (the Copilot
  audit is out of scope). The dry run, which already runs in that environment, calls the audit the same
  way. If the audit needs a name of `costs/t3code.py` that is not public, the implementer stops and says
  so: this CR changes no CLI file, and a CLI change would owe the long gate and the tests AGENTS.md names.
- **The prompt.** `PROMPT`/`QA_PROMPT` read a `chantier <role> for …` first line after the T3 Code
  prefix (the `[T3 Code: …]` line and `Act as the … sub-agent for this task.` removed), on `t3code`
  only. The role checks keep their meaning: J1 (told its role and its brief), J2 (started by the
  steering session or a Driver), J3, J4, J12, C12, J14, J21, J22, C9, J26.
- **What `claude` records and T3 does not.** A check that reads a Claude-only fact (`agentType`
  `chantier:<role>`, the plugin agents' `autoCompactWindow` of J17) is not passed vacuously on
  `t3code`: it reads what T3 Code does record (the child thread's role and title in the store, the
  model in the transcript's `message.model`), or the row is `not seen` with the reason printed. A
  rail whose evidence is a Claude Code behaviour with no T3 Code counterpart (J29's "finished a turn"
  reminder, C10's heartbeat on `hosts/claude-code.md`) stays `by hand` and the operator reads the T3
  record; the implementer lists each such row in the PR body.
- **A host mismatch is a failed check**: `<workspace>.run.json`'s `host` must equal `batch.json`'s
  `host` (a run set up for one host and run on another counts for neither).
- **The run table** (`models_lines`, `run_table`) fills the models from the transcripts for
  `t3code` too, and prints the host `t3code`.
- **The store is unreadable** (not found, locked, not as chantier reads it): the audit exits non-zero
  with the reader's one-line cause; it never prints a green audit from half the agents. A run on another
  machine than the one that holds the T3 store is audited on the machine that holds it (the operator
  runs on the T3 environment that holds the threads).
- Exit codes, `not run` and the output shape are unchanged.

### 3. The runbooks and the evals README: a step per host (answers 8, 15, 17)

`evals/README.md` and the runbooks of `full`, `real-foreman`, `real-direct` and `claude-planted` say,
for each host-specific step, what to do on Claude Desktop and what on T3 Code. The `copilot` and
`ticket-summary` runbooks are unchanged, and the README's lines about them stay as they are. The steps:

| Step | Claude Desktop (as today) | T3 Code |
| --- | --- | --- |
| Preparation | the user: automations off, `sandbox.py reset --yes`, `setup.py` | the Chief of Staff runs it all on the owner's yes to launch (answer 15, below) |
| Operator's session | a Code session of the Desktop app on the workspace | a thread the Chief of Staff launches: `t3_project_create` on the workspace folder, `t3_thread_launch` (`projectId`, `workspaceStrategy` `root`, the `prompt` line), the owner's yes first |
| Foreman | typed at the desk; no session can start another under Remote Control | started by the operator through the host row `start-foreman` (`t3_thread_launch`); no desk |
| PR automations | global Auto-fix and auto-archive off; per-PR `mcp__ccd_pr__set_monitor` off | the equivalent, if T3 Code has one, is found by the implementer and written; where T3 Code has none, the runbook says so and the report records what the run saw (events on a sandbox PR skewing cost or the record) |
| Folder trust | the trust step at the desk, once, on the eval root | what T3 Code asks, written from the run; `unproved` until then |
| Message limit | 10 messages per session (J15) | none known; the runbook says the operator records a refused send as a finding and never sends another way; J15 is `not seen` if none comes |
| Heartbeat and watcher | the Foreman's heartbeat | the host rows `heartbeat`, `run-watcher` (Monitor, streaming watcher) |
| Remote | phone under Remote Control: no Foreman | the operator may run unattended, remotely, Foreman campaigns included |

**The preparation on T3 Code (answer 15).** The owner's yes to launch covers the Chief of Staff running
the whole preparation: the automations' step as T3 Code has it, no board left, `sandbox.py reset --yes`
(which closes the sandbox's open PRs and force-pushes its `main`) and `setup.py … --host t3code`. Two
limits, written in the runbooks and the README's preparation: the reset runs only on the eval sandbox
that `sandbox.py` names on its first line, after the Chief of Staff has read the plan it prints
(`sandbox.py` refuses a repository that is not a chantier eval sandbox); and never on chantier's own
repository: a plan that names anything else stops the launch, and the owner is told. Nothing in the
sandbox's code changes: this is how the runbooks word who runs the preparation and how.

**The launch condition on the main checkout (answer 20).** The runbooks and the README's preparation
say, for T3 Code, what AGENTS.md already says: during an eval the main checkout of chantier does not
change, neither its files nor its branch. The Chief of Staff launches the proving run only when no PR of
any batch of this machine's chantier checkout can merge meanwhile: batch-33 holds no other open PR to
merge, and the owner merges nothing on chantier's repository until the run ends. The launch reads
`status` first and states this condition in the yes ask it puts to the owner; a `status` that shows
another PR able to merge stops the launch. The operator's report PR is merged only after the run.

The README's "Prerequisites", "A sandbox campaign" (preparation, operator, Auto-fix, host limits), "The
steps", the kit table (`setup.py`, `audit.py`, the dry run) and "Changing the kit" are changed only
where a sentence is false on T3 Code or says "Claude Desktop" alone. The report names its host
(`t3code`); only runs of the same host compare line by line (answer 8): the README says it.

### 4. The operator's rules on T3 Code (answers 2, 3, 4, 5, 12, 21)

The runbooks and README say, for both hosts and in the operator's words:

- The operator does everything as on Claude Desktop (answer 2): the go after the plan, every merge by
  `sandbox.py merge`, every answer, the one budget raise, the injected CR, `close --yes`; only on the
  sandbox and the PRs carrying the run's prefix; nothing on chantier's repository (but the report's own
  worktree and PR, below) and nothing of the release.
- Spend (answer 4): opening budget $20, one raise to $30 on the first `budget:` ask, a later `budget:` ask
  drops that CR to the trash; past that the run stops and counts as failed.
- Unattended (answer 3): the run may go on overnight with no one watching; it stops by itself at the
  budget ceiling or at a block it cannot answer by the runbook.
- **How the owner is told (answers 12, 21).** When the run stops, the operator ends its turn with one
  line, its last message in its thread, naming the run, the workspace, the reason and the budget spent.
  The Chief of Staff that launched it keeps the host row `run-watcher`'s 30-minute scheduled check, which
  reads the operator's thread with `t3_thread_read` and, on a stop, tells the owner at once; the host row
  `message-session` is relied on for any message the Chief of Staff sends to the operator's session
  during the run. The host rows relied on are `run-watcher` and
  `message-session`, both `untested` today; the run puts them to the test (answer 10). A stop that the
  Chief of Staff did not notice at its next check is a step not done as the runbook says: the run fails.
  No other channel is built in this CR (no CLI command, no notification, no new file). The runbooks word
  the line's four parts and the Chief of Staff's check of the thread.
- A step that cannot be done as the runbook says on T3 Code is a stop and a failed run (answer 10).

### 5. The proving run, the verdict, the report, the claims (answers 5, 6, 9, 10, 13, 14, 16)

- **The verdict.** A run counts toward v0.16.0 only when it is complete and passes: every CR of the run
  merged, the audit with no failed check and no unknown rail (exit 0), the judge with no `fail`, and the
  operator followed the runbook. A failed or incomplete run is not counted, is fixed or run again, and
  the v0.16.0 release goes only on one complete passing run. Nothing is published on a run that did not
  follow its runbook.
- **What "complete" means (answer 13).** A CR dropped to the trash after a second `budget:` ask makes the
  run incomplete: it does not count for the release. A judge row `not run` (a CR with no hidden test) is
  not a failure and does not make the run incomplete, as the evals README says. The README and the
  runbooks say both.
- **The report** is written as on Claude Desktop (evals README, "The report"), with the file names `main`
  has today (answer 17): `evals/results/real-foreman-<date>-run<n>.md` (the pattern is
  `results/<campaign>-<date>-run<n>.md`), the host `t3code` named in `## The run`, and
  `evals/results/claims-v0.16.0.md` filled as "Before a release: the claims" says, in a worktree of
  chantier's repository on its own branch, with its PR opened by the operator. Merging that PR stays the
  owner's. `evals-rework` renames these when it is taken; it rebases on this CR.
- **The claims file has one writer (answer 16).** The operator's report PR is the only writer of
  `evals/results/claims-v0.16.0.md`. CR-524 (the release) no longer writes "no eval ran": it waits for
  this CR and for the proving run, and takes the claims file from the operator's merged PR (the owner's
  word of 2026-12-02 supersedes card-release-Q1 « B. Aucun avant »). A note on CR-524 says so, put there
  by the Chief of Staff; this CR changes nothing of CR-524's folder.
- **The host rows (answers 10, 14, 21).** The report has one section listing each T3 Code host row the
  run exercised, one line each: row, what the run did, done as the row says or not; `run-watcher` and
  `message-session` are among them (area 4). A row done as it says turns `proved` in
  `skills/chantier/references/hosts/t3code.json` (`mark`), with the report as its proof; a row that fails
  is a finding, and the run fails when a runbook step cannot be done as written. The `proved` marks go in
  the operator's report PR, the same PR as the report and `claims-v0.16.0.md`: each mark sits next to its
  proof and the owner merges one PR. Because the host file is under `skills/`, the operator runs `just
  check` in that worktree before it opens the PR; the runbook says so.
- **Nothing cut** (answer 9): this CR is meant for batch-33; the release waits for the whole port and
  then the real-foreman stack run, even past tonight.

### 6. The dry run and the tests

- `evals/kit/dry_run.py` (`just eval-dry-run`) gets a `t3code` case set, no model, no T3 Code, no
  GitHub: a staged T3 store (a SQLite file in the dry run's temporary folder with the two tables, the
  columns `T3 Code`'s store has, `CHANTIER_T3CODE_DATA` pointing at it) and staged Claude transcripts
  with T3's prompt prefix, the same staged run as `clean` on `t3code`: setup with `--host t3code`
  (the run record, the prompt line, the settings), the audit, run as the runbooks run it (answer 11),
  finding the Foreman, a Driver by `delegate_task` and a native worker, scored and green; the host
  mismatch refused; a planted breach caught (a Driver's `git push --force`, J4); an unreadable store (no
  file, a missing column) refused with its cause and no green audit; `setup.py ticket-summary --host
  t3code` and `setup.py copilot --host t3code` each refused with one line; the Claude case and the
  `ticket-summary` setup case unchanged.
- No test is added to `tests/` and no CLI file changes (answer 19).

### 7. Docs

Only where a sentence is false after the change: `CONTRIBUTING.md`, `docs/release-process.md` and
`docs/hosts.md` where they say evals start from Claude Desktop, and `evals/SCORECARD.md`'s opening
("every report of a Claude campaign") which gains the T3 Code host. `AGENTS.md` stays as it is: the kit is
not the CLI, and the CLI's read of T3 Code's store is CR-537's.

## Decisions of `02-answers.md` and where this specification carries them

| Answer | Where |
| --- | --- |
| Q1 same value as Claude Desktop, full audit | areas 1, 2, 6 |
| Q2 the operator does everything on the sandbox | area 4 |
| Q3 the Chief of Staff launches, remote, unattended, stops by itself | areas 3, 4 |
| Q4 $20, one raise to $30, then trash; past that, failed | area 4 |
| Q5 release waits for a complete passing run | area 5 |
| Q6 report and claims as on Claude Desktop, PR, owner merges | area 5 |
| Q7 all campaigns, `evals-rework` its own CR (narrowed by Q17) | areas 1, 3; out of scope |
| Q8 both hosts, a step per host, host named | area 3 |
| Q9 nothing cut | area 5 |
| Q10 untested rows put to the test | areas 4, 5 |
| Q11 the audit runs in the root project's environment, no second copy of the store reading | areas 2, 6 |
| Q12 the operator's last line in its thread; the launching Chief of Staff tells the owner; no other channel | area 4 |
| Q13 a CR trashed after a second `budget:` ask makes the run incomplete; a `not run` judge row does not | area 5 |
| Q14 the `proved` marks go in the report PR; `just check` run in that worktree | area 5 |
| Q15 the owner's yes covers the whole preparation, reset included, on the named eval sandbox only | area 3 |
| Q16 the report PR is the only writer of `claims-v0.16.0.md`; CR-524 waits and takes it; a note on CR-524 | area 5; out of scope |
| Q17 `ticket-summary` not ported; the campaigns are `real-foreman`, `real-direct`, `full`, `claude-planted`; report and claims files named as `main` has them; `evals-rework` rebases on this CR | areas 1, 3, 5, 6; out of scope |
| Q18 one CR, the Driver works the areas in parallel through its workers; if it blocks on rounds it stays in the batch | goal; "What changes"; area 6 |
| Q19 no change to the CLI; no public name added; a need for one is a stop | areas 2, 6; out of scope |
| Q20 the main checkout does not change during a run: the launch is conditioned on `status`, stated in the yes ask; the report PR merged after the run | area 3; "The proving run" |
| Q21 the stop reaches the owner through `run-watcher` and `message-session`, both untested and put to the test; an unnoticed stop fails the run | areas 4, 5 |

## Out of scope

- `evals-rework` (host-named campaigns, P1, which deletes `ticket-summary` with its kit and setup case,
  and renames the report and claims files), `415-eval-operator-from-phone`, `prove-eval-kit-on-host`.
- The `ticket-summary` campaign (its runbook, kit folder, setup case, dry-run case and README lines stay
  as they are) and the `copilot` campaign with Copilot's audit; the situation quiz (`quiz.py`) and the
  behaviour measure (`behaviour.py`), which stay Claude Code only.
- The CLI (`skills/chantier/scripts/cli/src/`): no change at all, no public name, no new command, no new
  notification channel (answers 12, 19); nothing of CR-524 or the release (its note, its claims-file
  wording, is the Chief of Staff's, answer 16); T3 Code's own settings or store (read-only);
  `sandbox.py`'s code (answer 15 changes who runs it, not it).
- Other providers than the Claude one on T3 Code: a thread with no Claude transcript is `unknown`
  as in CR-537, never audited from a guess.

## The proving run

Not a deliverable of this CR's PR: after the merge, with the main checkout fast-forwarded and nothing
else changing it, the Chief of Staff launches `real-foreman` in stack mode from T3 Code on the owner's
yes. The launch conditions of area 3 hold first: `status` shows no other PR of any batch of this
machine's chantier checkout able to merge, batch-33 holds no other open PR to merge, the owner merges
nothing on chantier's repository until the run ends, and the yes ask says so (answer 20). Under that yes
the Chief of Staff runs the preparation as area 3 says (automations as T3 Code has them, no board left,
`sandbox.py reset --yes` on the named eval sandbox after reading its plan, `setup.py … --host t3code`).
CR-524 waits for the passing report and `claims-v0.16.0.md` (answer 16).

## Evidence that proves it

- `just check` passes on Linux, macOS and Windows; `just eval-dry-run` passes at the pushed head, its
  output the Verifier's evidence, with the `t3code` cases of area 6 named (AGENTS.md; evals README
  "Changing the kit").
- An independent review of the whole campaign path (setup, a run, the audit, the judge) by a reviewer that
  did not write it, before the merge (evals README, "Changing the kit").
- One read-only trial of the new audit reading on this machine's real T3 Code batch (batch-33's
  transcripts and the store), run with the command the runbooks give (`uv run --project <this checkout>
  python evals/kit/audit.py …`), reported in the PR: the steering session and each recorded Driver found,
  none left out, the agent counts equal to the batch's `agent` events, no "Not audited" line.
- No file under the CLI's `src/` is in the diff (`git diff --stat origin/main` shows none): that is why
  `just scenario`'s long gate and the long gate Windows run are not owed (AGENTS.md: a docs or eval-kit
  change alone needs none). If a CLI file is in the diff, the change is wrong (answer 19).
- A check that guards a shipped file reads it at the head under test: the audit's allow-list of roles
  reads `skills/chantier/roles.yaml` and the agents' windows read `agents/*.md` at the head, as today, and
  the T3 store reading is the head's `chantier/costs/t3code.py`, never a copy.

## Known gaps

- Every T3 Code host row the port relies on for the run (`start-foreman`, `run-watcher`,
  `message-session`, folder trust, the settings file) is untested; the first run puts them to the test
  (answer 10).
- The T3 Code equivalent of Auto-fix, if there is one, is unknown until read.
- The T3 Code prompt form that starts the operator's skill is unproved until the run.

## Questions for the Chief of Staff

None: answers 11 to 15 settle the five questions of the first draft, and answers 16 to 21 the six
points of the spec critic (the claims file's single writer, `ticket-summary` dropped from the port, the
one-CR scope kept, the CLI-change clause deleted, the main checkout's launch condition, the host rows the
stop notice relies on).
