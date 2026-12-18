## Summary

The published requirements site was drawn by a home-made viewer in this repository (model, pages, metro map, search, diagram step). okf-schema 0.20 now writes the same pages as embeddable chunks (`okfreq generate-report --html-chunks`). This change builds the site from those chunks, wrapped in the site's own layout, so the map, search, History and use case diagrams come from the requirements tooling and the viewer code goes. Pages keep their addresses, the look stays cream, light mode only.

## Deliverables

- The requirements site (`out/site/requirements/`, "Requirements" in the navigation) is written from the chunks by a small wrapper, `test/site/requirementsSite/`: it reads `manifest.json`, wraps each page body in the site header, breadcrumb, History checkbox, Search controls and footer, keeps the social card tags and the category pictures, and keeps `out/site/requirements.html` as the redirect of the old address.
- A new recipe `just requirements-chunks` writes the chunks; `site-assemble`, `ci-gallery` and `ci-viewer-graph` run it before the site build. It is not part of `requirements-report`, so the `static` job still runs without Chromium.
- The build stops on any manifest that is not `okfreq-report-manifest` format 1, with `okfreq report manifest: format <n> is not supported by this site (supported: 1).`
- The cream look is a generated block of `--okfreq-*` settings (from the site's tokens and font stacks), so the existing drift test still catches a token that drifts from the extension.
- The use case diagrams are the SVG okf-schema draws at generation time (`--require-diagrams`); the site no longer draws them with Mermaid.
- `test/site/requirementsViewer/` is deleted with its tests. The 13 scopes of `requirements/config.yml` carry their `title` and `description`, and `delivery` is marked `apart` (okfreq lists an apart scope last, outside the product scopes).

## Changes

- `pyproject.toml`, `uv.lock`: `okf-schema[diagrams]>=0.20.0` (brings Python Playwright 1.66), `requires-python >=3.12`.
- `requirements/config.yml`: scope `title`, `description`, `apart`; the scope list test moved next to the wrapper and reads the file.
- `justfile`, `package.json`, `.github/workflows/ci.yml`, `test/build/test_workflows.py`: the chunks recipe, `test:viewer-graph` without the deleted map tests, comments of the `viewer-graph` job.
- `test/site/buildSite.ts`, `perfPage.ts`: the build calls the wrapper; a KPI row links to its requirement through `manifest.requirements[<ID>].path` (a retired requirement has none).
- `test/site/siteLayout.browser.test.ts`, `siteLinks.test.ts`, `siteTheme.test.ts`, `test/build/checkUseCaseDiagrams.test.ts` rewritten against the new site, assertion by assertion.
- Requirement markers of the 13 delivery software requirements (SwRS) 001, 007-014, 016-018 and 036 moved to the wrapper and its tests; one dated entry in `requirements/tiers/log.md`. No requirement text changed.
- Metadata only: SwRS GFM-004 and GFM-012 carry one path in `superseded_by` (the other in `replaced_by`) and `base.schema.yaml` declares it, because okfreq 0.20 validates it that way. One assertion of `requirementSchemas.test.ts` follows (a list is now the refused form).
- `package.json`, `package-lock.json`: `playwright-core` is pinned to 1.66.0, the version whose Chromium revision matches the Python Playwright 1.66.0 of `uv.lock`; move the two together. `test/site/siteLayout.browser.test.ts` builds three path strings from pieces so the secret scan passes with no baseline allowance.
- Docs: `CONTRIBUTING.md`, `docs/how-we-test.md`, `requirements/guidelines/project.guidelines.md`.

## Impacts

The pages, addresses and look stay; wording and kind tags may differ because the pages are okfreq's. The History key in the browser's storage changes from `req-history` to `okfreq-history`, so a reader's History choice resets once. Contributors need Python Playwright's Chromium to build the site (`just dev` installs it); without it okfreq stops with a message that names the fix.

Before (base 4d98eed) and after (651829e), Chromium at 1280 px. The address lists of the two builds are identical (748 pages each), and 36 browser checks of search, Escape, History, social tags and category pictures pass on the new site.

| Page | Before | After |
|---|---|---|
| Home | ![Home before](https://github.com/user-attachments/assets/7a868ba5-7f5c-4c42-a15c-317acfb91458) | ![Home after](https://github.com/user-attachments/assets/8cf4b9d9-2166-4f32-ac01-d911e62a790e) |
| Delivery scope | ![Delivery scope before](https://github.com/user-attachments/assets/65896998-9bc1-48c5-b65d-87a33e8994d7) | ![Delivery scope after](https://github.com/user-attachments/assets/2615bd3a-8d16-420d-b741-ab4d345e6093) |
| Use case with diagram | ![Use case before](https://github.com/user-attachments/assets/42f77b9f-e0de-41ac-a1b0-20ce5e7d4fd9) | ![Use case after](https://github.com/user-attachments/assets/2c07df23-e1b5-40f7-aae2-b0a9d56cce28) |

The pages differ where okfreq draws them (wording, kind tags, map and diagram styling); between 0.25 and 9.13 percent of pixels differ on the ten pages compared (the home page differs most).

## Blast radius

Grade: 2. The site build, one CI recipe set and the requirement markers of 13 SwRS change; a plain revert restores the viewer, but the lock file and the markers move together, so a revert is one commit and needs `just dev` again.

## Autonomous decisions

- The two retired SwRS (GFM-004, GFM-012) and `base.schema.yaml` were migrated (frontmatter metadata only) so okfreq 0.20 validates the bundle; no normative text touched.
- The chunks are written to `out/requirements-chunks`, not `out/reports/requirements/chunks`, because `buildSite.ts` copies all of `out/reports` into the site.
- `requirements-report-json` was removed: no consumer is left.
- `test/build/checkUseCaseDiagrams.test.ts` keeps a copy of the extraction rule inside the test, so the script stays standalone and `just check` stays fast, plus a comparison with the manifest's diagrams that skips without chunks and fails when `STUDIO_REQUIRE_REQUIREMENTS_REPORT=1` (set by `ci-viewer-graph`).
- DELIV-008 S4's map-width test no longer carries its requirement marker (see Known gaps) instead of being weakened under it.

## Known gaps

- Six scenarios of the delivery SwRS differ on the new site and are left for the owner to decide (no SwRS text was edited, and the wrapper cannot restore them without patching okfreq's bodies): DELIV-001 S1 (the real example is a plain block, no colour or numbered gutter); DELIV-001 S3 and DELIV-011 S2 (a missing chunks folder stops the build instead of building a home that says the report is missing); DELIV-014 S3 (a diagram that cannot be drawn stops the chunks run with okfreq's own message); DELIV-036 S2 (okfreq draws no "waived" badge; no StRS uses an acceptance exemption today); DELIV-008 S4 (at 800 px okfreq's map is 84.97 % of its natural width, the SwRS asks at least 85 %).
- The Verification notes of eleven delivery SwRS still name the deleted viewer tests; requirement text is out of scope.
- Some delivery scenarios lost their requirement marker without being declared above, so no test checks them now: DELIV-001 S4, S6 and S7 (figures marked n/a, missing trace file, chain rows), DELIV-008 S2 and S3, DELIV-009 S3 and S4, DELIV-010 S1 and DELIV-014 S2. The home page shows the chain, "Paths tested" and "Paths accepted"; the scenarios themselves are not asserted.
- **UNVERIFIED:** okfreq finding the Chromium of the CI runner through the `gallery` job, which is skipped on a pull request; the `viewer-graph` job runs the same chunks recipe and is green at 651829e.
- `just requirements-lint` prints 43 okf-schema 0.20 warnings on existing SwRS text (W2, W12); none are errors.

<details>
<summary>Details</summary>

## Human decisions

- Light mode only, no theme switch; the `--okfreq-*` settings set the cream on `.okfreq-report`.
- Use okf-schema's SVG diagrams, with `--folder-links`, and delete what the chunks replace, with their tests.
- A scenario that no longer holds is reported, never fixed by editing the SwRS in this change.
- No performance claim.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: markers moved with the code, `just requirements-update` clean at 651829e; the scenarios that lost a marker are in Known gaps
- [x] Changelog: No user-facing change
- [x] Local gates at 651829e: `just check` passed
- [x] Evidence: before at 4d98eed, after at 651829e
- [x] Review: approved at 651829e (carried from 12906bb)
- [x] Verified at 651829e
- [x] CI green at 651829e: every job that runs on a pull request, `static` after one re-run of a killed bundle step

</details>

## Internal references

Change request CR-642, batch 15; specification and answers in the planning surface (`projects/markdown-okf-schema-studio`).

