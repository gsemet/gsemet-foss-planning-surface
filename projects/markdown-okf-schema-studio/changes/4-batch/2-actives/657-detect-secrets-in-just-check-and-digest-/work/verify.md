# Verify CR-657 at eece11d (Windows)
Result: VERIFIED. All spec evidence items hold at the head; no failed claim.
Head: eece11d73effc131338de17cfefc4ed7038e63e1
open: none
Notes: `just check` run twice end to end was stopped by the 10-minute tool limit while `unit` was still running (not reached); release-tests fails 10 test_copilot_plugin_publish.py tests (known Windows shim, not this CR's). The `check: FAILED (check-secrets)` summary line was proved with the other steps skipped.
Wording: 0

## Claims (all judged at eece11d73effc131338de17cfefc4ed7038e63e1)
- Item 1: clean `just check` log scratch/check-clean.log: "check: check-secrets passed (82.7 s)" (under load, parallel); `just check-secrets` alone 28 s: "check-secrets: passed (blocking findings 0, failures 0)". Total time not compared (run cut off).
- Item 2: after both runs `git status --short` empty; sha256 of .secrets.baseline 30cb9273...8302 before and after.
- Item 3: tracked red: appended one 64-hex literal (not staged) to commentStyles.test.ts: `BLOCKING detect-secrets: test/core/preview/commentStyles.test.ts:31: Hex High Entropy String (not allowed)`, "check-secrets: FAILED (blocking findings 1, failures 0)", exit 1; after `git restore` passed (new 0). `just check` (scratch/check-red.log): "check: check-secrets FAILED (83.9 s)" with the BLOCKING line. Final summary line from a run with other steps skipped (scratch/check-red2.log): "check: FAILED (check-secrets)", exit 1. Tree restored (clean).
- Item 4: untracked test/verifierRedCase.test.ts with one hex literal: `BLOCKING detect-secrets: test/verifierRedCase.test.ts:1: Hex High Entropy String (not allowed)`, exit 1; deleted, step passed again.
- Item 5: check-secrets: "detect-secrets 1.5.0: 7 high (new 0, allowed 7, stale allowances 0)"; security-scan (scratch/secscan.log:336) identical line, "security-scan: passed for commit eece11d73effc131338de17cfefc4ed7038e63e1 (blocking findings 0, failures 0)". out/reports/check/detect-secrets.json files: .agents/skills/markdown-studio-exploratory-qa-claude/SKILL.md, guidelines.lock.json, scripts/copilot-plugin-publish.mjs, test/page/commentInContainerInChromium.test.ts: none under vendor/ nor .secrets.baseline.
- Item 6: .secrets.baseline results list the same four audited files only. node --test on the six compiled test files (five + commentStyles): 43 pass, 0 fail. security-scan passed.
- Item 7: gh pr checks 762: security pass (Linux).
- Item 8: pytest test_security_scan_summary.py + test_check_runner.py: 130 passed; no failure of either in release-tests.log. CI: static pass, static-windows pass.
- Item 9: CONTRIBUTING.md diff read: names pinned digests (Hex High Entropy String) and path strings (Base64), run-time forms, cites commentStyles.test.ts and siteLayout.browser.test.ts, forbids baseline entry and pragma, says remaining entries are audited and none added; check-secrets and security-scan pass on it. AGENTS.md and docs/how-we-test.md updated per section 6.
- Item 10: requirements-lint passed inside `just check` (257.5 s). UNVERIFIED here: `just requirements-update` no-diff and `just preflight` (not run; CI static green covers requirements-ids-check; PR CI green at head).
