# okfreq: report pages another site can embed, with a manifest

Project: okf-schema. Destination: running batch batch-02. Release: 0.20.0.
Base: `origin/main` at `f9d4df9` or later, after `okfreq-a-description-per-scope-in-config`, whose
scope titles, descriptions, order and "apart" this change publishes.

Text marked **(proposed, Qn)** is not decided: it is the recommended answer to question n at the
end, written out so the work can start as soon as the question is answered.

## Goal

A site such as Markdown OKF Studio shows the okfreq requirements report inside its own frame and in
its own colours, without redeveloping the map and the views. okfreq delivers the page bodies and a
JSON manifest that describes them; the host adds its head, header and footer. The host can rely on
what it receives, because a documented format number tells it when something it uses has gone.

Today `--html-site` writes whole pages only, and its stylesheet would restyle a host's page. Studio
therefore keeps its own copy of the model, the pages, the map and the script.

A project that does not use the new option sees the same reports as before.

## Decisions

From `02-answers.md`:

1. **Form (studio-share-Q1, A and D).** Page bodies without head, header and footer, map included,
   plus a JSON manifest describing each page; the host adds its frame. And in any case, the JSON
   report is a documented, stable contract too.
2. **Scope names (Q2, A).** Title, description, order and "apart" come from the bundle's
   `config.yml`. Delivered by `okfreq-a-description-per-scope-in-config`; the manifest carries them.
3. **Publication (Q3).** Two outputs: one inside Read the Docs in the documentation's theme, one
   plain site with the built-in theme, close to Studio's look on white, without the cream. Delivered
   by `okfreq-white-theme-publish-report`.
4. **Compatibility (Q4, A).** A format number. An addition does not change it; a removal or a rename
   raises it, and the release notes say so. A host that does not know the number stops its build with
   a clear message.
5. **Plain site (Q5, B).** On GitHub Pages, at its own address. Delivered by
   `okfreq-white-theme-publish-report`.
6. **Dark mode and colours (Q6, A).** The Read the Docs version follows the documentation's
   light/dark button; the plain site stays white. The report's colours become settings a host can
   replace, and Studio keeps its cream that way. This change delivers the settings; the two
   publications are the third change's.
7. **Split (Q7, A).** Three changes: scope titles; this one; white theme and publication.
8. **Version (Q8, B).** 0.20.0 is held to include this work.
9. **Shape (Q12).** A third output, `okfreq generate-report --html-chunks <dir>`, beside
   `--html-single` and `--html-site`: one HTML file per page body, in the site's tree, with
   `manifest.json`, the stylesheet, the script and the search data. The manifest points to the body
   files and does not contain the bodies. Read the Docs uses it as the real example; GitHub Pages
   uses `--html-site`. Grilled enough; specified for the running batch.
10. **Studio's second answer (no objection).** Overall figures and generation date in the manifest;
    documented names for the History and Search hooks; a frozen example of the manifest before the
    release.

## What changes

Code is in `src/okf_schema/okfreq/` unless said otherwise.

### 1. The option `--html-chunks DIR`

In `cli.py`, `generate-report` gains `--html-chunks`, a folder. Help text: "Write the page bodies
and manifest.json, for another site to embed, to this folder."

- It combines with every other output. Like `--html-single` and `--html-site`, naming it writes only
  the files named.
- `html_report.py` builds everything in memory from the one model the other HTML outputs use, checks
  the target, then writes. A bundle that cannot be read prints the usual error, exits 1 and writes
  nothing.
- The target checks of `--html-site` apply with the option's own name:
  - `--html-chunks: <dir> is a file, not a folder.`
  - `--html-chunks: <target> is a folder, but the pages need a file there.`
  - `--html-chunks: <parent> is a file, but the pages need a folder there.`
- The same folder for both options is refused before anything is written, because both write
  `index.html`: `--html-site and --html-chunks need two different folders: <dir>.`
- The writer overwrites its own files, never deletes a file, and writes `manifest.json` last. A body
  left by an earlier run is not in the manifest, so a host that reads the manifest never shows it.
- The `Generated:` line names `<dir>/manifest.json`.

### 2. What the folder holds

| File | Content |
|---|---|
| `manifest.json` | the manifest of section 4 |
| `index.html` | the body of the report's home page |
| `<scope>/index.html` | the body of each scope's page |
| `<scope>/<ID>/index.html` | the body of each active requirement's page |
| `viewer.css` | the stylesheet of section 5 |
| `viewer.js`, `search-index.js` | the script and the search data |

The set of pages is exactly that of `--html-site` for the same bundle. `mermaid.min.js` is not
written: the decided list does not have it, and the host draws the diagrams **(proposed, Q1)**.

`manifest.json` joins `SITE_FILES` in `html_model.py`, the names a scope folder cannot take. A scope
with that name is refused with today's message for such names.

### 3. The bodies

Each file is one HTML fragment, UTF-8: what `<main>` holds in the site, in one wrapper element
`<div class="okfreq-report">` that also carries the page's colour **(proposed, Q2)**.

- There is no doctype, `html`, `head`, `body`, `main`, `header`, `footer`, breadcrumb, `script`,
  `style` or `link` element. The `<h1>` of the page is in the body.
- The History and Search controls are not in the bodies. The host places them (section 6).
- Retired requirements are in the bodies, as in the site: hidden until History is on. They have no
  page of their own and History adds no page.
- The metro map is in the use case bodies as SVG. Play works with the delivered script.
- A use case with a diagram has exactly one `<pre class="mermaid">` in its body. Its text is the
  source given in the manifest, so a host can replace the element with the SVG it drew at build
  time. Left alone, it reads as text.
- Links between pages are relative and end in `index.html`, as in the site. They hold when the host
  keeps the tree at any address. No link depends on the report being at the root of the host.
- With JavaScript off, a body shows no Play button. Today this relies on a `noscript` style in the
  page's head, which a body does not have, so the rule moves into what is delivered.
- `html_pages.py` builds a page body once, and both outputs use it. The bodies are not a second
  version of the pages.

### 4. `manifest.json`

A new function builds the manifest from the model and the pages. Example, shortened; names and shape
are **(proposed, Q3)**, the information is decided:

```json
{
  "manifest_format": "okfreq-report-manifest",
  "format_version": 1,
  "generated_at": "2026-12-16T10:00:00+00:00",
  "generated_by": {"tool": "okfreq", "version": "0.20.0"},
  "title": "shop",
  "figures": {
    "active_requirements": {"StRS": 4, "SwRS": 11},
    "coverage_targets": 10,
    "implemented": 9,
    "tested": 8,
    "implemented_percent": 90.0,
    "tested_percent": 80.0
  },
  "assets": {
    "stylesheet": "viewer.css",
    "script": "viewer.js",
    "search_index": "search-index.js"
  },
  "scopes": [
    {"id": "payments", "title": "Payments", "description": "Taking a payment and refunding it.",
     "apart": false, "colour": "#1d4ed8", "path": "payments"}
  ],
  "pages": [
    {
      "path": "payments/StRS-PAY-001",
      "level": "use-case",
      "title": "Pay an order",
      "description": "A customer pays an order by card.",
      "scope": "payments",
      "colour": "#1d4ed8",
      "breadcrumb": [
        {"text": "Requirements", "target": ""},
        {"text": "Payments", "target": "payments"},
        {"text": "StRS-PAY-001", "target": null}
      ],
      "body": "payments/StRS-PAY-001/index.html",
      "diagram": "flowchart LR\n  customer --> pay"
    }
  ],
  "requirements": {
    "StRS-PAY-001": {"scope": "payments", "path": "payments/StRS-PAY-001", "active": true},
    "SwRS-PAY-009": {"scope": "payments", "path": null, "active": false}
  }
}
```

| Key | Meaning |
|---|---|
| `generated_at` | the date of the run, the same value the report's pages show |
| `figures` | counted as on the report's home page, from active requirements only; `active_requirements` has one entry per tier |
| `implemented_percent`, `tested_percent` | share of the coverage targets linked to code and to tests, rounded to one decimal; `null` when there is no target |
| `scopes` | every scope that has a page, in the order of the reports; `title` is the identifier and `description` is `null` when `config.yml` gives none |
| `pages` | every page, home page first |
| `path` | the page's folder, with `/`, relative to the folder of the manifest; `""` for the home page |
| `level` | `home`, `scope`, `use-case`, `behaviour`, or `other` for a requirement of another tier |
| `title`, `description` | the page's title and the description the site gives it, as plain text |
| `scope`, `colour` | the scope's identifier and its colour; `null` on the home page |
| `breadcrumb` | the site's breadcrumb, in order; `target` is the `path` of a page, `null` for the current page |
| `body` | the body file, relative to the folder of the manifest |
| `diagram` | the Mermaid source of a use case diagram, unescaped; absent when the page has none |
| `requirements` | every requirement of the bundle, active or not; `path` is `null` for a retired one, which has no page **(proposed, Q4)** |

- Text is plain text, never HTML: the host escapes it.
- The manifest holds no body, no owner e-mail and no absolute path.
- The figures can differ from the totals of the JSON report, which count differently (retired
  requirements, and 100 % when there is no target). The documentation says so.
- `manifest_schema()` describes the manifest as a JSON Schema, like `report_schema()` for the JSON
  report. It accepts unknown keys, since an addition keeps the number. It is published beside the
  frozen example (section 8) and is not written in the folder **(proposed, Q3)**.

### 5. Stylesheet and replaceable colours

Today `html_assets/viewer.css` styles `*`, `html`, `body`, `a`, `table`, `h1`, `main`, `footer`,
`:focus-visible` and short class names such as `.top`, `.box` and `.tag` anywhere in the page, and
puts its colours on `:root`.

- **No effect outside the report.** In the delivered `viewer.css`, every rule applies only inside an
  element with the class `okfreq-report`, print and reduced-motion rules included. It sets nothing
  on `:root`, `html` or `body`. The one condition allowed outside the wrapper is the state of
  `#history`. Keyframe and custom property names start with `okfreq-`.
- **Colours are settings** **(proposed, Q2)**. Each colour the report uses is a CSS custom property
  with the prefix `--okfreq-` (`--okfreq-bg`, `--okfreq-paper`, `--okfreq-ink`, `--okfreq-link`,
  and so on for today's tokens, fonts included). Colours written outside the tokens today (the red
  of a missing link and of a diagram that failed, the shadows) become settings too.
- A host replaces one by setting it on `.okfreq-report` in its own stylesheet, whatever the order in
  which the two stylesheets load, and without `!important`. A value can follow a theme button.
- **Scope colours** are settings too: one per position of the palette, `--okfreq-area-1` to
  `--okfreq-area-16`, and `--okfreq-area-apart`. The `colour` of the manifest is the default value
  **(proposed, Q2)**.
- The map, inline styles of the bodies and the Play dot use the same settings.
- `--html-site` uses the same rules for its bodies and keeps its own for its frame. Its pages look
  the same as before. `--html-single` has its own styles and does not change.

### 6. History and Search in the host's frame

The host places the controls and loads `viewer.css`, then `search-index.js` and `viewer.js` as
classic scripts, from the delivered folder. The documentation gives a complete page to copy, and
these names, which the format number covers:

| Name | What it is |
|---|---|
| `#history` | a checkbox; checked shows the retired requirements |
| `#search` | the search box, `hidden` at load |
| `#search-open`, `#search-close` | the buttons that open and close it |
| `#q`, `#results` | the search field and the element that receives the results |
| `search-index.js` | the search data; sets `window.SEARCH`, with links relative to the folder of `viewer.js` |
| `okfreq-history` | the `localStorage` key that keeps the state of History |
| `okfreq-report` | the class of the wrapper; on `#search` too, it gives the results the report's style |

- The History state is restored by `viewer.js`. Today an inline script of the site's page does it, so
  a host would lose the state at each page. The site may keep its inline script to avoid a flash.
- The style rule for History no longer needs the class `hist` or a `main` element.
- Every control is optional. Without `#history`, retired requirements stay hidden. Without the search
  elements, or with only some of them, there is no search and no script error.
- No body uses one of these ids.

### 7. The format numbers

The rule is written once in the documentation and holds for two contracts:

| Contract | Number | Covers |
|---|---|---|
| Embeddable report | `format_version` of `manifest.json`, starting at 1 | keys of the manifest, files and tree, the wrapper class, names of section 6, names of the colour settings, the `<pre class="mermaid">` rule |
| JSON report | `format_version` of the report, 3 today | the keys its JSON Schema describes **(proposed, Q5)** |

- An addition keeps the number: hosts ignore what they do not know. A removal or a rename raises it,
  and the release notes of that version say what went and what replaces it.
- The other classes and the markup inside the bodies are not part of the contract: a host does not
  style or parse them.
- A host that reads another number stops its build. The documentation gives the check and a message
  to copy: `okfreq report manifest: format 2 is not supported by this site (supported: 1).`
- The number of the JSON report stays 3: this change removes and renames nothing in it.
- The rule joins `.github/guidelines/product-maintenance.guidelines.md`, so a later change of these
  outputs is checked against it.

### 8. Frozen example of the manifest

`examples/okfreq-examples/dist/requirements-manifest.json` is the manifest of the example bundle,
checked in with its schema `requirements-manifest.schema.json` **(proposed, Q6)**. The example recipe
of the `justfile` writes both, with the fixed date and version it already gives the example reports.

The example holds a use case with a diagram and a retired requirement, so it shows every key. Where
the example bundle lacks one, it gains it. Hosts can use the file from the repository as soon as this
change is merged, before 0.20.0 is released.

### 9. Documentation, skills, scaffold, requirements, examples

- **Docs**: a new page `docs/source/reference/okfreq-report-formats.md`, in the reference index, is
  the one place for both contracts: manifest keys, files, hooks, colour settings, format numbers, the
  JSON report, and the page to copy. `docs/source/reference/okfreq-cli.md` (option, messages, HTML
  section), `docs/source/tutorials/okfreq-traceability.md` and
  `docs/source/explanation/project-feature-coverage.md` follow. `docs/spec/okf-rec.md` names the
  third output in its Report section.
- **Skills**: `skills/okfreq/references/operations.md` (option, folder, manifest, hooks, colours and
  format number, enough to embed the report without this repository) and
  `skills/okfreq-gardening/SKILL.md` where it lists the HTML outputs.
- **Scaffold**: the shipped guideline
  `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md` names the option beside
  the other two. Its installed copies are refreshed with `just refresh-requirements-guideline`, never
  edited.
- **This repository's requirements**: one new SwRS in scope `okfreq`, made with `okfreq new` and
  `proposed`, states the contract of `--html-chunks`. SwRS-OKFSCHEMA-OKFREQ-016 (HTML reports) and
  -004 (reports, the JSON format number) are amended where their text changes. Markers, generated
  fields, indexes and `requirements/tiers/log.md` follow.
- **Examples**: section 8, and `examples/okfreq-examples/showcase.py` writes the chunks, validates
  the manifest and checks that each body exists.
- `README.md` is reviewed; the change summary says why it changed or not. `CHANGELOG.md` is generated
  at release and is not edited here. The change summary gives the text the release notes need.

## Out of scope

- Studio's code. `studio-handoff.md` says what Studio may do after the release; its owner decides.
- Drawing Mermaid to SVG in okf-schema.
- A standalone web component, or a page template with placeholders.
- Scope titles, descriptions, order and "apart" in `config.yml`: the first change of the strategy.
- The white theme, the report inside Read the Docs, its light/dark colours and GitHub Pages: the
  third change. The default colours stay today's here.
- Social cards, redirects, and links to the host's own files.
- Releasing 0.20.0.

## Evidence

Shipped default against configured or replaced value, one line per case:

| Case | Expected |
|---|---|
| `--html-chunks` not given | JSON, Markdown and one-page reports have the content they had; the site's pages look and behave as before |
| Scopes not described in `config.yml` | `title` is the identifier, `description` is `null`, `apart` is `false` |
| Scopes described, one apart | titles, descriptions, order and `apart` in the manifest; titles in breadcrumbs |
| No colour replaced by the host | the report shows today's colours |
| Host sets `--okfreq-bg` and `--okfreq-area-1`, its stylesheet loaded before or after | the report uses the host's values in both orders |
| Host places no control, or only some | bodies read in full, retired entries hidden, no script error |
| Bundle with no diagram, or no coverage target | no `diagram` key; percentages are `null` |

Tests, each carrying its requirement marker:

1. `tests/test_okfreq_html_cli.py`: the option alone writes only the folder; with the other outputs;
   each message of section 1, word for word, with exit 1 and nothing written; a second run keeps a
   foreign file; an unreadable bundle writes nothing.
2. `tests/test_okfreq_html_report.py`, bodies: the same set of pages as the site; none of the
   elements section 3 excludes; one `<h1>`; none of the hook ids; every link resolves in the folder;
   retired entries present; titles holding `<b>` and quotes shown as text.
3. Same file, manifest: valid against `manifest_schema()`; each `body` exists and each body file is
   listed; each breadcrumb target is a page; `diagram` equals the text of the body's one
   `<pre class="mermaid">`; figures equal those of the home page; each requirement ID present with
   its scope, path and state, checked against the JSON report; no owner e-mail or absolute path.
4. The shipped `viewer.css` and `viewer.js` at the head under test, read from the package and not
   from a copy: every selector is confined as section 5 says; each documented setting exists, and no
   colour is written outside a setting; the ids the script reads are exactly those of the
   documentation page.
5. In a browser, on a small host page with its own header, table, links, heading and colours, served
   from a subfolder: the computed styles of the host's elements are the same with and without
   `viewer.css`; a replaced colour shows; History hides, shows and is kept on the next page; search
   opens, finds and follows a result; Play runs; the console has no error; with JavaScript off the
   body reads and no Play button shows. The Verifier runs this on the output of the command, and
   keeps the pictures. No picture shows a username or a home folder.
6. Compatibility guard: a checked-in list of the names of format 1 of the manifest and format 3 of
   the JSON report is compared with the live schemas. A name removed or renamed without raising the
   number fails the test; an added name passes. The list is the past contract, which no shipped file
   can hold; the schemas compared with it are the live ones.
7. `tests/test_shipped_files.py`: the checked-in example manifest and schema equal what the command
   writes from the example bundle at the head under test, the fixed date and version aside.
8. `tests/test_acceptance_okfreq.py`: from a bundle to a wrapped page, through the command: a short
   host build reads the manifest, wraps each body, and stops with its message when the number is 2.
9. `examples/okfreq-examples/showcase.py` runs. This repository's own report is written with
   `--html-chunks` and passes the checks of items 2 and 3.
10. The long gate `just preflight` is green, and the diffs it generates are reviewed.

## Questions for the Chief of Staff

- **Q1. Is `mermaid.min.js` delivered with the bodies?**
  A (recommended): no, as in the decided list of files. The host draws the diagrams from the source,
  as Studio does; the Read the Docs version must then draw them its own way.
  B: yes, when a diagram exists, with a small loader script. A host gets diagrams without work, but
  they need JavaScript, and the loader and its colours join the contract.
- **Q2. How are styles confined and colours replaced?**
  A (recommended): each body comes in a wrapper `<div class="okfreq-report">`; settings start with
  `--okfreq-`; scope colours are settings too, so a dark theme can lighten them.
  B: the same, but scope colours are fixed. Less to document, but the dark version of Read the Docs
  would show colours chosen for a light page.
- **Q3. Are the manifest's names and shape right, and where is its schema?**
  A (recommended): as in section 4, number starting at 1, with the schema published beside the frozen
  example. B: the same, with the schema also written in the folder at each run, as the JSON report
  does; this adds a file to the decided list.
- **Q4. What does the manifest say of a retired requirement?**
  A (recommended): its scope, `active: false` and `path: null`, because it has no page.
  B: `path` gives its scope's page, where History can show it. A host always has a link, but must not
  take it for the requirement's own page.
- **Q5. What does the JSON report's contract cover?**
  A (recommended): what its JSON Schema describes. The sections `marker_coverage` and `legacy`, which
  the schema does not describe, are documented as outside the contract. B: every key written today,
  those two included; the schema then describes them and they cannot go without a new number.
- **Q6. What is the frozen example, and who tells Studio?**
  A (recommended): the manifest and its schema, checked in with the example reports; the Chief of
  Staff gives Studio the link once this change is merged. B: the whole folder of the example, bodies
  included. Studio could try its build before the release, but each change of a page then changes
  many checked-in files.
