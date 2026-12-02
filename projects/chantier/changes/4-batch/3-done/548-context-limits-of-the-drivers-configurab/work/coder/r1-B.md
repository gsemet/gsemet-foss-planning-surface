# Round 1, coder B: measuring and recording, scenario

## Checklist

1. done: `take` (`_record_take`, so a re-take records anew), `_take_stack` and `agents set O-k`
   (with an agent) record `context_limits {autocompact, maximum, layer}`, where layer is the
   maximum's layer. If the limits cannot be read (a ChantierError or problems from
   `read_limits`), the key is left unset and the take goes on, never refused.
2. done: `context_line(repo, d, agent)` keeps its signature. It prints the S4 line, plus:
   - `(setting <a> does not reach this agent)`;
   - `(current settings)` when no limits are recorded;
   - `does not compact` for a host in `NO_COMPACT`;
   - ` [<layer>]` when the layer is not `defaults`;
   - `; maximum reached` when tokens > maximum.

   A `not measured` line carries the limits too.
3. done: `phase` prints `["ok", context]` for `release`, else `["ok"]`.
4. done: `lease O-k renew` adds the `context:` line for a QA order with an agent; `lease stack renew`
   and a CR's renew stay a single line.
5. done:
   - scenario `phase CR-101 inspector` expects `["ok"]`;
   - a new `phase <rel> release` check in `release`;
   - the driver_liveness `note` lines carry the limits;
   - the card figure check now looks for no figure and for "`; maximum reached`".

   The new case `context_limits` (unit qa-driver, section 12d) covers:
   - W1 shown by `open`, which is not blocked;
   - `take` recording `{300000, 4000, repository}`;
   - `note` past the maximum, ending `; maximum reached`;
   - `lease O-k renew` on a QA order with a recorded agent.

   One Coverage bullet was added in scenario/README.md.
6. done: new `tests/test_context_line.py`; `tests/test_cli_runs.py` expectation updated.

## Choices to review

- New module `commands/context_size.py`, outside my file list: driver.py was at the 400-line cap
  (test_code_targets). It holds:
  - `KEY`, `NO_COMPACT`;
  - `current_limits`, `record_limits`;
  - `limits_text`, `context_line`.

  driver.py re-exports `context_line` (`as` alias, `noqa: PLC0414`), because `delivery.py`, which
  I must not edit, imports it from there.
- `NO_COMPACT` is an empty constant in the code: the host references (`references/hosts/*.json`)
  have no capability flag for compaction. All three hosts compact today.
- `context_line` gets only an agent id. It finds the unit in this order:
  1. a CR (release-driver for a release CR);
  2. the stack;
  3. a QA order.

  An agent that no unit records (or no agent) reads the current settings, with `(current settings)`.
- The window reported for "autocompact" on Claude Code is the plugin agent's own window
  (`agent_window(role)`, coder A) when the role runs the plugin's agent; otherwise the setting.
- Scenario qa-driver budget left at 255 s (it ran in 161.6 s with the new case), so the README's
  budget table did not change.

## Gates run

- `uv run --no-sync pytest -n auto` on these test files: 132 passed, 1 failed (`test_code_targets`:
  `src/chantier/playbook/edit.py: over 400 lines`, coder D's file, not in my list):
  - test_context_line, test_cli_runs, test_leases, test_lease_commands, test_lease_hold;
  - test_code_targets, test_brief, test_driver_prompt.
- `tests/test_scenario_coverage.py`: pass.
- ruff format and check on `src/chantier/commands` and the tests: pass. mypy strict (dev group):
  no issues.
- `just scenario --unit qa-driver`: 98/98 checks, 161.6 s (the new case included).
- `just scenario --unit parallel --unit release --unit stack --jobs 3`: parallel 311/311,
  release 218/218, stack 292/292, all ok.

## Not run

- The whole `just check` (on the brief's word).
- The other scenario units (gates, series-deps, direct, surface-board, gitlab).
- Copilot or T3 Code for real: their `not measured` lines are covered by unit tests only.
