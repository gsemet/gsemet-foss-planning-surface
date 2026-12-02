# Spec critic, round 1 (2026-12-01)

Blocking
B1. detect-secrets flags the committed .secrets.baseline inside the git-archive export (it skips a baseline only when it is the file named in --baseline; the spec passes a copy under out/reports/security/); every hashed_secret is a quoted hex string → endless loop; --exclude-files is banned. Fix: run from inside the export against the export's own copy (`cd out/security/tree && detect-secrets scan --all-files --no-verify --baseline .secrets.baseline`), then copy the result to out/reports/security/. Say where it runs (paths relative to the repo root).
B2. git archive runs the LFS smudge filter (checked: `git archive 860e9424 images/logo.png` gives the real PNG; Git for Windows sets filter.lfs.smudge system-wide; 307 LFS files). The CI job checks out without LFS → the export downloads or fails, and CI and local differ (CI rule 2). Fix: export without smudge on every system (`GIT_LFS_SKIP_SMUDGE=1 git archive …` or `git -c filter.lfs.smudge= -c filter.lfs.process= -c filter.lfs.required=false archive …`). Recount the 13 false positives on a pointer export.

Should fix
S1. Semgrep respects .gitignore (out/ is ignored) and its default ignore list skips test/ and tests/ (verify on the pinned version). Run with --no-git-ignore and a committed .semgrepignore stating the scope; the summary prints the file count and fails at zero. The planted eval( of proof item 2 sits in a folder semgrep and plugin-scanner both read.
S2. New ERROR rules match three deliberate test lines: test/build/test_workflows.py:802 (eval, # noqa: S307), test/page/modules/vegaChart.test.ts:83 (new Function, guard test), test/page/chartCsp.test.ts:65 (setTimeout string, CSP test). Chief of Staff's decision: each gets an inline `nosemgrep` (`# nosemgrep` for Python, `// nosemgrep` for TS) with the reason on the same line, listed in the spec and the PR body. The `$$eval` rewrite of 4.2 item 5 is limited to `.agents/` and `skills/` (what HOL flagged); test/page/frameReadsInChromium.test.ts (lines 193, 239, 343) stays.
S3. release-tests runs a fixed list of pytest files; add the summary script's new test file to it.
S4. `just update` (justfile line 114) runs an exact `uv sync --upgrade --group …`; add the security group there, or `just security-scan` (--no-sync) fails after an update.
S5. CI rule 11 gives 15 minutes for "the others": Chief of Staff's decision: timeout-minutes 15.

Minor
M1. The offline proof via proxy variables catches only proxy-honouring clients; say so.
M2. `uvx --from plugin-scanner==<v>` is a one-time manual check, never part of the scan; say so.
M3. test/build/test_release.py keeps its own PLUGIN_MANIFESTS (line 18) and its setup creates only .claude-plugin/ (line 140); name both so the test covers .codex-plugin/.
M4. qa.mjs is a QA script: the commit type is left to the Driver under the commit guideline.
M5. summary.json is stale (not edited by hand; the CLI refreshes it).

Issue comment (Chief of Staff accepts both):
- "complete the plugin manifest's interface fields" → "add a Codex plugin manifest with its interface fields complete".
- Add one line: the job scans the files, not the git history, which GitHub secret scanning covers.
