Head: 38cb499a3a45d420184ba5bb6ade1a3a2dc4573d

# CR-635 verification at 38cb499

Method: a real Chromium (Playwright) on the demo board (`docs/demo`, clock fixed, loopback server started
and stopped by the probe, killed with its tree; no port left). Probe scripts and raw results are in
`verifier/` (`probe.py`, `probe2.py`, `probe3.py`, `evidence/head.json`, `evidence/base.json`,
`evidence/head2.txt`, `evidence/head3.txt`). Base = detached `4933875` (worktree removed afterwards).
Probe: 16 page/project pairs (Dashboard Spending x3, History x2, Help, Home x2, Inbox x2, Costs x2, PRs x2,
Batch, Triage) x 1400 and 375 px x en and fr = 64 page loads, no load error.

## Claims

1. **Links take the theme colour (38cb499).** `uv run python summ.py evidence/head.json`:
   72 plain links `rgb(29, 92, 99)` (= `--link` #1d5c63), 8 `a.btn.small` `rgb(29, 92, 99)`; the only others are
   whole-row/card links (`a.x` 32, `a.card...prc` 16) in the text colour `rgb(26, 28, 33)`, which the spec leaves
   unchanged (proposed point, 2). No link has the browser default. No `:visited` rule exists (0), so a visited link
   keeps the colour. PASS.
2. **The probe sees the fault (base 4933875).** Same probe on base: the same 72 plain links are `rgb(0, 0, 238)`
   (browser blue), `a.btn.small` `rgb(26, 28, 33)`. PASS.
3. **No number cut in two (38cb499).** 900 CR/PR numbers read through ranges, 1400 and 375 px, en and fr:
   0 on more than one line. PASS.
4. **The probe sees a cut number (base).** Same probe on base: 44 numbers on two lines (pc/en 16, pc/fr 14,
   phone/en 7, phone/fr 7), for instance "CR-33", "CR-141" in Dashboard Spending, Home, Costs. PASS.
5. **Buttons and labels that are links, measured on synthetic elements added to the Home page at head**
   (the demo shows no `a.lbl`, no `.prlink` and no download button; `evidence/head3.txt`):
   `a.lbl` teal on `--chip` 6.84:1; `span.lbl` stays `rgb(84, 88, 98)`; `a.btn` teal on white 7.60:1;
   `button.btn` stays `rgb(26, 28, 33)`; plain `a` teal. All at least 4.5:1. `.btn.pri` keeps white
   (`components.css` lines 73-77 set `color: var(--white)` after the `.btn` rule, same or higher specificity).
   PASS for the cascade; the real panel head and the All projects PR pill were not on screen in the demo
   (`prlink` count 0 in `evidence/head2.txt`): not seen in place.
6. **Non-links unchanged.** `button.btn` and `span.lbl` colours equal the base values (claim 5; base `btn small`
   anchors were `rgb(26, 28, 33)`, buttons unchanged). PASS.
7. **Copy and search.** `.nw` is a span holding the plain text: `textContent` and `innerText` of the Inbox's
   first `.nw` is `CR-144` (`evidence/head2.txt`, pc and phone); no character is inserted. Activity filter
   not run through the UI; the helper changes markup only (`dom.js` `whole`, diff above). Partly proved.
8. **Tests.** `uv run --no-sync python -m pytest tests/test_board_links.py tests/test_board_design.py -q` in
   `skills/chantier/scripts/cli` at 38cb499: `52 passed`. Fail-on-base not run by me (the file is new, so on
   the base it does not exist).
9. **Gates.** Long gate: `scenario` log 20261215-175523, `result: pass at 38cb499a3a45d420184ba5bb6ade1a3a2dc4573d`
   (handoff facts); `gh pr checks 663` at 38cb499: all 8 jobs pass (brief's notes).

## Gaps (why NOT VERIFIED)

- Remaining numbers not wrapped in `.nw`, none cut in the probe: `.tag.cr` chips (already one line), the Inbox
  `card-title` "CR-144 · title" (100 % of 24 uncovered), Home's `<b>CR-14x</b>` in the backlog block (a
  `SPAN` with `white-space: normal`, 15 occurrences, on the phone too), the History PR number `#12` (no hyphen,
  cannot break). The spec lists Home's backlog block (section 3); at least the 15 Home spans may still
  break on a narrower cell. Not a measured failure.
- The PR carries no before and after screenshots (spec evidence 6) and its description still says
  `**UNVERIFIED:** computed colours..., line breaks..., and before/after screenshots`, with all Test plan boxes
  unchecked and `<sha7>` placeholders. That description claim is out of date and a gap is left, so the PR is NOT VERIFIED
  until the Driver replaces it with the proofs above and screenshots.
- Description says `tests/test_board_design.py` changed; the diff (`git show --stat HEAD`) does not touch it.

## Wording

Wording: Deliverables: "- **UNVERIFIED:** computed colours in a browser, line breaks at 1400px and 375px, and before/after screenshots." -> "- Computed link colours and line breaks measured in a browser at 1400px and 375px, en and fr (before: 72 default-blue links and 44 cut numbers; after: 0 and 0)."
Wording: Details/Changes: "`tests/test_board_links.py`, `tests/test_board_design.py`." -> "`tests/test_board_links.py`."
Wording: Known gaps: "- Computed colours, line breaks and screenshots are not yet proven in a browser." -> "- The demo shows no panel-head label, All projects PR pill or download button as a link: their colour was checked on a synthetic element only."
Wording: Test plan: "Local gates at `<sha7>`: None: the PR's CI is the pre-push gate" -> "Long gate `scenario` passed at 38cb499"
Wording: Test plan: "Evidence: before at `<sha7>`, after at `<sha7>`" -> "Evidence: before at 4933875, after at 38cb499"
Wording: Internal references: "CR-635, batch-36." -> (keep; only internal references live here)

NOT VERIFIED
