# okfreq: white theme, and our report published in two forms

Project: okf-schema. Destination: running batch batch-02. Release: 0.20.0.
Base: `origin/main` at `f9d4df9` or later, after `okfreq-embeddable-report` (short: "the embeddable
report"), which itself follows `okfreq-a-description-per-scope-in-config`.

Text marked **(proposed, Qn)** is not decided: it is the recommended answer to question n at the
end, written out so the work can start as soon as the question is answered.

## Goal

Anyone can read okf-schema's own requirements report online, and see how simply it fits in another
site. The report okfreq writes by default is white instead of cream.

- **Built-in theme**: close to Markdown OKF Studio's look, on a white background. No dark mode.
- **Inside Read the Docs**: the report in the documentation's theme, following its light/dark button,
  built from the embeddable pages as any other host would.
- **On GitHub Pages**: the plain site with the built-in theme, at its own address, updated at each
  merge into `main`.

## Decisions

From `02-answers.md`:

1. **Two publications (studio-share-Q3).** One inside Read the Docs, in the documentation's theme, to
   show the simple integration. One plain, with the built-in theme, close to Studio's look but on a
   white background, without the cream.
2. **Plain site (Q5, B).** GitHub Pages, at its own address.
3. **Dark mode (Q6, A).** The Read the Docs version follows the light/dark button. The plain site
   stays white.
4. **Version (Q8, B).** 0.20.0 is held to include this work.
5. **Update (Q9, B).** GitHub Pages is updated at each merge into `main`. It may show requirements
   that are not in a released version yet.
6. **Sources (Q12).** Read the Docs is built from `okfreq generate-report --html-chunks <dir>`, as
   the real example of a host. GitHub Pages uses `--html-site`.
7. **Grilled enough (Q13, A).** Specified for the running batch.

Decided in the embeddable report, and binding here:

8. **Diagrams (Q14).** The page bodies come without the Mermaid script. Read the Docs draws the
   diagrams with the documentation's own tool, `sphinxcontrib.mermaid`, already in
   `docs/source/conf.py`.
9. **Scope colours (Q15).** They are replaceable, and the dark version of Read the Docs lightens them.
10. **The `/` key (Q17).** Read the Docs turns the report's `/` key off, since Sphinx uses it for its
    own search. The button opens the report's search.

## What this change receives

From the embeddable report. Its documentation page `docs/source/reference/okfreq-report-formats.md`
is the authority on names; a difference with this list is read there.

- `--html-chunks DIR` writes `manifest.json`, one body per page (`index.html`,
  `<scope>/index.html`, `<scope>/<ID>/index.html`), `viewer.css`, `viewer.js` and `search-index.js`.
  It never deletes a file, so the host takes its list of pages from the manifest.
- A body is one fragment in `<div class="okfreq-report">`, with the page's `<h1>`. Its links to other
  pages are relative and end in `index.html`. A diagram is one `<pre class="mermaid">`.
- The manifest gives each page's `path`, `title`, `description`, `breadcrumb` and `body`, the
  `assets`, and `format_version` (1).
- Colours are settings named `--okfreq-…`, replaced by setting them on `.okfreq-report`. Scope
  colours are `--okfreq-area-1` to `--okfreq-area-16` and `--okfreq-area-apart`.
- The host places the controls `#history`, `#search`, `#search-open`, `#search-close`, `#q` and
  `#results`. A documented setting turns the `/` key off.

## What changes

### 1. White built-in theme

In `src/okf_schema/okfreq/html_assets/viewer.css`, the default values change. Values **(proposed,
Q1)**:

| Colour setting | Today | White theme |
|---|---|---|
| `bg` (page) | `#f5f1e8` | `#ffffff` |
| `paper` (cards, map, search box) | `#fbf8f1` | `#fafafa` |
| `code-bg` | `#ede6da` | `#f2f2f2` |
| `quote-bg` | `#efe9dd` | `#f5f5f5` |
| `line` | `#d6cdbd` | `#d9d9d9` |
| `faint` | `#cfc5b2` | `#cccccc` |
| `soft` (secondary text) | `#5e5850` | `#595959` |
| `alt` | `#a89d89` | `#8c8c8c` |

- Text (`#2b2a27`), links (`#a14e32`), focus, path colours, scenario colours, fonts, spacing and the
  16 scope colours stay. They are what makes the site look like Studio's.
- The cream colours of the Mermaid theme in `html_pages.py` (`MERMAID_THEME`) become their white or
  neutral equivalents: `#fffdf8` to `#ffffff`, `#faf7f0` to `#fafafa`, `#f4f0e6` to `#f5f5f5`,
  `#d9d3c4` to `#d9d9d9`, `#6e6a60` to `#595959`.
- The one-page report (`--html-single`) has its own cream in `html_single.py`. It becomes white with
  the same values: `--bg`, `--paper`, `--line` and `--soft` as above, `#f1ecdd` to `#f2f2f2`,
  `#f6f2e6` to `#f5f5f5` **(proposed, Q2)**.
- The header comment of `viewer.css` no longer says "Cream palette".
- The site stays light when the reader's system is dark: `color-scheme: light` stays in its frame.
- No option brings the cream back in `--html-site` or `--html-single`. A host of `--html-chunks` sets
  its own colours, which is how Studio keeps its cream.
- No setting, file or manifest key is added, removed or renamed, so both format numbers stay.

### 2. The report inside Read the Docs

**The host extension.** A new local Sphinx extension, `docs/source/_ext/okfreq_report.py`, loaded by
`docs/source/conf.py`. It is the example other sites can read, so it uses only the documented
contract: the command, the manifest and the names above. It does not import okfreq's internals.
For an HTML build it:

1. runs `okfreq generate-report <bundle> --html-chunks <folder>` from the environment that runs
   Sphinx. The bundle is a configuration value, `okfreq_report_bundle`, whose value in `conf.py` is
   this repository's `requirements`. The folder is under the build output, which Git ignores;
   nothing is written in `docs/source`;
2. reads `manifest.json` and stops the build when the format is unknown, with
   `okfreq report manifest: format 2 is not supported by this site (supported: 1).` (the number is the
   one read). A failing command also stops the build and shows its error. Both stop it on Read the
   Docs too, where warnings do not;
3. gives Sphinx one page per entry of the manifest, through its `html-collect-pages` event, at
   `requirements-report/<path>/index.html` **(proposed, Q3)**, so the tree and its links are kept;
4. copies the three assets named by the manifest to `requirements-report/`. They are loaded by the
   report's pages only, not by the rest of the documentation.

**The frame.** A template `docs/source/_templates/okfreq-report.html` extends Furo's `page.html`.
Above the body it shows the manifest's breadcrumb, the History checkbox and the Search button, with
the names of the contract. The page title comes from the manifest, escaped. The `/` key of the report
is turned off with the documented setting; `/` keeps opening the documentation's search.

**The colours.** A stylesheet `docs/source/_static/okfreq-report.css` sets the `--okfreq-…` settings
on `.okfreq-report`:

- background, surfaces, text, secondary text, lines, links, code and fonts take the matching Furo
  variables (`--color-background-primary`, `--color-foreground-primary`, `--color-brand-content`,
  `--font-stack` and so on), so they follow the button by themselves;
- in dark, the scope colours, "apart", the path and scenario colours and the missing-link red take
  lighter values, and text placed on them stays readable. The dark values apply in both cases Furo
  has: `body[data-theme="dark"]`, and `body[data-theme="auto"]` when the system prefers dark;
- contrast in both modes: at least 4.5:1 for text, 3:1 for the lines and marks of the map.

**Diagrams.** `sphinxcontrib.mermaid` draws every `.mermaid` element of a page and draws it again when
the button changes the theme. The extension adds no Mermaid code of its own.

**The entry page.** A new page `docs/source/reference/requirements-report.md`, in the Reference index,
says what the report is, links to both publications, and explains in a few lines how the embedding is
done, with links to the extension and to `okfreq-report-formats.md`. `docs/source/index.md` gets a
card to it. The link to `requirements-report/index.html` is written as raw HTML: Sphinx does not know
pages made this way, and a Markdown link to one is a warning, which `just docs` treats as an error.

Known limits, stated on the entry page or in the change summary:

- the report's pages are not in the documentation's sidebar tree or its search; the report has its
  own breadcrumb and search;
- the diagram script comes from the CDN `sphinxcontrib.mermaid` already uses. It is loaded on every
  page of the report, with a diagram or not, because the tool cannot see inside these pages;
- `/en/latest/` shows the report as soon as this change is merged; `/en/stable/` shows it from 0.20.0.

`.readthedocs.yaml` does not change: its `uv sync` installs the project, so the command is there.

### 3. The plain site on GitHub Pages

A new job `publish-requirements-site` in `.github/workflows/ci.yml`:

- it runs only on a push to `main`, with the same condition as `tag-release`;
- it needs the `preflight` job **(proposed, Q4)**. `tag-release` does not depend on it, so a failed
  publication never holds a release;
- steps: check out `github.sha`, set up Python 3.13 and uv as `preflight` does, `uv sync --all-groups`,
  `uv run --no-sync -- okfreq generate-report requirements --html-site dist/requirements-site`, then
  `actions/upload-pages-artifact` on that folder and `actions/deploy-pages`, in the versions Studio's
  `pages.yml` uses;
- its permissions are its own: `contents: read`, `pages: write`, `id-token: write`. Environment
  `github-pages`, with the deployed address;
- a concurrency group for Pages, without cancelling a deployment in progress; a time limit of 15
  minutes.

The address is `https://gsemet.github.io/okf-schema/`. The site works from this subfolder because all
its links are relative.

**Job environment.** A fresh `ubuntu-latest` machine. Compared with a local checkout: no `dist/`, no
`.venv`, no uv cache to rely on, one commit of history and no tags, no personal credentials, and an
`origin` in HTTPS form. It needs the network for PyPI and for GitHub's Pages service. The only
credential is the job's own identity token; no secret is added.

**Repository setting.** GitHub Pages is off today (`has_pages: false`, checked 2026-12-16). Its source
must be set to "GitHub Actions" before the merge, or the first deployment fails and `main` shows red.
This is a public, outward action: the user does it or says yes to it **(Q5)**. No agent of the batch
does it on its own.

### 4. Documentation, skills, requirements, examples

- **Docs**: the entry page above; `reference/okfreq-cli.md` (white look of the HTML reports);
  `reference/okfreq-report-formats.md` (new default colours, and the link to the real example);
  `tutorials/okfreq-traceability.md` where it describes the HTML look;
  `explanation/project-feature-coverage.md`.
- **README.md** links to both publications, the Read the Docs one at `/en/latest/` so that it works
  before 0.20.0. **CONTRIBUTING.md** says that a merge into `main` updates the public site.
- **Skills**: `skills/okfreq/references/operations.md` gives the default look and the default values a
  host replaces. `skills/okfreq-gardening/SKILL.md` is reviewed.
- **Scaffold** (`src/okf_schema/data/`): no change expected, it states no colour. The change summary
  says so.
- **Requirements**: SwRS-OKFSCHEMA-OKFREQ-016 (HTML reports) gains the white, light-only default and
  its scenario. Markers, generated fields, indexes and `requirements/tiers/log.md` follow. The two
  publications are this project's own sites, not behaviour of the tool: no requirement is written for
  them. New test files join the scopes of `requirements/config.yml` when they carry markers.
- **Examples**: `examples/okfreq-examples/showcase.py` and the checked-in files are run again. No
  change is expected in the frozen manifest, since scope colours stay.
- `CHANGELOG.md` is generated and not edited here. The change summary gives the text the release notes
  need: the default look is white, no option keeps the cream, and where to see the two publications.

## Out of scope

- A dark mode in the built-in theme, and a choice of themes on the command line.
- Any change to the contract of the embeddable report. If the host cannot work with it, the Driver
  reports it instead of adding a private path.
- Studio's site and its colours.
- A custom domain, a version selector or previews per pull request on GitHub Pages.
- Adding the report's pages to the documentation's search or sidebar tree.
- Packaging the Sphinx extension for other projects. It is an example in this repository.
- Enabling GitHub Pages without the user's yes, and releasing 0.20.0.

## Evidence

Each shipped file is read at the head under test, not from a copy.

| Output | Mode | Expected |
|---|---|---|
| `--html-site`, nothing replaced | system light | white page, no cream |
| `--html-site`, nothing replaced | system dark | the same white page |
| `--html-single` | system light or dark | white page **(Q2)** |
| `--html-chunks`, nothing replaced | a host's page | the white theme's values |
| `--html-chunks`, host sets `--okfreq-bg` | a host's page | the host's value |
| Read the Docs pages | button on light | Furo's light colours |
| Read the Docs pages | button on dark | Furo's dark colours, lighter scope colours |
| Read the Docs pages | button on auto, system light, then dark | light, then dark |
| `okfreq_report_bundle` as shipped | documentation build | this repository's report |
| `okfreq_report_bundle` set to the example bundle | documentation build | its report, with its diagram |

1. `tests/test_okfreq_html_report.py`: the shipped `viewer.css`, the Mermaid theme and the one-page
   report hold none of the cream values of section 1; the page background is `#ffffff`; text colours
   reach 4.5:1 on `bg`, `paper` and `code-bg`; `color-scheme: light` is in the site's frame.
2. A new `tests/test_docs_okfreq_report.py` builds a small Sphinx project with the shipped extension,
   template and stylesheet, on the example bundle, with warnings as errors. It checks one page per
   manifest entry and no other; every link between pages and to assets resolves; one `<h1>`; the
   contract's control names, once each; the `/` key turned off; the assets absent from an ordinary
   page; the diagram's `<pre class="mermaid">` and the Mermaid script on its page.
3. Same file: format 2 stops the build with the message of section 2, word for word, and so does a
   bundle that cannot be read. The manifest with format 2 is a prepared text, because the shipped
   command cannot write one; the check of item 2 on the real manifest is its pair.
4. Same file: every `--okfreq-…` name the documentation's stylesheet sets exists in the shipped
   `viewer.css`, and all 16 scope colours and "apart" have a value in both dark cases.
5. `tests/test_project_contract.py` reads the shipped `ci.yml`: the job runs only on a push to `main`,
   has exactly the permissions above, publishes the folder the command writes, and `tag-release` does
   not need it.
6. `just docs` passes with warnings as errors, and `requirements-report/` holds as many pages as the
   manifest.
7. In a browser, on the built documentation: home page, a scope, a use case with its map and a
   behaviour, in light and dark, at 1280 and 390 pixels wide. The page never scrolls sideways (the map
   scrolls in its own box); the button changes the colours without a reload; `/` opens the
   documentation's search and the button the report's; a result is followed; History is kept on the
   next page; Play runs; the console has no error. On the example bundle, the diagram is drawn, and
   drawn again when the button is used. An ordinary documentation page looks as before.
8. In a browser, `dist/requirements-site` served under `/okf-schema/`: white in a light and in a dark
   system, every link works. Pictures of items 7 and 8 are kept; none shows a username or a home
   folder.
9. Before the push, the steps of the Pages job are run in a fresh clone with one commit and an HTTPS
   `origin`, up to the folder to upload. `has_pages` is read with `gh api` before the merge.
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

- **Q1. Are the white theme's values right?**
  A (recommended): the table of section 1, a white page with very light neutral grey cards.
  B: cards pure white too, told apart by their border only.
- **Q2. Does the one-page report (`--html-single`) become white too?** The answers name the plain site
  and the built-in theme, not this file, which has its own cream.
  A (recommended): yes, so okfreq has one look. B: no, only the site and the embeddable pages change.
- **Q3. Where does the report sit in the documentation?**
  A (recommended): at `/requirements-report/`, reached from a page in Reference and a card on the home
  page; its pages are not in the sidebar tree or the documentation's search.
  B: each page is a document of the documentation, in the sidebar and the search. About 40 more
  entries, and generated files among the sources.
- **Q4. What must be green before GitHub Pages is updated?**
  A (recommended): the Linux `preflight` job. A merge that breaks it does not update the site.
  B: the macOS and Windows jobs too, as for a release; slower, and an unrelated failure there leaves
  the site late. C: nothing; every merge publishes, even a broken one.
- **Q5. Who turns GitHub Pages on, and when?** It needs the user's yes: it makes a public address.
  A (recommended): the user sets Settings, Pages, Source to "GitHub Actions" just before the merge.
  B: the user says yes and the Chief of Staff does it with `gh api`.
- **Q6. Should one of our own requirements gain a use case diagram?** None has one, so the published
  report would show maps but no diagram.
  A (recommended): not here. The drawing is proved on the example bundle, and our use cases are under
  approval lock. B: yes, add one to a use case; the user must then approve that requirement again.
