# CR-117 verification, first full pass

Head: 707654a7078129ebb08b94089aec97084113e7f9

Verdict: NOT VERIFIED (one claim fails: the `--html-site` pages do not look the same as before).

Judged at 707654a (PR 92). Base: be821d7 (detached worktree `okf-schema.worktrees/batch-02-CR-117-base`, created by me, left in place).
Not run by design: the test suite and the long gate. Cited instead: `gh pr checks 92` at 707654a shows preflight 3.12/3.13, windows and macos all pass (macos after an infra re-run); the long gate passed (`work/gates/20261217-004440.log`, "result: pass at 707654a7078129ebb08b94089aec97084113e7f9").
Tools: Playwright driving Chromium on 127.0.0.1 static servers; scripts and outputs in `work/verifier/` (`run/`, `evidence/`).

## FAIL

### F1. `--html-site` pages look the same as before (spec section 5, Evidence row; test 5)
Command: `okfreq generate-report examples/okfreq-examples/ --html-site <dir>` with base code (PYTHONPATH base/src) and head code, same bundle (`run/basesite`, `run/site`), then computed styles compared on 5 pages, 1280 and 500 px, History 0 and 1 (`t5_site*.py`).
Output:
- `Core/index.html`, `SwRS-CORE-001`, `SwRS-CORE-002`: 0 differences.
- `index.html`: 58 differences. `Core/StRS-CORE-001/index.html`: 119 (1280) and 125 (500); part is Mermaid-generated ids and path data (noise).
- Real regression, on every `pre` (home example card, `pre.mermaid` frame around the diagram) and `code` in `pre`:
  base font-size 12.5px, line-height 18.75px, padding 10px 12px, margin 12.5px, background rgb(251,248,241);
  head font-size 16px, line-height 24.8px, padding 16px, margin 16px, background rgb(237,230,218).
- Cause: head `viewer.css` merges the `pre` rule into `.okfreq-report pre` (about line 91) and lacks the base's later `pre{...}` rule (base line 210) and `code{font:.92em var(--mono)}`.
- Pictures: `evidence/home-example-{basesite,site}.png`, `evidence/ucd-{basesite,site}.png` (larger, darker code blocks and diagram frame).
- The same rule change reaches the chunk bodies. CI has no browser test, so it does not catch this.

## PASS (head 707654a)
- Host elements with and without `viewer.css`, both load orders, 4 pages, wide and narrow: only body height differs (content size).
- General host rules (`*`, `ul`, `a`, `h2`, `html body ul li a`, body text): the report is unchanged in both orders. Only `font-family` on invisible SVG graphic elements differs. Minor: with `font-family:monospace` on `*`, Chrome shrinks the root to 13px so rem-based `pre`/`code` padding shrinks.
- Tokens `--okfreq-bg`, `--okfreq-paper`, `--okfreq-area-1`, `--okfreq-link` replace colours on wrapper, swatch and search box, both orders.
- Class rules win in both orders (`.brow`, `.eyebrow`, `.lead`, `.hint`, print, narrow, hover). Known limit shown and the documented correction works (`.content h2`, hover rule).
- `.brow{display:grid}` keeps retired entries hidden with History off; `.search{display:flex}` keeps the closed search hidden.
- Hidden hint, map read and legend: script runs without error, Play works. Wrapped and moved report: History, Search, Play work.
- `viewer.css` left out plus the documented rules: History, Search, Play, `/` and Escape work; svg at 1200 px, list at 500 px.
- Behaviour: History hides/shows and persists (`okfreq-history`); Search opens by button and `/`, finds "export", follows a result, Escape closes; Play moves `.tok` and resets; no console errors (only `/favicon.ico` 404). `data-okfreq-slash="off"` leaves `/` to the host. No controls, some controls, no box, no results: no error.
- JS off: body reads, Play hidden, Mermaid source readable, retired entries hidden with `viewer.css`.
- C checks: `manifest.json` validates against `manifest_schema()`; checked-in `requirements-manifest.schema.json` equals `manifest_schema()`; checked-in manifest equals the command output (date and version aside) and holds a diagram, a retired requirement and a scope whose `description` differs from `description_html`; `--html-chunks` run from a scratch cwd writes only its folder, worktree stays clean; no `mermaid.min.js` or schema in the folder.

## Test 11, the agent's site (`work/scratch/agent11/host`, served by me)
All request points met: own header and footer on all 5 manifest pages with History and Search in the header; Georgia serif body with mono for code; dark theme with lighter scope colours and a light theme kept across pages; `.blist` 2 columns at 1280, 1 at 500, no horizontal overflow at 500 on home, scope, use case and behaviour pages; no visible link to a test file (residual: the home example card shows `tests/test_export.py:14` as text, search results list test file names as text); square corners (only an invisible Mermaid tooltip has 2px); diagram drawn (4 nodes) in both themes; `/` opens the site's menu, the button opens the report search; 5 pages return 200, 0 broken internal links, no console errors; no `!important` in the host stylesheet or scripts; delivered files (`viewer.css`, `viewer.js`, `search-index.js`, manifest, 5 bodies) identical to a fresh generation.
Agent gaps judged: (1) test-file lists keyed on heading text by regex, no stable class: works but fragile, a contract gap worth noting; (2) Mermaid not shipped: by design (spec decision 11); (3) no radius setting, solved with rules: fine; (4) narrow screen and Core scope page unchecked by the agent: I checked, they pass.
Evidence: `evidence/agent11-*.png`.

## UNVERIFIED
- `a:visited` computed style: Chromium masks it for privacy. The same-specificity `a:hover` analogue was tested and passes.
- The message when the manifest format number is 2: outside my brief.

## Housekeeping
- Pictures kept in `evidence/` were each looked at once; none shows a username or home folder. Unlooked pictures were deleted.
- My servers (18652, 18653) are stopped and silent. The agent's `python http.server` on 127.0.0.1:18417 (PID 33604) is still listening; not mine, not stopped.
