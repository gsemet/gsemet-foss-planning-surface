# CR-733 verification (short delta pass at the restacked head)

Result: VERIFIED. PR checks are green at this head; no heavy run exists at this head.
Head: 823eda0614a92ae5cba47355f7b2239620810a86
open: C15 heavy-run clause UNVERIFIED at this head: last green heavy run 78337cd; the one at b1374aa is red (below).
Description: not given to this pass, not judged.

## Common proof

- `git rev-parse HEAD`: 823eda0614a92ae5cba47355f7b2239620810a86; `git status --porcelain`: empty.
- `git range-diff 9108e58..b1374aa 6294c23..823eda0`: commits 2 and 3 `=`; commit 1 differs only in `CHANGELOG.md` context lines (the CR-752 and CR-754 entries of the new base).
- New base (CR-754, CR-750, CR-752): `git diff --name-only 9108e58..6294c23` shares with this change only `CHANGELOG.md` and `requirements/tiers/log.md`. No common `src/` or `test/` file.
- `gh pr checks 906`, run 52943025454 (`head_sha` 823eda0, success): 18 pass, 0 fail. integration, acceptance, stress, perf, gallery, pages, release, release-check, tag-release, toc-loop: skipped.
- No suite, build or window run here.

## Claims

C1: VERIFIED, carried from b1374aa: patch unchanged (range-diff above), no `src/` or `test/` overlap with the new base.
C2: VERIFIED, carried from b1374aa: same reason.
C3: VERIFIED, carried from b1374aa: same reason.
C4: VERIFIED, carried from b1374aa: same reason.
C5: VERIFIED, carried from b1374aa: same reason.
C6: VERIFIED, carried from b1374aa: same reason.
C7: VERIFIED, carried from b1374aa: same reason.
C8: VERIFIED, carried from b1374aa: same reason.
C9: VERIFIED, carried from b1374aa: same reason.
C11: VERIFIED, carried from b1374aa: same reason.
C13: VERIFIED, carried from b1374aa: same reason (test programs only, no real JAR, as the specification states).
C14: VERIFIED, carried from b1374aa: same reason.
C15: VERIFIED for the scenario, at b1374aa (same patch): heavy run 52836096092, job `integration (2)` (success), log line `00:14:50 passed: real-input/comment-plantuml (3867 ms)`. Its clause "heavy=true is green before the PR is ready": green at 78337cd (run 52553164928, attempt 2), red at b1374aa, not run at 823eda0. UNVERIFIED at this head.
C16: VERIFIED, carried from b1374aa: rendering code unchanged; no new image.
C17: VERIFIED, carried from b1374aa: same reason as C1.
C18: VERIFIED, carried from b1374aa: patch's requirement files unchanged; `static` passes at 823eda0.
C19: VERIFIED, carried from b1374aa: same reason as C1.
C20: VERIFIED at 823eda0: green CI at the same commit (run 52943025454). `just check` before the first push did not pass as a whole (one new timing test, hardened by commit 2; Driver's note at f812bf5); `static`, `static-unit` and `security` pass at this head.
C21: VERIFIED, carried from b1374aa: same reason as C1.
C22: VERIFIED, carried from b1374aa: same reason.
C23: VERIFIED, carried from b1374aa: same reason.
C25: VERIFIED, carried from b1374aa: same reason.
C26: VERIFIED, carried from b1374aa: same reason.
C27: VERIFIED, carried from b1374aa: same reason.
C28: VERIFIED, carried from b1374aa: same reason.
C29: VERIFIED, carried from b1374aa: same reason.
C30: VERIFIED, carried from b1374aa: user pages unchanged by the restack.

## The two timeouts of heavy run 52836096092 (b1374aa)

Finding: the code shows no plausible path from this change to either timeout. This is an argument from the code and from past runs, not a proven cause; the cause is not known.

From the code (patch `src/` identical at b1374aa and 823eda0):
- Neither fixture has a diagram or a comment: `tasks.md` is built in `test/integration/checkboxToggle.test.ts` (list, table, inline code); `acceptance/table-editing/convert.md` matches `mermaid|plantuml|puml|graphviz|comment` 0 times.
- So the new work is not reached: the readers run for a PlantUML diagram under the pointer or with a thread; layout and tie only then (`diagramHit.ts` `read`, `diagramOverlay.ts`); `plantumlDiagram.ts` only when one renders.
- What every page does pay: a larger bundle. A grep of the top-level statements of the new modules shows constants, regular expressions and functions only; no DOM access, listener or timer. `git diff --stat` over `src/session`, `src/host-vscode`, `src/host-api`, `src/page/features`: empty. Load time of the added script was not measured.
- A load-time error would leave every page not ready; in the same job `open-at-line-studio` and `source-studio-pair` passed just before `checkbox-toggle`, and `integration (2)`, `integration (3)`, the other 14 acceptance groups, `perf` and both `stress` jobs passed.

The symptoms:
- `checkbox-toggle` (00:42:00): `webviewReady:false` after 30 s with the host render `success`, `htmlAssignments:2`: the page never reported ready for request 1. `test/shared/stressPlan.ts:87` records this step failing on a page not started (CR-564), so the symptom predates this change.
- `table-005-s1` (00:28:13): `setEditMode`, first action after opening, "no current frame"; no edit or diagram action had happened.

History of the two jobs (`gh api .../runs/<id>/jobs` and job logs, copies in `scratch/ci-delta-823eda0/`):
- 78337cd, run 52553164928: attempt 1 `checkbox-toggle` done (3746 ms), table-editing success, `integration (1)` red on `comment-anchors`; attempt 2 both jobs success. Same patch `src/`, older base.
- 1258c04, run 52566495965: `checkbox-toggle` done (3561 ms), table-editing success; `integration (1)` red on `comment-anchors`.
- main 9108e58, run 52829795227: both jobs success; only `static` (and the `checks` aggregate) red.
- Limit: main 9108e58 plus this change (b1374aa) ran once and failed both; the new base plus this change (823eda0) never ran them. History alone does not exclude the combination.
- Also in run 52836096092: `static` red on js-yaml GHSA-2xrw-5p2q-h55j, fixed by CR-754, now in the base.

Way to close C15's clause: a heavy run at 823eda0 (`gh workflow run ci.yml --ref <branch> -f heavy=true`), the Driver's or steering session's call.

## Product limits and description

The product limits of the 78337cd pass stand (PR Known gaps). The description passed at b1374aa; it was not re-judged here (its CI box and SHAs are the closing's next step).
