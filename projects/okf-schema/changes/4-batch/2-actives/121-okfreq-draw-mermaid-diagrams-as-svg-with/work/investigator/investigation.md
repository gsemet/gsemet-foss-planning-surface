# Investigation CR-121: okfreq draws Mermaid diagrams as SVG

Smallest change: a new `html_diagrams.py` draws every `Req.diagram` once in `build_html_reports` (one Playwright Chromium, sentinel colours mapped to `var(--okfreq-diagram-*)`); the SVG rides on the model (`replace(model, drawn={id: svg})`) and `use_case_page`, `body`, `render_single` read it; `needs_mermaid` is false when drawn.
Rest is packaging (extra, justfile, ci, RTD), `--require-diagrams` in cli.py, requirements, docs, skill, examples, fixtures.
open: none (spec has no questions; Q15 RTD-Chromium branch is decided only by the first RTD build)
risks:
- R1 literal colours: `MERMAID_THEME` has primaryTextColor `#000000`, spec table says ink `#2b2a27`; keep MERMAID_THEME for the undrawn case only, test it against the table.
- R2 byte equality on Linux needs fonts of the CI runner; the checked-in SVG must be made on Linux (recipe on Windows cannot make it).
- R3 `build_html_reports` builds `build_site_pages(model)` twice (site and chunks, chunks with `replace(model, folder_links=...)`): the drawn dict must be on the model before both, drawn once.
- R4 `ty`/`mypy` need `playwright` stubs in the dev env (extra installed by `--all-extras`).

## Files and entry points (worktree, branch is stacked on the two earlier okfreq CRs: HEAD c208af3)
- `src/okf_schema/okfreq/html_model.py`: `Req.diagram` (line ~509, set line ~800), `Model` (frozen-style dataclass used with `replace`). Add a field for drawn SVGs.
- `src/okf_schema/okfreq/html_pages.py`: `MERMAID_THEME`/`MERMAID_LOADER` (48-60), `document` (177-232, `page.mermaid`), `use_case_page` (879-925, writes `<pre class="mermaid">`, `mermaid=uc.diagram is not None`), `build_site_pages` (1192, `needs_mermaid`), `body` (157).
- `src/okf_schema/okfreq/html_report.py`: `_site_from_model` (writes `mermaid.min.js` if `needs_mermaid`), `_chunks_from_model`, `build_html_reports` (draw here; `--require-diagrams` as a keyword).
- `src/okf_schema/okfreq/html_single.py`: `render_single` (~216), table `<h2>Every active requirement</h2>` ~301; add the section; inline CSS must hold the diagram rules.
- `src/okf_schema/okfreq/html_manifest.py`: `_page` keeps `diagram` source; no change.
- `src/okf_schema/okfreq/cli.py`: `generate_report` (~697), new flag, `build_html_reports` call (~773).
- `src/okf_schema/okfreq/html_assets/viewer.css`: lines 156-157, 317-318 (`.ucd`, `.ucd svg`, `.ucd-fail`, `.mermaid:not([data-processed])`); add `:where(...):not(x-o ...)` rules for Mermaid classes.
- `html_assets/mermaid.min.js` (12.4.1) + `mermaid.NOTICE` (last line).
- Packaging: `pyproject.toml` (no playwright now; add `diagrams` extra, refresh `uv.lock`), `justfile` `dev` (line 10), `docs` (89), `refresh-okfreq-examples` (~194), `.github/workflows/ci.yml` (uv sync at lines 33, 78, 146; publish command 149), `.readthedocs.yaml` (no apt_packages/post_install yet).
- Docs ext: `docs/source/_ext/okfreq_report.py` (`run_okfreq` ~36), template `docs/source/_templates/okfreq-report.html`, `docs/source/conf.py` (sphinxcontrib.mermaid).
- Docs: `reference/okfreq-report-formats.md`, `okfreq-cli.md`, `requirements-report.md`, `installation.md`, `how-to/okfreq-embed-report.md`, `explanation/project-feature-coverage.md`, root `CONTRIBUTING.md`; skill `skills/okfreq/references/{embedding,operations}.md`, `SKILL.md`.
- Requirements: `requirements/tiers/strs/okfreq/StRS-OKFSCHEMA-OKFREQ-001.md` (add diagram), new `SwRS-OKFSCHEMA-OKFREQ-020` (017-019 exist, 020 free), amend 016, 018, 019, `requirements/tiers/log.md`.
- Examples: `examples/okfreq-examples/{showcase.py,dist/}`; fixtures: copy the two files of the CR `references/` into `tests/fixtures/okfreq/`.
- Tests to update/add: `tests/test_okfreq_html_report.py` (cream test ~1935, `rich_project`), `test_okfreq_html_cli.py`, `test_docs_okfreq_report.py` (line ~121), new `test_okfreq_html_diagrams.py`.

## Risks (values searched)
- Old colour values: `#ffffff #d9d9d9 #595959 #f5f5f5 #fafafa #2b2a27 #000000` appear in `MERMAID_THEME` (kept) and `viewer.css` variables (fallback source of truth; the test must read defaults from the shipped css).
- Searching `mermaid.min.js`: written in `html_report.py:56`, listed `html_model.py:63`, `showcase.py`, `okfreq_format_names.json`, `test_okfreq_format_names.py`: the name stays valid for the undrawn site; only the drawn case stops writing it. Check the format-names fixtures still hold.
- `document()` footer scripts (`mermaid` string) and `page.mermaid` must become "needs reader drawing", not "has diagram".
- Local state: Chromium is already installed (ms-playwright); the Python `playwright` package is NOT in the venv (`uv run python -c "import playwright"` fails), so `uv sync --all-extras` is needed first. Windows output will not equal Linux bytes (Q7).
- The CI Linux byte check cannot be proven locally; only the first CI run shows it. RTD Chromium is unknowable before the first RTD build.

## Questions only the user can answer
None.

## Evidence plan
Kind: generated-output change (SVG in HTML) plus build config. Before/after: the diagram figure of `StRS-CORE-001` in the example site (`<pre class="mermaid">` before, inline `<svg role="img">` after) and the single page's new section; technique: Playwright screenshots of the figure in a page with default variables, with Studio's cream variables, and with dark values (spec checks 12-13), plus the checked-in `requirements-use-case-diagram.svg` and tests (checks 1-11, 14, 16-17, 19-20). Project screenshot guideline: none found in the rules read; plan decides. Cannot be shown locally: Linux byte equality, CI Chromium install times, GitHub Pages publication, Read the Docs build (Q15), Studio's own 104-page trial.
