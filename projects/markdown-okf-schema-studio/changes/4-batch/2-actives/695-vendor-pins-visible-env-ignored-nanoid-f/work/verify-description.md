# CR-695 description pass 1 on PR 833: NOT VERIFIED

Head: 66a494917dc167c2d1480695fba8b64b95a9795c
Failed: D1, rendering, line breaks: the posted body renders with 13 forced line breaks in mid-sentence.
open: D1
Judged: the body as posted on the forge (equal to `work/pr-body.md` and `scratch/pr-body.checked-1.md` but for the last newline).
Wording: 1, at the end of this file.

## Claims

All judged at 66a494917dc167c2d1480695fba8b64b95a9795c. `gh pr view 833`: head 66a4949, base commit f9f3f08, draft, open;
`git rev-parse HEAD` in the worktree is the same SHA and `git status --porcelain` is empty.

D1 FAIL @66a4949, it does not render: line breaks. `gh api repos/gsemet/markdown-okf-schema-studio/pulls/833
-H "Accept: application/vnd.github.html+json" --jq .body_html` (`scratch/body-pass1.html`): 13 `<br>`. The source is
hard-wrapped and GitHub shows each newline of a PR body as a break: Summary (3), Changes (`.gitattributes` 1,
`package.json` 2), Impacts (2, "a pin change can be read in a / diff"), Autonomous decisions (1), Known gaps (the
advisory list, "`katex` / 0.16.47", and the next bullet), Internal references (1).
Fix: one source line per paragraph and per list item, then post again.

D2 PASS @66a4949, the rest renders. Same HTML: the 8 headings, both tables (the second inside its list item), the
lists, the 8 task boxes, the advisory links. No `<img>`, no fold.

D3 PASS @66a4949, the text matches the diff. `git diff f9f3f08 HEAD` (17 files): the attribute rules, both ignore
files, the one override and the two lock entries, `CONTRIBUTING.md`, the three requirements of the table with their
marker and test files (`implemented_in_files`, `tested_in_files`, `@tests_req` lines), the tests. No claimed change
is missing; no delivered change is unmentioned. The title is the commit subject.

D4 PASS @66a4949, stated facts have their proof.
- Vendor pins before and after, `.env` ignored and left out of the package, the earlier packaging error: `verify.md`
  C1 to C4, `verifier/evidence/before-after.md`.
- "which the build recipes load": line 1 of `justfile` is `set dotenv-load` (read in this pass).
- "`nanoid` 3.3.3 (three high advisories, one moderate)": `gh api advisories/<id>` in this pass: GHSA-28wg-ghj8-5hjv
  high (fixed 3.3.16), GHSA-2v37-7h3g-55p8 high (3.3.18), GHSA-xwg4-73v4-xw9w high (3.3.12), GHSA-mwcw-c2x4-8c55
  medium (3.3.8). All four cover 3.3.3 and none covers 3.3.20.
- The two lock entries and the unshipped copy: C5, C6; `scripts/excalidraw-bundle.mjs` loads a stubbed module as
  `export {};`.
- Excalidraw visual scenarios, no reference picture changed: C7. Five remaining advisories: C6.
- CI: `gh pr checks 833` in this pass: every job that ran passes, the real VS Code jobs are skipped.

D5 PASS @66a4949, checked boxes have a recorded proof: new tests failing on the base
(`evidence/new-tests-red-and-green.txt`); `just requirements-update` (`work/coder/r1.md`, `r2.md`); no `CHANGELOG.md`
in the diff; gate log `gates/check-66a49491.log` and the two "before first push at 66a49491" notes (`log CR-695`);
before and after pairs; verdict VERIFIED at 66a4949 (`log CR-695`). No `STALE` mark; the head has not moved.

D6 PASS @66a4949, review box. `log CR-695`: "r2 inspector approved at f9f3f08...", then "r2 approved at f9f3f08,
committed as 66a494917dc1...".

D7 PASS @66a4949, gaps and decisions. `verify.md` has no `UNVERIFIED` or failed claim and `before-after.md` no
uncaptured pair. The two decisions are those of `work/coder/r1.md`. The findings of `work/inspector-r1.json` were
fixed (requirement renumbered, own scenario, requirement table in the body). No `issue:` line.

D8 PASS @66a4949, look: the body carries no image.

## Wording

Wording: Changes: "(S3 and S4 extended, S5 new)" -> "(extended for the two `.env` patterns and the packaging file listing)"
