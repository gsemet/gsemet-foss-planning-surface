Head: 03d375f20b0ffadd7bae2e3990a24e5f5cf0a657

# CR-635 verification at 03d375f (restacked on main d0fb823)

Method: real Chromium (Playwright) on the demo board (`docs/demo`, clock fixed, loopback server started and
stopped by `verifier/probe.py`; no port left). 16 page/project pairs x 1400 and 375 px x en and fr = 64 loads,
no load error. Raw: `verifier/evidence/head03d.json`, `base03d.json`, logs `verifier/head03d.log`, `base03d.log`
(the proactor `ConnectionResetError` at the end is the server's teardown on Windows). Earlier pass at 38cb499
kept in `verifier/verify-at-38cb499.md`. `git range-diff 38cb499 189e68b 03d375f`: the three commits `=`.
The CR's own commit is 03d375f alone (7b38d3f and d0fb823 are CR-634's, now in the base).

## Claims

1. **Links take the theme colour (03d375f).** `uv run --no-project python summ.py evidence/head03d.json`: 72 plain
   links `rgb(29, 92, 99)` (= `--link`), 8 `a.btn small` `rgb(29, 92, 99)`; the only others are whole-row/card
   links (`a.x` 32, `a.card ... prc` 16) in `rgb(26, 28, 33)`, which the spec leaves unchanged. No browser blue.
   `:visited` rules: 0. PASS.
2. **The probe sees the fault (base d0fb823, detached, removed after).** Same probe: the same 72 links are
   `rgb(0, 0, 238)`, `a.btn small` `rgb(26, 28, 33)`. PASS.
3. **No number cut in two (03d375f).** 900 CR/PR numbers read through ranges: 0 on more than one line. PASS.
4. **The probe sees a cut number.** On d0fb823 the probe finds 0 cut (CR-634's commit, now in the base, already
   fixed the demo widths; 624 of the 900 numbers there sit in no `.nw`). On 4933875 (the CR's original base) it
   found 44 cut, `evidence/base.json` (carried from 4933875: probe unchanged). At head 228 numbers sit in a
   `.nw`-less element but all are one line (tags, `A.`, card titles). PASS, with that caveat.
5. **Buttons and labels that are links.** Carried from 38cb499 (synthetic elements, `evidence/head3.txt`;
   `a.lbl` 6.84:1, `a.btn` 7.60:1, non-links unchanged): the CR's commit is identical to 189e68b by range-diff.
   The real panel head, All projects PR pill and download button are not in the demo: not seen in place.
6. **Copy and search.** Carried from 38cb499: `.nw` span holds plain `CR-144` (`evidence/head2.txt`). The
   activity filter was not run through the UI. Partly proved.
7. **Tests.** `python -m pytest tests/test_board_links.py tests/test_board_design.py -q` at 03d375f: `52 passed`.
8. **Gates.** `scenario` log 20261215-230345: `result: pass at 03d375f20b0ffadd7bae2e3990a24e5f5cf0a657`;
   `gh pr checks 663`: 8 of 8 pass (check x5, eval-dry-run x2, scenario ubuntu) on the PR's head 03d375f.

## PR description at 03d375f (PR 663 re-read from the forge after the refresh)

headRefOid 03d375f. Checked: sections render; 8 images with names that say 4933875 or 38cb499, the latter said
"identical to 03d375f by range-diff" (true: range-diff `=`); the 72 links, 44 cut numbers and the d0fb823 result
(72 blue, none cut) match claims 1-4 and `evidence/base03d.json`; long gate and CI "at 03d375f" match claim 8;
"Verified at 03d375f" is unchecked until this verdict; Known gaps match claims 5-6; the diff files listed match
`git diff d0fb823 HEAD --stat`. Images carried from my 38cb499 look (no username or home folder, only
/home/demo paths). Review box says "approved at 4933875, committed as 38cb499" while the inspector approved
189e68b, identical by range-diff: a wording point only.
Wording: Test plan: "Review: approved at 4933875 (round 2), committed as 38cb499" -> "Review: approved at 189e68b, identical to 03d375f by range-diff"
Wording: Test plan: "[ ] Verified at 03d375f" -> check it after this verdict

Code claims 1-8 stand at 03d375f.

VERIFIED
