# CR-654 round 1, coder B (cards, docs, quiz cases, two tests)

Worktree: `chantier.worktrees/batch-36-CR-654`. Nothing committed. Coder A's files untouched.

## Changes

- `git mv` `references/demo-explorer.md` to `references/demo-driver.md`, rewritten (`# Demo driver`, 4.4 KB): facts, bounds, environment, the dated file, no private data, folder that moves, stopping a server, never list, reply.
- `references/topics/demo.md` rewritten (first paragraph kept): offers (stack, end of batch, factory, away clause, asked), restack and the merge ask, study, guide, record, what counts, read back.
- Cards that named the old role or trigger: `topics.json` (trigger now names `stack-ready-to-merge`; role list of worker-shell), `status-layout.md` (stack offer; Completion carries the end-of-batch offer), `topics/direct-mode-accept.md`, `merge-stack-ready.md`, `batch-pause.md`, `release-chief-approve.md`, `config.md` (subagent list and the `demo:` pointer), `pr-extras.md`, `routing.md`, `concepts.md` (first-lines table, no-escalation list, subagent file names, the line at 105), `stack-asks.md`, `stack-final.md`, `orders.md`, `factory.md` points 9 and 10, `batch-close.md`. `chief-of-staff.md` needed no edit (its `demo` entry in the rare-cases list stays).
- Docs: `docs/demo/README.md` ("A live demo" section, corrected sentence), `docs/configuring-a-project.md` (the `demo:` line, as code), `docs/protective-rules.md` C21 (quotes follow, `demo-driver.md` added), `CONTRIBUTING.md`, `.agents/guidelines/screenshots.guidelines.md`, `docs/agents-and-models.md` (Demo driver row on the CR driver's lists, Investigator alone), `docs/how-chantier-works.svg` and `-texts.md` (pair edited together: desc sentence, box title and lines), `evals/copilot/RUNBOOK.md`.
- Quiz: `evals/quiz/demo-explorer/` moved to `evals/quiz/demo-driver/` (floor 8 case reworded and re-id'd); 22 new cases (16 `chief-of-staff`, 2 `foreman`, 3 `demo-driver`, 1 `release-driver`) covering the spec's evidence 8, all `floor-*` rules (no `R-nnn` exists), ids = file stem.
- Tests: `test_card_homes.py` (homes: topic `demo` and card `demo-driver.md` added; pins `DEMO` for the two cards; trigger and heading test; a test that no tracked file but records, `roles.yaml` and the tests names `demo-explorer` / "Demo explorer"); `test_help_topics.py` caps raised from the measure.
- Release notes: none written. v0.18.0's folder exists and is a record; no notes folder for the unreleased version yet, so the rename is not named anywhere (the release CR must name it).

## Measured totals (LF-normalised, at the end of this round)

`references/topics` 381,269 (was 373,924, cap 374,000); `references` 719,808 (was 709,390, cap 709,400). Caps now `TOPICS_TOTAL = 381_300`, `REFERENCES_TOTAL = 719_900`. If coder A adds or edits files under `references/` (host rows) the figure moves; the test says the new size.

## Gates

- `just test-changed <base>`: the whole suite is selected (`batch_helpers.py` changed by A). Two full runs on this shared worktree died mid-run with xdist `OSError: cannot send (already closed?)` (the workers were cut while A's files changed); no verdict from them.
- Run instead, green: `uv run --locked --group dev python -m pytest -q -n 4` on 20 files that read cards, docs, host rows, roles or the quiz (`test_card_homes`, `test_card_names`, `test_doc_pages`, `test_help_pages`, `test_help_topics`, `test_host_pointers`, `test_host_rows`, `test_release_template_card`, `test_reload_rules`, `test_cr_path`, `test_launch_modes`, `test_eval_audit_readers`, `test_driver_prompt`, `test_stack_shape`, `test_handback_text`, `test_usage_forms`, `test_grill_visuals`, `test_allow_rules`, `test_command_names`, `test_demo_driver`): 449 passed. Then `test_card_homes` + `test_help_topics` again: 67 passed.
- `uv run --locked python evals/kit/dry_run.py --case quiz-cases`: ok, 81 shipped cases, floor table's 29 covered.
- `ruff check` and `ruff format --check` (0.17.5) on the two test files: pass. `just release-notes`: ok.
- Not run: `just lint` whole (mypy, biome), the full suite (see above), `just roles` (A's agent files).

## Open points

- Host-row text mentions of "Demo explorer" (`claude-code.json`, `t3code.json`) were already changed by A when I looked; the new no-live-file test covers all tracked files.
- Quiz rule ids: the key case (`floor-8-demo-driver-link-with-key`) and the folder-moved cases sit under the nearest floor rule; no rule fits better and `R-nnn` ids do not exist.
- The "A live demo" recipe's commands (`board --port 0`, `web`, `CHANTIER_CONFIG_HOME`, `CHANTIER_ROOT`) come from reading `docs_screenshots.py` and `board --help`; the Verifier follows it (spec evidence 9), I did not run it.
- `docs/agents-and-models.md`: the Demo driver row says "Sonnet 5.5, effort medium" in the first column, as the Study driver's row does; the CR driver's own row does not say its effort.
- The topic `demo.md` grew by 5 KB; the cost eval watches card size.
- Scratch helpers (`edit.py`, `quiz_cases.py`) are in `work/scratch/`, outside the PR.
