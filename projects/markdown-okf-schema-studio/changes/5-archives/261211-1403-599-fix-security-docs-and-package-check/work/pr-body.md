## Summary

The security evidence document still described a retired Sphinx rendering pipeline, and nothing failed when an unexpected file ended up in the packaged extension: `.vscodeignore` only lists what to leave out. This change rewrites the document to describe the code that ships, makes the package step refuse a VSIX entry that is on no list kept in the repository, and deletes two build modules that only their own tests used.

## Deliverables

The package step now checks every entry of the VSIX it just built against `scripts/package-content-allowlist.txt`:

```mermaid
flowchart LR
  P["npm run package"] --> V["vsce package"]
  V --> S["secret scan"]
  V --> C["content check (new)"]
  A["package-content-allowlist.txt"] --> C
  S --> R{"both pass?"}
  C --> R
  R -- "no" --> F["package step fails"]
```

- An entry matching no pattern fails the step and is named; otherwise one line gives the number of entries checked.
- `docs/security-evidence.md`: each statement names the test file or requirement that proves it.
- `snapshotWorkspace.ts`, `sourceTransforms.ts` and their tests are removed.

## Changes

- `scripts/package_content_check.py` (standard library only) and `scripts/package-content-allowlist.txt`, run by `scripts/package-extension.mjs`. Both package checks always run.
- `test/build/test_package_content_check.py`, added to the `justfile` list of Python build tests. `test/build/marketplaceReadme.test.ts` stubs the new check.
- A new requirement, `SwRS-MDOKFSTUDIO-TRUST-095`.
- `docs/security-evidence.md` rewritten; one sentence of `docs/release-evidence.md` no longer points to a search the rewrite removes.

## Impacts

No visual change: no extension behaviour changes. A contributor who adds a file that ships must add its pattern to the allowlist, or packaging fails.

## Blast radius

Packaging and the release go through the new check: a file missing from the list stops them. A plain `git revert` restores the previous behaviour.

Grade: 2 (shared packaging and release step; revert is possible but needs checks).

## Autonomous decisions

- `extension/release-notes.md` is on the allowlist: the release workflow writes `release-notes.md` at the checkout root before packaging, so it already ships and the release would otherwise fail.
- `extension/.python-version` and `extension/tsconfig.vscode-min.json` are listed because they ship today.

## Known gaps

- The three files above probably should not ship; this change does not alter what the package holds.
- `SECURITY.md` says a PlantUML diagram is allowed no address, but the process inherits the extension host's environment, so a `PLANTUML_ALLOWLIST_URL` set there would reach PlantUML. Not tried against a real PlantUML.
- `SECURITY.md` says an installed PlantUML runs under the `ALLOWLIST` profile; a `plantuml` command from `PATH` gets it through its environment only, so only a recent PlantUML honours it.
- No test or requirement checks that the extension host makes no network request, so the evidence document claims this for the page only.
- No test or requirement proves that the PlantUML process inherits the extension host's whole environment, so the evidence document does not state it, although it does.
- For a file outside any workspace, PlantUML runs in and allows the folder of the document, where the requirement says "workspace folder" and the evidence document names the folder only for a document of a workspace folder.
- Outside this change, `docs/known-limitations.md`, the Restricted Mode description in `package.json` and `docs/user/editing.md` summarise the include and image rules without every exception for broad folders or dot-prefixed names; `docs/security-evidence.md` states them.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test/build/test_package_content_check.py`, 4 failed without the check script (run before the last rebase; test, script and allowlist unchanged since)
- [x] Requirements: `SwRS-MDOKFSTUDIO-TRUST-095` added, markers in code and tests, `just requirements-update`; requirements lint and id check passed at `767f026`
- [x] Changelog: one line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `767f026`: `just preflight` passed (Windows: static and security stages, the security stage packaging the VSIX with both checks)
- [x] Review: approved at `767f026`
- [x] CI green at `767f026` (real VS Code jobs are skipped on pull requests)
- [x] Verified at `767f026`

## Internal references

CR-599 fix-security-docs-and-package-check.
