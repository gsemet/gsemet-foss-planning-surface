# Verify description CR-628 (PR 740), description pass

Result: VERIFIED. The posted body is as posted at the head, matches the diff, and every stated fact has a proof.
Head: 3d5a93a948f410dff2ddb65230142388d208fac2
Failed claims: none
UNVERIFIED claims: none
open: none
Wording: 2, in this file (below)

## 1. The posted text is the copy checked (head 3d5a93a)

Command: `gh pr view 740 --repo gsemet/markdown-okf-schema-studio --json body,title,headRefOid,isDraft`.
Output: `headRefOid` = 3d5a93a948f410dff2ddb65230142388d208fac2, `isDraft` true. The posted body equals `work/pr-body.md`
(only the line endings differ, CRLF on the forge). Title: `docs: add the dry-run timeout and two rules to the pruning campaign`
(a Conventional Commit subject, no internal id).

## 2. It renders

Sections in the template order (Summary, Deliverables, Changes, Impacts, Blast radius, Test plan, Known gaps, Internal references),
one blank line between blocks, the table has a header and a separator row, the code spans are closed, no image, no fold. No empty
or "None" section. Impacts is one line with its reason ("No visual change"), as the template allows.

## 3. It matches the diff (head 3d5a93a)

Command: `git diff origin/main...HEAD --stat` -> `CONTRIBUTING.md | 9 +`, `scripts/stryker.config.mjs | 3 +` (2 files, 12 insertions, one commit).
- Changes: `dryRunTimeoutMinutes: 15` with its comment (config), one idle-machine line under "Mutation testing of src/core", two paragraphs under
  "Rules of a pruning campaign" (cross-folder judging, timeouts): each is in the diff, nothing else is in the diff.
- Deliverables table: the three rows are the three edits; the wording matches the added text.
- "Removes no test and runs no long measurement", Known gaps (no removal, no figure, follow-ups): true, `src/` and `test/` untouched; matches O-120 in
  `chantier log CR-628` (improvements 1, 2, 5 in; 3, 4, 6 follow-ups; no long run).
- Blast radius: one grade (1), explained, rollback stated.

## 4. Stated facts have proof

- "Stryker's default limit is 5 minutes", "timed out on a busy machine", "runs every `test/core` file whatever the sample": `work/pruning-plan.md` lines 9 and 98
  (timed-out first attempt) and `verify.md` claim 2 (config include does not depend on the sample; the config loads and reports 15).
- Local gates: `chantier log CR-628` note `before first push at 3d5a93a9: just check: pass for every step except unit, which stalled after 0 failures`; the
  stalled step is stated in the body, not hidden. `just ci-static` runs `just check` (justfile line 509), so `unit` ran in CI: `gh pr checks 740` at 3d5a93a ->
  `static pass`, `static-windows pass`, `security pass`, `embed pass`, `viewer-graph pass`, `checks pass`, others skipping by scope. "CI green at `3d5a93a`" holds.
- "Stryker config loads with the new option": `verify.md` claim 2 (`dryRunTimeoutMinutes 15 number`).
- "Verified at `3d5a93a`": `chantier log CR-628` -> `verdict result=VERIFIED head=3d5a93a948f4...`; `verify.md` `Head:` is that SHA.
- No `STALE` mark, no `**UNVERIFIED:**` claim, no pair left uncaptured, no failed claim accepted, no `issue:` line (none in the CR).

## 5. Review box (checked)

Body: "approved at `3d5a93a` (carried from `bac6130`)". `chantier log CR-628`: `r1 inspector approved at 0649fa6a`, `r1 approved at 0649fa6a, committed as bac6130b`,
`phase=rebase head=bac6130b...` (the move's head). Carry proof: `git patch-id --stable` of `3d5a93a9` and of `bac6130b` are both
`ca44b2ab6440c93c9e46102c1a0dc3d216d18849`: the rebase onto 44acb957 changed nothing in the patch. A recorded approved pass, carried to the head.

## 6. Decisions and images

No decision invented or dropped (A-38 / O-120 is reflected in Summary and Known gaps). No image in the PR, so no look to do. No
username or home folder in the text (`grep` of the body for the login and the home path: none).

## 7. Project rules (`.github/PULL_REQUEST_TEMPLATE.md`, `.agents/guidelines/pull-request.guidelines.md`)

English, reader outside the team; Deliverables right after Summary (a table, a kind the guideline lists); Impacts holds a reason; no internal id outside
Internal references (CR-628, batch-15 and the plan path are there, last section, before the Claude Code line); no count of commits, files or lines.

## Wording

Wording: Known gaps: "The planned scope (`src/core/edits`) and its steps are in the campaign plan." -> "The planned scope is `src/core/edits`; its steps are not in this repository yet." (a reader outside the team cannot open the plan; or name its steps in one line)
Wording: Test plan: "Review: approved at `3d5a93a` (carried from `bac6130`)" -> "Review: approved, carried unchanged through the rebase onto `main`" (`bac6130` is no longer on the branch, a reader cannot resolve it)
