# Verifier report, CR-643, PR #742 "feat: add Markdown Studio canvas for GitHub Copilot App"

Verdict: NOT VERIFIED
Head under test: 16ca2875ef815c7245958b1b010b645624b137ec (= `origin/pr-742`, branch `az02065-irn77543-studio-copilot-canvas`, one commit on 6216f60f, draft)
`origin/main`: 7eb5b696. Merge base of the head with `origin/main`: 6216f60f (the brief names 56fb1560, which is an older ancestor; the PR diff against 6216f60f is 43 files, +2596/-34). The head does not contain 7eb5b696 (3 commits behind); not rebased, judged as is. See F17.
Machine: Windows 11, Node 24.24.0, worktree detached at the head. Logs: `work/logs/`. Findings: `evidence/findings.md` (F1..F18).

Why not verified: F1 (WebKit never ran, stated as run), F2 (live Copilot App never shown, log says verified), F3 (Review and CI green ticked with no proof), F4 (no local green `just check`), F5 ("atomic" overstated). Claims 1, 2, 3, 4, 5, 7, 8 hold. Claim 12 is UNVERIFIED by decision (Q2).

Decisions applied: Q1 no heavy CI dispatch (integration, acceptance, stress, perf: skipped, never run); Q2 no live walkthrough; Q3 no issue line; Q4 raised (F18).

## Commands run (all at the head, exit codes)

| Command | Result | Log |
| --- | --- | --- |
| `just dev` | exit 0 | just-dev.log |
| `just requirements-lint` | exit 0, "108 StRS checked, all parse" | requirements-lint.log |
| `just requirements-ids-check` (base origin/main) | "passed (7 ids added, 91 refs compared)" | requirements-ids-check.log |
| `just check-markers` | "15 companion file(s), 621 in-force SwRS marked" | check-markers.log |
| `just check-boundaries` | "no dependency violations found (653 modules)" | check-boundaries.log |
| `just check-limits` | "passed (1883 files, 0 on the size baseline)" | check-limits.log |
| `just embed-api-check` | "docs/embed/api.d.ts matches the declaration of the sources" | embed-api-check.log |
| `just check-no-merge-commits` | "1 commits since origin/main, no merge commit" | check-no-merge-commits.log |
| `just compile` | exit 0 | compile.log |
| `node --import ./scripts/register-myst-patches.mjs --test out/test/node-services/copilotCanvas.test.js out/test/host-web/webFiles.test.js out/test/core/render/writingSkill.test.js` | tests 36, pass 36, fail 0 for the canvas and webFiles files (summary line of the first run), the writingSkill file passes in the same log | unit-tests.log |
| `uv run --no-sync pytest test/build/test_review_skill.py test/build/test_plugin_manifests.py` | 108 passed | pytest.log |
| `just ci-embed` | "ci-embed: passed"; tests 24, pass 23, fail 0, skipped 1 (WebKit) | ci-embed.log |
| `just check` | NOT COMPLETE: all steps passed except `unit` (hung, no failure line, stopped by me after 40 min) | check.log, `out/reports/check/unit.log` |
| `just security-scan` | "security-scan: passed for commit 16ca2875... (blocking findings 0, failures 0)" | security-scan.log |
| `just package` | "Packaged: out/reports/package/markdown-okf-schema-studio.vsix (264 files)", "package content check: 264 entries checked, all on the allowlist" | package.log |
| `npm run package:copilot` | exit 0, "Installable plugin folder: out\reports\package\copilot-plugin" | package-copilot.log |
| `just preflight` | NOT RUN (Windows: static and security stages only; `check` is incomplete, `security-scan` and `ci-embed` ran separately) | -- |

Heavy jobs `integration`, `acceptance`, `stress`, `perf`: skipped on the forge, not run by me, not green.

## Claims of spec section 5

1. Packaged and out of the VSIX: HOLDS. `npm run package:copilot` produced `out/reports/package/copilot-plugin/com.github.copilot/extensions/markdown-studio/{extension.json,extension.mjs,build/host.cjs,build/assets/,build/LICENSE,build/THIRD-PARTY-NOTICES.md}`, plus `plugin.json`, `LICENSE`, `skills/`. VSIX listing (vsix-listing.txt): 264 entries, no path containing `com.github.copilot`, no `.studio-recovery`; only `extension/skills/*/references/copilot-canvas.md` match "copilot-canvas". `.vscodeignore` line `com.github.copilot/**`. `test_plugin_manifests.py` green, including the new refusal test. Note: `.gitignore` lists `/com.github.copilot/extensions/markdown-studio/build/`; `git status` stays clean after the build. See F2 for the SDK import.
2. Loopback and confinement: HOLDS by reading and tests, with gaps. `server.ts:156` `server.listen(0, "127.0.0.1", ...)`; `server.ts:56` exact `Host` check; `frame?id=` refuses non-UUID and unknown ids (test line 224, 233). `files.ts:44-63` refuses `..`, `.`, hidden segments, `\`, `:`, absolute POSIX and Windows paths, symbolic links, hard links, non-regular files, any path whose realpath differs; bounds 4 MiB document, 16 MiB resource, 128 resources, 32 MiB frame. Tests: "canvas files stay inside the workspace..." (9 escaping candidates, hard link, symbolic link: ran and passed), "reads enforce the ... bounds", "the loopback server rejects ...". Binary `stat()`: `webFiles.test.ts` "a listed binary file the application cannot read as text has the stat of a file" passed. Gaps F11 (bind, Host 403, junction, encoded separators). `just security-scan` green.
3. Stale save and backup: HOLDS. `saveCanvasFile` compares SHA-256 (files.ts:113) and throws 409; tests "a canvas save keeps the previous inode and refuses a stale draft without losing it on restart" (asserts file untouched, draft kept and recovered after restart) and "an external save inserted in the compare/write window is preserved" pass. Backup in `.studio-recovery/` asserted (readdir, content equals the old text). "Atomic" is overstated (F5). Fails at base: see below.
4. External change and deferred refresh: HOLDS. Embed test "the canvas refreshes external Markdown and diagram saves and preserves a conflicting open block" passed in Chromium (ci-embed.log). Mechanism is a 1 s poll, not a watcher (F9). `CanvasFiles` "refresh a read resource" unit test passes.
5. Notification once; reply idempotent and attributed: HOLDS. "persisted comments notify once, a reply is attributed, and replay cannot duplicate or loop" (one send, prompt has ids and no comment text, `name="Copilot"` written, replay after restart returns the same id, re-added message does not notify again); "a rejected notification is visible, not replayed". Default off: `notifyComments = false` (document.ts:42) and the server test shows a renderer report cannot enable it. Embed test "a saved review comment receives a same-thread Copilot reply" passed. F14.
6. Real browser, both themes: PARTIAL. `just ci-embed` green for Chromium (edit, sandboxed iframe, missing-runtime diagnostic). WebKit test skipped, here and in CI (F1). The two screenshots of the body show light and dark mode of a canvas; I did not produce my own screenshots (no live canvas run); they match the code (header: path, checkbox, Reload). F13.
7. No change for VS Code users or embed API: HOLDS with the limits of what ran. `just embed-api-check` green; CI `visual`, `visual-2`, `visual-3`, `visual-4`, `viewer-graph` green; the diff changes no file under `test/visual/` or any reference image (`git diff --stat 6216f60f HEAD` lists none); `webPanel.ts` changes are a refactor plus a new `createUrlIframeFrame`; `webFiles.ts` changes only `stat`. Heavy jobs skipped (Q1), so real VS Code is not covered at this head.
8. Requirements and markers: HOLDS. All 3 StRS and 4 SwRS are `req_lifecycle: proposed`; ids allocated without clash (`requirements-ids-check`); `@implements_req` at code points (server.ts:41, files.ts:31 and :105, document.ts:34-35 and :130, canvasClient.ts:66 and :189, copilot-canvas.mjs:17) and `@tests_req` per test; `@accepts_req` DELIV-005/006/007 on `test/embed/copilotCanvas.test.ts` (lines 72-74, 158-159, 255); log entry in `requirements/tiers/log.md`; lint, ids and markers green. Rule changes listed in F16. Glossary order fails (F6).
9. CHANGELOG, body, commit: PARTIAL.
   - CHANGELOG: TRUE "starts with feat:" (`CHANGELOG.md:5`); TRUE "ends `(PR #742, issue #605)`", no `commit` item; Q4 open (F18).
   - Body follows the template: TRUE sections and English; TRUE no internal ids; TRUE "Fixes #605" ends Summary; FALSE blast radius (F7); FALSE ticks Review and CI green (F3); FALSE "Chromium and WebKit" (F1); FALSE Mermaid "spawns & proxies", `src/embed/` (F8).
   - Screenshots: from `-assets` branch `a1d5a005`, both resolve (HTTP 200, 156003 and 177323 bytes). Look: opened each once. Light: file name `architecture-plan.md`, a note, a diagram; no username, no home folder path. Dark: `architecture-plan.md`, comment by "Reviewer" and "Copilot", dates; no username, no home folder path. Both pass.
   - Commit: TRUE Conventional Commit `feat:` (scope is optional); TRUE `Assisted-by: Google:Gemini 4 Neon`; `just check-no-merge-commits` green. Author email is a company address (the owner's choice).
10. CI at the head: HOLDS as read. `gh pr checks 742`: pass: checks, embed, report, security, static, static-windows, viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope. Skipped, never run, not green: acceptance, integration, perf, stress, toc-loop, release-check, release, tag-release, gallery, pages. The `embed` job skipped the WebKit test.
11. Project gates: PARTIAL. Green: boundaries, limits, markers, lint, ids, embed-api, compile, security-scan, package; inside `just check`: format, min-vscode, release-notes, settings, exports, browser, clip-kit, contracts, release-tests, security, requirements-lint, boundaries, limits, markers, embed-api, compile. `unit` did not finish (F4). `just preflight` not run.
12. Copilot App integration: UNVERIFIED (Q2). Browser tests do not prove the SDK integration: discovery of the extension, `open_canvas`, the `status`, `comments`, `reply` actions, `ctx.session.send` and the `@microsoft/copilot-sdk/extension` import are exercised by no test here. F2.

## "Fails at the merge base" (constitution rule), one test per requirement group

Not run on a copy (the card allows no worktree for this). Proven by absence, deterministic:
- DELIV-042 (`test_copilot_canvas_extension_manifest_is_valid`): `git cat-file -e 6216f60f:com.github.copilot/extensions/markdown-studio/extension.mjs` fails ("exists on disk, but not in '6216f60f'"), so the test's `is_file()` and manifest load fail at the base.
- DELIV-043 (`the loopback server rejects ...`), DELIV-044 (`a canvas save keeps the previous inode ...`), DELIV-045 (`persisted comments notify once ...`): they import `src/node-services/copilotCanvas/{files,document,server}.ts`, none of which exists at 6216f60f (same command, exit 128 for each of server.ts, document.ts, files.ts, canvasClient.ts); the test files do not compile there.
- The only changed behaviour of existing code, binary `stat()` in `webFiles.ts`: the test "a listed binary file the application cannot read as text has the stat of a file" asserts `{ kind: "file" }` and no failing text read; the old `stat` threw `notFound` or returned a directory for a listed file it could not read (diff of `webFiles.ts`). Failing at the base: UNVERIFIED by execution.

## Skill tests (spec 4.1 last paragraph)

`test/core/render/writingSkill.test.ts` is unchanged by the PR; it reads `references/*.md` (lines 21-24) so the new reference is covered for rendering and length only. `test/build/test_review_skill.py` was changed and now checks the references for no link out and no repository path. Neither asserts what the Copilot canvas text says. The two skill files `references/copilot-canvas.md` are identical (`diff` exit 0). F12.

## Dependencies and layers

`package.json`: 3 scripts added (`build:canvas`, `package:copilot`, `dev:canvas`), `test:embed` runs `copilot-canvas.mjs`. `package-lock.json` and `uv.lock` unchanged. `copilot-sdk` appears in neither lock file: the `extension.mjs` import is host-provided (F2). `just check-boundaries` green; no dependency-cruiser file changed.

## Not checked

macOS (CI has none); Linux only through CI; a real Copilot App; heavy CI; WebKit; `just preflight`; a rebase on 7eb5b696.
