# CR-565 verification

Head: 778451c77e302e346f5e3b9270a87892beb2d144

Third pass: the description of PR 643 only, as reposted at 06:28:44Z. Base origin/main afff5767.
Worktree clean. No preflight or test suite re-run. Claims 1 to 6 are the first pass at c8524cb7,
carried: `git range-diff 0577cefc..c8524cb7 origin/main..HEAD` gives `1:  c8524cb7 = 1:  778451c7`.
Claim 7 (the two sentences that failed in the second pass) is judged again here.
Evidence: `verifier/evidence/security-scan.log`, `verifier/evidence/probes.log`,
`verifier/evidence/description-pass.log`; probe script `verifier/probe.py`.

## 1. Install and security scan on Windows (c8524cb7): holds

carried from c8524cb: patch unchanged by the rebase.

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

carried from c8524cb: patch unchanged by the rebase.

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

carried from c8524cb: patch unchanged by the rebase.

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

## 4. CI at c8524cb7 (c8524cb7): holds

carried from c8524cb: patch unchanged; CI at the new head is claim 8e.

`gh run view 47972910780`: workflow_dispatch, headSha c8524cb7..., success. Job `security`
02:41:54 to 02:45:25 = 3m31s. Its log (`scratch/artifacts-47972910780/security.log`):
`git lfs fsck` OK; `gitleaks 8.30.1 installed in /home/runner/... from gitleaks_8.30.1_linux_x64.tar.gz`;
`Packaged: out/reports/package/markdown-okf-schema-studio.vsix (260 files, 13.75 MB)`;
`11 findings in committed files, 11 allowed`; `1 findings in unpacked VSIX, 1 allowed`; tests 5 passed;
`security-scan: passed for commit c8524cb7...`.
Before: run 47771371770 (main 0577cefc) `security` 07:23:19 to 07:24:28 = 69s.

## 5. Rules, changelog, scope (c8524cb7): holds

carried from c8524cb: patch unchanged by the rebase.

- `git diff origin/main...HEAD -- .agents`: only the one exception, in constitution section 5 (three
  added lines) and CI rule 4 (a parenthesis naming the same binary). It matches the owner's answer
  (02-answers.md).
- `git diff --name-only origin/main...HEAD -- src .github/workflows/release.yml
  scripts/package-extension.mjs test/security CHANGELOG.md | wc -l` = 0: no CHANGELOG line.

## 6. Tests and requirements (c8524cb7): holds

carried from c8524cb: patch unchanged by the rebase; the local gates at the new head are claim 8d.

- `pytest test_gitleaks_pin.py test_gitleaks_binary.py test_security_scan_summary.py
  test_workflows.py test_package_secret_scan.py` (test/build): 263 passed.
- `just requirements-lint`: exit 0. `just requirements-ids-check`: passed (1 ids added).

## 7. The two rewritten sentences (778451c7): hold

Only these two lines changed since the body judged in the second pass: GraphQL
`pullRequest(number:643){userContentEdits}`, a unified diff of the edits of 06:25:04Z and 06:28:44Z,
gives two one-line hunks, lines 9 and 69 (`scratch/description-pass/edits.json`).

### 7a. "A local `git diff` shows `vendor/gitleaks/SOURCE.json` as a binary file (files under `vendor/` are marked so): run `git diff --text` there to review the pinned values": holds

- `git diff origin/main...HEAD -- vendor/gitleaks/SOURCE.json`:
  `Binary files a/vendor/gitleaks/SOURCE.json and b/vendor/gitleaks/SOURCE.json differ`.
- `git diff --text ...` on the same path: hunk `@@ -13,5 +13,32 @@` with the five archive names, sizes
  and sha256 values.
- `git show HEAD:.gitattributes`: `vendor/** -text -diff linguist-vendored`;
  `git check-attr diff -- vendor/gitleaks/SOURCE.json`: `diff: unset`.
- The sentence no longer says anything about the forge's view.

### 7b. "gitleaks' default configuration reads no font, image, npm lock file or `node_modules` content": holds

- `gitleaks dir <file> --config out/security/gitleaks-rules.toml` (the scan's own config), one 29-byte
  text file per name: `scanned ~0 bytes` for a.png, a.gif, a.jpg, a.svg, a.woff, a.woff2, a.ttf,
  a.otf, a.eot, package-lock.json, node_modules/p/x.js; `scanned ~29 bytes` for control.js and
  uv.lock (probe files in `scratch/description-pass/skip/`).
- The image and font kinds of the committed files (`.png`, `.gif`, `.svg`) and of the unpacked VSIX
  (`.png`, `.svg`, `.ttf`, `.woff`, `.woff2`) are all among the skipped ones.

## 8. The other statements of the description (778451c7): hold

8a, 8b, 8c, 8f, 8i were judged at 778451c7 in the second pass; carried from 778451c: same head, and
those lines of the body are unchanged (claim 7).

- 8a. Rule quote and Changes against the diff: `git diff origin/main...HEAD -- .agents` gives the
  quoted constitution sentence word for word and the CI rule 4 parenthesis; `.gitleaks.toml` holds
  the quoted `[[allowlists]]` table and two tables in all; `justfile` shows `_gitleaks` called by
  `dev`, `update`, `dev-ci security`, and `_gitleaks-vsix` in `release-check`; `ci.yml` adds LFS
  fetch and `setup-node` to `security`; `gitleaks_scan.py` passes `--redact` and
  `--ignore-gitleaks-allow`; `package_secret_scan.py` changes a comment only. The diagram's names
  are files of the diff.
- 8b. "gitleaks publishes no build" on PyPI or npm: `curl` on `pypi.org/pypi/gitleaks/json` and
  `gitleaks-bin`: 404; npm `gitleaks` is `ycjcl868/gitleaks`, another project. "checksums file is not
  signed": `gh release view v8.30.1 --repo gitleaks/gitleaks --json assets` lists the archives and
  `gitleaks_8.30.1_checksums.txt`, no signature file.
- 8c. Durations: `gh run view 48000838046` job `security` 06:16:17 to 06:18:24 = 2m7s at 778451c7;
  3m31s at c8524cb7 and 69s on main (claim 4). `gh run list --branch <cr branch>`: those two runs only.
  Limit: `ci.yml` `security` `timeout-minutes: 15`; CI rule 11 at the head reads "15 for the others".
- 8d. Local gates at 778451c7 (read again in this pass): `work/preflight-rebased.log` (first line
  `rm -rf out .artifacts`, no SHA there) line 8 `check-requirement-ids: passed (1 ids added, 14 refs
  compared)`, line 41 `check: passed`, line 72 `ci-static: passed`, line 319 `security-scan: passed
  for commit 778451c77e302e346f5e3b9270a87892beb2d144`, line 320 `ci-security: passed`, line 321 the
  Windows skip notice. `handoff CR-565`: `at 778451c: just preflight: pass; just
  requirements-ids-check: pass`. No long gate is declared in chantier.yaml.
- 8e. CI at 778451c7 (run again in this pass): `gh pr checks 643`: static, static-windows, security
  (2m7s), viewer-graph, visual, visual-2, visual-3, visual-4, visual-scope, report, checks `pass`;
  integration, acceptance, perf, stress, toc-loop, gallery, pages, release, release-check,
  tag-release `skipping`. `gh run view 48000838046`: pull_request, headSha 778451c7..., success.
- 8f. "a release is not tagged" (read, no tag attempted): `grep` of `ci.yml` at 778451c7: `checks`
  needs `security`; `tag-release` needs `checks`.
- 8g. Review box: `log CR-565`: `r1 approved at 0577cefc..., committed as c8524cb7...`, then
  `carry head=778451c7... verdict_from=c8524cb7...`; range-diff `=`.
- 8h. Rendering and form (read again in this pass): `body_html` of the PR gives the headings, the
  quote, a mermaid block, the TOML block, six ticked boxes; no image, no fold in the project's
  template. Title equals the commit subject. No internal id and no role name; no `STALE` or
  `UNVERIFIED` mark.
- 8i. Known gaps, first bullet: claims 1 and 4 (Linux x64 in CI only; macOS and arm64 never run).

## Notes, not failures

- The Test plan's tests and Requirements boxes name no SHA. `just requirements-update` is recorded
  only in `work/coder/r1.md` (before the commit); I did not run it (it writes files). The preflight
  log shows requirements-lint passed at 778451c7.
- The Review box says `carried from c8524cb7` without the reason (a clean rebase).
- The default allowlist also skips more than the kinds the body names (for example `jquery*.js`,
  `bootstrap*.js`, `.pdf`). The package guard still reads every entry.
- No background task of mine was started.

VERIFIED
