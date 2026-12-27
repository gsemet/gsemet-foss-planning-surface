# CR-698 description pass, PR 759
Result: VERIFIED
Head: 484a54bc238c92bea33fae37d808d115c332d185
open: none
Wording: 5 (at the end)

Judged: the posted title and body of https://github.com/gsemet/chantier/pull/759, at 484a54b. `W` = this file's folder.

## Posted text
At 484a54b. `gh pr view 759 --json body --jq .body | tr -d '\r' | diff - W/pr-body.md`: one extra empty line at the end, no other difference. `headRefOid` 484a54bc..., the worktree's `git rev-parse HEAD` is the same: no proof is behind the head.

## It renders
PASS at 484a54b. `gh api repos/gsemet/chantier/pulls/759 -H "Accept: application/vnd.github.full+json" --jq .body_html`: the template's sections in order, 5 tables, 1 fold, 6 checked boxes, no empty section (no `issue:` line in the CR folder's `*.md`, so no Issues References).
`python -I W/scratch/desc-check.py W`: `resolved: 11 of 11`, each `200 image/png` and `same as evidence` (bytes equal to `W/verifier/evidence/<alt>.png`).

## The look
PASS at 484a54b, carried from the full pass at the same head: C13 of `verify.md` opened each of these images (no login name, no home folder). All 11 posted images are byte-equal to them, so none is new or changed and none was opened again. Pairs are in Deliverables, headed `5f04c61` and `484a54b`, as `.agents/guidelines/screenshots.guidelines.md` asks.

## It matches the diff
PASS at 484a54b. `git diff origin/main...HEAD` (13 files) read against the body: sticky line and `--head-height`, `regionOf`, narrow ladder and filling step, zoom lock removed, design and user docs, `batches-phone.png`, tests. Each claimed change is there; each delivered one is named (wheel and pinch fall under "zoom", see Wording). No word file changed, as "No new word in the interface" says.

## Stated facts and boxes
PASS at 484a54b.
- Summary, Deliverables, images' captions: `verify.md` C1 (before and after), C4, C5, C7, `verifier/before-after.md`.
- "A plain `git revert` restores the previous behaviour": the head keeps only values of `WIDTHS` or "" under the same keys; `git show origin/main:.../batch-graph-state.js` reads a kept value only if `WIDTHS[mode].includes(n)`, else the default.
- Autonomous decisions: `graph-widths.js` `ladderOf` (filling step only when the box is over 540), `header.js` `bindHeight`; both in `coder/r1.md` or the diff.
- Tests box: `verify.md` "New tests on the previous code" (`1 failed, 32 deselected, 1 error`, `layout.steps is not a function`).
- Gate box: `gates/20261227-115908.log`, `result: pass at 484a54bc...`.
- Evidence box: `before-after.md` (base 5f04c61, head 484a54b).
- Review box: `chantier log CR-698`: `r2 inspector approved at 2bcd978`, `committed as 0d890b2`, `move 0d890b2..484a54b (clean rebase) inspector approved at 484a54b`.
- Verified box: log `verdict result=VERIFIED head=484a54bc...`.
- CI box: `gh pr checks 759` at 484a54b: all six jobs `pass`.

## Gaps and decisions
PASS at 484a54b. `verify.md` has `open: none`, no UNVERIFIED claim, no `STALE` mark in the body; `before-after.md` names no pair left uncaptured. Its two notes and the C10 gap are the three Known gaps. The findings of `inspector-r1.json` are fixed in round 2 (`coder/r2.md`). Human decisions match `02-answers.md` (batch-buttons, 2026-12-27); its "Spec critic: no" is about the process, not the change. No internal reference outside Internal references, no role as the doer.

## Wording
Wording: Deliverables: "In a batch's paged Graph and DAG, the whole button line" -> "In a batch's Graph and DAG, where the page itself scrolls (a narrow page or a narrow touch screen), the whole button line"
Wording: Deliverables: "− and + show and zoom the columns." -> "− and + show and zoom the columns, as do Ctrl and the wheel and a two-finger pinch."
Wording: Blast radius: "stylesheet, graph scripts," -> "stylesheet, scripts,"
Wording: Known gaps: "On a box under 540px" -> "On a box of 540px or less"
Wording: Impacts: "in the paged Graph and DAG" -> "in the Graph and DAG while the page scrolls"
