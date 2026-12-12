Head: 79348385e81d5f5f2cdf6f6b37c591614c7c185e

All claims judged at 79348385 (worktree clean, `git status --short` empty after every probe; out/ rebuilt with `npx tsc -p .`).

## 1. Part A (PlantUML environment): VERIFIED
- `node scripts/node-test.mjs x out/test/core/render/plantUmlRenderer.test.js out/test/node-services/processRunner.test.js`: 38 tests, 35 pass, 0 fail, 3 skipped (POSIX only, not the new ones). Both new tests pass: "an inherited PLANTUML_ALLOWLIST_URL ... is not in what the renderer hands the runner" (JAR and `plantuml` paths, inheritEnvironment false, PROFILE=ALLOWLIST, no URL, JAR args exactly two -D) and "a real child started ... sees no inherited PLANTUML_ALLOWLIST_URL" (spawned env `{url:null, profile:"ALLOWLIST"}`).
- Revert 1 (throwaway copy of out/ in scratch, `options.inheritEnvironment === false` replaced by `false` in processRunner.js): runner test FAILS, actual `{ url: 'https://example.invalid', profile: 'ALLOWLIST' }` vs expected url null.
- Revert 2 (fresh copy, plantUmlEnvironment.js: PLANTUML_ refusal removed, PLANTUML_ prefix allowed): renderer test AND runner test FAIL (url 'https://example.invalid' leaks).
- No source change in this CR: `git diff base..HEAD -- src` is only `src/node-services/hostBundle.markers.ts` (marker companion).
- Copies deleted after the probes.

## 2. Part C (network scan): VERIFIED
- `node scripts/node-test.mjs x out/test/security/networkScan.test.js out/test/security/builtPackage.test.js`: 5/5 pass, including "the host bundles and the shipped Python files load no network module and call no network API" (rebuilds the head, reads extension.js, renderWorker.js, lazy/highlight.js, lazy/katex.js and every listFiles `.py`).
- Counter-cases, run by hand with `networkFindings` from out/: `out/bundle/extension.js requires the module node:https, which is not on the allowlist`; `out/bundle/renderWorker.js calls the network API fetch`; `skills/review/scripts/watch.py imports the network module urllib.request`. Unit counter-cases also pass.

## 3. Part D (three files): VERIFIED, one weak probe
- A `release-notes.md` created at the checkout root, then `just package`: "Packaged ... (261 files)", "package content check: 261 entries checked, all on the allowlist". Entry list saved in work/verifier/evidence/vsix-entries.txt (266 lines); `grep release-notes|python-version|tsconfig.vscode-min` finds nothing (exit 1). release-notes.md removed afterwards.
- `out/test/security/package-contract.test.js`: 18 pass, 0 fail; includes the new per-file rows of the counter-case test (each of the three lines filtered out makes assertIgnoreContract throw `must exclude <file>`). `test/build/test_package_content_check.py`: 4 passed.
- A direct removal in a copy was noisy (the copy lacks repository files, many unrelated tests failed there); the "CR 135 ... development files" test did fail with `.python-version` removed, but the clean proof is the counter-case rows above.

## 4. SECURITY.md and docs/security-evidence.md against the code: VERIFIED
- Profile sentence says environment for JAR and `plantuml` alike, Java properties named for what they are (allowlist path, size limit); matches renderer lines 479-485 (env built from plantUmlProcessEnvironment plus PROFILE, LIMIT_SIZE, ALLOWLIST_PATH) and processRunner `{ ...options.env }` when inheritEnvironment is false. Each Privacy claim maps to a named SwRS/test in security-evidence.md (DIAG-084, DIAG-145, TRUST-092, TRUST-103).

## 5. Re-read report for the five gaps: NOT VERIFIED
- The PR description has no per-gap "closed here by / already closed by #NNN, checked by <test>" report (spec Evidence 1). Part A is stated as already closed by the existing filter, with no PR number.

## 6. Requirements: VERIFIED
- `just requirements-lint` exit 0; `just requirements-ids-check`: "passed (5 ids added, 58 refs compared)". Markers: @tests_req DIAG-145#S5 on both A tests, TRUST-103#S1/S2 on C tests, @implements_req TRUST-103 in src/node-services/hostBundle.markers.ts. StRS TRUST-015 approved_at 2026-12-11T00:00:00+01:00 (time of day a stated gap).

## CI / gates
- `gh pr checks 702` at 79348385: static, static-windows, security, visual x4, embed, viewer-graph, report all pass; heavy jobs skipping by design. Driver note: before first push at 84436779: just check: pass. No long gate configured.

## 7. PR description as posted: NOT VERIFIED
- "Known gaps": "The `CHANGELOG.md` line carries `PR #NNN` until the pull request number exists." is false at the head: CHANGELOG.md says `CR-609, PR #702`. A stated fact differs from the diff.
- Evidence and verified/review/CI boxes carry `<sha7>` placeholders (before/after pair not captured; no `UNVERIFIED:` mention).

Wording: Known gaps: "The `CHANGELOG.md` line carries `PR #NNN` until the pull request number exists." -> (remove)
Wording: Details/Test plan: "Evidence: before at `<sha7>`, after at `<sha7>`" -> "Evidence: before at 4a? (base), after at 7934838" (SHAs from the record)
Wording: Test plan: "Verified at `<sha7>`", "CI green at `<sha7>`" -> "7934838" once checked
Wording: Internal references/Summary: "CR-609" in the CHANGELOG line shipped to users is an internal reference -> "(PR #702)"

NOT VERIFIED
