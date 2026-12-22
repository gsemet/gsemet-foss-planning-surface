## Summary

When the requirements site moved to the okfreq / okf-schema 0.20 chunks, six delivery scenarios stopped
matching what the site does, three still described a trace file okfreq no longer reads, nine scenarios lost
their test marker, and the Verification notes of the delivery requirements named test files that were deleted.
This PR makes the delivery requirements say again what the site does today, and puts a test that runs in CI
under each scenario that lost one.

## Deliverables

| Requirement | Reworded | Test that carries it |
| --- | --- | --- |
| SwRS-MDOKFSTUDIO-DELIV-001 | statement, description, S1 (plain code blocks, a Known issue for the missing line numbers), S3 (the build stops), S5, S6, S7 | `siteLayout.browser.test.ts`, `okfreqChunks.test.ts`, `write.test.ts`, `manifest.test.ts` |
| SwRS-MDOKFSTUDIO-DELIV-008 | S2 legend, S4 (width rounded to the pixel; the overlap clause is a Known issue) | `siteLayout.browser.test.ts` (width check on every map, at 1280 and 800 px) |
| SwRS-MDOKFSTUDIO-DELIV-009 | S5 | `siteLayout.browser.test.ts`, `okfreqChunks.test.ts` |
| SwRS-MDOKFSTUDIO-DELIV-011 | S2 | `write.test.ts` |
| SwRS-MDOKFSTUDIO-DELIV-036 | statement, description, S1, S2 (waiver badge only in the acceptance-paths coverage mode) | `chunks.test.ts`, `okfreqChunks.test.ts` |
| SwRS-MDOKFSTUDIO-DELIV-007, 010, 012, 013, 014, 016, 017, 018 | Verification notes only | the tests that carry their markers |

All of these are contract wording changes with no product change.

```mermaid
flowchart LR
  R[requirements-chunks recipe] --> C[out/requirements-chunks]
  C --> V[viewer-graph job: chunks.test, siteLayout.browser.test]
  S[scratch bundle] --> O[okfreqChunks.test: runs okfreq]
  O --> V
```

Outcome of each clause the old text carried:

- Marker file that cannot be read (DELIV-001 S3): false on okf-schema 0.20.0, which keeps the caption and adds
  "The marker could not be read from this file when the report was built." The clause is removed.
- "No marker names it" clauses: DELIV-036 S1 kept (tested on a scratch bundle); DELIV-036 S2 "whether or not a
  marker names its paths" kept (tested both ways, in the acceptance-paths mode only; the validation-test mode
  shows no badge, as the scenario now says); DELIV-009 S5 kept, reworded to "every scenario marked missing"
  (tested); DELIV-001 S6 reworded to the case that exists now and kept (tested).
- DELIV-001 S5: the clauses "none counts the known issues" and "the counts do not depend on the coverage mode"
  are dropped (untestable, and the second contradicts "StRS covered follows the mode"); the "simulated walk"
  note of the Paths tested card is replaced by the real note.
- Each of the nine lost markers has a test or a rewording; no gap is declared.
- New test files: `okfreqChunks.test.ts` runs okfreq on a scratch bundle (DELIV-014 S3, DELIV-036 S2, and the
  scenarios that need a bundle) and reads the `requirements-chunks` recipe of the justfile, so it guards the
  shipped flags; `chunks.test.ts` and it join the `test:viewer-graph` script.

## Changes

- `requirements/tiers/swrs/delivery/`: the thirteen SwRS above; `requirements/tiers/log.md` has a dated entry.
- `test/site/siteLayout.browser.test.ts`: width check on every map, the home example, the retired requirement row, the "How it works" diagram.
- `test/site/requirementsSite/`: `okfreqChunks.test.ts` and `scratchBundle.ts` (new), `chunks.test.ts`,
  `write.test.ts` (the "not a manifest" case and the search index).
- `package.json`, `.github/workflows/ci.yml`, `justfile`, `CONTRIBUTING.md`, `docs/how-we-test.md`: what the
  `viewer-graph` job runs. No new job, step or target.

## Impacts

No visual change. Developers: the `viewer-graph` job runs two more test files. The okfreq-step file takes about
3.3 s on its own in `just check` (14 tests, measured alone by the Coder at an earlier head, **UNVERIFIED** at this head; the whole `just check` was not timed).

## Blast radius

Grade: **1**. Requirement text, tests and CI comments; the only runtime change is two files added to the
`test:viewer-graph` script. A plain `git revert` restores the previous state.

## Autonomous decisions

- DELIV-001 S6 is reworded and kept rather than removed, because a test shows the nearest case that exists.
- The overlap clause of DELIV-008 S4 has no test and a Known issue, on the owner's answer ("Overlap test out,
  Known issue"): the ported overlap test failed on Linux CI at the previous head, and no limit was loosened. The
  width check stays on every map and passes on Linux CI.
- DELIV-012 S7 is left out: it had no marker before the okfreq switch either.
- DELIV-001 S2 and DELIV-009 S2 are left out for the same reason.

## Known gaps

- DELIV-008 S4 overlap clause: no test covers it (Known issue in the SwRS). On Linux CI at the previous head
  the ported test found 18 cases at 1280 px and the same 18 at 800 px, all drawn by okfreq: 4 labels
  over a state circle (StRS-MDOKFSTUDIO-EDIT-015 with SwRS-MDOKFSTUDIO-EDIT-118, PREVIEW-005 with PREVIEW-017,
  TABLE-001 with TABLE-021, TABLE-005 with TABLE-022) and 14 texts past the map on 12 pages (DELIV-007, EDIT-002,
  EDIT-006 twice, EDIT-011, FM-003, FM-006, PREVIEW-003, PREVIEW-006, PREVIEW-012, REVIEW-003, REVIEW-004,
  TABLE-002, TRUST-004). Windows fonts show only EDIT-015 (1.2 px). The test comes back once okfreq is fixed.
- The `viewer-graph` job (okfreq and Mermaid in Chromium on Linux) did not run locally; it is green on CI at 14e0783.
- `just check` is red on the author's Windows machine for two causes outside this change (shim errors in
  `release-tests`, and `cfmSpec.browser.test.js` hanging); the touched test files pass when run alone.
- Not asked of okf-schema here: line numbers and a highlighted marker line in the home example (a Known issue
  in DELIV-001 S1).

## Test plan

- [x] New or changed tests (they fail on the previous code): the width check and the DELIV-014 S3 test were mutated by the Coder at an earlier head and failed as expected; **UNVERIFIED:** not re-run at this head
- [x] Requirements: SwRS updated, markers in tests, `just requirements-update`, `just requirements-lint`, `just check-markers`, `okfreq validate --check-links` pass
- [x] Changelog: No user-facing change
- [ ] Local gates: `requirementsSite/*.test.js`, `howWeTest`, `howWeShip`: 69 pass, 0 skipped at an earlier head, **UNVERIFIED** at this head; `just check` not green locally (see Known gaps)
- [x] Review: approved at 14e0783 (carried from 3df3e5e; rebase move inspected)
- [x] CI green: `gh pr checks 774` at 14e0783, viewer-graph, static, static-windows, security, embed and visual 1-4 pass (heavy jobs skipped on a PR by design)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
