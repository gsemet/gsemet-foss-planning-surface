# CR-660 verification

Result: VERIFIED
Head: 9279f80228d9c7606390f5b7d4cf595bbb03d1f6
open: none
PR draft: notes at the end, none changes the verdict.

All claims judged at 9279f80 (PR 698, base origin/main 1c95153).

Why some checks were run here although CI ran them: the CR adds a price test and changes what the catalog, shipped-list and agent-file tests cover (the one case the card allows). Only those targeted tests and `just roles` were run, not the suite, the fast gate or the scenario.

## 1. No shipped 5.5 left (9279f80): proved

`git grep -nIiE "(opus|sonnet)[ _-]*5[-.]5" -- config agents com.github.copilot/agents .../playbook/models.py skills/chantier/references/hosts` returns nothing (exit 1).

Same search on the whole repository; what is left:
- history: `README.md` ("What a batch costs"), `docs/demo/.../batch-02.json`, `docs/proofs/`, `docs/release-notes/`, `evals/results/`;
- eval kit: the two fixture agents, quiz J19, `dry_run.py`, and the example in the docstring of `audit.py:1423`;
- `scenario/run_scenario.py`: 16 lines, all transcript records or the cost check reading them;
- `costs/transcripts.py`: the two kept prices and the dated-id example in the comment at line 18;
- GitHub's catalog: `copilot-models.json`, `copilot_tables/`;
- tests: cost, dashboard and catalog fixtures, user values on T3 Code and Copilot, and `test_playbook_config.py:187` (`opus 5.5` as a refused Claude value).

The `audit.py` and `transcripts.py` comment examples are not named in the specification; both show a recorded model id, still priced. Read as kept, not as shipped defaults.

Version only: a comparison of 34 changed files (config, both agent folders, scenario, the two SVGs and their texts, tutorial, host rows, `models.py`), with the 5/6 digit normalised, finds no other difference. 15 Claude and 9 Copilot agent files changed.

## 2. Host and default matrix (9279f80): proved

Real `chantier playbook` from the worktree's code, on a scratch repository, with no `chantier.yaml` and with each value. Full output: `verifier/matrix.log` (18 cases). `--host` has no `t3code` choice, so T3 Code was run with `CHANTIER_HOST=t3code`.

| Host | No file | Configured |
| --- | --- | --- |
| claude | Sonnet roles `claude-sonnet-5-6`; spec-writer, board-griller and the 3 escalations `claude-opus-5-6`; critics Fable 5.2 then Opus 5.6 | `claude-opus-5-6` and `opus` both start `opus`; `claude-sonnet-5-6` and `sonnet` start `sonnet`; `claude-opus-5-5`, `claude-sonnet-5-5` and `escalation: claude-opus-5-5` exit 2 |
| t3code | first entries 5.6; critics' fourth entry `claude-opus-5-6` | opus and sonnet, 5.6 and 5.5, all accepted |
| copilot | Claude roles and escalations `claude-sonnet-5.6` / `claude-opus-5.6` | opus and sonnet, 5.6 and 5.5, all accepted; catalog holds all four |

Refusal text: `model "claude-opus-5-5" is unknown on Claude Code; known: claude-opus-5-6 (Claude Opus 5.6), claude-sonnet-5-6 (Claude Sonnet 5.6), claude-haiku-5-5 (Claude Haiku 5.5), claude-fable-5-2 (Claude Fable 5.2)`.

## 3. Agent files equal the defaults (9279f80): proved

`just roles`: `roles: 22 roles, 18 wrappers on 2 hosts agree`, exit 0.

Targeted pytest, `28 passed in 1.20s`, worktree clean after: `test_the_shipped_defaults_give_each_role_the_model_its_agent_file_declares`, `test_every_role_of_every_host_ships_its_lists`, `test_each_host_gives_a_role_its_own_frontmatter`, `test_the_board_griller_has_its_own_frontmatter_and_its_board_section`, `test_the_model_table_names_every_model_the_agent_files_name`, and the two tests of claims 4 and 5.

## 4. Copilot catalog (9279f80): proved

`test_the_committed_catalog_is_what_the_committed_tables_build` passes (in the run above). `SOURCE.json`: `github/docs`, commit `19518d61cd9b66f1654e052253a17553a1b9b1f1`, 2026-12-23. Ids compared between base and head `copilot-models.json`:
- added (12): the two 5.6 models and the ten the PR lists;
- removed (8): the eight the PR lists;
- both 5.6 rows: GA, `cli: true`, `in_cli_reference: false`, plans as quoted.

The PR's two quoted rows agree with `coder/copilot-models.log`, less its `app None` column. The log ends `agent files: none`.

## 5. Prices (9279f80): proved

`test_the_5_6_models_have_one_price_at_any_prompt_length` passes (2 cases, in the run above). <https://platform.claude.com/docs/en/about-claude/pricing> read again 2026-12-23: Opus 5.6 `4 | 5 | 8 | 0.20 | 20`, Sonnet 5.6 `2 | 2.50 | 4 | 0.10 | 10` $/MTok, standard pricing over the full 1M context. Equal to `PRICE`; no `>100k` entry; the 5.5 entries stay.

## 6. Project checks (9279f80): proved

Check runs of commit 9279f80 all `success`: `just check` ubuntu, windows 1/2 and 2/2, macos 1/2 and 2/2; `just eval-dry-run` ubuntu and windows; `just scenario (ubuntu-latest)`, which is the long gate here. No local gate log: `status` says `long gate owed: none` (stack batch, the Windows run belongs to the top of the stack).

## Documents and diagrams (9279f80): proved

`docs/agents-and-models.md`, the tutorial, both SVGs with their texts and both host rows say 5.6. The new docs sentence (Claude Code 2.1.354 or later) matches <https://code.claude.com/docs/en/model-config>, read 2026-12-23, where `opus` and `sonnet` resolve to 5.6. "All five are in GitHub's tables" holds in the refreshed catalog.

Before and after: `verifier/evidence/before-after.md`, four images at 2x. Each opened: before reads "Sonnet 5.5 by default", after "Sonnet 5.6 by default", legible, inside its box, no username or home path.

Not the CR's, seen only: the `chantier models` example in `agents-and-models.md` lists two models for `coder` under `(defaults)`, as it did on the base.

## PR draft (`pr-body.md`), claims checked

No claim found false. Its known gap on tests is right (no test writes those two configured values); claim 2 ran both by the real CLI.

To fix before the description check:
- Deliverables: attach the two diagram pairs, captioned `1c95153` and `9279f80`; the PR shows none yet.
- Test plan: the boxes still hold `<sha7>` placeholders.
- Changes: the kept-places sentence leaves out the comment examples (`audit.py`, `transcripts.py`), the eval kit's quiz case and dry-run records, and the refused-value test.
- Copilot output: "Added" lists ten ids besides the two 5.6 ones, twelve in all; the specification's "no difference with the Copilot agent files" (`agent files: none`) is not quoted.
