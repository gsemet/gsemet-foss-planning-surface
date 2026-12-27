# CR-131 investigation (base 011a1c0)

- Smallest change: `core.py` gets one reader of `follows` and `report()` builds `conformance` once; Markdown, both HTML forms and the manifest consume it. Add the checks, `W008`, the schema text, docs, skills, guideline, own requirements, example.
- Questions for the user: open: none
- Risk: an unquoted date passes as text
- Risk: requirement numbers 021 and 022 are taken by unmerged CRs
- Risk: CR-127 edits the same files and counts
- Risk: two reworded sentences are copied in many places
- Risk: output without the fields must not move
- Risk: the example is rebuilt from scratch by its recipe

## Files and entry points

Line numbers are approximate, at 011a1c0.

`src/okf_schema/okfreq/`

- `core.py`
  - `LIFECYCLE_DESCRIPTION` (114) and `schema_text` (500): add the sentence and the `known_deviation` property.
  - New `follows` helper beside `_scope_description_findings` (1295). That function has the letter-case hint `W008` needs. Call from `validate_requirements` at 3049; the per-requirement loop (3075-3180) gives the field error and `W008`.
  - Move `RETIRED_LIFECYCLES` here from `html_model.py:42`.
  - `report()` (3400-3735): top-level `conformance`, only when not empty. `report_schema()` (3808): the property, not required.
  - `write_markdown_report` (4112): `## Standards followed` between "By scope" and "By stakeholder requirement". `_markdown_title` (4106) escapes names. The deviation keeps its Markdown but must lose raw HTML (C8).
- `html_model.py`: `Area` (515) and `Req` (484) take the data from `report(root)` in `build_model` (792).
- `html_pages.py`: `area_page` (784), between the facts and `<h2>Use cases</h2>`; `use_case_page` (944); `behaviour_page` (1076). `search_items` stays.
- `html_single.py`: `render_single` (254), after the "Every active requirement" table, before the diagrams.
- `html_manifest.py`: `_scopes` (108) and `manifest_schema` (250), two optional scope keys.
- `html_common.py`: `description_html` (291) already converts one line safely; reuse it.
- `cli.py`: help of `validate`, `lint`, `scope`, `generate-report`. No logic. Notes use `versionchanged:: 0.22.0`.

Elsewhere

- Guideline: `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md` (110-127, 203); the two copies come from their recipes.
- Skills: `skills/okfreq/SKILL.md:130` (the lifecycle sentence, not listed in the spec), `okfreq/references/operations.md:244`, `references/embedding.md`, `okfreq-setup`, `okfreq-gardening`.
- Docs: `docs/spec/okf-rec.md` (field table 111-132, warnings near 41 and 496, rule 3 at 208; `tests/test_public_specs.py:864` requires each schema field in the table), `docs/source/reference/okfreq-{configuration,frontmatter,cli,report-formats}.md` (`frontmatter.md:71` has the lifecycle sentence), `okf-schema-vs-spec.md` (380-397), two how-tos, `explanation/project-feature-coverage.md`.
- Tests: `tests/fixtures/okfreq_format_names.json`, `test_okfreq_format_names.py`, `test_skill_resources.py:501`, `test_examples.py:38`, `test_project_contract.py`. A new test file must be added to `scopes.okfreq.test_dirs` (no globs).
- Own project: `requirements/config.yml` (`core.follows`), five `SwRS-OKFSCHEMA-CORE-*` (001, 004, 005, 006, 010; quote the values, they hold `: `), a new okfreq SwRS with `scenarios:`, `project.guidelines.md`, `tiers/log.md`, both `base.schema.yaml`.

The five section 6 texts agree with the "Differences kept on purpose" section and OKF §3.2, §5.1, §5.4, §6.4, §10 as read. C18 should note that the page words the `replaced_by` difference for `okfkb`/`okfreq`, while CORE-004 is in `core`.

## Risks

### Risk: an unquoted date passes as text

The spec (lines 121-123) says `2005-10-01` is read as a date. Here `parse_yaml` (`_internal/yaml.py:73-89`) turns every date into an ISO string. Run on the loader: unquoted `2005-10-01` gives a `str`, `1.10` a float 1.1, `0.29` a float.

So there is no traceback today, but `load_config` alone cannot tell an unquoted date from a quoted one: the C7 error and the "treated as absent" rule would silently not happen for it. The helper must also read `config.yml` raw (`make_yaml().load`) and refuse a `date`. The same holds for an unquoted date as `known_deviation`; test "not a text" with a number, a list and `null`, or check the raw frontmatter too.

### Risk: requirement numbers 021 and 022 are taken by unmerged CRs

CR-125 adds `SwRS-OKFSCHEMA-OKFREQ-021` (1051fdb) and CR-128 adds `-022` (b718a71). `okfreq new` in this worktree will pick 021. Use 023: renumber the new file before writing markers, and log it. Check again after a rebase.

### Risk: CR-127 edits the same files and counts

Pushed, not merged. It changes `core.py`, `docs/spec/okf-rec.md`, the shipped guideline, `showcase.py`, `requirements/config.yml` (`missing_markers: error`), `test_project_contract.py`, and takes the showcase count from 14 to 15. With this CR too, `tests/test_examples.py:38` must read 16. Whoever merges second rebases and recounts. `W006` is CR-127's; keep `W008`.

### Risk: two reworded sentences are copied in many places

"only adds `scenarios:`" appears in `core.py`, the shipped guideline and its two installed copies, both `base.schema.yaml`, `skills/okfreq/SKILL.md`, `operations.md`, `docs/spec/okf-rec.md`, `okfreq-frontmatter.md` and `test_skill_resources.py`. The "name the standard in the `description`" sentence is quoted by `test_skill_resources.py:501`.

### Risk: output without the fields must not move

C4. No new key, section, class or blank line when nothing follows (mind the string joins in `html_single.py` and the Markdown `lines`). `test_okfreq_format_names.py` requires every listed scope key in each scope: the two new keys need the exclusion `diagram` has for pages. New names also go in `requirements-report` docs and `embedding.md`, which `test_okfreq_html_stylesheet.py:468` compares. A `url` with a space or `)` must not break the Markdown link.

### Risk: the example is rebuilt from scratch by its recipe

`just refresh-okfreq-examples` deletes `examples/okfreq-examples/requirements` and rewrites it. `follows` (in the `Core:` one-liner) and `known_deviation` on `SwRS-CORE-001` must come from the recipe, or they vanish; a second run must leave no diff. On Windows: `--python 3.12`, do not commit the regenerated SVG, and review what `just preflight` rewrites (`CHANGELOG.md` included, not to be edited by hand).

## Evidence plan

Kind: visible report pages and Markdown, CLI findings, two data contracts, shipped text. No screenshot guideline in the project rules.

Before and after

- Reports of the example and of `requirements/` from a base build (the merge base, for instance `uvx --python 3.12 --from "git+file:///C:/Users/gaeta/Projets/okf-schema@<sha>"`, not tried) and from the head.
- C4: a disposable bundle with neither field, all reports plus `validate` and `scope`, base against head, ignoring date, version and the JSON Schema. Base `5bfe42a`; if CR-127 lands first, the merge base, and say so.
- CLI: exact text and exit code of `validate`, `validate --json` and `lint --check` for `W008` and each wrong value, the unquoted date included.

Screenshots (C14), head, with the same example pages at base as "before"

- Area page, requirement page, one-page report.
- One deviation (example `Core`), none (disposable bundle with `follows`), five (`requirements/` scope `core`).
- Wide (about 1280 px) and narrow (about 390 px), in the environment's browser or headless Chromium.
- Serve over `python -m http.server` on 127.0.0.1, so no image shows a file path with the user name.

Cannot be shown: that the product conforms (okfreq checks nothing); the published site and an embedding host; the macOS job (allowed to fail); byte-exact SVG on Windows.
