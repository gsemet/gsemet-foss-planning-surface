Head: 374c89b67e1e8f5dda83704ebe1551186dc4fccf

All claims judged at 374c89b67e1e8f5dda83704ebe1551186dc4fccf.

1. Diff lists only CONTRIBUTING.md and AGENTS.md. `git diff --stat origin/main...HEAD`: `AGENTS.md | 2 ++`, `CONTRIBUTING.md | 37 +++++++++++++++++++++++++++++++++++++`, 2 files, 39 insertions. So .secrets.baseline, .gitleaks.toml, .semgrep/, .plugin-scanner-allowed.json are unchanged. PASS.
2. `just security-scan` run by me in the worktree at the committed head. Last lines: `detect-secrets 1.5.0: 17 high (new 0, allowed 17, stale allowances 0)`; `gitleaks: 17 findings in committed files, 17 allowed`; `security-scan: passed for commit 374c89b67e1e8f5dda83704ebe1551186dc4fccf (blocking findings 0, failures 0)`. PASS.
3. Example lines are in test/core/render/plantUmlEnvironment.test.ts lines 14, 16, 17, 18 (grep) with the same text as the section. `node --test out/test/core/render/plantUmlEnvironment.test.js`: 2 tests, pass 2, fail 0 (the project's runner is node:test, not vitest). PASS.
4. Links: test/core/render/plantUmlEnvironment.test.ts exists; test/build/test_gitleaks_binary.py exists and holds `def google_key() -> str:` at line 34. AGENTS.md anchor `#fake-secrets-in-tests` matches the heading at CONTRIBUTING.md:101. PASS.
5. `just release-tests`: my own run exceeded 10 minutes and was stopped by me; not claimed. Cited instead: pre-push note `before first push at 374c89b: just release-tests: pass`, forge check `static pass` at this head. I ran `uv run --no-sync pytest test/build/test_guideline_isolation.py -q`: 9 passed. PASS (cited, with the isolation test run).
6. Preflight: pre-push note `before first push at 374c89b: just preflight (Windows: static + security): pass`; `gh pr checks 707`: static, static-windows, security, embed, viewer-graph, checks, visual-scope pass; the rest skipping by scope. PASS (cited).
7. Text constraints: grep of added lines for driver/inspector/verifier/foreman/coder/change-requests-lifecycle: no match. No counter-example literal in the section (example is the join form only; the scan passed). PASS.
8. PR description as posted (title "docs: explain how to write fake secrets the security scan accepts"): matches the diff (section plus AGENTS.md line); Review box checked with note "approved at 374c89b (carried from abe058d, same diff)", matching the record in the facts (r1 approved at abe058dd, committed as 374c89b). Verified and CI boxes unchecked on purpose. Internal references only in "Internal references". PASS.

Wording: none.

No background task of mine is left (the release-tests run was stopped).

Description pass at 374c89b67e1e8f5dda83704ebe1551186dc4fccf (gh pr view 707, head matches):
9. Body matches the diff (section after "Security scan environments", AGENTS.md line). PASS.
10. FAIL: Test plan says `just release-tests` passed (767). The count 767 appears nowhere in the record (grep of the CR folder finds it only in work/pr-body.md); the pre-push note says only "pass". Stated fact with no proof.
Wording: Test plan: "`just release-tests` passed (767)" -> "`just release-tests` passed"  (or record the count's log)
Wording: Test plan: "[x] Verified at `374c89b`" -> unchecked until the verdict is recorded (box checked before verdict)

NOT VERIFIED

Second description pass at 374c89b67e1e8f5dda83704ebe1551186dc4fccf (gh pr view 707 --json body,headRefOid: head matches):
11. Body matches `git diff --stat origin/main...HEAD` (AGENTS.md +2, CONTRIBUTING.md +37) and the diff text (section, AGENTS.md line, example lines, google_key pointer). PASS.
12. Test plan "just release-tests passed" (no count): record note `before first push at 374c89b: just release-tests: pass`. "just preflight ... passed" and "security-scan passed, detect-secrets new 0": notes plus my run in claim 2. PASS.
13. Review box: record `r1 approved at abe058dd, committed as 374c89b`. CI box: `gh pr checks 707`: static, static-windows, security, embed, viewer-graph pass; rest skipping. Verified box: valid with this verdict. Internal references only in their section. PASS.
Wording: none.

VERIFIED
