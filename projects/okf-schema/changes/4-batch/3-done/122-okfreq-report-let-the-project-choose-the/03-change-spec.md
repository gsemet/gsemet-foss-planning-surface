# okfreq report: choose the example requirement and colour its excerpts

## Goal

The home page of the okfreq HTML report shows one requirement as "A real example", with an
excerpt of the code and of the test that carry its markers. Today okfreq picks the requirement
and shows the excerpts as plain text.

After this change:

- A project names the requirement it wants to show, in `requirements/config.yml`.
- A name that cannot be used never blocks the report: okfreq warns in the terminal and shows the
  requirement it would have picked by itself.
- The two excerpts are syntax-coloured, carry the file's real line numbers, and highlight the
  marker line. A site that embeds the report sets the colours with `--okfreq-*` variables.

The request comes from markdown-okf-schema-studio, which had both features before it moved to the
okfreq 0.20 report.

## Decisions carried from `02-answers.md`

1. Pygments does the colouring. It is a required dependency of okf-schema, always installed, not
   an extra.
2. The setting is one entry in `requirements/config.yml` naming the requirement to show. It is
   not a command option.
3. When the ID is unknown or unusable (retired, no scenario, no code marker or no test marker),
   okfreq prints a warning in the terminal and falls back to today's automatic choice. The report
   is still generated.
4. The excerpts keep the file's real line numbers and highlight the marker line.
5. The colours are themable with the report's `--okfreq-*` variables. By default they are a few
   muted hues, like usual syntax colouring, not greys only (the user's choice "B. Couleurs
   douces", after a mockup), with a contrast of 4.5:1. Section 4 gives the values. This replaces
   the request's "neutral by default" for the excerpts only.
6. The names are `report_example` for the entry and `--okfreq-code-…` for the colours.
7. The one-page report does not change: it gets no example card. The request's "work in the single
   page" therefore has nothing to colour there.
8. A requirement exempt from markers is unusable: warning and fallback.
9. A value that is not an ID gives the same warning and fallback. `okfreq lint` and
   `okfreq validate` say nothing about the entry.
10. After the merge, 0.21.0 is published: the Chief of Staff prepares the version PR and the user
    merges it. Studio waits for that version.
11. The CR goes to the running batch, batch-03.

## Today (main `24c205b`, 0.20.0)

- `build_model` in `src/okf_schema/okfreq/html_model.py` sets `model.example` to the first active
  SwRS, in ID order, that has scenarios and reads "yes" for both implemented and tested. With no
  such requirement, the home page has no example card.
- `_example`, `_snippet` and `_marker_snippet` in `src/okf_schema/okfreq/html_pages.py` build the
  card. An excerpt is the marker line, one line before it and up to six after. Only the marker's
  line number is shown, in the heading above the excerpt.
- The home page belongs to `--html-site` and `--html-chunks`. The one-page report
  (`--html-single`, `html_single.py`) has no example card and no code excerpt.
- Pygments 2.20.0 is in `uv.lock` only through development tools.

## What changes

### 1. The setting (runtime)

One optional top-level entry in `requirements/config.yml`, `report_example`:

```yaml
report_example: SwRS-MYPROJECT-CORE-012
```

- **Not set:** today's automatic choice, with no warning.
- **Set and usable:** the card shows that requirement. Usable means that it passes today's rule:
  an active SwRS, with at least one scenario, implemented and tested.
- **Set and unusable:** one warning, then today's automatic choice. If that finds nothing either,
  the home page has no card, as today.

`build_model` applies the rule once, so that the site and the chunks show the same requirement.
The automatic rule stays in one place, used for both the default and the fallback.
`DEFAULT_CONFIG` in `core.py` does not write the entry into new projects, and
`okfreq init` keeps an existing entry.

### 2. The warning

It goes to stderr, in the form of the existing diagram warning (`okfreq: …`). It appears once per
command, even when several HTML outputs are written, and the exit code does not change. It names
the entry, the ID, the reason and what the report shows instead:

```text
okfreq: report_example SwRS-MYPROJECT-CORE-012 cannot be shown: it has no test marker. The report shows SwRS-MYPROJECT-CORE-003 instead.
```

When the fallback finds nothing, the last sentence is `The report shows no example.`

| Case | Reason in the message |
| --- | --- |
| The value is not an ID (empty, a list, a number) | `the value is not a requirement ID` |
| No requirement has this ID | `no requirement has this ID` |
| Retired | `it is retired` |
| No scenario | `it has no scenario` |
| Exempt from markers (`annotation_exemption`), even when it has some | `it is exempt from markers` |
| No code marker | `it has no code marker` |
| No test marker | `it has no test marker` |

When several reasons hold, the first one in the table is given. A StRS falls under "no code
marker", because okfreq reads code markers for SwRS only. An entry written with an empty value is
set, not absent, so it warns.

A run that writes no HTML does not read the entry and prints no warning.

### 3. The excerpts

In `html_pages.py`, for the code excerpt and the test excerpt:

- The lines shown stay the same: one before the marker, the marker, up to six after.
- Each line shows its number in the source file.
- The marker line is highlighted by a background and a bar at its left edge, so that it still
  shows in print and for a reader who does not see the colour.
- Pygments picks the language from the file name. The whole file is analysed, then cut to the
  excerpt, so that an excerpt starting inside a long string or comment is coloured correctly.
  Pygments must not strip leading blank lines, which would shift the numbers.
- An unknown language gives a plain excerpt, still numbered and highlighted, with no warning.
- The source text is always escaped. The excerpt has no inline style and no script.
- The heading (`file:line`), the keyboard-scrollable region and its `aria-label` stay. So does
  the sentence shown when the marker cannot be read.
- Copying the code from the page does not copy the line numbers.

The generated classes are okfreq's own `req-…` names for a small fixed set of token groups
(comment, keyword, string, number, name). Pygments' own class names are not exposed: they would
become part of the embedding contract and could change with a Pygments version.

### 4. The colours

New settings in the `:where(.okfreq-report)` block of
`src/okf_schema/okfreq/html_assets/viewer.css`, one per use:

| Setting | Used for | Default |
| --- | --- | --- |
| `--okfreq-code-comment` | comments, in italics | `#57606a` |
| `--okfreq-code-keyword` | keywords | `#a0245a` |
| `--okfreq-code-string` | strings | `#14661f` |
| `--okfreq-code-number` | numbers | `var(--okfreq-ink)` (question 1) |
| `--okfreq-code-name` | names of functions, classes and decorators | `#1a4fa0` |
| `--okfreq-code-line` | line numbers | `var(--okfreq-soft)` (question 1) |
| `--okfreq-code-mark` | background of the marker line | `#ececec` |

- The five colour values come from the mockup the user chose. All other code is in
  `--okfreq-ink`. The excerpt keeps today's white-grey background (`--okfreq-paper`, `#fafafa`).
- The bar of the marker line is `#333333`, as in the mockup, through the existing
  `--okfreq-link`, whose default is that value (question 1). The stylesheet's test refuses a colour
  written outside a setting.
- Every text colour reaches 4.5:1 on the excerpt background and on the marker line background.
  Measured on `#ececec`, the darkest of them: comment 5.41, keyword 6.14, string 6.03, name 6.66,
  line numbers 5.93.
- The rest of the report keeps its neutral default look. The comment at the head of `viewer.css`,
  which says that scope, path and scenario colours are the only ones, names the excerpts too.
- The new rules use the stylesheet's existing low-weight selector form, so a host overrides them
  with variables only.
- `docs/source/_static/okfreq-report.css`, the Read the Docs view of this project, gets values
  for its two dark blocks, with the same contrast.
- These are additions. The manifest stays at `format_version` 1 and the JSON report at 3.
  `tests/fixtures/okfreq_format_names.json` gains the new classes and settings.

### 5. The one-page report

Its content does not change: it has no example card, so no excerpt to colour. It is still
generated in every case of the setting.

### 6. Packaging

`pyproject.toml` declares Pygments in the project's `dependencies`, and `uv.lock` is updated.
Type stubs, if the type checkers need them, go in the development group.

### 7. Documentation for people

- `docs/source/reference/okfreq-configuration.md`: the entry in the settings table, with what
  makes an ID usable, the warning and the fallback.
- `docs/source/reference/okfreq-report-formats.md`: the excerpt's new classes, the new settings
  and their default values. Its "Default values" text says that the excerpts are the coloured part
  of the neutral look.
- `docs/source/reference/okfreq-cli.md`: the warning, under the HTML options.
- `docs/source/how-to/okfreq-embed-report.md`: how to recolour the excerpts, and the same nuance
  where section 6 calls the report neutral.
- `docs/source/explanation/project-feature-coverage.md`: the feature and its evidence.
- `README.md` and the installation page: only if they list the dependencies.

### 8. Skills

- `skills/okfreq/references/embedding.md`: the same classes, settings and default values as the
  human reference. A test compares the two.
- `skills/okfreq/references/operations.md`: the entry in its `config.yml` description, the
  warning and what to do about it.
- `skills/okfreq/SKILL.md` and `skills/okfreq-setup/SKILL.md`: reviewed, changed only if they list
  the settings of `config.yml`.

### 9. Scaffold guidance

Review `src/okf_schema/data/requirements/`. The entry is optional and has a working default, so no
change is expected. The change summary gives that reason.

### 10. Requirements

Following the shipped requirements guideline and `requirements/guidelines/project.guidelines.md`:

- `SwRS-OKFSCHEMA-OKFREQ-016` gains scenarios for the chosen example, for the warning and
  fallback, and for the numbered, highlighted and coloured excerpts. Existing scenario IDs stay.
  Its scenario S13, which calls the default look neutral, allows the excerpts' muted hues.
- `SwRS-OKFSCHEMA-OKFREQ-018` and `-019` are updated if their text lists the names or the
  documentation concerned.
- `okfreq lint requirements` refreshes the owned fields, and `requirements/tiers/log.md` gets an
  entry.

### 11. Examples

Regenerate the checked-in outputs of `examples/okfreq-examples` with
`just refresh-okfreq-examples`. The showcase names an example requirement in its own
`config.yml`, so that the setting is demonstrated.

## Out of scope

- The 0.21.0 release: version bump, release notes and publication belong to the version PR.
- The change in Studio, and telling Studio's Chief of Staff (thread
  `0bbfdcd2-8d70-41c5-811d-b96c7506e217`) that the version is out. The Chief of Staff does it
  after the release.
- A command option for the example, or more than one example.
- A choice of excerpt: which marker, which file or how many lines.
- Colouring other code in the report, such as Mermaid sources.
- A check of the entry by `okfreq lint` or `okfreq validate`.
- The JSON and Markdown reports, and any new key in the manifest.
- A dark mode for the site or the one-page report.

## Evidence

Tests carry `@tests_req` markers for the scenarios of section 10. A check that guards a shipped
file (`viewer.css`, `okfreq-report.css`, the reference pages, `pyproject.toml`) reads that file at
the head under test, not a copy.

### Matrix: setting and output

| `report_example` | Output | Expected |
| --- | --- | --- |
| Not set | `--html-site` | Automatic example, no warning |
| Not set | `--html-chunks` | Automatic example, no warning |
| Not set | `--html-single` | Report written, no warning |
| Usable, and not the automatic choice | `--html-site` | The named requirement, no warning |
| Usable, and not the automatic choice | `--html-chunks` | The named requirement, no warning |
| Usable, and not the automatic choice | `--html-single` | Report written, no warning |
| Unusable, each reason of section 2 | `--html-site` | Automatic example, one warning, exit 0 |
| Unusable, each reason of section 2 | `--html-chunks` | Automatic example, one warning, exit 0 |
| Unusable | `--html-single` | Report written, one warning, exit 0 |
| Unusable | The three together | One warning in total, exit 0 |
| Unusable, with no automatic choice | `--html-site` | No card, warning says no example, exit 0 |
| Unusable | No HTML output | No warning |

`okfreq lint` and `okfreq validate` give the same output with an unusable entry as without the
entry.

### Matrix: host and colours

| Host | Colours | Expected |
| --- | --- | --- |
| okfreq's own site | Shipped defaults | The values of section 4, 4.5:1, marker line visible |
| A page embedding the chunks | Shipped defaults | Same look as the site |
| A page embedding the chunks | Its own `--okfreq-code-*` values | Its colours, with no class rule |
| Read the Docs, light | Values of `okfreq-report.css` | Readable, 4.5:1 |
| Read the Docs, dark | Values of `okfreq-report.css` | Readable, 4.5:1 |

### Other checks

1. Excerpts: the numbers equal the file's lines, including for a file that starts with blank
   lines. Exactly one line is highlighted, and it is the marker's. Tests also cover a marker on
   the first line of a file, an excerpt starting inside a long string, an unknown file type, and
   source text containing HTML, which appears escaped.
2. The stylesheet, format-name and documentation agreement tests pass with the new names.
3. A wheel built from the head and installed in a clean environment, without the development
   group, brings Pygments and generates a coloured report.
4. `just preflight` passes, its generated diffs are reviewed, and `just docs` builds without a
   warning.
5. Screenshots of the example card, with no user name or home folder visible: the site before and
   after, a page embedding the chunks with its own colours, and Read the Docs in light and dark.
6. The change summary goes through the six surfaces of the product maintenance guideline, with
   the reason for each one left unchanged.

## Questions for the Chief of Staff

The five earlier questions are answered and applied above. One detail is left, and the text above
follows its recommendation until it is answered.

1. **Values the recorded mockup does not give.** `02-answers.md` has no colour for numbers or for
   line numbers, and no setting for the marker line's bar. Recommended: numbers in the text colour
   (black), line numbers in the secondary text colour (`#595959`), and the bar through
   `--okfreq-link`. This adds no hue and no name beyond those shown to the user. A host that sets
   its link colour then also colours the bar.

## Addendum (user, 2026-12-23): macOS CI never blocks a release

In `.github/workflows/ci.yml`, the macOS preflight run is allowed to fail and `tag-release` does not depend on it, so neither its failure nor a missing runner holds a release. Linux and Windows stay blocking. Evidence: the workflow read at the head shows both. PR #99 turns ready without waiting for the macOS result.

## Addendum (user, 2026-12-23): PR #99 also releases 0.21.0

This replaces "The 0.21.0 release" under Out of scope. PR #99 carries the 0.21.0 version commit, the release notes (file and PR description) and the `docs/spec/` Tool version rows, by the release guideline. The commits must reach `main` so that CI's `tag-release` detects the bump. Publication happens only through the user's merge.
