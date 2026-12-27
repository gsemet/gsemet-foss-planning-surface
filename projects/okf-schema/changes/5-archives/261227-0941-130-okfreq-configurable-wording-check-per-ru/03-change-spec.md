# okfreq: configurable wording checks, one level per rule

Project: okf-schema. Destination: running batch batch-03. The release is out of scope.
Base: `origin/main` at `5bfe42a` (0.21.0) or later, after two other changes of the batch:

- `guideline-form` (`../requirements-guideline-form-of-a-require/03-change-spec.md`), whose text
  these rules mirror;
- `gardening-audit` (`../okfreq-gardening-skill-audit-checks/03-change-spec.md`), which takes `W006`.

## Goal

The shared guideline says how to write a requirement, but nothing checks it. A large project
(1,336 requirement files) had to write its own script to find statements with several `SHALL`,
statements of 300 words, titles that give orders and code in descriptions.

After this change, `okfreq validate` and `okfreq lint` can check these points. Each project chooses,
rule by rule in `config.yml`, whether a rule is off, a warning or an error. An existing project sees
no difference until it asks for a rule. A new project starts with the rules as warnings.

## Decisions

From `02-answers.md`:

1. **State when delivered** (the user's choice). Off for an existing project. A project newly created
   by `okfreq init` gets the rules as warnings in its `config.yml`.
2. **Rules.** Those of the request, each with its own level (`off`, `warning`, `error`) and its own
   values: word limit, title length, subject names, actors, sections per tier.
3. **Lists.** A rule that needs a project's own list (subject names, actors) stays off until the list
   is given, in new projects too.
4. **`okfreq init --force`** on an existing project does not add the rules.
5. **This repository's bundle** turns on, as warnings, the rules it meets. Its requirements are not
   rewritten here.
6. **Code.** One new warning code for the family, with the rule named in the message. At level
   `error` the message carries no `W` code, as in `gardening-audit`.
7. **`--prose`, `W001` and `W002`** keep working.
8. This change lands after `guideline-form`.
9. The Studio restructure is done: nothing here migrates Studio.

Technical consequences, chosen here:

- The code is `W007`. The settings are under one top-level key, `wording`.
- The request's "title form (length, no imperative)" becomes two rules, so that a project can turn on
  one without the other. The nine points of the request make ten rules.
- Drafts are checked, because that is when a text is easiest to correct. `deprecated` and `superseded`
  requirements are not.
- The rules do not depend on `--prose`: their level is their only switch.
- `guideline-form` defines no scenario kind. The shared guideline gains that definition here. The
  form is the one the HTML report already reads: `### Scenario S1 (nominal): <title>`.
- Where the kind rule is on, `okfreq new` writes the kinds. Otherwise a new project would get a
  warning on the text okfreq itself has just written.

## What changes

### 1. The rules

"Description" is the frontmatter `description`; the copy under `### Normative behavior` is not read.

| Rule in `config.yml` | What it reports | Values, with their defaults |
|---|---|---|
| `one_shall` | A description that does not hold exactly one `SHALL`, in capitals. `SHALL NOT` counts as one. | none |
| `description_length` | A description with more words than the limit. Words are separated by spaces or line breaks. | `max_words: 60` |
| `implementation_detail` | A title or description that holds inline code (a backtick), or a number followed by one of the units. | `units: [px, ms]` |
| `title_length` | A title with more characters than the limit. | `max_characters: 70` |
| `title_imperative` | A title whose first word is in the list of verbs, ignoring case. | `verbs:` the list below |
| `subject` | A description whose subject is not one of the names. | `names: []` |
| `actors` | An StRS whose title names no actor of the list. | `names: []` |
| `sections` | A requirement that lacks a mandatory section of its tier, or has them in another order. | `tiers: {StRS: [Normative behavior, User Need], SwRS: [Normative behavior, Scenario, Verification notes]}` |
| `scenario_kind` | A `### Scenario` heading with no kind in parentheses, or with a kind outside the list. | `kinds: [nominal, boundary, refusal, failure]` |
| `use_case_diagram` | A `### Use case diagram` section in a SwRS. | none |

Details that decide a result:

- **`title_imperative`.** The default verbs are Add, Allow, Change, Create, Delete, Draw, Drop, Embed,
  Ensure, Expand, Export, Generate, Keep, Make, Prevent, Provide, Rebuild, Refuse, Remove, Show, Use,
  Validate, Write. A project's `verbs` replaces the list. The check knows only this list: it misses
  other verbs, and can report a noun such as "Export".
- **`subject`.** The subject is the text just before the first `SHALL`, back to the last comma, to the
  word `then`, or to the start. A leading "the", "a" or "an" and backticks are removed, and case is
  ignored. The result must equal one of the names: "When a reader requests an export, the service
  SHALL …" has the subject "service". With no `SHALL` there is no finding, since `one_shall` covers it.
- **`actors`.** Whole words, ignoring case. "StRS" means a tier with an empty `derives_from`.
- **`sections`.** Headings of level 2 to 4 are compared by their text, ignoring case and level. The
  first heading (the title), fenced code and the generated Links block are ignored. Other sections may
  stand anywhere. `Scenario` stands for the `### Scenario …` headings: at least one is needed, and the
  first one gives the position. Given `tiers` replace the default; a tier that is not listed is not
  checked. "Rationale and constraints" is not mandatory by default, because the text written by
  `okfreq new` says to remove it when there is none.
- **`scenario_kind`.** A requirement without a scenario gives no finding here.
- **`use_case_diagram`.** "SwRS" means a tier whose `derives_from` is not empty. A Mermaid block in
  another section is allowed.

### 2. The finding

There is at most one finding per requirement and per rule. It names everything that breaks the rule:

```text
W007 <file>: SwRS-X breaks wording rule one_shall: the description holds 2 SHALL, expected 1
W007 <file>: SwRS-X breaks wording rule description_length: 72 words, at most 60
W007 <file>: SwRS-X breaks wording rule implementation_detail: the title holds `parse()`; the description holds 20 ms
W007 <file>: SwRS-X breaks wording rule title_length: 84 characters, at most 70
W007 <file>: SwRS-X breaks wording rule title_imperative: the title starts with the verb Export
W007 <file>: SwRS-X breaks wording rule subject: "tool" is not one of: service, reporting capability
W007 <file>: StRS-X breaks wording rule actors: the title names none of: reader, writer
W007 <file>: SwRS-X breaks wording rule sections: missing "Verification notes"; "Scenario" must come after "Normative behavior"
W007 <file>: SwRS-X breaks wording rule scenario_kind: no kind in "### Scenario S2: Empty file"; unknown kind "happy" in "### Scenario S3 (happy): Done"
W007 <file>: SwRS-X breaks wording rule use_case_diagram: a use case diagram belongs in the StRS
```

At level `error` the text is the same without `W007 `, and ends with ` (wording.<rule>.level: error)`.

- A warning never changes the exit code, and is not a failure of `lint --check`. An error gives exit 1
  (2 when a link also leaves `tiers/`, as today), and `okfreq lint` then writes nothing.
- `validate --json` puts them in `warnings` and `errors`, as for the other findings.
- At level `error`, whatever counts errors counts these too: `okfreq status`, and the `errors` of the
  JSON report. No key is added and no `format_version` moves.
- Findings follow the order of `load_requirements`, then the order of the table.

### 3. The settings

```yaml
wording:
  one_shall: {level: warning}
  description_length: {level: warning, max_words: 60}
  implementation_detail: {level: warning}
  title_length: {level: warning, max_characters: 70}
  title_imperative: {level: warning}
  subject: {level: warning, names: []}
  actors: {level: warning, names: []}
  sections:
    level: warning
    tiers:
      StRS: [Normative behavior, User Need]
      SwRS: [Normative behavior, Scenario, Verification notes]
  scenario_kind: {level: warning}
  use_case_diagram: {level: warning}
```

This is the block a new project gets, added to `DEFAULT_CONFIG` in `src/okf_schema/okfreq/core.py`.
`subject` and `actors` do nothing while `names` is empty: filling the list turns them on.

- No `wording` key, or a rule that is not listed: off.
- A wrong setting is refused when the configuration is read, as for `strs_test_coverage_mode`, with
  exit 1 and no traceback:

| Wrong setting | Message |
|---|---|
| a level that does not exist | `unsupported wording.one_shall.level: strict; expected one of: off, warning, error` |
| a rule without a level | `missing wording.one_shall.level; expected one of: off, warning, error` |
| a rule that does not exist | `unknown wording rule: one_shal; expected one of: <the ten names>` |
| a value the rule does not have | `unknown setting: wording.one_shall.max; expected one of: level` |
| a limit that is not a whole number above 0 | `invalid wording.description_length.max_words: expected a whole number above 0` |
| a list that is not a list of texts | `invalid wording.subject.names: expected a list of texts` |
| a tier that `tiers` does not configure | `invalid wording.sections.tiers: unknown tier SyRS` |

- An unquoted `off` is read as the text `off`, and stays so after `okfreq config-merge` rewrites the
  file (checked at `5bfe42a`).
- `load_config` writes no default into the configuration it returns. Otherwise `okfreq config-merge`
  would save rules in a file that never had them.
- `okfreq init --force` never replaces an existing `config.yml`, so decision 4 needs no new code, only
  a test. When the folder has no `config.yml`, init writes a new one, with the rules.

### 4. Code

- A new module, `src/okf_schema/okfreq/wording.py`, holds the reading of the settings and the ten
  checks. `core.py` calls it from `load_config` and `validate_requirements`; the module does not
  import `core.py`.
- `_scenario_headings` in `core.py` accepts the kind in `Scenario S1 (nominal): <title>`, so the
  `title` that okfreq writes in `scenarios:` does not contain it. The pattern of `html_model.py`
  already accepts it. One pattern serves both.
- `ears_body` and `create_requirement`: when `scenario_kind` is not off and its `kinds` include
  `nominal` and `boundary`, the two scenario headings of a new SwRS carry these kinds. In any other
  project, the text that `okfreq new` writes stays the same byte for byte.
- Docstrings and help of `validate_requirements`, `validate`, `lint` and `init`. The help of `--prose`
  says that it does not control the wording rules.

### 5. This repository's bundle

Measured at `5bfe42a` on its 41 requirements, with the default values:

| Rule | Result | `requirements/config.yml` |
|---|---|---|
| `implementation_detail` | met | `warning` |
| `title_length` | met (the longest title has 62 characters) | `warning` |
| `sections` | met | `warning` |
| `use_case_diagram` | met (the only diagram is in an StRS) | `warning` |
| `one_shall` | not met: descriptions with 0 or 2 `SHALL` | not listed |
| `description_length` | not met: `OKFREQ-013` has 72 words, `OKFREQ-018` has 61 | not listed |
| `title_imperative` | not met: most titles are imperative | not listed |
| `scenario_kind` | not met: no scenario has a kind | not listed |
| `subject`, `actors` | no list exists | not listed |

`requirements/guidelines/project.guidelines.md` names the four rules that are on, and says that a
rule is added when the bundle meets it.

### 6. Shipped guideline and skills

- `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`:
  - in "Form of a requirement": okfreq can check these rules, the levels are in `wording` of
    `config.yml`, and a finding is a reason to read the text again, not to reword it blindly. A detail
    that is the requirement itself stays, whatever `implementation_detail` says;
  - in "Tier-specific authoring formats": the heading `### Scenario S<n> (<kind>): <title>` and the
    meaning of the four kinds. The kind is needed only where the project turns the rule on.
  - The installed copies are refreshed by `just refresh-requirements-guideline` and
    `just refresh-okfreq-examples`, never by hand.
- `skills/okfreq/references/operations.md`: the settings, and the repair of `W007` beside that of
  `W003` to `W006`. An agent rewords without changing the meaning. On an `approved` requirement it
  asks the owner first. It never lowers a level to silence a finding.
- `skills/okfreq-gardening/SKILL.md`: read `W007` with the other warnings, and report it by rule. A
  rewording campaign is the project's decision, not part of an audit.
- `skills/okfreq-setup/SKILL.md`: the new project has the rules as warnings. The baseline it writes
  gives no `W007`. It fills `names` only when the project's documents already fix these names.
- `skills/okfreq/SKILL.md`: changed where it says what `validate` checks.

### 7. Documentation, requirements, examples, tests

- **Docs.** `docs/source/reference/okfreq-configuration.md`: a section on `wording` with the rules,
  the block to paste into an existing project and the wrong settings.
  `docs/source/reference/okfreq-cli.md`: the rows of `init`, `validate` and `lint`.
  `docs/source/reference/okfreq-frontmatter.md`: the scenario kind.
  `docs/source/how-to/okfreq-build-requirement-base.md`: how to adopt the rules in a project that has
  requirements: turn on one rule as a warning, correct, then raise it to `error`.
  `docs/source/explanation/project-feature-coverage.md`: one row.
- **What the docs must say.** The checks read the form, not the meaning: a text without a finding can
  still be a bad requirement. The verbs are English, and `SHALL` is the only keyword read.
- **Public specification.** `docs/spec/okf-rec.md`: the key, the finding and the scenario kind. Its
  examples run on a new project (`tests/test_public_specs.py`), so their titles follow the rules and
  each still gives exactly the codes it names. `docs/source/specifications/okf-rec.md` is reviewed,
  and the change summary says why it changed or not.
- **Requirements.** One new SwRS in scope `okfreq`, created with `okfreq new`, derived from
  `StRS-OKFSCHEMA-OKFREQ-001`, in the form of the guideline. Its scenarios: off by default; one level
  per rule; a wrong setting refused; the rules of a new project; a rule waiting for its list; retired
  requirements left out; the kinds written by `okfreq new`. Generated fields, indexes and
  `requirements/tiers/log.md` follow.
- **Example.** The recipe of `examples/okfreq-examples` creates its configuration again with
  `okfreq init`, so the example gets the rules. Its four imperative titles in the `justfile` ("Export
  a report", "Write CSV output", "Format Rust CSV rows", "Write TSV output") become present tense, and
  the generated files, its README and the tests that quote them follow. `guideline-form` had left these
  titles alone because nothing checked them. `showcase.py` gains one outcome, `wording_rules`: `W007`
  on a disposable project, then the error, then the corrected text and a clean check.
- **Tests.** A new `tests/test_okfreq_wording.py`, added to the `test_dirs` of scope `okfreq` in
  `requirements/config.yml`. Existing tests that create a project with `okfreq init` and expect no
  finding get texts that follow the rules, or name `W007`; the checks are not narrowed to suit them.
- `CHANGELOG.md` is not edited by hand.

## Out of scope

- Rewriting requirements: this repository's own, or Studio's. Replacing Studio's script.
- A level per scope or per lifecycle, and a command-line option for the rules.
- An exemption for one requirement (question 3).
- The other rules of the guideline: the final period of a title, the EARS form, the wording of the
  user need, a rationale section in a SwRS.
- Correcting a text automatically.
- Reading the description copied in the body, or checking that it matches the frontmatter.
- Changing `W001`, `W002` or what `--prose` does.
- The release.

## Evidence

The tests carry the marker of the new SwRS. Where no file is named,
`tests/test_okfreq_wording.py`.

- **C1**: default and configured matrix, on one project whose SwRS has two `SHALL`, for `validate`,
  `lint` and `lint --check`:
  - no `wording` key: no finding, exit 0.
  - `one_shall` not listed, another rule listed: no finding from `one_shall`, exit 0.
  - `level: off`: no finding, exit 0.
  - `level: warning`: the `W007` of section 2, exit 0, and in `warnings` of `validate --json`.
  - `level: error`: the text without a code and with its ending, exit 1, in `errors`, and `lint`
    writes nothing.
  - `level: error`, and a link that leaves `tiers/`: exit 2.
- **C2**: for each of the ten rules, a text that respects it gives nothing, a text that breaks it gives
  the exact message at level `warning`, and the message without a code at level `error`.
- **C3**: the limits. 60 words and 70 characters pass, 61 and 71 do not; a project's own limit replaces
  the default. A description folded over several YAML lines is counted the same.
- **C4**: the details of section 1: `SHALL NOT` counts as one; "the service", "Service" and
  `` `service` `` are the same subject; an unknown subject is quoted; "Export the rows" is imperative
  and "The export writes the rows" is not; `20 ms` and `20ms` are found, and "WCAG 2.2" is not; a
  heading in fenced code or in the Links block is not a section; a Mermaid block outside
  `### Use case diagram` is allowed in a SwRS.
- **C5**: `subject` and `actors` at `warning` and at `error` with an empty list give nothing. With a
  list they check.
- **C6**: `draft`, `proposed` and `approved` requirements are checked; `deprecated` and `superseded`
  ones are not.
- **C7**: each wrong setting of section 3 gives its exact message, exit 1 and no traceback. A null
  `wording` is accepted as absent.
- **C8**: `okfreq init` in an empty folder writes the block of section 3, and `okfreq validate` then
  reports `0 errors, 0 warnings`. The StRS and the SwRS then written by `okfreq new`, with the example
  texts of the shipped guideline, give no `W007`, in the default mode and in mode
  `linked-swrs-and-acceptance-paths`.
- **C9**: an existing project does not change. On a project created with 0.21.0 whose texts break every
  rule, `okfreq init --force` leaves `config.yml` byte for byte, `validate` gives the same output as
  `5bfe42a`, and `okfreq new` writes the same text, the UUID apart. The project has its markers, so
  that `W006` does not appear.
- **C10**: `okfreq config-merge` of a file without `wording` does not add it. Merging a file with a rule
  adds it to a configuration that lacks it, and reports a conflict on a different level. An unquoted
  `off` is still read as `off` after the merge.
- **C11**: with the kind rule on, `okfreq new swrs` writes `(nominal)` and `(boundary)`, the titles in
  `scenarios:` do not contain the kind, and the HTML report shows the kinds.
- **C12**: `--prose`, `W001` and `W002` give the same results with and without the rules, and `W007` is
  printed without `--prose`.
- **C13**: at the head under test, `requirements/config.yml` turns on exactly the four rules of section
  5, and `okfreq validate requirements` gives no error and no warning
  (`tests/test_project_contract.py` checks the setting). In a throwaway copy, a title of one SwRS
  lengthened past 70 characters gives `W007`.
- **C14**: the diff under `requirements/tiers/` holds only the new SwRS, `log.md` and generated content.
- **C15**: the shipped guideline at the head names `wording` and the four kinds, and holds nothing of
  Studio. The skills installed by `okfreq install-skills` explain `W007` and its repair, with no link
  to `docs/` or `src/` (`tests/test_skill_resources.py`).
- **C16**: `just refresh-okfreq-examples` runs with the outcome `wording_rules`, a second run leaves no
  diff, and the example's bundle gives no `W007`.
- **C17**: the documentation and the public specification name the key, the ten rules and `W007`; the
  block to paste, taken from the documentation page itself, is accepted by `okfreq validate`; the
  marked examples of the specification give exactly the codes they name (`tests/test_public_specs.py`).
- **C18**: on a project with `W007` warnings and no error, the JSON report has the same keys and the
  same numbers as with the rules off, the date apart.
- **C19**: `okfreq update-coverage requirements --check` and `okfreq lint requirements --check` pass
  with the scenarios of the new SwRS linked to their tests. `just preflight` is green, and any step
  that cannot run on the machine is named with its reason.

## Questions for the Chief of Staff

The specification is written with the recommended answer to each one.

1. **Limits of a new project.** `02-answers.md` gives no number. Recommended: 60 words and 70
   characters, the limits Studio uses today. Is that right for every new project?
2. **Where the actor is read.** The request asks for a closed actor list, but not where the actor must
   appear. Recommended: in the title of the StRS, because `guideline-form` says that this title tells
   what someone obtains ("A reader exports the selected rows"). The alternative is the user need.
3. **Exemption for one requirement.** A detail can be the requirement itself, such as a public command
   name, and an approved text may have to stay as it is. Studio's script has a list of exceptions with
   reasons for two of its rules. Recommended: none here. The project keeps such a rule as a warning,
   and an exemption is a later change if someone needs it.
