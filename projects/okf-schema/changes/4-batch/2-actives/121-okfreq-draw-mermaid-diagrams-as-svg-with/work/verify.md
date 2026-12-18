# Verify CR-121: NOT VERIFIED
Result: NOT VERIFIED (2 failed claims, 4 UNVERIFIED)
Head: 3982c381fbef971cbed73e18ed7017323afa2939
Failed: check 3 (no literal colour): every state diagram keeps `.statediagram .edgeLabel{color:red;}` (21 of Studio's 104)
Failed: check 12 (Studio's cream by variables only): sequence sample differs 3.06% of pixels (limit 1%) against Studio's own themeVariables
UNVERIFIED: check 4 on Linux (byte comparison): CI only; on this Windows host the example SVG matched anyway
UNVERIFIED: check 15 (GitHub Pages merge, Read the Docs build) and check 18 beyond the forge list: not runnable here
UNVERIFIED: check 17 (Q15/Q16 case): deliberately not implemented, so n/a unless Read the Docs fails
Note: check 10 passes on its security half (no `<script`); Mermaid keeps `<b>` as bold markup and drops the script text
open: the two failed claims above
Wording: not judged (no PR description pass requested)

All runs below: worktree at 3982c38, real Chromium via Playwright 1.66, Windows host, `uv run --no-sync`; scratch files in `work/scratch`.

## Claims

### Check 1 three kinds: PASS at 3982c38
Bundle `work/scratch/b3` (flowchart with `[(db)]`, `{{decision}}`, labelled and dotted links; a sequence and a state sample of `studio_mermaid_samples.md`), command `okfreq generate-report b3 --html-site --html-chunks --html-single`, exit 0; `an.py` output: site, chunks each 3 pages `figs 1 role=img 1 pre.mermaid 0`; single page `figs 3 pre.mermaid 0`; no `mermaid.min.js` anywhere (`find o3 -name 'mermaid*'` empty); site pages hold no `mermaid.run(`.

### Check 2 Studio's 104: PASS at 3982c38 (colour part: see check 3)
`all104.py` calls `draw_diagrams` on the fixture: `diagrams 104`, `drawn 104`, kinds sequence 74, stateDiagram 21, flowchart-v2 9; `role="img"` on all, `ids not prefixed 0`.

### Check 3 no literal colour: FAILED at 3982c38
Same run: `hex/rgb literals {}` but `named colour in colour position {'red': 21}`, `diagrams with color:red 21`. Context in the chunk of a state use case: `#ucd-StRS-CORE-003 .statediagram .edgeLabel{color:red;}`. Spec: no named colour other than `none`, `transparent`, `currentColor`. The computed colour of the edge labels is black (a later okfreq rule wins, `red.py`), so the look is right, but the drawing still holds a literal colour and the host cannot reach it. The repository's own colour test only looks for `white|black`, so it does not catch it. Defaults equal `viewer.css` values: `--okfreq-ink:#000000`, `bg #ffffff`, `line #d9d9d9`, `soft #595959`, `quote-bg #f5f5f5`, `paper #fafafa` (grep of `viewer.css`).

### Check 4 same SVG: PASS here, Linux UNVERIFIED
Two runs on this host: `two runs identical: True`. Drawing of `StRS-CORE-001` equals `examples/okfreq-examples/dist/requirements-use-case-diagram.svg` (`True`, file adds one trailing newline). Linux byte comparison and the macOS/Windows skip: forge list at 3982c38, `preflight (3.12)`, `preflight (3.13)`, `cross-platform (macos-latest)`, `cross-platform (windows-latest)` all `pass` (`gh pr checks 97`).

### Check 5 ids: PASS at 3982c38
104 drawings: 0 ids not starting with `ucd-<ID>`; single page of 3 drawings: 75 ids, 0 duplicates.

### Check 6 text alternative: PASS at 3982c38
With `accTitle`/`accDescr`: root `... aria-describedby="ucd-StRS-CORE-001-chart-desc-ucd-StRS-CORE-001" aria-labelledby=... role="img"`, `<title>My accessible title</title>`, `<desc>My description</desc>`, no `aria-label="`. Without: `aria-label="Use case diagram of StRS-CORE-001: Export a report" role="img"`.

### Check 7 no browser: PASS at 3982c38
Both modes (playwright unimportable via `nopw.py`; Chromium failing via `PLAYWRIGHT_BROWSERS_PATH` empty folder): rc=0, warning count 1 on stderr, site has 3 `<pre class="mermaid">` pages, `mermaid.min.js` beside the site, `mermaid.run(` loader in 3 pages, chunks and single page keep the source, no `mermaid.min.js` in chunks. Bundle without a diagram, both modes, with and without `--require-diagrams`: rc=0, no output.

### Check 8 `--require-diagrams`: PASS at 3982c38
Both failure modes: rc=1, `Error: okfreq: --require-diagrams: the use case diagrams are left as Mermaid source: install okf-schema[diagrams] ...`, output folder not created. With the browser (examples bundle, `--require-diagrams`): rc=0, all outputs written.

### Check 9 refusal: PASS at 3982c38
Fence `flowchart LR\n  a -->`: rc=1, `Error: Cannot draw the use case diagram of StRS-CORE-001 (b9/tiers/strs/StRS-CORE-001.md): Parse error on line 3: ...`; `o9` not created.

### Check 10 hostile text: PASS with a note at 3982c38
Label `<script>alert(1)</script> <b>bold</b> & more`: `<script in figure: False` in chunk and single page. Text does not read exactly as written: Mermaid's strict mode drops the script text and keeps `<b>bold</b>` as bold markup (`<p><b>bold</b> &amp; more</p>`); the repository test only asserts `bold` and `more`. Judged as Mermaid's own behaviour, not okfreq's.

### Check 11 manifest: PASS at 3982c38
`format_version` 1; `pages[].diagram` equals the fence of `StRS-CORE-001.md`; the checked-in `requirements-manifest.json` equals the written one apart from `generated_at`/`generated_by`.

### Check 12 Studio's cream by variables: FAILED at 3982c38
`cream.py` draws each sample with Studio's exact `themeVariables` of `02-answers.md` (8 keys) and as okfreq in a page that sets only the six variables to the cream column: stateDiagram 0.040%, flowchart 0.808%, sequenceDiagram 3.059% (limit 1%). Cause, seen in `evidence/StRS-MDOKFSTUDIO-EDIT-016-*.png` below: Studio's own drawing has a yellow note and dark message arrows (Mermaid derives them); okfreq draws a cream note and grey arrows. The repository test `test_studios_cream_by_variables_matches_studios_own_drawing` passes because its Studio side adds `noteBkgColor` and `signalColor`, which are not in Studio's themeVariables. Acceptance wants the same cream look as today.
Look of the two pictures (`verifier/evidence/StRS-MDOKFSTUDIO-EDIT-016-studio.png`, `...-okfreq.png`): opened once each; no username or home folder in either.

### Check 13 dark: PASS at 3982c38
`pytest tests/test_okfreq_html_diagrams.py -k "cream or dark"`: 2 passed (run because this CR adds those tests; the spec's computed-style check).

### Check 14 single page: PASS at 3982c38
`<h2>Use case diagrams</h2>` after the table and the retired-count line; three `<h3><code>ID</code> Export a report</h3>` in table order 001, 002, 003; no `<script`, no external `src`/`href`. A bundle without a diagram: `grep -c "Use case diagrams"` is 0.

### Check 15 own report: PARTLY PASS at 3982c38, rest UNVERIFIED
`okfreq generate-report requirements --html-site own --require-diagrams`: rc=0; page `okfreq/StRS-OKFSCHEMA-OKFREQ-001/index.html` holds `<figure class="ucd"><svg ... role="img"`, 0 `mermaid.min.js`. `okfreq lint requirements --prose --check-links --project-root .` shows `0 indexes updated`. The diagram's labels come from the "Main paths" text (stable identity, generated coverage, gaps and drift). GitHub Pages publishing and the Read the Docs build: not runnable here.

### Check 16 docs build strictness: PASS at 3982c38
`run_okfreq` on the examples bundle with an empty Playwright browser folder: `ExtensionError okfreq report: okfreq generate-report failed: Error: okfreq: --require-diagrams: the use case diagrams are left as Mermaid source ...`; with the browser: `no error`. The Q15 half (`READTHEDOCS`): not implemented, see check 17.

### Check 17: UNVERIFIED
Q15/Q16 case only; nothing in the diff for `READTHEDOCS` or a copied `mermaid.min.js`; applies only if Read the Docs cannot run Chromium (unknown here).

### Check 18 CI: forge list PASS, rest UNVERIFIED
`gh pr checks 97` at 3982c38: preflight 3.12/3.13, cross-platform macOS/Windows pass; `publish-requirements-site`, `tag-release` skipping. `ci.yml` and `.readthedocs.yaml` read in the diff: Chromium installed, `--require-diagrams` on the publishing job. Local failing case: check 8.

### Check 19 docs and skill: PASS at 3982c38
Gate log `work/gates/20261218-084641.log`, first line `gate CR-121 branch ... head 3982c381fbef971cbed73e18ed7017323afa2939`, last line `result: pass at 3982c381fbef971cbed73e18ed7017323afa2939` (runs `just preflight` including `just docs` and the docs tests). Built wheel (`uv build --wheel`): contains `okf_schema/skills/okfreq/references/embedding.md`, `operations.md`, `html_assets/mermaid.min.js`; metadata `Provides-Extra: diagrams`, `Requires-Dist: playwright>=1.66.0; extra == 'diagrams'`.

### Check 20 preflight: PASS at 3982c38
Same gate log (`just preflight` pass) and forge checks above.
