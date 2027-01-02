# CR-742 description check (PR 898, body and title as posted), short pass on the failed items

Result: VERIFIED (D2, D3, D5 fixed; both earlier Wording lines applied; one new Wording line)
Head: 969a23d3ee9b86e6f6c3b5210e71c45d5686fb61
open: none

## Claims

All at 969a23d3e. Posted text: `gh pr view 898 --json title,body,headRefOid,baseRefName,state,isDraft` -> draft, base `main`, head 969a23d3e (not moved). `gh pr view 898 --json body --jq .body | diff --strip-trailing-cr -B - work/pr-body.md` -> no difference, exit 0.

D1 PASS (carried from 969a23d: same head; the new section is plain bullets, no image, no user name or home folder in the text).

D2 PASS. Changes now names `src/host-vscode/vscodeFileSystem.ts` (new, moved out of `vscodeHost.ts`). `git diff origin/main...HEAD -- src/host-vscode/vscodeFileSystem.ts src/host-vscode/vscodeHost.ts`: `createVscodeFileSystem` removed from `vscodeHost.ts` and added in the new file, where `stat`, `readFile` and `readDirectory` go through `nodeFirst`: Node first, a missing file final unless a workspace folder is not on disk. `git diff --stat origin/main...HEAD` lists no other source file left unnamed (`src/core/render/`, `confLocator.ts`, `src/session/`, `diagramRuntime.ts`, `paths.ts`, `activation.ts`).

D3 PASS. The checked "New or changed tests" box now states only what `verify.md` records: C1 (on 37832cd3 the render runs in the extension host), C2 (same run, "timed out after 30000ms"), C4 (with `warm()` removed, the three ways in fail). No claim about `main` left.

D4 PASS (carried from 969a23d: same head). Known gaps "Windows and Linux, not macOS" matches `verify.md` C8. Checks unchanged: `gh pr checks 898` -> no failure, no pending. Review box: `log CR-742` "r3 inspector approved at 8e5a171, committed as 82d9d70ae".

D5 PASS. "## Autonomous decisions" holds the three product decisions of `02-answers.md` "decided by the Chief of Staff": render thread started with the first preview (decision 1; spec 3.2), settings watch left out (decision 2; spec 3.3: "this item adds a request instead of removing one"), simulated host enough (decision 4). Decision 3 is the measurement method, stated under Impacts. None is invented.

## Wording

Wording: Test plan: "the three tests of the ways into a preview fail" -> "the three tests of the ways into a preview fail (shown at 969a23d; the earlier version is 37832cd)"
