# Verify CR-118 (okfreq white theme, report published twice)

Result: NOT VERIFIED
Head: 875e0dfb1ded5b6d2cf39a57cf62c4890c34ba80
Failed: item 7, the report's search dialog is partly hidden under Furo's sidebar between about 1072 and 1300 px (at 1280 px the box spans x=320..960, the sidebar 0..344, sidebar z-index 30 over the dialog's 20): the first letters of the query and of the results are cut ("HTML" shows as "TML"), and a click in the left 24 px reaches the sidebar search.
UNVERIFIED: item 7, spacing of headings, lists and tables against the same bodies with viewer.css alone; an ordinary documentation page "as before"; visited colour of links read on a picture only for the search results (dark) and a stop row (light), not for every link kind.
UNVERIFIED: item 9 on GitHub: has_pages, deployment (not mine).
open: the search dialog stacking order (items 7)

All other claims below passed at 875e0df.

## Tests (item 1-5), at 875e0df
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
- FAIL: search dialog hidden under the sidebar, see head block. Evidence: search-visited-hover-dark.png, search-geo-1280.png; geometry `box=320..960 q=325..886 sidebar=0..344 searchZ=20 sbZ=30`, `elementFromPoint` at the input's left = `sidebar-search`. At 1000 px the sidebar is a drawer (box 180..820) and at 390 the box is full width: fine there.

## Item 8, plain site `--html-site` served under `/okf-schema/`
White `rgb(255,255,255)` with the system light and dark, at 1280 and 390 (picture site-dark-1280.png); min text 6.26 / 5.51; no sideways scroll; `/` opens the report's own search (`hidden=false`); 48 files and all links fetch (0 bad); no console error. Built-in `color-scheme:light` in `site.css` line 4, `--bg:#ffffff`.

## Images (look)
Opened: docs-home-light-1280, docs-usecase-dark-1280, visited-hover-light, search-visited-hover-dark, diagram-light, diagram-after-toggle-dark, site-dark-1280. No address bar, no login name, no home folder; the footer shows the project's copyright "Gaetan Semet" (author name from conf.py, not the login or a folder). The other pictures are the same renders (not opened, same pages and frame). The only content with a path is none.

## Background tasks
Three http.server (8101 started detached from a subshell, PID 42920, killed by PID; 8102, 8103 stopped with TaskStop). `netstat` shows no listener on 8101-8103. Chrome closed by the script. Worktree `git status --short` empty at 875e0df.
