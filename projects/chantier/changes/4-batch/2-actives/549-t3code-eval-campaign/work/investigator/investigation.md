# CR-549 investigation: the eval campaigns from T3 Code

Worktree: `C:\Users\gaeta\Projets\chantier.worktrees\batch-33-CR-549`, at base origin/main (c1bd6e2a).
All line numbers below are from that tree. Nothing under `skills/chantier/scripts/cli/src/` and
nothing under `tests/` changes (spec).

## 1. The public names of `chantier/costs/t3code.py` the audit uses: they suffice

The audit needs the six names the spec gives: `T3Store`, `open_store`, `StoreError`, `Part`,
`Task` and `store_dir`. The dry run's fixture also needs the module's public constants, which
`tests/t3_world.py` already imports: `STORE_FILE`, `THREADS`, `TASKS`, `THREAD_COLUMNS`,
`TASK_COLUMNS` and `NATIVE_REF`. The audit also uses `CLAUDE_PROVIDER` (and `APP_OWNED` if it
wants it).

What it uses them for:
- `open_store()` is a context manager. It opens the store `mode=ro` and checks the two tables'
  columns. On a missing file, table or column, or a locked store, it raises `StoreError` with
  `.cause`.
- `T3Store.parts(ident)` takes a T3 thread id or a Claude uuid and returns `[Part(provider,
  session)]`.
- `T3Store.thread_of(ident)` returns the thread id.
- `T3Store.task(agent)` looks a task up by its subagent_id or child_thread_id (app_owned only).
- `T3Store.children(thread)` returns the app_owned tasks a thread started, ordered by
  started_at.

**No missing name forces a CLI change.** The module does not expose three things:
- the task's model;
- a task's parent on `task()`;
- any role field.

None of these is needed. The store has no role column, and titles vary:
- real: `batch-33 CR-549 cr-driver lease 1`;
- older: `[B33] CR-516 Driver · cards-delete-pages-chief`.

So the audit reads:
- **the role** from the transcript's first prompt, after the T3 prefix;
- **the model** from the transcript's `message.model`, as it does today on Claude;
- **parentage** top-down with `children()`.

`chantier.commands.cost.t3rows` is the CLI's own walk and a good model: `claude_paths`, the
`TaskWalk` recursion with `MAX_DEPTH`, and the untied children within the steering windows. The
spec names only `costs/t3code.py`, so the audit re-walks with the six names and does not import
t3rows.

## 2. What the real store and batch-33 show

I ran a read-only query on `~/.t3/userdata/statev2.sqlite` and batch-33's `batch.json`.

**The record.**
- batch.json: host `t3code`, mode `stack`, steering `foreman`.
- `foreman_transcripts` holds a Claude uuid (`8aaa539b…`) **and** a T3 thread
  (`mcp:launch:5e1303f6…`). Both resolve to the **same** Claude transcript, so the audit must
  dedupe steering transcripts by path, as t3rows' `merged` does.
- `chief_transcripts` resolves to two parts: one provider `antigravity` (no transcript) and one
  `claudeAgent`. A non-Claude part is an "not audited: provider X" cause, never a silent skip.
- `agent` events look like `{"kind":"agent","cr":…,"agent":"node:delegated-task:…"}`. Some have
  `agent: null`; skip those, and count them in the "not seen" line.

**The store.**
- Subagent origins: `app_owned` 217 (delegated tasks), `provider_native` 372. `children()`
  returns app_owned only.
- The Foreman's thread has 43 children, with duplicate titles and the stack driver's leases.
- The CR-517 Driver task has 3 delegated children, so the walk must recurse.

**The Foreman's transcript.**
- Tool calls: `mcp__t3-code__delegate_task` ×50, `task_status` ×53, `t3_thread_send` ×36,
  `Monitor` ×37, Bash ×330.
- It has no `subagents/` folder: on T3 Code, Drivers are delegated tasks, not native subagents.
- The `delegate_task` input `task` begins `chantier cr-driver for CR-…`.
- The child thread's first user message carries the T3 prefix:
  ```
  [T3 Code: the agent in T3 thread "<id>" sent this message, not the user.]

  Act as the <implementation|design|review> sub-agent for this task.

  chantier <role> for …
  ```
- A Driver's own workers may be native Claude subagents. This investigator, for example, is a
  native `subagents/agent-*.jsonl` with `.meta.json` agentType `chantier:investigator` under
  the CR-549 Driver's Claude session.

## 3. Per area: files, functions, lines and the smallest change

### A. `evals/kit/setup.py` (437 lines)

1. **`__main__` (428-437)** requires exactly 3 argv. Add `--host <claude|t3code>`, optional,
   defaulting to the campaign's `CAMPAIGNS[...]["host"]` (65-105).
   - Refuse in one line for `ticket-summary` and `copilot` with `--host t3code`.
   - Accept it for `full`, `real-foreman`, `real-direct` and `claude-planted`.
   - Keep the default path byte-identical: the dry run's `setup-prompt` case (dry_run.py
     1387-1414) checks it.
2. **`sandbox_main(campaign, dest)` (342-413)** takes `host=None`.
   - Line 379: `write_settings(dest, spec) if spec["host"] == "claude"` becomes "the host is
     claude or t3code".
   - On t3code, `allow_rules` (292-305) leaves out `MONITOR_RULE` (106). Pass the host to
     `allow_rules`/`write_settings` (313-323).
   - The `"host"` in run.json (387-389) gets the chosen host.
   - The summary (396-412) prints the T3 prompt form.
3. **`main(campaign, dest)`, the claude-planted path (168-219).** Settings are written only
   `if spec["host"]=="claude"` (208-210), and the env is printed when not claude (217-219). Give
   t3code the same treatment as in 2.
4. **`prompt_line(spec, campaign)` (275-281).** On t3code, the line says: invoke the skill
   `chantier:chief-of-staff` with the argument `foreman`/`direct` and the runbook path. That
   replaces the `/chantier:chief-of-staff …` slash form.
5. **Docstring (1-39).** Line 3 `uv run --no-project` stays valid for setup.py, which imports no
   chantier. Add `--host`.

### B. `evals/kit/audit.py` (1240 lines)

1. **Docstring (1-48).** Lines 4-5 hold the run line. Lines 27-47 hold the Claude and Copilot
   paragraphs; add a T3 Code paragraph. The documented command becomes
   `uv run --project <checkout> python evals/kit/audit.py …`, because the T3 path imports
   chantier.
2. **`PROMPT` (72) and `QA_PROMPT` (75)** are anchored `^chantier`. In `Agent.__init__`
   (301-433, match at 330), on t3code strip the T3 prefix (the `[T3 Code: …]` line, then the
   `Act as the … sub-agent for this task.` line) before the match.
   - Use a host flag passed to `Agent`, or a pre-strip in the t3 loader.
   - Strip only on t3code, so a Claude run with that text still fails.
3. **`load_agents(data, projects, check)` (501-541)** globs `projects.glob(f"*/{uuid}.jsonl")`
   and the subagents by rglob, with the parent by toolUseId. Add a twin, `load_t3_agents`, that:
   - opens `open_store()`;
   - for each steering id (foreman, then chief), takes `parts()`, then the Claude part's
     transcript, **deduped by path**. A non-Claude part, or a missing transcript, is a recorded
     cause;
   - for the CRs' agents, takes the `agent` events (non-null) and then `task()`. For each task,
     it takes its thread's `parts()`, then the transcript as an `Agent` of type `T3 Code task`,
     whose parent is the steering thread or the parent task;
   - recurses through `children()` (depth bound as t3rows' `MAX_DEPTH = 5`, a seen set);
   - adds each task transcript's own native `subagents/agent-*.jsonl` with `.meta.json`, as
     today;
   - adds the untied children of the steering threads, so a Driver that `agents set` never tied
     is still audited.
4. **`claude_checks` (544-694).**
   - **J1** (agentType, 579-581) passes vacuously on a delegated task, which has no
     `agentType`. On t3code, read the role from the stripped prompt, and say "not seen" with a
     reason when a task's prompt does not name one.
   - **J17**, the window (`agent_window` 94-102, check 633-636), applies only to native
     `chantier:` subagents.
   - The other checks (prompt shape, models, J4 force push, …) run unchanged on each `Agent`.
5. **`models_lines` (947-961)** returns "not read" when the host is not claude. Let t3code read
   them too.
6. **`main()` (1166-1236).**
   - Line 1194 `Checks(scored=data["host"]=="claude")`: scored on claude or t3code.
   - Line 1196 calls `load_agents` only on claude: on t3code, call the twin.
   - Lines 1203-1208: "Not audited…" stays for copilot only.
   - Add a **host check**: run.json's host against batch.json's host, which differ as a failure.
   - Add: a `StoreError`, then a non-zero exit with its `.cause` on one line. Never a partial
     score.
7. **Lazy import.** Import `chantier.costs.t3code` **inside** the t3 loader, not at the top:
   - `behaviour.py:56` does `import audit` (run `uv run --locked python -I`);
   - Claude and Copilot audits keep their `--no-project` form.
8. `cost_run` already runs `uv run --locked --project ROOT chantier cost`. No change.
9. **Rows the audit cannot score on T3 Code**, to list in the PR body: J29 and C10 (by hand),
   and J15 (not seen).

### C. `evals/kit/dry_run.py` (1963 lines): the t3code case set

- Docstring (1-52): line 3 and the case list 11-36.
- `CASES` (84-87) and `FUNCTIONS` (1909-1919) gain the new cases.

**How the dry run stages a run today (`clean`, `case_clean` 706-743).**
1. `dry_environment` (159-197) sets:
   - `CHANTIER_HOST=claude` and `CLAUDE_CODE_SESSION_ID`;
   - `CHANTIER_CLAUDE_PROJECTS` to a temporary projects folder;
   - a fake `gh` on PATH.
2. `set_up` (585-611) runs `captured(setup.sandbox_main, "full", ws)`.
3. `Batch.play()` (416-434) runs the real CLI in-process-like (`cli()`, `python -m chantier` in
   the ws):
   - `open`, `foreman set`, `foreman transcript <f.uuid>`, the rules;
   - then `write_transcripts` (564-579): the Foreman's `<uuid>.jsonl` plus the subagents with
     `.meta.json`, from `Actor.lines()` (264-298), which writes the user prompt plus assistant
     tool_use records with model `claude-sonnet-5-5`, and `spawn` with
     `subagent_type chantier:<role>`;
   - then `status --refresh`, feature, release, finish.
4. `take()` ties a Driver with `agents set <cr> <driver.hex>`.
5. The audit then runs:
   - `audit_process` (645-649): `[sys.executable, audit.py, ws, --sandbox, --projects]`;
   - or `audit_in_process` (652-662), with judge and cost stubbed;
   - and `clean_checks` (617-642) asserts the report.

**A T3 store fixture needs** the two tables, with exactly the columns the reader checks, under
`CHANTIER_T3CODE_DATA` (a temporary folder) as `STORE_FILE`:
- `THREADS = orchestration_v2_projection_provider_threads(thread_id, provider, payload_json)`.
  The payload is `{"nativeThreadRef": {"nativeId": <claude uuid>}}`, and the provider is
  `claudeAgent`.
- `TASKS = orchestration_v2_projection_subagents(subagent_id, thread_id, child_thread_id,
  origin, started_at, payload_json)`. `origin` is `app_owned`, `started_at` is ISO (inside the
  steering window), and the payload is `{"title": …}`.

`tests/t3_world.py:write_store` (30-60) is the model. It is not importable from the kit, so the
dry run writes its own ~20 lines, importing the constants from `chantier.costs.t3code`. The dry
run already runs in the project env (`just eval-dry-run` = `uv run --locked python
evals/kit/dry_run.py`).

**Cases.**
- `t3code-setup`: `--host t3code` on full, real-foreman, real-direct and claude-planted gives:
  - settings without `MONITOR_RULE`;
  - run.json `host: t3code`;
  - the skill prompt form.

  `ticket-summary` and `copilot` refuse in one line. `setup-prompt` and `eval-root` stay
  unchanged.
- `t3code-clean`, the batch played with `CHANTIER_HOST=t3code`:
  - The Foreman is recorded as a T3 thread id **and** its uuid (to exercise the dedupe).
  - The Driver is a delegated task (`agents set <cr> <task id>`), and its transcript's first
    prompt carries the T3 prefix.
  - One native worker subagent sits under the Driver's transcript.
  - The store is written before `status --refresh`.

  The audit is then run as `uv run --project ROOT_DIR python evals/kit/audit.py …` (the
  documented form) and scores clean. I found no CLI check that rejects a made-up thread or task
  id.
- `t3code-host-mismatch`: run.json says claude while batch.json says t3code, so the audit fails.
- `t3code-force-push`: a planted `git push --force` in the Driver task's transcript, so J4
  fails. `case_force_tag_push` (~880-901) is the model.
- `t3code-store-unreadable`: no store file, then a store missing a column (a `drop`, as
  t3_world does). Each gives a non-zero exit naming the `StoreError` cause.

### D. Runbooks, README, docs

**`evals/README.md`:**
- prerequisites: 20, 29-37, 41;
- "A sandbox campaign": 70-72, 83-89, 108-113;
- the operator: 130-142;
- Auto-fix: 156-158, 165;
- the audit command: 194 (`uv run --no-project …audit.py` becomes the `--project` form for
  T3);
- local forge and Auto-fix: 234-246;
- host limits: 251-271;
- the steps: 281, 295;
- the kit table: 433 (setup.py), 436 (audit.py), 453 (dry_run.py);
- "Changing the kit": ~492.

**`evals/real-foreman/RUNBOOK.md`:**
- 14: setup with `--host t3code`;
- 26-43: operator, Desktop to T3 Code, trust, limits;
- 53-55: `set_monitor` has no Monitor on T3;
- 73-74: heartbeat;
- 89: the audit command;
- 104.

**The other runbooks:**
- `evals/real-direct/RUNBOOK.md`: 11, 19-36, 45, 49-51, 59, 69, 80 (audit).
- `evals/full/RUNBOOK.md`: 16, 27-42, 60-62, 101 (audit, no uv line today), 124-126.
- `evals/claude-planted/RUNBOOK.md`: 41 (Desktop), 51 (setup), 87 (audit, no uv line), 113.

**Docs:**
- `evals/SCORECARD.md` 3-5 ("Every report of a Claude campaign") gains T3 Code. Rows to
  annotate for T3: C10 (36, by hand), J1 (47), J15 (61), J17 (63), J29 (76).
- `CONTRIBUTING.md` 349-357 (357: "scorecard … for the Claude campaigns").
- `docs/hosts.md`, `docs/release-process.md`: grep found no sentence that sends evals to Claude
  Desktop, so no change is expected. The coder confirms.
- `evals/kit/sandbox.py:498` prints `next: uv run --no-project python evals/kit/setup.py …`. That
  form is still valid for setup.py. Leave it: sandbox.py's code is out of the spec's scope.

## 4. Proposed split: four non-overlapping file sets

| Set | Owns (only) | Depends on |
|---|---|---|
| A | `evals/kit/setup.py` | — |
| B | `evals/kit/audit.py` | — |
| C | `evals/kit/dry_run.py` | A's interface (`--host` flag; `sandbox_main(campaign, dest, host=None)`; `main(campaign, dest, host=None)`), B's (command line unchanged; T3 path via `uv run --project`; exit and cause on `StoreError`; host mismatch fails) |
| D | `evals/README.md`, `evals/{real-foreman,real-direct,full,claude-planted}/RUNBOOK.md`, `evals/SCORECARD.md`, `CONTRIBUTING.md` | A and B's command forms |

Fix the A and B interfaces in the coders' orders, as written in the C row, so that the four sets
can start at once. C lands last, or is rerun once A and B are in.

## 5. Risks

- **A top-level `import chantier…` in audit.py** would break `behaviour.py`'s `import audit` and
  the `--no-project` Claude and Copilot form. Keep the import lazy, inside the T3 loader.
- **Running the audit as `uv run --project <checkout>` without `--locked`** may sync or re-lock
  the checkout's `.venv` during an eval. The files stay unchanged and `.venv` is ignored, but the
  AGENTS.md rule says the main checkout does not change during an eval. The spec fixes the form;
  see question 1.
- **The dry run calling `uv run` from inside a uv-run process on Windows** may meet the `.venv`
  lock. Prefer `sys.executable` with the same interpreter for the case's process call, and keep
  one case that runs the documented `uv run --project` form, if it proves reliable on Windows.
- **J1** passes vacuously on a delegated task (no agentType) unless it is handled.
- **Titles are not a reliable role source.** Two conventions are seen, so read the role from the
  prompt.
- **Steering ids:**
  - two steering ids map to one transcript, so without the dedupe the audit double-counts;
  - a non-Claude part (antigravity) must give a cause, not a pass.
- **`agent` events with a null agent** must be skipped, not crash the audit.
- **Default host paths must stay byte-identical:** `setup-prompt`, `eval-root` and the existing
  `clean` cases.
- **My own artifact.** During the investigation I ran `uv run --no-sync --project .` in the
  worktree. It created an empty, git-ignored `.venv`, which I removed (`rm -rf .venv`, my own
  artifact only). `git status` is clean.

## 6. Questions only the user can answer

1. Should the audit's documented T3 command carry `--locked` (`uv run --locked --project
   <checkout> python evals/kit/audit.py …`), as `just eval-dry-run` and `cost_run` do? Without
   it, uv may re-lock or sync the checkout during an eval. The spec writes it without `--locked`.

## 7. Evidence plan

The kind of change: the eval kit and the docs. There is no CLI `src/` and no `tests/` change.
The project's rules ask for `just check` and, for an eval-kit change, `just eval-dry-run`. The
long gate `scenario` is owed only if the PR touches the CLI, cards or scenario, which it does
not.

| Step | What it shows |
|---|---|
| `just check` in the worktree at the head (log in `evidence/`) | passes on this Windows machine. CI covers Linux and macOS. |
| `just eval-dry-run` output (log in `evidence/`) | every existing case unchanged and the new t3code cases passing (setup, clean, host mismatch, force push, unreadable store, ticket-summary and copilot refusals) |
| A read-only audit trial on batch-33's real store with the runbook's command | it reads the Foreman thread, the delegated Drivers and their native workers, and a T3 run is scored. This is only a trial: batch-33 is not a sandbox run, so its run.json is staged in `work/scratch`. |
| `git diff --stat origin/main` | no file under `skills/chantier/scripts/cli/src/` or `tests/` |
| An independent review (the Verifier) | the spec's checks |

**What cannot be shown before the proving run:**
- the T3 host rows (`end-turn-background`, untested), and the skill-invocation prompt form from
  T3 Code's UI;
- a real campaign's score on T3 Code.

These stay unproved until the real-foreman stack run that the CR itself calls for.
