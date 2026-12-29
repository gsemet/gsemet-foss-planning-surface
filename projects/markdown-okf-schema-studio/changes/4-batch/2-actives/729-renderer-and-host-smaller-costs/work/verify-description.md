# CR-729 description check: NOT VERIFIED

Result: NOT VERIFIED (one bullet of "Known gaps" states two false things)
Head: b00798bbcc1d360d19fa00fcc4bf08da188d85ff
Failed: D3, "Known gaps", third bullet: `installAndPackage` did run locally, and CI skips the VS Code window suites on this PR.
open: D3
Fix: replace that bullet with "The VS Code window suites (integration, acceptance, performance, stress) were not run: neither locally nor by CI on this pull request. CI runs them on every push to `main`."
Everything else holds; 4 wording items below.

## Claims

All judged at `b00798bbcc1d360d19fa00fcc4bf08da188d85ff`, on the posted body of PR 877 (`gh pr view 877`), equal to
`work/pr-body.md` (`diff -B`: no difference). Proof lines: `verifier/evidence/desc-checks.txt`.

D1: PASS, renders. `gh api .../pulls/877` as `application/vnd.github.html+json`: all sections, the table (6 rows), the
mermaid block and the 6 boxes are there; no image, no fold. `setAnyPreviewVisible` exists (`previewRenderer.ts:20`).

D2: PASS, matches the diff (`git diff origin/main...HEAD`, 50 files): the six points and the global Git name are all
named. The linear search of footnote label lines is part of the footnote bullet's cost, not a separate delivery.
No `issue:` line in `01-intent.md`, so no ticket is missing. No invented or dropped decision.

D3: FAIL, "The repository's VS Code window suites and `installAndPackage` test were not run locally; CI covers them."
- `installAndPackage`: `out/reports/check/security.log` of the `just check` at b00798bb shows it passed (220 tests,
  0 skipped). `test:security` runs `out/test/security/*.test.js`, this test included.
- "CI covers them": `gh pr checks 877` shows integration, acceptance, perf and stress as skipping; `ci.yml` runs them on
  a push to `main` or a dispatch with `heavy=true`, and the branch has one run, the pull request's.

D4: PASS, the other stated facts have a proof.
- "19 to 40 s": 18.6 s (`c1-dollars.txt`), 40 s (`coder/r1.md`). "40 to 65 MB": about 65 MB (`c5-memory.txt`), about
  40 MB (specification).
- Table: 0.90 to 0.04 s and the error then render rows are reproduced (`c5-figure.txt`, `c7-deep.txt`). Three "Before"
  figures come from the coder's runs and differ from mine on the same busy machine: dollars 1.8 s (mine 1.28 s),
  widths 6.7 s (mine 5.9 to 9.8 s by table shape), footnotes 12.9 s (mine 8.7 s). Same order, and the body says one
  busy machine: not failed.
- Known gaps, first two bullets: measured now: 800 unclosed notes then a heading 108 s, 2000 fails; 16 000 nested
  emphasis markers fail in `unist-util-remove`.

D5: PASS, boxes. Tests failing before: `coder/r1.md` and `r3.md`. Requirements and changelog: the diff. `just check`:
`work/just-check.log` ends "check: passed". Review: Driver's note "r3 approved at 7cd89b59, committed as 7330c455,
rebased to b00798bb"; `git range-diff` shows the commit unchanged. CI: every run check passes at b00798bb.

D6: PASS, no gap left out: the `<p>`/`<li>` deviation from C7, the heading after unclosed notes and the emphasis
overflow are named; `verify.md` has no `UNVERIFIED` claim; no image, so no before/after pair is missing.

## Wording

Wording: Summary: "every render started Git to read your name" -> "with no `comments.authorName`, every render started Git to read your name"
Wording: Impacts: "No visual change." -> "No visual change: pages and widths stay the same."
Wording: Test plan: "Review: approved at b00798b" -> "Review: approved at b00798b (carried over a clean rebase, commit unchanged)"
Wording: Test plan: "CI green" -> "CI green at b00798b (the real VS Code jobs are skipped on pull requests)"
