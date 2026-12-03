# CR-576 investigation (what the specification misses)

Read at head 4c771a74. Nothing was run: no test, no CLI command. S = `skills/chantier/scripts/cli/src/chantier`, T = `skills/chantier/scripts/cli/tests`. The defaults file is `config/chantier.defaults.yml` (repository root).

## Traps: "no other change" does not hold

1. **Shipped values never become role settings.** `S/playbook/layers.py::load` returns `(None, [])` with no user file, and `judge` reads user layers only; the defaults give just `model` (comparison) and `escalation` (own map, `S/playbook/escalation.py::escalation_map`). Adding `effort: medium` to the defaults alone prints nothing. `effort` needs an effective map built like `escalation_map` (defaults, then user layers, resets honoured), with:
   - `S/plugin_files.py`: a read and a recorded accessor, like `read_escalation` / `recorded_escalation`;
   - `S/core/records.py:224` and `S/commands/opening.py` (`_read_configuration`, `_freeze_rules`): freeze it even with no user file. A record with none must give **no** effort (unlike `recorded_escalation`, which falls back to the defaults);
   - `S/playbook/lines.py`: `playbook_lines`, and `team_lines`, which returns `[]` when `resolved` is None and iterates configured roles only;
   - callers: `S/commands/rules.py` (`playbook`), `brief.py` (153, 243), `driver.py` (81), `facts.py` (129).
2. **Reset.** `layers._merge` records a reset only when a weaker *user* layer held the value (`if old:`), and the defaults are not merged. `effort: default` on a Driver would fall back to the shipped `medium`; the spec wants no effort and `[reset in <layer>]` (sections 1, 2, 3). A reset of a shipped-only value must be recorded and must suppress it. This differs from `model`, whose reset returns the shipped model. Decide too what `roles: default` and `<role>: default` do.
3. **Line caps** (`T/test_code_targets.py`: 400 lines a file, 50 a function): config.py 386, layers.py 383, plugin_files.py 400, brief.py 399, edit.py 400, driver.py 383. Put the effort code in a new module (e.g. `playbook/effort.py`); plugin_files.py and brief.py must not grow net.
4. **Copilot refusal and the board.** The board calls `judge(tolerate=True)`, where a role in `refusals` shows `start: refused`. Decide how an effort refusal appears there without changing `config_api.py` or `edit.py::KEYS`.

## ROLE_KEYS and role record readers

- `ROLE_KEYS`: only `S/playbook/config.py` (27, 178, 373-374). `_role` sends any unknown-but-listed key to `_role_list`, so `effort` needs its own branch.
- `layers._model_problems`: an effort-only role is kept with `start: plugin` (fine). `_labels` labels it without change.
- Others read named keys only and need nothing: `driver_prompt.needs_line`, `plugin_files.contract_lines`, `context_size.py:78`, `edit.py`, `config_api.py`, `cost/pricing.py`.
- `S/board/griller_host.py:122` builds the Griller's argv with agent and model, **no effort**: see the question below.

## Host rows, cards, tests that pin

- `T/test_host_rows.py`: `KNOWN = 54` becomes 55; the same capability order on the three hosts; 2 to 4 means per row, each at most 160 characters; no date, CR number, "trial", "proved" or "untested" in means; `roles` must be known roles. So Copilot's "none" row needs two lines, and full start rows must be reworded rather than extended.
- `docs/proofs/{claude-code,copilot,t3code}.md`: each needs a `## effort-at-start` heading at the row's position (`test_every_capability_is_a_heading_in_the_proof_file`). The spec does not name these files.
- `T/test_host_rows.py::test_the_t3code_driver_starts_by_delegate_task_and_its_worker_by_agent` pins the first mean's start and parts of both `ways` of t3code `start-driver`.
- T3 Code workers also start by `delegate_task` (another provider or unlisted model: `model-at-start`, the second way). The spec names only `Agent`; that path needs `target.options` too. Check `fallback-start` and `model-at-start` wording on both hosts.
- `T/test_brief_bytes.py::BRIEF_BYTES`: a new row listed for cr-driver, foreman etc. adds to their briefs, as would `team:` lines. Margins were not measured. Run it with `-s` before and after.
- `T/test_playbook_layers.py:71` pins the role keys to `{"model"}` or `{"model","escalation"}` (claude and copilot only: add t3code for evidence 1). Line 129 covers reset labels.
- `T/test_card_homes.py` and `T/test_driver_prompt.py:278` read concepts.md "Starting an agent"; no test quotes "never an effort" (the only occurrence is concepts.md:77).
- `docs/agents-and-models.md:~234`: the models table (Foreman "effort medium") sits beside the new paragraph.
- `evals/kit/cost-targets.json` already has the `driver-effort` target (`only medium`); `evals/kit/cost_scorecard.py:158` reads `effort` from assistant records. No change expected. `just eval-dry-run` is owed (CLI `src/`).
- No change found for `hooks/`, `types/` or the web client.

## Smallest change

`ROLE_KEYS` plus a value check; `EFFORT_AT_START` in models.py; new `playbook/effort.py` (effective map, reset suppression, host refusal); freeze it in the record; print it from `lines.py`; defaults; the three host JSONs and their proof headings; concepts.md clause; configure.md; docs; tests.

## Question for the user (one)

A user may set `board-griller.effort` on Claude Code: the check accepts it, but the server's `claude -p` run passes none, so it would be silently ignored (against effort-Q4). Pass it to the run, or refuse it for that role? Not covered by the spec (Q4, section 4).

## Open point for the Driver and steering session

Section 5 needs one Driver at `medium` on **Claude Code** and one on **T3 Code**, each starting a worker with no effort. This batch runs on T3 Code and a worker cannot start a Driver; ask early who makes both runs. The result may change the cards (effort-Q10, Q12).

## Evidence plan

Kind: configuration and CLI output change, plus agent-card text.
- Before and after: `playbook` on a project with no effort set, from the base and from the head (after: `effort=medium` on the four Driver lines only); then with `coder.effort: low` (`[surface project]`), `cr-driver.effort: default` (`[reset in ...]`, no value), `effort: huge`, and `--host copilot` with an effort (the refusal lines). Save as text under `evidence/`, with home paths and the username removed.
- Frozen record: `playbook --batch` before and after a configuration edit (parametrized test).
- Tests of spec evidence 1-4, `just check` (with its test time), `just eval-dry-run`, the long gate.
- Section 5: the worker transcript line holding its effort, per host, in the PR's Deliverables.
- Cannot be shown before the closing eval: that a started Driver really runs at `medium`, that verifiers and inspectors keep the host default, and the five values per host. The rows stay `untested`. No screenshot (the pane does not change).
