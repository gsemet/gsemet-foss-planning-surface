# okfreq: title, description and order per scope in config.yml

Project: okf-schema. Destination: running batch batch-02. Release: 0.20.0.
Base: `origin/main` at `f9d4df9` or later (the HTML reports must be there).

Text marked **(open, Qn)** is not decided: it is the recommended answer to question n at the end.
Everything else is decided, or is a technical consequence of a decision.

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
6. **Order (scope-description-Q5, A).** The order of the entries in the file. The keys sit in the
   scope's own entry under `scopes`. There is no `order` key.
7. **Described scope that no requirement uses (scope-description-Q6, A).** A warning that does not
   change the exit code. Nothing is reported while the bundle has no requirement at all. A wrong
   value, such as an empty title, is an error in every case.
8. **Letter case (scope-description-Q7, B, against the recommendation).** `payments` in
   `config.yml` and `Payments` in a requirement are two scopes. The warning names the near match,
   so that the author corrects the letter case.
9. **Apart (scope-description-Q8, A).** A separate list under the others on the home page, with one
   neutral colour. In the tables the scope keeps its place.
10. **Markdown report (scope-description-Q9, A).** Two more columns (title, description) and the
    file's order, only when at least one scope is described. Otherwise the report is unchanged.
11. **Markup in a description (scope-description-Q10, the user's own words: "mais il faut la
    conversion en html", but it must be converted to HTML).** A description is inline Markdown:
    emphasis, code, links. The Markdown report keeps it as Markdown; the HTML reports convert it to
    HTML. As the Griller read it and told the user: a title stays plain text, and raw HTML in a
    description is never passed through to the pages. The JSON report carries the source text.
12. **Format number (studio-share-Q4, settled in `okfreq-embeddable-report`).** An addition does not
    change a format number: the JSON report's `format_version` stays 3.

## What changes

### 1. `config.yml`

The description of a scope sits in its existing entry under `scopes`:

```yaml
scopes:
  payments:
    title: Payments
    description: Taking a payment and *refunding* it; invoices are in `billing`.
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
| `title` | non-empty plain text | the identifier is shown |
| `description` | non-empty inline Markdown, one sentence: what the scope holds and, when useful, what it does not | nothing is shown in its place |
| `apart` | `true` or `false` | `false` |

- All three keys are optional. A key set to `null` counts as absent. Text made only of spaces is
  empty.
- A scope is **described** when it has a `title`, a `description` or `apart: true`.
- Scope names are compared exactly, letter case included, wherever this change matches a
  description to a requirement. The existing case-insensitive lookups (`owner_policy`,
  `create_requirement`) do not change.
- The identifier stays the identity of the scope: the `scope` field of a requirement, ID tokens,
  folders, page addresses and report keys do not change.
- `config.yml` keeps `version: 1`.

### 2. Order of scopes

One function gives the order, and the HTML and Markdown reports use it: the described scopes in
file order, then the scopes that are not described, in the order the HTML reports have today
(configured ones in file order, then the others by natural sort). It replaces `_scope_order` in
`src/okf_schema/okfreq/html_model.py`. With no scope described, the HTML order is today's, and the
Markdown report keeps its alphabetical order (section 6).

### 3. Findings: `okfreq lint` and `okfreq validate`

Both commands run `validate_requirements` in `src/okf_schema/okfreq/core.py`, so both report. The
new checks sit beside `_ownership_config_findings`.

**Described scope that no requirement uses.** A warning with the code `W005`, free in okfreq today.
The exit code does not change, and `lint --check` does not fail on it.

- Any requirement counts, whatever its lifecycle.
- When the bundle has no requirement at all, nothing is reported. Once it has one, every described
  scope still without a requirement is reported.
- With no near match:
  `W005 config.yml: scopes.payments is described but no requirement has this scope`
- When requirements use a scope that differs only in letter case, the message names it; several are
  listed in natural order, separated by commas:
  `W005 config.yml: scopes.payments is described but no requirement has this scope; requirements use Payments: correct the letter case`

**Wrong value.** An error (exit 1), like a wrong `owner_email`, also in a bundle with no
requirement:

- `config.yml: scopes.<name>.title must be a non-empty text`
- `config.yml: scopes.<name>.description must be a non-empty text`
- `config.yml: scopes.<name>.apart must be true or false`

A scope that is not described gives nothing, with or without requirements. A report written from a
bundle with a wrong value treats that value as absent and does not crash.

### 4. From a description to HTML

okfreq has no Markdown renderer and no Markdown library among its dependencies. A small function in
`src/okf_schema/okfreq/html_common.py` converts a description; no dependency is added.

| Source | HTML |
|---|---|
| `*text*`, `_text_` | `<em>` |
| `**text**`, `__text__` | `<strong>` |
| `` `text` `` | `<code>`, its content shown as written |
| `[text](target)` | `<a href="target">`, for the allowed targets |
| `\` before a punctuation mark | that mark, as text |
| anything else, raw HTML included | text, escaped with `esc` |

- `<b>` or `<script>` in a description is therefore shown as those characters.
- An underscore inside a word (`source_dirs`) is not emphasis. A mark that is not closed is text.
- Line breaks become spaces: a description is one line. Blocks (lists, headings), images and
  reference links are not converted.
- **Allowed link targets (open, Q1)**: `http://` and `https://`. Any other link shows its text
  without a link. Whatever the answer, a `javascript:` or `data:` target never becomes a link.
- A second function gives the same description as plain text, without the marks, for the places
  that cannot hold HTML: `<meta name="description">` and the search data.

A title is always plain text and goes through `esc`.

### 5. HTML reports

**Site (`generate-report --html-site`).** In `html_model.py`, `Area` gains `title` (the identifier
when absent), `description` and `apart`. `html_pages.py` shows them:

- **Home, "Areas"**: each row shows the title, and the description in the `desc` cell, which exists
  today and is empty. The whole row is an `<a>` today, and a link inside a link is invalid HTML:
  in a row with a description, the link to the area is the title and not the row. A row without a
  description keeps today's markup. `viewer.css` cuts that cell to one line and hides it on narrow
  screens: a description must be readable in full at both widths.
- **Home, scopes shown apart**: they leave the "Areas" list for a second list under it, with the
  same columns, headed "Apart from the product areas" **(open, Q2)**. The second list is absent
  when no scope is apart; the first is absent when every scope is.
- **Home, "Per area" figures**: the title, in the order of section 2. A scope shown apart keeps its
  place, so the total is right.
- **Area page**: the title is the heading and the page title. The description is a sentence under
  the heading, and the page's meta description as plain text. The identifier is shown in `<code>`
  beside "Area" when it differs from the title, because authors need it to write `scope:`.
- **Breadcrumbs** of area, use case and behaviour pages: the title.
- **Search**: an area is found by its title, its identifier and its description. A requirement is
  found by the title of its scope as well as by the identifier.
- **Colours**: every scope shown apart takes one neutral colour and does not use up a colour of
  `AREA_COLOURS`; the others take theirs by position among themselves, so with no scope apart the
  colours are today's. `AREA_COLOURS` does not change. The neutral is `#78716c` **(open, Q3)**.

`area_dir` is unchanged: addresses stay `<identifier>/index.html`.

**One page (`generate-report --html-single`).** In `html_single.py`, the "By area" table and the
group headings of "Every active requirement" show the title, in the order of section 2. The
converted description follows the title in the group heading, and the identifier is shown in
`<code>` when it differs from the title. A scope shown apart keeps its place in both. The page
still has no script and loads nothing; a link in a description loads nothing until it is followed.

### 6. Markdown report

In `write_markdown_report` of `core.py`, the `Scope` cells of "By scope", "By stakeholder
requirement" and "By software requirement" keep the identifier, which is what a requirement
carries. When at least one scope of `config.yml` is described:

- "By scope" gains two columns after `Scope`: `Title` and `Description`, empty for a scope that has
  none;
- its rows follow the order of section 2 instead of the alphabetical order.

The description is written as Markdown, as in the source: only `|` is escaped and line breaks
become spaces, so that the table holds. A title is plain text: the characters Markdown or HTML
would interpret are escaped. With no scope described, the report is the same as today.

### 7. JSON report and its schema

- Each entry of `scopes` that is described gains the keys it has: `title`, `description`, `apart`.
  The description is the source text, not HTML. An undescribed entry is as today.
- Which scopes are listed, and their other keys, do not change: `scopes` still lists only those
  with a coverage target.
- The configured scopes are already copied whole, in file order, to
  `scan.source_and_test_directories`, so the new keys appear there without a code change.
- `format_version` stays 3.
- `report_schema()` lists the three keys as optional properties of `$defs.scope`. A report made
  before this change stays valid.

### 8. Other commands

`okfreq scope` prints the new keys and `okfreq config-merge` merges them with no code change; a
test fixes each. An agent that asks where a requirement belongs reads `okfreq scope`.

### 9. Documentation, skills, scaffold, requirements, examples

- **Docs**: `docs/source/reference/okfreq-configuration.md` (keys, order, meaning of "described",
  the Markdown a description may hold, letter case, example),
  `docs/source/reference/okfreq-cli.md` (`lint`, `validate`, `scope`, `generate-report`, the HTML
  section), `docs/source/how-to/okfreq-build-requirement-base.md` (describe the scopes when adding
  them), `docs/source/explanation/project-feature-coverage.md`.
- **Skills**: `skills/okfreq/SKILL.md` (read `okfreq scope` to place a requirement),
  `skills/okfreq/references/operations.md` (configuration example, findings, reports),
  `skills/okfreq-setup/SKILL.md` (step 4 writes the title and description of each scope in
  `config.yml`; step 3 no longer asks for what each scope covers in the project guideline; it says
  that `W005` is silent until the first requirement, then names the scopes still to be written),
  `skills/okfreq-gardening/SKILL.md` (what to do with `W005`, the letter case included).
- **Scaffold**: the shipped guideline
  `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md` says to choose a scope
  from its description. This repository's installed copy is refreshed with
  `just refresh-requirements-guideline`, never edited. `DEFAULT_CONFIG` in `core.py` does not
  change: its `default` scope stays undescribed.
- **This repository**: `requirements/config.yml` describes `core`, `okfkb` and `okfreq`. One new
  SwRS in scope `okfreq`, made with `okfreq new` and `proposed`, states the contract of this
  change; SwRS-OKFSCHEMA-OKFREQ-004 (reports), -005 (validation) and -016 (HTML) are amended where
  their text changes. Markers, generated fields, indexes and `requirements/tiers/log.md` follow.
- **Example**: `examples/okfreq-examples/requirements/config.yml` is generated, so it is not edited
  by hand. The recipe `refresh-okfreq-examples` of the `justfile`, which `just preflight` runs,
  replaces the line of the `default` scope by one for `Core` and then asserts that line: both texts
  gain the title and the description of `Core`. The checked-in files of
  `examples/okfreq-examples/dist/` (`requirements-report.json`, `.md`, `.schema.json`) are the
  recipe's output.
- **Showcase**: `examples/okfreq-examples/showcase.py` adds a described scope, one shown apart and
  one undescribed, and checks the outputs.
- `README.md` and the public specification `docs/spec/okf-rec.md` are reviewed; the change summary
  says why each changed or not. `CHANGELOG.md` is not edited by hand.

## Out of scope

- Studio's code and its `config.yml`. Dropping its list is Studio's own change, after 0.20.0.
- The second change of the strategy, `okfreq-embeddable-report`: page bodies, the JSON manifest,
  replaceable colours, the rule on format numbers.
- The third, `okfreq-white-theme-publish-report`: the white theme, Read the Docs, GitHub Pages.
- Markdown anywhere else in the HTML reports (titles, requirement text).
- Case-insensitive matching of a description to a scope.
- Titles or descriptions for tiers; translations; renaming a scope.
- The generated `index.md` navigation and `okfreq index`, which keep folder names and identifiers.
- Releasing 0.20.0.

## Evidence

Shipped default against configured values, one line per case:

| Case | Expected |
|---|---|
| Shipped default: fresh `okfreq init`, scope `default` undescribed | `lint` exits 0 with no new finding; the config text is unchanged |
| Configured, no scope described | JSON (dates aside), Markdown and both HTML reports have the content, order and colours they had before the change |
| Some scopes described | described first, in file order, with their titles; then the others by identifier; no finding for the others |
| All described, one `apart: true` | titles and descriptions everywhere named above; the apart one in its own list on the home page and in its place in the tables |
| Only `description` given | the identifier stands for the title, and the description is shown |
| Described, bundle with no requirement | no `W005`; a wrong value is still an error |

Tests, each carrying its requirement marker:

1. `tests/test_okfreq.py`: the JSON keys with the description as source text, `format_version` 3,
   the report validated against `report_schema()`; the Markdown columns, order and escaping, the
   description still Markdown, and the unchanged Markdown with nothing described.
2. `tests/test_okfreq_html_report.py`: every place of section 5; addresses still made of
   identifiers; emphasis, code and an `https` link converted; `<script>` and `<b>` in a description,
   and markup in a title, shown as text; a `javascript:` link never active; no link nested in a
   link on the home page; no Markdown mark or HTML tag in the meta description and the search data;
   colours with and without a scope apart.
3. `tests/test_okfreq_cli.py`: `lint` and `validate` give `W005` with its exact text and exit 0, in
   both forms (no near match; `payments` against `Payments`), and nothing in a bundle without
   requirements; `lint --check` stays 0 on an otherwise clean bundle; each wrong value gives its
   exact message and exit 1, with and without requirements; an undescribed scope gives nothing;
   `scope` and `config-merge` keep the new keys.
4. `tests/test_acceptance_okfreq.py`: from `config.yml` to the two HTML reports, through the command.
5. A check on the shipped files at the head under test: this repository's `requirements/config.yml`
   describes its three scopes, `okfreq lint requirements --check` passes with no `W005`, and the
   site built from it shows their titles. Prepared bundles serve only the cases this file cannot
   hold (an undescribed scope, a scope apart, a scope no requirement uses, wrong values).
6. `just refresh-okfreq-examples` runs, `showcase.py` included. **After it has run**,
   `examples/okfreq-examples/requirements/config.yml` still describes `Core`, the reports in `dist/`
   carry the description, and a second run leaves no diff.
7. The home page and an area page of the site are looked at in a browser, wide and narrow, with
   described scopes and one apart: each description is readable in full.
8. `just preflight` is green, and the diffs it generates are reviewed.

## Questions for the Chief of Staff

- **Q1. Which links may a description hold?**
  A (recommended): only `http://` and `https://` addresses; any other link shows its text without a
  link. A relative link has no fixed base, since the same description appears on pages of different
  folders and in the Markdown report. B: also `mailto:` and relative links, written as they are; a
  relative link will be broken on some pages.
- **Q2. What is the heading of the list of scopes shown apart?**
  A (recommended): "Apart from the product areas". B: "Other areas", shorter, but it does not say
  why they are apart.
- **Q3. Which neutral colour do they take?**
  A (recommended): `#78716c`, a warm grey that no area uses. B: `#475569`, the one Studio uses, but
  it is already the 15th colour of `AREA_COLOURS`: with 15 areas or more, an ordinary area would
  have the same colour.
