## Summary

Three supply-chain gaps are closed. A change to the pinned versions and checksums of the vendored files showed in git as a binary change. No ignore rule named `.env`, which the build recipes load. And the `nanoid` release that ships inside Excalidraw has known advisories. Users of the extension see no difference.

## Deliverables

| Before | After |
|---|---|
| Every file of `vendor/` shows as binary in a git diff | Only the two large minified files do; `SOURCE.json`, `LICENSE` and `gitleaks.toml` show their old and new lines |
| `.env` can be committed by accident | git ignores `.env` and `.env.*` in every folder |
| A `.env` file stops packaging with an error | Packaging leaves `.env` and `.env.*` out, in every folder |
| Excalidraw ships `nanoid` 3.3.3 (three high advisories, one moderate) | It ships `nanoid` 3.3.20 |

## Changes

- `.gitattributes`: `vendor/**` keeps its bytes (`-text`) and stays marked as vendored; `-diff` is limited to `viewer-static.min.js` and `stencils.min.js`.
- `.gitignore` and `.vscodeignore`: the `.env` patterns.
- `package.json`: one `overrides` entry, `nanoid` `^3.3.18`, scoped to `@excalidraw/excalidraw`. The lock file moves two `nanoid` entries: 3.3.3 to 3.3.20, and 4.0.2 to 3.3.20 for a copy that does not ship (the build replaces its parent package with an empty module).
- `CONTRIBUTING.md`: "Vendored code" and "Dependency overrides".
- Requirements:

  | Requirement | Source | Test |
  |---|---|---|
  | `SwRS-MDOKFSTUDIO-DELIV-051` (new, vendored pins) | `src/core/security/vendorAttributes.markers.ts` | `test/build/repositoryFiles.test.ts` |
  | `SwRS-MDOKFSTUDIO-DELIV-050` (new, ignored `.env`) | `src/core/security/environmentIgnore.markers.ts` | `test/build/repositoryFiles.test.ts` |
  | `SwRS-MDOKFSTUDIO-DELIV-031` (extended for the two `.env` patterns and the packaging file listing) | `src/page/modules/plantumlBundle.markers.ts` | `test/security/package-contract.test.ts`, `test/security/builtPackage.test.ts` |

## Impacts

No visual change: the Excalidraw visual scenarios pass in CI (cream and dark) with no reference picture changed. For maintainers: a pin change can be read in a diff, and `just package` now leaves a `.env` file out silently where it used to fail.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

The one change to shipped code is a patch release of an identifier generator inside Excalidraw.

Grade: 1

## Autonomous decisions

- The change is typed `build` and adds no changelog line, since users see no difference.
- The `//overrides` note of `package.json` is not extended, so that its diff holds the override only; `CONTRIBUTING.md` documents the entry.

## Known gaps

- Five advisories remain, none on a shipped package: `lodash-es` 4.17.21 (GHSA-r5fr-rjxr-66jc, GHSA-xxjr-mmjv-4gpg), `minimatch` 10.2.6 (GHSA-g3hv-75wg-m249, GHSA-c859-jr93-m5j4) and `katex` 0.16.47 (GHSA-238p-pmpm-9mq7).
- No automated check guards the override until the audit of what ships is added, which is the next change.
- The evidence about diffs covers git only, not how the forge displays them.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated and added, markers in code and tests, `just requirements-update`
- [x] Changelog: no user-facing change
- [x] Local gates at `66a4949`: `just check` passed; `just requirements-ids-check` passed
- [x] Evidence: before at `f9f3f08`, after at `66a4949`
- [x] Verified at `66a4949`
- [x] Review: approved at `66a4949`
- [x] CI green at `66a4949` (the real VS Code jobs do not run on a pull request)

## Internal references

CR-695 (batch-16), first half of the supply-chain item; the audit of what ships is `supply-chain-visible-pins-env-audit`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
