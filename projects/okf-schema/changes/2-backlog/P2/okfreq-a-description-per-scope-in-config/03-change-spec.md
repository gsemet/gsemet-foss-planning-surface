# okfreq: title, description and order per scope in config.yml

Project: okf-schema. Destination: running batch batch-02. Release: 0.20.0.
Base: `origin/main` at `f9d4df9` or later (the HTML reports must be there).

Text marked **(proposed, Qn)** is not decided: it is the recommended answer to question n at the
end, written out so the work can start as soon as the question is answered.

## Goal

Readers and agents know what each scope of a requirements bundle holds. The project says it once,
in the bundle's `config.yml`, and the reports and the site show it. Today a scope is a bare
identifier: a reader of the site sees `gfm` or `trust`, and an agent that must place a new
requirement has to guess from existing ones. Markdown OKF Studio works around this with its own
list of 13 scopes (title, sentence, order, and `delivery` shown apart); with this change it can
drop that list.

A project that describes no scope sees no difference.

## Decisions

From `02-answers.md`:

1. **Where (studio-share-Q2, A).** In the bundle's `config.yml`: title, description, order and
   "apart" (a scope shown apart from the others, such as Studio's `delivery`). Every project gets
   it, and Studio drops its own list.
2. **Split (studio-share-Q7, A).** This is the first of the three changes of the sharing strategy.
   It was widened in place: title, order and "apart" join the description.
3. **Version (studio-share-Q8).** 0.20.0 is held to include this work.
4. **Scope not described (studio-share-Q10, A).** No error and no warning. It shows its
   identifier, after the described scopes. Describing a scope that does not exist is reported by
   `okfreq lint`.
5. **Ready (studio-share-Q11, B).** Grilled enough; specified for the running batch.

## What changes

### 1. `config.yml`

The description of a scope sits in its existing entry under `scopes` **(proposed, Q1)**:

```yaml
scopes:
  payments:
    title: Payments
    description: Taking a payment and refunding it; invoices are in `billing`.
    id_token: PAY
    source_dirs: [src/payments]
    test_dirs: [tests/payments]
  release:
    title: Release
    description: The project itself, its release and its site.
    apart: true
    source_dirs: [scripts]
    test_dirs: [tests/release]
```

| Key | Value | When absent |
|---|---|---|
| `title` | non-empty text | the identifier is shown |
| `description` | non-empty text, one sentence: what the scope holds and, when useful, what it does not | nothing is shown in its place |
| `apart` | `true` or `false` | `false` |

- All keys are optional. A key set to `null` counts as absent.
- **Order** is the order of the entries in `scopes` **(proposed, Q2)**; there is no `order` key.
- A scope is **described** when it has a `title`, a `description` or `apart: true`.
- The identifier stays the identity of the scope: the `scope` field of a requirement, ID tokens,
  folders, page addresses and report keys do not change.
- `config.yml` keeps `version: 1`. Text is shown as plain text, never as Markdown or HTML.

### 2. Order of scopes

One function gives the order, and both HTML reports use it: the described scopes in their order,
then the scopes that are not described, in the order they have today (configured ones in file
order, then the others by natural sort). It replaces `_scope_order` in
`src/okf_schema/okfreq/html_model.py`. With no scope described, the result is today's.

### 3. Findings: `okfreq lint` and `okfreq validate`

Both commands run `validate_requirements` in `src/okf_schema/okfreq/core.py`, so both report:

- **Described scope that does not exist** **(proposed, Q1 and Q3)**: a described entry of `scopes`
  that no requirement uses, whatever the requirement's lifecycle. The comparison is exact, as in
  the reports. It is a warning; the exit code does not change, and `lint --check` does not fail
  on it:
  `W005 config.yml: scopes.<name> is described but no requirement has this scope`
- **Wrong value** **(proposed, Q3)**: an error, like a wrong `owner_email` (exit 1):
  - `config.yml: scopes.<name>.title must be a non-empty text`
  - `config.yml: scopes.<name>.description must be a non-empty text`
  - `config.yml: scopes.<name>.apart must be true or false`

A scope that is not described gives nothing. A configured, undescribed scope with no requirement
also gives nothing, as today. The new checks sit beside `_ownership_config_findings`. A report
written from a bundle with a wrong value treats that value as absent and does not crash.

### 4. HTML site (`generate-report --html-site`)

In `html_model.py`, `Area` gains `title` (the identifier when absent), `description` and `apart`;
`html_pages.py` shows them:

- **Home, "Areas"**: each row shows the title, and the description in the `desc` cell, which
  exists today and is empty.
- **Home, scopes shown apart** **(proposed, Q4)**: they leave the "Areas" list for a second list
  below it, headed "Apart from the product areas", with the same columns. The heading is absent when
  no scope is apart.
- **Home, "Per area" figures**: the title, in the order of section 2; every scope stays in this
  one table so that the total is right.
- **Area page**: the title is the heading and the page title; the description is a sentence under
  the heading; the identifier is shown in `<code>` beside "Area" when it differs from the title,
  because authors need it to write `scope:`.
- **Breadcrumbs** of area, use case and behaviour pages: the title.
- **Search**: an area is found by its title, its identifier and its description. A requirement is
  found by the title of its scope as well as by the identifier.
- **Colours** **(proposed, Q4)**: a scope shown apart takes one neutral colour (`#475569`, the one
  Studio uses) and does not use up a colour of `AREA_COLOURS`. The others take theirs by position, as today.

`area_dir` is unchanged: addresses stay `<identifier>/index.html`. All text goes through `esc`.

### 5. One-page HTML (`generate-report --html-single`)

In `html_single.py`, the "By area" table and the group headings of "Every active requirement" show
the title, in the order of section 2. The description follows the title in the group heading. A
scope shown apart stays in these tables, in its order. The page still has no script and loads
nothing.

### 6. Markdown report

In `write_markdown_report` of `core.py`, the `Scope` cells of "By scope", "By stakeholder
requirement" and "By software requirement" keep the identifier, which is what a requirement
carries. When at least one scope listed under "By scope" is described **(proposed, Q5)**:

- "By scope" gains two columns after `Scope`: `Title` and `Holds` (the description);
- its rows follow the order of section 2 instead of the alphabetical order.

`|` and line breaks in a title or description are escaped so the table holds. With no scope
described, the report is the same as today, rows in alphabetical order included.

### 7. JSON report and its schema

- Each entry of `scopes` that is described gains the keys it has: `title`, `description`, `apart`.
  An undescribed entry is as today.
- Which scopes are listed, and their keys, do not change: `scopes` still lists only those with a
  coverage target.
- The full configuration, in file order, is already copied to `scan.source_and_test_directories`,
  so the new keys of every configured scope appear there without a code change.
- `format_version` stays 3 **(proposed, Q5)**: keys are added, none removed or renamed.
- `report_schema()` lists the three keys as optional properties of `$defs.scope`. A report made
  before this change stays valid.

### 8. Other commands

`okfreq scope` prints the new keys and `okfreq config-merge` merges them with no code change; a
test fixes each. An agent that asks where a requirement belongs reads `okfreq scope`.

### 9. Documentation, skills, scaffold, requirements, examples

- **Docs**: `docs/source/reference/okfreq-configuration.md` (keys, order, meaning of "described",
  example), `docs/source/reference/okfreq-cli.md` (`lint`, `validate`, `scope`, `generate-report`,
  the HTML section), `docs/source/how-to/okfreq-build-requirement-base.md` (describe the scopes
  when choosing them), `docs/source/explanation/project-feature-coverage.md`.
- **Skills**: `skills/okfreq/SKILL.md` (read `okfreq scope` to place a requirement),
  `skills/okfreq/references/operations.md` (configuration example, findings, reports),
  `skills/okfreq-setup/SKILL.md` (step 4 writes the title and description of each scope in
  `config.yml`; step 3 no longer asks for that list in the project guideline),
  `skills/okfreq-gardening/SKILL.md` (what to do with `W005`).
- **Scaffold**: the shipped guideline
  `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md` says to choose a scope
  from its description; its installed copies are refreshed with `just refresh-requirements-guideline`,
  never edited. `DEFAULT_CONFIG` in `core.py` does not change: its `default` scope stays undescribed,
  so a new, empty bundle has no finding.
- **This repository**: `requirements/config.yml` describes `core`, `okfkb` and `okfreq`. One new
  SwRS in scope `okfreq`, made with `okfreq new` and `proposed`, states the contract of this change;
  SwRS-OKFSCHEMA-OKFREQ-004 (reports), -005 (validation) and -016 (HTML) are amended where their
  text changes. Markers, generated fields, indexes and `requirements/tiers/log.md` follow.
- **Examples**: `examples/okfreq-examples/requirements/config.yml` describes its `Core` scope and
  the checked-in `dist/requirements-report.{json,md,schema.json}` are regenerated;
  `examples/okfreq-examples/showcase.py` adds a described scope, one shown apart and one undescribed,
  and checks the outputs.
- `README.md` and the public specification `docs/spec/okf-rec.md` are reviewed; the change summary
  says why each changed or not. `CHANGELOG.md` is generated at release and is not edited here.

## Out of scope

- Studio's code and its `config.yml`. Dropping its list is Studio's own change, after 0.20.0.
- The second change of the strategy, `okfreq-embeddable-report`: page bodies, the JSON manifest,
  replaceable colours, the rule on format numbers.
- The third, `okfreq-white-theme-publish-report`: the white theme, Read the Docs, GitHub Pages.
- Titles or descriptions for tiers; translations; renaming a scope.
- The generated `index.md` navigation and `okfreq index`, which keep folder names and identifiers.
- Releasing 0.20.0.

## Evidence

Configured value against shipped default, one line per case:

| Case | Expected |
|---|---|
| Shipped default: fresh `okfreq init`, scope `default` undescribed | `lint` exits 0 with no new finding; the config text is unchanged |
| Configured, no scope described | JSON (dates aside), Markdown and both HTML reports have the content, order and colours they had before the change |
| Some scopes described | described first, in their order, with their titles; then the others by identifier; no finding for the others |
| All described, one `apart: true` | titles and descriptions everywhere named above; the apart one in its own list on the home page |
| Only `description` given | the identifier stands for the title, and the description is shown |

Tests, each carrying its requirement marker:

1. `tests/test_okfreq.py`: the JSON keys, the report validated against `report_schema()`, the
   Markdown columns, order and escaping, and the unchanged Markdown with nothing described.
2. `tests/test_okfreq_html_report.py`: every place of sections 4 and 5; addresses still made of
   identifiers; a title holding `<b>` and quotes shown as text in the pages and the search data;
   colours with and without a scope apart.
3. `tests/test_okfreq_cli.py`: `lint` and `validate` give `W005` with its exact text and exit 0 for
   a described scope no requirement uses; `lint --check` stays 0 on an otherwise clean bundle; each
   wrong value gives its exact message and exit 1; an undescribed scope gives nothing; `scope` and
   `config-merge` keep the new keys.
4. `tests/test_acceptance_okfreq.py`: from `config.yml` to the two HTML reports, through the command.
5. A check on the shipped files at the head under test: this repository's `requirements/config.yml`
   describes its three scopes, `okfreq lint requirements --check` passes with no `W005`, and the site
   built from it shows their titles. Prepared bundles serve only the cases this file cannot hold (an
   undescribed scope, a scope apart, a scope that does not exist, wrong values).
6. `examples/okfreq-examples/showcase.py` runs, and the checked-in example reports match what the
   command writes, apart from generated dates and versions.
7. The long gate `just preflight` is green, and the diffs it generates are reviewed.

## Questions for the Chief of Staff

- **Q1. Where do the keys go, and when does a described scope "not exist"?**
  A (recommended): in the scope's entry under `scopes`; it does not exist when no requirement uses
  it. A typing error is caught and nothing is said twice, but a scope described before its first
  requirement is reported until that requirement is written.
  B: in a separate block of `config.yml`; a scope does not exist when it is missing from `scopes`.
  No early report, but every identifier is written twice.
- **Q2. How is the order given?**
  A (recommended): the order of the entries in the file, which the HTML reports already follow;
  nothing to renumber. B: an `order` number on each scope.
- **Q3. How strong is the report?**
  A (recommended): a warning (exit 0) for a scope that does not exist, an error (exit 1) for a wrong
  value, both from `okfreq lint` and `okfreq validate`. B: an error for both. With Q1 A, B would
  turn CI red for a scope described before its first requirement.
- **Q4. What does "apart" look like?**
  A (recommended): its own list under the areas on the home page, headed "Apart from the product
  areas", and one neutral colour; in the tables it stays in its order. B: also last, in a separate
  group, in every table and in the Markdown report.
- **Q5. What may change in the Markdown and JSON reports once a scope is described?**
  A (recommended): Markdown gains the `Title` and `Holds` columns and follows the order; JSON gains
  optional keys and `format_version` stays 3. B: Markdown keeps its columns and alphabetical order,
  and only the JSON and HTML reports carry the descriptions.
