# CR-723 description pass (PR 866, as posted)

Result: NOT VERIFIED. One fault: the Impacts section holds neither the before and after images nor a "No visual change" line.
Head: 4a0406b66b98317f2b1cbb25eaa05bb3b0a031da
Failed: D1 (Impacts evidence), under "Failed claim"
Images: both resolve and are byte-identical to the two looked at in the full pass.

To fix: move the sentence "Replace all by the same text, from "2 of 3", before ... Chromium:" and the two
images from Deliverables into Impacts, keeping the Impacts text. The table stays in Deliverables. No code change.

## Failed claim

D1: not met. 4a0406b.
`gh pr view 866 --json body,title,headRefOid,isDraft` (head `4a0406b66b98317f2b1cbb25eaa05bb3b0a031da`): the whole
Impacts section is "After such a Replace all, Enter goes to the second match, which can be far from where the reader
was. The page itself does not move." The two images are under Deliverables.
`.agents/guidelines/pull-request.guidelines.md`, "PR body for an external reader": "Impacts holds the evidence of the
change: the before/after the Verifier produced (screenshots, ...), or one line "No visual change" with the reason.
... the Verifier fails a body whose Impacts has neither." The change is visible (full pass, "Notes"), and
`.github/PULL_REQUEST_TEMPLATE.md` asks for the before and after screenshots under Impacts too.

## Checked and met (4a0406b)

- Renders: `gh api -H "Accept: application/vnd.github.html+json" .../pulls/866 --jq .body_html` gives the seven
  sections, the table, two `img` elements and six checked boxes; no fold, no empty section.
- Images: `curl -sSL` of both attachment URLs: 200, `image/png`, 17192 and 17124 bytes. `sha256sum` equals
  `before-short-2-after-replace-all.png` and `after-short-2-after-replace-all.png` in `verifier/evidence/`.
  Look carried from 4a0406b (full pass): same bytes; no username or home folder.
- Same as the diff: `git diff origin/main...HEAD` (6 files): the one source change is `findBar.ts`, described as
  made; tests, SwRS, log and changelog are covered by the test plan. Nothing delivered is left out.
- Facts: Summary and table by C1 and C3 of `verify.md`; "A reader who moves ..." by C2; "Enter goes to the second
  match" by C1's real flow; "embedded Studio in a headless Chromium" by `verifier/evidence/before-after.md`.
- "they fail on the previous code, except ...": `verifier/evidence/base-tests.txt`: 4 fail on the base, the reader's
  move guard is not among them.
- Requirements box: `coder/r2.md`: `just requirements-update` (0 files updated) and `requirements-lint` done; the
  SwRS, log and markers are in the diff. Changelog box: one line added under Unreleased.
- Local gates box: Driver's note "before first push at 4a0406b: just check: pass"; `just-check.log` ends
  "check: passed". CI box: full pass C5, `gh pr view 866` at this head, every job that ran SUCCESS.
- Review box: Driver's notes "r2 inspector approved at 2567b41" and "r2 approved at 2567b41, committed as 092819d";
  `git range-diff 2567b41..092819d 68d0e10..4a0406b`: `092819dc = 4a0406b6`, the rebase is clean.
- Gaps and decisions: `verify.md` has `open: none`; no pair left uncaptured; the choice of the first match is the
  owner's (`02-answers.md`); the intent has no `issue:` line. No `STALE` mark.

## Wording (does not decide the verdict)

Wording: Deliverables: "in the embedded Studio in a headless Chromium" -> "in the embedded Studio (the Studio packed for web applications) in a headless Chromium"
