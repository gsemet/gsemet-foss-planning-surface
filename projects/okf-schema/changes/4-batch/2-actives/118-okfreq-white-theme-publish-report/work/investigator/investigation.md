# CR-118 investigation

Smallest change: swap 8 values in `viewer.css` line 9, 5 colour values in `site.css` (frame), 5 in `MERMAID_THEME`, 6 in `html_single.py`; `h2 small` to `soft`; then add the Sphinx extension, template, CSS, entry page, `ci.yml` job, `justfile` paths, docs/skills/requirements/tests.
Questions for the user: none.
Risks:
- Base is CR-117's branch: the embeddable report is present (`html_assets/site.css` is the frame, not `html_pages.py`/`html_model.py`).
- `docs/source/_templates` and `_ext` do not exist yet; `conf.py` already has `templates_path=["_templates"]`, `sphinxcontrib.mermaid`, furo.
- `html_single.py` literal `#f1ecdd` appears twice (lines 24, 35).
- `body{background:#fff}` in site.css print rule stays.
- The old `--bg` in `site.css` also feeds `.top` and `hist-label` (uses `--paper` on `--ink`): check contrast after the swap.
- `.readthedocs.yaml` runs `uv sync --groups dev`: confirm `okfreq` and `sphinx` come from `dev` (the extension runs the command).

## Where the old values live (searched by value, whole repo minus .git/.venv)
Only four source files; no docs, examples, tests, skills or checked-in report hold them (the `#fffdf8` hits in `docs/source/_static/okfkb-derivation-fields.svg` are an unrelated SVG, leave).
- `src/okf_schema/okfreq/html_assets/viewer.css`
  - line 5 comment "Cream palette, light only" (reword).
  - line 9 settings block: `--okfreq-bg f5f1e8`, `paper fbf8f1`, `soft 5e5850`, `line d6cdbd`, `faint cfc5b2`, `code-bg ede6da`, `quote-bg efe9dd`, `alt a89d89`.
  - `faint` is used at lines 97 (quote border), 104 (`h2 small` colour: change to `soft`), 131/136/148 (link underline), 279/282 (map border and stroke). Only 104 is text; the breadcrumb separators are in `site.css` (`.crumbs .sep`).
- `src/okf_schema/okfreq/html_assets/site.css` line 4: `--bg f5f1e8`, `--paper fbf8f1`, `--soft 5e5850`, `--line d6cdbd`, `--faint cfc5b2` (the spec names "the site's own frame"; it has its own copies, so the spec's table applies here too). Keep `color-scheme:light`.
- `src/okf_schema/okfreq/html_pages.py` lines 48-50 `MERMAID_THEME`: `fffdf8`, `d9d3c4`, `6e6a60`, `f4f0e6`, `faf7f0`.
- `src/okf_schema/okfreq/html_single.py` line 16 `--paper fffdf8` (to `#fafafa`), `--bg faf7f0` (to `#ffffff`), `--soft 6e6a60`, `--line d9d3c4`; literals `f1ecdd` (lines 24, 35), `f6f2e6` (37). Mind that single's `--paper` and `--bg` swap roles (paper is lighter than bg today); spec maps `--bg` to `#ffffff`, `--paper` to `#fafafa`.
- The checked-in examples hold no cream (grep found none), so `refresh-okfreq-examples` should change nothing but possibly the single/site files if checked in elsewhere: re-run and review.

## Hosting pieces
- `docs/source/conf.py`: extensions list, `html_css_files=["custom.css"]`, `html_js_files=["changelog.js"]` (global; the report CSS must be added per page, from the template, not here). `exclude_patterns` has `_static/*.prompt.md`. Add `sys.path` for `_ext`, `extensions += "okfreq_report"`, `okfreq_report_bundle`.
- `docs/source/reference/okfreq-report-formats.md` (546 lines) is the authority on names; the test `test_the_names_agree_with_the_documentation_page_and_the_embedding_guide` and `tests/fixtures/okfreq_format_names.json` guard it. A new stylesheet that uses names must stay inside that list (spec test 4).
- `tests/test_okfreq_html_stylesheet.py` already checks viewer.css (specificity, no colour outside settings, `!important` only in two rules). The new `okfreq-report.css` is in `docs/source/_static` and is not covered by it.
- Docs to touch: `reference/okfreq-cli.md`, `okfreq-report-formats.md`, `tutorials/okfreq-traceability.md`, `explanation/project-feature-coverage.md`, new `reference/requirements-report.md` and card in `index.md`; skills `skills/okfreq/references/operations.md`, review `skills/okfreq-gardening/SKILL.md`. No colour hex appears in these today besides manifest example `#1d4ed8` (unchanged).

## CI and justfile
- `ci.yml`: jobs `preflight` (line 11, ubuntu, matrix of two Pythons), `cross-platform`, `tag-release` (needs both, `if: github.event_name == 'push' && github.ref == 'refs/heads/main'`, `timeout-minutes: 15`, own `permissions`). Add `publish-requirements-site` after `tag-release` with `needs: [preflight]` and the same `if`.
- `justfile`: `style`, `style-check`, `lint` use `src tests examples/okfreq-examples/showcase.py`; `typecheck` is `ty check src` and `mypy src`. Add the extension path to all five commands. `just docs` is `sphinx-build -W`. `requirements-report` writes `dist/requirements-site`, the same folder the job uploads.
- `tests/test_project_contract.py` has only two tests (live requirements, installed guideline); no ci.yml/justfile test yet: spec item 5 is new there (parse YAML; check `pyyaml`/ruamel is a dependency: ruamel is).

## Tests to extend
- `tests/test_okfreq_html_report.py` (1600+ lines): site/single tests at lines 182, 208, 1039, 1494, 1548-1594; add old-value absence, `#ffffff`, contrast (4.5:1 for text colours on bg/paper/code-bg), `h2 small` uses `soft`.
- New `tests/test_docs_okfreq_report.py` (Sphinx build with `-W` in `tmp_path`; Sphinx, furo, mermaid are in the dev group).
- `tests/test_project_contract.py` for item 5. New test files carrying markers must join `requirements/config.yml` scopes; requirement `SwRS-OKFSCHEMA-OKFREQ-016` is the one to extend.

## Evidence plan
Kind: visual change plus a published site. The project has no screenshot guideline (grep of `.github/guidelines`, CONTRIBUTING and the requirements guideline found no rule), so this plan decides.
- Before and after, same pages, same size: `--html-site` home, a scope, a use case page at 1280 px and 390 px, system light and dark (emulate `prefers-color-scheme`); `--html-single`; Read the Docs build pages (item 7) in light, dark, auto, with a visited link and the pointer on a link. Before pictures can be taken now from the base head (cream), after pictures at the final head.
- Technique: build with `uv run okfreq generate-report requirements --html-site <dir>` and `just docs`, serve with `python -m http.server` (site under an `/okf-schema/` prefix: serve a parent folder that holds it). Drive a real browser through the T3 preview tools (`preview_*`) when available to the Verifier; the Playwright package is not a project dependency, so do not add it. Measure contrast with computed styles read in the page; the visited state must be read on a picture (the browser hides it from computed styles).
- Pictures must not show the username or the home folder: serve from a short path, crop the address bar, and keep them in `evidence/`.
- Item 9 (fresh clone with one commit, HTTPS `origin`): `git clone --depth 1` from the repository URL needs a pushed branch; a local-path clone with `--depth 1 file://` and `git remote set-url origin https://...` stands in. Not shown: the GitHub deployment, the `github-pages` environment and Read the Docs' own build (first runs after the merge); `has_pages` is read by the Chief of Staff.
- Not checked by me: I ran no build or browser in this role (read only).
