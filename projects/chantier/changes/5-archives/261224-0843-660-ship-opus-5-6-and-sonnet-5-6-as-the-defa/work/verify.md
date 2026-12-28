# CR-660 verification

Result: VERIFIED
Head: 48bf917b84f70310042eb90ef1f1048a49dc2e44
open: none
Carried to 48bf917 from the full pass at 9279f80 (clean rebases onto CR-659's branch, same patch).
One macOS check shard is still queued at 48bf917 (claim 6); macOS never fails the run.

Full pass judged at 9279f80 (PR 698, base origin/main 1c95153). Now base 2e0943e3.

## Carry to 48bf917

`git range-diff 1c95153..9279f80 48bf917~1..48bf917`: `1: 9279f802 = 1: 48bf917b`.
The base moved (`git diff --stat 1c95153 2e0943e3`: 15 files, CR-659 and main). Over the paths the claims
judge (`config`, `agents`, `com.github.copilot`, `playbook/`, `costs/`, host rows, `roles.yaml`, `docs`,
`test_playbook_config.py`), `git diff --stat 9279f80 48bf917` lists only `docs/planning-modes.md`, from the
base. `git diff -G"(opus|Opus|sonnet|Sonnet)[ _-]*5[-.]5" --stat 1c95153 2e0943e3` is empty.

Why some checks were run here in the full pass although CI ran them: the CR adds a price test and changes what the catalog, shipped-list and agent-file tests cover (the one case the card allows). Only those targeted tests and `just roles` were run, not the suite, the fast gate or the scenario. Nothing was run again for the carry but the searches above and below.

## 1. No shipped 5.5 left (48bf917): proved

`git grep -nIiE "(opus|sonnet)[ _-]*5[-.]5" -- config agents com.github.copilot/agents .../playbook/models.py skills/chantier/references/hosts` returns nothing (exit 1), run again at 48bf917.

Same search on the whole repository (carried from 9279f80: the base adds no such name); what is left:
- history: `README.md` ("What a batch costs"), `docs/demo/.../batch-02.json`, `docs/proofs/`, `docs/release-notes/`, `evals/results/`;
- eval kit: the two fixture agents, quiz J19, `dry_run.py`, and the example in the docstring of `audit.py:1423`;
- `scenario/run_scenario.py`: 16 lines, all transcript records or the cost check reading them;
- `costs/transcripts.py`: the two kept prices and the dated-id example in the comment at line 18;
- GitHub's catalog: `copilot-models.json`, `copilot_tables/`;
- tests: cost, dashboard and catalog fixtures, user values on T3 Code and Copilot, and `test_playbook_config.py:187` (`opus 5.5` as a refused Claude value).

The `audit.py` and `transcripts.py` comment examples are not named in the specification; both show a recorded model id, still priced. Read as kept, not as shipped defaults.

Version only (carried from 9279f80: same patch): a comparison of 34 changed files (config, both agent folders, scenario, the two SVGs and their texts, tutorial, host rows, `models.py`), with the 5/6 digit normalised, finds no other difference. 15 Claude and 9 Copilot agent files changed.

## 2. Host and default matrix (carried from 9279f80: same patch, judged paths unchanged): proved

Real `chantier playbook` from the worktree's code, on a scratch repository, with no `chantier.yaml` and with each value. Full output: `verifier/matrix.log` (18 cases). `--host` has no `t3code` choice, so T3 Code was run with `CHANTIER_HOST=t3code`.

| Host | No file | Configured |
| --- | --- | --- |
| claude | Sonnet roles `claude-sonnet-5-6`; spec-writer, board-griller and the 3 escalations `claude-opus-5-6`; critics Fable 5.2 then Opus 5.6 | `claude-opus-5-6` and `opus` both start `opus`; `claude-sonnet-5-6` and `sonnet` start `sonnet`; `claude-opus-5-5`, `claude-sonnet-5-5` and `escalation: claude-opus-5-5` exit 2 |
| t3code | first entries 5.6; critics' fourth entry `claude-opus-5-6` | opus and sonnet, 5.6 and 5.5, all accepted |
| copilot | Claude roles and escalations `claude-sonnet-5.6` / `claude-opus-5.6` | opus and sonnet, 5.6 and 5.5, all accepted; catalog holds all four |

Refusal text: `model "claude-opus-5-5" is unknown on Claude Code; known: claude-opus-5-6 (Claude Opus 5.6), claude-sonnet-5-6 (Claude Sonnet 5.6), claude-haiku-5-5 (Claude Haiku 5.5), claude-fable-5-2 (Claude Fable 5.2)`.

## 3. Agent files equal the defaults (carried from 9279f80: same patch, judged paths unchanged): proved

`just roles`: `roles: 22 roles, 18 wrappers on 2 hosts agree`, exit 0.

Targeted pytest, `28 passed in 1.20s`, worktree clean after: `test_the_shipped_defaults_give_each_role_the_model_its_agent_file_declares`, `test_every_role_of_every_host_ships_its_lists`, `test_each_host_gives_a_role_its_own_frontmatter`, `test_the_board_griller_has_its_own_frontmatter_and_its_board_section`, `test_the_model_table_names_every_model_the_agent_files_name`, and the two tests of claims 4 and 5.

## 4. Copilot catalog (carried from 9279f80: same patch, judged paths unchanged): proved

`test_the_committed_catalog_is_what_the_committed_tables_build` passes (in the run above). `SOURCE.json`: `github/docs`, commit `19518d61cd9b66f1654e052253a17553a1b9b1f1`, 2026-12-23. Ids compared between base and head `copilot-models.json`:
- added (12): the two 5.6 models and the ten the PR lists;
- removed (8): the eight the PR lists;
- both 5.6 rows: GA, `cli: true`, `in_cli_reference: false`, plans as quoted.

The PR's two quoted rows agree with `coder/copilot-models.log`, less its `app None` column. The log ends `agent files: none`.

## 5. Prices (carried from 9279f80: same patch, `costs/` unchanged): proved

`test_the_5_6_models_have_one_price_at_any_prompt_length` passes (2 cases, in the run above). <https://platform.claude.com/docs/en/about-claude/pricing> read again 2026-12-23: Opus 5.6 `4 | 5 | 8 | 0.20 | 20`, Sonnet 5.6 `2 | 2.50 | 4 | 0.10 | 10` $/MTok, standard pricing over the full 1M context. Equal to `PRICE`; no `>100k` entry; the 5.5 entries stay.

## 6. Project checks (48bf917): proved

`gh api repos/gsemet/chantier/commits/48bf917b.../check-runs` at 2026-12-23T23:19Z: `completed success` for `just check` ubuntu, windows 1/2 and 2/2, macos 2/2; `just eval-dry-run` ubuntu and windows; `just scenario (ubuntu-latest)`, which is the long gate here. `just check (macos-latest, 1/2)` is `queued`: not proved on that shard; it passed at 9279f80 on the same patch, and macOS never fails the run (project rules). No local gate log: stack batch, the Windows run belongs to the top of the stack.

## Documents and diagrams (carried from 9279f80: same patch, only `docs/planning-modes.md` moved, from the base): proved

`docs/agents-and-models.md`, the tutorial, both SVGs with their texts and both host rows say 5.6. The new docs sentence (Claude Code 2.1.354 or later) matches <https://code.claude.com/docs/en/model-config>, read 2026-12-23, where `opus` and `sonnet` resolve to 5.6. "All five are in GitHub's tables" holds in the refreshed catalog.

Before and after: `verifier/evidence/before-after.md`, four images at 2x. Each opened: before reads "Sonnet 5.5 by default", after "Sonnet 5.6 by default", legible, inside its box, no username or home path.

Not the CR's, seen only: the `chantier models` example in `agents-and-models.md` lists two models for `coder` under `(defaults)`, as it did on the base.

The posted description's checks are in `verify-description.md`.
