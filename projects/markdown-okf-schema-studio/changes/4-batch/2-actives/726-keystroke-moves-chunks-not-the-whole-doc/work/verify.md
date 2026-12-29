# CR-726 verification (delta pass, round 3)

Result: VERIFIED
Head: b3efc3de2a1a09e5e6bccd6cd40993704ccbaf9a
open: no failed claim; C9 CI at b3efc3d is UNVERIFIED (still running, the Driver reads it); PR body: 7 wording items below.
C1 to C9 as under "Claims"; C10 and C11 do not apply (part 4 not built).

## Setting

- `<worktree>` is the CR's worktree, `<work>` this work folder, `<prev>` a throwaway copy of `git archive 5b10ba53` in `<worktree>/.artifacts/base5b` (removed after the runs).
- `git rev-parse HEAD`: `b3efc3de2a1a09e5e6bccd6cd40993704ccbaf9a`; `git status --short`: empty. PR 885 head is the same SHA.
- Interdiff `git diff 5b10ba53 b3efc3d`: 7 files (CHANGELOG, two SwRS and the log, `incrementalSanitize.ts`, `webview.ts`, `webview.chunkedContent.test.ts`). No protocol, `package.json`, lock or workflow file.
- `npx tsc -p .` at head and in `<prev>`: exit 0. No long gate is configured. Not run by me: `just check`, the suite, VS Code.

## The two fixes (judged b3efc3d)

Picture and diagnostic, tests. In `<worktree>`, `node --import ./scripts/register-myst-patches.mjs --test out/test/session/webview.chunkedContent.test.js out/test/session/webview.keystrokeCost.test.js`: 9/9 pass. Head's test file run in `<prev>`: the two new tests FAIL (6 pass, 2 fail): "the added picture is in the patch", and `missing-resource` listed twice. `<prev>` with head's `incrementalSanitize.ts` only: the diagnostic test still fails on "a page that gave up on its chunks", so the `webview.ts` lines are needed too.

Web flow (headless Chromium, web render worker, real session and page, 51 chunks). `node <work>/verifier/web-flow.js <worktree>`: 10/10 steps same as a fresh load, all patches "delta" (8 steps differed at 5b10ba5). Steps `load` and `one word` have the same page hash as before. `<work>/verifier/evidence/web-flow-b3efc3d.txt`.

Desktop flow (Node render worker, real files, 301 chunks). `<work>/verifier/node-flow.js <worktree>`: failed steps 0 (5 at 5b10ba5, diagnostics only); content hash equal to 5b10ba5's at all 10 steps. `<work>/verifier/evidence/node-flow-b3efc3d.txt`.

Security decisions, blocked resources (judged b3efc3d). `<work>/verifier/security-probe.js`, in `<prev>` and `<worktree>`: hostile HTML in three chunks (remote, traversal, absolute, `file:`, `data:`, script links, event handler, iframe, object, form, srcset) and a whole-page fallback variant, six steps each with pictures added and removed. `security-compare.js` on the two outputs (`evidence/security-compare.txt`), all 12 steps: content, loaded and linked URLs as at 5b10ba5; chunked equals whole page for content and diagnostics; same distinct diagnostics; no active element, event attribute or script URL left. The chunked variant was built from chunks at all 6 steps. Read in the code: the truncation in `sanitizeEachChunk` drops only what a failed re-check just recorded, and the same chunk is sanitized again; `ResourcePolicy` has no dedupe state that would hide a later report; `takeUnprimed` is untouched.

CHANGELOG (b3efc3d). `perf:` figures match `<work>/investigator/measure.md` rounded (page build and post 19.1/19.4 to 10.5/10.6, 28.5/28.6 to 17.0/16.4); it claims no gain on the whole keystroke, as specification section 5 asks. `fix:` line matches the tests and flows. It names only the removed-file case of the double warning, not the fallback case: true, narrower than the fix.

Requirements (b3efc3d). WORK-015 S11 and TRUST-022 S2 rows say what the two new tests check; marker and log entry present in the interdiff. `just requirements-lint` and `requirements-update`: the Coder's note `<work>/coder/r3.md`, on the tree committed as b3efc3d (Driver's note "r3 approved at 5b10ba5, committed as b3efc3d").

## Claims

C1: met. carried from 5b10ba5: campaign, profile and per-step times at base 9f2810ef; the interdiff does not touch them.

C2: met (b3efc3d). `webview.keystrokeCost.test.js` passes at head. Its failure on base 9f2810ef: carried from 5b10ba5.

C3: met (b3efc3d). The C3 test passes in the run above.

C4: met (b3efc3d). The C4 test and the two new ones pass; web and desktop flows show the new file state at every step, the patched web page included.

C5: met. carried from 5b10ba5: the renderer paths are not in the interdiff; the two C5 tests of the chunked content file pass at b3efc3d.

C6: met (b3efc3d). The C6 tests pass in the run above; fallback variant of the security probe equals the whole page. Baseline: carried from 5b10ba5: `baselineDiff.ts` and its test are unchanged.

C7: met (b3efc3d). The interdiff only adds to tests (one import, one helper, two tests); no existing assertion changed. Earlier part carried from 5b10ba5.

C8: met. carried from 5b10ba5: campaign and step times. Not measured again; the fix adds one key join per chunk, and the C2 count test still passes.

C9: **UNVERIFIED:** CI at b3efc3d: `gh pr checks 885` at the end of this pass shows only `visual-scope` passed, the other pull request jobs pending; the Driver reads it. `just check` passed: carried from 5b10ba5 ("before first push at 5b10ba5: just check: pass").

C10: not applicable. carried from 5b10ba5: part 4 is not built.

C11: not applicable. carried from 5b10ba5: part 4 is not built.

## What must not change

Page after an edit equals a full render: the two flows above (b3efc3d). Diagnostics: only repeats of one report are gone, and the chunked page now reports what the whole page reports. Copy as Markdown and dependencies: carried from 5b10ba5: no file of theirs in the interdiff.

## PR 885 body (as posted, `<work>/verifier/evidence/pr-body-b3efc3d.md`)

Read as markdown source: sections well formed, no image; the Mermaid block renders (`verifier/mermaid-check.js`: "renders, 4078 characters of SVG"). Title fine. Internal references are in their section only. Both fixes are named. Figures match `measure.md` and the campaign summaries, and are labelled `5b10ba5`, before the fixes. "Review: approved at b3efc3d": Driver's notes "r3 inspector approved" and "committed as b3efc3d". "Verified" and "CI green" boxes are unchecked. No `issue:` line. The owner's 5 ms decision is in `02-answers.md`. The faults left are wording:

Wording: Summary: "The page shown does not change." -> "Apart from the two fixes listed under Changes, the page shown does not change."

Wording: Deliverables: "No screenshot: nothing visible changes." -> "No screenshot: the page looks the same; the fix only makes a picture appear or go when its file does."

Wording: Changes: "and the warning for a removed file was listed twice" -> "and a warning about a refused file could be listed twice, after its file was removed or when the page could not be built chunk by chunk"

Wording: Impacts: "No other visible change." -> "No visual change otherwise: the page looks the same, so there is no screenshot."

Wording: Test plan: "the scan and tag-check count tests and the renderer-path tests failed without this change" -> "the scan and tag-check count tests and the renderer-path tests fail on the base `9f2810e` (run at `5b10ba5`); the two tests of the fixes fail on `5b10ba5` (run at `b3efc3d`)"

Wording: Test plan: "Requirements: SwRS updated, markers in code and tests, `just requirements-update`" -> "Requirements: SwRS updated, markers in code and tests, `just requirements-update` (at `b3efc3d`)"

Wording: Test plan: "Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`" -> "Changelog: two user-facing lines (`perf:` and `fix:`) under `## Unreleased` in `CHANGELOG.md`"
