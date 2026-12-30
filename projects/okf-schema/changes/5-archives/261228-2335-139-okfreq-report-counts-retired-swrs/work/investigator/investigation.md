# CR-139 investigation (base c75e4a6, CR-138 merged)
Smallest change, report: in `report()` drop retired IDs from coverage targets, missing lists, exemptions, `linked_swrs`, use-case totals and `totals.requirements`; the two old modes read `test_covered(child)`; `population` says so.
Smallest change, leftover: `use_utf8_output` reconfigures both streams with `errors="backslashreplace"` (stdout has the same fault).
Also: text that turns false (some not listed by the spec), two requirements, the checked-in example, one stale assertion.
Q1 "Two tracebacks the one-line fix leaves": interactive Windows console, and the `index.md` write. Leave both (recommended) or fix here?
R1 "Retired StRS row in Markdown": its totals drop it but its table row would stay; recommended: drop the row.
R2 "Statements that turn false": HTML one-page sentence, skill, two reference pages, SwRS-OKFREQ-016#S10, a test assertion.
R3 "A scope with only retired requirements": it leaves `scopes` and the Markdown "By scope" table.
R4 "Counts that keep retired requirements": `marker_coverage.implemented`/`tested`, `legacy.schema_health`, `legacy.lifecycle`.
R5 "Escapes instead of bytes": on a C locale, stdout shows `\udc80` where 0.23.0 wrote the raw byte.
R6 "Exempt fix also moves HTML and manifest": use-case states and figures change there too in the two old modes (wanted, point 6).

## Files and entry points

Paths are relative to the worktree.

Report, `src/okf_schema/okfreq/core.py` (`RETIRED_LIFECYCLES` 138, `lifecycle_field` 1244, `report` 4143-4488):
- after 4199: the set of retired IDs, read from `lifecycle_field(config)`;
- 4230-4247: iterate only requirements in force (missing lists, exemptions, `coverage_targets`). This carries `totals`, `scopes`, each record's `coverage_target` and the Markdown SwRS table (filter at 5088);
- 4256-4260: leave retired children out of `linked_swrs`;
- 4270-4275: `test_covered(child)` in place of `child in tested`, old modes only;
- 4267 stays: acceptance mode must keep receiving `tested` (targets only), or an exempt SwRS turns from `exempt` to `covered` (point 5);
- 4291-4293 and 4429-4439: totals and path sums skip retired StRS. Keep the StRS's block in `stakeholder_coverage`: its record's fields come from it;
- 4403 population text; 4415 `len` of requirements in force.

HTML: `html_model.py` needs no change. `use_case_tested` (647-671) reads the report's statuses; its retired filter becomes redundant, harmless. `html_single.py` 382-384 (the sentence on the difference) and `_tested_rule` 269-278 (an exempt behaviour with a test now counts) need new words.

Leftover: `src/okf_schema/_internal/utils.py` 44-46 and its docstring. Callers: `cli.py` 67, `okfkb/cli.py` 40.

Not affected, checked by search: only `write_json_report`, `write_markdown_report` and `html_model.build_model` call `report()`, so `validate`, `lint`, `trace`, `graph`, `status`, `purge`, `move` and `update-coverage` read none of the changed values. The shared guideline under `src/okf_schema/data/requirements/` and `skills/okfreq-gardening/` state none of these rules.

Text to change:
- `docs/source/reference/okfreq-cli.md`: `generate-report` row, 446-450, and 946-947 (purge: "counts retired requirements as targets", not in the spec);
- `docs/source/reference/okfreq-report-formats.md` 219-223 (same claim, not in the spec);
- `docs/source/reference/okfreq-acceptance-paths.md` 50-59; `okfreq-configuration.md` coverage modes (about 115-168);
- `docs/source/explanation/okfreq-coverage-boundaries.md` 45-76 (mode table, not in the spec); `project-feature-coverage.md`; `CHANGELOG.md` `## Unreleased` / `### Fix`;
- `skills/okfreq/references/operations.md` 107-110 (calls the difference expected).

Requirements: two new scenarios (S6, S7) in `requirements/tiers/swrs/okfreq/SwRS-OKFSCHEMA-OKFREQ-004.md`; reword `SwRS-OKFSCHEMA-OKFREQ-016.md` S10 (line 175, "which can differ from the JSON and Markdown reports"); entry in `requirements/tiers/log.md`; then the commands of `requirements/guidelines/project.guidelines.md`.

Tests:
- new report tests in `tests/test_okfreq.py` (already in the okfreq `test_dirs`);
- leftover test beside the UTF-8 one, `tests/test_kb_update_dry_run.py` 224, `@tests_req SwRS-OKFSCHEMA-OKFKB-004#S7`, name `bad\udc80.md`, pipes captured, skip on `OSError` (macOS refuses the name);
- `tests/test_okfreq_html_report.py` 929-930: `report(retired)["totals"] != report(plain)["totals"]` becomes `==`;
- `tests/test_examples.py` 73-89: asserts `missing` and lists `SwRS-CORE-003` in `linked_swrs`.

Example: `examples/okfreq-examples/README.md` 71-83 (section explains the lower figure), `dist/requirements-report.json` and `.md`, one new entry in its `requirements/tiers/log.md`.

## Risks

R1. `write_markdown_report` lists every StRS under "By stakeholder requirement". A retired one would keep a row, possibly "missing", while the SwRS table drops retired rows and HTML lists none. The spec is silent on the row; filtering it there is one line and keeps the JSON record.

R2. Listed above. Search done on the old claims ("JSON report", "counts retired", "differ").

R3. `scopes` is built from coverage targets (4358), so an all-retired scope disappears, as an all-exempt one does today. Every scope figure and percentage derives from the same set; with no target a percentage reads 100.

R4. The spec says "in no total". `totals.requirements` is one, so it drops retired (Studio: 754 to 752; Markdown "Requirements: N (M coverage targets)" follows). `marker_coverage.implemented`/`tested` count marked IDs and are outside the schema contract (OKFREQ-004 S5); `legacy.schema_health` and `lifecycle` count files. Proposed: leave these.

R5. `surrogateescape` would keep the raw byte but still fails on a surrogate such as `\ud800` (possible on Windows), so `backslashreplace` is the one that never fails.

## Questions for the user

Q1. "Two tracebacks the one-line fix leaves". The spec says no `okfkb` or `okf-schema` command that prints such a name has a traceback. The `reconfigure` fix covers pipes and redirected files. Two cases remain, both already in 0.23.0:
- interactive Windows console: Click writes there through its own strict UTF-16 stream and ignores the stream's error handler (measured with `work/scratch/console_probe.py`);
- `okfkb update` and `okf-schema index` still crash on a bundle holding such a concept name, when writing `index.md` (`api.py` 825), not when printing (measured with the fix simulated).

Recommended: leave both out and record them as a follow-up. Fixing the console means escaping at every print site of the two CLIs, or hooking a private part of Click; the `index.md` case needs a decision on how to link such a name. Without an answer the Builder can take the recommendation.

## Evidence plan

Kind: change of report values and of CLI output, no new screen. The project has no screenshot rule: text from the test environment is the evidence, no image.

1. Studio copy. Before, measured today on `origin/main` c055fb2f with base code: 102 of 108 use cases covered; the 6 "missing" are exactly the spec's six (Studio has moved since "6 of 15"); totals 754 requirements, 642 targets, 640 tested (99.69 %); 2 retired. Expected after: 108 of 108; 752, 640, 640 (100 %). Show a diff of every use case's state before and after: six lines. Make the copy with `git archive` into a new empty folder under `work/scratch`, run with `python -I -B`, delete it afterwards (I deleted mine; it holds owner e-mails). `work/scratch/studio_baseline.py` prints the states.
2. Example reports, diff of `dist/`. Predicted: source and test coverage 66.67 % (2/3) to 100 % (2/2), StRS 0/1 to 1/1, "Requirements: 4 (3 coverage targets)" to "3 (2 ...)", the `SwRS-CORE-003` row gone, its JSON record kept with `coverage_target: false`. Regenerate with `justfile` lines 210-213 only: the whole `refresh-okfreq-examples` rebuilds the fixtures and an SVG that is byte-exact on Linux only.
3. Each new test failing on the base and passing after; per mode, the same use-case state in JSON, Markdown and HTML.
4. Surrogate name: `work/scratch/surrogate_probe.py` (run with the worktree's Python) lists tracebacks across both CLIs: many before, only `update` and `index` expected after.

Cannot be shown: the output on an interactive console or on macOS; that any linked test passed (a marker is a link).
