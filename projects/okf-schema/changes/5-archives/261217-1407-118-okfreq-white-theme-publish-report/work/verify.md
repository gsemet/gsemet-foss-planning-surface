# Verify CR-118 (okfreq white theme, report published twice)

Result: VERIFIED (second pass)
Head: 65dd0e35390827b28c77efb445b9b27a321a3b15
Round-1 failure (item 7, search dialog under Furo's sidebar) is fixed and re-proved at 65dd0e3, 1280/1100/390 px, light and dark.
UNVERIFIED: item 7, an ordinary documentation page "as before" against a build of the base (no base build made; shown instead that the report stylesheets are not linked on ordinary pages and removing them changes nothing); item 9 on GitHub: has_pages, deployment (not mine).
open: none
Left by me: `C:\ok118` (round 1 clone, my removal is refused outside writes:; the user should delete it); `just docs` rewrote CHANGELOG.md with CRLF (content equal to HEAD); I turned it back to LF with sed (not git) so the verdict could bind; worktree clean.

## Round 2 at 65dd0e3 (interdiff 875e0df..65dd0e3: CSS +8, one test, one changelog line)
- Tests: `uv run -- pytest tests/test_docs_okfreq_report.py -q --no-cov` -> `14 passed` (includes `test_the_search_dialog_stacks_above_furos_sidebar`).
- `just docs` -> `build succeeded.` (-W, warnings are errors).
- Fix read: `.okfreq-report.search { z-index: 60; }` in docs/source/_static/okfreq-report.css (Furo sidebar 30, overlay 20, header 10, right drawer 50).
- Search dialog, built docs served from docs/_build/html, report page okfreq/StRS-OKFSCHEMA-OKFREQ-001, headless Chrome by CDP (probe.js, evidence/r2/results.json): opened with the report's own `#search-open` button, query "HTML reports" typed (1 result). Computed z-index 60 vs sidebar 30. `elementFromPoint` at the box left edge +2, 24 px in, centre and top-left +24 all land inside `#search`, none in the sidebar:
  - 1280 px: box x=320..960 (overlaps sidebar 0..344), light and dark: all points in search.
  - 1100 px: box x=230..870 (sidebar 0..254), light and dark: all points in search.
  - 390 px: box full width (sidebar off-canvas), light and dark: all points in search.
  - A real mouse click at the box left edge +24 (centre height) at 1280/1100: the dialog stays open and focus is not on the sidebar search (`BODY`), where round 1 the click reached it.
  - Pictures evidence/r2/search-{1280,1100,390}-{light,dark}.png. Opened once: search-1280-light and search-1100-dark: the box is fully visible, the first letter "H" of the query and the results are intact, Close button visible, sidebar dimmed behind. No username, no home folder, no address bar. The four others are the same render at 390/1100/1280 and were not opened.
- `/` on a documentation page (home): focus goes to `INPUT.sidebar-search` (Sphinx's search); on the report page `/` also focuses the sidebar search and leaves the report's `#search` hidden (`rh:true`), as the delivered spec has it (`data-okfreq-slash="off"`).
- Console: no error in the 12 runs except the `favicon.ico` 404 of the throwaway python server.

## Round 2, item 7, spacing of an embedded body (evidence/r2/spacing.json, probe2.js)
The same four report pages, light, 1280 and 390 px: once embedded in the documentation (Furo plus okfreq-report.css), once from the plain site output (`okfreq generate-report requirements --html-site`, viewer.css alone, with site.css removed in the page). Elements matched by tag and text (34, 26, 67 and 8 elements: h1, h2, h3, p, ul, ol, li, blockquote, pre, table, th, td), compared on margin-top/bottom, padding-top/bottom/left, font-size, line-height, font-weight, list-style, border-collapse, border-bottom-width: 0 differences in all 8 runs. Only the font family differs (Furo's stack against viewer.css's), as the spec allows. Dark was not repeated for this comparison (viewer.css spacing is not theme dependent; UNVERIFIED by measure).
## Round 2, ordinary documentation pages (evidence/r2/ordinary-pages.txt, probe3.js)
index, installation, reference/okfreq-cli, requirements-report, okfreq-report-formats, changelog; light and dark; 1280 and 390 px (24 runs): `okfreq-report.css` and `viewer.css` are not linked on any of them (links:0), and removing them from the page changes 0 computed values of body, headings, p, lists, tables, code, links, sidebar. The CSS selectors are scoped to `.okfreq-report` and `#okfreq-*`. This does not compare with a build of the base: UNVERIFIED as a before and after.
Background: two http.server (8104 PID 14036 killed by PID; 8105 stopped with TaskStop); `netstat` shows no listener on 8104, 8105, 9334. Chrome was closed by the script and its profile folder removed.

# Round 1 at 875e0df, carried from 875e0df (diff to 65dd0e3 touches only the search z-index, one test, a changelog line)

## Tests (item 1-5), carried from 875e0df: the diff to 65dd0e3 adds one test only (rerun below)
`uv run -- pytest tests/test_okfreq_html_report.py tests/test_docs_okfreq_report.py tests/test_project_contract.py -q` -> `136 passed` (the 95 % coverage line fails only because three files ran; not a CR fault). Run because the CR adds these checks (way out of the card).

## Item 6, 10
- `just docs`: `build succeeded.`, warnings are errors (-W). `docs/_build/okfreq-report-chunks/manifest.json` has 44 pages, format_version 1; `docs/_build/html/requirements-report` holds 44 `index.html`. Equal.
- Gate: `work/gates/20261217-123624.log`, first line `gate CR-118 ... head 875e0dfb1ded5b6d2cf39a57cf62c4890c34ba80`, last `result: pass at 875e0dfb...` (just preflight, docs included). Not rerun.

## No cream
`grep -rniE "f5f1e8|fbf8f1|5e5850|d6cdbd|cfc5b2|ede6da|efe9dd|a89d89|fffdf8|faf7f0|f4f0e6|d9d3c4|6e6a60|f1ecdd|f6f2e6|cream" src/okf_schema/okfreq --exclude=mermaid.min.js` -> no match. (The vendored mermaid.min.js matches the word by coincidence of its own code, not a theme value.) `docs/source/reference/okfreq-report-formats.md:373` says a host may keep "its own cream" (Studio), allowed.

## Item 9: fresh clone
`git clone --depth 1 --branch <branch> file:///C:/Users/.../okf-schema`, origin set to `https://github.com/gsemet/okf-schema.git`: 1 commit, 0 tags, no dist, no .venv, HEAD 875e0df. `uv sync --all-groups` with the default interpreter failed on Windows (`librt` needs MSVC; platform only, the job uses Python 3.13 on Linux); with `--python 3.13` it passed. `uv run --no-sync -- okfreq generate-report requirements --html-site dist/requirements-site` -> `Generated: dist\requirements-site\index.html`, 48 files, no root-absolute href/src. Folder to upload exists. The crawl of the same output served under `/okf-schema/` fetched 48 files, 0 broken links.
The clone and its folder `C:/ok118` (outside `writes:`, created before the guard refused a later shell write there) is left; its removal was refused by the guard. Text for the user: delete `C:\ok118`.

## Item 7, Read the Docs pages (headless Chrome 159 driven by CDP; scripts in work/scratch)
Pages: home, scope okfreq, use case StRS-OKFSCHEMA-OKFREQ-001 (map), behaviour SwRS-016; light and dark; 1280 and 390 px.
- Sideways scroll: scrollWidth == innerWidth on all 16 runs.
- Text contrast (every text node in main, computed colour vs first opaque ancestor background): 0 below 4.5; minimum 5.22 (dark, 390) / 5.46 (light, 390); home 6.34 light, 6.5 dark.
- Map marks: strokes none below 3:1. The "low" hits are fills of hollow circles and `g`/`title` elements (= surface colour), not marks.
- Colours: light body `rgb(255,255,255)`, dark `rgb(19,20,22)`; `--okfreq-area-1` `#c2410c` light, `#d37650` dark (lighter).
- Button: `.theme-toggle` clicked twice, `window.__m` kept (no reload): data-theme dark, background changes, `--okfreq-area-1` becomes `#d37650`.
- auto: system light -> `rgb(255,255,255)`, `#c2410c`; system dark -> `rgb(19,20,22)`, `#d37650`.
- `/`: active element is `.sidebar-search` (Sphinx), `#search` still hidden. `#search-open` shows the report's search: typing "HTML reports" gives 1 result; clicking it loads `okfreq/SwRS-OKFSCHEMA-OKFREQ-016/index.html`, 1 `<h1>`.
- History: ticked on home, still checked after following a link to the scope page.
- Play: `Play path 1` clicked in dark, 3 map elements marked playing (picture play-dark.png).
- Console: no error on any run except `favicon.ico` 404 of the throwaway python server.
- Example bundle (`-D okfreq_report_bundle=<examples/okfreq-examples/requirements>`, `sphinx-build -W` ok, 5 pages): StRS-CORE-001 draws the diagram (svg 669x500) light; after two button clicks it is redrawn dark (fill 211 vs 51 light); auto with a dark system after load: dark fills, auto light: light fills. Pictures diagram-light, diagram-after-toggle-dark.
- Links: visited then hovered on pictures visited-hover-light/dark (stop row: report's text colour kept, Furo hover background) and search-visited-hover-dark: link text keeps the report's colours, no Furo blue/purple. Computed styles do not show visited, as the spec says; read on the pictures only.
- (round 1, at 875e0df) FAIL, fixed at 65dd0e3, see the round-2 section: search dialog hidden under the sidebar. Evidence: search-visited-hover-dark.png, search-geo-1280.png; geometry `box=320..960 q=325..886 sidebar=0..344 searchZ=20 sbZ=30`, `elementFromPoint` at the input's left = `sidebar-search`. At 1000 px the sidebar is a drawer (box 180..820) and at 390 the box is full width: fine there.

## Item 8, plain site `--html-site` served under `/okf-schema/`
White `rgb(255,255,255)` with the system light and dark, at 1280 and 390 (picture site-dark-1280.png); min text 6.26 / 5.51; no sideways scroll; `/` opens the report's own search (`hidden=false`); 48 files and all links fetch (0 bad); no console error. Built-in `color-scheme:light` in `site.css` line 4, `--bg:#ffffff`.

## Images (look)
Opened: docs-home-light-1280, docs-usecase-dark-1280, visited-hover-light, search-visited-hover-dark, diagram-light, diagram-after-toggle-dark, site-dark-1280. No address bar, no login name, no home folder; the footer shows the project's copyright "Gaetan Semet" (author name from conf.py, not the login or a folder). The other pictures are the same renders (not opened, same pages and frame). The only content with a path is none.

## Background tasks
Three http.server (8101 started detached from a subshell, PID 42920, killed by PID; 8102, 8103 stopped with TaskStop). `netstat` shows no listener on 8101-8103. Chrome closed by the script. Worktree `git status --short` empty at 875e0df.
