# CR-701 PR description check

Result: VERIFIED (posted body of PR 843)
Head: 5203c73ddf13935e00d7af05f61ccba05fac998b
open: none
Wording: 1 (below)

Only the description was judged; the full pass is in `verify.md`, carried as it stands. All checks below at 5203c73.

## Checks

- Posted body: `gh pr view 843 --json body` differs from `work/pr-body.md` by the last empty line only; `pr-body.md` equals `scratch/pr-body.checked-1.md`. `headRefOid` 5203c73, base 788afd91: the head has not moved past a proof.
- Renders: GitHub's `body_html` (`verifier/evidence/pr-body.html`) has the seven sections, two tables, one mermaid block and six ticked boxes; no image and no fold in the body. The mermaid block renders with the repository's mermaid in headless Chromium, six node labels (`verifier/mermaid-check.mjs`).
- Look: `verifier/evidence/pr-mermaid.png` (own render) opened: no username, no home folder. The PR carries no image.
- Diff: `git diff HEAD~1..HEAD` (src, scripts, CHANGELOG, CONTRIBUTING, requirements; 14 files in the stat) matches "Changes": `]]` tested after the match; new `patchCitations` entry (character first, each word once, part with a line break refused, reviewed version and content); two S4 scenarios; the changelog line and the trimmed CR-693 clause. No delivered change is left unmentioned (the counter helper moved to `backtrackingCounter.ts` is test-internal).
- Figures: both "Deliverables" tables equal `evidence/c8-times.md`; own single run in `verify.md` C8 has the same orders of magnitude. "Known gaps" 519, 559 ms and about 1.1 s equal the second table of that file (own: 495, 504, 987, 1109 ms, `verifier/evidence/times-long.txt`); the two dollar-step figures are those of the specification, which the body dates "before this change".
- "Impacts": "No visual change" with its reason; proof `verify.md` C6 and `evidence/c6-same-html.md` (1155 files, 0 differ). No `before-after.md`, no screenshot owed.
- Test plan: cost checks `verify.md` C1 to C3; 40000 texts, 4356 and 16047: C5. Requirements: C11; `just requirements-update` shows its effect in the diff (preview index, StRS link title) and is in the coder's round 1 note. Changelog: the diff. Local gates: handoff note "before first push at 5203c73: just check: pass", `work/just-check.log` ends "check: passed".
- Review box: `log CR-701` has "r2 inspector approved at 788afd91" (the worktree head before the commit), then the move to head 5203c73 on base 788afd91. The added and removed lines of `scratch/inspector-diff-2.patch` equal those of the commit (924 each, no difference).
- CI box: `gh pr checks 843` at 5203c73: every run job passes; skipped: release, release-check, integration, acceptance, perf, stress, tag-release, pages, gallery, toc-loop. This also closes the CI half of C13 that `verify.md` left open.
- Gaps and decisions: the out-of-scope scans and what stays slow are stated; `02-answers.md` holds routine points with no question to the owner and no visible change, none recorded as a decision to list; the request has no `issue:` line (origin verbal). No internal reference in the title or body.

## Wording

Wording: Summary: "Both now read the text a number of times that grows in proportion to its length." -> "Both now do an amount of reading that grows in proportion to the length of the text."
