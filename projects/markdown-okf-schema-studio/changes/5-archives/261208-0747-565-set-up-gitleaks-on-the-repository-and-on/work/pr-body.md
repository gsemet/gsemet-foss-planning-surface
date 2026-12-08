## Summary

A past release was refused by the Open VSX registry for a key that the bundler had copied from a dependency into a built file. The security scan could not see it: it read only the committed files. The scan now runs gitleaks on the committed files and on the files of the packaged extension (VSIX), so such a finding makes the `security` CI job red, and a release is not tagged.

**Rule change that needs the maintainer's approval.** Project dependencies must come from PyPI or npm and be pinned by the lock files. gitleaks publishes no build there, so this pull request adds one named exception to the constitution and to rule 4 of the CI guidelines:

> One named exception: the gitleaks binary of the security scan comes from its official GitHub release, its version, size and sha256 pinned in `vendor/gitleaks/SOURCE.json`; a download that differs is refused.

The release's checksums file is not signed: the trust is in the values committed here. A local `git diff` shows `vendor/gitleaks/SOURCE.json` as a binary file (files under `vendor/` are marked so): run `git diff --text` there to review the pinned values.

## Deliverables

```mermaid
flowchart LR
  pin["vendor/gitleaks/SOURCE.json"] --> install["install_gitleaks.py"]
  install --> bin[".venv/gitleaks/bin/"]
  head["committed files of HEAD"] --> scan["gitleaks_scan.py"]
  vsix["packaged VSIX, unpacked"] --> scan
  bin --> scan
  scan --> summary["security_scan_summary.py"]
  allow[".gitleaks.toml allowances"] --> summary
```

`just security-scan` judges both scans. An allowance names a file, a rule and a reason; one that no finding uses fails the scan:

```toml
[[allowlists]]
description = "An obfuscated string of the PlantUML engine bundled from node_modules, not a secret."
targetRules = ["generic-api-key"]
paths = ['''^out/bundle/plantumlPreview\.js$''']
```

## Changes

- `scripts/install_gitleaks.py` downloads the pinned release archive (Windows x64, Linux x64 and arm64, macOS x64 and arm64), checks its size and sha256 and writes only the binary into `.venv/gitleaks/bin/`. `just dev`, `just update` and `just dev-ci security` call it.
- `scripts/gitleaks_scan.py` scans one scope with redacted reports. The VSIX is unpacked first: gitleaks reads no byte of a `.vsix` file itself.
- gitleaks runs with the rules only, so its report keeps the allowed findings; `scripts/security_scan_summary.py` applies the allowances and finds the stale ones. Suppression comments (`gitleaks:allow`) are ignored.
- `just release-check` also runs gitleaks on the VSIX it packages.
- The `security` CI job now fetches the Git LFS objects, sets up Node.js and packages the VSIX.
- The existing secret scan of the package step stays unchanged: it runs where the publish credentials are, with no download, and reads every entry of the VSIX.

## Impacts

No visual change: build and CI only.

- Contributors run `just dev` once to get the binary (about 8 MB). `just security-scan`, and so `just preflight`, now also packages the VSIX, from the working tree.
- The `security` CI job took 3 min 31 s and 2 min 7 s in two runs with this change, against 69 s on the main branch before it. Its 15 minute limit is unchanged: it is the value the CI guidelines give this job.

## Blast radius

- **3**: wide impact on CI and the release gate. A new gitleaks finding stops a release until it is fixed or allowed. A plain revert restores the previous scan and rules.

Grade: 3

## Autonomous decisions

Taken without the maintainer, who approved the use of the official binary:

- The package step's secret scan stays beside gitleaks.
- The VSIX is scanned in the `security` job.
- The allowances live in `.gitleaks.toml`.
- gitleaks keeps its `generic-api-key` rule, with two allowances.
- Archives are pinned for five systems.
- The `security` job keeps the 15 minute limit of the CI guidelines, rather than twice its measured duration.

## Known gaps

- Linux x64 ran in CI only; the macOS and arm64 archives are pinned but were never run.
- gitleaks' default configuration reads no font, image, npm lock file or `node_modules` content.

## Test plan

- [x] New or changed tests: installer refusals, allowances and stale allowances, and a key built at run time in a bundle of a VSIX, run on the installed binary; they cover scripts and a scan the previous code did not have
- [x] Requirements: SwRS added, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates: `just preflight` (static and security stages, on Windows, `just security-scan` included) and `just requirements-ids-check` pass at 778451c7
- [x] Review: approved and verified at 778451c7 (carried from c8524cb7)
- [x] CI green at 778451c7: static, static-windows, security, viewer-graph, the four visual jobs, report and checks pass; the real VS Code jobs do not run on a pull request

🤖 Generated with [Claude Code](https://claude.com/claude-code)
