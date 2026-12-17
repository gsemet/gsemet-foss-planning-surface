# okfreq: close the gaps Studio found in its trial of the chunks

## Goal

Markdown OKF Studio rebuilt its 734 report pages from `okfreq generate-report --html-chunks`
and listed what it still cannot reproduce without its own report code. This CR gives a host
everything that trial found missing: the figures of a home page in the manifest (overall and per
scope, percentages with two decimals), the code and test files of each requirement, the file of
a retired requirement, classes and variables where Studio had to reach into tags, a search text
it can change, map numbers written the way Studio writes them, a test of the "format 2"
message, and links that can leave out `index.html`. Studio can then drop its report code.

The manifest stays **format 1**: every change is an addition (studio-share-Q25). The CR ships in
0.20.0, in batch-02, after `okfreq-neutral-default-theme-and-a-guide` and before
`okfreq-draw-mermaid-diagrams-as-svg-with`.

Baseline: main `48d40f0`. Line numbers below are at that commit; the theme CR lands first and
may move them, so the coder locates by function and rule, not by line.

## What changes

### 1. Manifest figures, overall and per scope (`src/okf_schema/okfreq/html_manifest.py`)

Percentages in the manifest have **two decimals** (studio-share-Q28, answer B):

- `percent_value()` rounds to two decimals (`round(part / whole * 100, 2)`), `None` when
  `whole` is 0. Its doctest becomes `33.33`; its docstring states two decimals.
- The existing `figures.implemented_percent` and `figures.tested_percent` use it, so they
  change from one to two decimals (a value change, not a rename: format 1 is kept).
- The pages keep one decimal (`97.9%`): `html_common.percent()` is not changed. A host that wants
  two decimals on its pages formats them from the manifest.

`figures` gains these keys. Each count comes from `Stats` in `html_model.py`, the same
values the home page's "The figures" section shows (`html_pages._figures`), so the manifest and
the home page cannot disagree:

| Key | Value | From |
|---|---|---|
| `fully_traceable` | coverage targets with code and tests | `stats.fully_traceable` |
| `fully_traceable_percent` | its share of `coverage_targets`, two decimals, `null` with no target | the "fully traceable" card |
| `exemptions` | SwRS with a marker exemption | `stats.exemptions` |
| `paths` | `{"total", "tested", "accepted"}` of the StRS paths | `stats.paths_*` |
| `scenarios` | `{"total", "tested"}` of the SwRS scenarios | `stats.scenarios_*` |
| `stakeholder_test_coverage` | `{"mode", "covered", "total", "percent"}`: StRS covered under the project's coverage mode, active StRS, two-decimal share or `null` | `model.mode`, `stats.strs_covered`, `stats.active_strs` |
| `lifecycles` | active requirements by lifecycle value | `stats.lifecycles` |
| `retired` | `{"total": n, "by_lifecycle": {lifecycle: {tier: n}}}` | `stats.retired_total`, `stats.retired` |
| `known_issues` | the known-limit items listed on the pages of active requirements (see question Q2) | `req.known_issues` |

`fully_traceable_percent` is the home page's "fully traceable" share, the figure Studio
reads today from the JSON report as `totals.combined_coverage_percent`. The reference page says
so and repeats the existing note: the manifest counts active requirements only and gives `null`
with no target, where the JSON report gives 100.

Each entry of `scopes` gains **`figures`**: the same keys as the top-level `figures`, counted on
that scope's active requirements (its retired ones for `retired`). It is the per-area table of
the home page (StRS, SwRS, implemented, tested, paths tested, paths accepted) plus the other
keys. `Stats` gains what it does not count per scope today: `ScopeStats` gets
`fully_traceable`, `exemptions`, `scenarios_total`, `scenarios_tested`, `strs_covered`,
`lifecycles`, `retired`, `known_issues`, filled in `html_model._figures()` in the same loop as the
overall figures. A scope with no coverage target has `null` percentages.

### 2. Code and test files of each requirement (`html_manifest._requirements`)

Each entry of `requirements` gains `implemented_in_files` and `tested_in_files`: the
project-relative files, with `/`, sorted, that the requirement's own page lists (`Req.implemented_in`
and `Req.tested_in`). A use case, whose evidence is per path on its page, has empty lists, as its
page has; a retired requirement has the lists the model holds for it. The manifest stays free of
snippets: Studio opens the files and cuts the marker lines itself. No absolute path is added.

### 3. A retired requirement shows its file (`html_pages._retired_note`)

Studio's request 2, studio-share-Q29 answer A. Where a retired requirement is shown (a retired
use case on its scope page, a retired behaviour row on its use case page, a row under
"Replaces"), the note shows the requirement's **file path** in the form of the code and test
lists (`_file_item`: the folder in `<span class="dir">`, then the name), inside the existing
`src` class. When `model.links.blob(req.file)` gives a GitHub link at the commit, the path is
that link (`<a class="src" href="…">`); with no link it is plain text (`<span class="src">`).
Today the note shows the words "Markdown file" only when a link exists, and nothing otherwise.
The one-page report (`html_single.py`), if it shows retired requirements with the same helper or
its own, does the same.

### 4. Classes for the hint under Paths and the scope identifier (`html_pages.py`)

- Request 3: the hint under `<h2>Paths …</h2>` (`_declared_section`, today `<p class="hint">`)
  becomes `<p class="hint paths-hint">`. `hint` stays, so nothing a host selects today is lost.
- Request 5: the scope identifier in the eyebrow of a scope page (`area_page`, today
  `<code>{scope}</code>` after "Area") becomes `<code class="scope-id">`.

### 5. The map drawn by classes (`html_metro.py`, `html_assets/viewer.css`)

Request 6. Every SVG element of the map that `viewer.css` styles carries a class of its own, and
the map rules of `viewer.css` select those classes instead of element names under a class:

| Element (`html_metro.py`) | New class | Rule that changes |
|---|---|---|
| the first `<circle>` of a state (`<g class="st …">`) | `dot` | `.metro .st circle`, `.metro .st.join circle`, `.metro .st.goal circle` → `.dot` |
| the `<text>` of a state's name | `sname` | `.metro .st text` → `.metro .sname` |
| the `<circle>` of a path badge (`<g class="badge">`) | `bdot` (beside its `path-N`) | `.metro .badge circle` → `.metro .bdot` |
| the `<text>` of a path badge | `bnum` | `.metro .badge text` → `.metro .bnum` |

The tone ring already has `tone` and its rule becomes `.metro .tone`. The element resets near
`viewer.css` line 70-77 (`text`, `tspan`, `g`, `path`, `circle`, `rect`) stay: they are what keeps a
host's bare-element rule out of the report (SwRS-OKFSCHEMA-OKFREQ-019 S2). See question Q4 on
line 75.

### 6. No underline on the map's text (`viewer.css`)

Request 8. A step that cites a behaviour is an `<a class="tr">` in the SVG, and the element rule
`:where(.okfreq-report a){…text-decoration:underline}` reaches it. A rule of the same weight,
after it, sets `text-decoration:none` on `.okfreq-report .metro .tr` and what it holds, so no map
text is underlined. Links outside the map keep their underline.

### 7. Map numbers written as Studio writes them (`html_metro.py`)

Request 7. Studio's layout writes the map's numbers with JavaScript; okfreq writes them with
Python formats that differ on halves and on whole floats. Every number `html_metro.py` writes
into the SVG goes through one helper each, so the rule is in one place:

- a coordinate or size written today with `:.0f` (`_lines` tspans, `_pill`, scenario dots,
  `stroke-dashoffset`): rounded **half up**, as `Number.prototype.toFixed(0)` does for a
  positive value, written without a decimal point;
- the dash lengths written today with `:.1f`: one decimal, half up, as `toFixed(1)`;
- the map's `min-width` (today `round(full * 0.85)`, half to even): half up, as `Math.round`;
- the full width (today `int(max(width, right + 16) + 0.999)`): the ceiling, as `Math.ceil`;
- a value written today without a format (`{stem + 22}`, `{row_at}`, `{stem + 16}`, …) or with
  `:g`: an integral value with no decimal point (`91`, never `91.0`), another value as
  JavaScript's number-to-string writes it.

The helpers have docstrings with doctests of a half (`220.5`), a whole float (`91.0`) and an
ordinary value. Question Q3 asks to confirm the direction of Studio's "220 not 221" example.

### 8. The count next to a heading (`viewer.css`)

studio-share-Q34, answer A. A new colour setting **`--okfreq-count`**, set in the settings rule of
`viewer.css` to `var(--okfreq-soft)` (the secondary text colour), colours the count of
`h2 small`. The look does not change by default; Studio sets it to its paler colour.

### 9. The search box: hint text, focus ring, clear button (`viewer.js`, `viewer.css`)

- Request 4. The two fixed English texts of `viewer.js` (`draw()`, today lines 38 and 49) can be
  replaced by the host with attributes on the element `id="search"`, like the existing
  `data-okfreq-slash`:
  - `data-okfreq-hint`: shown while the query has fewer than two characters; default
    `Type a word, an ID or the end of one (such as 12), or a file name.`
  - `data-okfreq-nothing`: shown when nothing matches; `{q}` in it is replaced by the escaped
    query; default `Nothing matches “{q}”.`
  The script reads them with `getAttribute` and escapes the query as today; a missing or empty
  attribute gives the default.
- studio-share-Q35, answer A. The field `#q` keeps a **visible focus ring** for keyboard users:
  the rule `.okfreq-report.search input` no longer removes the outline for `:focus-visible`,
  and the ring is `2px solid var(--okfreq-focus)`. `--okfreq-focus` is already a documented
  setting ("the focus ring") that `viewer.css` never uses today. The native clear button stays.
- The guide and the skill show how a host hides the clear button with a rule of its own:

  ```css
  .okfreq-report.search input::-webkit-search-cancel-button { -webkit-appearance: none; appearance: none; }
  ```

### 10. Links that leave out `index.html`

Request 10, in this CR (studio-share-Q27). Today every link between bodies (`page_link`),
every link of `search-index.js` and the breadcrumb of the site end with `index.html`, so the
pages open from disk. A host served by a web server can ask for links to the folder instead:
`core/SwRS-A-1/` instead of `core/SwRS-A-1/index.html`, `../../` instead of
`../../index.html`, `./` for the same page. The default does not change, and `--html-single` and
`--html-site` keep `index.html`. The way the host asks is question Q1; the proposal is an option
`--folder-links` of `okfreq generate-report`, accepted only with `--html-chunks` (with
`--html-site` alone it is refused with a message that names both options, exit 1), and the
manifest records the choice in a new key `links` (`"index"` or `"folder"`). Body files stay
`index.html` (`pages[].body` does not change).

### 11. A test of the "format 2" message

Request 9. The message `okfreq report manifest: format 2 is not supported by this site (supported:
1).` is already asserted for the documentation's own extension (`tests/test_docs_okfreq_report.py`)
and for the acceptance host (`tests/test_acceptance_okfreq.py`), and its text is searched in the
documents (`tests/test_okfreq_html_stylesheet.py`). The code a host is told to copy is not run.
A new test reads the Python block under "The page to copy" from
`docs/source/reference/okfreq-report-formats.md` and from `skills/okfreq/references/embedding.md`
as they are in the checkout, runs each in a temporary folder on chunks whose `format_version` is
2, and asserts the exit message exactly and that the output folder was not written.

### 12. Contract documents

Each addition is documented where a host and an agent read it:

- `docs/source/reference/okfreq-report-formats.md`: the manifest example and key table
  (two decimals, every new `figures` key, `scopes[].figures`, `requirements[].implemented_in_files`
  and `tested_in_files`, `links` if Q1 keeps it); the class tables (`paths-hint`, `scope-id`,
  `dot`, `sname`, `bdot`, `bnum`; `src` now names the file path of a retired requirement); the
  colour settings and default values (`--okfreq-count`, `--okfreq-focus` now on the search field);
  the hooks (`data-okfreq-hint`, `data-okfreq-nothing`); the option of Q1.
- The how-to guide added under `docs/source/how-to/` by `okfreq-neutral-default-theme-and-a-guide`:
  a short part per addition: the home-page figures from the manifest, the files of a
  requirement, the search texts in another language, the count colour, the focus ring and
  hiding the clear button, links without `index.html`.
- `skills/okfreq/references/embedding.md`: the same facts in its sections "Manifest keys",
  "Class names", "Colour settings", "Hooks: History and Search" and "Recipes", so an agent
  works from the installed skill alone. `SKILL.md` routing does not change.
- `docs/source/reference/okfreq-cli.md` and the `generate-report` docstring in
  `src/okf_schema/okfreq/cli.py`: the option of Q1.
- `CHANGELOG.md` under Unreleased: one Feat line for okfreq.

### 13. The other surfaces

- `tests/fixtures/okfreq_format_names.json`: the new manifest keys, classes, setting and hook
  attributes are added (it may only grow).
- `manifest_schema()`: the new keys described; `figures` and `scopes[].figures` share one
  definition. `examples/okfreq-examples/dist/requirements-manifest.json` and
  `requirements-manifest.schema.json` are regenerated by their generator
  (`examples/okfreq-examples/showcase.py`), not edited by hand.
- Requirements, following `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`
  and `requirements/guidelines/project.guidelines.md`, IDs kept:
  - SwRS-OKFSCHEMA-OKFREQ-018: S2 names the new figures, the per-scope figures and the
    per-requirement file lists; a new scenario for the links of Q1.
  - SwRS-OKFSCHEMA-OKFREQ-019: S1 names `--okfreq-count` and the search focus ring; S4 or S5 the
    search attributes and the map classes.
  - SwRS-OKFSCHEMA-OKFREQ-016: a retired requirement shows its file path (S4 or a new
    scenario), and the map's numbers.
  - New `@implements_req`/`@tests_req` markers on the changed code and tests; `okfreq lint
    requirements` refreshes the owned fields; `requirements/tiers/log.md` gets an entry.
- `docs/source/explanation/project-feature-coverage.md`: the row "Report pages another site can
  embed and restyle" names the additions and their tests.
- Scaffold (`src/okf_schema/data/`) is not affected: no default of a new project changes.
- okf-schema's own report (`docs/source/_ext/okfreq_report.py`, its template and
  `docs/source/_static/okfreq-report.css`) keeps working unchanged; it reads `format_version` 1.

## Decisions carried from `02-answers.md`

- 0.20.0 contains everything: Studio's ten requests, the complete manifest figures and the
  per-requirement file lists. Destination batch-02, after the theme and guide CR, before the
  diagrams CR (studio-share-Q30).
- Split (studio-share-Q27): theme and guide; this contract CR; diagrams. Request 10 is in this CR.
- Corrections before 0.20.0 keep manifest format 1 (studio-share-Q25).
- studio-share-Q28 B: two decimals in the manifest only; the pages keep one.
- studio-share-Q29 A: a retired requirement shows its file path, a GitHub link at the commit
  when one exists, like the code and test links.
- studio-share-Q34 A: `--okfreq-count`, default the secondary text colour, documented in the
  guide and the skill.
- studio-share-Q35 A: keep the visible focus ring and the native clear button; the ring's colour
  is a variable; the guide shows how to hide the clear button.
- No snippets in the manifest: Studio cuts marker lines from the files itself.

## Out of scope

- The diagrams (`okfreq-draw-mermaid-diagrams-as-svg-with`).
- Studio's code.
- The neutral default colours and the guide's existence (`okfreq-neutral-default-theme-and-a-guide`).
- The JSON report (`--output-json`): nothing changes in it; it stays format 3.
- Two decimals on the pages; translating any other text of the bodies or the script.
- The ring of `:focus-visible` outside the search field.

## Evidence

Run in the CR's worktree at the head under test. Each check reads the shipped file, not a copy.

1. `just preflight` passes, and its regenerated files (examples, requirements owned fields) are
   committed.
2. `tests/test_okfreq_html_report.py` (or a new test file beside it): on a bundle with two
   scopes, an exemption, StRS paths, SwRS scenarios, a known limit and a retired requirement,
   `--html-chunks` writes a manifest whose `figures` and each `scopes[].figures` equal the
   counts of `Stats`, whose percentages have two decimals (a case such as 1 of 3 gives `33.33`),
   whose percentages are `null` with no target, and whose `requirements` entries list
   `implemented_in_files` and `tested_in_files` equal to what each page lists; the manifest is
   valid against `manifest_schema()`; the home page body still shows one decimal (`33.3%`).
3. `tests/test_okfreq_format_names.py` passes with the grown fixture, and `format_version` is 1.
4. A retired requirement shows its path: with a GitHub `origin` (as the existing link tests
   set up), the note holds `<a class="src" href="https://github.com/…/blob/<commit>/…">` with the
   path; with no remote, `<span class="src">` with the same path and no `href`.
5. The bodies hold `class="hint paths-hint"` under Paths and `<code class="scope-id">` in a scope
   page eyebrow; the map holds `dot`, `sname`, `bdot`, `bnum`; `tests/test_okfreq_html_stylesheet.py`
   finds no map rule of `viewer.css` that selects `circle` or `text` under `.metro`, every
   documented class and setting in both documents (its existing "Document every name" check),
   a rule that removes the underline under `.metro .tr`, `--okfreq-count` set to
   `var(--okfreq-soft)` and used by `h2 small`, and `var(--okfreq-focus)` in the search field's
   focus rule with no `outline:0` left for `:focus-visible`.
6. `tests/test_okfreq_html_metro.py`: the helpers write `220.5` as `221`, `91.0` as `91`, `0.5` as
   `1`, and a map whose full width is fractional has `width` equal to its ceiling and
   `min-width` equal to `Math.round(width * 0.85)`; no number in a generated map ends in `.0`.
7. `viewer.js`: a test in the existing style (`tests/test_okfreq_html_stylesheet.py` or
   `tests/test_okfreq_format_names.py` read the script as text) finds both attributes read with
   `getAttribute` and the two default texts; a check in a browser is not automated here (as the
   coverage map says for search), so the Verifier opens a generated chunk page with
   `data-okfreq-hint` and `data-okfreq-nothing` set and records the two texts shown, and that
   Tab onto the field shows the ring.
8. Q1 as answered: the option writes folder links in every body and in `search-index.js` and the
   manifest says so; without it nothing changes byte for byte (the checked-in example manifest
   compares equal except for the added keys); a refused combination exits 1 with its message.
9. The new test of section 11 runs the "page to copy" of both documents and gets the exact
   message.
10. `okfreq lint requirements` and `okfreq validate requirements` pass; SwRS-018, -019 and -016
    name the new behaviour and link the new tests.
11. `uv run -- sphinx-build -W -b html docs/source docs/_build/html` (`just docs`) passes, and
    `tests/test_docs_okfreq_report.py` still builds okf-schema's own report.

## Questions for the Chief of Staff

- **Q1 (request 10).** How does a host ask for links without `index.html`? Proposal: an option
  `--folder-links` of `okfreq generate-report`, only with `--html-chunks`, recorded in the
  manifest as `links: "index" | "folder"`. Alternatives: always write folder links in the chunks
  (changes the default output of format 1), or a key in `requirements/config.yml`.
- **Q2 (known issues).** Which number does Studio's home page show for "known issues"? The
  proposal counts the known-limit items of active requirements' pages (the "Known limits (n)"
  of each behaviour). Is it instead the number of requirements that have at least one, or should
  each requirement entry also list its items?
- **Q3 (request 7).** Studio's report says it "expects 220 not 221". With Studio's own JavaScript
  (`toFixed`, `Math.round`, `Math.ceil`) a half rounds up, which would give 221 where Python's
  half-to-even gives 220. Can Studio give one map input with the number it expects, so the
  direction of the rule is fixed by a real case before the coder starts?
- **Q4 (request 6).** Studio named `viewer.css` line 75, the bare `path` reset
  (`opacity:1;visibility:visible`). The spec keeps it, because it is what keeps a host's
  bare-element rule out of the report. Does Studio need it gone, and for what element?
- **Q5 (request 2, manifest).** Should `requirements` entries also carry the Markdown file of the
  requirement (`file`, project-relative), so a host can link a retired requirement without
  reading its body? The answers ask for it on the pages only.
