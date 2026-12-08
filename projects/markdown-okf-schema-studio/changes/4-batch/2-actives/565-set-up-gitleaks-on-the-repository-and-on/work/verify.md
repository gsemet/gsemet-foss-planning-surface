# CR-565 verification

Head: 778451c77e302e346f5e3b9270a87892beb2d144

Second pass: the description of PR 643 only, as posted. Base origin/main afff5767. Worktree clean
before and after. No preflight or test suite re-run. Claims 1 to 6 are the first pass at c8524cb7,
carried: `git range-diff 0577cefc..c8524cb7 origin/main..HEAD` gives `1:  c8524cb7 = 1:  778451c7`.
The base changed `ci.yml`, `justfile` and the CI guidelines, so the release dependency and rule 11
were read again at the head (claim 8f). Windows 11.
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

## 7. The posted description: two statements are false (778451c7): FAILS

### 7a. "The forge shows `vendor/gitleaks/SOURCE.json` as a binary file": false

Commands and outputs: description-pass.log, A.
`gh api .../pulls/643/files` gives the file `additions 27, deletions 0, has_patch true`; the
`.diff` media type gives a text hunk; the web "Files changed" fragment shows `27 additions & 0
deletions` with the archive names and sha256 values in clear. Only a local `git diff` shows
`Bin 478 -> 1441 bytes` (`git check-attr diff`: `unset`). This sentence sits in the part that asks
the maintainer to approve a rule change and tells them how to review the pinned values.
The first pass's note on this was about the local diff and did not read the forge.
To fix: say that the binary view is that of a local `git diff` (use `git diff --text`), and that the
pull request's file view shows the values; or drop the sentence.

### 7b. "gitleaks' default configuration reads no ... lock file": false for `uv.lock`

Command and output: description-pass.log, B. `gitleaks dir uv.lock`: `scanned ~530108 bytes`;
`gitleaks dir package-lock.json`: `scanned ~0 bytes`. The vendored `[allowlist] paths` names
package-lock, pnpm, yarn, deno, shrinkwrap, Pipfile, poetry, gradle and go files, not `uv.lock`,
one of this project's two lock files. The first pass's claim 7 accepted "lock files" without
running it.
To fix: "no npm lock file (`package-lock.json`)" in place of "lock file".

## 8. The other statements of the description (778451c7): hold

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
- 8d. Local gates at 778451c7: `work/preflight-rebased.log` (first line `rm -rf out .artifacts`, no
  SHA there) line 8 `check-requirement-ids: passed (1 ids added, 14 refs compared)`, `check: passed`,
  `ci-static: passed`, line 319 `security-scan: passed for commit 778451c77e302e346f5e3b9270a87892beb2d144`,
  `ci-security: passed`, then the Windows skip notice. `handoff CR-565`: `at 778451c: just preflight:
  pass; just requirements-ids-check: pass`. No long gate is declared in chantier.yaml.
- 8e. CI at 778451c7: `gh pr checks 643`: static, static-windows, security, viewer-graph, visual,
  visual-2, visual-3, visual-4, visual-scope, report, checks `pass`; integration, acceptance, perf,
  stress, toc-loop, gallery, pages, release, release-check, tag-release `skipping`.
- 8f. "a release is not tagged" (read, no tag attempted): `grep` of `ci.yml` at 778451c7: `checks`
  needs `security`; `tag-release` needs `checks`.
- 8g. Review box: `log CR-565`: `r1 approved at 0577cefc..., committed as c8524cb7...`, then
  `carry head=778451c7... verdict_from=c8524cb7...`; range-diff `=`.
- 8h. Rendering and form: `body_html` of the PR gives the headings, the quote, a mermaid block, the
  TOML block, six ticked boxes; no image, no fold in the project's template. Title equals the commit
  subject. No internal id and no role name; no `STALE` or `UNVERIFIED` mark.
- 8i. Known gaps, first bullet: claims 1 and 4 (Linux x64 in CI only; macOS and arm64 never run).

## Notes, not failures

- The Test plan's tests and Requirements boxes name no SHA. `just requirements-update` is recorded
  only in `work/coder/r1.md` (before the commit); I did not run it (it writes files). The preflight
  log shows requirements-lint passed at 778451c7.
- The Review box says `carried from c8524cb7` without the reason (a clean rebase).
- The default allowlist also skips more than the kinds the body names (for example `jquery*.js`,
  `bootstrap*.js`, `.pdf`). The package guard still reads every entry.
- No background task of mine was started. The web pages read for 7a are in
  `work/scratch/description-pass/`, not published.

NOT VERIFIED
