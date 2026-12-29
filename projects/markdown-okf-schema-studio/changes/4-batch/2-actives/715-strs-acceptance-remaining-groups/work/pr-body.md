## Summary

The published requirements site shows, for every path of every use case, which test walks it ("Tested by") and which test accepts it ("Accepted by"). Nothing made those columns stay filled: a change that left one empty still passed every check. The requirements lint now refuses it.

## Deliverables

`just requirements-lint` (part of `just check`, and of the CI job `static`) ends with a check of its own:

```text
scenario coverage: 108 use cases, 184 paths tested and accepted, 0 waived; 3366 scenarios tested
```

It fails, naming the file, the requirement and the scenarios, on a use case path with no test or no acceptance, on a use case that declares no paths, and on a behaviour scenario with no test. A waived use case and a behaviour exempt from markers pass.

A waived use case now shows "waived" and the reason under both columns (no shipped use case is waived; this page is drawn from a prepared bundle):

<!-- screenshot: waived page -->

The home of the site, built from the real requirements:

<!-- screenshot: home figures -->

| Figure | Before | After |
| --- | --- | --- |
| Use case paths tested | 184/184 | 184/184 |
| Use case paths accepted | 184/184 | 184/184 |
| Use cases covered | 104/108 | 108/108 |

## Changes

- `requirements/config.yml`: coverage mode `linked-swrs-and-acceptance-paths`; each use case gains the generated fields `tested_in_files` and `accepted_in_files`.
- `scripts/check_scenario_coverage.py`, run by the `requirements-lint` recipe on the trace of the markers, with its tests.
- `test/site/requirementsSite/frame.ts`: the waiver is also drawn under "Tested by"; a page in an unexpected form stops the site build.
- A new behaviour row for the check, the waiver row and one scenario of the site rows corrected, and the documentation.

## Impacts

- A pull request that adds a use case path needs both a test and an acceptance, and one that adds a scenario needs its test, or `static` is red.
- A branch open during the switch takes the generated fields by a rebase, then `just requirements-update`.
- The check counts markers; it runs no test.
- The command-line requirements report counts retired behaviours and therefore shows 106 of 108 use cases covered; the site shows 108.
- No change to the extension: nothing under `src/`.

## Blast radius

- **2**: several features or shared code; revert is possible but needs checks or follow-ups.

Grade: 2. It changes a check every pull request runs; a revert restores the former mode, after `just requirements-update`.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Internal references

CR-715 (batch-16). Stacked on the branch `chantier/batch-16/cr-709-editing-scenarios-a-test-for-each-unmark`.
