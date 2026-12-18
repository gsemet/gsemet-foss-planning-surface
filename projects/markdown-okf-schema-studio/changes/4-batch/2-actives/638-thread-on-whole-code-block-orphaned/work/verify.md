# CR-638 verify: VERIFIED (full pass at 7cdbc1a, delta pass at 64e322e)
Result: VERIFIED. The whole-block, CFM display, export and hostBridge claims are proven by a before and after run at the head.
Head: 64e322e7cdc60ff5ab048bb1b7414fd2e014c323
Delta: 7cdbc1a..64e322e is one changelog line (section 9); every other claim below is carried from 7cdbc1a
Base: 56fb1560d5bacfefc2e55c9637f3abaeff3da8da (origin/main, also the merge base; the PR head contains it)
UNVERIFIED: literalinclude alone under the Sphinx engine (builtin render only: text highlight, not orphaned)
UNVERIFIED: screenshots from a real VS Code window (none available; the Chromium render of the real preview page stands in)
UNVERIFIED: `just check-markers`, `just requirements-lint`, `just preflight` (owed to CI and the Driver; cited in claim 8, not run by me)
Not run by me: `hostBridgeInChromium` under the load of `just check` (the Coder's note and the pre-push log cite it)
open: none

## How the before was made
A detached worktree of the base (56fb1560) got the head's tree for everything but `src/` (`git checkout 7cdbc1a4 -- .`, then `git checkout 56fb1560 -- src`), so the head's tests, CFM page and `0.1.json` ran against the base's code. Built there with `npm run compile`, `bundle`, `bundle:web-host`. For the hostBridge base rate the base's own test file was restored. The worktree was removed afterwards (junction to the head's `node_modules` unlinked first; the head's `node_modules` intact, 539 entries).
Logs: `work/verifier/logs/`. Capture script: `work/scratch/verifier/capture.mjs`.

## 1. Whole-block cases on the real render, before and after (judged at 7cdbc1a4)
Command (cwd the worktree): `STUDIO_REQUIRE_CHROMIUM=1 node --import ./scripts/register-myst-patches.mjs --test --test-reporter=spec out/test/page/commentHighlightBlocksInChromium.test.js`
- Head: `ℹ tests 22, pass 22, fail 0` (`logs/head-blocks.log`).
- Base code: `ℹ tests 22, pass 12, fail 10` (`logs/base-blocks.log`). Failing before, passing after: whole block frame + badge + popover; resolved frame (dotted) and "Resolved"; code in a note; `code-block` caption + code; words + code without caption; two threads on one block; code target whose rank is gone; comments hidden; drag selection keeps popover and offers Set target; Enter and Space on the framed block.
- Pass on both (regression guards, as the Coder said): diagram alone / `literalinclude` stays highlighted; box of the `pre` unchanged by the frame; drag ending in the code with the popover closed.

## 2. CFM display capture (example 20) (7cdbc1a4)
`... --test out/test/site/cfmSpec.browser.test.js` after `npm run bundle` and `npm run bundle:web-host`.
- Head: `tests 4, pass 4, fail 0` (`logs/head-cfm.log`), reading the head's `docs/cfm/0.1/index.md` and `0.1.json`.
- Base code with the head's page and spec: `pass 1, fail 3`, `Error: example 20: the thread t_5e6f7a8b has no highlight on the page` (`logs/base-cfm.log`).
- `0.1.json` has 0 occurrences of `orphaned`; the `display` field, its `orphaned` mapping and branch are gone from `test/site/cfmSource.ts`, `test/site/cfmCapture.ts`, `test/core/render/cfmSpecExamples.test.ts` (`grep` finds no `display`); replaced by `on: "pre"`, which `checkDisplayed` requires as `pre[data-okf-comment-thread="t_5e6f7a8b"]` and clicks to open the popover. Example 21 keeps its code target; its tests below pass.
- `git tag --contains 3cc4a4c8` at the head: empty (0 lines), so CFM 0.1 is edited in place, as the specification allows. `docs/cfm/0.1/index.md` example 20 result and one sentence under "What a thread can be attached to": read in the diff, as specified.

## 3. HTML export, unit tests, example 21 (7cdbc1a4)
`node --import ./scripts/register-myst-patches.mjs --test out/test/core/export/htmlExport.test.js out/test/core/render/cfmSpecExamples.test.js out/test/page/modules/commentDocumentThreads.test.js out/test/page/modules/commentCodeTargets.test.js out/test/page/modules/codeRetarget.test.js`: `tests 133, pass 133, fail 0` (`logs/head-unit.log`). `commentCodeTargets.test.ts` and `codeRetarget.test.ts` are not in the diff (unchanged, pass).
On the base code, `htmlExport.test.js` and `commentDocumentThreads.test.js`: `pass 37, fail 8`, including "a code block framed by a comment highlight is exported with its code and without the frame, its role and its badge" and the hidden-comments, drag, second-thread, rank-gone and text-plus-code cases (`logs/base-unit.log`). The export change is `src/core/export/exportContent.ts`: `pre` joins `img` for removing `role` and `aria-haspopup` (`tabindex` and `data-okf-comment*` were stripped for every element already).

## 4. hostBridgeInChromium, the test file alone, 30 runs each (`loop.sh`, `STUDIO_REQUIRE_CHROMIUM=1`)
- Head (fixed test): `head: runs=30 pass=30 fail=0`; each run's file: 6 tests, 6 pass (`logs/head-run-*.log`).
- Base (original test): `base: runs=30 pass=19 fail=11`; all 11 failures are "a preference the reader sets is still set after the application's page reloads", `AssertionError: the reader's choice came back — 'cream' !== 'current'` (`logs/base-run-*.log`). Rate on the base 37% (the Coder 83%, the Investigator 67%: it varies with load).
- The fix is the test's wait only (diff of `test/host-web/hostBridgeInChromium.test.ts`): from "any key of the prefix" to `localStorage.getItem("markdownOkfSchemaStudio.previewThemeMode") === '"current"'`; the assertion and its intent are unchanged; no skip, retry or longer timeout. Cause (any-key wait met by the `viewPreferences` key before the theme write): consistent with the failure on the base and the cure on the head. No product code changed for it, so no EMBED-014 change is owed.

## 5. Screenshots, real-render Chromium, light ("white") theme, `work/verifier/evidence/` (7cdbc1a4 and base)
Made-up content only; each image opened once; none shows the username, a home folder or a path (page content only, no title bar).
- `before-e20-white.png`: base, example 20: block unmarked, "Orphaned comments" box "(no quoted text) Bob: Is this the right formula?". Look: pass.
- `after-e20-white.png` / `after-e20-white-popover.png`: head: the whole dark code block is outlined in yellow, copy button kept, badge on its own line below at the right, popover of Bob with Resolve, Delete, Reply; no orphan box. The badge is hidden under the toolbar in the first image (toolbar hint), visible in the popover one. Look: pass.
- `after-block-in-context-white.png`: heading and text around; outlined block, badge below, the text after the block stays where it is. Look: pass.
- `after-block-resolved-white.png`: dotted outline and dimmed badge (resolved). Look: pass.
- `after-e20-dark.png`: dark theme, brown outline visible on the dark page. Look: pass.
- `before-e21-white-popover.png` and `after-e21-white-popover.png`: line thread (example 21), identical: only the three letters "Ada" highlighted, with handles, popover of Ada. Look: pass (unchanged).
Facts counted by the script: head e20 `{"pre":1,"badges":1,"orphans":0}`, e21 `{"marks":1,"pre":0,"badges":0,"orphans":0}`; base e20 `{"pre":0,"badges":0,"orphans":1}`, e21 unchanged.

## 6. Other items
- Hidden comments: test "with the comments hidden, the frame ... is not drawn and a click opens nothing" fails on the base, passes at the head (claim 1); the Coder's assertion that the badge computes `display: none` is in that test.
- CHANGELOG: one `- fix:` line at the top of `## Unreleased` (diff read), ends with "(CR-638)"; the line is a Wording matter only if the project forbids CR ids in the changelog: not judged here (no PR description pass).
- `docs/user/review-comments.md`: the paragraph states the whole-block outline, the second-thread badge and the rank-gone badge. `grep -i orphan skills/`: no sentence of the writing skill says a whole-block thread is orphaned, so no skill change is owed.
- Requirement files REVIEW-010, 027, 047, 060 and `requirements/tiers/log.md` changed (diff stat).

## 7. The head and the process
- `git diff --stat 5d94de1b 7cdbc1a4`: `.secrets.baseline` only, one line (the Round 3 allowance). `git merge-base --is-ancestor origin/main HEAD`: true. `gh pr view 743`: headRefOid 7cdbc1a42e4d92c7efc8de1512ecb8392e6adcfd, draft, MERGEABLE.
- Notes: rounds approved (r1 FIX-REQUIRED then r2, r3 approved) as in the brief's notes; I did not rerun `$CHANTIER log`.

## 8. Checks owed to CI, cited, not run
`gh pr checks 743` at the head 7cdbc1a: checks, embed, report, security, static (which runs `just check-markers`, `just requirements-lint` and `just requirements-ids-check`), static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope: pass; acceptance, gallery, integration, pages, perf, release, release-check, stress, tag-release, toc-loop: skipping (heavy jobs are for `main` or a `heavy=true` run). Before the first push at 5d94de1: `just check` pass, `work/check-prepush.log` ends `check: passed` (total 1055.5 s, unit, contracts, security passed). The earlier security failure at 5d94de1 was the stale allowance in `.secrets.baseline`, fixed at 7cdbc1a (CI security pass there).

## 9. Delta pass 7cdbc1a..64e322e (judged at 64e322e)
- `git diff --stat 7cdbc1a..64e322e`: `CHANGELOG.md | 2 +-`, 1 insertion, 1 deletion. The line only gains its references: `(CR-638)` becomes `(CR-638 thread-on-whole-code-block-orphaned, PR #743)`, the format of "CHANGELOG line" in pull-request.guidelines.md (CR item, then PR item; the same shape as the neighbouring lines). Pass.
- carried from 7cdbc1a: only a changelog line changed (claims 1 to 8; no source, test or doc outside CHANGELOG.md in the interdiff).
- CI at 64e322e: `gh pr checks 743`: embed, checks, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope pass; acceptance, gallery, integration, pages, perf, release, release-check, stress, tag-release, toc-loop skipping. The visual job's first red (copy-button click timeout in hostBridgeInChromium, run 50307303030) passed on `gh run rerun --failed`; the interdiff holds no code, so it is an infra flake, as the log note says. `$CHANTIER log`: "CI: gh pr checks 743 at 64e322e: all non-skipped pass (after infra re-run)".
- `gh pr view 743` headRefOid: 64e322e7cdc60ff5ab048bb1b7414fd2e014c323.
- Description pass: result in `work/verify-description.md` (VERIFIED, Wording lines only).
