# okfreq: the standard a scope follows, and its known deviations

Project: okf-schema. Destination: running batch batch-03. The release is out of scope.
Base: `origin/main` at `5bfe42a` (0.21.0) or later. This change lands after two others:

- CR-126 (`guideline-form`), whose guideline section "Standards the product relies on" it completes;
- CR-124 (`vs-spec`), which corrects the page that lists the differences of okf-schema from OKF 0.3.
  Section 6 copies from that page.

## Goal

Part of a product often relies on a published standard: a Markdown scope follows GFM 0.29, an export
follows RFC 4180. The project knows where it deviates, but a reader of the requirements report cannot
see it. The project that asked for this works around it with its own script.

After this change, a project can name the standard a scope follows in `config.yml`, and write a known
deviation in the requirement that describes the behaviour. The reports then gather the deviations of
the scope under the name of the standard:

```text
Follows GFM 0.29: 1 known deviation
  SwRS-MD-014  Nested lists   A list item indented by one space stays in the parent paragraph.
```

A project that uses neither field sees no change. okf-schema itself uses both: its published report shows
that its scope `core` follows OKF 0.3, and where it differs on purpose.

## Decisions

From `02-answers.md`:

1. **Where a deviation is written** (the user's choice). In the requirement that describes the
   behaviour. `config.yml` names the standard of the scope, `follows: {name, version}`, and the report
   gathers the deviations of the scope under the standard's name, one line per requirement.
2. `follows` is optional and also takes a `url`. Both fields, `follows` and the deviation, are
   optional: without them, no output changes.
3. Shown in the HTML site, the chunks and the Markdown summary, and present in the JSON report as an
   addition. The one-page report follows if it already shows scopes. It does (`html_single.py`: the
   table "By area" and the area headings of "Every active requirement"), so it is included.
4. A deviation on a requirement whose scope follows no standard is a warning. A requirement no longer
   in force is not listed.
5. On an approved requirement, adding the field alone is allowed, as `scenarios:` is.
6. The report's own words stay in English.
7. Lands after CR-126. Its section on standards then names these fields, and the standard moves from the
   scope's `description` to `follows`.
8. The Studio restructure is done: nothing here migrates Studio.
9. **The field is `known_deviation`**, one text per requirement. The number of deviations is then the
   number of lines, as in the user's mockup. Two deviations of one behaviour share the text.
10. **`version` is optional** in `follows`: some standards, such as an RFC, have no version number.
11. **okf-schema uses the feature on its own requirements** in this change: its scope `core` follows
    OKF 0.3. This change therefore lands after CR-124.

Technical consequences, chosen here and accepted, except the last one, which decision 11 adds:

- **The warning is `W008`.** `W006` belongs to CR-127 (`gardening-audit`) and `W007` to
  `wording-checks`. The code stays `W008` whatever the order in which they land.
- **No longer in force** is what the HTML reports already call retired: `deprecated`, `superseded`,
  `archived` (`RETIRED_LIFECYCLES`, `html_model.py`). A draft is listed, as it is in these reports. The
  set moves to `core.py`, so that every output uses the same one.
- `follows` does not make a scope "described": it changes neither the order of the scopes, nor the
  columns of the Markdown table, nor `W005`.
- **The deviations of `core` are the differences named in the section "Differences kept on purpose with
  OKF 0.3"** of `docs/source/reference/okf-schema-vs-spec.md`. This includes the two that CR-124 moves to
  "Rules stricter than OKF 0.3" and still names there: the duplicate `sources` id and the link that
  leaves the bundle. The other stricter rules stay on the page only.

## What changes

### 1. The two fields

In `config.yml`:

```yaml
scopes:
  markdown:
    title: Markdown
    follows:
      name: GFM
      version: '0.29'
      url: https://github.github.com/gfm/
```

In the frontmatter of the requirement, StRS, SwRS or any other tier:

```yaml
known_deviation: 'Example 312: a list item indented by one space stays in the parent paragraph.'
```

| Key | Value | When absent or `null` |
|---|---|---|
| `follows` | A mapping. | The scope follows no standard. |
| `follows.name` | A non-empty plain text. Required in `follows`. | Error. |
| `follows.version` | A non-empty plain text, between quotes when it looks like a number or a date. | The name is shown alone. |
| `follows.url` | An `http://` or `https://` address. | The name is not a link. |
| `known_deviation` | A non-empty text in inline Markdown, one or two sentences: the section or example concerned, and what the product does instead. A line break counts as a space. | `null` is an error; without the key, no deviation. |

- Scope names are compared exactly, letter case included, as for the descriptions of scopes.
- The base schema that `okfreq init` writes (`schema_text` in `src/okf_schema/okfreq/core.py`) declares
  `known_deviation` with its description. Existing projects keep their schema, whose base profile
  accepts unknown fields (`additionalProperties: true`): the field works there without a migration. The
  schemas of this repository and of the example get the declaration.
- `okfreq new` does not write the field, and no command changes it.
- `okfreq scope` prints `follows` with the rest of the scope, and `okfreq config-merge` merges it as it
  does any other mapping. Both already do so without new code.

### 2. The checks, in `validate_requirements`

`okfreq validate` and `okfreq lint` report, in the same words:

| Case | Finding | Exit code |
|---|---|---|
| `follows` is not a mapping | `config.yml: scopes.NAME.follows must be a mapping with a name, and optionally a version and a url` | 1 |
| `name` is missing, empty or not a text | `config.yml: scopes.NAME.follows.name must be a non-empty text` | 1 |
| `version` is empty or not a text | `config.yml: scopes.NAME.follows.version must be a non-empty text; put it between quotes, as in '0.29'` | 1 |
| `url` is not an `http(s)` address | `config.yml: scopes.NAME.follows.url must be an http:// or https:// address` | 1 |
| `known_deviation` is empty, `null` or not a text | `<file>: known_deviation must be a non-empty text` | 1 |
| `known_deviation` in a scope that follows no standard | `W008 <file>: SwRS-X has a known_deviation, but its scope NAME follows no standard. Name the standard in scopes.NAME.follows of config.yml, or remove the field.` | not changed by it |

- The errors in `config.yml` are reported with or without requirements. They go beside the checks of
  `title`, `description` and `apart` (`_scope_description_findings`).
- An unquoted version is refused because YAML changes it: `1.10` is read as `1.1`, and
  `2005-10-01` as a date, which JSON cannot hold. Such a date must not give a traceback in
  `okfreq scope` or in any report.
- `W008` is not reported for a retired requirement, nor when the scope has a `follows` with an error:
  the error is enough. It is not a failure of `lint --check`. When `config.yml` gives `follows` to the
  same name in another letter case, the message adds it, as `W005` does.
- A report written from a bundle with a wrong value treats that value as absent: a wrong `version` or
  `url` is left out, and a wrong `name` or a `follows` that is not a mapping means no standard.
- In a project whose schema declares the field, a wrong `known_deviation` may also give the schema's own
  error, as `scenarios:` does.

### 3. The reports

A scope is shown as following a standard when `follows` is valid and at least one requirement has this
scope, retired ones included: these are the scopes that already have an area page. The scopes come in the
order of `scope_order`, and the requirements in the natural order of their IDs. The common sentence is
`Follows NAME VERSION: N known deviations`, with `1 known deviation` and `no known deviation`. The name
links to `url` when there is one.

- **HTML site and chunks** (`area_page` in `html_pages.py`). A section between the facts of the area and
  "Use cases" has the sentence as its heading. Under it, one line per requirement: its ID as a link to
  its page, its title and its deviation. A hint says: "Deviations written by the project; okfreq does
  not check conformance." With no deviation, the heading and the hint stay.
- **The page of a requirement**, use case, behaviour or other tier, shows
  `Known deviation from NAME VERSION` and the text, when its scope follows a standard.
- **One-page report** (`html_single.py`). A section "Standards followed" after the table "Every active
  requirement": for each scope, its title, the sentence, the lines and the hint. The page stays
  self-contained: the address of the standard is a plain link, and nothing is loaded.
- **Markdown summary** (`write_markdown_report`). A section `## Standards followed` after the "By scope"
  table, with one `###` heading per scope (its title, then the sentence) and one bullet per requirement
  (ID, title, deviation). The deviation keeps its Markdown, on one line. The table does not change.
- **JSON report** (`report`, `report_schema`). A new top-level key, `conformance`, holds a list with one
  entry per scope that follows a standard:

  ```json
  {"scope": "markdown", "name": "GFM", "version": "0.29", "url": "https://github.github.com/gfm/",
   "known_deviations": [{"id": "SwRS-MD-014", "title": "Nested lists", "text": "Example 312: ..."}]}
  ```

  It is a top-level key because `scopes` only holds the scopes that have a coverage target. The key is
  left out when no scope follows a standard, and `version` and `url` when they are absent.
  `format_version` stays 3.
- **Manifest of the chunks** (`html_manifest.py`). The entry of a scope that follows a standard gains
  `follows` (`name`, and `version` and `url` when present) and `known_deviations` (`id`, `title`,
  `text`, and `text_html`, safe HTML like `description_html`). Other scopes gain no key.
  `format_version` stays 1.
- **Safety.** The deviation is converted by `description_html`, like the description of a scope: raw HTML
  is shown as text and only `http(s)` links are kept. Name, version and title are always plain text,
  escaped in HTML and in Markdown.
- **Not changed:** the home page, the search data, every count and percentage, `okfreq status`, `trace`
  and `graph`. A deviation is not a "known limit" (`Known issue:`), and the two are not merged.
- The existing classes of the pages are enough for these lines. If a class is added all the same, it goes
  into the names list and both documents of section 5.

### 4. The shared guideline

In `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`, the only edited copy:

- **"Standards the product relies on"**, as CR-126 leaves it. The standard and its version are
  named in `follows` of the scope, no longer in its `description`. A known deviation is written in
  `known_deviation` of the requirement that describes the behaviour. The field names the section or
  example and what the product does instead; it need not repeat the standard and its version. The body
  states the actual behaviour. The other rules of the section stay, and the text stays generic.
- **"Lifecycle and approval"**: an edit of an `approved` requirement that only adds `known_deviation` and
  leaves the body intact is allowed like one that only adds `scenarios:`. `approved_by` and
  `approved_at` stay, and `tiers/log.md` records it with the owner's agreement. Changing or removing an
  existing deviation is not covered.

The same sentence changes in `LIFECYCLE_DESCRIPTION` (`core.py`, written into the schema of a new
project), in the base schemas of this repository and of the example, and in rule 3 of the approval rules
of `docs/spec/okf-rec.md`. The installed copies of the guideline come from
`just refresh-requirements-guideline` and `just refresh-okfreq-examples`. The test that CR-126 adds to
`tests/test_skill_resources.py`, which quotes the rule on `description`, follows the new text.

### 5. Documentation, skills, requirements, example

- **Docs.** `docs/source/reference/okfreq-configuration.md`: a section on `follows` and its findings,
  beside "Describe the scopes". `okfreq-frontmatter.md`: the field, and the rule for approved
  requirements. `okfreq-cli.md`: `validate`, `lint`, `scope` and `generate-report`.
  `okfreq-report-formats.md`: the new keys of both contracts.
  `docs/source/how-to/okfreq-build-requirement-base.md`: when to name a standard.
  `docs/source/how-to/okfreq-embed-report.md`: `text_html` is safe HTML.
  `docs/source/explanation/project-feature-coverage.md`: one row, which names the use on `core`.
- **What the docs must say.** okfreq reports what the project wrote. "No known deviation" is not a proof
  of conformance.
- **Public specification.** `docs/spec/okf-rec.md`: the field in its table (a test requires every field
  of the schemas there), `follows`, `W008` and the new keys. `docs/source/specifications/okf-rec.md` is
  reviewed, and the change summary says why it changed or not.
- **Skills.** `skills/okfreq/references/operations.md`: both fields, the findings and their repair.
  `skills/okfreq/references/embedding.md`: the manifest keys. `skills/okfreq-setup/SKILL.md`: ask which
  standard a scope follows, and never guess a deviation. `skills/okfreq-gardening/SKILL.md`: read
  `W008`, and propose moving a standard or a deviation written as plain text into the fields.
- **Names contract.** The new keys go into `tests/fixtures/okfreq_format_names.json`. As they are
  optional, the test that requires every listed key in each scope treats them as it does the optional
  `diagram` of a page.
- **Docstrings and help.** `validate_requirements`, `report`, `report_schema`, `write_markdown_report`,
  `manifest_schema`, and the commands `validate`, `lint`, `scope` and `generate-report`.
- **Requirements.** One new SwRS in scope `okfreq`, created by `okfreq new` with
  `--lifecycle proposed`, derived from `StRS-OKFSCHEMA-OKFREQ-001`. Its scenarios are: the standard and
  its deviations in the reports; no change without the fields; `W008`; the wrong values; a retired
  requirement left out; the text converted safely. It has its implementation and test markers in this
  change, which `missing_markers: error` of CR-127 requires once that CR has landed. Generated fields,
  indexes and `requirements/tiers/log.md` follow. No existing requirement changes meaning.
- **Example.** In `examples/okfreq-examples`, the scope `Core` follows RFC 4180 (version
  `October 2005`, `https://www.rfc-editor.org/rfc/rfc4180`), and `SwRS-CORE-001` carries a real
  deviation: its records end with LF, while section 2 of the RFC asks for CRLF
  (`src/export.py`, `lineterminator="\n"`). `dist/` is regenerated; outside Linux, do not commit the
  `requirements-use-case-diagram.svg` the recipe rewrites. `showcase.py` gains one outcome,
  `known_deviations`: `W008` in a disposable project, then the standard named and the deviation in the
  report. The count in `tests/test_examples.py` and the example's `README.md` follow.
- `CHANGELOG.md` is not edited by hand.

### 6. okf-schema's own requirements

In `requirements/config.yml`, the scope `core` gains:

```yaml
    follows:
      name: OKF
      version: '0.3'
      url: https://github.com/open-knowledge-format/open-knowledge-format/blob/527e81aff55992be21507e97004286789126f88c/SPEC.md
```

The address is the fixed commit that CR-124 uses on the page. The title and the `description` of the
scope do not change, and `okfkb` and `okfreq` get no `follows`.

Five requirements gain a `known_deviation`. The wording may be improved; the difference and the section
number may not change, unless the page says otherwise once CR-124 has landed:

| Requirement | `known_deviation` | Where the requirement describes it |
|---|---|---|
| `SwRS-OKFSCHEMA-CORE-001` | §5.1: two `sources` entries with the same `id` are an error (E8). OKF does not state this rule. | S8 |
| `SwRS-OKFSCHEMA-CORE-004` | §5.4: `superseded_by` holds one path. The other replacements go in `replaced_by`, a list that is our extension, and no link is rewritten to them. | Normative behavior, S4 |
| `SwRS-OKFSCHEMA-CORE-005` | §6.4: a path field that resolves to a concept is not an edge of the graph. `graph` and `backlinks` follow the Markdown links of the body only. | S1 |
| `SwRS-OKFSCHEMA-CORE-006` | §10: of the rules on attested computations, only the paths of `computation`, `executor` and `attester` are checked. | S11 |
| `SwRS-OKFSCHEMA-CORE-010` | §3.2: a link that leaves the bundle stops the commands that walk the bundle, with exit code 2. OKF only says not to follow it. | S4 |

- The five are `proposed`. Only the field is added: no body, scenario, lifecycle or UUID changes.
- One difference of the page is not written: how `okfkb` and `okfreq` treat a file that is not a concept.
  It belongs to these two tools, whose scopes follow no standard, and would give `W008`. For
  `okf-schema`, the warning W19 is what OKF §3.2 asks of a validator.
- `docs/source/reference/okf-schema-vs-spec.md`: the section "Differences kept on purpose with OKF 0.3"
  gains one sentence. It says that the requirements report shows the differences of `okf-schema` under
  the scope `core`, and links to `requirements-report.md`. The rest of the page does not change.
- `requirements/guidelines/project.guidelines.md` says that `core` follows OKF, and that a change of the
  OKF version or of a difference kept on purpose updates the page, `follows` and the `known_deviation`
  together.
- `tests/test_project_contract.py` gains a test on the live bundle: the standard, its version and the five
  IDs. `requirements/tiers/log.md` records the addition.

## Out of scope

- Checking that the product conforms to a standard, running its examples, or a percentage of conformance.
- More than one standard per scope.
- A standard named on a single requirement instead of its scope.
- A finding for a scope that follows a standard and has no deviation, or no requirement.
- Reading deviations from the body of a requirement, or moving existing text automatically.
- An option of `okfreq new` for the field.
- A `follows` on the scopes `okfkb` and `okfreq` of this repository, and any change of how okf-schema
  behaves towards OKF 0.3.
- Anything in Studio's repository, and the release.

## Evidence

The tests carry the markers of the new SwRS. "Reports" means the site, the chunks and their manifest,
the one-page report, the Markdown summary and the JSON report.

- **C1**: a scope `markdown` with `follows: {name: GFM, version: '0.29', url: ...}` and one SwRS in force
  with a deviation. Every report shows `Follows GFM 0.29: 1 known deviation`, or its data in the JSON
  report and the manifest, with the ID, the title and the text. In the site and the chunks, the ID links
  to the page of the requirement, and that page shows the deviation.
- **C2**: two scopes that follow different standards each show their own deviations only. A scope whose
  only deviation is on an StRS, with no coverage target, is in every report. A scope that follows a
  standard and has no deviation shows `no known deviation`; two deviations show
  `2 known deviations`, in natural ID order.
- **C3**: optional parts, one line per case:
  - `name` only: the name alone, no link, and no `version` or `url` key in the JSON report and manifest.
  - `name` and `version`: no link.
  - `name`, `version` and `url`: the name is a link in HTML and in Markdown.
- **C4**: on a project with neither field, every report, `okfreq validate` and `okfreq scope` give the
  same output as `5bfe42a`, apart from the date, the version and the published JSON Schema. If the
  stylesheet had to change, the pages are still the same.
- **C5**: `known_deviation` in a scope without `follows` gives the exact `W008` in `validate`, in
  `validate --json` under `warnings`, and in `lint`, with exit 0; `lint --check` exits 0. The deviation
  is in no section of the reports. With `follows` on the same name in another letter case, the message
  names it.
- **C6**: a `deprecated`, a `superseded` and an `archived` requirement with a deviation are in no report
  section and give no `W008`. A draft and an approved one are listed.
- **C7**: each wrong value of the table of section 2 gives its exact message and exit 1, with and without
  requirements for those of `config.yml`. The unquoted versions `0.29` and `2005-10-01` are among them.
  With each of these values, `okfreq scope` and every report still run without a traceback, and treat the
  value as absent.
- **C8**: a deviation with `<script>`, a `javascript:` link, `` `code` ``, `*emphasis*`, a `|` and a line
  break, and a name with `<b>` and `*`: no markup passes through in HTML, code and emphasis are
  converted, and the Markdown summary keeps one bullet per requirement.
- **C9**: the JSON report validates against its schema with `format_version` 3, and the manifest against
  `manifest_schema()` with `format_version` 1, both with and without the fields. The names tests
  (`tests/test_okfreq_format_names.py`, `tests/test_okfreq_html_stylesheet.py`) pass, and no name was
  removed from the list.
- **C10**: a project created with 0.21.0, whose schema does not know the field, accepts it and shows the
  deviation. A project created at the head has the field in its `base.schema.yaml`.
- **C11**: adding only `known_deviation` to an `approved` requirement, with `approved_by` and
  `approved_at` unchanged, gives no finding once `okfreq update-coverage` has run, and leaves the
  approval and the generated `verified` as they were.
- **C12**: the shipped guideline at the head names `follows` and `known_deviation` in "Standards the
  product relies on", no longer sends the author to the scope's `description` for the standard, and
  gives the rule for approved requirements. It names nothing of Studio. The repository's copy and the
  example's are the output of their recipes.
- **C13**: the checked-in example shows `Follows RFC 4180 October 2005: 1 known deviation` in
  `dist/requirements-report.md`, and the same data in `dist/requirements-report.json` and
  `dist/requirements-manifest.json`. A test of the example shows that the export ends its records with
  LF. `just refresh-okfreq-examples` runs, and a second run leaves no diff.
- **C14**: the Verifier opens the area page, a requirement page and the one-page report in a browser,
  with one deviation and with none, in a wide and a narrow window: the section reads as in "Goal", no
  text overlaps, and the links work. There is no mock file to compare with; the mockup is the one
  described in decision 1.
- **C15**: the installed skills name both fields and `W008`, with no link to `docs/` or `src/`
  (`tests/test_skill_resources.py`), and `tests/test_public_specs.py` passes with the new field and code.
- **C16**: `okfreq update-coverage requirements --check` and `okfreq lint requirements --check` pass with
  the scenarios of the new SwRS linked to their tests. `just preflight` is green, and the diffs it
  generates are reviewed. Any step that cannot run on the machine is named with its reason.
- **C17**: the reports generated from `requirements/` at the head show
  `Follows OKF 0.3: 5 known deviations` for `core`, with the five requirements of section 6, and no
  section for `okfkb` or `okfreq`. `okfreq validate requirements` gives no error and no warning.
- **C18**: a reader compares the five texts, one by one, with the page `okf-schema-vs-spec.md` and with
  `skills/okf-schema/references/okf-v0.3.md` at the head: each difference is named on the page, with the
  same meaning, and the section cited says what the text attributes to it. Each difference named in
  "Differences kept on purpose with OKF 0.3" is among the five, or is the one that section 6 leaves out
  with its reason. The report gives the list.
- **C19**: the diff of the five requirements against the base shows the added field and generated content
  only. The new test of `tests/test_project_contract.py` passes on the live bundle, and fails on a
  scratch copy with one `known_deviation` removed.

## Questions for the Chief of Staff

None. The three questions of the first version are settled in `02-answers.md` and carried as decisions 9
to 11.
