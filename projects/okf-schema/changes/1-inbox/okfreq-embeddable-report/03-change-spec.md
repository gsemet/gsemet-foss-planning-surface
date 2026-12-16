# okfreq: report pages another site can embed and restyle

Project: okf-schema. Destination: running batch batch-02. Release: 0.20.0.
Base: `origin/main` at `f9d4df9` or later, after `okfreq-a-description-per-scope-in-config`, whose
scope titles, descriptions, order and "apart" this change publishes.

## Goal

A site such as Markdown OKF Studio shows the okfreq requirements report inside its own frame and with
its own look, without redeveloping the map and the views. okfreq delivers the page bodies and a
JSON manifest that describes them; the host adds its head, header and footer, and can restyle
anything inside the bodies. The host can rely on what it receives, because a documented format number
tells it when something it uses has gone.

The host's owner gives this work to an agent. The delivered folder and the installed skill `okfreq`
are enough for that agent to finish the customisation alone.

Today `--html-site` writes whole pages only, and its stylesheet would restyle a host's page. Studio
therefore keeps its own copy of the model, the pages, the map and the script.

A project that does not use the new option sees the same reports as before.

## Decisions

From `02-answers.md`. All are made; section numbers point to "What changes".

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
11. **Diagrams (Q14, A).** The host draws them from the source. `mermaid.min.js` (5.8 MB) is not
    delivered with the bodies. A host that draws nothing shows the text. Sections 2 and 3.
12. **Scope colours (Q15, A).** Replaceable settings like the other colours, so that a host can
    lighten them on a dark page. Section 5.
13. **A scope's description (Q16, A).** The manifest gives both forms: `description`, the inline
    Markdown source, and `description_html`, converted and safe to insert as it is. Section 4.
14. **The `/` key (Q17, A).** It opens the search by default; a documented setting lets the host turn
    it off, and the button still opens the search. Sphinx uses `/` for its own search. `/` and Escape
    are documented and covered by the format number. Section 6.
15. **Title and description of a page (Q18, A).** The title alone (`Pay an order`), since `level` and
    the identifier are given beside it. The description is the user need for a use case and the
    `config.yml` description for a scope page: `null` when there is none, with no fallback to the home
    page's sentence. The breadcrumb is the site's and starts with `Areas`. Section 4.
16. **Retired requirement (Q19, A).** Its scope, `active: false` and `path: null`. Section 4.
17. **Contract of the JSON report (Q20, A).** It covers what its JSON Schema describes, once the
    schema also describes the keys a host needs: a requirement's title, description and lifecycle, and
    the scopes' configuration in `scan`. `marker_coverage` and `legacy` are documented as outside the
    contract. Section 7.
18. **Frozen example (Q21, A).** The manifest and its schema, checked in. The Chief of Staff gives
    Studio the link once this change is merged. Section 8.
19. **Names and shape (told to the user, no objection).** As in section 4, with the file name
    `manifest.json` and a format number starting at 1. The schema sits beside the example and is not
    written in the folder at each run.
20. **Everything can be customised (Q22).** Sections 5, 7 and 9.
    - The host may restyle anything inside the bodies: fonts, sizes, spacing, borders, corners,
      layout, hidden parts. This replaces the earlier rule that a host does not style the classes
      inside the bodies.
    - The class names of the bodies are part of the contract, each documented with what it marks.
    - A host's plain rule wins over the delivered stylesheet, without `!important`, whatever the load
      order. The host may leave `viewer.css` out and bring its own. No appearance is fixed in an
      inline style.
    - The host may transform the HTML of a body when it builds; what must stay for the script to work
      is documented.
    - The installed skill `okfreq` explains the customisation completely, so that an agent in another
      project does it alone, without this repository or its documentation site.
    - Target: Studio regenerates its present output exactly by customising the chunks only. That
      trial is Studio's, started by its owner. The evidence here is an agent that gets only the
      installed skill and a chunks folder (test 11).
21. **A host's general rule for bare elements (Q23, A).** Such a rule (`ul { margin: 0 }`, a reset on
    `*`) does not change the report; a host rule that names a class of the report wins. Known limit: a
    host rule on its own class or on a state, such as `.content h2` or `a:visited`, can still reach
    the report. The documentation and the skill say so and give the correction. Section 5.
22. **`!important` (Q24, A).** Two delivered rules keep it: the one that hides retired requirements
    while History is off, and the one that hides the closed search box. A host can do without them
    with its own stylesheet. Section 5.
23. **When Studio makes its trial (Q25, A).** After this change is merged and before 0.20.0 is
    released, against the merged, unreleased code. What Studio misses is corrected without a new
    format number. 0.20.0 waits for the result. The user starts the trial. Section 7.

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

The set of pages is exactly that of `--html-site` for the same bundle. Neither `mermaid.min.js` nor
the manifest's schema is written.

`manifest.json` joins `SITE_FILES` in `html_model.py`, the names a scope folder cannot take. A scope
with that name is refused with today's message for such names.

### 3. The bodies

Each file is one HTML fragment, UTF-8: what `<main>` holds in the site, in one wrapper element
`<div class="okfreq-report">` that also carries the class of the page's scope colour (section 5).

- There is no doctype, `html`, `head`, `body`, `main`, `header`, `footer`, breadcrumb, `script`,
  `style` or `link` element. The `<h1>` of the page is in the body.
- The History and Search controls are not in the bodies. The host places them (section 6).
- Retired requirements are in the bodies, as in the site: hidden until History is on. They have no
  page of their own and History adds no page.
- The metro map is in the use case bodies as SVG. Play works with the delivered script.
- A use case with a diagram has exactly one `<pre class="mermaid">` in its body. Its text is the
  source given in the manifest, so a host can replace the element with the SVG it drew at build
  time, or let a Mermaid script of its own draw it. Left alone, it reads as text.
- Links between pages are relative and end in `index.html`, as in the site. They hold when the host
  keeps the tree at any address. No link depends on the report being at the root of the host.
- Links to source and test files are absolute GitHub addresses at the built commit when `origin` is
  on GitHub, as in the site (`SourceLinks` in `html_model.py`). Otherwise the file name is plain text.
- With JavaScript off, a body shows no Play button, with or without `viewer.css`. Today this relies on
  a `noscript` style in the page's head, which a body does not have. The button is therefore `hidden`
  in the HTML, and `viewer.js` removes the attribute.
- The class names are those of today's pages. None is renamed, because Studio's stylesheet already
  uses the same names; new ones may be added.
- `html_pages.py` builds a page body once, and both outputs use it. The bodies are not a second
  version of the pages.

### 4. `manifest.json`

A new function builds the manifest from the model and the pages. Example, shortened:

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
    {
      "id": "payments",
      "title": "Payments",
      "description": "Taking a payment and *refunding* it.",
      "description_html": "Taking a payment and <em>refunding</em> it.",
      "apart": false,
      "colour": "#1d4ed8",
      "path": "payments"
    }
  ],
  "pages": [
    {
      "path": "payments",
      "level": "scope",
      "id": null,
      "title": "Payments",
      "description": "Taking a payment and refunding it.",
      "scope": "payments",
      "colour": "#1d4ed8",
      "breadcrumb": [
        {"text": "Areas", "target": ""},
        {"text": "Payments", "target": null}
      ],
      "body": "payments/index.html"
    },
    {
      "path": "payments/StRS-PAY-001",
      "level": "use-case",
      "id": "StRS-PAY-001",
      "title": "Pay an order",
      "description": "A customer pays an order by card.",
      "scope": "payments",
      "colour": "#1d4ed8",
      "breadcrumb": [
        {"text": "Areas", "target": ""},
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
| `scopes` | every scope that has a page, in the order of the reports; `title` is the identifier when `config.yml` gives none |
| `scopes[].description` | the inline Markdown source of `config.yml`; `null` when there is none |
| `scopes[].description_html` | the same, converted by the function the HTML reports use, safe to insert as it is; `null` when there is none |
| `pages` | every page, home page first |
| `path` | the page's folder, with `/`, relative to the folder of the manifest; `""` for the home page |
| `level` | `home`, `scope`, `use-case`, `behaviour`, or `other` for a requirement of another tier |
| `pages[].id` | the requirement's identifier; `null` on the home page and on a scope page, whose identifier is `scope` |
| `pages[].title` | the title alone, without level or identifier: the requirement's title, the scope's title, or `Requirements` for the home page |
| `pages[].description` | see the next table |
| `scope`, `colour` | the scope's identifier and its default colour; `null` on the home page |
| `breadcrumb` | the site's breadcrumb, in order, starting with `Areas`; `target` is the `path` of a page, `null` for the current page |
| `body` | the body file, relative to the folder of the manifest |
| `diagram` | the Mermaid source of a use case diagram, unescaped; absent when the page has none |
| `requirements` | every requirement of the bundle, active or not; a retired one has its scope, `active: false` and `path: null`, because it has no page |

| Page | `pages[].description` |
|---|---|
| Home | the sentence the site gives its home page today |
| Scope | the `config.yml` description, as plain text without its Markdown marks, as in the site's meta description; `null` when there is none, never the home page's sentence |
| Use case | the user need; as in the site today, the requirement's description when it has no user need |
| Behaviour, other tier | the requirement's description, as in the site |

- Two values are not plain text: `scopes[].description` is Markdown source and
  `scopes[].description_html` is HTML. Every other value is plain text and the host escapes it.
- The site's own page titles ("Use case StRS-PAY-001: Pay an order") do not change.
- The manifest holds no body, no owner e-mail and no absolute path.
- The figures can differ from the totals of the JSON report, which count differently (retired
  requirements, and 100 % when there is no target). The documentation says so.
- `manifest_schema()` describes the manifest as a JSON Schema, like `report_schema()` for the JSON
  report. It accepts unknown keys, since an addition keeps the number. It is published beside the
  frozen example (section 8).

### 5. Stylesheet and customisation

Today `html_assets/viewer.css` styles `*`, `html`, `body`, `a`, `table`, `h1`, `main`, `footer`,
`:focus-visible` and short class names such as `.top`, `.box` and `.tag` anywhere in the page, and
puts its colours on `:root`.

- **No effect outside the report.** In the delivered `viewer.css`, every rule applies only inside an
  element with the class `okfreq-report`, or to that element, print and reduced-motion rules
  included. It sets nothing on `:root`, `html` or `body`. The one condition allowed outside the
  wrapper is the state of `#history`. Keyframe and custom property names start with `okfreq-`.
- **Colours are settings.** Each colour the report uses is a CSS custom property with the prefix
  `--okfreq-` (`--okfreq-bg`, `--okfreq-paper`, `--okfreq-ink`, `--okfreq-link`, and so on for
  today's tokens, fonts included). Colours written outside the tokens today (the red of a missing
  link and of a diagram that failed, the shadows) become settings too.
- A host replaces one by setting it on `.okfreq-report` in its own stylesheet, whatever the order in
  which the two stylesheets load, and without `!important`. A value can follow a theme button.
- **Scope colours** are settings too: one per position of the palette, `--okfreq-area-1` to
  `--okfreq-area-16`, and `--okfreq-area-apart` for the scopes set apart. The `colour` of the
  manifest is the default value, not the host's.
- The map and the Play dot use the same settings.
- **A host's rule wins.** A host rule that names a class of the report, such as
  `.brow { padding: 0 }` or `.okfreq-report .brow { padding: 0 }`, wins over the delivered rules in
  both load orders, without `!important`. This includes the delivered rules for narrow screens, hover
  and print, and the settings on `.okfreq-report`. The two `!important` rules below are the only
  exception.
- **A host's general rule does not reach the report.** A rule for bare elements that is not written
  for the report (`ul { margin: 0 }`, `nav ul li a { … }`, a reset on `*`) changes nothing in it, in
  both load orders. This also holds for a property that today's `viewer.css` leaves unset
  (`h2 { font-style: italic }`) and for text properties inherited from the host's `body`
  (`line-height`, `letter-spacing`, `text-transform` and so on): the delivered stylesheet sets them.
- Both points together fix the specificity of the delivered rules: each weighs less than one class and
  more than a host's selector made of bare elements only (at least five of them). The rules that rely
  on specificity against each other today are put in order. Cascade layers (`@layer`) do not fit: a
  host's bare rule outside the layer would win. One form that works, tried in Chrome in both load
  orders: `:where(.okfreq-report .brow):not(x-o x-o x-o x-o x-o x-o)`, where `x-o` is an element
  name that exists nowhere. The Coder may choose another form that passes the tests.
- **Known limit.** A host rule on its own class, or on a state, such as `.content h2` or
  `a:visited`, weighs as much as a rule written for the report, so it can still reach it. No
  stylesheet that works in any load order avoids this. A host rule with `!important` reaches it too.
  The documentation and the skill say so and give the correction: the host repeats its selector with
  the report's class in it, with the value the report should have, as in
  `.content .okfreq-report h2 { … }` or `.okfreq-report a:visited { … }`.
- **`!important` in two rules only.** One hides the retired requirements while History is off; the
  other hides the closed search box. So `.brow { display: grid }` in a host does not show retired
  entries by accident. A host that wants neither rule leaves `viewer.css` out. Today's other uses
  (reduced motion, print, `noscript`) are rewritten without it.
- **No appearance in an inline style.** In the bodies and in what `viewer.js` sets, colours and
  visibility come from classes:
  - `area-1` to `area-16` and `area-apart` on the wrapper and on the colour swatches, for the scope;
  - `path-1` to `path-3` on the lines, the path names, the numbers, the badges and the Play dot, for
    the colour of a path of the map.
  - A value measured for one page, such as the map's minimum width, may stay inline, only as a custom
    property (`--okfreq-map-width`) that a rule of `viewer.css` uses, so a host rule still wins.
- **The host may leave `viewer.css` out.** The documentation lists what its own stylesheet must then
  do: hide `.retired` until `#history` is checked; show either `svg.metro` or `.metro-list` by width;
  respect `hidden`; keep `.hit` transparent in the map.
- **The host may transform a body's HTML when it builds**: wrap, move, remove or add elements, add
  classes, replace the diagram. For the script to work, these must stay, and the documentation lists
  them with what each serves:
  - `svg.metro`; in it `.tr` with its `data-paths`, `.hit`, `.st` with its first `circle`, and the
    `data-step-N` attributes;
  - `data-play` on the Play buttons;
  - the class `.retired`, for History;
  - the names of section 6, once per page at most;
  - the links and the tree, or links the host rewrites itself.
- The documentation says one limit: the text of the map is wrapped for the default font sizes, so a
  much larger font in the map can overflow.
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
| `/` | opens the search, except while the reader types in a field |
| Escape | closes the search |
| `data-okfreq-slash="off"` on `#search` | turns the `/` key off: the script ignores it and the host's own use of `/` works; the button and Escape work as before |
| `search-index.js` | the search data; sets `window.SEARCH`, with links relative to the folder of `viewer.js` |
| `okfreq-history` | the `localStorage` key that keeps the state of History |
| `okfreq-report` | the class of the wrapper; on `#search` too, it gives the results the report's style |

- The History state is restored by `viewer.js`. Today an inline script of the site's page does it, so
  a host would lose the state at each page. The site may keep its inline script to avoid a flash.
- The style rule for History no longer needs the class `hist` or a `main` element.
- Every control is optional. Without `#history`, retired requirements stay hidden. Without the search
  elements, or with only some of them, there is no search, `/` is left to the host, and there is no
  script error.
- No body uses one of these ids.
- The `/` key stays on in `--html-site`.

### 7. The format numbers

The rule is written once in the documentation and holds for two contracts:

| Contract | Number | Covers |
|---|---|---|
| Embeddable report | `format_version` of `manifest.json`, starting at 1 | keys of the manifest, files and tree, the wrapper class, the class names of the bodies, the elements and attributes the script needs (section 5), names, keys and setting of section 6, names of the colour settings, the `<pre class="mermaid">` rule |
| JSON report | `format_version` of the report, 3 today | what its JSON Schema describes |

- An addition keeps the number: hosts ignore what they do not know. A removal or a rename raises it,
  and the release notes of that version say what went and what replaces it.
- Format 1 of the embeddable report binds from the release of 0.20.0. Between the merge of this change
  and that release, Studio makes its trial on the merged code; a correction it calls for keeps the
  number 1, and changes the list of test 6, the frozen example, the documentation and the skill
  together.
- Each class a body can contain is documented with what it marks, classes without a style of their
  own included. The classes of the site's frame (`top`, `crumbs`, `hist` and so on) are not in the
  bodies and not in the contract.
- How the elements are nested, the tag that carries a class and the default values of the stylesheet
  are outside the contract, except what section 5 lists for the script. The documentation advises
  selecting by class.
- A host that reads another number stops its build. The documentation gives the check and a message
  to copy: `okfreq report manifest: format 2 is not supported by this site (supported: 1).`
- **JSON report.** `report_schema()` in `core.py` says only "object" today for `frontmatter` and
  `scan`. It gains descriptions of keys the report already writes:
  - in a requirement's `frontmatter`: `title`, `description` and the lifecycle. The lifecycle key is
    `req_lifecycle` by default; a project can rename it with `lifecycle.field` in `config.yml`, so the
    schema describes the default name without requiring it, and the documentation says this;
  - in `scan`: `source_and_test_directories`, the scopes as configured, with the `title`,
    `description` and `apart` of the first change.
- `marker_coverage` and `legacy` are documented as outside the contract: the report still writes them
  and they can change without a new number.
- The number of the JSON report stays 3: this change removes and renames nothing in it.
- The rule joins `.github/guidelines/product-maintenance.guidelines.md`, so a later change of these
  outputs is checked against it.

### 8. Frozen example of the manifest

Two files are checked in, in `examples/okfreq-examples/dist/`:

- `requirements-manifest.json`, the manifest of the example bundle as the command writes it, with the
  fixed date and version the recipe already gives the example reports;
- `requirements-manifest.schema.json`, written by the recipe from `manifest_schema()`, since the
  command does not write it.

The recipe `refresh-okfreq-examples` of the `justfile` deletes and recreates the example bundle, and
`just preflight` runs it. Anything added by hand to the bundle would be lost, so the recipe itself:

- adds a `### Use case diagram` section with a small Mermaid diagram to StRS-CORE-001;
- creates a third behaviour, SwRS-CORE-003, with `okfreq new swrs`, fills its scenarios like the two
  others, gives it the fixed UUID `00000000-0000-4000-8000-000000000004`, then retires it with
  `okfreq supersede SwRS-CORE-003 SwRS-CORE-001 --yes`. (`okfreq retire` would not do: it deletes the
  file.) No test or source marker names it;
- keeps the title and description the first change gives the scope `Core`, with at least one Markdown
  mark in the description (added if it has none), so that its two forms differ;
- writes the chunks to a temporary folder and keeps only the manifest from it.

The example then shows every key. The reports in `dist/` are regenerated and change: the JSON and
Markdown reports count the retired behaviour, so their coverage goes down (2 of 3 behaviours, and the
use case is "missing"), while the manifest, which counts active requirements only, gives 100 %. This
is today's behaviour of the JSON report, not a fault to fix here. `examples/okfreq-examples/README.md`
says why.

Hosts can use the two files from the repository as soon as this change is merged, before 0.20.0 is
released. The Chief of Staff then gives Studio the link. Only a correction from Studio's trial
(section 7) may still change what the files promise before the release.

### 9. Documentation, skills, scaffold, requirements, examples

- **Docs**: a new page `docs/source/reference/okfreq-report-formats.md`, in the reference index, is
  the documentation's one place for both contracts: manifest keys, files, hooks, keys and the `/`
  setting, colour settings, class names, customisation (section 5), format numbers, diagrams, the
  JSON report and what is outside its contract, and the page to copy. `docs/source/reference/okfreq-cli.md` (option, messages, HTML section),
  `docs/source/tutorials/okfreq-traceability.md` and
  `docs/source/explanation/project-feature-coverage.md` follow. `docs/spec/okf-rec.md` names the
  third output in its Report section.
- **Skills**: a new reference `skills/okfreq/references/embedding.md`, shipped and installed with the
  skill. An agent in another project embeds and customises the report with the command, the folder and
  this file only; it sends the reader neither to this repository nor to the documentation site. It
  holds:
  - the steps, from the command to the published pages, with the page to copy and the check of the
    format number;
  - every name: manifest keys, files, classes with what each marks, colour settings, hooks, and what
    must stay for the script;
  - recipes: colours; fonts; the layout of a block; hiding a part; the host's own stylesheet instead
    of `viewer.css`; dark mode; diagrams; wrapping the bodies in a frame. The layout recipe says that
    a host rule also wins on narrow screens, so it goes in the host's own width condition;
  - the known limit of section 5 with its correction, and the two rules that keep `!important`;
  - how to check the result: pages compared with the manifest, links, History, Search, Play, diagrams,
    a narrow screen, dark mode, the browser's console.
- `skills/okfreq/SKILL.md` leads to it from its description, its intent table and its table of
  references. `skills/okfreq/references/operations.md` gives the option and points to it.
  `skills/okfreq-gardening/SKILL.md` follows where it lists the HTML outputs. The names are in the
  skill and in the documentation page; test 4 keeps both equal to the code.
- **Scaffold**: the shipped guideline
  `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md` names the option beside
  the other two. Its installed copies are refreshed with `just refresh-requirements-guideline`, never
  edited.
- **This repository's requirements**: two new SwRS in scope `okfreq`, made with `okfreq new` and
  `proposed`: one states the contract of `--html-chunks`, the other what a host can customise. SwRS-OKFSCHEMA-OKFREQ-016 (HTML reports) and
  -004 (reports, the JSON format number) are amended where their text changes. Markers, generated
  fields, indexes and `requirements/tiers/log.md` follow.
- **Examples**: section 8, and `examples/okfreq-examples/showcase.py` writes the chunks, validates
  the manifest and checks that each body exists.
- `README.md` is reviewed; the change summary says why it changed or not. `CHANGELOG.md` is generated
  by `just changelog`, which `just preflight` runs, and is never edited by hand. The change summary
  gives the text the release notes need.

## Out of scope

- Studio's code. `studio-handoff.md` says what Studio may do, first as a trial and then after the
  release; its owner decides.
- The trial in which Studio regenerates its present output from the chunks. The user starts it after
  the merge and before 0.20.0 is released. It is not evidence of this change, and its corrections
  are separate work.
- Drawing Mermaid to SVG in okf-schema, or delivering the Mermaid library with the bodies.
- A standalone web component, or a page template with placeholders.
- Scope titles, descriptions, order and "apart" in `config.yml`: the first change of the strategy.
- The white theme, the report inside Read the Docs, its light/dark colours and GitHub Pages: the
  third change. The default colours stay today's here.
- How the JSON and Markdown reports count retired requirements.
- Social cards, redirects, and links to the host's own files.
- Releasing 0.20.0, which waits for the result of that trial.

## Evidence

Shipped default against configured or replaced value, one line per case:

| Case | Expected |
|---|---|
| `--html-chunks` not given | JSON, Markdown and one-page reports have the content they had; the site's pages look and behave as before |
| Scopes not described in `config.yml` | `title` is the identifier; `description`, `description_html` and the scope page's `description` are `null`; `apart` is `false` |
| Scopes described, one apart | titles, both forms of the description, order and `apart` in the manifest; titles in breadcrumbs |
| A description holding `<script>` or `<b>` | `description` keeps the source; `description_html` shows it as text |
| No colour replaced by the host | the report shows today's colours |
| Host sets `--okfreq-bg` and `--okfreq-area-1`, its stylesheet loaded before or after | the report uses the host's values in both orders |
| Host adds a plain rule on a class, its stylesheet loaded before or after | the host's rule wins in both orders, on a wide and a narrow screen and in print |
| Host has a reset on `*`, rules on `ul`, `a`, `h2` and `html body ul li a`, and text properties on `body`, its stylesheet loaded before or after | the report has the same computed styles as without them, in both orders |
| Host has `.content h2` or `a:visited`, then adds the documented correction | the correction gives the report the value it names, in both orders |
| Host gives `.brow` a `display` while History is off | retired entries stay hidden |
| Host gives `.search` a `display` while the search box is closed | the box stays hidden |
| Host hides a part by its class | the part is gone; the script runs without error |
| Host leaves `viewer.css` out and brings the rules section 5 lists | no delivered appearance is left; History, Search and Play work |
| Host wraps and moves elements of a body and keeps what section 5 lists | History, Search and Play work |
| Host places no control, or only some | bodies read in full, retired entries hidden, no script error |
| `/` pressed, setting absent | the search opens |
| `/` pressed, `data-okfreq-slash="off"` | the search stays closed and the host's own `/` handler runs; the button opens the search and Escape closes it |
| Host draws no diagram | the diagram's source reads as text |
| `origin` on GitHub | links to files are absolute GitHub addresses at the built commit |
| No `origin`, or not on GitHub | file names are plain text |
| Bundle with no diagram, or no coverage target | no `diagram` key; percentages are `null` |
| Lifecycle key renamed in `config.yml` | the JSON report still validates against its schema |

Order: `just refresh-okfreq-examples` runs first, then the evidence is checked on what it left. In
`just preflight` the tests run before the examples are refreshed, so the recipe is run and its diff
kept before the long gate. A second run of the recipe leaves no diff.

Tests, each carrying its requirement marker:

1. `tests/test_okfreq_html_cli.py`: the option alone writes only the folder; with the other outputs;
   each message of section 1, word for word, with exit 1 and nothing written; a second run keeps a
   foreign file; an unreadable bundle writes nothing; the folder holds no `mermaid.min.js` and no
   schema.
2. `tests/test_okfreq_html_report.py`, bodies: the same set of pages as the site; none of the
   elements section 3 excludes; one `<h1>`; none of the hook ids; every link between pages resolves
   in the folder; links to files are absolute with a GitHub `origin` and plain text without; retired
   entries present; titles holding `<b>` and quotes shown as text.
3. Same file, manifest: valid against `manifest_schema()`; each `body` exists and each body file is
   listed; each breadcrumb starts with `Areas` and each target is a page; title, identifier and
   description per level as in section 4, `null` included; `diagram` equals the text of the body's
   one `<pre class="mermaid">`; figures equal those of the home page; each requirement ID present
   with its scope, path and state, checked against the JSON report; no owner e-mail or absolute path.
4. The shipped `viewer.css` and `viewer.js` at the head under test, read from the package and not
   from a copy: every selector is confined as section 5 says; each documented setting exists, and no
   colour is written outside a setting; `!important` is in the two rules of section 5 and nowhere
   else; every other rule has the specificity section 5 gives; no body and no
   line of `viewer.js` sets an inline style other than a measured custom property. The classes,
   settings, ids, script attributes and the attribute that turns `/` off are exactly those of the
   documentation page and of the shipped `embedding.md`. The classes are collected from the bodies of
   bundles that show every part (map, badges, diagram, retired entry, scope set apart, empty states).
   `tests/test_skill_resources.py` lists the new reference.
5. In a browser, on a small host page with its own header, table, links, heading and colours, served
   from a subfolder: the computed styles of the host's elements are the same with and without
   `viewer.css`; a replaced colour shows, a scope colour included; History hides, shows and is kept
   on the next page; search opens by the button and by `/`, finds, follows a result and closes with
   Escape; `/` turned off as in the table above; Play runs; the console has no error; with JavaScript
   off the body reads and no Play button shows. The customisation rows of the table are run there
   too. The pages of `--html-site`, before and after the change, have the same computed styles on a
   wide and a narrow screen. The Verifier runs this on the output of the command, and keeps the
   pictures. No picture shows a username or a home folder.
6. Compatibility guard: a checked-in list of the names of format 1 of the embeddable report (manifest
   keys, classes, settings, ids, script attributes) and of format 3 of the JSON report, the keys
   section 7 adds to its schema included, is compared with the live schemas, bodies, stylesheet and
   script. A name removed or renamed without raising the number fails the test; an added name passes.
   The list is the past contract, which no shipped file can hold; what is compared with it is live.
   A correction from Studio's trial, before 0.20.0 is released, edits the list in the same commit.
   It includes every class that the bodies have at the base commit. The JSON report of the example validates against `report_schema()`.
7. `tests/test_shipped_files.py`, on the two checked-in files of section 8 at the head under test:
   the manifest equals what the command writes from the example bundle, the date and version aside;
   the schema equals `manifest_schema()`; the manifest holds a diagram, a retired requirement and a
   scope with both forms of its description.
8. `tests/test_acceptance_okfreq.py`: from a bundle to a wrapped page, through the command: a short
   host build reads the manifest, wraps each body, and stops with its message when the number is 2.
9. `examples/okfreq-examples/showcase.py` runs. This repository's own report is written with
   `--html-chunks` and passes the checks of items 2 and 3.
10. The long gate `just preflight` is green, and the diffs it generates are reviewed.
11. **An agent alone.** A new agent, on a model of the project's list, works in a folder outside this
    repository. It gets only the skill as `okfreq install-skills` installs it, the chunks folder of
    the example bundle, the `okfreq` command and the request below. It has neither this repository,
    the documentation site nor this specification. The Driver starts it, since the Verifier starts no
    agent.
    - Request: a small site with its own header and footer around every page; a serif font; a dark
      background with lighter scope colours, and a light version behind a button; the list of
      behaviours laid out in two columns on a wide screen and one on a narrow one; the links to test
      files hidden; square corners; the diagram drawn; the `/` key left to the site; History and
      Search placed in its header.
    - Pass: the Verifier checks each point in a browser by computed style or by behaviour, every page
      of the manifest is there, no link is broken, the console has no error, the host's stylesheet
      has no `!important`, and the delivered files are unchanged.
    - If the agent asks for something or fails a point, the skill or the chunks are corrected and
      another new agent starts from nothing. The request, the agent's result and the pictures are kept
      as evidence in the CR's folder.

## Questions for the Chief of Staff

None. `02-answers.md` (21 to 23) settled the last ones.
