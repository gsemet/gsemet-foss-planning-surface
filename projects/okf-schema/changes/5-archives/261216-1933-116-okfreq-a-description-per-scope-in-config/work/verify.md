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

## Case 7: browser look at 1200 px and 390 px (second pass, judged 324415a)
The `preview_*` tools are still not in my tool list. The pages were captured by the Driver (`evidence/home-1200.png`, `evidence/home-390.png`, `evidence/area-390.png` in the CR folder), site built from this repository's requirements with `core` set `apart: true` in a disposable copy. I opened each image as an image:
- `home-1200.png`: header, three-layer card, "Areas" list with Knowledge base and Requirements (swatches orange and magenta), each description shown in full on two lines (inline `okfkb` and `okfreq` code), then the heading "Other areas" and a second list (same columns) with Validation and formatting, a grey swatch, its description in full (two lines, `okf-schema` code). Readable, nothing cut. No username, no home folder, no URL bar.
- `home-390.png`: single column; Areas list: each row has title on the first line with the counts, the description below it across the width, wrapped on 3 or 4 lines, complete ("...and the skills that install and use them.", "...and the reports built from them."). "Other areas" heading, header row and grey swatch are visible; the capture ends at the bottom of the window, so the first row of that list is cut by the viewport (title wraps to "Validation and..."), its description is NOT in the image. Nothing else is cut. No username, no home folder.
- `area-390.png`: breadcrumb `Areas / Validation and formatting`, grey swatch `Area core`, h1, the description as lead in full (inline code `okf-schema` converted), counts line, use-case timeline. Readable, nothing cut or clipped. No username, no home folder.
- The PR carries the same three images: `curl -sL <asset url> | sha256sum` of each of the three user-attachments URLs equals `sha256sum` of the three files in `evidence/` (`bf06fba5...` home-1200, `05c8d5de...` home-390, `e1381435...` area-390); all return HTTP 200, `image/png`.
- Rebuilt by me: `okfreq generate-report <work/scratch/preview/req> --html-site <dir>` with the head's console script (`.venv/Scripts/okfreq.exe` of the Driver's worktree, at 324415a, exit 0 for the build). Compared with `work/scratch/preview/site`: `viewer.css` identical, `index.html` and `core/index.html` differ only by the generated timestamp and commit in the hint and footer lines. Home HTML: first `.areas` block holds Knowledge base (`#c2410c`) and Requirements (`#be185d`), then `<h3>Other areas</h3>`, then a second `.areas` block with Validation and formatting, swatch `#78716c`, and each `<span class="desc">` carries the complete converted sentence. CSS: `.arow .desc{font-size:13.5px;color:var(--soft);overflow-wrap:anywhere}` (no `nowrap`, no ellipsis, no clamp, no `overflow:hidden`; the `-webkit-line-clamp` rules in the file belong to `.stop .need` only); `@media (max-width:760px)` `.arow{grid-template-columns:12px minmax(0,1fr) 62px 80px}`, description `grid-column:2/-1;grid-row:2`, hidden only by `.arow .desc:empty{display:none}`. The area page lead is `.lead{font:18px/1.55 var(--serif);max-width:760px}`, no clamp.
- Own capture attempt: headless Chrome with `--window-size=390,1500` rendered a layout wider than 390 px (the page was clipped on the right, a browser minimum width), so it is not a 390 px capture; discarded, kept nothing.
- Limits: the description of the "Other areas" row at 390 px is judged from the CSS (same `.arow` rule as the first list, which the capture shows wrapping in full) and from the 1200 px capture, not from an image of that row; the images are the Driver's, not mine; one browser engine. PROVED for readable descriptions, neutral colour and the images' look; the one limit above.

## Pull request description, as posted (draft #91, head 324415a, read with `gh pr view 91 --repo gsemet/okf-schema`)
- Renders: sections, bullets, three images that resolve (HTTP 200) and are the evidence files (hashes above), each caption names `324415a`. No Review box, no `STALE`, no `UNVERIFIED`. `headRefOid` is 324415a1d290613d7538c33fbb08e53b83c4280b, equal to the worktree head.
- Claims against proof: W005, errors on wrong values, `Title`/`Description` columns only when described, JSON keys as source text with `format_version` 3, escaping and `http(s)` links only, neutral `#78716c`, "Other areas": cases 3-6, hostile markup; "a project that describes no scope sees no difference": case 2; search reads the description: case 3; README and spec unchanged: diff (not in the 43-file stat); the four Human decisions equal the spec's decisions 7, 8, 15 and the Markdown/plain-title one; `just preflight` box (at 324415a): gate pass at 324415a (case 8); tests, docs boxes: diff and tests. "Before (f9d4df9) the same pages showed the bare identifiers `core`, `okfkb`, `okfreq` with an empty description cell": `git show f9d4df9:requirements/config.yml | grep -c "title:\|description:"` -> 0 and case 2 (undescribed scopes render identically at base and head). CI at 324415a: `preflight (3.12)`, `preflight (3.13)`, `cross-platform (windows-latest)` SUCCESS; `cross-platform (macos-latest)` QUEUED at my reading (not mine to run).
- Faults (all wording, none changes the verdict):
Wording: Checklist: "- [ ] My changes generate no new warnings" -> "- [x] My changes generate no new warnings" (proof: `okfreq validate requirements` on the repository -> `38 requirements, 0 errors, 0 warnings`, `lint --check` exit 0, gate pass at 324415a)
Wording: Deliverables: "The site built from this repository's own requirements, with the `core` scope shown apart." -> "The site built from this repository's own requirements, with the `core` scope shown apart in a temporary copy of the configuration (the repository's `requirements/config.yml` does not set `apart`)."
Wording: Deliverables: "" -> "Before (f9d4df9) images of the same three pages, captioned `f9d4df9`, to complete the pairs; the text above describes the before and I proved it, but the pair is not attached."
Wording: Deliverables: "![Home page at 390 px, after 324415a](...)" -> "a 390 px home capture scrolled to show the whole \"Other areas\" row (its description is cut by the window in the current image)"

## Probes and cleanup
No server, board or background task started. My scratch site (`work/verifier/scratch-site`) and the discarded Chrome capture are removed; the temporary Chrome profile was removed; I created no worktree this pass (I used the head's existing `.venv` console script; `git status --short` of the worktree empty).

VERIFIED
