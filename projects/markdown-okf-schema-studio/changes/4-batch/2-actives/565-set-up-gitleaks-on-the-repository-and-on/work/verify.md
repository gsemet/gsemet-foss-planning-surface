# CR-565 verification

Head: c8524cb7bd42544aa1ce609f70cb955b58744478

Base origin/main 0577cefc. Worktree clean before and after; `git ls-remote` gives the same SHA for the
CR branch. Windows 11. No pull request: judged the head, `work/pr-body.md` and CI run 47972910780.
Evidence: `verifier/evidence/security-scan.log`, `verifier/evidence/probes.log`; probe script
`verifier/probe.py` (keys built at run time, none stored). Every claim below is judged at c8524cb7.

## 1. Install and security scan on Windows (c8524cb7): holds

- `rm -rf .venv/gitleaks && just dev`: exit 0, `.venv/gitleaks/bin/gitleaks.exe` (22575104 bytes) back.
- Second run with the network cut:
  `HTTPS_PROXY=http://127.0.0.1:9 uv run --no-sync python -I scripts/install_gitleaks.py` gives
  `gitleaks 8.30.1 already installed in .../.venv/gitleaks/bin`, exit 0; file time and size unchanged.
- `just security-scan`: exit 0, `gitleaks: 11 findings in committed files, 11 allowed`,
  `gitleaks: 1 findings in unpacked VSIX, 1 allowed`, `gitleaks binary check: passed`,
  `security-scan: passed for commit c8524cb7... (blocking findings 0, failures 0)`.
- All five pins: each release archive downloaded (probes.log, `linux_pins`): size True, sha256 True,
  equal to the release's checksums file True.

## 2. A key in a bundle of the VSIX fails the scan (c8524cb7): holds

probe.py `planted`: a copy of the VSIX just packaged, plus `extension/out/bundle/x.js` holding a
run-time Google key with a `// gitleaks:allow` comment.

- `python scripts/gitleaks_scan.py --vsix <vsix>`: exit 3; report `gcp-api-key`, `out/bundle/x.js`,
  `REDACTED`; key in report False, in output False.
- Summary on the real reports: exit 1,
  `BLOCKING gitleaks (unpacked VSIX): out/bundle/x.js:1: gcp-api-key, secret redacted`,
  `security-scan: FAILED`; key in summary False.
- `just _gitleaks-vsix` (the step `release-check` runs): exit 1, same line. With the VSIX restored: exit 0.
- The previous scan could not see it: `git show origin/main:justfile` security-scan reads only
  `git archive $commit` and names no gitleaks; `git archive origin/main | tar -t | grep -c '^out/'` = 0,
  `git ls-files out | wc -l` = 0.
- `gitleaks dir <real .vsix> --max-archive-depth 2`: `scanned ~0 bytes`, so unpacking is needed.
- `unzip -l <vsix> | grep -ci gitleaks` = 0: `.gitleaks.toml` does not ship.

## 3. Refusals and stale allowances (c8524cb7): holds

Installer command line (`--source`, `--destination`), probes.log `refusals`:

- real archive, wrong size: exit 2, `8438883 bytes, 1 are pinned`; destination not created.
- real archive, wrong sha256: exit 2, `sha256 d29144... differs`; destination not created.
- crafted archive without the member: exit 2, `holds no file gitleaks.exe`; destination not created.
- crafted archive with `../evil.txt`: exit 2, `would leave the destination folder`; nothing written,
  no evil.txt.
- control, committed pin: real download, only `gitleaks.exe` written; second run `already installed`.

Summary on the real reports (`stale`), control exit 0:

- an added allowance no finding uses: exit 1,
  `FAILURE gitleaks: stale allowance: ^out/bundle/drawioPreview\.js$: generic-api-key`.
- gitleaks status 2: exit 1, `exited with status 2`. Missing VSIX report: exit 1, `cannot read ...`.

## 4. CI at the head (c8524cb7): holds

`gh run view 47972910780`: workflow_dispatch, headSha c8524cb7..., success. Job `security`
02:41:54 to 02:45:25 = 3m31s. Its log (`scratch/artifacts-47972910780/security.log`):
`git lfs fsck` OK; `gitleaks 8.30.1 installed in /home/runner/... from gitleaks_8.30.1_linux_x64.tar.gz`;
`Packaged: out/reports/package/markdown-okf-schema-studio.vsix (260 files, 13.75 MB)`;
`11 findings in committed files, 11 allowed`; `1 findings in unpacked VSIX, 1 allowed`; tests 5 passed;
`security-scan: passed for commit c8524cb7...`.
Before: run 47771371770 (main 0577cefc) `security` 07:23:19 to 07:24:28 = 69s.
Release stop: `ci.yml` `checks` needs `security`; `tag-release` needs `checks`. (Read, not run: no
tag was attempted.) CI rule 11 reads "15 for the others", so the unchanged timeout is the rule's value.

## 5. Rules, changelog, scope (c8524cb7): holds

- `git diff origin/main...HEAD -- .agents`: only the one exception, in constitution section 5 (three
  added lines) and CI rule 4 (a parenthesis naming the same binary). It matches the owner's answer
  (02-answers.md) and the quote in pr-body.md.
- `git diff --name-only origin/main...HEAD -- src .github/workflows/release.yml
  scripts/package-extension.mjs test/security CHANGELOG.md | wc -l` = 0: no CHANGELOG line.

## 6. Tests, requirements, gate (c8524cb7): holds

- `pytest test_gitleaks_pin.py test_gitleaks_binary.py test_security_scan_summary.py
  test_workflows.py test_package_secret_scan.py` (test/build): 263 passed.
- `just requirements-lint`: exit 0. `just requirements-ids-check`: passed (1 ids added).
- Long gate `just preflight`: not rerun by me; chantier.yaml names no gate. Driver's log
  `scratch/preflight-c8524cb7.log` (first line `rm -rf out .artifacts`, no SHA there; its
  security-scan line names c8524cb7, last line the Windows skip notice) and `handoff CR-565`:
  `before first push at c8524cb7: just preflight: pass`. CI at the head: `static`, `static-windows`,
  `security`, `checks` success.

## 7. pr-body.md as the description (c8524cb7): holds

Claims on the exception, the two scopes, redaction, ignored `gitleaks:allow`, 3m31s against 69s,
unchanged timeout, `release-check`, the five systems and the known gaps (the vendored
`[allowlist] paths` skips fonts, images, lock files, node_modules) agree with claims 1 to 5 and the
diff. "Linux x64 ran in CI only" agrees with claim 4. The unticked boxes ("tests fail on the previous
code", "CI green") claim nothing; the dispatched run is green, `report` and `checks` included.

## Notes, not failures

- `vendor/gitleaks/SOURCE.json` has `diff: unset` (`git check-attr`), so its diff shows as `Bin
  478 -> 1441 bytes`. The owner, told that the trust is in these committed values, cannot read them in
  a plain diff view; open the file, or `git diff --text`.
- Known gap wording: the default gitleaks allowlist also skips more than the four kinds named (for
  example `jquery*.js`, `bootstrap*.js`, `.pdf`). The package guard still reads every entry.
- Not shown: macOS and arm64 binaries run; Linux `just dev` (CI ran `just dev-ci security`).
- No background task of mine is left running (the one `just dev` run ended, exit 0).

VERIFIED
