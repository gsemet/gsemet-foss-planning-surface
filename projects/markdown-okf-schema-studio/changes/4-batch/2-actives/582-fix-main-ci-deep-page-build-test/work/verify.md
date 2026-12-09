# CR-582, verification (Verifier)

Head: 6a9102d5182dffe361a26cbd7bd26b69be6a0676

PR https://github.com/gsemet/markdown-okf-schema-studio/pull/663 (draft, head = the SHA above, base `main` = merge base 3c7d21ca). Worktree clean (`git status --short`: empty). All claims judged at b49fa82 unless said otherwise.

## 1. The 20,000-deep page-build test passes, unchanged, in seconds: PASS

- `git diff --stat origin/main...HEAD`: 9 files; `test/security/trustReq.pageBuild.requirements.test.ts` is not among them (input, assertions and `timeout: 120_000` unchanged). The only test changes are two new files.
- Local, at b49fa82: `just compile`, then `node --import ./scripts/register-myst-patches.mjs --test --test-name-pattern "20,000" out/test/security/trustReq.pageBuild.requirements.test.js out/test/core/render/contextTagDepth.test.js`: 2 pass; page build 573 ms.
- CI, PR run 48413556908 at b49fa82, artifacts `reports-static*` (`check/security.log`, line 106): Linux 1027.9 ms, Windows 732.8 ms; each 141 tests, 141 pass.
- Before, main run 48389630179 (`gh run view --log-failed`): 126187 ms (Linux), 120009 ms (Windows), both failed.

## 2. contextTagDepth 20,000 duration: PASS

- Head, local: 556 ms (command of claim 1). CI at b49fa82 (`check/unit.log`): 700 ms Linux, 1755 ms Windows.
- Base: 41.4 s, from `work/coder/r1.md` (carried, not re-measured, as the evidence plan allows).

## 3. Equivalence tests pass and fail on broken code: PASS

- `node --import ./scripts/register-myst-patches.mjs --test out/test/core/render/contextTagSplit.test.js out/test/core/render/htmlTagLines.test.js`: 5 pass, 0 fail.
- Mutation, one, in the compiled output: `offsetNodeLines(body, firstLine + levels - 1)` changed to `firstLine + levels`: `contextTagSplit.test.js` 1 pass, 3 fail. Recompiled: 4 pass; `git status` clean.
- Spec area 2 cases are all in `DOCUMENTS` of `contextTagSplit.test.ts`; `@implements_req` CORE-012 and MYST-013 stay on `splitGroupedContextTagHtml` (diff).

## 4. Same rendered HTML and diagnostics at base and head: PASS

- `work/verifier/diff-render.js`: runs `renderPreviewDocument` and `buildPreviewWebviewHtml`; base = the head build with the only two changed source modules replaced by `origin/main`'s (`git show`, esbuild). Nonces normalized. Log: `work/verifier/evidence/diff-render.log`, exit 0.
- 11 named documents (shallow and deep, GitHub alerts, CRLF, 300 and 20,000 levels, raw HTML boxes): HTML, page and diagnostics all SAME. Deep ones hold the cut marker. 20,000 levels: base 23047 ms, head 95 ms (so the base side is the old code).
- 6,000 random documents (tags, blank lines, alerts, fences, quotes, lists, comments, NUL, lone CR, CRLF; 2,484 with rendered context tags): 0 differences in HTML or diagnostics.
- No visual change follows from identical HTML.

## 5. PR jobs and local gate at b49fa82: PASS

- `gh pr checks 663`: checks, report, security, static, static-windows, viewer-graph, visual, visual-2/3/4, visual-scope pass; heavy and release jobs skipped; none failing.
- Gate: no long gate named in chantier.yaml; `chantier handoff CR-582` shows the `long gate passed` box unticked (Driver's to record). `work/preflight-b49fa82.log`, first line `rm -rf out .artifacts`: `check: passed` (security 105.2 s, unit 122.0 s), `ci-static: passed`, `security-scan: passed for commit b49fa8227295f6bd7f2627d48bf4f80720cd90fc (blocking findings 0, failures 0)`, `ci-security: passed`, Windows stages skipped as the project rules say.
- `CHANGELOG.md`: one Unreleased line, references `(CR-582 fix-main-ci-deep-page-build-test, PR #663)`; requirements: only `tested_in_files` and a log entry, no requirement text.

## 6. Heavy run: PASS at 866217a, OPEN at b49fa82

- `gh run view 48411100591` (866217a): completed, success, all jobs. `git diff --stat 866217aa b49fa822`: changelog, requirements, and `@tests_req` comment lines in the two new tests only; no source.
- `gh run view 48413574588` (b49fa82): completed, failure, attempt 1: `integration (1)` failed, `report` and `checks` failed because of it (report log: "integration part 1 did not pass"). Every other job succeeded.
- The failure is unrelated to this diff: `comment-write` step, "one Undo brings the old marker back" (`repairOnSave` in `test/integration/commentWrite.test.ts`: save repair and undo, no render of context tags). The same message failed run 48379955854 (CR-581 branch, 3d3b2d80, 19:20 UTC), which does not hold this change; the same source passed it in run 48411100591.
- Open: no green heavy run exists at b49fa82 itself. The release gate asks for a green heavy run; the Driver's rerun of `integration (1)` is still to do.

## 7. PR body against the diff and the guideline: PASS, one stale figure

- Sections follow the template; Deliverables present; Impacts "No visual change" with its reason (proved by claim 4); no internal reference in the body (`gh pr view --json body` grepped for CR, SwRS, batch, work/: none); two source files, as Blast radius says; no timeout or input changed, as Test plan says.
- "1.7 s on Linux and 1.1 s on Windows": matches run 48411000941 at 866217a (1735 ms, 1141 ms); the head's run is faster (1.0 s, 0.7 s).
- "Known gaps: the CI security step still takes about 100 to 120 s ... about 100 s on its own": true of run 48411000941 (102.7 and 113.7 s; the other test 100 and 112 s), not of the head's run (58.1 and 81.5 s; "the bundle step writes the files the preview loads" 56 and 78 s). Runner variance on an out-of-scope test; suggested wording "about 60 to 120 s". Not blocking.
- "CI green at b49fa82": true of the PR checks, not of the dispatched heavy run (claim 6).
- The historical figures (36 to 58 s, 39 to 67 s) and the per-part split (26 s, 4.2 s) are the Coder's (`work/coder/r1.md`), not re-measured.
- Spec evidence 5 expected the whole security step "far below 99.7 s" on Linux: 58.1 s on the PR run; the rest is the other slow test, out of scope and declared.

## Outside this CR (found while probing, same at base and head)

A GitHub alert directly inside a context tag, with no blank line, empties the block and what follows it: `# T\n\n<outer>\n<middle>\n<inner>\n> [!NOTE]\n> careful\n</inner>\n</middle>\n</outer>\n\nafter\n` renders the heading only, no diagnostic (`diff-render.log`, `shallow-alert-lf`). Pre-existing content loss; worth a backlog item.

## 8. Posted description, second pass at b49fa82: PASS

Supersedes the stale figure of section 7 and the "rerun still to do" of section 6. `gh pr view 663 --json body,headRefOid`: head b49fa82.

- Security step "about 1 to 2 minutes, most of it another test": PR run 48413556908 `check/security.log`: 57.5 s (Linux, 56.2 s in "the bundle step writes the files ...") and 79.4 s (Windows, 78.1 s); run 48411000941 about 103 and 114 s.
- Heavy run 48413574588: attempt 2, completed, failure; the one job that failed on its own is `integration (1)` (`report` and `checks` follow it). Job logs of attempts 1 (148695474118) and 2 (148706703679): "STEP failed: comment-write ... one Undo brings the old marker back".
- Green run 48411100591 at 866217a: success; `git diff --stat 866217aa b49fa822`: changelog, requirements and test files only, no source.
- Other branch: run 48379955854 (CR-581, 3d3b2d80), job 148586754222: same message; 866217a is not an ancestor.
- Autonomous decisions "None.": the spec's Chief of Staff decisions cover paths not taken. No internal reference in the body (grep: no match).
- The heavy run at b49fa82 stays red: disclosed in Known gaps; the release gate (a green heavy run) is still open.

(end of the b49fa82 passes: VERIFIED)

## 9. Posted description, short pass at 6a9102d: PASS

Head is now 6a9102d5182dffe361a26cbd7bd26b69be6a0676, base 6a5e2928. Sections 1 to 5 and 7 were judged at b49fa82 (their "Head" and PR statements are of that pass): carried from b49fa82: clean rebase. Sections 6 and 8 on the red heavy run are superseded below. Short pass: only the posted description was asked.

- Rebase: `git range-diff 3c7d21ca..b49fa822 6a9102d5~2..6a9102d5`: `1: 866217aa = 1: 2e54849b`, `2: b49fa822 = 2: 6a9102d5`; `git diff --stat 3c7d21ca 6a5e2928` (the base move) touches none of the two rendering source files. Worktree clean.
- Heavy run: `gh run view 48418950983 --json headSha,conclusion,attempt,jobs` (judged 6a9102d): headSha 6a9102d, workflow_dispatch, attempt 1, success; every job run succeeded (integration 1 to 3, acceptance, perf, stress 1 and 2, static, security, visual 1 to 4); release-check, toc-loop, pages, tag-release, release skipped. The Known gaps line on a red heavy run is rightly gone.
- PR checks: `gh pr checks 663` (run 48418929823, 6a9102d): all run jobs pass, none failing; the box "CI green at 6a9102d, the on-demand real-window jobs included" holds.
- Review box "passed at 6a9102d (carried from b49fa82)": `chantier log CR-582`: `carry head=6a9102d... verdict_from=b49fa82...`; Inspector approval at 866217a, committed as b49fa82.
- Security step "about 1 to 2 minutes, most of it another test": `check/security.log` of runs 48418929823 and 48418950983 (`work/scratch/artifacts-<run>/`): 72 to 126 s, the bundle test 71 to 124 s of it.
- Page-build on CI "1.7 s Linux, 1.1 s Windows": a sample from the 866217a heavy run; same logs at 6a9102d: 0.9 and 0.8 s (PR run), 1.4 and 1.5 s (heavy run). Same order, runner variance; no wording change asked.
- `gh pr view 663 --json body,headRefOid,isDraft`: head 6a9102d, not draft; no internal reference seen in the body.

VERIFIED
