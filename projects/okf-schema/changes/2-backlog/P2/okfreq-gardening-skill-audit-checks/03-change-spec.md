# okfreq: warn on missing markers, and a deeper gardening audit

Project: okf-schema. Destination: running batch batch-03. The release is out of scope.
Base: `origin/main` at `5bfe42a` (0.21.0) or later. This change lands before `wording-checks`,
which takes the next warning code after the one used here.

## Goal

Two gaps, found while gardening the requirements of Markdown OKF Studio:

1. A software requirement in force had no `@implements_req` marker, and no okfreq check said so.
   `okfreq validate` and `okfreq lint` now say it, for every project, as a warning. A project that
   wants it can turn the warning into an error.
2. The `okfreq-gardening` skill checks that markers and links exist, not that they mean something.
   It now also asks whether each marker is in the right place, each scenario is tested, each parent
   is the right one, and each StRS is true, complete and readable.

## Decisions

From `02-answers.md`:

1. **Level** (the user's choice). A warning for everybody, which does not change the exit code, and
   a setting in `config.yml` that turns it into an error. okf-schema turns it on for its own bundle.
2. **Code.** `W006`, the next free one.
3. **In force** excludes `draft`, `deprecated` and `superseded`.
4. **`lint`** reports it as it does the other findings of `validate`.
5. **Skill.** The seven additions of the request go into `skills/okfreq-gardening/SKILL.md`, in a
   reference file if the skill would become too long. All are generic, nothing of Studio.
6. **Marker blocks** (many IDs in a header) are an audit instruction in the skill, not a check in
   okfreq.
7. The Studio restructure is done: nothing here migrates Studio.

Technical consequences, chosen here:

- The setting is `missing_markers`, top-level, with the values `warning` (the default) and `error`.
  There is no `off`, since the warning is for everybody.
- okfreq sorts findings by their first letter: one that starts with `W` is a warning. At level
  `error` the finding therefore has no code, like the other errors of okfreq, and names the setting.
- "SwRS" means the requirements the report already expects markers on: the leaf tiers
  (`_leaf_levels`), which are the SwRS in every default configuration. A SwRS that has a tier below
  it is not reported, because the scan does not record markers on it.
- The skill is already 310 lines long, so the seven additions go into a new reference file.

## What changes

### 1. The check, in `validate_requirements` (`src/okf_schema/okfreq/core.py`)

A requirement is reported when all of this is true:

- its tier is a leaf tier;
- its lifecycle value is not `draft`, `deprecated` or `superseded`. Any other value counts as in
  force, a project's own values included;
- `annotation_exemption` is not `true`. An exemption without a reason is already an error, and is
  not reported twice;
- it has no implementation marker in the configured `source_dirs`, or no test marker in the
  configured `test_dirs`.

There is one finding per requirement, naming what is missing, in the order of `load_requirements`:

```text
W006 <file>: SwRS-X has no implementation marker (@implements_req) in the source_dirs of config.yml. <advice>
W006 <file>: SwRS-X has no test marker (@tests_req) in the test_dirs of config.yml. <advice>
W006 <file>: SwRS-X has no implementation marker (@implements_req) in the source_dirs and no test marker (@tests_req) in the test_dirs of config.yml. <advice>
```

`<advice>` is: `Put the marker beside the code or the test that already does this; never add one only
to silence this finding. If no marker can apply, ask the owner for an annotation_exemption with its
exemption_reason.` The keywords are those of `markers` in `config.yml`.

At level `error` the text is the same without `W006 `, and ends with ` (missing_markers: error)`.

- **Marker present or not.** One marker is enough, in every `strs_test_coverage_mode`. A SwRS with
  three scenarios and one tested has a test marker and gives no `W006`; the report goes on counting
  it as not covered. A marker that names a wrong scenario has its own error, and no `W006` on top.
  `@accepts_req` is not a test marker.
- **The scan now runs in every mode.** Today `validate` scans the files only in mode
  `linked-swrs-and-acceptance-paths`. It scans once per validation, and the existing check of that
  mode uses the same result.
- **No new crash.** `marker_scan` fails on a `scopes` that is empty or not a mapping, which
  `validate` accepts today in the other two modes. Such a configuration must not give a traceback.
- **Not changed:** `okfreq trace`, `okfreq update-coverage`, and the keys and numbers of the reports.
  The report's `missing_implementation` and `missing_tests` keep listing drafts and retired
  requirements, so their counts can be higher than the number of `W006`.
- At level `error`, whatever counts errors counts this one too: `okfreq status`, and the `errors` of
  the JSON report. No key is added and no `format_version` moves.

### 2. The setting `missing_markers`

| `config.yml` | SwRS in force without a marker | Exit code of `validate`, `lint`, `lint --check` |
|---|---|---|
| no `missing_markers` | `W006` | not changed by it |
| `missing_markers: warning` | `W006` | not changed by it |
| `missing_markers: error` | error | 1 (2 when a link also leaves `tiers/`, as today) |
| any other value | not checked | 1: `unsupported missing_markers: strict; expected one of: warning, error` |

- A wrong value is refused when the configuration is read, as for `strs_test_coverage_mode`.
- `load_config` does not write the default into the configuration it returns. Otherwise
  `okfreq config-merge` would save `warning` in a file that never had the key, and refuse an incoming
  `error` as a conflict.
- `okfreq init` does not write the key: absent means `warning`. `DEFAULT_CONFIG` does not change.
- At level `error`, `okfreq lint` stops before it refreshes the navigation, as for any other error. A
  requirement written before its code stays `draft` until the markers exist, which is already the
  meaning of `draft`.
- `requirements/config.yml` of this repository gets `missing_markers: error`. Measured at `5bfe42a`:
  its 36 SwRS are `proposed`, 35 have both markers, and the last one,
  `SwRS-OKFSCHEMA-OKFKB-005`, is exempt with a reason. No requirement has to change.

### 3. The gardening skill

A new file, `skills/okfreq-gardening/references/audit.md`, holds the seven additions.
`SKILL.md` links to it (a test requires the link) from Phase 4 and from the phases below, and stays
the short path through the work:

- Phase 2: read `W006`, and choose the large-bundle audit when the bundle needs it.
- Phase 4: what to do with `W006`: find the code or the test that already does this and propose its
  marker; when there is none, report the gap. Never add a marker, a test or an exemption to silence
  it. Level `error` is the project's choice, never changed during an audit.
- Final report: the findings of the seven checks, by category.

The whole audit is read-only. Each finding names the requirement, the evidence (`file:line`), the
proposed change and who decides. The existing rules on confirmation and approval apply to any fix.
The reference file says, for each check, what to compare, what to report and what not to conclude:

1. **Marker placement.** Report a block of markers in a file header; a comment that lists many IDs;
   a companion file whose IDs are attached to no test; one declaration that carries many unrelated
   IDs; a marker on a test that checks another requirement. Say how to find them: `okfreq trace
   --json` gives the files, and the line of test and acceptance markers only, and lists a file once
   for repeated markers, so the marker lines themselves must be searched and read. No number of IDs
   is a limit: the question is whether the code or the test beside the marker does what the
   requirement says. A companion file that the project's guideline allows is reported only when its
   IDs are attached to no test.
2. **Tests against scenarios.** For each SwRS, read its GIVEN-WHEN-THEN scenarios (nominal, boundary,
   refusal) and its marked tests side by side. List the scenarios no test checks, and the real tests
   cited in the verification notes that carry no marker. A marker or a `#S<n>` alone does not show
   that the scenario is checked: read the assertions.
3. **Parent fit.** Check that each SwRS derives from the use case it serves. A shared rule derived by
   many StRS should be cited with `depends_on` by the SwRS that rely on it. It still needs one valid
   parent.
4. **StRS consistency.** Compare the text of each StRS with its SwRS and with the code: counts,
   settings, known issues already fixed. An `approved` StRS is only reported; its fix needs the owner.
5. **Missing StRS.** Compare the StRS in force with what the product offers: commands, settings,
   documentation, release notes, groups of end-to-end tests. Report the use cases that have no StRS,
   and the umbrella StRS that hold several use cases. Create none without a decision.
6. **Readability of StRS.** Report the longest ones with their word count, and a missing diagram only
   where the project defines one. A limit comes from the project's guideline; the skill sets none.
7. **Large bundles.** Do a read-only audit before any change: one part per scope, given to sub-agents
   with one shared brief, one table per StRS in each part, then one synthesis that merges duplicates
   and orders the findings. Without sub-agents, do the scopes one after the other with the same brief.
   The reports are written outside `tiers/`.

The text names no rule, path, ID or count of Studio. The skill folder is scanned for markers by this
repository, so an example marker in it must not start a line.

### 4. Documentation, other skills, requirements, examples

- **Docs.** `docs/source/reference/okfreq-configuration.md`: the setting, in the table and in a short
  section with the finding. `docs/source/reference/okfreq-cli.md`: the rows of `validate` and `lint`.
  `docs/source/reference/okfreq-acceptance-paths.md`: `W006` is not specific to a mode.
  `docs/source/how-to/okfreq-build-requirement-base.md`: the check before a commit, the CI job, and
  what the gardening skill now audits. `docs/source/explanation/project-feature-coverage.md`: one row.
- **What the docs must say.** A marker is a link, not proof that a test passes or that the code is
  right. When every requirement is reported, look first at the folders of the scopes
  (`okfreq trace --json`, key `warnings`).
- **Public specification.** `docs/spec/okf-rec.md`: the finding and the setting, apart from the
  findings of the third mode. `docs/source/specifications/okf-rec.md`: reviewed, and the change
  summary says why it changed or not.
- **Other skills.** `skills/okfreq/references/operations.md`: the setting, and the repair of `W006`
  beside that of `W003` to `W005`. Its sentence "These checks do not require [...] every requirement
  to have markers" is no longer true and is corrected. `skills/okfreq/SKILL.md` and
  `skills/okfreq-setup/SKILL.md`: reviewed, and changed where they say what `validate` checks.
- **Shipped guideline.** `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`: one
  point on `W006` and `missing_markers`. The installed copies are refreshed by their recipes.
  `requirements/guidelines/project.guidelines.md`: this repository uses level `error`.
- **Docstrings and help.** `validate_requirements` and the commands `validate` and `lint`.
- **Requirements.** `SwRS-OKFSCHEMA-OKFREQ-005` gains a scenario S7 for the check and its setting.
  `SwRS-OKFSCHEMA-OKFREQ-008` gains a scenario S5 for the audit of the gardening skill, and lists the
  new file in `agent_skill_files`. Both stay `proposed`. Generated fields, indexes and
  `requirements/tiers/log.md` follow.
- **Example.** `examples/okfreq-examples/showcase.py` gains one outcome, `missing_markers`: `W006` on
  a disposable project, then the error, then the marker added and the check clean. The count in
  `tests/test_examples.py` and `examples/okfreq-examples/README.md` follow.
- **Existing tests.** Some build a `proposed` or `approved` SwRS without markers and expect no
  finding. They get the markers, or name `W006`; the check is not narrowed to suit them.
- `CHANGELOG.md` is not edited by hand.

## Out of scope

- A check in okfreq on marker blocks, on the place of a marker, or on the number of IDs.
- A level `off`, a level per scope or per tier, and an option of `validate` or `lint` for it.
- A finding for a scenario without a test: the report already counts it.
- Wording and length checks (`wording-checks`), and the form of a requirement (`guideline-form`).
- Changing the counts of the reports, or what `okfreq trace` prints.
- Rewriting this repository's requirements, and anything in Studio's repository, the refresh of its
  copy of the skill included.
- The release.

## Evidence

The tests carry their requirement markers. Where no file is named, `tests/test_okfreq_cli.py`.

- **C1**: a `proposed` SwRS with no implementation marker, one with no test marker and one with
  neither each give one `W006` with the exact text, exit 0 from `okfreq validate`, and are in
  `warnings` of `--json`. The first is the case of the request.
- **C2**: no `W006` for `draft`, `deprecated`, `superseded`, an SwRS with `annotation_exemption: true`,
  an StRS, and an SwRS with both markers. There is one for `approved` and for a project's own
  lifecycle value.
- **C3**: in each of the three modes the same project gives the same `W006`. In mode
  `linked-swrs-and-acceptance-paths`, an SwRS with one scenario tested out of two gives none, and an
  SwRS whose only test marker has a wrong fragment gives its existing error and no `W006`.
- **C4**: setting matrix, on one project with one SwRS without a marker, for `validate`, `lint` and
  `lint --check`:
  - key absent: `W006`, exit 0.
  - `warning`: `W006`, exit 0.
  - `error`: the error text of section 1, no `W006`, exit 1, and `lint` writes nothing.
  - `error`, and a link that leaves `tiers/`: exit 2.
  - `strict`: the exact message of section 2, exit 1, no traceback.
- **C5**: with `missing_markers: error` and every marker present, `validate` and `lint --check` exit 0.
- **C6**: markers renamed in `config.yml` are found, and named in the message.
- **C7**: a `scopes` that is empty, null or a list gives no traceback in any mode.
- **C8**: `okfreq config-merge` brings `missing_markers: error` into a configuration that lacks the
  key, with no conflict; merging a file without the key does not add it. A new `okfreq init` project
  has no such key, and `okfreq validate` reports `0 errors, 0 warnings` on it.
- **C9**: on a project with a missing marker and no setting, the JSON report and `okfreq trace --json`
  are the same as those of `5bfe42a`, the date and the version apart.
- **C10**: at the head under test, `requirements/config.yml` holds `missing_markers: error`, and
  `okfreq validate requirements` gives no error and no warning. In a throwaway copy of the repository
  with the only implementation marker of one SwRS removed, `okfreq lint requirements --check` exits 1
  and names that SwRS. `tests/test_project_contract.py` checks the setting.
- **C11**: the skill installed by `okfreq install-skills` holds `references/audit.md`, linked from
  its `SKILL.md`, with a part for each of the seven checks, the `approved` rule of check 4, and no
  link to `docs/` or `src/` (`tests/test_skill_resources.py`). It names nothing of Studio, and
  `okfreq trace requirements --json` still has no unknown ID.
- **C12**: the audit works when it is followed. The Verifier prepares a disposable project with one
  planted defect for each of checks 1 to 6, one of them on an `approved` StRS, and follows the
  installed skill only. The audit reports all six with their evidence, changes no file of the
  project, and only reports the approved StRS. The Verifier also reads check 7 and says whether a
  brief can be written from it alone.
- **C13**: `just refresh-okfreq-examples` runs, with the outcome `missing_markers`; a second run
  leaves no diff. The retired `SwRS-CORE-003`, which has no marker, gives no `W006`.
- **C14**: the documentation and the public specification name `W006` and `missing_markers`; the
  marked examples of the specification still give exactly the codes they name
  (`tests/test_public_specs.py`).
- **C15**: `okfreq update-coverage requirements --check` and `okfreq lint requirements --check` pass
  with the two new scenarios linked to their tests; `just preflight` is green, and the diffs it
  generates are reviewed.

## Questions for the Chief of Staff

None. The answers settle what the change depends on; the choices made here are listed under
"Technical consequences".
