## Summary

Open VSX refused to publish v1.14.0 of the extension:

> Extension publication blocked: Potential secret found in extension/out/bundle/excalidrawPreview.js:1
> (rule: gcp-api-key, entropy: 4.680027): AIz***0RU.

The "secret" is the public Firebase web configuration of excalidraw.com that the `@excalidraw/excalidraw`
package carries inside its build environment object. The Excalidraw drawer (`out/bundle/excalidrawPreview.js`)
never reads it, but the bundle shipped it, and registries that scan packages refuse it.

This change builds the drawer without that configuration, and adds a guard so the same kind of refusal is
found before a release is tagged instead of after it is published. v1.14.0 is not republished (its tag,
GitHub release and Marketplace version stay as published); the fix ships in v1.14.1, a separate release.

## Deliverables

The drawer bundle loses one property, and the package step gains a scan:

```mermaid
flowchart LR
  E["@excalidraw/excalidraw dist/prod chunk"] -->|"esbuild onLoad strips VITE_APP_FIREBASE_CONFIG"| B["out/bundle/excalidrawPreview.js"]
  B --> V["vsce package: the VSIX"]
  V -->|"package_secret_scan.py --vsix"| S{"secret rules"}
  S -->|"no finding"| P["vsce publish / ovsx publish"]
  S -->|"finding: exit 1"| X["package step fails"]
  R["vendor/gitleaks/gitleaks.toml (unedited) + scripts/package-secret-rules.toml"] --> S
```

| | Before | After |
| --- | --- | --- |
| Drawer holds `VITE_APP_FIREBASE_CONFIG` and an `AIza...` key | yes (line 1) | no |
| `npm run package` / `just package` scans the VSIX | no | yes, every entry, before anything is published |
| `just check` scans the files the package ships | no | yes, at the head under test |

## Changes

- `scripts/excalidraw-bundle.mjs`: an esbuild `onLoad` removes the `VITE_APP_FIREBASE_CONFIG` property by content
  (never by the hashed file name). The build fails, with no fallback, if the property is not exactly one quoted
  property, if a Google API key remains after the strip, or if no Excalidraw module defined it.
- `scripts/package_secret_scan.py` (standard library only): applies gitleaks' rules (the v8.30.1 file, vendored
  unedited under `vendor/gitleaks/`, checked by sha256) plus two project rules for the Open VSX and Azure DevOps
  token formats, to every line of every file of the VSIX. It is stricter than Open VSX on purpose: no line-length
  skip, no path or extension skip, no suppression marker. It skips `generic-api-key`, as Open VSX does. It prints
  a secret only as its first and last three characters.
- `scripts/package-extension.mjs`: runs the scan after `vsce package`; its exit code is the step's.
- `test/security/builtPackage.test.ts`: scans the shipped files built at the head under test, so `just check`
  (and the `static` CI jobs) find a finding before a tag; asserts the drawer holds no Firebase configuration.
- Tests: new assertions in `test/build/bundleSplit.test.ts` (they fail on the previous code), and
  `test/build/test_package_secret_scan.py` (keys are built at run time; no committed file holds a key).
- Requirements: new SwRS-MDOKFSTUDIO-TRUST-093 and the DIAG-131 scenario updated; exclusions for the vendored
  folder in `.secrets.baseline` and `.semgrepignore`; a paragraph in `CONTRIBUTING.md`.

## Impacts

No visual change: the Excalidraw drawer never read the removed configuration, and the Excalidraw tests pass
unchanged; the visual jobs of CI pass with no new reference image. The VSIX is about 540 bytes smaller in its drawer. Packaging takes
about 15 to 30 seconds longer because of the scan, and `just check` as well.

## Blast radius

Grade: 2

The bundle step and the package step change, and the release workflow's `npm run package` now calls
`uv run --no-sync python`. Reverting the pull request restores the previous behaviour. Whether the release
runner's `uv` fetches Python 3.12 for that call is only proved by the next release run.

## Test plan

- [x] New or changed tests (they fail on the previous code: the drawer assertions fail with the strip disabled)
- [x] Requirements: SwRS updated or added (new SwRS-MDOKFSTUDIO-TRUST-093, and the Excalidraw drawer bundle requirement SwRS-MDOKFSTUDIO-DIAG-131), markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` (15 steps), `just security-scan` and `just check-no-merge-commits` pass at the pushed head; `just package` passes with `no finding in 260 files`, and fails with one `gcp-api-key` finding when the strip is disabled locally; the scanner finds exactly one `gcp-api-key` in the published v1.14.0 VSIX
- [x] Review: approved at cebe761
- [x] CI green: the pull request's own CI run could not start for this head (GitHub webhooks were degraded), so the full CI workflow was dispatched by hand at this head (bea28d0) and is green; also green are the earlier heavy run (real VS Code integration, acceptance and stress jobs) and the pull request run of cebe761 are green; the head differs from cebe761 by one CHANGELOG line

## Known gaps

- The scan works line by line, as the specified behaviour says: a rule that spans several lines (a PEM private
  key block) is not matched across lines.
- The release workflow's package job is proved by its first run only (see Blast radius).

## Autonomous decisions

- The "no Excalidraw module defined the property" guard of the strip only applies when the build loaded at
  least one Excalidraw module: the visual-scope test bundles the drawer entry with its packages kept external, so
  it loads none.
- `test/build/marketplaceReadme.test.ts` runs the packaging script in a temporary folder with a fake `vsce`; it
  now also provides a fake scanner there and checks that the scan receives the VSIX path, is not run when
  `vsce` fails, and fails the step when it exits 1.
- A scan that cannot run (a missing file, a corrupt VSIX) ends with exit 2, like a changed rules file, so it is
  never read as a finding.

## Internal references

CR-539 ovsx-secret (batch-11).
