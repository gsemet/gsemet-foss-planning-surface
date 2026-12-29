# Answers

The user marked this item for the running batch on the board (2026-12-28).
Destination: running batch batch-16.

## Decisions of the Chief of Staff (routine, no behaviour question left)

- Requirements only: derive it from the SwRS rows that replaced GFM-012; no product change. Report other requirements with the same defect and fix them in the same change.

## User's decision (2026-12-28)

Fix okfreq, do not purge in Studio. This item leaves batch-16 and waits in the inbox for an okf-schema release with the fix (relayed to the okf-schema Chief of Staff). Destination: not the running batch.

## okfreq fix published (2026-12-29, Chief of Staff)

okf-schema 0.23.1 is on PyPI with the fix: retired SwRS leave the report coverage and the test of an exempt SwRS counts for its StRS (https://github.com/gsemet/okf-schema/releases/tag/v0.23.1). The okf-schema side checked a copy of origin/main c83b8613: GFM-001, PREVIEW-001, DELIV-002, TRUST-005, TRUST-006 and WORK-001 become covered, 108 of 108 use cases. So this change is the update of the required okf-schema version from 0.22.0 to 0.23.1, then the report regenerated; no purge, no requirement change. 0.23.1 contains 0.23.0: new warnings W25 to W28 fail `--strict`, paths starting with `W` are errors, `okfkb update --check` no longer writes. Back in batch-16 (running-batch mark).
