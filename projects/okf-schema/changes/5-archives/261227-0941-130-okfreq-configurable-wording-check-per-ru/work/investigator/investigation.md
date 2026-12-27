# CR-130 investigation (head 661a085)
Smallest change: new `okfreq/wording.py` (settings + ten checks), called by `load_config` and, after W006, by `validate_requirements`;
the `wording` block in `DEFAULT_CONFIG`; one scenario-heading pattern with the kind; kinds in `ears_body`; then spec sections 5-7.
Questions for the user: none (the spec's three questions are for the Chief of Staff and have a recommended answer each).
Risks:
- R1 Existing tests warn once a new project has the rules (39 tests)
- R2 Both public specification pages run their examples
- R3 Position of the block and its second `tiers:` key break text edits of config.yml
- R4 The example SVG is byte-exact on Linux only, and a stacked PR gets no CI
- R5 The shared heading pattern changes the W003 suggestion
- R6 The new SwRS is held to the repository contract

## Files and entry points

Code, under `src/okf_schema/okfreq/`:

| Where | Change (spec 1-4) |
|---|---|
| `wording.py` (new) | settings check, ten checks, messages; `@implements_req` of the new SwRS |
| `core.py` `DEFAULT_CONFIG` 75-93 | `wording` block, before `scopes:` (R3) |
| `core.py` `load_config` 968-1021 | check settings, write no default; follow the validators at 1051-1068 |
| `core.py` `validate_requirements` 3051-3277 | after the W006 lines 3272-3273, outside `if scan:` |
| `core.py` 2423-2480 `_scenario_headings` | accept `(kind)`; share the pattern with `html_model.py:152` |
| `core.py` `ears_body` 263-325, `create_requirement` 1792-1951 | kinds only when the rule is on and `kinds` has nominal and boundary |
| `cli.py` init 112, validate 259, lint 399, `--prose` help 249 | help and docstrings only |

No other code change is needed for counting: `report()` (core.py 3546) and `status` count every finding without `W`.

Points that decide correctness:
- `wording.py` must not import `core`, and `RequirementError` lives there (core.py:350): raise a `ValueError` of its own and convert it in `core`, so the CLI exits 1 with no traceback.
- The settings check needs the configured tier names (`unknown tier SyRS`). "StRS" and "SwRS" in `actors` and `use_case_diagram` come from `derives_from`; `sections` is keyed by tier name.
- In acceptance-paths mode `ears_body` rewrites the literal `### Scenario: <nominal` to add `S1:`. Adding the kind must not stop that replacement. With the rule off the text stays byte for byte.
- `Scenario` in `sections` means the `### Scenario ...` headings, not any heading that starts with "scenario" (a `## Scenarios` group). The first heading is skipped whatever its level.
- `scenarios:` is written by `okfreq new` only in acceptance-paths mode: test C11 there.

Data, docs, tests (spec 5-7):
- `requirements/config.yml`: four rules before `scopes:`; `tests/test_okfreq_wording.py` in scope `okfreq` `test_dirs`. `requirements/guidelines/project.guidelines.md`. New SwRS is `-021`.
- `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`: "Form of a requirement" (line 79), "Tier-specific authoring formats" (307-336). Installed copy by `just refresh-requirements-guideline`.
- `skills/okfreq/SKILL.md`, `skills/okfreq/references/operations.md`, `skills/okfreq-gardening/SKILL.md`, `skills/okfreq-setup/SKILL.md`.
- `docs/source/reference/okfreq-{configuration,cli,frontmatter}.md`, `docs/source/how-to/okfreq-build-requirement-base.md`, `docs/source/explanation/project-feature-coverage.md`, `docs/spec/okf-rec.md`, `docs/source/specifications/okf-rec.md`.
- `examples/okfreq-examples`: `showcase.py` (outcome `wording_rules`), `README.md` (about line 61), generated files.
- `tests/test_project_contract.py` (check the setting, C13); page checks can copy `test_the_pages_name_the_finding_and_the_setting` in `tests/test_okfreq_cli.py`.

Values others measure from:
- `tests/test_examples.py` asserts 15 showcase outcomes: becomes 16.
- The four old example titles: `justfile` 165, 171, 177, 183, the example README, the generated tiers, indexes, `dist/` report, manifest and SVG. The same words elsewhere (`tests/test_okfreq.py`, docs illustrations) do not depend on the example.
- `tests/scope_support.py` `write_scopes` replaces everything from `scopes:` to the end of the file.
- `showcase.py` disposable projects use "Write a packing list", which will now print W007. Harmless; rewording it keeps the showcase output clean.

## Risks

Measured with a throwaway prototype (no settings check, no kinds written) in `work/scratch/p`, against an unchanged copy in `work/scratch/b`, without chromium, in an ad-hoc uv environment on Python 3.12.
On the repository bundle it confirms section 5: the four rules to turn on have no finding; `one_shall` 17, `title_imperative` 11, `scenario_kind` 36, `description_length` 2.

### R1 Existing tests warn once a new project has the rules (39 tests)
39 tests fail only with the prototype: `test_okfreq.py` 15, `test_public_specs.py` 12, `test_okfreq_cli.py` 4, `test_okfreq_projection.py` 3, `test_okfreq_acceptance_paths.py` 3, `_cli.py` 1, `test_file_links.py` 1.
38 report a wording warning (tests per rule: `title_imperative` 37, `scenario_kind` 25, `one_shall` 15, `sections` 13); the other one is R3.
Text from `okfreq new` loses its `scenario_kind` hits once the kinds are written; titles and descriptions given by the tests still need editing. The spec forbids narrowing the checks.
The unchanged copy already had 12 failures and 2 import errors (browser launch, HTML report, file-link roots); not checked in the project's own environment. Not run: `test_acceptance_core`, `test_cli_core`, `test_integration`, `test_shipped_files`, `test_skill_installer`, chromium tests.

### R2 Both public specification pages run their examples
`tests/test_public_specs.py` runs `docs/spec/okf-rec.md` and also the blocks of `docs/source/specifications/okf-rec.md`, both on `okfreq init`. So the second page must change, not only be reviewed.
Titles are not enough: fixtures whose body lacks the mandatory sections report `sections` too. Each invalid example must still give exactly its codes.

### R3 Position of the block and its second `tiers:` key break text edits of config.yml
The block must precede `scopes:` (see `write_scopes`).
`_edit_config` replaces every occurrence, so `tiers:\n` -> `levels:\n` also renames `wording.sections.tiers`: `test_config_merge_normalizes_legacy_levels_to_tiers[legacy_destination]` fails, and with the settings check it would refuse `wording.sections.levels`. Anchor the edit in the test.

### R4 The example SVG is byte-exact on Linux only, and a stacked PR gets no CI
`test_the_example_svg_is_what_the_command_draws` compares bytes on Linux only; this machine has no WSL or Docker. A recipe run on Windows rewrites the SVG: restore the checked-in file and edit only its `aria-label` (one occurrence of "Export a report").
`just preflight` runs that recipe again and regenerates `CHANGELOG.md`: review the diff and restore what is not meant.
`.github/workflows/ci.yml` runs on pull requests to `main` only, so the Linux check waits until the PR targets `main`.

### R5 The shared heading pattern changes the W003 suggestion
Today `### Scenario S2 (failure): X` matches neither pattern of `core.py`: the whole heading is the title and the ID is numbered in order. With the change the ID is S2 and the title X.
Only `okfreq new` and the block suggested by W003 use this, so no file is rewritten. An existing project with such headings and no `scenarios:` sees a different suggestion. Required by spec section 4.

### R6 The new SwRS is held to the repository contract
`test_project_contract.py` wants no finding with `--prose` and links checked, so the SwRS meets the four rules. `missing_markers: error` wants both markers.

## Questions for the user

None.

## Evidence plan

Kind of change: CLI behavior (findings, exit codes, generated text), plus guideline, docs and example. No screenshot guideline in the repository: terminal transcripts and pytest.
"Before" is this branch head unless stated; "after" is the worktree (`uv run --python 3.12 --project <worktree> okfreq ...`).
Disposable projects go in `work/scratch/s/<id>` (short names: the path is already long). Tests in `tests/test_okfreq_wording.py` carry `@tests_req SwRS-OKFSCHEMA-OKFREQ-021#S<n>`.

| C | Scratch | What shows it |
|---|---|---|
| C1 | `s/c1` | one SwRS with two SHALL; each setting case through `validate`, `--json`, `lint`, `lint --check`; exit codes; file hashes unchanged after `lint` at error; the link case exits 2 |
| C2-C6 | tests | parametrized per rule and level, limits 60/61 and 70/71, folded YAML, details, empty lists, five lifecycles |
| C7 | tests, `s/c7` | exact message per wrong setting, exit 1, no "Traceback"; one transcript |
| C8 | `s/c8`, `s/c8b` | `init` then `validate` prints 0 errors, 0 warnings; `new` with the guideline's example texts in both modes |
| C9 | `s/c9` | project made by 0.21.0 (`uvx --python 3.12 --from okf-schema==0.21.0`, or `git archive 5bfe42a`) with markers and texts breaking every rule; `validate` output of 5bfe42a saved first; then head `init --force`, hash of `config.yml`, same `validate`, `new` compared with 5bfe42a apart from UUID |
| C10 | `s/c10` | `config-merge` without `wording`, with a new rule, with a conflicting level, unquoted `off` |
| C11 | `s/c11` | acceptance-paths mode: headings, `scenarios:` titles, kind read from the HTML report manifest. The HTML code does not change, so no image is needed |
| C12 | `s/c12` | `--prose` with and without the block: W001/W002 identical; W007 without `--prose` |
| C13 | worktree, `s/c13` | `validate requirements` clean; `git archive` copy of the repository (not of the bundle alone, markers need the sources) with one title over 70 gives W007 |
| C14 | worktree | `git -C <worktree> diff --stat <base>...HEAD -- requirements/tiers` |
| C15 | `s/c15` | installed guideline and skills read for `wording`, the four kinds, W007; `test_skill_resources.py` |
| C16 | worktree | `just refresh-okfreq-examples` twice, `git status` equal after both runs; SVG handled as in R4 |
| C17 | tests | the block extracted from the docs page is accepted; `test_public_specs.py` |
| C18 | `s/c18` | two `generate-report --output-json`, rules off and warnings, equal apart from the date |
| C19 | worktree | `update-coverage --check`, `lint --check`, `just preflight` with `UV_PYTHON=3.12` |

Cannot be shown on this machine: the Linux byte comparison of the SVG, and the Linux jobs (3.12, 3.13) until the PR targets `main`. macOS never blocks. Chromium tests were not tried here.
