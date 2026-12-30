# The okfreq reports leave out retired SwRS and see the tests of exempt ones

## Goal

A use case (StRS) reads "covered" in the JSON and Markdown reports when its behaviours in force are
covered. Today it can read "missing" for two wrong reasons: a behaviour that was replaced, or a behaviour that
has a test but is exempt from markers.

## Baseline

`main` at 43f2217 (0.23.0), function that builds the report in `src/okf_schema/okfreq/core.py` (about lines
4195 to 4480). Run with 0.23.0 on the requirements of Markdown OKF-Schema Studio (mode
`linked-swrs-and-validation-test`), 6 of its 15 "missing" use cases are wrong:

| Use case | Only reason |
| --- | --- |
| `StRS-MDOKFSTUDIO-GFM-001`, `StRS-MDOKFSTUDIO-PREVIEW-001` | a linked SwRS is `superseded` and has no test; its replacement is linked and covered |
| `StRS-MDOKFSTUDIO-DELIV-002`, `-TRUST-005`, `-TRUST-006`, `-WORK-001` | a linked SwRS has `annotation_exemption: true` and one test, which is ignored |

- `linked_swrs` takes every SwRS that derives from the StRS, whatever its lifecycle.
- `tested` holds only the SwRS that are not exempt.
- Retired SwRS are also coverage targets: they count in the totals, the scopes, `missing_implementation`
  and `missing_tests`.
- The HTML pages leave retired requirements out of every figure (`use_case_tested` and the statistics in
  `okfreq/html_model.py`). `docs/source/reference/okfreq-cli.md` documents the difference: "the HTML can read
  *tested* where the JSON and Markdown reports read *missing*".

## What changes

"Retired" is `RETIRED_LIFECYCLES`: `superseded`, `deprecated`, `archived`, read from the configured
lifecycle field.

1. **Use cases.** In the three coverage modes, a retired SwRS is left out of `linked_swrs` and of the decision. A
   StRS whose linked SwRS are all retired is "missing", like one with none.
2. **Figures.** A retired requirement is not a coverage target (`coverage_target: false`). It is in no total,
   no scope figure, no list of missing implementation or tests, and no list of exemptions. A retired StRS is
   not in the totals of the use cases.
3. **Records.** A retired requirement keeps its record in `requirements`, with its lifecycle, its links and
   the files that name it.
4. **Exempt SwRS, modes `linked-swrs` and `linked-swrs-and-validation-test`.** One that has a test that counts is
   `covered` in `linked_swrs`. One that has none stays `missing`. It stays out of the coverage targets and
   in the list of exemptions.
5. **Mode `linked-swrs-and-acceptance-paths`.** An exempt SwRS with a reason stays `exempt` and satisfies its
   use case, as today.
6. **HTML pages.** Their figures do not change for retired requirements, and the retired behaviours of a use case
   still show there. Point 4 applies to them too. The states of a use case are then the same in the HTML,
   JSON and Markdown reports.

`format_version` stays 3 and the JSON Schema of the report still accepts it. `coverage_definition.population` says
that retired requirements are left out.

`okfreq validate`, `lint`, `trace`, `graph`, `status`, `purge`, `move` and `update-coverage` do not change:
check that none reads the changed values.

## A leftover of CR-138, one line

`use_utf8_output` (`src/okf_schema/_internal/utils.py`) sets the error handler of standard error to `strict`; it was
`backslashreplace`. `okfkb validate` on a broken file whose name is not valid Unicode then ends with a
`UnicodeEncodeError` traceback, where 0.23.0 printed the name. Standard error gets `errors="backslashreplace"`, and
no command of `okfkb` or `okf-schema` that prints such a name on it has a traceback. If standard output has
the same fault for the same names, treat it the same way. One test with a name that holds a lone surrogate.

## Documentation, skills and requirements

- `docs/source/reference/okfreq-cli.md`: the sentence on the difference between the HTML and the other reports
  goes, except for what remains true (`n/a` with other tiers). The `generate-report` row says what is
  left out.
- `docs/source/reference/okfreq-acceptance-paths.md` (table of the modes) and
  `docs/source/reference/okfreq-configuration.md` (coverage modes): retired and exempt SwRS in each mode.
- `skills/okfreq/`, and the shared requirements guideline in `src/okf_schema/data/requirements/` only where it
  states one of these rules.
- Requirements: a scenario for each of the two rules in the SwRS that owns the report, with markers,
  refreshed generated fields and an entry in `requirements/tiers/log.md`.
- `docs/source/explanation/project-feature-coverage.md`, `CHANGELOG.md` (`### Fix`, unreleased section).
- `examples/okfreq-examples/`: regenerate the reports; explain any change of a figure.
- Release notes are written by the version pull request, not here.

## Tests to have

- In each mode: a use case with a covered live SwRS and a retired one with no test (`superseded`,
  `deprecated`), a use case whose SwRS are all retired, a retired StRS.
- In the two old modes: an exempt SwRS with a test, an exempt SwRS with none. In the third: both stay `exempt`.
- The totals, scopes and missing lists, before and after a requirement is superseded.
- For each bundle, the state of each use case is the same in the JSON, Markdown and HTML reports.
- Each new test of a defect fails on 43f2217.

## Evidence at the end

On a throwaway copy of the requirements of Markdown OKF-Schema Studio (`git archive` of its `origin/main`, never
its checkout), the six use cases above go from "missing" to "covered" and no other use case changes state.

## Out of scope

- An exempt SwRS with no test that would satisfy its use case in the two old modes.
- Any change in Studio's repository.
- What `purge` deletes.
