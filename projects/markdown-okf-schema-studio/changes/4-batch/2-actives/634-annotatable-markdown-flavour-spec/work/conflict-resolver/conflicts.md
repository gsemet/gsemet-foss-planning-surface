# Conflicts CR-634 (rebase onto origin/main 235de97b)

- rebase: done, 1 commit (dea1a81f), no merge, no abort
- fast gate: `just requirements-ids-check origin/main` passed (0 ids added, 79 refs compared); also run: `just requirements-update` (0 indexes/projections to update), `just requirements-lint` (diagrams parse, no error), `check-marker-companions.mjs` passed, `check_requirement_wording.py --strict` no failure
- open: none

## Hunks
- SwRS-DELIV-035/036/037 (add/add): main's files kept as on origin/main (CR-623/CR-624). This CR's four SwRS renumbered by file rename, same uuids: 035->038, 036->039, 037->040, 038->041 (done by renaming, not `okfreq new`, to keep the uuids).
- Ids rewritten in: the four SwRS files, StRS-DELIV-004, the swrs delivery index (main's rows + the four new), `@implements_req`/`@tests_req` of test/core/render/cfmSpecExamples.test.ts, test/site/cfmSource.ts, cfmCapture.ts, cfmSpec.ts, cfmSpec.browser.test.ts, and the CR-634 block of requirements/tiers/log.md (main's lines on 035-037 left alone). docs/cfm had no SwRS id.
- strs/delivery/index.md: main's three rows + DELIV-004 row.
- SwRS-DELIV-013: main's reworded description and normative text (one SHALL) kept; this CR's scenario edits (nine links, CFM pages) merged without conflict.
