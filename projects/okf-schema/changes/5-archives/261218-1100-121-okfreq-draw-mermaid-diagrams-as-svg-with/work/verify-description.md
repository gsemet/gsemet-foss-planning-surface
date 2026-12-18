# Description pass CR-121: VERIFIED (repeat pass)
Head: 78dcfaeb196910fccf448629b10a22f45222efa9
open: none

## Repeat pass at 78dcfae (posted body re-read with `gh pr view 97 --repo gsemet/okf-schema`, headRefOid 78dcfae)
- Named colour bullet: posted now reads "replaces every CSS named colour Mermaid writes by the closest drawing variable, and seeds `Math.random`; both are needed for no literal colour and identical output"; matches `css_colours.py` (148 names) and `html_diagrams.py` at 78dcfae. Fixed.
- `css_colours.py` listed under Changes: yes, with its description. `git ls-files` shows the file at the head. Fixed.
- "change specification's table" wording applied.
- Nothing else changed: `diff` of the posted body against work/pr-body.md differs only by one trailing blank line. Head did not move, so the first pass's other PASS items carry from 78dcfae.

## First pass (carried, superseded)
## Judged at 78dcfae (posted body read with `gh pr view 97`; equals work/pr-body.md apart from trailing newline and title/SHA lines)

### FAILED: named colour mapping understated
Posted: "The drawing seeds `Math.random` and maps the named colours `black` and `white`". At 78dcfae `src/okf_schema/okfreq/css_colours.py` (new, 74 lines, 148 CSS named colours) and `html_diagrams.py` (`_named`, `_named_in_markup`, imports `NAMED_COLOURS`, `KEPT_NAMES`, `closest`) rewrite every named colour in a colour property to the closest variable (the round-2 fix for `color:red` in state diagrams; verify.md check 3). A delivered change (all named colours, and a new module) is described as two names. Fix the bullet and list `css_colours.py` under Changes.

### PASS
- Renders: sections, details fold, no image (stated "No screenshot"), nothing to resolve.
- Pixel figures 0.040% / 0.244% / 0.808% and sticky-unset 2.37%: verify.md check 12 at 78dcfae.
- Test plan: preflight gate log 20261218-095411 pass at 78dcfae (log first line and last line `result: pass at 78dcfae...`); CI list at 78dcfae all SUCCESS (macOS after one re-run, per Driver note); Verified at 78dcfae (log verdict VERIFIED at that head); Review: Driver note `move 3982c38..78dcfae (r2) inspector approved at 78dcfae`.
- Evidence box: after only, no before, stated.
- Gaps: Pages/RTD build, Chromium on RTD, Q15/Q16 not implemented, all listed as UNVERIFIED/not implemented, matching verify.md.
- Seeding of `Math.random`, fresh page per diagram (`browser.new_page()` at html_diagrams.py:328), `--require-diagrams` in docs extension and ci.yml, Chromium in `.readthedocs.yaml` and extra `diagrams`: present in the diff.
- No `issue:` line owed: no ticket in intake/request.md or the intent.
- No STALE mark. `Internal references` holds CR-121, batch-02 only.

