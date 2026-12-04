# Round 1, set A: `evals/kit/setup.py`

Owned and changed: `evals/kit/setup.py` only (not committed). No other file touched.

## What changed

- CLI: `setup.py <campaign> <workspace> [--host claude|t3code]` (also `--host=<h>`, in any position).
  `parse(argv)` gives (campaign, workspace, host) or None (None prints the docstring, exit 1, as before).
- `campaign_host(campaign, host)`: None or the campaign's own host gives the own host; `t3code` is
  accepted for `T3_CAMPAIGNS = ("full", "real-foreman", "real-direct", "claude-planted")`; anything
  else raises `sandbox.Stop(USAGE, ...)`, one line, exit 1, before anything is printed, checked or
  created: `campaign ticket-summary runs on claude only: --host t3code is refused`,
  `campaign copilot runs on copilot only: --host t3code is refused` (copilot also refuses
  `--host claude`; `full --host foo` says `runs on claude or t3code only`).
- `start(argv)` parses `--host` itself (the dry run's `setup.start([campaign, ws])` calls stay valid),
  checks the host first, then the eval root.
- `sandbox_main(campaign, dest, host=None)` and `main(campaign, dest, host=None)` take the host and
  check it first (so a direct call from the dry run refuses the same way, with empty stdout).
- `allow_rules(spec, host=None)` and `write_settings(ws, spec, host=None)`: `MONITOR_RULE` only when
  the host is not `t3code`. Settings are written for `SETTINGS_HOSTS = ("claude", "t3code")`: same rules
  but the monitor one, same `CHANTIER_CONFIG_HOME`; claude-planted writes the same `env` (PATH with the
  local forge first) on t3code.
- run.json `host` is the chosen host; the summary prints `host      t3code` only when the host differs
  from the campaign's own (so the default output stays byte-identical); on t3code a `T3_UNPROVED` line
  (allow rules, CHANTIER_CONFIG_HOME, workspace trust unproved, host rows allow-rules and
  workspace-trust; the operator shows CHANTIER_CONFIG_HOME set and the rules applying before
  `preflight`, else the run is failed; claude-planted adds the PATH and "`gh` the local forge's") is
  printed just before the `prompt` line, which stays the last line.
- `prompt_line(spec, campaign, host=None)`: on t3code, derived from the campaign's slash prompt:
  `Invoke the skill `chantier:chief-of-staff` with the argument `foreman` and follow the runbook at
  <absolute path>: run the chantier eval campaign real-foreman in <stack|parallel|series> mode.`
  (`direct` for real-direct). The slash form stays claude's. Computed before anything is created.
- Docstring: the `--host` usage and a paragraph on the host; the Claude-only remarks now say Claude and
  T3 Code, the monitor rule Claude only.

## Checks run

- Refusals through the real CLI (`uv run --no-project python evals/kit/setup.py ...`):
  `ticket-summary x --host t3code`, `copilot x --host t3code`, `copilot x --host claude`,
  `full x --host foo`: each one line, exit 1; `full x --host` and `full`: the docstring, exit 1;
  unknown campaign: unchanged message.
- claude-planted on both hosts, for real (a scratch eval root outside the repository, through a driver
  that only points `EVAL_ROOT_FILE` at it and calls `setup.start`, `--host t3code` and `--host=t3code`):
  exit 0; t3code prints `host` and the unproved line; `.claude/settings.local.json` holds the env with
  the forge first on PATH on both.
- full, real-foreman, real-direct, ticket-summary, copilot, default and `t3code`, against the dry run's
  local sandbox (`dry_run.dry_environment` + `World`, the fake forge; the real sandbox is not at its base:
  `main is at ac98749c, not 85f41399; branches other than main: chantier/batch-01/cr-101-delete-an-item`,
  so it was left alone, never reset), and the default path of each compared with origin/main's
  setup.py run the same way: exit, printed output, settings bytes and run.json (but `chantier`) all
  identical for all five campaigns. On t3code: run.json `host: t3code`, no `mcp__ccd_pr__set_monitor`
  (15 -> 14 rules for full, 3 -> 2 for real-*), the skill prompt form last. Log, home and temp paths
  scrubbed: `evidence/r1-A-setup-hosts.txt`.
- `just check` in the worktree (with the siblings' files as they were): pass, 3395 passed, 39 skipped,
  release notes ok. `evals/` is outside `just lint`'s scope (`ruff ... skills scripts`); a manual
  `ruff check` of the file shows only the file's pre-existing kinds of findings (line length over 100 in
  old lines, complexity of `main`/`sandbox_main` now a little higher); my new lines are under 101.
- `just eval-dry-run` not run: dry_run.py is set C's, being edited.

## Checklist (from the prompt)

- CLI `--host`, defaults, the four campaigns accept t3code: done
- ticket-summary and copilot refuse in one line, non-zero: done
- default path byte-identical: done (compared with origin/main's setup.py, five campaigns)
- `sandbox_main(campaign, dest, host=None)`, `main(campaign, dest, host=None)`: done
- run.json host, summary, prompt line carry the host: done (summary line only off the default)
- t3code settings without MONITOR_RULE, same CHANTIER_CONFIG_HOME, claude-planted PATH env: done
- T3 prompt form, slash form kept for claude: done
- unproved allow-rule and trust line: done
- docstring `--host`: done
- manual runs, four campaigns x two hosts and two refusals: done (outside the worktree)
- never commit: done

## Open points

- The exact T3 wording of the prompt is a proposal; the proving run fixes it (spec area 1).
- The Griller's form ("invoke the skill `chantier:griller`") is runbook text (set D); setup prints only
  the operator's prompt.

## Hand-over

Set C can call `captured(setup.sandbox_main, campaign, ws, "t3code")` and
`captured(setup.start, [campaign, ws, "--host", "t3code"])`; a refusal gives code 1 and
`setup.py: campaign <c> runs on <host> only: --host t3code is refused` on stderr, empty stdout.
`setup.allow_rules(spec)` keeps its one-argument call (the eval-root case uses it).
