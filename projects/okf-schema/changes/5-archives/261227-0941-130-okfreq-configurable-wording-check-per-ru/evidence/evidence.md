# CR-130 evidence, rounds 1 to 3

Windows 11, Python 3.12, worktree of the CR's branch at `661a085` plus the round's uncommitted
changes of rounds 1 to 3. In the transcripts, `<s>` is a folder of disposable projects and `<worktree>` the worktree.
The transcripts are written by `work/scratch/evidence.py <worktree> <CR folder>`.
`T` is `tests/test_okfreq_wording.py` (all pass in the preflight run of round 3). The transcripts are those of round 1;
rounds 2 and 3 changed only which headings the rules read, which none of them shows.

| C | Shown by | Result |
|---|---|---|
| C1 | `c1-levels.txt`; `T::test_each_level_sets_the_finding_and_the_exit_code`, `T::test_an_error_with_a_link_leaving_tiers_exits_two` | off silent, also when only another rule is listed; warning is `W007` with exit 0, error exits 1 and `lint` writes nothing; the link case exits 2 |
| C2 | `T::test_each_rule_is_silent_when_respected_and_names_what_breaks_it`, `T::test_findings_follow_the_requirements_then_the_rules`, `T::test_a_rule_waits_for_its_list_of_names` (`subject` and `actors` at both levels) | pass |
| C3 | `T::test_a_limit_is_the_last_value_accepted` (60/61 words, 70/71 characters), `T::test_a_project_limit_replaces_the_default` | pass |
| C4 | `T::test_the_details_of_each_check` (also: headings in HTML comments, closed headings, a comment closed on its line), `T::test_every_scenario_heading_names_a_listed_kind` (every `### Scenario …` heading that `sections` counts needs a listed kind in parentheses before its title, `### Scenario table` included) | pass |
| C5 | `T::test_a_rule_waits_for_its_list_of_names` | pass |
| C6 | `T::test_retired_requirements_are_left_out` (five lifecycles) | pass |
| C7 | `c7-wrong-settings.txt`; `T::test_a_wrong_setting_is_refused` | exact messages, exit 1, no traceback; `wording:` null accepted |
| C8 | `c8-new-project.txt`; `T::test_a_new_project_has_the_ten_rules_as_warnings`, `T::test_the_examples_of_the_guideline_give_no_wording_finding` | no `W007` in either mode (`W004` and `W006` are about tests and markers not written yet) |
| C9 | `c9-existing-project.txt`; `T::test_an_existing_project_is_left_as_it_is` | `config.yml` byte for byte, same `validate` output as `5bfe42a`, same `new` text apart from the UUID |
| C10 | `c10-config-merge.txt`; `T::test_config_merge_adds_only_what_it_is_given` | pass |
| C11 | `c11-scenario-kinds.txt`; `T::test_new_writes_the_kinds_only_for_the_rule`, `T::test_the_kind_stays_out_of_the_scenario_titles_and_shows_in_the_report` | pass |
| C12 | `c12-prose.txt`; `T::test_the_prose_option_and_the_json_report_ignore_the_rules` | same `W001` and `W002`, both present in the test and in the transcript; `W007` without `--prose` |
| C13 | `c13-own-repository.txt`; `tests/test_project_contract.py` | 42 requirements, 0 errors, 0 warnings; a long title in a throwaway copy gives `W007` |
| C14 | `git diff --stat` and `git status` of `requirements/tiers` | new `SwRS-OKFSCHEMA-OKFREQ-021.md`, `log.md`, the generated field of `StRS-OKFSCHEMA-OKFREQ-001.md` and the scope index; no other text |
| C15 | `T::test_the_installed_guideline_explains_the_rules_and_the_four_kinds`; diff of `skills/` and `src/okf_schema/data/`; `tests/test_skill_resources.py` | the guideline names `wording` and the four kinds; the added lines hold no link to `docs/` or `src/` and nothing of Studio |
| C16 | `just refresh-okfreq-examples` run twice, then once more inside preflight | `wording_rules` in the showcase; `git diff -- examples` equal between the two runs; no `W007` |
| C17 | `T::test_the_block_of_the_configuration_page_is_accepted`, `tests/test_public_specs.py` (216 pass) | pass |
| C18 | `c18-json-report.txt` | same report, `generated_at` apart |
| C19 | `UV_PYTHON=3.12 just preflight` | exit 0: ruff, requirements lint and coverage check with nothing to change, release notes check, ty, mypy, 2599 passed and 16 skipped, examples, `sphinx-build -W` |

## Not shown on this machine

- The Linux byte comparison of the use case diagram SVG: only its `aria-label` was edited.
- The Linux CI jobs.
