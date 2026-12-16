Head: 324415a1d290613d7538c33fbb08e53b83c4280b

# Verification of CR-116 at 324415a (PR 91, draft)

Method: two detached worktrees of my own (base f9d4df9 = origin/main, head 324415a), each with `uv sync --all-groups --python 3.13`; real `okfreq` console scripts of each; disposable bundles under `<scratch>/b/` (scratch folder of this CR, removed at the end). The Driver's worktree was not touched. Every claim below was judged at 324415a unless it says base.
Notation: `H` = head `okfreq`, `B` = base `okfreq`. Paths shortened to `<scratch>`.

## Case 1: shipped default (judged 324415a)
- `B init c1b/requirements` and `H init c1/requirements`, then `diff` of the two trees: `config.yml` identical ("CONFIG IDENTICAL base vs head"). The only other differences: the shipped guideline gains the 4-line "Choose the scope ... from the description" bullet (spec section 9, scaffold) and `H lint` created indexes.
- `H lint requirements` -> `3 indexes updated`, exit 0; `H lint requirements --check` -> exit 0; `H validate requirements` -> `0 requirements, 0 errors, 0 warnings`, exit 0. No new finding. PROVED.

## Case 2: configured, no scope described (judged 324415a, compared with base f9d4df9)
- Bundle c2: scopes zeta, alpha, Beta, gamma (file order, id_tokens, src/tests dirs), 4 StRS + 2 SwRS made by `okfreq new`, one `@implements_req`/`@tests_req` pair. `B generate-report` and `H generate-report` with `--output-json --output-summary-md --html-single --html-site`.
- Same 18 files in both. With dates replaced by `DATE`: `r.json` SAME, `r.md` SAME, the 11 site pages (home, area, use case, behaviour) and `search-index.js` SAME (colours and order included). DIFFERENT: `r.schema.json` (new optional `title`, `description`, `apart`), `single.html` (one new CSS rule `th .adesc`), `viewer.css` (description-cell rules), `viewer.js` (search also reads the description). Full output: `verifier/evidence/case2-base-vs-head.txt`. PROVED (content, order, colours unchanged; only the stylesheet, script and schema gain).

## Case 3: some scopes described (judged 324415a)
Bundle c3: file order zeta(described), alpha, Beta, gamma(described); `validate` -> `6 requirements, 0 errors, 0 warnings`, exit 0, `lint --check` exit 0 (no finding for alpha/Beta).
- Site home order: Zeta area, Gamma area, alpha, Beta (described in file order, then the others in file order). "Per area" table and single page "By area" table: same order. Markdown "By scope": `zeta | Zeta area | ...` then `Beta` with empty Title/Description cells; columns `Scope | Title | Description | Requirements ...`. JSON: `format_version` 3; `scopes.zeta` has `title` and `description` as source text (`The **last** letter, see ...`), undescribed `Beta` has none; `scan.source_and_test_directories` carries the keys for zeta and gamma.
- Area page: `<title>Zeta area: use cases and behaviours | XMP requirements</title>`, `<meta name="description" content="The last letter, see source_dirs and docs.">` (plain text), `<h1>Zeta area</h1>`, `<p class="lead">` with converted HTML, eyebrow `Area <code>zeta</code>`; undescribed alpha page: eyebrow `Area` with no code, `<h1>alpha</h1>`, default meta description. Breadcrumbs of use case and behaviour pages: `Areas / Zeta area / StRS-ZETA-001`. Addresses stay `zeta/index.html`. Home rows: described row `<span class="name"><a href="zeta/index.html">Zeta area</a></span>` with the description in `desc` (no nested link); undescribed rows keep `<a class="arow" href="alpha/index.html">`.
- Search data: `{"k":"Area","t":"Zeta area","s":"zeta",...,"m":"The last letter, see source_dirs and docs."}`; use cases of the scope carry `"m":"Zeta area"`; `viewer.js` matches `x.t + x.s + x.m`. Single page: group headings `Zeta area <code>zeta</code> <span class="adesc">...converted...</span>`, `alpha` plain; page has no `<script` and no `src=`. PROVED.

## Case 4: all described, one apart (judged 324415a)
Bundle c4 (zeta title+description, alpha description only, Beta title only, gamma `apart: true` title Delivery): `lint` exit 0, `validate` 0 errors 0 warnings.
- Home: first list (Zeta area, alpha, Beta area) then `<h3>Other areas</h3>` and a second list with the same columns holding Delivery, swatch `#78716c`. "Per area" table: Zeta area, alpha, Beta area, Delivery (its place, total 4/2). Colours of the others `#c2410c #be185d #7c3aed` (positions among themselves; the apart scope uses none up). Area page of gamma: `--c:#78716c`, `<h1>Delivery</h1>`, lead converted. Markdown "By scope" lists `zeta` then `Beta` (those with a coverage target). No "Other areas" heading in c3 (no apart scope). The case "only apart scopes" and "first list absent" is covered by `test_a_site_with_only_apart_scopes_lists_them_once` (passed, below). PROVED.

## Case 5: only `description` (judged 324415a)
c4 scope alpha: home row `<a href="alpha/index.html">alpha</a>` + description; page `<title>alpha: ...`, `<h1>alpha</h1>`, `<p class="lead">Only a description here, no title.</p>`, meta description set. PROVED. Title only (Beta): whole-row link as today, no description, name `Beta area`.

## Case 6: described scope, no requirement; wrong values (judged 324415a)
Bundle c6 (`default` and `payments` described, 0 requirements): `lint` exit 0, `lint --check` exit 0, `validate` -> `0 requirements, 0 errors, 0 warnings` exit 0: no W005. Wrong values in the same bundle (`lint` and `validate` both exit 1, one error, no crash), exact lines:
- `title: ""` and `title: "   "` -> `Error: config.yml: scopes.default.title must be a non-empty text`
- `description: ""` and `description: 5` -> `Error: config.yml: scopes.default.description must be a non-empty text`
- `apart: "yes"` and `apart: 1` -> `Error: config.yml: scopes.default.apart must be true or false`
Same three messages with requirements present (bundle c8): exit 1; `generate-report` of that bundle exits 0 (the wrong value is treated as absent, no crash). `title:`/`description: null`/`apart: false` (c10): `validate` `0 errors 0 warnings`, report has no Title column, JSON `scopes: {}`. Files: `verifier/evidence/case-wrong-values.txt`. PROVED.

## W005 (judged 324415a, bundle c7, 7 requirements)
`validate .`, `lint .`, `lint . --check` all print, exit 0 each:
```
W005 config.yml: scopes.beta is described but no requirement has this scope; requirements use BETA, Beta: correct the letter case
W005 config.yml: scopes.delta is described but no requirement has this scope
W005 config.yml: scopes.eps is described but no requirement has this scope
```
(with only `Beta` used: `...requirements use Beta: correct the letter case`). `undescribed_unused` gives nothing. A scope whose only requirement is `draft` gives no W005 (c8, `scopes.BETA` described). Exact text of both forms equals the specification. File: `verifier/evidence/case-w005.txt`. PROVED.

## Hostile markup (judged 324415a, bundle c9)
Title `Z <b>bold</b> & *x* [t](https://e.org)` -> `Z &lt;b&gt;bold&lt;/b&gt; &amp; *x* [t](https://e.org)` in home, heading, `<title>`, breadcrumb, single page. Description with `<script>alert(1)</script>`, `<b>`, `<img src=x onerror=1>` -> escaped text; `**strong**`, `*em*`, `` `<code> & more` `` -> `<strong>`, `<em>`, `<code>&lt;code&gt; &amp; more</code>`. Links: `https://example.org/a?x=1&y=2` and `http://example.org` become `<a href=... rel="noopener noreferrer">`; `javascript:`, `mailto:`, relative, `data:` and a target holding a quote show only their text. `snake_case_word` is not emphasised; unclosed `*mark` stays text. `<script>alert` appears in no page. Meta description and search data: no marks or tags (`Real strong and em and &lt;code&gt; ...`; JSON `<b>`), `viewer.js` escapes with `esc`. Markdown report: description left as Markdown with only `|` escaped (`Pipe \| here and *em* second line.`, a line break became a space), title escaped (`Z \<b\>bold\</b\> \& \*x\* \[t\](https://e.org)`). JSON: source text. PROVED.

## `okfreq scope` and `config-merge` (judged 324415a, c10)
`H config-merge src.yml --path .` -> `Configuration merged; conflicts: 0`; `config.yml` then holds `title`, `description`, `apart: true` of `billing`; `H scope .` prints them; `scope --help` documents them. PROVED.

## Repository files (judged 324415a, worktree v116-head)
- `requirements/config.yml` gains `title` and `description` for `core` ("Validation and formatting"), `okfkb` ("Knowledge base"), `okfreq` ("Requirements").
- `okfreq lint requirements --check --project-root .` -> `0 indexes would change`, exit 0, no W005; with `--check-links` (the just recipe) exit 0; `okfreq validate requirements --project-root .` -> `38 requirements, 0 errors, 0 warnings`.
- `okfreq generate-report . --html-site ... --html-single ...` from the repo: home rows `<a href="core/index.html">Validation and formatting</a>`, `Knowledge base`, `Requirements`, with their converted descriptions. PROVED.
- New SwRS-OKFSCHEMA-OKFREQ-017 (`req_lifecycle: proposed`), -004, -005, -016 amended, `requirements/tiers/log.md` +16 lines: in the diff `f9d4df9..324415a`; every file of spec section 9 is in the 43-file diff stat except `README.md` and `docs/spec/okf-rec.md`, which are unchanged (see Wording).

## Examples (judged 324415a)
- `just refresh-okfreq-examples` in my head worktree: exit 0 (showcase prints `"scope_descriptions": "title, description and apart reach every report; W005 for an unused description"`). Afterwards `examples/okfreq-examples/requirements/config.yml` holds `Core` with `title: Report export` / `description: Selecting rows and writing them as a CSV report for offline review.`; `dist/requirements-report.md` has `| Core | Report export | Selecting rows ... | 2 | 100.0% ...`; `dist/requirements-report.json` has the same keys at lines 13-14 and 66-67.
- `git diff --ignore-cr-at-eol --quiet` -> no content difference against the checked-in files; `git status` lists 6 files modified only for CRLF (autocrlf warnings), not a diff.
- Second run: md5 of all 22 files under `examples/okfreq-examples` before and after the second `just refresh-okfreq-examples`: identical (`diff` empty), exit 0. PROVED.

## Acceptance tests (judged 324415a)
`tests/test_acceptance_okfreq.py`: 4 skipped on Windows (`Acceptance tests run the installed POSIX console scripts`); no WSL here (`wsl -l -v`: Windows Subsystem for Linux not installed). They could NOT be run by me. I replayed the new test's steps by hand through the installed `okfreq` (init, mode `linked-swrs-and-acceptance-paths`, `new strs`, `new swrs`, scopes block `default` apart + `ghost`, `validate`, `generate-report` of the four formats) and ran its assertions in a script: "ALL ACCEPTANCE-TEST ASSERTIONS HOLD". `validate` printed `W005 config.yml: scopes.ghost is described but no requirement has this scope`, exit 0. CI at 324415a (forge check list): `preflight (3.12)` SUCCESS, `preflight (3.13)` SUCCESS (Linux, where they run); `cross-platform (windows-latest)` IN_PROGRESS, `(macos-latest)` QUEUED at my reading.

## Tests (judged 324415a)
`.venv/Scripts/python.exe -m pytest tests/test_okfreq.py tests/test_okfreq_cli.py tests/test_okfreq_html_report.py tests/test_acceptance_okfreq.py -q -n 4` -> `299 passed, 4 skipped` (the coverage floor message is for the partial run, not a failure of a test). The new tests carry `# @tests_req SwRS-OKFSCHEMA-OKFREQ-017#S1..S7` (and -004#S4, -005#S6, -016#S11) markers: listed from the diff.

## Gate (case 8)
- Gate log `work/gates/20261216-190207.log`, first line: `gate CR-116 branch chantier/batch-02/cr-116-okfreq-title-description-and-order-per-s head 324415a1d290613d7538c33fbb08e53b83c4280b`; last line `result: pass at 324415a1d290613d7538c33fbb08e53b83c4280b`; `2116 passed, 15 skipped`.
- `$CHANTIER handoff CR-116`: `[x] long gate passed`; `before first push at 324415a: just preflight at 1fb492d: pass`.
- The Driver's worktree after the gate: `git status --short` empty, HEAD 324415a: preflight produced no diff to review. PROVED.

## Case 7: browser look at 1200 px and 390 px: UNVERIFIED
The `preview_*` browser tools are not in my tool list, so I could not serve the site and capture the home page and an area page, wide and narrow. No image was captured or kept. What I did read (not a look): `viewer.css` `.arow .desc{overflow-wrap:anywhere}` with no `white-space:nowrap` or ellipsis at the wide layout; under `@media (max-width:760px)` the description cell takes `grid-column:2/-1;grid-row:2` and is hidden only when `:empty`. That suggests a readable description but proves nothing about the pages. Needs a pass with a browser.

## Pull request description, as posted (draft #91, head 324415a)
It renders (sections, bullets, fold). Faults:
- The change is visible (home page, area pages, one-page report) and the description carries no `Deliverables` with before/after screenshots and no `No screenshot: <reason>` line; the Known gaps line says "Browser screenshots of the home and area pages are not yet produced". A visible change with neither is NOT VERIFIED (verifier-before-after).
- Unchecked box `I have run just preflight and all checks pass` while its proof is recorded (gate pass at 324415a, CI preflight 3.12 and 3.13 green).
- The specification (section 9) and AGENTS.md ask the change summary to say why `README.md` and `docs/spec/okf-rec.md` are unchanged; the description does not.
- Delivered but unmentioned: the search now also reads a description (`viewer.js`), the `justfile` example recipe change.

Wording: Checklist: "- [ ] I have run `just preflight` and all checks pass" -> "- [x] I have run `just preflight` and all checks pass"
Wording: Description: "- Docs, the okfreq skills, the shipped requirements guideline, this repository's own `requirements/config.yml` and requirement (new SwRS-OKFSCHEMA-OKFREQ-017, amended -004, -005, -016), the examples and the showcase follow." -> "- Docs, the okfreq skills, the shipped requirements guideline, this repository's own `requirements/config.yml` and requirement (new SwRS-OKFSCHEMA-OKFREQ-017, amended -004, -005, -016), the examples and the showcase follow. The site search also finds an area by its description."
Wording: Description: "" -> "- `README.md` and `docs/spec/okf-rec.md` are unchanged: neither names the keys of a scope in `config.yml` (README only routes to the docs, the specification lists `config.yml` as holding scopes without their keys)."
Wording: Known gaps: "- Browser screenshots of the home and area pages are not yet produced." -> "" (and add a `## Deliverables` section with the before and after screenshots of the home page and an area page at about 1200 px and 390 px, captioned with `f9d4df9` and `324415a`, or `No screenshot: <reason>`)

## Probes and cleanup
No server, board or background task started. My two detached worktrees and the scratch bundles are removed before the verdict.

NOT VERIFIED
