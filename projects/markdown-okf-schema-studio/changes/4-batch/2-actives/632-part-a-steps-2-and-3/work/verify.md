# CR-632 verify: VERIFIED (second pass, rebased head c1ae903)
Result: VERIFIED. Every claim of the specification proved at the head; no performance gain is claimed.
Head: c1ae90326e9be8d7dabf4401a4133211de2c88f4
open: none
UNVERIFIED by design (Known gaps of the PR, not a failure): the 20 % margins of the campaign (`just perf-campaign`).
Not run by me (owned by CI): `just check`, `requirements-lint`, `security-scan`, the full suite; cited below.
Scoped runs below are the exception "the CR adds the check": only the files this CR adds or changes.

## 1. Counter and behaviour tests green at 031f9f8
Judged SHA 031f9f8. Command: `npx tsc -p .` (exit 0), then `node scripts/node-test.mjs verify out/test/host/editCostCounters.test.js out/test/host/commentEditCost.test.js out/test/host/contentPatchDelta.test.js out/test/session/threadChangeRecord.test.js out/test/session/threadChangeSession.test.js out/test/session/baselineDiff.test.js out/test/core/preview/pageParts.test.js out/test/core/security/incrementalSanitize.test.js`
Output: `tests 99, pass 99, fail 0`. Seen passing: parses 0 / full plans 0 / whole page texts 0 at 250 and 1000 blocks; frontmatter edit parses no page; "edit with no delta runs the full plan once"; characters after a comment equal the plain edit, within 10 % at 250 and 1000 blocks; "the delta is planned first, and the full plan runs only when there is no delta"; nonce/script/20 MiB cases; page without a description with equal shells gets a delta; baseline from parts equals baseline from whole page and parses none; create, reply, resolve, reopen, move, retarget, delete leave the record equal to a render (whole block and passage; small document create/delete; diagnostic shifted; webview recreated; setting changed); the fallback test (bare record stays outdated, current text rendered).

## 2. Red on previous code (evidence consistent)
Judged SHA 031f9f8. Files in `evidence/`: `r1-counters-red-on-old-code.txt` (3 fail, `ℹ pass 0`, "no page parse" assertion fails), `r2-baseline-counter-red-on-old-code.txt` (`1 !== 0` whole pages for the baseline), `r2-comment-edit-characters-red-on-old-code.txt` (5 fail: the edit after a comment above/below at 250 and 1000, and the 10 % growth check), `r2-comment-then-edit-red-on-old-page-code.txt` (2 fail in Chromium: page differs from the loaded page), `r2-deliberate-defect-red.txt` (`fail 111`, ordinary cases such as "replace a word (first)", not a `todo` case). Test names today are the split form of these (e.g. the three counters of r1 are now six + frontmatter tests above); same assertions. The plain one-word edit characters test is the guard, reported green in the body (spec section 5). The counting-only exception is stated in the PR body text (`work/pr-body.md`, Counters paragraph) as the spec asks.

## 3. Comment follow and stale line number
Judged SHA 031f9f8. Session part: section 1 (record follows each action, 0 renders). Chromium part, command: `npm run bundle:web-host` then `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs verify out/test/host-web/commentThenEditInChromium.test.js out/test/host-web/editEqualityInChromium.test.js`. Output (junit copy in `work/verifier/evidence/chromium-tests-verify.xml`): the three CR-632 tests pass: "a comment is created, then a block elsewhere is edited", "created and deleted, then a block elsewhere is edited", "an edit brings the blocks back to their former lines: the page is the loaded page". The junit file counts 13 failure elements in the equality file; each is a `<skipped type="todo" ...>` case of PR #710 (e.g. frontmatter change, labelled equation), which node reports as failing; none is a CR-632 test. The file `editEqualityInChromium.test.ts` is not in the CR's diff.

## 4. SwRS and markers
Judged SHA 031f9f8. Diff touches SwRS files FM-002, REVIEW-005, REVIEW-076, TRUST-022, WORK-015, WORK-016 and `requirements/tiers/log.md` (`git diff origin/main...HEAD --stat -- requirements`). `grep` shows each cited id with markers in src and test (WORK-015 src 15 / test 23, WORK-016 4/6, WORK-020 6/11, REVIEW-005 4/3, REVIEW-043 4/4, REVIEW-044 2/1, REVIEW-076 21/12, TABLE-027 1/2, FM-002 4/5, TRUST-022 3/3); new `@tests_req ...WORK-015#S15` and `#S16` exist and the scenarios S15 and S16 are in WORK-015. `just requirements-lint`: not run by me; part of `just check`, recorded pass "before first push at a197464: just check: pass" (same tree as 953437e3 plus docs), and the forge `static` job passes at 031f9f8 (run 50066136333).

## 5. Changelog
Judged SHA 031f9f8. `git diff origin/main...HEAD -- CHANGELOG.md`: one line added under `## Unreleased`, ending "(CR-632, PR #735)"; no speed or memory claim. Pass.

## 6. CI at the head
`gh pr checks 735`: static, static-windows, security, visual, visual-2, visual-3, visual-4, embed, viewer-graph all pass; run 50066136333 headSha 031f9f8, success. Heavy workflow_dispatch run 50066391460 headSha 031f9f8, success. Long gate: none run by me; handback owns it.

## Background tasks
One background task of mine (Chromium run, id bjvvbgl38) ended with exit 0 before the verdict; nothing left running.

## Second pass at c1ae903 (rebase onto origin/main 3cc4a4c8)
Judged SHA c1ae903. `git range-diff origin/main 031f9f8b HEAD`: only context moves in package.json (test:viewer-graph line of main) and CHANGELOG.md; the changelog-citation commit folded in; code unchanged.
- Sections 1 and 3 rerun. `npx tsc -p .` exit 0; the host/session command of section 1: `tests 99, pass 99, fail 0`. Chromium command of section 3 (`STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs verify out/test/host-web/commentThenEditInChromium.test.js out/test/host-web/editEqualityInChromium.test.js`): `tests 152, pass 128, fail 0, todo 24` (the todo cases are PR #710's, not failures); "CR-632: a comment is created, then an edit brings the blocks back to their former lines" passes.
- Section 5 changelog: `git diff origin/main...HEAD -- CHANGELOG.md` adds exactly one line, "(CR-632, PR #735)"; main's CFM line kept untouched.
- Section 4 markers: SwRS and test files unchanged by the range-diff; carried from 031f9f8.
- Section 6: `gh pr checks 735` at c1ae903: static, static-windows, security, visual 1-4, embed, viewer-graph all pass (run 50079792056); heavy run 50079802967 pass after one rerun of static (flake, same job green in the PR run; recorded in notes).
- PR body (work/pr-body.md): claims match section 1-5 proofs and the diff; counters, Known gaps (UNVERIFIED margins) stated; unchanged since first pass. Test-plan boxes unchecked.
- Background: my Chromium run (bfaq9srup) ended exit 0; nothing left running.
