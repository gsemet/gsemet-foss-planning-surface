Head: bdf7de3f90d2704535158a92b8719d8cc0393330

# CR-107 verification: okfreq generate-report, one-page and multi-page HTML reports

Judged: PR 80 (draft, base = the CR-106 branch at 69ac145), pushed head bdf7de3f90d2704535158a92b8719d8cc0393330.
Host: Windows 11; Python 3.12.10 in the worktree `.venv`. No WSL, no docker. The forge lists no check on this head.
Paths below are shortened: `<proj>` is the project, `<scratch>` is `<CR>/work/scratch` (not published).

Every command ran at the head above unless it names the base 69ac145. The worktree was clean before and after
my runs (my own throw-away folders were removed before the verdict).

## Verdict: NOT VERIFIED

Failed, in short: check 11 (browser) and the check-12 pictures were not captured; check 9 (acceptance test) not run;
check 10 shows a difference that the spec does not name (file lists); the PR text has a wheel size that does not
match my build and no screenshot line.

## What I could not do (UNVERIFIED, not guessed)

1. **Check 11, in a browser.** The `preview_*` browser tools are not in the Verifier's tool list, and the
   worker-shell rule says a missing tool is not a reason to use another means. So I did not drive any browser.
   UNVERIFIED: navigation, Search with `/`, History, Play, maps in a browser, the Mermaid diagram drawn, a
   diagram Mermaid refuses, a reading without JavaScript, wide (~1280) and narrow (~390) widths.
   Only static evidence exists (below). No image was captured, so the look for the user name and home folder has
   nothing to open.
2. **Check 12, the pictures** of the single page at a wide and a narrow width, for the user to judge, and the
   diagram layout of the single page, and the label in `docs/source/_static/okfreq-authored-generated.svg`
   (the PR lists this as UNVERIFIED too). I read the SVG diff only, not rendered.
3. **Check 9, `tests/test_acceptance_okfreq.py`.** It skips on Windows (`tests/conftest.py:17`). UNVERIFIED as such.
   Partial substitute: I built the head wheel and listed it; it ships `html_assets/viewer.css`, `viewer.js`,
   `mermaid.min.js`, `mermaid.LICENSE`, `mermaid.NOTICE` and the six `html_*.py` modules, and a
   `--html-site` run from the installed head wheel (`<scratch>/venv-head`) on a project with diagram pages wrote them.
   That is not the acceptance test.
4. **Base as a detached worktree.** `git worktree add --detach <scratch>/base 69ac145` was refused:
   `Filename too long`. I used `git archive 69ac145` instead (see `verifier/evidence/before-after.md`).

## Claims, check by check

### Check 15, gates (partly the Driver's, partly mine)
- Gate log `work/gates/20261215-172024.log`: first line `gate CR-107 branch ... head bdf7de3f90d2704535158a92b8719d8cc0393330`; last line
  `result: pass at bdf7de3f90d2704535158a92b8719d8cc0393330`. It runs `just preflight`: ruff, ty, mypy, `pytest -n 4`
  (1685 passed, 12 skipped, coverage 96.09% >= 95%), `okfreq lint --check --check-links`, `okfreq update-coverage --check`,
  refresh of examples. I cite it; I did not rerun the whole preflight.
- Mine, at the head, with `uv run --no-sync -- okfreq <cmd> requirements`:
  - `validate` -> `37 requirements, 0 errors, 0 warnings`, exit 0.
  - `lint --check --check-links` -> `0 indexes would change`, `0 requirement OKF projections would change`, exit 0.
  - `update-coverage --check` -> `0 files would change`, exit 0.
- Tests, mine: `uv run --no-sync -- pytest tests/test_okfreq_html_report.py tests/test_okfreq_html_metro.py tests/test_okfreq_html_cli.py tests/test_okfreq.py tests/test_okfreq_boundary.py -n 4 --no-cov -q`
  -> `281 passed in 35.38s`.
- Wheel size: base 69ac145 = 278,317 bytes (matches the PR). Head = **1,992,458 bytes** in my build (hatchling, Python 3.12);
  the PR and the coder say 1,991,488. A difference of 970 bytes I cannot explain. FAILED as a stated fact that my proof does not match.
  Contents: `mermaid.min.js` is 5,757,583 bytes, sha256 `9b5293fd...20820`, identical to the `mermaid@12.4.1` npm
  tarball I downloaded (its integrity matches the NOTICE): not modified.

### Check 4, options (my own runs, head wheel, clean folders)
- No option: the same three files as the base wheel on the same project copy (`requirements-report.json`,
  `.schema.json`, `.md`), no HTML. Schema file byte-identical to the base; json and md differ only by `generated_at` / `Generated:`.
  The head json has `format_version` 3, exit 0.
- `--html-single` alone writes only that file (no `dist/`). `--html-site` alone writes 44 files
  (41 `index.html` = 1 home + 3 areas + 37 requirements, plus `viewer.css`, `viewer.js`, `search-index.js`; no
  `mermaid.min.js` since this repository has no diagram). Both -> 45 files. All four options -> json, schema, md,
  single file and site, no `dist/`. `Generated:` lists them in that order. `--output-json` alone -> json + schema only.
- Overwrite: I edited a title and deleted a requirement in a copy and ran again into the populated folder:
  only the `Generated:` line was printed, exit 0. Pages changed; `foreign.txt`, `notes/x.md` and the page of the gone
  requirement are byte-identical (sha256 equal before and after). No link to the gone page in the new site or single page.
  The renamed title appears in its page, in the single page and in the search index.
- Existing options' tests: part of the 281 passed above.

### Check 6, failures
- After breaking one requirement's frontmatter: `Error: <proj>: missing or invalid mapping frontmatter. Every .md file under tiers/ is a requirement...`
  exit 1; the sha256 list of the HTML tree is identical before and after.
- Path errors: `Error: --html-single: out\adir is a folder, not a file.` exit 1; `Error: --html-site: out\afile is a file, not a folder.` exit 1;
  missing parent folders are created, exit 0.

### Check 3, output as a whole (this repository, run from the worktree with its GitHub origin)
- 41 pages, 239 internal links, all end at an existing `index.html`; no duplicate id, no missing fragment.
- External hosts: only `github.com` (402 anchors, none loaded). No script, image, stylesheet or frame loads from the
  network; no `fetch` or XHR in `viewer.js`; no owner e-mail, absolute path or user name in the 45 files.
- All 107 entries of `search-index.js` resolve to an `index.html` (File 67, Behaviour 32, Use case 5, Area 3).
- `single.html`: no duplicate id, no script, no link, no `url()` or `@import`, no other file referred to (14,388 characters).
  The footer commit link is `.../tree/bdf7de3f90d2704535158a92b8719d8cc0393330`.

### Check 2, uncited paths
- On the shipped StRS-OKFSCHEMA-OKFREQ-001: 3 paths (7 circles), 4 plain lines; no two circles share a position, every step has its line.
  The other four shipped use case maps have no duplicate circle position.
- Prepared mixed, shared and looping paths: covered by tests I ran (in the 281); I did not build my own prepared paths.

### Checks 1, 5, 7, 8, 13, 14, from tests only
- I ran the test files listed above (281 passed). The ones that match the spec: `test_html_single_alone_writes_only_that_file`,
  `test_existing_site_folder_keeps_foreign_and_stale_files`, `test_retired_behaviours_do_not_decide_a_use_case_in_any_mode`
  (JSON says missing, HTML says tested, in each mode), `test_supersede_replacements_are_named_and_linked` (1 and 3
  replacements), `test_pages_show_live_markers_not_the_stale_frontmatter_lists`, `test_this_repository_main_paths_are_laid_out_without_overlap`,
  `test_diagram_counts_equal_counts_from_the_records_and_the_scan`.
- I did not rebuild my own prepared bundles for the hostile text, the matrices, the other tiers or each retired lifecycle.
  The Studio clone of check 10 did give a real bundle with 606 retired requirements and 14 with several replacements
  (see below), which is the only prepared data I judged myself for check 14's "several replacements".

### Check 12, single page (this repository)
- Order of parts: diagram, a sentence per box, "By area" table, "Every active requirement", "No requirement is retired.", "How to read this page".
- Counts I computed on my own from `core.report` and `core.marker_scan`: 5 use cases, 32 behaviours, 31 code files, 39 test files;
  need markers 31, implemented 31, tested 31, 5 StRS with a test marker. The page shows 5/32/31/31 (links 32/32, 31/31, 31/31, 5/5) and the table's total
  line has the same. 37 active requirements, one line each.
- Pictures: not captured (see above). The prepared bundles (exempt, no use case, use case in another area, retired lifecycles) rest on tests only.

### Check 10, faithful to the Studio (abe058dd)
- Setup, as the spec asks: a clone of the Studio at abe058dd, its repository not written to. Studio side: its own site built from the untouched
  requirements with okf-schema 0.19.0 (664 active requirements, 100 diagrams). New side: a second clone with the 606 superseded
  requirements converted (592 with one replacement, 14 with several; `superseded_by` one path, rest in `replaced_by`; the two properties in
  the clone's base schema); `okfreq validate` on it -> 1336 requirements, 0 errors, 52 warnings; built with the head wheel (681 pages).
- Compared (text after stripping tags; files in `verifier/evidence/studio-compare/`): home, area `block-editing`, use case `lifecycle-sync/StRS-MDOKFSTUDIO-LIFE-025`
  (4 paths and a diagram), behaviour `block-editing/SwRS-MDOKFSTUDIO-BLOCK-014` (replaces a retired one), and a retired requirement with several replacements
  (`SwRS-MDOKFSTUDIO-BLOCK-260`, `StRS-MDOKFSTUDIO-BLOCK-001`).
- Differences that the spec names (accepted): neutral wording instead of Studio, VS Code and CI claims; no site header; areas titled by scope id and
  no "Covers" column; `StRS covered` 7 of 102 against 2 of 102 (Q20); test-tag words (`unit`, `visual`) removed; the diagram is Mermaid source with
  "The diagram could not be drawn; its source is shown above." without JavaScript; "Replaces" section naming the retired requirement; the page title
  is the folder name (30 requirements carry another `project:`); the example behaviour on the home is the first active one with a scenario, code and a test.
  Figures that must match do: 7/175 and 27/175 path figures, per-area table, the metro SVG structure of LIFE-025 (same tags and classes).
- **Difference the spec does not name, FAILED:** the "Implemented in" and "Tested by" lists. The Studio lists files alphabetically (it read its
  generated frontmatter lists, which `update-coverage` sorts). The new pages list them in the scan order of `report()` (`implementation.files`, `tests.files`
  from `marker_scan`), because `html_model.py:775-776` copies them with no sort and `core.py` walks `location.rglob("*")`
  (about line 2064) without a sort. Seen on `SwRS-MDOKFSTUDIO-BLOCK-014` and `-260` (for example `src/core/render/...` before `src/core/preview/styles/...`;
  `test/page...`, `test/session...`, `test/visual...` before `test/core...`), and on 3 of 222 file lists on this repository's own site
  (`SwRS-OKFSCHEMA-OKFKB-006`: `formatter.py`, `validator.py`, `okfkb/derivations.py`; `SwRS-OKFSCHEMA-OKFREQ-002`; `SwRS-OKFSCHEMA-OKFREQ-008`).
  The order inside one folder follows the file system (`rglob`), so it can differ between hosts, against "Host: the content does not depend on it".
  I have not run it on a POSIX host, so the host dependence is a reading of the code, not a measured difference.
- A second difference, minor, not named in the spec: the map sentence now reads "...a step that has a pill is a behaviour (SwRS) with its own tests; a plain line has none yet."
  on every use case page, also where every step but the last cites a behaviour. Listed for the Driver to place or name.

### Surfaces (spec section 7), reviewed by reading the diff
- Docs `docs/source/reference/okfreq-cli.md` (HTML reports section) matches what I ran: no script in the single page, files of the site, `mermaid.min.js` only
  with a diagram, overwrite without warning and no delete, folder/file errors, folder names refused, missing parents created.
  No `versionchanged`/`0.20.0` text; `pyproject.toml` is 0.19.0 (nothing to check).
- `examples/okfreq-examples/dist/` holds only the three report files in git; no HTML is checked in; `.gitignore` adds `dist/requirements-report.html`.
- New SwRS-OKFSCHEMA-OKFREQ-016 and the log entry are in the diff; `okfreq validate` / `lint --check` / `update-coverage --check` are clean (above).
- Skills (`skills/okfreq/references/operations.md`, `skills/okfreq-gardening/SKILL.md`), the shipped requirements guideline and its installed copy, `showcase.py`,
  `justfile`, `requirements/config.yml`, README and the tutorial are in the diff; I read their diff lines, I did not run the skills.

## The PR description as a claim (PR 80)
- It renders (plain Markdown, no image, no table). It matches the diff on the options, the in-memory build, the overwrite rule, the retired-behaviour difference, SwRS-016, docs, skills, guideline, showcase, justfile, `.gitignore` and feature map.
- **FAILED, a stated fact without proof:** "The wheel grows from 278,317 to 1,991,488 bytes". My build gives 278,317 and 1,992,458.
- **FAILED, gaps left:** the three `**UNVERIFIED:**` lines are still true after my pass: acceptance test (I could not run it either), Studio comparison and browser
  rendering, single-page layout and the SVG label. The Studio comparison is now done by me (above); the browser parts are not. The line about the Studio comparison
  is stale in its first half and must be rewritten.
- **FAILED, no screenshot line:** the change shows a visible page, there is no image and no `No screenshot: <reason>` line, and no before/after pair listed.
- Review box: the `Checklist` has no Review box and no Driver note of an approved pass; nothing is checked that should not be. "My changes generate no new warnings" is unchecked, which is consistent with the gate (no warning count shown).
- No decision is invented or dropped that I could find; no STALE mark is left; the head did not move past this proof.

Wording: PR 80 "Known gaps": "comparison with the Studio's own site, and rendering in a browser (...), are not yet shown." -> "the browser rendering (Search, History, Play, maps, Mermaid diagrams, reading without JavaScript) is not yet shown; the Studio comparison is in the Verifier's proof." (once the Driver has the proof)
Wording: PR 80 "Description": "The wheel grows from 278,317 to 1,991,488 bytes" -> "The wheel grows from 278,317 to 1,992,458 bytes" (or the figure the Driver measures again)

## Evidence files
- `verifier/evidence/before-after.md` (pairs, base SHA, after SHA, how to reproduce, what was not captured).
- `verifier/evidence/studio-compare/` (unified diffs and stripped texts, six pages).
- No images.

NOT VERIFIED
