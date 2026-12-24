# CR-676 investigation
change: `study-driver` becomes the session role `researcher` (skill, card, brief, host rows); study-reviewer repointed; `kind: study` refused at join and at `take`; study-only Driver paths deleted, past-record readers kept.
questions for the user: none.
risk R1: CR-671, below in the stack, adds study scenario and tests that the new refusal breaks.
risk R2: a study already recorded and working gets ordinary Driver advice unless handled.
risk R3: spec section 5 ("same values") contradicts D4 and 02-answers (Opus 5.6, effort high).
risk R4: `brief researcher` falls into two wrong paths; brief.py is at 394 of 400 lines.
risk R5: derived counts and test values to move (wrappers, skills, session roles, bytes).
risk R6: a Researcher started by another session, or `chantier reload`, may reload the wrong rules.
risk R7: C9 needs a real T3 Code thread and an owner's correction.
risk R8: CR-674 and CR-675, below in the stack, touch the same files.

Read on the worktree at 64087745 (origin/main). Paths are under `skills/chantier/` unless they start at the root; `src/` is `scripts/cli/src/chantier/`.

## Files and entry points

Roles and session
- `roles.yaml`: `study-driver` entry (about l.119) becomes `researcher` (`kind: steering`, `session_model: true`, `first: null`, no wrappers, `rows` list, `commands` as the spec says); `gone` gains it; `study_pr` leaves inspector, verifier and `src/roles_data.py` (OPTIONAL, field, loader). study-reviewer: `started_by`, `first`, description.
- `unit` must be `folder` for the optional folder (`_check_words` refuses a unit when `none`).
- New `skills/researcher/SKILL.md` (copy `skills/griller/SKILL.md`), new `references/researcher.md`, rewritten `references/study-reviewer.md` (keep its Shell paragraph).
- Wrappers: delete `agents/study-driver.md` and `com.github.copilot/agents/chantier-study-driver.agent.md`; both study-reviewer wrappers (first line, description; the body says "I run inside a chantier batch only", no longer true).
- `hooks/register.tsx` l.27-32 `ROLE_SKILLS`, `WHO`; `register.test.tsx` RELOAD cases (about l.1098).
- `config/chantier.defaults.yml`: three `study-driver` entries become `researcher` (R3); the context-limits comment (l.201).
- Host rows, `references/hosts/{claude-code,copilot,t3code}.json`: add `start-researcher` (roles chief-of-staff, griller, and in the griller's `rows`); `start-study-reviewer` moves to researcher; `study-driver` leaves every `roles` list and the claude-code `write-guard` prose; `skills` rows say six. A section each in `docs/proofs/*.md`.
- `references/topics.json` (researcher joins the spec's topics; `study-pr` entry goes), `topics/{seat,reload,titles,first-turn,demo,no-pr-accept,no-pr-handback,spec-writer-extras}.md`, delete `topics/study-pr.md` and `study-driver.md`, router `SKILL.md`.
- Cards: `chief-of-staff.md` (l.7, l.31), `griller-skill.md` (l.26), `griller.md` (l.11), `concepts.md` (l.64, 119, 126, 141, 145, 151, 154), `foreman.md` (l.13), `inspector.md` (l.15).

Brief
- `src/commands/brief.py`: `DRIVERS` (l.72), `_facts` (l.296-335). `brief_closing.py`: drop the `study-driver` next form, add none for researcher. `brief_folder.py`: drop the batched-study exception. `brief_start.py`: researcher stays out of `NO_START`; as a session role it prints `model:` and `effort:` and no `agent:`.
- Worktrees fact: `repo.worktrees` (`src/core/repo.py` l.344). Title: `session_title(repo, "💬", "Researcher")`.

Refusal and removal
- Joins: `src/commands/joining.py` `check_joins` covers `open`, `order add`, the release item and a fix with its folder; `check_study_file` covers the fix filing (`orders_apply.py` l.103). Both run before any move. `join_cr` l.177 `study_pr` write goes; `refuse_study_join` stays for pruning.
- `take`: `src/commands/driver.py` about l.208, explicit refusal before `driver_row` (l.211), else the message is "the plugin's files are out of step". The same `driver_row` call is in `brief.py` l.163.
- `src/core/driver_steps.py` l.69-90; `src/status/advice.py` (`driver_step`, `study_step`, `cr_step`); `src/status/now_next.py` l.70-73; `src/driver_prompt.py` (`PR_CELL`, `_cell`, `pr`); `driver.py` l.254 `phase = "study"`; `driver_checks.py` l.312-315 report check; `facts.py` (`_workers_line`, `_worktree_line`, `_external_lines`); `playbook/context.py` l.39-47; `lifecycle/stages.py` `study_pr` on PreparedCR; `commands/validate.py` l.33-55.
- Keep: `CrEntry.kind == "study"`, `study_pr`, the `study` phase, `core/driver_roles.py` label, board, history, costs, web. The `refuse_study` guards in `push.py`, `gate.py`, `delivery.py`, `driver.py` protect recorded studies and can stay.

Rules, docs, kit, counts
- `AGENTS.md` (l.146 area), `CONSTITUTION.md` (`brief` about l.422, `judge` about l.500), `docs/agents-and-models.md` (l.227, 304, 314-338), `README.md`, `CONTRIBUTING.md`, `docs/hosts.md`, `docs/tutorial-claude-code.md`, `.github/plugin/plugin.json`, `scripts/version.py`, `scripts/install_t3code_skills.py`, `justfile` l.102.
- `evals/kit/{audit,quiz,copilot_models}.py`, `evals/copilot/RUNBOOK.md`. `audit.study_write` has a test in `test_eval_audit_readers.py` (about l.260-275) that goes with it.

## Risks

R1. On origin/main the scenario has no study. CR-671 (PR 718, not yet in this base) adds `study_stack` (13o) to `scenario/run_scenario.py`, which opens a batch with `kind: study` and `pr: yes`, a `"study": "study-driver"` map (about l.286, l.310), lines in `scenario/README.md`, a new case in `test_study_stack.py` and an edit to `study-pr.md`. Once restacked on it: seed a recorded study (edit the record, as `test_brief._world` does) or retire that step, keeping CR-671's rule for pruning CRs and past records. Read CR-671's head again before coding; it also moves code from `delivery.py` to `commands/foreign_head.py`.

R2. With `study_step` gone, `next` on a recorded working study falls to `DRIVER_STEPS` (code, round, push), which the guards then refuse. Give it one sentence naming `order drop`. `order drop` accepts a working CR (`orders_drop.py`), so C3's way out holds. `now_next.py` still says "The study Driver is at work."

R3. `02-answers.md` wins: `effort: high`, Opus 5.6, not the study Driver's Sonnet 5.6 medium. Copilot: no `effort` (the configuration check refuses it). T3 Code: suggest the `spec-writer` list (Opus 5.6, then Gemini 4 Neon, GPT-6.2 Astra), the shipped form for an Opus role; the fallbacks are an assumption, to be said in the PR.

R4. `_facts` sends a steering role with a folder to the issue Griller (l.304), and a `folder` role with no folder returns early with `_base` lines only (l.321), so neither gives a title or worktrees. Branch on `researcher` first, in a new module (brief.py has 6 lines of room; `stacks.py` is at 400). `own_contract` calls `role_contract_lines` for any `folder` role: check it with a wrapper-less role.

R5. Values that move:
- `test_roles_data.py`: "22 roles, 18 wrappers" becomes 17 wrappers; its `STEERING` tuple gains researcher. Agents per host 18 to 17 (`docs/tutorial-claude-code.md` already says a stale "fifteen").
- Five skills to six: `test_plugin_files.py` (l.317, l.396), `test_launch_modes.py` (l.101, l.211), `version.py`, `plugin.json`, host `skills` rows, docs above.
- A second session role: `test_playbook_layers.py` expects one (`SESSION`, all efforts medium; researcher is high); `test_t3code_host.py` l.107 `+ 1` becomes `+ 2`.
- study-reviewer leaves the Chief of Staff's prompt lines: `test_playbook_config.py` `PROMPTERS` 5 to 4.
- `test_plugin_files.py` (DRIVERS, CHIEF_ROLES wording), `test_model_lists.py` l.33, l.42, `test_brief.py` l.99, l.166, l.179, `test_driver_prompt.py` l.42-45, `test_context_limits.py` l.34.
- `test_brief_bytes.py`: drop `study-driver` 5_000, add `researcher`; `study-reviewer` 2_400 grows; recheck chief-of-staff 12_900 and griller 9_100.
- `test_help_topics.py`: `REFERENCES_TOTAL` 730_100, `TOPICS_TOTAL` 385_200. `references/` is 730,092 bytes in 250 files at this base; removed: `study-driver.md` 2,755, `study-pr.md` 2,678.
- `test_study.py` and `test_study_stack.py`: keep the join refusal, pruning and past-record cases.

R6. `start-foreman` sends the brief's prompt, which loads no skill, so the reload hook (skill loads only) would not fire for a Researcher started that way. Either the `start-researcher` message is `/chantier:researcher <slug>` or the card says to load the skill. `topics/reload.md` picks a role by the seat; a Researcher holds none, so the router's `reload` must keep it from loading the Chief of Staff or Griller.

R7. No worker subagent can produce an owner's correction. C9 needs a session with `t3_thread_launch` and the owner; without it, record C9 as not shown and leave the row `untested`. The thread must run the worktree's CLI and card: the installed skills are the main checkout's, with no researcher.

R8. CR-674 touches `topics.json` and help code, CR-675 the roles' configuration layers. `skills-use-the-launcher` is not in the batch's actives; if it lands first, copy its `$CHANTIER` paragraph, and `test_launch_modes.py` compares all six.

## Evidence plan

Kind: CLI behaviour, role data, cards, configuration and a mod hook. Nothing on a board page or diagram changes, so no screenshot; text transcripts in `evidence/`.

| Point | Before and after | Technique |
| --- | --- | --- |
| C1, C6 | brief output of main's CLI (refusal or study-driver) and of the worktree's | a temporary project; inbox and backlog study folders with no `03-change-spec.md`; `--offered` for t3code |
| C2 | `open` and `order add` accept on main, refuse with the exact text after | same project; tree listing before and after to show nothing moved; then the line removed and the join |
| C3, C4 | a recorded study seeded in an open batch | `take`, `next`, `status`, `order drop`, `order accept`, `close`; `history`, `validate` |
| C5 | `chantier.yaml` naming `study-driver`, then `researcher` | `playbook` and `brief` on the three hosts |
| C7 | `git grep` for `study-driver` and `study-pr`, hits listed with why each stays | `just roles` output |
| C8 | new case in `register.test.tsx` | `just mod` |
| C9 | transcript; `git worktree list`, `git status` and branches of the main checkout before and after; no PR | real T3 Code thread (R7) |
| C10 | planning tree before and after each of the three endings | real `triage` and `file` commands on prepared folders |
| C11 | byte figures; `git ls-tree -r -l HEAD skills/chantier/references` summed at the base and the head | `test_brief_bytes.py` output |

Gates: `just check-changed <base>`, `just mod`, the long gate (the scenario changes, R1), and the local `scenario` run if this CR is the top of the stack.

Cannot be shown: the Claude Code and Copilot `start-researcher` rows (no run planned, stay `untested`), C9 without the owner, and that the reviewer is in fact harsher (a card's judgement, shown only by its text).
