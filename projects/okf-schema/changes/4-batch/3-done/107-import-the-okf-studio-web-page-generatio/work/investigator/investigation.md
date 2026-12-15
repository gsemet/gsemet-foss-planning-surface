# CR-107 investigation: okfreq generate-report, one-page and multi-page HTML

Read only. Worktree `okf-schema.worktrees/batch-02-CR-107` at 69ac145 (okf-03 / CR-106 is the base, so
`format_version` 3, `superseded_by` as one ID and `replaced_by` are already in `report(root)`). Studio at
abe058dd, read in `C:/Users/gaeta/Projets/markdown-okf-schema-studio/test/site/`. Nothing was run in the worktree;
the only thing written outside this file is the Mermaid check under `work/scratch/mermaid/` (see Risks 1).

## 1. Files and entry points

Runtime, existing:
- `src/okf_schema/okfreq/cli.py` lines 656-715: `generate_report` (options `--output-json`, `--output-summary-md`;
  no option writes `dist/` beside the bundle; final `Generated: ...` line). Already carries
  `versionchanged:: 0.20.0` for `format_version` 3: reuse 0.20.0 for the new options (pyproject is 0.19.0, next release).
- `src/okf_schema/okfreq/core.py`: `report(root)` (3211), `marker_scan(root)` (1990), `load_config`, `lifecycle_field`
  (1074), `_marker_keywords` / `_id_pattern` (1006/1044), `config_tiers`, `_leaf_levels` (1410), `project_path` (398),
  `_atomic_write` (415, text only), `write_json_report` (3583) and `write_markdown_report` (3835) as the model for the two
  new write functions, `RequirementError`.
- Data the Studio read from two JSON files is in `report(root)["requirements"][i]`: `id, path, text, frontmatter,
  scope, tier, derives_from, superseded_by, replaced_by, supersedes, coverage_target, implementation{status,files},
  tests{status,files}, stakeholder_test_coverage{status, linked_swrs[{id,status}], validation_tests, paths, tested,
  accepted, acceptance_exemption}`, plus `generated_at` and `stakeholder_test_coverage.mode`. From
  `marker_scan(root)`: `implemented`, `tested`, `validation_tests`, `accepted`, `scenario_markers[{marker,id,fragment,file,line}]`.

Studio sources to port (sizes in bytes): `model.ts` 25k (scenario parser, areas, stats, replacements), `mainPaths.ts` 3k,
`layout.ts` 27k (metro map, walk count, list), `home.ts` 16k, `pages.ts` 19k, `shell.ts` 4.5k, `searchIndex.ts` 3.5k,
`urls.ts` 2k, `useCaseDiagram.ts` (only `parseUseCaseDiagram`), `viewer.js` 6k and `viewer.css` 18k verbatim,
`../siteTheme.ts` 4k (tokens + SITE_CSS). `cards.ts`, the redirect, `socialCard`, `siteHeader`, `siteHead` are not ported.
Tests to take over: `model`, `mainPaths`, `metroMap`, `home`, `pages`, `search*` `.test.ts` (the `*.browser.test.ts`
and `metroShapes.ts` frozen shapes are the source of the map-shape cases).

New files (smallest split that keeps each module reviewable; the spec says "for example html_report.py"):
- `src/okf_schema/okfreq/html_report.py`: `write_html_single(root, dest)`, `write_html_site(root, dir)`, both built whole in
  memory first. Suggest a build step returning a rendered object (`build_html_reports(root) -> (single_text, {relpath: text|bytes})`)
  so the CLI can build both before writing either (spec section 1, unreadable bundle writes nothing).
- Likely three siblings to keep files under ~900 lines: `html_model.py` (retired/active split, scenario and main-path
  parsers, use case state of Q20, source-link resolution), `html_layout.py` (metro map), `html_pages.py` (home, area,
  use case, behaviour, single page). Assets beside them in `src/okf_schema/okfreq/html_assets/`: `viewer.css`
  (SITE_CSS + viewer.css, one file), `viewer.js`, `mermaid.min.js`, `mermaid.LICENSE` and a short version/source note.
- Packaging needs no `pyproject.toml` change: the wheel target is `include = ["src/okf_schema"]` (hatch), so
  non-Python files under the package ship; the installed-wheel test (check 9) proves it. Read assets with
  `importlib.resources`, as `tests/test_shipped_files.py` does for `data/kb`.
- `cli.py`: two `click.option`s, `--html-single` (`click.Path`, file) and `--html-site` (`click.Path`, dir), merged into the
  "only what is asked for" logic: today `destinations` empty means the three default files, so the condition must become
  "no output option of any kind"; the `Generated:` line gains the single file and `<DIR>/index.html`. Pre-check
  `FILE` is a folder / `DIR` is a file before any write. `RequirementError` is already turned into a message and exit 1
  by the group (verify at implementation; `test_okfreq_boundary.py` line 114 is the existing precedent).
- Tests (guideline: `tests/test_<module>.py`, pytest functions, `pytest-parametrization`, 120 columns):
  `tests/test_okfreq_html_report.py` (+ `test_okfreq_html_layout.py` if split), CLI cases in `tests/test_okfreq_cli.py`,
  extension of `tests/test_acceptance_okfreq.py` S3. New files go in `scopes.okfreq.test_dirs` of
  `requirements/config.yml`; `source_dirs` already holds `src/okf_schema/okfreq` (recursive), so new modules and assets
  are scanned for markers without a config change.
- Surfaces (section 7 of the spec, all confirmed to exist): `docs/source/reference/okfreq-cli.md` (table row at line 115 and
  the paragraph at 117-120), `docs/source/tutorials/okfreq-traceability.md` (399 and 530; it is executed by
  `tests/test_tutorial_okfreq.py`), `README.md` (no `generate-report` text today; "generated reports" sentences near
  lines 56 and 252), `docs/source/_static/okfreq-authored-generated.svg` (generate-report box at y=285, desc at line 3),
  `skills/okfreq/references/operations.md` (47, 78), `skills/okfreq-gardening/SKILL.md` (263),
  `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md` (274-275, the only place that names the
  options; then `just refresh-requirements-guideline` rewrites `requirements/guidelines/requirements.guidelines.md` and the
  example copy, `tests/test_project_contract.py` checks they match), `examples/okfreq-examples/showcase.py`
  (generate-report at 328; runs in a disposable project, so nothing lands in `examples/okfreq-examples/dist/`),
  `justfile` `requirements-report`, `docs/source/explanation/project-feature-coverage.md` row "JSON, JSON Schema and
  Markdown reports", `requirements/tiers/log.md`, new SwRS under `requirements/tiers/swrs/okfreq/` via `okfreq new swrs`
  (next number is 016; frontmatter lists `documentation_files`, `agent_skill_files`, `example_files` that must exist).
  `CHANGELOG.md` is generated (`just changelog`), not edited.

## 2. Smallest change that meets the spec

No change to `report(root)`, `marker_scan(root)` or the three existing outputs. Add the module(s) above, the assets,
two options in the command, one or two SwRS with scenarios, tests, and the documentation surfaces. There is no
smaller port: the spec asks for the Studio's full site (home, area, use case with metro map, behaviour, search, History,
Play), so the Python code is a rewrite of roughly 100 KB of TypeScript plus the single page and the SVG diagram.
The cost lives in `layout.ts` (metro map with the new plain-line rule and multi-line steps), `model.ts` scenario parser,
and the single page; the rest is mostly string templating.

Data path that follows the spec without touching `report`:
1. `records = report(root)["requirements"]`, `scan = marker_scan(root)`, `config = load_config(root)`.
2. Active = lifecycle (from `lifecycle_field(config)`, read in `record["frontmatter"]`) not in
   `{superseded, deprecated, archived}`. All figures counted from active records only (never `totals`/`scopes`).
3. Use case tested state recomputed per mode from `record["stakeholder_test_coverage"]` after removing retired ids from
   `linked_swrs`: `linked-swrs` all remaining `covered`; `...-validation-test` same and `validation_tests.status == "defined"`;
   acceptance mode all remaining `covered|exempt` and (`accepted` or waiver, i.e. `acceptance_exemption` present). Empty
   list is not tested. Everything needed is already on the record, in all three modes.
4. Implemented in / Tested by from `scan` (live), never from `implemented_in_files` frontmatter. Scenario `Tested by`
   / `Accepted by` from `scan["scenario_markers"]` keyed by `id#fragment`, declared paths and scenarios from
   `frontmatter["scenarios"]` (what the Studio's `declaredOf` does).
5. Replacements: `[superseded_by] + replaced_by` per record, sorted with the numeric-aware ID compare; "Replaces" from `supersedes`.
6. Markers/ID patterns: build the cited-behaviour regex from `_id_pattern(config)`, not `SwRS-[A-Za-z0-9-]+`.
7. Source links: `git -C <project> remote get-url origin`, `rev-parse HEAD`, `rev-parse --show-prefix` through
   `subprocess` with a timeout; any failure (including `FileNotFoundError`) gives plain text. Parse only owner/repo.

## 3. Risks and findings

1. Mermaid version. Spec says `mermaid.min.js` at the Studio's locked 12.4.1, unmodified. The Studio's `node_modules`
   copy is 12.2.0 (the spec already says so), so it cannot be copied: fetch 12.4.1 from npm. Checked (network works):
   `npm view mermaid@12.4.1 dist.integrity` returns the same sha512 as the Studio's `package-lock.json`
   (`8uCLCSeow+...`). I unpacked `dist/mermaid.min.js` and `LICENSE` from the tarball into
   `work/scratch/mermaid/package/`: 5,757,583 bytes, sha256 `9b5293fd4b93ee841010d1089147c585d2a29a7f9605070d2a0d8d3c32f90820`,
   LF only. That is about 0.26 MB more than the 12.2.0 figure of the spec ("about 5.5 MB"); the wheel gains it compressed.
   The LICENSE is MIT, "Copyright (c) 2014 - 2022 Knut Sveidqvist". The minified bundle inlines third-party code
   (d3, DOMPurify, dagre, katex, ...) under their own licences; the beside-it note should say so and name the tarball
   and its integrity, instead of claiming only MIT. Copy it as bytes: `_atomic_write` is text-only, rewrites line endings
   (`\r\n` -> `\n`, and re-applies CRLF when the target already has them), so it must not carry Mermaid, and the
   "byte for byte" promise for untouched files needs the assets written with a bytes path (a small `_atomic_write_bytes`
   or `shutil.copyfile` to a temp then `os.replace`). Generated pages may use `_atomic_write` as the spec says, but a
   pre-existing CRLF page would come out CRLF: decide once (recommend a bytes helper for everything in the site so output is
   deterministic LF).
2. `.gitignore` gap. Line 13 is `./dist/`, which git does not honour, and lines 44-46 ignore only the three named report
   files (verified with `git check-ignore`: `dist/requirements-report.html` and `dist/<site>/index.html` are not ignored).
   Once `just requirements-report` writes the two HTML reports under `dist/`, preflight leaves untracked files. Add the
   HTML file and the site folder (and the schema-equivalent names) to `.gitignore`. Pick names early, e.g.
   `dist/requirements-report.html` and `dist/requirements-site/`.
3. Marker scan sees the new package files. `source_dirs` has `src/okf_schema/okfreq`, scanned recursively with
   `read_text(errors="ignore")`. Measured with the Studio's 5.5 MB Mermaid: read 4 ms, the marker regex 32 ms, no match.
   Acceptable even though `report()` runs it per call in tests. Real markers belong in the Python code; keep marker-like
   text in templates, docs strings and tests away from line starts.
4. Wheel check. The acceptance test runs on a wheel built from the head; Windows skips it (spec). Record the wheel size
   before (build at base) and after (check 15).
5. Intermediate tier behaviour of `report`. For StRS, `linked_swrs` only lists children whose `type == "SwRS"`; with a tier
   between StRS and SwRS the use case has no linked SwRS and can never read tested, and with a tier below SwRS the SwRS
   record has `coverage_target` false but `implementation.status` is still `missing` (non-leaf markers are not filed).
   The spec is consistent with this ("uncomputed states read n/a", "figures for use cases stay those of StRS and SwRS"):
   the generator must key `n/a` on `coverage_target` and on the tier being a leaf, not on `implementation.status`, and
   check 13 must assert the use case's tested state in the between-tier bundle (it reads "no": say so in the docs, as the
   JSON does). Not a question, but the delivery report should show it.
6. Study-specific behaviours to change, not to copy: `mainPaths.ts` BULLET requires `SwRS-` and keeps only the first
   line of a step; `buildGraph` only creates an edge when the previous step has `via` (this repository's StRS has no
   citation, so every state sits in column 0: spec section 5 rule: always join consecutive steps, plain line without
   pill/dots/caption/link; share-state and column logic keyed on the joined edge). `searchIndex.ts` links are relative to
   the `requirements/` folder and `urls.ts` emits `folder/` links; here every link is relative from the page and ends in
   `index.html`; area/ID folders from the scope and the ID (validate as a plain folder name before any write).
   Folder-name validation: spec names `/`, `\`, `..`; also refuse `:`, empty, leading `.`, trailing dot or space, control
   characters, and Windows device names (`con`, `nul`, ...), since `--html-site` is used on Windows.
7. Escaping surfaces: HTML text and attributes, SVG text (`<title>`, `<desc>`, labels), search data in
   `search-index.js` (a `.js` file, so `</script>` is moot there but `<!--` and U+2028/9 are not: dump with `ensure_ascii`),
   inline History script in each page, and the Mermaid fence shown as text inside `<pre>` in the fallback.
   Mermaid must also ship with `securityLevel: "strict"`; the page script that loads it must not embed the diagram
   source in a `<script>` block unescaped (use a `<pre class="mermaid">` with escaped text, or a data attribute).
   The pages must not embed `report(root)`; `frontmatter` carries `owner_email` and `default_owner_email`, so any
   field copied from `frontmatter` is an explicit allow list (title, description, user_need, lifecycle,
   scenarios, exemptions). Check 3 scans the output for these addresses and for absolute paths (including Windows `C:\`).
8. Dates and determinism: the footer uses `generated_at` from `report`; tests should freeze it (monkeypatch
   `datetime` or compare after masking) since `report()` calls `datetime.now`.
9. `marker_scan`/`report` are called twice (each scans the tree and `report` already calls `marker_scan`), so the two
   outputs cost about twice a JSON report; acceptable, but build once for both outputs (one `report`, one `marker_scan`).
10. Coverage threshold 95% branch (`--cov-fail-under=95`) applies to the new Python; `viewer.js` is not measured. Cover
    the JS by the browser check only (check 11); keep it small and verbatim from the Studio, adapting only the search
    item shape and links. Python-side unit tests need the Studio's cases ported as listed in check 1.
11. Every `Generated:` consumer: grep shows `tests/test_okfreq.py` 314-350 and `test_okfreq_boundary.py` 114-124 assert
    on the line; extend, do not reword the existing part. Existing tests of the options must keep passing (check 4).
12. Skills and docs checks that read shipped files: `tests/test_skill_resources.py`, `tests/test_okfreq_docs.py`,
    `tests/test_tutorial_okfreq.py` (executes snippets of the tutorial: a new option snippet must really run),
    `tests/test_shipped_files.py`; run them after the doc edits.
13. Hidden dependence on a size: nothing in the existing code measures from a value this change alters (the three
    output files and `format_version` are unchanged). The 0.20.0 `versionchanged` is shared with okf-03 on purpose.

## 4. Questions only the user can answer

None. The spec's "No question is open" holds: the two things that looked like gaps (Mermaid 12.4.1 not being in the
Studio's `node_modules`, and the `.gitignore` entries) have a plain resolution above.

## 5. Evidence plan

Kind of change: new CLI output (generated files), a browsable site and a printable page, packaged assets, docs and skills.
The project has no screenshot or e2e guideline in its rules (the rules list is documentation, requirements and Python
guidelines), so the plan decides. Core evidence is deterministic and file based; the visual checks need a browser.

- Before / after of the command (command output, no image): `okfreq generate-report` on this repository with no option
  (three files, same bytes except `generated_at`, `format_version` 3), then with `--html-single` and `--html-site`; the
  `Generated:` line; a failure run on an unreadable bundle (message, exit code, existing HTML untouched).
- Tests as evidence (checks 1-9, 12-15): pytest output with the new test names; `just preflight` log with the 95% gate;
  `okfreq update-coverage --check`, `validate`, `lint --check` clean; wheel size before and after (`uv build` at base and at head).
- Generated files as evidence: the single page and site for this repository written to a work folder under
  `evidence/` (not into the repository), with a link checker script run over them for check 3 (the script lives in the
  tests, not in a kept scratch file).
- Screenshots (checks 11 and 12), via the T3 browser (`preview_*`), opened from disk (`file://`) so offline reading is
  proven, wide (about 1280) and narrow (about 390): single page; site home, an area, a use case with several paths and a
  diagram, a behaviour; a map with cited behaviours and one without (this repository's StRS); a diagram Mermaid refuses;
  Search with `/`, History on and off, Play; plus one reading without JavaScript (disable scripts in the preview or
  print the page). Capture the page only, with the URL bar cropped or a path relative to the project, so neither the user name
  nor the home folder appears (floor rule 8): serve a copy from a neutral folder name or crop the address bar, and check
  the pixels before saving.
- Faithfulness (check 10): site from the clone of the Studio at abe058dd (new-form supersession applied in the clone only),
  figures and five page texts compared with the Studio's own site built with okf-schema 0.19.0; the differences listed
  and matched against the spec's named ones (StRS covered 7 of 102 against 2 of 102).
- Cannot be shown: that a quality auditor "understands at once" (the user judges from the wide and narrow pictures); Mermaid
  rendering is browser-only (not covered by Python tests); behaviour on a web server and on Windows paths beyond what the
  `cross-platform` CI job runs (installed-product tests skip Windows).

## 6. Suggested order for the Worker

1. Assets (Mermaid 12.4.1 with note, viewer.css/js, SITE_CSS) and the model/parsers with their ported tests.
2. Use case state (Q20) per mode and the figures from active records; single page (diagram, panel) and its tests.
3. Metro map with the plain-line rule (tests: pile-up, shared/looping/mixed paths), pages, search index, site writer with
   folder-name validation, overwrite rules, atomic and bytes writing.
4. CLI options, in-memory build before writing, failures.
5. SwRS + markers + `test_dirs`, docs/skills/guideline/example/justfile/`.gitignore`/feature map, log entry, then preflight.
6. Delivery checks 10 and 11 last.
