# CR-697 verification: NOT VERIFIED

Head: faf5868e3da9e5797f2c2cc1c8c64514db5ab5c2

The tests and their behaviour meet the specification. Three claims fail only on what the specification says the pull request must give. The fix is a PR-body edit; no code change and no new commit is needed.

- Failed: C4 (the PR body names no break and no failed assertion per walk)
- Failed: C6 (the PR body gives no heavy run link, measured time or limits; the run itself is proven)
- Failed: C14 (the PR body gives no job times before and after, and no walk times; CI is green)

## Method

- Head: `git -C <worktree> rev-parse HEAD` = faf5868e3da9e5797f2c2cc1c8c64514db5ab5c2; `status --short` empty at start and at the end. PR 835 head is the same SHA, base `chantier/batch-16/cr-693-...` (f9f3f08b).
- Forge: `gh pr checks 835`: every job that ran passes (static 4m34, static-windows 6m3, visual-3 4m51, viewer-graph, security and the others); the real VS Code jobs are skipped on a pull request.
- Fast gate: not run by me. Note "before first push at faf5868: just check: pass"; log `gates/check-pushed-r2.log`, first line faf5868e..., last lines "check: passed / EXIT 0". No long gate is configured (`handoff CR-697`).
- Run by me under the way-out "the CR changes what a check covers or adds it": `test:walks` (new) and `installAndPackage.test.js` (new in `test:security`).
- Carried from 73c9c54: C6 and C7 (heavy run). `git diff 73c9c54 faf5868e` changes 8 files; the only one the acceptance job runs differently is one added marker comment in the installed-window test (`ci.yml`: a comment; `unpack_vsix.py`: a docstring).

## Claims

C1: VERIFIED at faf5868.
`python -I verifier/count_paths.py <worktree> f9f3f08b faf5868e` (`verifier/evidence/count-paths.txt`):
base: 184 paths, without Tested by 177, without Accepted by 150; trust 9 paths, 0 with tests_req outside test/integration/, 5 with accepts_req.
head: 184 paths, without Tested by 168, without Accepted by 146; trust 9 paths, 9 and 9.

C2: VERIFIED at faf5868.
`just requirements-chunks` (exit 0), then `npm run site` ("Built static site at ...out\site"). `verifier/site_paths.py` on `out/site/requirements/trust`: "9 paths, 0 empty lists" over the seven pages, same lists as on the chunks (`verifier/evidence/built-site-paths.txt`). Screenshot of one page: `verifier/evidence/site-trust-005-paths.png`. (`npm run site:gallery` stops locally with "the final review report is missing"; it needs end-to-end outputs and is not part of this claim.)

C3: VERIFIED at faf5868.
Local Windows, `STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks`: tests 9, pass 9, fail 0, skipped 0 (`verifier/evidence/walks-local.txt`). CI job visual-3, run 51970492335: the same 9 pass, 0 skipped (`verifier/evidence/walks-ci.txt`).

C4: NOT VERIFIED at faf5868: walks proven, the PR body part is missing.
Walks: one temporary break of `src/` of my own per walk, each restored, rebuilt, worktree clean (`verifier/evidence/breaks.txt`, `verifier/breaks.sh`):
| Path | Break | Failing assertion |
| --- | --- | --- |
| Restricted edit (001) | the save is refused with restricted reads (`blockEdits.ts`) | "Timed out ... waiting for the save to write the edited text" |
| Local image (002) | the document folder is no resource root (`rendering.ts`) | "no allowed folder holds C:\studio-walk\workspace" |
| Hostile document (003) | an unresolved remote resource is kept (`html-sanitizer.ts`) | loads ['IMG','IMG'], expected [] |
| Copy button (004, first) | nothing is written to the clipboard (`hostRequests.ts`) | "Timed out ... waiting for the host to write the code and the page to say Copied" |
| Content patch (004, second) | the page keeps the old request id (`contentPatch.ts`) | "the page does not carry the identity of the new render" |
| Visible texts (005) | the label says "Refresh Sphinx preview" (`previewToolbar.ts`) | ['Refresh Sphinx preview'], expected [] |
| No connection (007) | the host fetches 127.0.0.1 (`rendering.ts`) | "the host process opened a connection" |
Each run: 1 walk fails (002 also fails the two bench checks), the others pass.
The specification's example "a sanitizer that keeps scripts" does not fail the hostile walk: with only the script branch of the sanitizer skipped, 9 of 9 pass. The renderer removes a document script before the sanitizer, so the page holds none (`probe-hostile.test.cjs`: scripts [], with the tag filter also off). The path is not broken by that break; the PR should not name it.
PR body: neither `pr-body.md` nor the posted body "names the temporary break in `src/` and the assertion that failed" per walk; it says only "each walk on the bench failed under a temporary break of the product code".

C5: VERIFIED at faf5868.
The bench checks "the bench serves a file only from a folder the session allows" (200 inside, 403 outside) and "the bench gives an untrusted workspace restricted reads" pass locally and in visual-3; both fail under my resource-root break (C4, 002).

C6: NOT VERIFIED; the run is proven, carried from 73c9c54: only a marker comment differs in what the job runs. The PR body part is missing.
Run 51963048467 (workflow_dispatch, head 73c9c54, success), job `acceptance (trust-security)`, 95 s, test step 62 s (`verifier/evidence/acceptance-heavy.txt`): "Extension 'markdown-okf-schema-studio.vsix' was successfully installed.", steps installed-offline, installed-visible-texts, installed-icon done, "ACCEPTANCE passed: trust-security.vsix.acceptance (vsix) in 29 s", "ci-acceptance: passed". The log names the walks by step name. It does not print the folder path: that the window ran the installed folder rests on `installedStudio()`, which fails the passing walks otherwise ("the window runs another folder than the installed VSIX").
PR body: no run link, no measured time, no limits (kept at 5 min job, 3 min step).

C7: VERIFIED, carried from 73c9c54: only a marker comment differs in the walk that shows the Extensions view.
The heavy run published the screenshot (artifact `e2e-acceptance-trust-security-attempt-1`): `verifier/evidence/extensions-view-ci-73c9c54.png`. Look: Extensions view "@installed", one entry "Markdown OKF-Sc..." with its M icon, publisher masked; no user name, no home folder. The local `evidence/extensions-view-windows.png` passes the same look.

C8: VERIFIED at faf5868 (bench) and carried from 73c9c54 (installed window).
Bench walk "showing code, maths and diagrams opens no connection" passes: no host connection, then a deliberate `http.get` and `page.goto` on 127.0.0.1 that both recorders must report (`trust.test.ts` 158-175); it fails under a planted fetch (C4, 007). Installed window: "connections while the document was shown: []", 44 page requests; the walk passes only if the recorder reports its deliberate connections, one from a worker (`trust-security.vsix.acceptance.ts` 218-223).

C9: VERIFIED at faf5868.
CI run 51970492335, `check/security.log` of `static` and of `static-windows`: the install test passes, "Node.js 24.24.0: npm ci succeeded on the files git tracks", "VSIX read: ...markdown-okf-schema-studio.vsix (14548902 bytes)"; 190 pass, 0 fail in each. Local Windows run of `installAndPackage.test.js`: 2 pass, Node.js 24.22.2; `git status --short --ignored` identical before and after (`verifier/evidence/install-package.txt`).

C12: VERIFIED at faf5868.
`count_paths.py`: 25 live trust SwRS, 112 scenarios, 112 with a test marker, no marker naming a missing scenario. The diff corrects one marker, `test/page/chartCsp.test.ts` TRUST-006 S3 to S2 (S2 is the directive table with script-src; S3 keeps its test in `test/security/html-policy.test.ts`). The PR body names that correction.

C13: VERIFIED at faf5868.
"before first push at faf5868: just check: pass"; `gates/check-pushed-r2.log`: check-markers passed, requirements-lint passed, "check: passed". CI static at head: "743 requirements, 0 errors", "12 files on the marker baseline", "check-limits: passed (... 0 on the size baseline)". No baseline file is among the 30 files of the diff.

C14: NOT VERIFIED at faf5868: CI green, the PR body part is missing.
CI is green at the head (Method). Job durations (`gh run view`), base run 51949917311 (f9f3f08b) to head run 51970492335:
| Job | Before | After | Limit |
| --- | --- | --- | --- |
| visual | 413 s | 353 s | |
| visual-3 (runs the walks) | 274 s | 291 s | 720 s |
| static | 161 s | 274 s | 480 s |
| static-windows | 338 s | 363 s | 660 s |
Walk times in visual-3 at head: 001 1.9 s, 002 0.2 s, 003 0.2 s, 004 first 1.7 s, 004 second 0.3 s, 005 0.2 s, 007 0.8 s, bench checks 0.2 s and 0.4 s. Install and package test: 107 s on static, 203 s on static-windows. Installed window in the heavy run: 29 s.
PR body: gives none of these.

C15: VERIFIED at faf5868.
`git diff --name-only f9f3f08b faf5868e -- src test/site/requirementsSite`: 0 files (judged against the PR base: this is a stacked PR, and a diff with `origin/main` today also holds the lower PR's `src/`). `grep "^acceptance_exemption: true" requirements/tiers`: no line.

C16: VERIFIED at faf5868.
The test reads the VSIX the test above it wrote at this head and prints 'product name "Markdown OKF-Schema Studio", icon images/logo.png, 256 by 256 pixels' (static, static-windows, local). It passes only if a prepared copy without the icon and one with a 128 by 128 icon are both refused (`installAndPackage.test.ts`, `assert.throws` twice).

## PR body (read for the items the specification asks of it; `pr-body.md` is not yet posted)

- Missing: C4, C6 and C14 above. The tables here give the figures. A PR body takes no scenario ids: name the paths by title.
- The posted body (updated 15:47:36Z) is older than `pr-body.md`: its Known gaps line ("the Linux run in CI and the job time limits are still to be confirmed") is out of date.

Wording: Known gaps: "the final commit changes only a requirement marker comment in the installed-window test" -> "of what the real VS Code jobs run, the final commit changes only a requirement marker comment in the installed-window test" (the commit changes 8 files)
Wording: Impacts: "which takes under two minutes more on a developer machine" -> "which takes two to three minutes more on a developer machine" (my local run of the install test alone: 166 s; the Coder's recorded run: 1 min 52 s with the built-package test)

## Images

Looked at once each: `extensions-view-ci-73c9c54.png`, `site-trust-005-paths.png`, `evidence/extensions-view-windows.png`. None shows a user name or a home folder. The PR body carries no image (its diagram is Mermaid text).
