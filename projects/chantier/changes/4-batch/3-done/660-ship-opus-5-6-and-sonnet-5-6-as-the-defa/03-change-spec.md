# Ship Opus 5.6 and Sonnet 5.6 as the default Claude models

## Goal

With no `chantier.yaml`, every role that runs Claude Opus 5.5 or Sonnet 5.5 today runs Opus 5.6 or
Sonnet 5.6, on Claude Code, T3 Code and Copilot. A user can name the 5.6 models in a `claude` host
override, and the calls of 5.6 agents are priced. Once this is released, the owner can remove the
per-project overrides that set 5.6 by hand.

## Decision (02-answers.md)

Not grilled: D1 is the Chief of Staff's default, not the owner's answer, and is reviewed at the PR.

- **D1.** Ship 5.6 for the `claude`, `t3code` and `copilot` hosts, on Copilot only where GitHub's
  catalog holds it. Prices come only from published figures, never inferred. The surface projects'
  overrides are not touched.

## Facts read on 2026-12-23

- **Prices**, <https://platform.claude.com/docs/en/about-claude/pricing>, $/MTok. Both models have
  their own row, and the page states standard pricing over the full 1M context (no long tier):

  | Model | Input | 5-min write | 1-h write | Cache read | Output |
  | --- | --- | --- | --- | --- | --- |
  | Claude Opus 5.6 | 4 | 5 | 8 | 0.20 | 20 |
  | Claude Sonnet 5.6 | 2 | 2.50 | 4 | 0.10 | 10 |

- **Copilot.** The committed catalog dates from 2026-11-16 and lacks 5.6. GitHub's tables on `main`
  now hold `Claude Opus 5.6` and `Claude Sonnet 5.6`: GA, `cli: true`, same plans as 5.5. The CLI
  reference's "Supported models" still lists only 5.5, so `claude-opus-5.6` and
  `claude-sonnet-5.6` are identifiers derived by the catalog's rule (`in_cli_reference: false`),
  unproved until the runtime's `listModels()`. D1's condition is the catalog, and it is met.
- **Claude Code.** <https://code.claude.com/docs/en/model-config>: the aliases `opus` and `sonnet`
  resolve to 5.6 on the Anthropic API, and 5.6 needs Claude Code 2.1.354 or later.

## What changes

### Shipped defaults: `config/chantier.defaults.yml`

Replace the version only; no role changes family, order, effort or escalation shape.

- `claude` and `t3code`: `claude-opus-5-5` becomes `claude-opus-5-6`, `claude-sonnet-5-5` becomes
  `claude-sonnet-5-6`, in every `model` and `escalation`, the critics' lists included.
- `copilot`: `claude-opus-5.5` becomes `claude-opus-5.6`, `claude-sonnet-5.5` becomes
  `claude-sonnet-5.6`, likewise.
- Fable, Gemini and GPT entries stay as they are (`gpt-5.6-luna` is a GPT model, unrelated).

### Agent files

- `agents/*.md`: the `model:` line of the 15 files that name a 5.5 model.
- `com.github.copilot/agents/*.agent.md`: the `model:` line of the 9 files that name one, both the
  display name and the identifier: `[Claude Opus 5.6, claude-opus-5.6]`,
  `[Claude Sonnet 5.6, claude-sonnet-5.6]`.
- Only that line changes; the bodies stay identical on both hosts.

### Claude Code catalog: `playbook/models.py`

(Under `skills/chantier/scripts/cli/src/chantier/`, as are the next two.) In `MODELS["claude"]`,
the Opus and Sonnet rows become `Model("claude-opus-5-6", "Claude Opus 5.6", "opus")` and
`Model("claude-sonnet-5-6", "Claude Sonnet 5.6", "sonnet")`. They replace the 5.5 rows: an agent
starts by alias, the alias now runs 5.6, and two Opus rows would make the short name `opus`
ambiguous. So a `claude` override naming `claude-opus-5-5` or `claude-sonnet-5-5` is refused with
the existing message, which lists the known models (question 1). `opus` and `sonnet` in a user's
file keep working and now mean 5.6. T3 Code and Copilot still accept 5.5 as written.

### Copilot catalog

Run `just copilot-models` (network); commit what it writes: `playbook/copilot_tables/` with
`SOURCE.json`, and `playbook/copilot-models.json`. Never edit these by hand. If the refreshed
catalog lacks one of the two models, that family stays on 5.5 on Copilot, and the PR says so.

The refresh takes GitHub's whole current list. A trial build on 2026-12-23 also gave:

- added: `gemini-3.7-flash`, `gemini-4-neon`, `gemini-helium`, `gpt-5.4`, `gpt-6.2-astra`,
  `gpt-6.2-sol`, `gpt-6.3-astra`, `kimi-k3.1-pro`, `mai-code-2`, `mai-code-2-flash`;
- removed: `claude-fable-5`, `claude-opus-4.8-(fast-mode)`, `claude-opus-5`, `gemini-4-argon`,
  `gpt-5.6-terra`, `grok-4.6`, `kimi-k3`, `mai-code-1.1-flash`;
- no difference with the Copilot agent files as they are today.

A user's list naming a removed model is still accepted as written on Copilot.

### Prices: `costs/transcripts.py`

Add `"claude-opus-5-6": (4, 5, 8, 0.20, 20)` and `"claude-sonnet-5-6": (2, 2.5, 4, 0.10, 10)` to
`PRICE`, with no `>100k` entry. Keep the 5.5 entries: past batches, evals and users' own lists still
hold 5.5 calls. The eval quiz reads the same table and needs no price of its own.

### Host rows: `skills/chantier/references/hosts/`

- `claude-code.json`: the alias mapping sentence, the "Models" sentence on what each role runs, and
  the "Accepted:" sentence.
- `copilot.json`: the "Models" sentence naming Sonnet 5.5 and Opus 5.5.

### Documents

- `docs/agents-and-models.md`: the list example, the `chantier playbook` output example, the roles
  table, the critics' lists and the default-models paragraph. The sentence saying `gemini-4-neon`
  and `gpt-6.2-astra` are not in GitHub's tables becomes false with the refresh: correct it from the
  refreshed catalog. The `claude-opus-4.8-(fast-mode)` identifier example must also match it.
- `docs/agents-and-models.md`, near the default models: one sentence saying the shipped Claude
  models need Claude Code 2.1.354 or later.
- `docs/tutorial-claude-code.md`: the paragraph on the default models.
- `docs/how-chantier-works.svg` and `docs/how-chantier-works-simple-foreman.svg`, with their
  `-texts.md` files: "Sonnet 5.5 by default", in the drawing and the description.

### Tests and scenario

Change what asserts a shipped default or the Claude catalog; leave 5.5 where it is a recorded
transcript, a cost fixture or an example of a user's own value that is still valid.

- Under `skills/chantier/scripts/cli/tests/`, at least: `test_model_lists.py` (its
  `COPILOT_CRITIC` rewrites `5-5` to `5.5`: adapt it), `test_playbook_config.py`,
  `test_playbook_edit.py`, `test_playbook_escalation.py`, `test_playbook_layers.py`,
  `test_plugin_files.py`, `test_session_models.py`, `test_models_command.py`,
  `test_demo_driver.py`, `test_board_griller.py`.
- `test_playbook_config.py` expects the ambiguous `opus` on Copilot to list `claude-opus-5 `, which
  the refresh removes: assert models the refreshed catalog holds.
- `test_costs.py`: one parametrized case for the two 5.6 models, with all five token kinds and a
  prompt above 100,000 tokens, on the pattern of the Fable 5.2 test.
- `scenario/run_scenario.py`: the `playbook` checks that print the Coder's shipped or saved model
  (`opus (claude-opus-5-5, Claude Opus 5.5)` and the Sonnet one). Its transcript records stay.

## Out of scope

- The `chantier.yaml` files of the planning surface: neither changed nor removed here.
- Fable, Haiku, Gemini and GPT entries, efforts, escalation rules, and timing.
- History: `evals/results/`, `docs/release-notes/`, `docs/proofs/`, README "What a batch costs", and
  the demo batch in `docs/demo/` keep 5.5, which is what ran.
- The eval kit's frozen fixture agents, its quiz case and its dry-run records.
- Proving on a live Copilot or T3 Code that 5.6 starts; the release itself.

## Evidence

Read at the PR's head, on the shipped files.

1. A search of `config/`, `agents/`, `com.github.copilot/agents/`, `playbook/models.py` and
   `skills/chantier/references/hosts/` for Opus or Sonnet `5-5` / `5.5` finds nothing. A search of
   the whole repository leaves only the places this specification keeps, listed in the PR.
2. The host and default matrix, from `chantier playbook --host <host>` and the tests above:

   | Host | No `chantier.yaml` | Configured value |
   | --- | --- | --- |
   | `claude` | Sonnet and Opus roles, and escalations, on `claude-sonnet-5-6` / `claude-opus-5-6` | `claude-opus-5-6` and `opus` accepted, both start `opus`; `claude-opus-5-5` refused, the known models listed |
   | `t3code` | first entries on 5.6; critics' fourth entry `claude-opus-5-6` | `claude-opus-5-6` and `claude-opus-5-5` accepted |
   | `copilot` | Claude roles and escalations on `claude-sonnet-5.6` / `claude-opus-5.6` | `claude-opus-5.6` and `claude-opus-5.5` accepted, both in the catalog |

3. The tests that keep the agent files equal to the defaults, and `just roles`, pass.
4. `test_the_committed_catalog_is_what_the_committed_tables_build` passes. The PR quotes the output
   of `just copilot-models`: its commit, both 5.6 rows, the differences.
5. The price test passes; the PR links the pricing page and gives the date it was read again.
6. The project's checks as `AGENTS.md` sets them: the PR's `check` and `eval-dry-run` jobs, the long
   gate `scenario` on ubuntu, and its local Windows run before the PR is called ready to merge.

## Questions for the Chief of Staff

1. **A `claude` override that names 5.5.** Written above: replaced in the catalog, so refused after
   the upgrade, with the known models listed. Keeping 5.5 accepted would need a change to how short
   names resolve, and the `opus` alias would run 5.6 anyway. Is the refusal acceptable, with a line
   in the release notes?
2. **Claude Code older than 2.1.354.** Written above: one sentence in the docs. Should `preflight`
   also warn? It has no such check today, so none is specified.
3. **Copilot identifiers.** Both 5.6 models are in GitHub's tables but not yet in its CLI reference,
   and no 5.5 fallback is specified in the single-entry lists. Ship on the catalog alone, as D1
   says, or wait for a live start?
