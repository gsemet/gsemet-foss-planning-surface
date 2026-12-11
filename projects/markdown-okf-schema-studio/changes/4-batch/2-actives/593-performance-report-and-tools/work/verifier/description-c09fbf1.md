# Description pass of CR-593, PR 680

Head: c09fbf1fa6d6c79b376f358b43f037a11214cc54

Short pass on the posted description only, against the diff and the proofs of `../verify.md` (full pass,
kept unchanged) and `../../evidence/e4-summary.md`. No build, test or window was run again.

## Claims, all judged at c09fbf1

- Same head: `git rev-parse HEAD` = c09fbf1fa6d6...; `git status --porcelain` empty;
  `git rev-parse origin/main` = 12fa1adb, the base of the full pass.
- Posted body = `../pr-body.md`: `diff` of `gh pr view 680 --json body` and the file gives one trailing
  blank line only.
- Renders (`gh api .../pulls/680`, `full+json`, `body_html` read): 9 sections, the Mermaid block, the code
  blocks, the 4 numbered edits, 7 checked boxes, and the fold with its heading, 4 tables and launches.
  No image.
- Quoted summary: the text inside `<details>` equals `../../evidence/e4-summary.md` (`diff -B`, exit 0).
  "Three launches, two figures over their threshold": in that text. "Exit 0" and `c09fbf1`: E4 of
  `../verify.md`. No home path or user name in it (read).
- The `**UNVERIFIED:**` line is gone, and its gap is closed by that run (spec E4: summary quoted in the body).
- The two earlier Wording lines are applied in the Test plan.
- Diff: `git diff --stat origin/main...HEAD` holds 35 files, the ones the full pass compared with the body.
- Boxes: tests and requirements, `../verify.md` E2 and E7. Changelog: `git diff ... -- CHANGELOG.md` adds one
  line under `## Unreleased`, naming PR #680. Local gates: E7. Review: `chantier log CR-593`, "move
  8809b06..c09fbf1 (conflict) inspector approved at c09fbf1fa6d6...". Verified: same log, `verdict
  result=VERIFIED head=c09fbf1fa6d6...` (2026-12-11T15:23:05Z).
- CI green: `gh pr checks 680`, exit 0: checks, report, security, static, static-windows, viewer-graph,
  visual, visual-2, visual-3, visual-4, visual-scope pass; the others skipped there. Heavy run
  `gh run view 48809337668`: headSha c09fbf1fa6d6..., attempt 2, conclusion success, integration (1) to (3),
  stress (1) and (2), perf, acceptance (trust-security), gallery success (attempt 1: one flake of
  `integration (3)`, in the log).
- No `STALE` mark, no `issue:` line, no before-and-after owed (no visual change, said in Impacts).

## Wording

Wording: Known gaps: "The choice of the one-factor variants is proven by unit tests only." -> "The choice of the single-kind documents (diagrams only, nesting only, comments only) is proven by unit tests only."

VERIFIED
