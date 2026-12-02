# CR-549 round 1, set D: runbooks, evals README, scorecard, CONTRIBUTING

Files changed (worktree, not committed): `evals/README.md`, `evals/real-foreman/RUNBOOK.md`,
`evals/real-direct/RUNBOOK.md`, `evals/full/RUNBOOK.md`, `evals/claude-planted/RUNBOOK.md`,
`evals/SCORECARD.md`, `CONTRIBUTING.md`. No other file touched. The `copilot` and
`ticket-summary` runbooks and the README's lines on them are unchanged.

## What changed

- `evals/README.md`
  - Intro: the Claude campaigns run from Claude Desktop or T3 Code; each report names its host;
    only runs of the same host compare line by line.
  - Prerequisites: the host item (Claude Desktop or T3 Code), `just install-t3code-skills` on
    T3 Code, the trust step and the desk scoped to Claude Desktop, T3 Code's trust unknown (row
    `workspace-trust`), no desk on T3 Code; PR automations: none known on T3 Code.
  - "Run a campaign": the T3 Code thread as a start, for the four campaigns.
  - "A sandbox campaign": the area 3 table (preparation, operator's session, Foreman, PR
    automations, folder trust, message limit, heartbeat and watcher, remote); the preparation on
    T3 Code under the owner's yes with the two limits (named sandbox, plan read; never chantier's
    repository); the launch condition (status first, stated in the yes ask; report PR merged after
    the run); setup with `--host t3code`; the operator's thread (`t3_project_create`,
    `t3_thread_launch`, `workspaceStrategy` root, the skill prompt form, unproved until the run);
    the operator's first act before `preflight` (`CHANTIER_CONFIG_HOME`, the allow rules, `gh` for
    claude-planted; else stop, failed, setup fixed); new bullet "The operator's rules" (both hosts:
    what it does, unattended, a step not doable is a failed run, the stop line's four parts, the
    Chief of Staff's 30-minute `run-watcher` check with `t3_thread_read`, `message-session`
    relied on, an unnoticed stop fails the run); Auto-fix: none known on T3 Code, the report
    records what it saw; budget: $20, one raise to $30, then trash (run incomplete), past it
    failed; the audit's two commands; new bullet "The verdict" (complete and passing; trash after
    a second ask = incomplete; judge `not run` not a failure); the report: host named, owner
    merges after the run, claims file in the same PR (its only writer), host rows section and
    `proved` marks in the same PR, `just check` in that worktree before the PR; the message limit
    on T3 Code: none known, J15 `not seen` if none.
  - Staged campaign: the T3 Code thread on this checkout. "Before you start": Auto-fix none on
    T3 Code; settings on `--host t3code` (no `set_monitor`, PATH for claude-planted, unproved
    whether the provider reads them). "The host's limits": a T3 Code paragraph. The steps: setup
    `--host t3code`, the T3 audit command. Report template: host in `## The run`, same-host
    comparison, a `## Host rows` section (T3 Code run only).
  - Kit table: `setup.py` (`--host t3code`), `audit.py` (T3 store via the CLI's reader, root env
    command, host mismatch fails), `dry_run.py` (the `t3code` cases, described generally).
- `evals/real-foreman/RUNBOOK.md`: a Host row; Start split into "On Claude Desktop" / "On T3 Code"
  (launch condition, preparation, operator thread, first act, Foreman by `start-foreman`) / "The
  operator" (rules, stop line, 30-minute check); Auto-fix per host; budget $20/$30/trash; the
  10-message section scoped to Claude Desktop; the verdict paragraph; the audit per host; report
  (host, owner merges, claims, host rows, `proved`, `just check`).
- `evals/real-direct/RUNBOOK.md`: Host row; T3 Code start by reference to real-foreman's with
  `direct`; operator's rules; Auto-fix per host; budget; limits on both hosts; T3 host rows in
  "What it proves"; the audit per host; report as real-foreman's.
- `evals/full/RUNBOOK.md`: Host row; T3 Code start paragraph; Auto-fix per host; the audit's uv
  line per host (it had none); incomplete on a trash; the 10-message section scoped; report.
- `evals/claude-planted/RUNBOOK.md`: T3 Code start paragraph; setup `--host t3code`; an "Audit"
  row with the uv line per host (it had none); turn 12 points at it; report host and T3 extras.
- `evals/SCORECARD.md`: opening names T3 Code and same-host comparison; C10 and J29 stay by hand,
  J15 `not seen` when no send is refused.
- `CONTRIBUTING.md` line 357: the scorecard for the Claude campaigns run from either host.

Command forms written: setup `uv run --no-project python evals/kit/setup.py <campaign>
<workspace> --host t3code`; T3 audit `uv run --locked --project <this checkout> python
evals/kit/audit.py <workspace> [--sandbox]`; Claude audit keeps `uv run --no-project`. The
prompt form described matches set A's `prompt_line` (read in the worktree): "Invoke the skill
`chantier:chief-of-staff` with the argument ... and follow the runbook at ...".

## Checklist

- docs/hosts.md: done, no change; no sentence sends evals to Claude Desktop (line 51's
  "Recommended on Claude Desktop" is about Remote Control, still true).
- docs/release-process.md: done, no change; nothing false after the change.
- PR automations on T3 Code: done; `hosts/t3code.json`, `docs/hosts.md` and
  `docs/proofs/t3code.md` name no PR automation or per-PR monitor, so the runbooks say "none
  known" and the report records what the run saw.
- Folder trust, message limit: done, as area 3 (row `workspace-trust` untested; `message-limit`
  names only `send_to_user`'s 4,000 characters, `t3_thread_send` untested).
- copilot and ticket-summary runbooks and README lines: done, unchanged.

## Gates

- `just check`: first run failed in mypy with `OperationalError: database is locked` (the
  worktree's mypy cache held by a concurrent coder's run); `just test` alone then passed (3395
  passed, 39 skipped); `just check` rerun: pass (ruff, mypy, lint, 3395 passed / 39 skipped,
  release-notes ok).
- `just eval-dry-run`: not run (no kit file of mine; set C's cases may not be in yet).

## Open points

- Working-copy files are CRLF through `core.autocrlf=true`, as every file of the checkout; the
  index stays LF.
- The kit table's `dry_run.py` row names the `t3code` cases generally; set C may want the exact
  case names there.
- The SCORECARD note lists C10, J29 and J15 from the investigation; set B's final list of rows the
  audit cannot score on T3 Code (J1, J17 handling) should be checked against it.

## Hand-over

Next round: align the dry-run row and the SCORECARD note with sets B and C's final behaviour, then
run `just eval-dry-run` at the head.
