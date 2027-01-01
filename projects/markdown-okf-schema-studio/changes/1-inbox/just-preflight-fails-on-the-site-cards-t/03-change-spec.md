# Keep out/site-cards out of the VSIX so just preflight passes

machine: a Windows machine, where a single `just preflight` has to pass

## Goal

A maintainer on Windows runs `just preflight` once and it passes, with no folder to delete between
its stages. Today it always fails there, on a clean checkout too.

## Cause

`just preflight` removes `out/`, then runs `just ci-static` and `just ci-security` in the same
checkout:

1. `ci-static` runs the unit tests. The test "without Chromium the pages are written and the build
   stops, saying that Chromium does not start" (`test/site/requirementsSite/write.test.ts`) calls
   `writeRequirementsSite`, which calls `writeCardPictures` (`test/site/socialCard.ts`) with its
   default template folder, `out/site-cards/`. Two files stay there: `areas-card.html` and
   `area-area.html`.
2. `ci-security` runs `just security-scan`, which packages the VSIX from the working tree.
   `.vscodeignore` has no line for `out/site-cards/`, so both files enter the VSIX, and
   `scripts/package_content_check.py` refuses them.

The failure recorded on the 1.19.0 version pull request (CR-716):

```text
package content check: unexpected entry extension/out/site-cards/area-area.html
package content check: unexpected entry extension/out/site-cards/areas-card.html
package content check: 2 of 375 entries on no pattern of package-content-allowlist.txt
```

The content check is right. The missing line in `.vscodeignore` is the defect. The published VSIX is
not affected: the release workflow packages in a job that runs no test, and the CI job `security`
starts from a clean checkout.

## What changes

The project already handles the other leftovers of `out/` this way (`out/reports/**`, `out/site/**`,
`out/embed/**`, `out/security/**`): one line each in `.vscodeignore`. This change does the same.

### Packaging

- `.vscodeignore`: add the line `out/site-cards/**`.
- `scripts/package-content-allowlist.txt` and `scripts/package_content_check.py` do not change: the
  files must stay out of the VSIX, not become allowed in it.

### Tests

- `test/security/builtPackage.test.ts`: add `out/site-cards/areas-card.html` to `LEFTOVERS`. The
  test "the bundle step writes the files the preview loads and the package keeps them" then checks,
  with the `.vscodeignore` of the checkout and the real packaging tool, that the file is left out.
- `test/security/package-contract.test.ts`: add `out/site-cards/**` to the patterns
  `assertIgnoreContract` requires, and a case in "the .vscodeignore contract fails when out is
  excluded or source maps are kept" that removes the line and expects the refusal.
- No existing assertion is removed or weakened.

### Requirement

- `SwRS-MDOKFSTUDIO-DELIV-031` (lifecycle `proposed`, so no approved requirement changes): S3 lists
  `out/site-cards/**` among the excluded leftovers; S4 gets a row for a `.vscodeignore` without that
  line; the verification notes name it. The existing `@tests_req` markers of S3 and S4 already sit on
  the tests changed above.
- A dated entry in `requirements/tiers/log.md`, then `just requirements-update`.

### Commit and pull request

- Type `build`, with no scope (allowed scopes are for `fix` and `feat` only).
- No UI change, so no screenshot; no rendered syntax change, so the writing skill is untouched.

## Decisions carried from the answers

- Destination: the running batch, batch-16.
- No grill question was asked. The behaviour follows what the project already does elsewhere, here
  the `.vscodeignore` lines of the other `out/` leftovers. A point that needs a product decision is a
  question below, not a decision here.

## Out of scope

- Where the social card templates are written, and the unit test that leaves them: a site build
  (`just site`) writes the same folder, so the `.vscodeignore` line is needed either way.
- The stages, order and cleaning of `just preflight`, `ci-static` and `ci-security`.
- The release workflow and the CI jobs, which do not have the failure.
- `out/requirements-chunks/` (question 1).

## Evidence

- **C1**: on Windows, one `just preflight` on the final head exits 0, with nothing deleted by hand
  and no stage run apart. Its log shows `ci-static: passed`, `ci-security: passed` and
  `package content check: <n> entries checked, all on the allowlist`.
- **C2**: after the run of C1, `out/site-cards/` still holds `areas-card.html` and `area-area.html`,
  and the entries of `out/reports/package/markdown-okf-schema-studio.vsix` hold no name that starts
  with `extension/out/site-cards/`. This shows that the run met the failing condition and that the
  line, not an empty folder, made it pass.
- **C3**: with the test changes and without the `.vscodeignore` line, the changed tests of
  `builtPackage.test.ts` and `package-contract.test.ts` fail and name `out/site-cards`; with the
  line, they pass. Both read the `.vscodeignore` of the head under test, not a prepared copy.
- **C4**: the same run of `builtPackage.test.ts` shows that the package still keeps all of
  `out/bundle` but its source maps.
- **C5**: `just requirements-lint` passes with the updated `SwRS-MDOKFSTUDIO-DELIV-031`.
- **C6**: the pull request CI is green at the final head.

## Questions for the Site Manager

1. `out/requirements-chunks/` has the same gap: `.vscodeignore` has no line for it, and the packaging
   tool lists its files (checked in a scratch folder with the current `.vscodeignore`). On Linux and
   macOS, a full `just preflight` writes it in `ci-viewer-graph` before `ci-acceptance` packages the
   VSIX, so from the code that run should fail the same check; this was not run. On Windows those
   stages are skipped, so the request's "done when" does not need it. Should this change also add
   `out/requirements-chunks/**`, with the same tests and requirement lines, or does it get its own
   change request? As written, it is left out.
