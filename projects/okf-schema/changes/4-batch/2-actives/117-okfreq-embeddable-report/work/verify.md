# CR-117 verification, second pass (delta 707654a -> 7074ac8)

Head: 7074ac8a4b6750c7460b8b6b387678d8f29a3525

Verdict: VERIFIED. F1 (pre / code look differs from base) is fixed.
- Computed styles, head vs base be821d7, 5 pages, 1280 and 500 px, History 0 and 1: 0 differences on 4 pages; the 5th (use case page) differs only on Mermaid-generated ids and path data.
- Chunk bodies match base on `pre`, `pre code`, inline `code`, `blockquote`.
- Host tests, token overrides, class rules: unchanged PASS. `--okfreq-paper` colours code blocks and is documented.
- Test 11: code blocks follow the agent's dark and light themes; no regression, one note below.
open: none
Note: the agent's `python http.server` (PID 33604, port 18417) was no longer listening when I started this pass (not stopped by me). Mine (18652) are stopped.

Judged at 7074ac8 (PR 92), base be821d7 (detached worktree `okf-schema.worktrees/batch-02-CR-117-base`, left in place).
Interdiff 707654a..7074ac8: `viewer.css` (pre rule, blockquote margin), `tests/test_okfreq_html_stylesheet.py`, 2 doc rows, CHANGELOG. CI at 7074ac8 (Driver's note, `gh pr checks 92`): preflight 3.12/3.13, windows, macos pass; long gate pass (`work/gates/20261217-113955.log`, "result: pass at 7074ac8a4b6750c7460b8b6b387678d8f29a3525"). Test suite not run by me (CI owns it).
Tools: Playwright on Chromium, 127.0.0.1 static server on 18652 (stopped); scripts in `work/verifier/` (`t5_site3.py`, `t5_site4.py`, `t5_chunks.py`, `t5_general.py`, `t5_custom.py`, `t5_hover.py`, `t5_some.py`, `t5_paper.py`, `t5_btn.py`, `t5_js.py`, `t5_beh.py`, `t11_pre.py`), outputs under `run2/` and `run/`.

## F1 fixed: `--html-site` pages look the same as before (test 5)
Commands: base `PYTHONPATH=<base>/src` and head, `okfreq generate-report examples/okfreq-examples --html-site run2/basesite|run2/site`, then `t5_site3.py` (all computed styles of `html, html *`, `--*` custom properties ignored, `site.css` link and wrapper div dropped).
Output (1280 and 500 px, History 0 and 1, every combination):
- `index.html`, `Core/index.html`, `SwRS-CORE-001`, `SwRS-CORE-002`: `style diffs 0`, same element counts (237, 52, 112, 99).
- `Core/StRS-CORE-001/index.html`: 14 diffs, all `stroke` (9), `marker-end` (3), `d` (2): `url("#mermaid-<timestamp>...")` ids and bezier path data. `t5_site4.py` lists them: no other property. Noise (Mermaid renders new ids and path curves per load).
- Before (707654a): 58 diffs on the home page and 119/125 on the use case page, including every `pre`; now 0 there. `pre`, `pre.mermaid` and `code` in `pre` therefore match base on font-size, line-height, padding, margin, background (they were in the 0-diff set; sampled in the chunk run below: 12.5px, 18.75px, padding 10px 12px, margin 12.5px, rgb(251,248,241)).
Chunk bodies (`--html-chunks run2/chunks`, base has no such option, so compared to the base site pages): `viewer.css` of chunks equals that of the site. Body inserted in a bare page with `viewer.css`, `t5_chunks.py`, selectors `pre`, `pre:not(.mermaid) code`, `:not(pre) > code`, `blockquote`, 2 pages, 1280 and 500 px: `diffs 0` on the home page (18 elements) and on the use case page (3) once `mermaid.min.js` is loaded as on the site; without Mermaid loaded, only `line-height` and `color` of the unrendered `pre.mermaid` differ (Mermaid's own stylesheet; noise).

## Items re-run (the CSS change could touch them), head 7074ac8
Hosts rebuilt from the new chunks (`host_build.py`, 31 hosts).
- Host elements with and without `viewer.css`, both load orders, 4 pages, wide and narrow: only BODY height (content size) differs (`t5_general.py`).
- General host rules (`*`, `ul`, `a`, `h2`, `html body ul li a`, body text): both orders, 4 pages: 0 report diffs except `font-family` on invisible SVG elements (title, desc, rect, g, path), as at first pass; `t5_paper.py` shows no non-`font-family` diff on the home and use case pages.
- Token overrides: wrapper `--okfreq-bg`, `.sw` colour, search box colours replaced, both orders. `--okfreq-paper: #654321` now gives every `pre` `rgb(101, 67, 33)` (`t5_paper.py`, both orders, both pages); inline `code` keeps `rgb(237,230,218)` (its own `--okfreq-code-bg`). Documented: `docs/source/reference/okfreq-report-formats.md:346` and `skills/okfreq/references/embedding.md:246`, "`--okfreq-paper` | the background of cards, rows, tables and code blocks".
- Class rules win in both orders (`.brow`, `.eyebrow`, `.lead`, `.hint`, print, narrow, hover). Limit (`.content h2`, `a:visited`) and its documented correction: same results. `.btn:hover` rule: wide OK; the 500 px "hover fail" is the Search button being hidden in the narrow header (as at first pass).
- Display rules: retired entries hidden with History off, shown on; closed search stays `display:none`. Hidden hint / map read / legend: no error. `a:hover` analogue: `limit` 21px, `corr` inherit 16px (`t5_hover.py`).
- Behaviour (`t5_beh.py`): History on/off persists across pages, Search by button and `/` opens, Escape closes, results follow, Play moves the token and resets, `data-okfreq-slash` off leaves `/` to the host; no JS error (only `/favicon.ico` 404). Script step `somectl_btn` timed out because `/` had already opened the search box over the button (script assumption); redone by hand in `t5_btn.py`: button click works, no error, Escape closes.
- JS off (`t5_js.py`): text readable, Play hidden, Mermaid source readable, retired hidden with `viewer.css`; `viewer.css` left out: svg at 1200, list at 500.
- Not re-run, unaffected by the change (carried from 707654a): C checks (manifest schema, `--html-chunks` writes only its folder), `a:visited` UNVERIFIED (Chromium masks it).

## Test 11, the agent's site, against the head `viewer.css`
The agent's `host/viewer.css` was a copy of the old chunks. I copied the host to `run/agent11head` (head `viewer.css`, `viewer.js`, `search-index.js`) and `run/agent11orig` (as delivered) and compared with `t11_pre.py`, dark and light, 3 pages, 1280 px; no page error.
- `pre`, `pre code`: font-size 16 -> 12.5px, line-height 24.8 -> 18.75px, padding 16 -> 10px 12px, margin 16 -> 12.5px: the base's look, wanted.
- Background of `pre`: dark `rgb(38,42,50)` (`--okfreq-code-bg`) -> `rgb(28,31,37)` (the agent's `--okfreq-paper` #1c1f25), light `rgb(237,230,218)` -> `rgb(255,255,255)`; text colour unchanged (dark `rgb(232,230,225)`, light `rgb(36,34,31)`). So the blocks still follow the agent's themes and stay readable. Consequence, not a bug: the base's pre background is the paper colour, so the agent's `--okfreq-code-bg` no longer drives `pre` (still drives inline `code`); in the dark theme the code block is the card colour, outlined by the border.
- The agent's own overrides (fonts, square corners, 2-column lists, header, footer) untouched by this change; no other element differs.
- Pictures looked at once each, no username or home folder visible: `evidence/a11-head-dark-index.png`, `evidence/a11-head-dark-Core_StRS-CORE-001_index.png`, `evidence/a11-head-light-index.png` (code blocks readable, dark and light).
- Delivered-files identity (first pass) is not repeated: only `viewer.css` changed in the interdiff.

## Earlier results carried (from 707654a)
Hidden-element tests, wrapped/moved report, no-controls cases, spec points of test 11 (header/footer on 5 pages, serif, dark/light, 2 columns, no horizontal overflow at 500, no `!important`, 0 broken links), C checks. The agent gaps listed at first pass stand (fragile regex on heading text, Mermaid not shipped by design).
`evidence/home-example-*.png` and `evidence/ucd-*.png` are the F1 failure pictures of 707654a, kept as before-fix proof only.

## UNVERIFIED
- `a:visited` computed style (Chromium masks it); the same-specificity `a:hover` analogue passes.
- The message when the manifest format number is 2: outside my brief.

## Housekeeping
Servers: mine on 18652 (twice) stopped, confirmed no listener (only TimeWait entries). PID 33604 on 18417 not listening at start of this pass, not started or stopped by me.
