# Verify CR-639 description pass (pass 2, description only) at fe343cdc

Result: VERIFIED (the four failed items of pass 1 are fixed in the posted body; nothing new is false)
Head: fe343cdc4bb3d590dd82c76ebda41074f5550f6c
open: none
Wording: 1, in this file (section "Wording")
Judged: the posted body, `gh pr view 741 --json body,headRefOid` saved to `work/scratch/posted-now.md` (head fe343cdc4bb3d590dd82c76ebda41074f5550f6c, PR still a draft).
Posted body versus `work/pr-body.md`: `diff` shows only one extra trailing blank line. Posted body versus the pass-1 copy `work/scratch/pr-body.checked-1.md`: the same, one blank line.
Background tasks started: none.

## The four items of pass 1

1. CONTRIBUTING.md unnamed: FIXED. The posted Changes list now has "`CONTRIBUTING.md` (the strikethrough patch sentence)".
   `git diff origin/main...HEAD -- CONTRIBUTING.md` (at fe343cdc): one line changed, the strikethrough patch sentence of the patch list, now "...except a single tilde glued between two letters or digits, which stays text". The body matches.
2. CI box: FIXED. Posted "[x] CI green at `fe343cd` (the `visual` job passed on one rerun of an unrelated embed reload test)".
   Proof: `gh pr checks 741` at fe343cdc: static, static-windows, security, embed, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope, report, checks pass; the others skipping. Driver notes in `chantier log CR-639`: "CI: gh pr checks 741 at fe343cd: visual fail on 'a preference the reader sets ...' (embed reload test, unrelated ...); one rerun" then "all pass or skipped (visual passed on rerun)".
3. Tests box: FIXED. Posted "New or changed tests (the behaviour tests fail on the previous code; the tests-only ones pass on it, by design)". Proof: verify.md claim 2 (12 failures on the base for the behaviour tests; items 4 to 7 pass on the base too).
4. Gates wording: unchanged from pass 1, left as wording (see below).

## Nothing new is false

- Render: Summary, Deliverables table, Impacts, Blast radius, Autonomous decisions, Known gaps and `<details>` are the same text I already judged in pass 1; the sections and the fold render, with a blank line after `<summary>`.
- Review box "approved at `fe343cd` (carried from `ceb7f54`)": the log has `r3 approved at d8a3dcf, committed as ceb7f547`; `git diff --stat ceb7f54 fe343cdc` shows only the two files of the docs-labelled base commit 3968e8c4 (CONTRIBUTING.md, scripts/stryker.config.mjs), none of the CR's.
- "Verified at `fe343cd`" is unchecked: right, no VERIFIED verdict was recorded when the body was posted.
- No `STALE` mark, no `UNVERIFIED` claim, no unmentioned diff file left (CONTRIBUTING.md was the only one), Internal references only in its own section, no image.
- Local gates box: its proofs exist at the Driver's earlier SHAs (check and unit at d8a3dcf, security-scan at ceb7f54) and at the head the CI jobs `static` and `security` pass and I ran the 13 test files of the CR at fe343cdc (208 pass, verify.md claim 2). The substance is proven; only the provenance wording is imprecise.

## Wording

Wording: Test plan: "Local gates at `fe343cd` (carried from the same changes before a rebase onto a docs-only commit)" -> "Local gates at `fe343cd` (carried: `just check` and `npm run test:unit` from `d8a3dcf`, `just security-scan` from `ceb7f54`; the test-only change after `d8a3dcf` and the rebase onto `3968e8c`, which touches CONTRIBUTING.md and a Stryker setting, are covered by the CI jobs `static` and `security` at `fe343cd`)"
