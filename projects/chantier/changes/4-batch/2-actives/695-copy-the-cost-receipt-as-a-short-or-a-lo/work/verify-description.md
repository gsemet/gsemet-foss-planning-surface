# CR-695 description pass: VERIFIED

Head: cecd6062dcad228b5d7c7c091e7f59c6658d66ab

open: none

Posted title and body of https://github.com/gsemet/chantier/pull/756 (base main, draft). Full pass: `verify.md`.

## Claims

All judged at `cecd6062dcad228b5d7c7c091e7f59c6658d66ab`.

- Posted text: VERIFIED. `gh pr view 756 --json body`, image URLs masked, against `pr-body.md`: the one
  difference is a trailing blank line. `headRefOid` is this head.
- Renders: VERIFIED. `gh api repos/gsemet/chantier/pulls/756` (`body_html`): 10 `h2`, 1 `details` with its
  `summary`, 16 `li`, 6 checkboxes, 5 `img`.
- Images resolve: VERIFIED. The 5 attachment URLs answer 200 `image/png`; each has the sha256 of the file
  of the same name in `verifier/evidence/` (copies in `scratch/pr756-images/`).
- The look: VERIFIED. Each of the 5 opened once: no username, no home folder. The paths in
  `side-by-side-shop-api.png` are the demo's made-up `/home/demo/tmp`. Before shows the button alone,
  after shows the two entries; side by side, the short one has no detail and both carry the stamp.
- Matches the diff: VERIFIED. `git diff origin/main...HEAD`: 10 files, each named in "Changes"; the menu,
  the two labels in en and fr, the cut of the clone only, the docs. Title matches. No delivered change
  left out.
- Facts: VERIFIED. Deliverables, Impacts: `verify.md` C1 to C6. Tests: C6 (`2 failed, 35 passed` on the
  base). Local gates: `gates/20261226-185110.log` (FAIL, two units), `evidence/long-gate-reds-rerun.md`
  (both pass, run again without the other units), `gates/20261226-195706.log` (`result: pass at
  cecd606`). CI: `gh pr checks 756`, six of six pass. "Chromium only": `verify.md`, "Also checked".
- Focus statement ("Autonomous decisions"): VERIFIED. `verifier/probe_desc.py`
  (`verifier/probe-description.log`), both batches, both versions: at the head the focus is on "Copy as
  image"; with the two focus lines of `costs.js` removed (served by interception, no file edited) it
  lands on the "by model" or "by role" switch.
- Resize statement ("Known gaps"): VERIFIED. Same probe: opened at 320 (`shift=-35.640625px`), window
  widened to 1400, shift unchanged; after a redraw `shift=0px`.
- Long image's clear band ("Known gaps"): VERIFIED. `verify.md`, "Also checked".
- Gaps: VERIFIED. No `UNVERIFIED` claim in `verify.md`, no failed claim, every pair of
  `before-after.md` was captured. No `issue:` line in the CR's files.
- Decisions: VERIFIED. "Human decisions" are the three of `02-answers.md`; the two autonomous ones are the
  specification's proposed wording and the focus return of `coder/r1.md`.
- Test plan boxes: VERIFIED. Review: `log CR-695`, "r1 inspector approved at aa0946a6...", "r1 approved
  at aa0946a6, committed as cecd606". Evidence, Verified, CI: as above and `verify.md`.

## Wording

None.
