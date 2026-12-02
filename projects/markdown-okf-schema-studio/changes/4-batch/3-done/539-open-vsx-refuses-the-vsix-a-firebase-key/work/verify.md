# Verification of CR-539 "Strip Excalidraw's Firebase key and scan the VSIX for secrets"

Head: bea28d0f3a14dd43962b840676a7904c4e26e0f1

Host: Windows 11 local, Node v24.22.2, Python 3.12.10 (uv). PR https://github.com/gsemet/markdown-okf-schema-studio/pull/596 (draft, base main).
Evidence folder (every command output below is saved there, key written `AIza<REDACTED>`, no home path):
`work/verifier/evidence/` (abbreviated `ev/` below). `git status --short` was empty after every temporary edit
(each temporary edit was a file restored with `git checkout -- <file>`; nothing committed, pushed or stashed).
`git diff cebe7612 bea28d0 --stat` is `CHANGELOG.md | 2 +-`: the head differs from the CI-tested cebe761 by one CHANGELOG line.

## Spec section 1 (Goal) and section 8 (Proof)

### Goal 1: the drawer holds no Firebase configuration, figures draw as before (judged at bea28d0)
- `unzip`/zipfile read of the VSIX built at the head (`ev/p2-vsix-drawer.log`): drawer 1652807 bytes,
  `VITE_APP_FIREBASE_CONFIG occurrences: 0`, `firebase (any case) occurrences: 0`, `AIza+35 matches: 0`, `AIza occurrences: 0`;
  `unzip -p ... | grep -c -E "VITE_APP_FIREBASE_CONFIG|AIza[A-Za-z0-9_-]{35}"` printed `0`.
- Figures: see proof 5.

### Goal 2: the package step scans every VSIX file and fails on a finding (bea28d0)
- Passing: proof 2. Failing: proof 3 (the real flow `just package`, exit 1). `scripts/package-extension.mjs` runs the
  scan after `vsce` exits 0 and the process exit code is the scan's (diff read; `test/build/marketplaceReadme.test.ts`
  checks the scan gets `--vsix out/reports/package/markdown-okf-schema-studio.vsix`, is not run when vsce fails, and
  exit 1 fails the step; it passed in the `unit` step of proof 4).

### Goal 3: `just check` runs the same scan on the shipped files built at the head (bea28d0)
- Proof 4: `test/security/builtPackage.test.ts` builds the bundles, lists the shipped files, runs
  `uv run --no-sync python scripts/package_secret_scan.py --files <list>` and asserts exit 0 and
  `^package secret scan: no finding in \d+ files \(\d+ rules\)$`; it passes in the `security` step of `just check`.

### Goal 4: the scan finds nothing in the shipped files of the head (bea28d0)
- `ev/p2-just-package.log` last line and `ev/p2b-just-package-rerun.log` (second run): `package secret scan: no finding in 260 files (223 rules)`.

### Proof 1: the new assertions fail on afe15734 and pass at the head (bea28d0)
Method: in the head worktree, `scripts/excalidraw-bundle.mjs` replaced by `git show afe15734:scripts/excalidraw-bundle.mjs`
(the base's only changed source of the drawer), the new test files kept; then `git checkout -- scripts/excalidraw-bundle.mjs`
(`git status --short` empty).
- `node scripts/node-test.mjs build out/test/build/bundleSplit.test.js`
  - base file: `ev/p1-bundleSplit-base.log`: `pass 4, fail 1`; failing test "the Excalidraw drawer is one classic script within its size budget ..."
    with `AssertionError: the drawer holds no Firebase web configuration of excalidraw.com` (operator `doesNotMatch`, expected `/VITE_APP_FIREBASE_CONFIG/u`).
  - head: `ev/p1-bundleSplit-head.log`: `pass 5, fail 0`, `exit=0`.
- `node scripts/node-test.mjs security out/test/security/builtPackage.test.js`
  - base file: `ev/p1-builtPackage-base.log`: `pass 0, fail 1`, `AssertionError: the drawer holds no Firebase web configuration of excalidraw.com`.
  - head: `ev/p1-builtPackage-head.log`: `pass 1, fail 0`, `exit=0` (includes the scan of the shipped files).

### Proof 2: `just package` at the head (bea28d0)
Command: `just package` (`ev/p2-just-package.log`), exit 0:
```
 DONE  Packaged: out/reports/package/markdown-okf-schema-studio.vsix (260 files, 13.72 MB)
package secret scan: no finding in 260 files (223 rules)
exit=0
```
m = 260 = the zip's entry count: Python zipfile `zip file entries: 260 all entries: 260` (`ev/p2-vsix-drawer.log`). k = 223 = 221 + 1 - 1 + 2.
Drawer read: see Goal 1 (0 and 0). Re-run later in the session: same last line (`ev/p2b-just-package-rerun.log`).

### Proof 3: the same step with the strip disabled fails (bea28d0, local temporary edit)
Temporary edit: one line `return undefined; // VERIFIER TEMP: strip disabled` inserted at the top of the `onLoad` of
`scripts/excalidraw-bundle.mjs`; `just package`; then `git checkout -- scripts/excalidraw-bundle.mjs`; `git status --short` and `git diff --stat` empty.
`ev/p3-just-package-strip-disabled.log`:
```
 DONE  Packaged: out/reports/package/markdown-okf-schema-studio.vsix (260 files, 13.72 MB)
package secret scan: gcp-api-key in extension/out/bundle/excalidrawPreview.js:1 (entropy 4.6800): AIz***0RU
package secret scan: 1 finding(s) in 260 files
error: recipe `package` failed on line 735 with exit code 1
exit=1
```
One finding, the rule, the file and the masked key (`AIz***0RU`) are those of the Open VSX refusal quoted in the spec.

### Proof 4: `just check` and the pytest cases (bea28d0)
- `just check` (`ev/p4-just-check.log`): all 15 steps `passed`, `check: total wall time 167.4 s`, `check: passed`, `exit=0`; includes
  `requirements-lint passed`, `check-markers passed`, `release-tests passed`, `security passed (75.2 s)`, `unit passed`, `format passed`.
  `git status --short` empty afterwards.
- `security` step (`ev/p4-security.log`): `✔ the bundle step writes the files the preview loads and the package keeps them`, `pass 116 / fail 0`.
  That test is the one that runs the scan of the shipped files (section 4.5); its `no finding` line is asserted, not printed in the log, so the
  scan itself is shown by the direct run `ev/p1-builtPackage-head.log` (pass at the head) and by its failing twin on the base file (proof 1).
- `release-tests` (`ev/p4-release-tests.log`): `515 passed in 64.17s`; the justfile diff adds `test/build/test_package_secret_scan.py` to its list.
- Direct run `uv run --no-sync --group docs --group release --group requirements pytest -v test/build/test_package_secret_scan.py`
  (`ev/p4-pytest-package-secret-scan.log`): `11 passed in 3.34s`, covering planted key (entry, line, masked), clean VSIX,
  font entry and 20000-character line, suppression marker, `generic-api-key` shape not found, each project rule, one-byte-changed rules file exit 2,
  221+1-1+2 rules and all regexes compile, `--files` equals `--vsix`, unreadable inputs exit 2.
- `just requirements-update` (`ev/p-requirements-update.log`): `0 indexes updated`, `0 requirement OKF projections updated`, `git status --short` empty (no drift).
- Markers: `scripts/package_secret_scan.py:478` and `scripts/package-extension.mjs:21` carry `@implements_req SwRS-MDOKFSTUDIO-TRUST-093`;
  `scripts/excalidraw-bundle.mjs:83` carries `@implements_req SwRS-MDOKFSTUDIO-DIAG-131`; `test/security/builtPackage.test.ts:199` and the pytest file carry `@tests_req SwRS-MDOKFSTUDIO-TRUST-093#S1..S4`.
  `check-markers: 13 companion file(s), 478 in-force SwRS marked, 12 files on the marker baseline` and `use case diagrams: 97 StRS checked, all parse` (`ev/p4-check-markers.log`, `ev/p4-requirements-lint.log`).
- SwRS-MDOKFSTUDIO-TRUST-093: `req_lifecycle: proposed`, `derives_from: StRS-MDOKFSTUDIO-TRUST-014`, scenarios S1 to S4 as the spec; the StRS-014 diff is only the generated `derived_by` and link line.
  SwRS-MDOKFSTUDIO-DIAG-131 S3 THEN line equals the spec's text; `scripts/excalidraw-bundle.mjs` added to its `implemented_in_files`. Dated entry in `requirements/tiers/log.md` (2026-12-02).

### Proof 5: the preview is unchanged (bea28d0 for tests; CI evidence at cebe761)
- `git diff origin/main --stat -- test/page/excalidrawExport.test.ts test/page/excalidrawPage.test.ts test/page/excalidrawCsp.test.ts` is empty (unchanged);
  images in the diff: `0` (`ev/p5-excalidraw-tests.log`).
- `node scripts/node-test.mjs page out/test/page/excalidrawExport.test.js out/test/page/excalidrawPage.test.js out/test/page/excalidrawCsp.test.js`:
  `tests 12, pass 12, fail 0`, with Chromium drawing the figures ("the bundled fonts apply inside the data: SVG image", light and dark HTML export, theme follow, error figures).
  The whole `unit` step also passed in `just check`: `tests 5885, pass 5877, fail 0` (the 8 others are skipped, not failed).
- CI at cebe761 (`gh run view`): run 46930316978 `completed success` with `visual: success`, `visual-2: success`, `static`, `static-windows`, `security`, `viewer-graph`, `checks`: success;
  heavy run 46929643092 `completed success` (integration 1+2, acceptance trust-security, stress 1+2, visual, visual-2). At bea28d0 `gh pr checks 596` reports
  "no checks reported" (the run has not started); the difference to cebe761 is the one CHANGELOG line, so this is judged on cebe761's runs.
  carried from cebe761: visual and visual-2 green, no new reference image (the diff has no image).

### Proof 6: `just security-scan` at the head (bea28d0)
`ev/p6-just-security-scan.log`, `exit=0`:
```
detect-secrets 1.5.0: 11 high (new 0, allowed 11, stale allowances 0)
semgrep 1.187.0: 0 ERROR, 14 WARNING, 0 INFO; 1454 files scanned, scan warnings: 2
plugin-scanner 3.61.0: 0 critical, 5 high, 0 medium, 0 low, 0 info (new 0, allowed 5, stale allowances 0)
plugin manifest check: passed
security-scan: passed for commit bea28d0f3a14dd43962b840676a7904c4e26e0f1 (blocking findings 0, failures 0)
```

### Proof 6a: the scanner on the published v1.14.0 VSIX (bea28d0)
`gh release download v1.14.0 -p "*.vsix"` into a new empty folder outside the repository (14,389,306 bytes, sha256 `12598c9f...81590`);
`uv run --no-sync python scripts/package_secret_scan.py --vsix <that file>` (`ev/p6a-published-v1.14.0.log`):
```
package secret scan: gcp-api-key in extension/out/bundle/excalidrawPreview.js:1 (entropy 4.6800): AIz***0RU
package secret scan: 1 finding(s) in 261 files
exit=1
```
Exactly one finding, the rule and file and line the spec names.

### Proof 6b: not applicable (unedited upstream file held); its preconditions checked (bea28d0)
`ev/p6b-source-sha.log`: `vendor/gitleaks/SOURCE.json` records `gitleaks.toml` bytes 97731 sha256
`e163e53b9e7e8a8511e77271e2b323ed057759542a6d988258afe3a1fa329caf`; `sha256sum vendor/gitleaks/gitleaks.toml` prints the same value;
the upstream file at tag v8.30.1 (`gh api` raw) hashes to the same value; `git diff origin/main --stat -- vendor` is 3 files added (no edit).
A copy of the vendor folder outside the repository with byte 100 changed, given with `--vendor-dir`: `exit=2`, stdout empty, stderr
`package secret scan: <scratch>\vendor-copy\gitleaks.toml: sha256 07776db4...9b34 differs from e163e53b...9caf recorded in <scratch>\vendor-copy\SOURCE.json`.

### Diff checks: no literal key or token (bea28d0)
`ev/p-nokey.log`: added lines of `git diff origin/main` outside `vendor/gitleaks/gitleaks.toml` hold `0` matches of `AIza[A-Za-z0-9_-]{35}`
(the 4 `AIza` lines are the regexes `AIza[\w-]{35}` of the strip and the tests) and `0` matches of an Open VSX / GitHub / AWS token shape; the real Excalidraw key
(read from `node_modules`, not printed) is in `0` tracked files of HEAD. `vendor/gitleaks/gitleaks.toml` holds the 16 documentation sample keys of the upstream
file (none ends in the Excalidraw key's tail); the push of this unedited file was accepted. No evidence file of this verification holds a real key (`AIza<REDACTED>`).

### Proof 7 and the host matrix
- `just preflight`: not asked; not run.
- CI green on the pull request at bea28d0: not available yet (no run started); green at cebe761 as above.
- Windows local: proofs 2 to 4 above. Linux `static` and Windows `static-windows` jobs of cebe761 are green (run 46930316978); the Linux `release.yml` package job is proved by the v1.14.1 release run only (spec).

## The pull request body (`gh pr view 596 --json title,body`) against the diff and `.agents/guidelines/pull-request.guidelines.md`
Read at head bea28d0 (pull request `headRefOid` equals it; draft, base main). Conforming: title is a Conventional Commit subject without internal ids;
body follows the template sections (Summary, Deliverables with a Mermaid flowchart and a before/after table whose names match the code, Changes, Impacts,
Blast radius with a grade, Test plan, plus Known gaps, Autonomous decisions, and a last "Internal references" section with the only CR mention);
Impacts holds "No visual change" with its reason; the Open VSX refusal is quoted with the key already masked; v1.14.0 not republished and v1.14.1 separate are stated;
the CHANGELOG line names `(CR-539 ovsx-secret, PR #596)` and the guideline's order. Its gate claims hold: `just check` 15 steps (counted in `ev/p4-just-check.log`),
`just security-scan` passes at the head (proof 6), `just package` `no finding in 260 files` and the strip-disabled failure (proofs 2, 3), one finding on v1.14.0 (6a).
Non-blocking defects, fixable by `gh pr edit` with no new head:
1. Test plan: the `Changelog` and `Local gates` items are glued on one line (`... in \`CHANGELOG.md\`- [x] Local gates: ...`), so "Local gates" does not render as its own checkbox.
2. Impacts: "The VSIX is about 400 bytes smaller in its drawer": measured at the head, the drawer is 1652807 bytes against 1653346 in the published v1.14.0 (539 bytes smaller; `ev/p-drawer-size.log`; the two were built on different hosts).
3. Impacts: "the visual jobs of CI are expected to pass" is now a fact at cebe761 (success), and the `CI green` box stays unchecked until bea28d0's run completes: right as written.

## Verdict
Every claim of sections 1 and 8 that can be proved on this host is proved at bea28d0 with the commands above; the only open items (CI at bea28d0, the release.yml package job)
are CI's and the release's by the spec's own matrix. The body defects above are cosmetic and do not touch the head.

VERIFIED
