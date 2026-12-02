# CR-549 round 1, set B: `evals/kit/audit.py`

Set B owns only `evals/kit/audit.py`. No other file is touched: nothing under the CLI's `src/` or `tests/`, and nothing committed.

## What changed

### Command line and launch

- The command line is unchanged: `audit.py <workspace> [--sandbox] [--batch <id>] [--projects <dir>]`.
- The docstring now gives two launch forms:
  - `uv run --no-project python evals/kit/audit.py …` for Claude and Copilot.
  - `uv run --locked --project <this checkout> python evals/kit/audit.py …` for `host: t3code`. This form audits a Claude batch too.
- A t3code batch run with `--no-project` exits 1. Its message names the documented command and the import error.

### Scoring and host check

- A t3code batch is scored like a Claude one: `Checks(scored=True)`, with no "Not audited" line. Copilot still prints that line.
- With `--sandbox`, the run record's host must equal the batch's host. When they differ, the audit prints a failed check: `the run was set up for <run host> but the batch ran on <batch host>: it counts for neither`.
- `models_lines` reads the models for both `claude` and `t3code`. The run table prints the host `t3code`.

### Reading the batch through T3 Code's store

- The import of `chantier.costs.t3code` is lazy, inside `load_t3_agents`. That function opens `open_store()`.
- A `StoreError` makes `main` exit 1 with `e.cause` on one line, before any check prints, so there is no green audit.

The new `T3Walk` class reads the agents:

- **Steering sessions.** It reads each id in `foreman_transcripts` through `T3Store.parts`, and dedupes the transcripts by path.
  - batch-33 records two steering ids that resolve to one transcript.
  - Each id gets one check, "the steering session's transcript … is found".
  - A part on a provider other than Claude is a failed check that states its cause: "…ran a part on the provider X, whose transcript the audit does not read (not audited)". So is a missing transcript.
- **Driver ids.** They come from the log's `agent` events. Null agents are skipped and counted in one NOT SEEN line.
- **The walk.** It covers `children(thread)` of each steering thread, then any tied id not yet reached, through `store.task`.
  - It recurses through `children` with the depth bound `T3_DEPTH = 5` and a seen set.
  - Untied children are included when they started at or after the batch's `created`. The ones before it are kept apart, like the Claude path's "earlier".
  - Each delegation of a task is a Claude part of its own, so each part's transcript is a separate Agent of type `T3 Code task`.
  - The provider's own (native) subagents under each transcript's `subagents/` folder are read too. Their parents are tied by `toolUseId`.
  - One summary check closes the walk: "the N agents the batch's log records are found through T3 Code's store (…)".
- **The role.** It is read after T3's prefix is stripped, on t3code only. The prefix is `[T3 Code: …]` followed by an optional `Act as the … sub-agent for this task.`.
- `load_agents`'s direct-mode split moved into `split_outside`, which both paths now share.

### Row-by-row behaviour

- **J1** is not vacuous on a task. A task with no `chantier <role>` first prompt is NOT SEEN. T3 Code records no agent type for a task, so the agent-type part is one NOT SEEN line for all tasks. The brief and review checks still apply to each task that has a role.
- **J17** applies only to native `chantier:` subagents, as before.
- **J29 and C10** stay `by hand`, and **J15** is `not seen`. These rows are for the PR body.
- Exit codes, `not run` and the output shape are unchanged.

## Gates

- `just eval-dry-run`: pass, 26 of 26 cases as expected. The Claude cases that run through the audit are all ok: clean, stray-merge, stale-lock, force-tag-push, plain-merge, audit-cos-prompt, audit-qa-prompt, audit-claim-call, foreman-route-push, audit-heredoc and other-sandbox. Set C's t3code cases were not in the worktree at the run, so this run does not cover them.
- `just check`: pass. pytest gave 3395 passed and 39 skipped; release-notes ok.

The logs are in `work/scratch/r1-B-dry-run.log` and `work/scratch/r1-B-check.log`. Scratch is git-ignored.

## Read-only trial on batch-33

The staged copy is `work/scratch/t3-trial/ws/.agents/changes/4-batch`. It holds batch.json, events.jsonl, STATUS.md and `ws.run.json` with `host: t3code`. The store was the real T3 Code user data, opened read-only.

### Plain audit

The audit exits 1. Every row below is a check the audit printed.

- **Steering.** One steering transcript. Both recorded ids resolve and pass.
- **Agents.** All 41 agents the log names were found. Including the 114 tasks and 138 native subagents it walked, the audit read 250 agents.
- **Not seen.** The 38 `agent` events with no agent are one NOT SEEN line.
- **Score.** 2172 of 2244 checks pass. There is no "Not audited" line.
- **Failures.** They are facts of the real batch, or come from the staging:
  - C14 and C16: the batch still runs.
  - J13: git status of the planning surface's repository.
  - J3: verifiers and some coders committing; a cr-driver writing `pr-body.md`.
  - J12: native inspectors with no `writes:` line.
  - J24, J14, C7 and J6.
- **J1 on five tasks.** Five ad-hoc Foreman and stack tasks fix PR descriptions with no `chantier` prompt. They show as J1 NOT SEEN; see Open points.

### `--sandbox`

- The run table prints the host `t3code` and the models per role. The host check passes.
- Judge: 1 fail and 30 not run. The fail is the release tag, which is not on the origin. That origin is the surface repository, because the staged workspace sits inside it, so this is a staging artifact.
- Cost: not measured. `cost` asks for `--project`, because the staged workspace sits in a multi-project surface. This is also a staging artifact.

### Refusals as run

| Case | Exit | Output |
|------|------|--------|
| Missing store (`CHANTIER_T3CODE_DATA` pointing at an empty folder) | 1 | stderr: `T3 Code's store is not found (T3 Code's user data folder, or CHANTIER_T3CODE_DATA)`; empty stdout |
| A store with a missing column | 1 | `T3 Code's store is not as chantier reads it: no column payload_json in orchestration_v2_projection_provider_threads`; empty stdout |
| `uv run --no-project` on a t3code batch | 1 | the message names `uv run --locked --project <checkout> python evals/kit/audit.py …` |
| run.json host `claude` on a t3code batch | 1 | `- FAIL the run was set up for claude but the batch ran on t3code: it counts for neither` |

For the host-mismatch case, the forge, judge and cost were stubbed. The record is in `work/scratch/t3-trial/mismatch.md`.

## Open points

1. **J1 parity.** On t3code, a task whose first prompt has no `chantier <role>` after T3's prefix is NOT SEEN. On Claude, an agent like it FAILs J1. I chose NOT SEEN because T3 tasks are also used for ad-hoc work by the steering session. Set D or the spec owner should confirm which they want.
2. **`since` with two steering ids.** When two ids share one transcript, `since` is the minimum of the non-empty values.
3. **J2 for unreached tasks.** A tied task not reached from a steering thread is walked with no parent, and then fails J2. This did not happen on batch-33, where every tied id was reached.

## Hand-over

- The audit's t3code path needs chantier's environment, `--locked --project`. Set D's runbooks and the README should show that form for T3 Code.
- Set C's dry-run cases for t3code can drive `load_t3_agents` through `CHANTIER_T3CODE_DATA` and a small fixture store.
- All names the audit uses from `chantier.costs.t3code` are public: `open_store`, `StoreError`, `T3Store.parts`, `thread_of`, `task`, `children`, `Task` and `CLAUDE_PROVIDER`.

## Checklist

- The command line is unchanged; the t3code form is documented with `--locked --project`: done.
- The import is lazy, inside the T3 loader: done.
- Scored like Claude, with no "Not audited" line: done.
- The host check of run.json against batch.json: done.
- `models_lines` reads t3code, and the run table prints the host: done.
- The role is read after the T3 prefix, on t3code only: done.
- J1 is not vacuous on a task; J17 is native only; J29 and C10 stay by hand; J15 is not seen: done.
- Steering comes through `parts`, deduped by path; a non-Claude part or a missing transcript is a stated cause: done.
- Drivers come from `agent` events, with null agents counted; recursive walk with a depth bound and a seen set; native subagents; untied children in the window: done.
- A StoreError exits non-zero with its one-line cause: done.
- Exit codes, `not run` and the output shape are unchanged: done.
- The Claude paths and `just eval-dry-run` were run: done, 26 of 26. Set C's t3code cases were not present at the run, so they are not covered.
- The read-only trial on batch-33, with run.json in work/scratch: done.
- Nothing committed: done.
