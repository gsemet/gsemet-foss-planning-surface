# okfreq: white theme, and our report published in two forms

Project: okf-schema. Destination: running batch batch-02. Release: 0.20.0.
Base: `origin/main` at `f9d4df9` or later, after `okfreq-embeddable-report` (short: "the embeddable
report"), which itself follows `okfreq-a-description-per-scope-in-config`.

## Goal

Anyone can read okf-schema's own requirements report online, and see how simply it fits in another
site. The reports okfreq writes are white by default.

- **Built-in theme**: close to Markdown OKF Studio's look, on a white background, without the cream.
  It has no dark mode.
- **Inside Read the Docs**: the report in the documentation's theme, following its light/dark button,
  built from the embeddable pages as any other host would.
- **On GitHub Pages**: the plain site with the built-in theme, at its own address, updated at each
  merge into `main`.

## Decisions

From `02-answers.md`. All are made; section numbers point to "What changes".

1. **Two publications (studio-share-Q3).** One inside Read the Docs, in the documentation's theme, to
   show the simple integration. One plain, with the built-in theme, close to Studio's look but on a
   white background, without the cream. Sections 1 to 3.
2. **Plain site (studio-share-Q5, B).** GitHub Pages, at its own address. Section 3.
3. **Dark mode (studio-share-Q6, A).** The Read the Docs version follows the light/dark button. The
   plain site stays white. Sections 1 and 2.
4. **Version (studio-share-Q8).** 0.20.0 is held to include this work.
5. **Update (studio-share-Q9, B).** GitHub Pages is updated at each merge into `main`. It may show
   requirements that are not in a released version yet. Section 3.
6. **Sources (studio-share-Q12).** Read the Docs is built from
   `okfreq generate-report --html-chunks <dir>`, as the real example of a host. GitHub Pages uses
   `--html-site`. Sections 2 and 3.
7. **Grilled enough (studio-share-Q13, A).** Specified for the running batch.
8. **White values (publish-report-Q1, A).** White page, very light grey cards: the table of section 1.
9. **Counts beside headings (publish-report-Q2, A).** The readable secondary grey `#595959`. The pale
   grey stays for lines and separators, which the 4.5:1 text check does not cover. Section 1.
10. **One-page report (publish-report-Q3, A).** `--html-single` is white too: one look everywhere.
    Section 1.
11. **Place in Read the Docs (publish-report-Q4, A).** `/requirements-report/`, one entry in Reference
    and a card on the home page. Its pages are outside the sidebar tree and the documentation's
    search; the report has its own search. Section 2.
12. **Gate of GitHub Pages (publish-report-Q5, A).** The Linux `preflight` job must be green.
    Section 3.
13. **Turning GitHub Pages on (publish-report-Q6, A).** The user does it, Settings > Pages > Source
    "GitHub Actions", just before the merge. The Chief of Staff reminds the user before the merge and
    checks `has_pages`. Section 3.
14. **A diagram in one of our own requirements (publish-report-Q7, A).** Not here; the example bundle
    proves the drawing.
15. **A known limit (told to the user, no objection).** With the button on "auto", a diagram already
    drawn stays light when the computer turns dark, until the page is reloaded.
    `sphinxcontrib-mermaid` 2.0.2 watches `class`, `style` and `data-theme`, not the system.

Decided in the embeddable report, and binding here:

16. **Diagrams (studio-share-Q14).** The page bodies come without the Mermaid script. Read the Docs
    draws the diagrams with the documentation's own tool, `sphinxcontrib.mermaid`, already in
    `docs/source/conf.py`. Section 2.
17. **Scope colours (studio-share-Q15).** They are replaceable, and the dark version of Read the Docs
    lightens them. Section 2.
18. **The `/` key (studio-share-Q17).** Read the Docs turns the report's `/` key off, since Sphinx
    uses it for its own search. The button opens the report's search. Section 2.
19. **Everything can be restyled (studio-share-Q22).** A host may restyle anything in the bodies, the
    class names are part of the contract, and a host's plain rule wins over the delivered stylesheet.
    The Read the Docs version is the example of this and uses only documented names. Section 2.
20. **Rules for bare elements (studio-share-Q23).** A host's rules for bare elements, such as Furo's
    on `h1`, `h2`, `a`, `code` and `table`, do not change the report. Furo's rules with a class or a
    state, such as `a:visited` and `a:hover`, still reach it: the Read the Docs stylesheet corrects
    those with rules on the report's classes. Section 2.
21. **Studio's trial (studio-share-Q25).** Studio makes its trial after the merge and before 0.20.0 is
    released; the release waits for it. This change neither runs nor waits for the trial.
22. **Retired requirements.** Their fade (70 %, secondary text about 3.4:1) stays out of scope.

## What this change receives

From the embeddable report. Its documentation page `docs/source/reference/okfreq-report-formats.md`,
as merged, is the authority on names; where this list differs, that page is right.

- `--html-chunks DIR` writes `manifest.json`, one body per page (`index.html`,
  `<scope>/index.html`, `<scope>/<ID>/index.html`), `viewer.css`, `viewer.js` and `search-index.js`.
  It never deletes a file, so the host takes its list of pages from the manifest.
- A body is one fragment in `<div class="okfreq-report">`, with the page's `<h1>`. Its links to other
  pages are relative and end in `index.html`. A diagram is one `<pre class="mermaid">`.
- The manifest gives each page's `path`, `title`, `description`, `breadcrumb` and `body`, the
  `assets`, and `format_version` (1). Page values are plain text and the host escapes them.
- Colours and fonts are settings named `--okfreq-…`, replaced by setting them on `.okfreq-report`.
  Scope colours are `--okfreq-area-1` to `--okfreq-area-16` and `--okfreq-area-apart`.
- The class names of the bodies are documented, each with what it marks. A host's plain rule on one of
  these classes wins over `viewer.css` without `!important`, whatever the order in which the two load.
- A host's rule for bare elements does not change the report. A host's rule with a class or a state is
  as strong as a rule on a report class and can still reach it; the host corrects it with a rule on the
  report's class.
- The host places the controls `#history`, `#search`, `#search-open`, `#search-close`, `#q` and
  `#results`. `data-okfreq-slash="off"` on `#search` turns the `/` key off. The class `okfreq-report`
  on `#search` gives the results the report's style.

## What changes

### 1. White built-in theme

The default values change in `src/okf_schema/okfreq/html_assets/viewer.css`, and wherever the
embeddable report has put the rules of the site's own frame (page background, top bar, search box):
the frame is white like the bodies.

| Colour setting | Today | White theme |
|---|---|---|
| `bg` (page, top bar) | `#f5f1e8` | `#ffffff` |
| `paper` (cards, map, search box) | `#fbf8f1` | `#fafafa` |
| `code-bg` | `#ede6da` | `#f2f2f2` |
| `quote-bg` | `#efe9dd` | `#f5f5f5` |
| `line` | `#d6cdbd` | `#d9d9d9` |
| `faint` (pale lines and separators) | `#cfc5b2` | `#cccccc` |
| `soft` (secondary text) | `#5e5850` | `#595959` |
| `alt` (optional steps of the map) | `#a89d89` | `#8c8c8c` |

- The counts beside headings (`h2 small`) use `soft` instead of `faint`. After this, `faint` colours
  no text to read, only lines, borders and the separators of the breadcrumb.
- Text (`#2b2a27`), links (`#a14e32`), focus, path colours, scenario colours, fonts, spacing and the
  16 scope colours stay. They are what makes the site look like Studio's.
- The Mermaid theme of the site, `MERMAID_THEME` in `html_pages.py`, follows: `#fffdf8` becomes
  `#ffffff`, `#faf7f0` becomes `#fafafa`, `#f4f0e6` becomes `#f5f5f5`, `#d9d3c4` becomes `#d9d9d9`
  and `#6e6a60` becomes `#595959`.
- The one-page report has its own colours in `html_single.py`: `--bg` becomes `#ffffff`, `--paper`
  `#fafafa`, `--line` `#d9d9d9`, `--soft` `#595959`, the literal `#f1ecdd` `#f2f2f2` and the literal
  `#f6f2e6` `#f5f5f5`.
- The header comment of `viewer.css` no longer says "Cream palette".
- The site stays white when the reader's system is dark: `color-scheme: light` stays in its frame.
- No option brings the cream back in `--html-site` or `--html-single`. A host of `--html-chunks` sets
  its own colours, which is how Studio keeps its cream.
- No setting, class, file or manifest key is added, removed or renamed, so both format numbers stay.

### 2. The report inside Read the Docs

**The host extension.** A new local Sphinx extension, `docs/source/_ext/okfreq_report.py`, loaded by
`docs/source/conf.py`. It is the example other sites can read, so it uses only the documented
contract: the command, the manifest and the names above. It does not import okfreq's internals.
For an HTML build it:

1. runs `okfreq generate-report <bundle> --html-chunks <folder>` from the environment that runs
   Sphinx. The bundle is a configuration value, `okfreq_report_bundle`, whose value in `conf.py` is
   this repository's `requirements`. The folder is under the build output, which Git ignores
   (`docs/_build/`); nothing is written in `docs/source`;
2. reads `manifest.json` and stops the build when the format is unknown, with
   `okfreq report manifest: format 2 is not supported by this site (supported: 1).` (the first number
   is the one read). A failing command also stops the build and shows its error. Both stop it on Read
   the Docs too, where warnings do not;
3. gives Sphinx one page per entry of the manifest, through its `html-collect-pages` event, at
   `requirements-report/<path>/index.html`, so the tree and its links are kept. The home page of the
   report is `requirements-report/index.html`;
4. copies the three assets named by the manifest to `requirements-report/`. They are loaded by the
   report's pages only, not by the rest of the documentation.

**The frame.** A template `docs/source/_templates/okfreq-report.html` extends Furo's `page.html`.
Above the body it shows the manifest's breadcrumb, the History checkbox and the Search button, with
the names of the contract. The page title comes from the manifest, escaped. `#search` carries
`data-okfreq-slash="off"`: `/` keeps opening the documentation's search, and the button opens the
report's. It also has the class `okfreq-report`, so its results look like the report.

**The look.** A stylesheet `docs/source/_static/okfreq-report.css`, loaded by the report's pages only.
Every name it uses, setting or class, is in `okfreq-report-formats.md`, and it uses no `!important`:

- background, surfaces, text, secondary text, lines, links, code and fonts take the matching Furo
  variables (`--color-background-primary`, `--color-foreground-primary`, `--color-brand-content`,
  `--font-stack` and so on), set on `.okfreq-report`, so they follow the button by themselves;
- in dark, the scope colours, "apart", the path and scenario colours and the missing-link red take
  lighter values, and text placed on them stays readable. The dark values apply in both cases Furo
  has: `body[data-theme="dark"]`, and `body[data-theme="auto"]` when the system prefers dark;
- contrast in both modes: at least 4.5:1 for text, 3:1 for the lines and marks of the map;
- plain rules on documented class names where a colour or font setting is not enough to fit the
  documentation;
- rules on the report's classes that correct the theme's rules with a class or a state. Furo's rules
  for bare elements (`h1`, `h2`, `a`, `code`, `table`) do not change the report and need no correction.
  Read in the styles of Furo 2025.12.19 and Sphinx 9.1.0, these can reach it:
  - Furo's `a:visited`, `a:hover` and `a:visited:hover`, which set the colour and the underline colour
    of links. A link of the report, the search results included, keeps the report's colours when it is
    visited or under the pointer;
  - the margins that Furo and Sphinx's `basic.css` set on the first and last child of a list item or a
    table cell (`ul li>p:first-child`, `td > :first-child` and so on), corrected only where they move
    something in the report.

  The list is what was found by reading; the browser check of item 7 decides what needs a correction.

The rules are few and each has a short comment, since the file is read as an example.

**Diagrams.** `sphinxcontrib.mermaid` draws every `.mermaid` element of a page and draws it again when
the button changes the theme. The extension adds no Mermaid code of its own.

**The entry page.** A new page `docs/source/reference/requirements-report.md`, in the Reference index,
says what the report is, links to both publications, and explains in a few lines how the embedding is
done, with links to the extension, the template, the stylesheet and `okfreq-report-formats.md`.
`docs/source/index.md` gets a card to it. The link to `requirements-report/index.html` is written as
raw HTML: Sphinx does not know pages made this way, and a Markdown link to one is a warning, which
`just docs` treats as an error.

Known limits, stated on the entry page or in the change summary:

- the report's pages are not in the documentation's sidebar tree or its search; the report has its
  own breadcrumb and search;
- decision 15: with the button on "auto", a diagram already drawn changes only at the next load;
- the diagram script comes from the CDN `sphinxcontrib.mermaid` already uses. It is loaded on every
  page of the report, with a diagram or not, because the tool cannot see inside these pages;
- `/en/latest/` shows the report as soon as this change is merged; `/en/stable/` shows it from 0.20.0.

`.readthedocs.yaml` does not change: its `uv sync` installs the project, so the command is there.

### 3. The plain site on GitHub Pages

A new job `publish-requirements-site` in `.github/workflows/ci.yml`:

- it runs only on a push to `main`, with the same condition as `tag-release`;
- `needs: [preflight]`, the Linux job, in both its Python versions. It does not wait for
  `cross-platform`. `tag-release` does not depend on it, so a failed publication never holds a
  release;
- steps: check out `github.sha`, set up Python 3.13 and uv as `preflight` does, `uv sync --all-groups`,
  `uv run --no-sync -- okfreq generate-report requirements --html-site dist/requirements-site`, then
  `actions/upload-pages-artifact` on that folder and `actions/deploy-pages`, pinned as in Studio's
  `pages.yml`: `fc324d3547104276b827a68afc52ff2a11cc49c9` (v5.0.0) and
  `d6db90164ac5ed86f2b6aed7e0febac5b3c0c03e` (v4);
- its permissions are its own: `contents: read`, `pages: write`, `id-token: write`. Environment
  `github-pages`, with the deployed address;
- a concurrency group for Pages, without cancelling a deployment in progress; a time limit of 15
  minutes.

The address is `https://gsemet.github.io/okf-schema/`. The site works from this subfolder because all
its links between pages are relative.

**Job environment.** A fresh `ubuntu-latest` machine. Compared with a local checkout: no `dist/`, no
`.venv`, no uv cache to rely on, one commit of history and no tags, no personal credentials, and an
`origin` in HTTPS form. It needs the network for PyPI and for GitHub's Pages service. The only
credential is the job's own identity token; no secret is added.

**Repository setting.** GitHub Pages is off today (`has_pages: false`, read on 2026-12-16). With it
off, the first deployment fails and `main` shows red. The user sets Settings > Pages > Source to
"GitHub Actions" just before the merge; the Chief of Staff reminds the user and reads `has_pages`
before merging. No agent changes this setting.

### 4. Tooling, documentation, skills, requirements, examples

- **`justfile`**: `docs/source/_ext/okfreq_report.py` joins the recipes `style`, `style-check`, `lint`
  and `typecheck` (both `ty` and `mypy`), next to the paths they check today.
- **Docs**: the entry page above; `reference/okfreq-cli.md` (white look of the HTML reports);
  `reference/okfreq-report-formats.md` (default colours, and the link to the real example);
  `tutorials/okfreq-traceability.md` where it describes the HTML reports;
  `explanation/project-feature-coverage.md`.
- **README.md** links to both publications, the Read the Docs one at
  `https://okf-schema.readthedocs.io/en/latest/requirements-report/index.html` so that it works before
  0.20.0. **CONTRIBUTING.md** says that a merge into `main` updates the public site.
- **Skills**: `skills/okfreq/references/operations.md` gives the default look and the default values a
  host replaces, in step with what the embeddable report wrote there.
  `skills/okfreq-gardening/SKILL.md` is reviewed.
- **Scaffold** (`src/okf_schema/data/`): no change expected, it states no colour. The change summary
  says so.
- **Requirements**: SwRS-OKFSCHEMA-OKFREQ-016 (HTML reports) gains the white, light-only default and
  its scenario. All 37 requirements are `proposed` and none is approved, so no new approval is needed.
  Markers, generated fields, indexes and `requirements/tiers/log.md` follow. The two publications are
  this project's own sites, not behaviour of the tool: no requirement is written for them. New test
  files join the scopes of `requirements/config.yml` when they carry markers.
- **Examples**: `examples/okfreq-examples/showcase.py` and the checked-in files are run again. No
  change is expected in the frozen manifest, since scope colours stay.
- **Release notes**: `CHANGELOG.md` is generated and not edited here. The HTML reports are in no
  released version (latest tag v0.19.0), so the change summary gives a text that presents them as new,
  white, with the two public addresses. It does not mention the cream.

## Out of scope

- A dark mode in the built-in theme, and a choice of themes on the command line.
- Any change to the contract of the embeddable report. If the host cannot work with it, the Driver
  reports it instead of adding a private path.
- The fading of retired entries when History is on (`opacity: .7`), which lowers their secondary text
  to about 3.4:1. It stays as it is today; the contrast checks read entries that are not retired.
- Studio's site and its colours, and Studio's trial of the embeddable pages.
- A custom domain, a version selector or previews per pull request on GitHub Pages.
- Adding the report's pages to the documentation's search or sidebar tree.
- A use case diagram in this repository's own requirements.
- Redrawing a diagram when the system's theme changes with the button on "auto".
- Packaging the Sphinx extension for other projects. It is an example in this repository.
- Releasing 0.20.0, which waits for Studio's trial.

## Evidence

Each shipped file is read at the head under test, not from a copy.

| Output | Mode | Expected |
|---|---|---|
| `--html-site`, nothing replaced | system light | white page and top bar, no cream |
| `--html-site`, nothing replaced | system dark | the same white page |
| `--html-single` | system light or dark | white page, no cream |
| `--html-chunks`, nothing replaced | a host's page | the white theme's values |
| `--html-chunks`, host sets `--okfreq-bg` | a host's page | the host's value |
| Read the Docs pages | button on light | Furo's light colours |
| Read the Docs pages | button on dark | Furo's dark colours, lighter scope colours |
| Read the Docs pages | button on auto, system light, then dark | light, then dark; a diagram follows after the page is reloaded |
| Read the Docs pages | a link visited, then under the pointer, light and dark | the report's link colours, not Furo's |
| `okfreq_report_bundle` as shipped | documentation build | this repository's report |
| `okfreq_report_bundle` set to the example bundle | documentation build | its report, with its diagram |

1. `tests/test_okfreq_html_report.py`, on the shipped stylesheet and on pages the command writes:
   none of the old values of section 1 is left in `viewer.css`, in the site's frame, in the Mermaid
   theme or in the one-page report; the page background is `#ffffff`; `color-scheme: light` is in the
   site's frame. Every colour used for text (secondary text, links, path and scenario colours
   included) reaches 4.5:1 on `bg`, `paper` and `code-bg`; `h2 small` uses `soft`, and `faint` colours
   no text but the breadcrumb's separators.
2. A new `tests/test_docs_okfreq_report.py` builds a small Sphinx project with the shipped extension,
   template and stylesheet, on the example bundle, with warnings as errors. It checks one page per
   manifest entry and no other; every link between pages and to assets resolves; one `<h1>`; the
   contract's control names, once each; `data-okfreq-slash="off"` and the class `okfreq-report` on
   `#search`; a title holding `<b>`
   shown as text; the report's assets and stylesheet absent from an ordinary page; the diagram's
   `<pre class="mermaid">` and the Mermaid script on its page.
3. Same file: format 2 stops the build with the message of section 2, word for word, and a bundle that
   cannot be read stops it with the command's error. The manifest with format 2 is a prepared text,
   because the shipped command cannot write one; the check of item 2 on the real manifest is its pair.
4. Same file, on the shipped `okfreq-report.css`: every `--okfreq-…` name it sets exists in the
   shipped `viewer.css`; every setting and class of the report it uses is documented in the shipped
   `okfreq-report-formats.md`; it has no `!important`; all 16 scope colours and "apart" have a value
   in both dark cases; it has a rule for visited links and one for links under the pointer, both
   through a class of the report.
5. `tests/test_project_contract.py` reads the shipped `ci.yml` and `justfile`: the job runs only on a
   push to `main`, needs `preflight` alone, has exactly the permissions above and publishes the folder
   the command writes; `tag-release` does not need it; the four recipes of section 4 name the
   extension.
6. `just docs` passes with warnings as errors, and `requirements-report/` holds as many pages as the
   manifest.
7. In a browser, on the built documentation: home page, a scope, a use case with its map and a
   behaviour, in light and dark, at 1280 and 390 pixels wide. The page never scrolls sideways (the map
   scrolls in its own box); text reaches 4.5:1 and the map's marks 3:1 in both modes; the button
   changes the colours without a reload; `/` opens the documentation's search and the button the
   report's; a result is followed; History is kept on the next page; Play runs; the console has no
   error. On the example bundle, the diagram is drawn, and drawn again when the button is used; on
   "auto", it is checked after a reload. An ordinary documentation page looks as before. A followed
   link keeps the report's colour in the page, in the search results and under the pointer, in light
   and dark. This is read on a picture, because a browser hides the visited state from computed styles.
   Headings, lists and tables keep the spacing that the same bodies have with `viewer.css` alone,
   except where a commented rule of `okfreq-report.css` changes it on purpose.
8. In a browser, `dist/requirements-site` served under `/okf-schema/`: white in a light and in a dark
   system, every link works. Pictures of items 7 and 8 are kept; none shows a username or a home
   folder.
9. Before the push, the steps of the Pages job are run in a fresh clone with one commit and an HTTPS
   `origin`, up to the folder to upload. The Chief of Staff reads `has_pages` with `gh api` before the
   merge and expects `true`.
10. The long gate `just preflight` is green and the diffs it generates are reviewed.

**Only the first runs can prove**: on GitHub, after the merge, that the identity token, the
`github-pages` environment and its branch rule accept the deployment, and that
`https://gsemet.github.io/okf-schema/` answers; on Read the Docs, that its machine builds the report
(the pull request proves it only if previews are enabled there). The Chief of Staff has both public
addresses checked after the merge.

**Already tried, 2026-12-16, in a throwaway build** (Sphinx 9.1.0, Furo 2025.12.19,
`sphinxcontrib-mermaid` 2.0.2): the 41 pages of this repository's report go through
`html-collect-pages` into Furo's frame with the light/dark button and the Mermaid script, and their
tree is kept. The bodies were cut from today's `--html-site`, as `--html-chunks` does not exist yet.
Drawing in a browser, and the colours, were not tried.

## Questions for the Chief of Staff

None.
